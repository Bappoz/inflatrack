# Fluxo de Dados

Do dado de origem ao consumo interno (Metabase) e ao lojista (site na Vercel + Felícia). As camadas analíticas estão em [Arquitetura Medallion](arquiteturaMedallion.md), as peças em [Componentes](componentes.md), a aplicação web em [Aplicação Web e Felícia](aplicacaoWeb.md) e o detalhe de cada etapa em [Contrato das Etapas](../pipeline/contratoEtapas.md).

<div class="diagrama">
--8<-- "docs/assets/diagramas/fluxo-dados.svg"
</div>

> **Nota sobre o diagrama acima:** o SVG representa o núcleo do fluxo Medallion da E3. Na E4 foram acrescentadas as frentes de preços de atacadista (só no Postgres `atacado`), a previsão mensal em `gold.fct_previsao_subitem` e a publicação transacional no Supabase para o site Next.js/FastAPI + Felícia (fluxo completo em [Aplicação Web e Felícia](aplicacaoWeb.md)).

## O percurso, etapa por etapa

1. **Extração (`src/inflatrack/clients/`)** — cada cliente HTTP (`sidra`, `pib`, `dolar_olinda`, `selic_sgs`, `alphavantage`, `worldbank`, `dieese`, `inmet`, `open_meteo`, `noaa`) fala com uma origem e devolve o payload sem regras de negócio.
2. **Raw + Bronze (`src/inflatrack/bronze/` e `cdc/`)** — cada coletor grava a resposta original (com hash SHA-256) na tabela `<fonte>_resposta` do Delta Lake e escreve as tabelas extraídas tipadas em `data/parquet/<fonte>/`. O CDC lógico (`cdc/transacional.py`) lê o slot `pgoutput` do Postgres (`public.*`), remove `cnpj` (HMAC-SHA256) e `nome_fantasia` e grava em `data/parquet/transacional/mudanca/`.
3. **Carga na Bronze do DuckDB (`src/inflatrack/loaders/`)** — os loaders espelham o Delta Lake em `bronze.*` no arquivo `data/duckdb/inflatrack.duckdb` (pool `duckdb_writer`, um escritor por vez).
4. **Silver (`dbt/models/staging/` e `intermediate/`)** — o dbt limpa marcadores, deduplica revisões, aplica o de-para de estações/polos, calcula SPI-3 (`int_clima__spi_mensal.py`) e consolida todas as fontes no grão mensal (`mes_referencia = YYYY-MM-01`). Dólar e Selic entram com os dias úteis publicados (ver [ADR 0003](../adr/0003-bcb-macro.md)).
5. **Gold e Predição (`dbt/models/marts/` e `predicao/`)** — materializa dimensões (com SCD Tipo 2 em `dim_cesta_ipca_scd2` e `dim_produto_preco_scd2`), fatos de inflação, lojista, macroeconomia, salário mínimo, PIB internacional, clima e ENSO, além da tabela preditiva mensal **`gold.fct_previsao_subitem`** (modelo XGBoost único treinado em todas as 17 praças).
6. **Consumo interno (`serie` → Metabase)** — os ativos `serie_postgres` (completo) e `dashboard_serie_postgres` (4 tabelas centrais de inflação) copiam a Gold para tabelas `UNLOGGED` no schema `serie` do PostgreSQL local, lido pelo Metabase com usuário somente-leitura (`metabase_leitor`).
7. **Consumo do lojista (`site_supabase` → Vercel + Felícia)** — o ativo `site_supabase` (`reverse_etl/publicar_site.py`, acionado ao final de `predicao_job` e `dashboard_job`) publica atomicamente 6 tabelas no **Supabase** (`previsao_subitem`, `subitem`, `uf_praca`, `resumo_subitem`, `painel_grafico`, `dashboard_localidade`). O backend FastAPI lê exclusivamente o Supabase e atende o frontend Next.js e a assistente **Felícia**.

Em paralelo, o **PostgreSQL local** mantém:
- o schema **`public`** (OLTP do lojista com `lojista`, `produto`, `reajuste`, `reajuste_custo`, `venda_mensal` e referência do IPCA);
- o schema **`atacado`** (`migrations/0007_preco_atacadista.sql`), que recebe tabelas de preços de atacadistas direto por CSV (`just atacado-importar` / `atacado_job`), **sem nunca entrar na Bronze, Silver, Gold ou Supabase** ([ADR 0004](../adr/0004-preco-produto-so-relacional.md)).

## Cadência e agendamentos no Dagster

| Fonte / Job | Chega | Partição | Agendamento (`orchestration/schedules.py`) | Status inicial |
|---|---|---|---|---|
| SIDRA (`ipca_job`, `inpc_job`, `ipca_indice_job`) | Mensal (dias 9 a 12) | Mensal | Dias 9 a 13, 10h (`America/Sao_Paulo`), com releitura de 3 meses | **Ativo (`RUNNING`)** |
| Dashboard e publicação (`dashboard_job`) | Diária | — | Todos os dias às 20h30 (atualiza Gold de inflação, `serie` e `site_supabase`) | **Ativo (`RUNNING`)** |
| Previsão e publicação (`predicao_job`) | Mensal | — | Dia 14 às 11h (após janela do IPCA: `fct_previsao_subitem` + `site_supabase`) | Desligado (`STOPPED`) |
| SIDRA 1846 (`pib_job`) | Trimestral | Anual | Diário às 9h nos meses de divulgação (mar, jun, set, dez) | Desligado (`STOPPED`) |
| BCB Dólar e Selic (`macro_job`) | Diária (dias úteis) | — | Seg a sex às 19h (após fechamento do BCB) | Desligado (`STOPPED`) |
| Alpha Vantage (`commodities_job`) | Diária / mensal | — | 1×/dia às 8h (9 das 25 req./dia) | Desligado (`STOPPED`) |
| INMET + Open-Meteo (`clima_job`) | Diária | — | 1×/dia às 7h (catálogo + pacotes BDMEP alterados + Open-Meteo até ontem) | Desligado (`STOPPED`) |
| NOAA RONI (`enso_job`) | Mensal | — | Segundas às 9h | Desligado (`STOPPED`) |
| DIEESE (`dieese_job`) | Mensal | — | Dia 5 às 9h | Desligado (`STOPPED`) |
| World Bank (`pib_internacional_job`) | Anual | — | Dia 1 de cada mês às 9h (detecta revisões) | Desligado (`STOPPED`) |
| CDC Lojista (`transacional_job`) | Contínua | — | De hora em hora (`0 * * * *`) | Desligado (`STOPPED`) |
| Atacado (`atacado_job`) | Lote CSV | — | 1×/dia às 6h (só Postgres `atacado`) | Desligado (`STOPPED`) |
| Consolidação completa (`analitico_job`) | Sob demanda | — | Manual (cargas IPCA/PIB + toda Silver/Gold + `serie_postgres`) | Manual |

Detalhes operacionais em [Orquestração (Dagster)](../pipeline/orquestracao.md).

!!! note "Escritor único no DuckDB"
    O DuckDB aceita um escritor por arquivo por vez. O Dagster serializa todos os ativos que abrem o DuckDB no pool `duckdb_writer` (limite 1). Nem o Metabase nem o site web abrem o arquivo `.duckdb`.
