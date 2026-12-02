# Arquitetura Medallion

O Medallion estrutura o pipeline analítico do InflaTrack de ponta a ponta: **Raw** e **Bronze** em Delta Lake, **Silver** e **Gold** (incluindo a previsão mensal do modelo XGBoost) em modelos dbt no DuckDB, e duas vitrines de consumo — `serie` no PostgreSQL local (para o Metabase) e as 6 tabelas publicadas no **Supabase** (para o site web e a assistente Felícia).

Dois schemas do PostgreSQL local rodam fora do Medallion:
- **`public`** (OLTP do lojista + referência do IPCA): origem do CDC transacional;
- **`atacado`** (migration `0007`): preços de atacadistas que, por decisão arquitetural ([ADR 0004](../adr/0004-preco-produto-so-relacional.md)), **nunca** entram em Raw, Bronze, Silver, Gold ou Supabase.

## As quatro camadas analíticas

| Camada | Tecnologia | Papel | Estado no repositório |
|---|---|---|---|
| **Raw** | Payload original de cada coleta com SHA-256 na tabela `<fonte>_resposta` do Delta Lake | Preservar a resposta exata da origem para auditoria e reprocessamento sem nova chamada HTTP | Em uso em todas as fontes. Artefatos `.html.gz` em `data/raw/dieese/` sobram apenas por compatibilidade com a tabela legada E1 do salário mínimo |
| **Bronze** | Tabelas Delta Lake sobre Parquet em `data/parquet/<fonte>/`, espelhadas em `bronze.*` no DuckDB pelos loaders | Guardar dados extraídos e tipados por fonte, preservando marcadores (`valor` nulo + `valor_bruto`) e metadados `_id_resposta`, `_fonte`, `_requisicao`, `_ingerido_em` | Em uso em todas as fontes e no CDC transacional (sem CNPJ) |
| **Silver** | Views SQL (e 1 modelo Python para SPI-3) no `dbt-duckdb`: 12 modelos `stg_*` (`staging/`) e 9 modelos `int_*` (`intermediate/`) no grão mensal `mes_referencia = YYYY-MM-01` | Limpar, deduplicar revisões, resolver chaves, calcular médias móveis, anomalias, defasagens e SPI-3 | Em uso |
| **Gold, Semântica e Predição** | 12 tabelas de `marts/` (`dim_calendario`, `dim_localidade`, `dim_cesta_ipca_scd2`, `dim_produto_preco_scd2`, `fct_inflacao_mensal`, `fct_macroeconomia_mensal`, `fct_salario_minimo_mensal`, `fct_pib_internacional_anual`, `fct_clima_mensal`, `fct_clima_polo_mensal`, `fct_enso_mensal`, `fct_reajuste_lojista`), 2 modelos de `semantic/` (`sem_metricas_inflacao`, `sem_recomendacao_reajuste`) e 1 tabela preditiva em `predicao/` (`fct_previsao_subitem`) | Esquema estrela multifonte (com SCD Tipo 2), métricas governadas P1–P5 e previsão mensal por praça e subitem (XGBoost) | Em uso |

<div class="diagrama">
--8<-- "docs/assets/diagramas/medallion.svg"
</div>

> **Nota sobre o diagrama acima:** o SVG resume as camadas principais da E3. Na E4 entraram a tabela `gold.fct_previsao_subitem`, o schema `atacado` (fora do Medallion) e a publicação para o Supabase + site Next.js/FastAPI + Felícia (substituindo MLflow e Plotly).

## Bronze atual por fonte

O diretório `data/parquet/` é o nome histórico compartilhado; cada subpasta contém tabelas Delta Lake (arquivos Parquet + log `_delta_log/`).

