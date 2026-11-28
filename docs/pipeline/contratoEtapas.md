# Contrato das Etapas

Cada etapa do pipeline respondida na mesma grade: de onde vem, para onde vai, o que é feito no caminho, quando roda, quanto custa atrasar e como a Squad detecta falhas.

São oito etapas. O percurso geral está em [Fluxo de Dados](../arquitetura/fluxoDados.md), a orquestração em [Orquestração (Dagster)](orquestracao.md) e a camada web em [Aplicação Web e Felícia](../arquitetura/aplicacaoWeb.md).

| # | Etapa | Status |
|---|---|---|
| **T1** | Extração e resposta original (Raw no Delta) | **Em uso** (Dagster) |
| **T2** | Materialização Bronze (Delta → `bronze.*` DuckDB) | **Em uso** (Dagster) |
| **T3** | Silver (`dbt`: `staging` + `intermediate` mensal) | **Em uso** (Dagster) |
| **T4** | Gold (`dbt`: `marts` com SCD2) | **Em uso** (Dagster) |
| **T5** | Previsão mensal (XGBoost em `gold.fct_previsao_subitem`) | **Em uso** (`predicao_job` / `just previsao`) |
| **T6** | Vitrine BI local (`serie` no Postgres → Metabase) | **Em uso** (`serie_postgres` / `dashboard_serie_postgres`) |
| **T7** | Publicação Web (Supabase → Site Vercel + Felícia) | **Em produção** (`site_supabase` / `just publicar-site`) |
| **T8** | Operacional e Atacado (Postgres `public` + `atacado` + CDC) | **Em uso** (`migrations/0001..0007`) |

---

## Origem, destino e ferramenta

| # | Origem | Destino | Ferramenta |
|---|---|---|---|
| **T1** | 8 provedores públicos (SIDRA/IBGE, BCB Olinda/SGS, Alpha Vantage, World Bank, DIEESE HTML, INMET API/BDMEP, Open-Meteo, NOAA) | Tabelas `<fonte>_resposta` no Delta (`data/parquet/<fonte>/`) | Python (`httpx`, `requests`, `deltalake`) + Dagster |
| **T2** | Payloads de T1 + WAL lógico do Postgres (`public`) | Tabelas Delta extraídas (`data/parquet/<fonte>/`) → `bronze.*` no DuckDB | `pandas`, `pyarrow`, `deltalake`, `loaders/load_*.py`, `cdc/transacional.py` |
| **T3** | `bronze.*` no DuckDB | Schema `silver` no DuckDB (`stg_*`, `int_*`, incluindo `int_clima__spi_mensal.py`) | `dbt-duckdb` + SciPy |
| **T4** | Schema `silver` | Schema `gold` no DuckDB (`dim_*`, `fct_*`) | `dbt-duckdb` (`models/marts/`) |
| **T5** | Schema `gold` (`fct_inflacao_mensal`, `fct_macroeconomia_mensal`, etc.) | `gold.fct_previsao_subitem` no DuckDB | `dbt-duckdb` Python (`fct_previsao_subitem.py`) + XGBoost |
| **T6** | Schema `gold` | Schema `serie` (`UNLOGGED`) no PostgreSQL local → Metabase | `reverse_etl/exportar_serie.py` + `scripts/metabase_painel.py` |
| **T7** | Schema `gold` (DuckDB) + `serie` (Postgres local) | 6 tabelas no Supabase → API FastAPI + Frontend Next.js + Felícia | `reverse_etl/publicar_site.py` (`site_supabase`) + Vercel |
| **T8** | SIDRA/IBGE + escrita do lojista + CSV de atacadista | PostgreSQL local (`public` e `atacado`) | `psycopg`, migrations SQL (`0001`–`0007`), `atacado/importar_tabela.py` |

## Transformações e modo de execução

