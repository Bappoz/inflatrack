# Cronograma

Acompanhamento de marcos e entregas do Squad Tio IPCA (Banco de Dados 2 — Engenharia de Software, FCTE/UnB).

---

## Objetivo

Registrar os principais marcos atingidos, decisões arquiteturais consolidadas e evolução do projeto ao longo das entregas **E1** a **E4**. Os registros individuais detalhados ficam nos diários em `docs/diario/`.

---

## Registro por Marco / Período

### Semana 1 (08/09/2026) — Base do projeto e IPCA/INPC

- Estruturação inicial do repositório com Docker Compose, PostgreSQL 16, `uv` e `just`.
- Modelagem inicial do esquema físico com migrations versionadas (`0001`–`0003`).
- Implementação do cliente ELT para o SIDRA/IBGE com suporte ao formato compacto `/f/c/h/n`.
- Caracterização das 5 fontes do IPCA/INPC (volume, restrições de rede, heterogeneidade da cesta) — ver [Evidências E1](../evidencias/evidencias.md).
- Abertura do [ADR 0001](../arquitetura.md).

### Semana 2 (14/09/2026) — Primeira carga real no PostgreSQL

- Primeira subida real do Postgres (`just up`) com migrations aplicadas do zero.
- Correção de dois bugs na carga do IPCA (`create temp table ... including identity` e tradução do `D4C` interno do SIDRA para o código natural da cesta).
- Primeira carga de amostra validada contra a API (64.860 linhas do agregado 7060, mai–jul/2026).

### Semanas 3–4 (22–28/09/2026) — MkDocs e expansão das fontes (E1)

- Configuração do MkDocs Material com deploy automático no GitHub Pages (`.github/workflows/docs.yml`).
- Adição das demais fontes públicas: Commodities/Energia (Alpha Vantage), Dólar PTAX (BCB/Olinda), Selic (BCB/SGS), PIB e Setores (SIDRA 1846), PIB da China (World Bank), Salário Mínimo (DIEESE) e Clima (INMET).
- Publicação dos [ADR 0002](../adr/0002-duckdb-unico.md) (DuckDB único) e [ADR 0003](../adr/0003-bcb-macro.md) (séries macro diárias).

### Semanas 6–8 (11–18/10/2026) — Entrega 2 (Camada Bronze em Delta Lake e Dagster)

- Adoção do **Delta Lake sobre Parquet** (`deltalake` + `pyarrow`) com tabela `<fonte>_resposta` (SHA-256) e tabelas extraídas idempotentes em todas as fontes, além da inclusão de PIB dos EUA e PIB da Rússia.
- Introdução do **Dagster** para orquestração de ativos, partições e *retry*.
- Registro das evidências por fonte em [`docs/evidencias/e2/`](../evidencias/e2/index.md) e fechamento da tag `Entrega-2`.

### Semanas 10–13 (29/10 – 12/11/2026) — Entrega 3 (Silver, Gold, CDC, Metabase e Clima BDMEP)

- Reorganização do pacote `src/inflatrack/` (`common/`, `clients/`, `bronze/`, `loaders/`, `cdc/`, `reverse_etl/`) e pirâmide de testes (`tests/unit`, `integration`, `orchestration`, `e2e`).
- Implementação do **dbt-duckdb**: Silver (`staging` + `intermediate` mensal em `mes_referencia = YYYY-MM-01`) e Gold (esquema estrela com SCD Tipo 2 em `dim_cesta_ipca_scd2` e `dim_produto_preco_scd2`, `fct_inflacao_mensal`, `fct_reajuste_lojista`, `fct_macroeconomia_mensal`, `fct_salario_minimo_mensal`, `fct_pib_internacional_anual`).
- **CDC lógico (`pgoutput`)** do PostgreSQL do lojista sem vazamento de CNPJ (HMAC-SHA256), registrado no [ADR 0005 (CDC × lote)](../adr/0005-cdc-vs-lote.md), e vitrine `serie` (migration `0005`, tabelas `UNLOGGED`) com validação `EXPLAIN (ANALYZE, BUFFERS)`.
- Painel versionado no **Metabase** (`scripts/sql/metabase/`, `just painel-up`), `popular_banco_job` e *asset checks* de frescura/volume em todas as fontes.
- **Pós-release E3 (11–12/11):** substituição da rota desativada do INMET pelos pacotes anuais do **BDMEP** desde 2006 + clima provisório **Open-Meteo** + 14 polos agrícolas + índice de seca **SPI-3** (SciPy) + **RONI/ENSO** (NOAA), chegando à Gold (`fct_clima_mensal`, `fct_clima_polo_mensal`, `fct_enso_mensal`) e à migration `0006_serie_clima.sql`. Ver [Release Notes E3](../evidencias/e3/release_notes.md) e [Carga do BDMEP](../evidencias/e3/clima_bdmep.md).

### Semanas 14–16 (19–28/11/2026) — Entrega 4 (Preços Atacado, XGBoost, Supabase, Site e Felícia)

- **[ADR 0004](../adr/0004-preco-produto-so-relacional.md) e migration `0007_preco_atacadista.sql`:** preços de produto mantidos exclusivamente no banco relacional (`schema atacado`), sem passar pela Bronze/Silver/Gold; importador CSV e `atacado_job`.
- **Avaliação preditiva em *walk-forward* (36 meses):** comparação entre ingênuas, regressões linear/logarítmica e XGBoost em 45 subitens e depois em **todos os 478 subitens × 17 localidades** (`notebooks/avaliacao_modelos.ipynb` e `notebooks/avaliacao_todas_pracas.ipynb`). Escolha do **XGBoost único sem clima** (+28,9% sobre a ingênua) — ver [Avaliação em todas as praças](../evidencias/e4/avaliacao_todas_pracas.md).
- **Aplicação e publicação no Supabase:** modelo dbt Python `gold.fct_previsao_subitem`, publicador transacional de 6 tabelas (`publicar_site.py`, `web/backend/migrations/003` e `004`) e jobs `predicao_job` e `dashboard_job` terminando em `site_supabase`.
- **Site Web e Assistente Felícia (`web/`):** frontend Next.js 16 (login, cadastro, dashboard em 4 abas, simulador de reajuste e chat flutuante) + backend FastAPI lendo exclusivamente o Supabase + Felícia falando direto com proxy LiteLLM (remoção do Google ADK, histórico de 10 mensagens no navegador) + configuração de deploy na **Vercel** (`https://inflatrack.vercel.app/`).
- **Pendências finais para fechamento da E4:** camada semântica no dbt (`dbt/models/semantic/`), RLS por lojista no Postgres local, documentação de governança/LGPD (`docs/governanca/`), diários de bordo restantes, Release Notes E4 e fechamento dos benchmarks/ADRs.