| Fonte | Resposta original (Raw) | Bronze implementada |
|---|---|---|
| [IPCA/INPC (SIDRA)](../fontes/sidra.md) | `ipca_resposta` no Delta | `data/parquet/ipca/` (`ipca_resposta`, `ipca_observacao`, `ipca_metadados`) |
| [Commodities e Energia](../fontes/commodities.md) | `commodities_resposta` no Delta | `data/parquet/commodities/` (`commodities_resposta`, `commodities_cotacao`) |
| [Dólar Comercial](../fontes/dolar.md) | `dolar_resposta` no Delta | `data/parquet/dolar/` (`dolar_resposta`, `dolar_boletim`) |
| [Taxa SELIC](../fontes/selic.md) | `selic_resposta` no Delta | `data/parquet/selic/` (`selic_resposta`, `selic_taxa_dia`) |
| [PIB e Setores (SIDRA 1846)](../fontes/pib.md) | `pib_resposta` no Delta | `data/parquet/pib/` (`pib_resposta`, `pib_valor`) |
| [PIB Internacional (China, EUA, Rússia)](../fontes/pib_china.md) | `resposta` no Delta por país | `data/parquet/pib_{china,usa,russia}/`; o loader unifica em `bronze.pib_internacional_indicador` |
| [Salário Mínimo (DIEESE)](../fontes/salario_minimo.md) | `salario_minimo_resposta` no Delta (e HTML legado em `data/raw/dieese/`) | `data/parquet/salario_minimo/` (`salario_minimo_resposta`, `salario_minimo_mes`) |
| [Dados do Clima (INMET + Open-Meteo)](../fontes/clima.md) | `clima_resposta` no Delta (JSON catálogo, CSVs BDMEP e JSON Open-Meteo) | `data/parquet/clima/` (`clima_resposta`, `clima_estacao`, `clima_medicao`, `clima_medicao_provisoria`) |
| [El Niño / La Niña (RONI)](../fontes/enso.md) | `enso_resposta` no Delta (`.txt` do NOAA) | `data/parquet/enso/` (`enso_resposta`, `enso_roni`) |
| [Transacional (Lojista, CDC)](../dicionario/transacional.md) | WAL lógico (`pgoutput`) no PostgreSQL | `data/parquet/transacional/mudanca/` (sem CNPJ nem `nome_fantasia`) |

## Fluxo entre camadas e consumo

- **Origem → Raw/Bronze:** coleta idempotente por hash SHA-256 do payload e chaves de negócio; revisões de fontes *insert-only* entram como linhas novas. Loaders espelham o Delta em `bronze.*` no DuckDB.
- **Bronze → Silver:** dbt limpa marcadores, deduplica revisões e conforma todas as fontes para `mes_referencia = YYYY-MM-01`. Dólar e Selic usam apenas dias úteis publicados (contando `dias_uteis_*`, sem o *forward fill* civil do [ADR 0003](../adr/0003-bcb-macro.md)).
- **Silver → Gold e Predição:** modelos cruzam as fontes pela `dim_calendario` com SCD Tipo 2 em `dim_cesta_ipca_scd2` e `dim_produto_preco_scd2`. No grupo `predicao`, `gold.fct_previsao_subitem` treina o XGBoost sem clima sobre a Gold e produz a variação prevista e o erro típico do próximo mês.
- **Gold → `serie` (Postgres local) → Metabase:** `exportar_serie.py` mantém tabelas `UNLOGGED` em `serie` numa transação única, preservando índices e permissões.
- **Gold + `serie` → Supabase → Site/Felícia:** `publicar_site.py` (ativo `site_supabase`) apaga e reescreve atomicamente 6 tabelas no Supabase, recusando publicação caso alguma tabela esteja vazia ou contenha coluna de preço/custo.

## Qualidade e limites atuais

- **Bronze:** checagens automatizadas `just bronze-*-checar` (esquema, volume, buracos e idempotência).
- **dbt:** 30 testes singulares (`dbt/tests/*.sql`) e mais de 200 testes de schema/relacionamento em `_*__models.yml`, incluindo ausência de vazamento futuro no PIB, validação de `fct_previsao_subitem` e ausência de CNPJ/vazamento do lojista.
- **Dagster:** 12 *asset checks* de frescura e volume com SLA documentado em [SLA e frescura](../evidencias/e3/sla_e_freshness.md).
- **Limites conhecidos:**
  - PIB do Brasil (`int_pib__mensal`) e commodities (`int_commodities__mensal`) vão até a Silver e alimentam o modelo, sem fato própria na Gold;
  - `gold.fct_pib_internacional_anual` não é copiada para o schema `serie`;
  - a camada semântica (`dbt/models/semantic/`) e o RLS por lojista no Postgres local ainda estão pendentes.