| # | Transformações aplicadas | ETL ou ELT | Lote ou contínuo | Frequência |
|---|---|---|---|---|
| **T1** | **Nenhuma.** Grava payload exato com hash SHA-256 (`id_resposta`) | Extract + Load | Lote | Diária (BCB, Alpha Vantage, INMET, Open-Meteo), semanal (NOAA), mensal (IPCA, DIEESE, WB), trimestral (PIB) |
| **T2** | Parsing, tipagem, preservação de marcadores (`valor` nulo + `valor_bruto`), metadados `_fonte`/`_ingerido_em`; pseudonimização HMAC do CNPJ no CDC | **ELT** | Lote (horário no CDC) | Igual à T1 |
| **T3** | Limpeza, deduplicação de revisões, de-para de estações/polos, agregação mensal (`YYYY-MM-01`), médias móveis, anomalias e SPI-3 | **ELT** | Lote | Disparada pelo *upstream* (`analitico_job` / `dashboard_job`) |
| **T4** | Esquema estrela multifonte, SCD Tipo 2 (`dim_cesta_ipca_scd2`, `dim_produto_preco_scd2`), cálculo de juro real e salário real | **ELT** | Lote | Disparada por T3 |
| **T5** | Engenharia de features sem vazamento, treino do XGBoost único multi-praça, previsão de `t+1` e erro típico dos últimos 12 meses | **ELT / ML** | Lote | Mensal (dia 14 às 11h no `predicao_job`, ~5 min) |
| **T6** | Nenhuma transformação — cópia transacional `UNLOGGED` para isolar o escritor do DuckDB | — | Lote | Diária (`dashboard_job` às 20h30) ou completa (`analitico_job`) |
| **T7** | Serialização JSON dos dashboards por praça e dos gráficos; validação anti-preço (ADR 0004) e recusa de tabelas vazias; reescrita atômica | **Reverse ETL** | Lote | Ao final de `dashboard_job` e `predicao_job` |
| **T8** | Validação de FKs e restrições `CHECK`/`UNIQUE`; triggers de imutabilidade no histórico | **ETL** / Transacional | Lote (referência/atacado) · Contínuo (lojista) | Mensal (IPCA), diário (atacado), sob demanda (lojista) |

## Operação: atraso, responsável e detecção de falha

| # | Custo de 1 hora de atraso | Responsável | Como a equipe descobre que falhou |
|---|---|---|---|
| **T1** | **Baixo.** Séries oficiais são diárias ou mensais. *Exceção:* cota diária da Alpha Vantage (25 req./dia) | Trilha de Ingestão | Código de saída ≠ 0; asset vermelho no Dagster; 12 *asset checks* de frescura/volume (`checks.py`) |
| **T2** | **Baixo.** Raw já está salvo no Delta e reprocesso é local | Trilha de Ingestão | Exceção de esquema/parsing derruba o asset; `just bronze-*-checar` |
| **T3** | **Baixo→Médio.** Gold e vitrines ficam com a versão anterior | Trilha Analítica (dbt) | `dbt test` falha (unicidade, não nulo, integridade, faixas) e interrompe o *downstream* |
| **T4** | **Médio.** Métricas oficiais ficam defasadas em uma janela | Trilha Analítica (dbt) | `dbt test` nos *marts* + status do asset no Dagster |
| **T5** | **Baixo.** A previsão é mensal e o site mantém a última publicação válida | Trilha de Predição | `assert_fct_previsao_subitem_chave_unica` e `assert_fct_previsao_subitem_valida` no dbt |
| **T6** | **Médio.** Metabase continua exibindo a cópia anterior | Trilha de BI / Plataforma | Erro na transação de `exportar_serie.py`; data do último mês visível nos painéis |
| **T7** | **Médio.** Em falha, a transação faz rollback e o site continua no ar com a publicação anterior | Trilha Web / Plataforma | Erro em `site_supabase` / `publicar_site.py` (recusa tabela vazia ou coluna de preço); `Último mês` visível no site |
| **T8** | **Alto na escrita do lojista**; **baixo** na carga mensal/atacado | Trilha de Plataforma | Erro transacional/constraint no Postgres; `just verificar-carga` |
