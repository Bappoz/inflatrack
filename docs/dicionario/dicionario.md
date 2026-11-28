# Dicionário de Dados

## Visão Geral

O dicionário do InflaTrack descreve os dados em dois níveis complementares: uma **visão conceitual e por domínio** aqui no MkDocs e o **esquema físico completo** gerado pelo dbt docs.

| Nível | Onde | O que traz |
|---|---|---|
| **Conceitual (MkDocs)** | uma página por domínio/fonte | entidades, chaves, decisões de modelagem e exemplos de uso |
| **Físico (dbt docs)** | `uv run dbt docs generate` | colunas, tipos exatos, testes e grafo de linhagem de cada modelo |

## Organização por Camada

O dado analítico percorre as camadas da [Arquitetura Medallion](../arquitetura/arquiteturaMedallion.md):

1. **Raw (Delta Lake `<fonte>_resposta`):** payload original da origem com SHA-256, imutável
2. **Bronze (Delta Lake → DuckDB `bronze.*`):** dados extraídos e tipados por fonte, preservando marcadores e rastreabilidade
3. **Silver (`dbt`, schema `silver.*`):** 12 views `stg_*` e 9 modelos `int_*` no grão mensal (`mes_referencia = YYYY-MM-01`)
4. **Gold e Predição (`dbt`, schema `gold.*`):** 12 tabelas dimensionais/fato (com SCD Tipo 2) + `gold.fct_previsao_subitem` (XGBoost mensal)

Em paralelo operam:
- **PostgreSQL local:** `public` (OLTP do lojista + referência IPCA), `serie` (vitrine `UNLOGGED` lida pelo Metabase) e `atacado` (preços de atacadistas só no relacional — [ADR 0004](../adr/0004-preco-produto-so-relacional.md));
- **Supabase (produção do site):** `public.users` + 6 tabelas publicadas atomicamente para o site na Vercel e a assistente Felícia.

<div class="diagrama">
--8<-- "docs/assets/diagramas/dicionario-visao-geral.svg"
</div>

## Domínios e Tabelas

| Domínio / Fonte | Principais tabelas e modelos atuais | Onde vive |
|---|---|---|
| [SIDRA/IBGE (IPCA e INPC)](sidra.md) | `observacao`, `classificacao_versao`; `bronze.ipca_*`; `silver.int_ipca__mensal`; `gold.dim_cesta_ipca_scd2`, `gold.dim_localidade`, `gold.dim_calendario`, `gold.fct_inflacao_mensal` | Postgres (`public`, `serie`) + DuckDB |
| [Transacional (Lojista)](transacional.md) | `lojista`, `produto`, `reajuste`, `reajuste_custo`, `venda_mensal`, `produto_preco_atual`; `bronze.transacional_mudanca` (CDC sem CNPJ); `gold.dim_produto_preco_scd2`, `gold.fct_reajuste_lojista` | Postgres (`public`, `serie`) + DuckDB |
| [Preços de Atacadista](atacado.md) | `atacado.fornecedor`, `atacado.produto`, `atacado.preco`, `atacado.preco_atual` | Postgres local (`atacado` — só relacional) |
| [Macroeconomia (Dólar e Selic)](macroeconomia.md) | `bronze.dolar_boletim`, `bronze.selic_taxa`; `silver.int_macroeconomia__mensal`; `gold.fct_macroeconomia_mensal` | DuckDB + Postgres (`serie`) |
| [Commodities e Energia](commodities.md) | `bronze.commodities_cotacao`; `silver.stg_commodities__cotacao`, `silver.int_commodities__mensal`, `silver.seed_commodity_catalogo` | DuckDB |
| [PIB e Setores (SIDRA 1846)](pib.md) | `bronze.pib_valor`; `silver.stg_pib__valor`, `silver.int_pib__mensal`, `silver.seed_pib_setor_catalogo` | DuckDB |
| [PIB da China](pib_china.md), [EUA](pib_usa.md) e [Rússia](pib_russia.md) | `bronze.pib_internacional_indicador`; `silver.stg_pib_internacional__indicador`; `gold.fct_pib_internacional_anual` | DuckDB |
| [Salário Mínimo (DIEESE)](salario_minimo.md) | `bronze.salario_minimo_mes`; `silver.int_salario_minimo__mensal`; `gold.fct_salario_minimo_mensal` | DuckDB + Postgres (`serie`) |
| [Dados do Clima (INMET + Open-Meteo)](clima.md) | `bronze.clima_{estacao,medicao,medicao_provisoria}`; `silver.int_clima_{anomalia,spi}_mensal`; `gold.fct_clima_mensal`, `gold.fct_clima_polo_mensal` | DuckDB + Postgres (`serie`) |
| [El Niño / La Niña (RONI)](enso.md) | `bronze.enso_roni`; `silver.stg_enso__roni`; `gold.fct_enso_mensal` | DuckDB + Postgres (`serie`) |
| [Previsão e Publicação Web (Supabase)](supabase.md) | `gold.fct_previsao_subitem`; no Supabase: `public.users`, `previsao_subitem`, `subitem`, `uf_praca`, `resumo_subitem`, `painel_grafico`, `dashboard_localidade` | DuckDB (`gold`) + Supabase |

A caracterização operacional das fontes (volume, frequência e restrições) fica em [Catálogo de Fontes](../arquitetura/fonteDados.md).

## Dimensões Compartilhadas

- **Tempo (`gold.dim_calendario`)** — `mes_referencia` (1º dia do mês, `DATE 'YYYY-MM-01'`) é a chave que junta todas as fontes mensais
- **Cesta do IPCA (`gold.dim_cesta_ipca_scd2`)** — código natural do subitem com histórico SCD Tipo 2 de nomes, hierarquia e revisões de POF
- **Localidade (`gold.dim_localidade`)** — Brasil + 16 regiões metropolitanas/capitais medidas pelo IPCA

## dbt docs

Para inspecionar o catálogo físico completo gerado a partir dos modelos e arquivos `_*__models.yml`:

```bash
uv run dbt docs generate
uv run dbt docs serve
```
