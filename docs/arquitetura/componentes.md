# Componentes

As peças da plataforma, na ordem em que o dado as atravessa — da coleta nas origens até os painéis e o site em produção. As camadas analíticas estão em [Arquitetura Medallion](arquiteturaMedallion.md), o percurso em [Fluxo de Dados](fluxoDados.md) e o detalhamento da camada web em [Aplicação Web e Felícia](aplicacaoWeb.md).

## Clientes de origem (`src/inflatrack/clients/`)

**Papel:** extração — conversar com cada origem externa e devolver o payload bruto ou tabular sem gravar em disco nem em banco.

| Aspecto | Detalhe |
|---|---|
| Módulos | `sidra.py`, `pib.py`, `dolar_olinda.py`, `selic_sgs.py`, `alphavantage.py`, `worldbank.py`, `dieese.py`, `inmet.py`, `open_meteo.py`, `noaa.py` |
| Bibliotecas | `httpx`, `requests` |
| Autenticação | Apenas Alpha Vantage (`ALPHAVANTAGE_API_KEY`, cota gratuita de 25 req./dia) |
| Resiliência | Timeout explícito, validação de estrutura e exceções próprias por origem |
| Status | **Em uso** |

## Coletores Bronze e CDC (`src/inflatrack/bronze/`, `src/inflatrack/cdc/`)

**Papel:** aterrissagem imutável (Raw) e materialização estruturada em Delta Lake (Bronze).

| Aspecto | Detalhe |
|---|---|
| Módulos Bronze | `ipca.py`, `pib.py`, `dolar.py`, `selic.py`, `commodities.py`, `pib_internacional.py`, `salario_minimo.py`, `clima.py`, `enso.py` |
| Módulos CDC | `cdc/transacional.py` (slot lógico `pgoutput`, pseudonimização HMAC do CNPJ), `cdc/simular_mudancas.py` |
| Helper compartilhado | `src/inflatrack/common/bronze.py` (`gravar_resposta`, `acrescentar`, `substituir_particao`, `carregar_duckdb`) |
| Saída | Tabelas Delta Lake em `data/parquet/<fonte>/` (`<fonte>_resposta` + tabelas extraídas) |
| Status | **Em uso** |

## Loaders (`src/inflatrack/loaders/`)

**Papel:** espelhar as tabelas Delta da Bronze no schema `bronze.*` do DuckDB, sem acessar a internet nem aplicar regras de negócio.

| Aspecto | Detalhe |
|---|---|
| Módulos | `load_ipca.py`, `load_pib.py`, `load_dolar.py`, `load_selic.py`, `load_commodities.py`, `load_pib_internacional.py`, `load_salario_minimo.py`, `load_clima.py`, `load_enso.py`, `load_transacional.py` |
| DDLs de apoio | `scripts/sql/setup_duckdb_{clima,enso,salario_minimo}.sql` (aplicados por `scripts/init_db.py` ou pelos respectivos loaders) |
| Destino | `data/duckdb/inflatrack.duckdb` (`bronze.*`) |
| Status | **Em uso** |

## dbt (`dbt/`)

**Papel:** transformação analítica da Bronze em Silver, Gold e tabela de previsão, com testes integrados.

| Aspecto | Detalhe |
|---|---|
| Versão / Adapter | `dbt-core` + `dbt-duckdb` (`dbt_project.yml` e `profiles.yml` na raiz) |
| Modelos | 12 `staging/` (`silver`), 9 `intermediate/` (`silver`, incluindo `int_clima__spi_mensal.py`), 12 `marts/` (`gold`), 2 `semantic/` (`gold.sem_metricas_inflacao`, `gold.sem_recomendacao_reajuste`), 1 `predicao/` (`gold.fct_previsao_subitem.py`) |
| Seeds e Macros | 7 CSVs em `dbt/seeds/`; 2 macros em `dbt/macros/` (`gerar_schema_name.sql`, `colunas_clima_mensal.sql`) |
| Testes | 32 testes singulares em `dbt/tests/` + testes de schema e integridade em `_*__models.yml` |
| Status | **Em uso** (`just dbt`, `just dbt-test` e `dagster-dbt`) |

## DuckDB

**Papel:** banco analítico embarcado único ([ADR 0002](../adr/0002-duckdb-unico.md)).

| Aspecto | Detalhe |
|---|---|
| Arquivo | `data/duckdb/inflatrack.duckdb` |
| Schemas | `bronze` (loaders), `silver` e `gold` (dbt) |
| Concorrência | **Um escritor por vez**, serializado pelo pool `duckdb_writer` no Dagster; Metabase e site nunca abrem o arquivo |
| Inspeção local | `just duckdb-ui` (`scripts/duckdb_ui.py`, somente leitura em `http://localhost:4213`) |
| Status | **Em uso** |

## PostgreSQL local (`migrations/0001..0008`)

**Papel:** banco relacional transacional, base de preços de atacadista e vitrine de leitura do Metabase.

| Aspecto | Detalhe |
|---|---|
| Versão / Deploy | PostgreSQL 16.4 (`docker-compose.yml`, limite 2 GB, `wal_level=logical`) |
| Schemas | `public` (referência IPCA + OLTP do lojista), `serie` (cópia `UNLOGGED` da Gold e da camada semântica, com RLS em `serie.sem_recomendacao_reajuste`) e `atacado` (preços de atacadista — [ADR 0004](../adr/0004-preco-produto-so-relacional.md)) |
| Importador atacado | `src/inflatrack/atacado/importar_tabela.py` (`just atacado-importar` / `atacado_job`) |
| UI local | Adminer (`just db-ui`, `http://localhost:8080`, perfil `tools`) |
| Status | **Em uso** (RLS ativo em `serie.sem_recomendacao_reajuste` via migration `0008`) |

### Quando usar DuckDB vs PostgreSQL

| Situação | Banco |
|---|---|
| Aplicar reajuste, cadastrar produto/lojista ou importar preço de atacadista | PostgreSQL local (`public` / `atacado`) |
| Cruzamento analítico multifonte e treino do XGBoost | DuckDB (`silver` / `gold`) |
| Leitura do Metabase e `EXPLAIN (ANALYZE, BUFFERS)` | PostgreSQL local (`serie`) |
| Autenticação de usuários e dados servidos ao site público | Supabase (PostgreSQL gerenciado) |

## Dagster (`orchestration/`)

**Papel:** orquestração orientada a ativos de dados, partições, *retry* e frescura.

| Aspecto | Detalhe |
|---|---|
| Deploy local | `just orquestrador` (`http://localhost:3002`, histórico em `.dagster/`) |
| Jobs e Schedules | 16 jobs (incluindo `popular_banco_job`, `analitico_job`, `dashboard_job` e `predicao_job`) e 14 agendamentos (4 ativos por padrão) |
| Qualidade | 12 *asset checks* de frescura/volume (`orchestration/assets/checks.py`) + checks automáticos do `dagster-dbt` |
| Concorrência | Pool `duckdb_writer` com limite 1 |
| Status | **Em uso** |

## Predição e Notebooks (`src/inflatrack/predicao/`, `notebooks/`)

**Papel:** avaliação *walk-forward* dos modelos candidatos e geração mensal das previsões por praça e subitem.

| Aspecto | Detalhe |
|---|---|
| Módulos | `serie.py`, `modelos.py`, `walk_forward.py`, `escolha.py`, `aplicacao.py`, `exportar_graficos.py` |
| Notebooks | `notebooks/avaliacao_modelos.ipynb` e `notebooks/avaliacao_todas_pracas.ipynb` (`just modelo-notebook`) |
| Modelo em produção | **XGBoost único** sem clima, rodando via `dbt/models/predicao/fct_previsao_subitem.py` (`just previsao` / `predicao_job`) |
| Rastreamento | Gráficos e tabelas versionados em `docs/assets/e4/` e `docs/evidencias/e4/` (MLflow não foi adotado) |
| Status | **Em uso** |

## ETL Reverso (`src/inflatrack/reverse_etl/`)

**Papel:** distribuir os resultados prontos da Gold para os consumidores sem expor o arquivo DuckDB.

| Módulo | Destino | Consumidor |
|---|---|---|
| `exportar_serie.py` | Schema `serie` (`UNLOGGED`) do Postgres local | Metabase (`serie_postgres` / `dashboard_serie_postgres`) |
| `publicar_site.py` + `dashboard_site.py` | 6 tabelas no **Supabase** (transação única, com trava anti-preço do ADR 0004) | Backend FastAPI, site Next.js e Felícia (`site_supabase` / `just publicar-site`) |

## Metabase (BI interno)

**Papel:** painéis internos de gestão e validação do clima.

| Aspecto | Detalhe |
|---|---|
| Deploy | Docker Compose, perfil `bi` (`metabase` + `metabase-db`, porta `3001`) |
| Entrada | Exclusivamente schema `serie` do Postgres local via usuário somente-leitura `metabase_painel` |
| Versionamento | `scripts/sql/metabase/` (`painel.toml` com 7 perguntas + `painel_clima.toml` com 7 perguntas), recriados por `just metabase-painel` / `just painel-up` |
| Status | **Em uso** |

## Aplicação Web e Assistente Felícia (`web/`)

**Papel:** interface pública para o lojista consultar inflação, simular reajustes com a previsão do XGBoost e conversar com a assistente **Felícia**.

| Peça | Caminho / Tecnologia | Hospedagem | Status |
|---|---|---|---|
| **Frontend** | `web/frontend/` (Next.js 16.4, React 19, Tailwind v4, Recharts, `proxy.ts`, rewrite `/api/*`) | Vercel ([inflatrack.vercel.app](https://inflatrack.vercel.app/)) | **Em produção** |
| **Backend API** | `web/backend/` (FastAPI, SQLAlchemy, `psycopg` 3, `httpx`, migrations Supabase `001`–`004`) | Vercel (Python serverless) | **Em produção** |
| **Assistente Felícia** | `web/backend/chat.py` + `web/frontend/app/felicia-chat.tsx` (chamada direta ao proxy LiteLLM `gpt-5.4-mini`, 3 ferramentas, histórico no navegador) | Via Backend API + Proxy LiteLLM | **Em produção** |
| **Banco e Auth Web** | Supabase (Auth + Postgres com `public.users` e 6 tabelas publicadas) | Supabase Cloud | **Em produção** |

## Documentação e Automação

- **MkDocs Material (`mkdocs.yml`, `docs/`):** site estático publicado no GitHub Pages via `.github/workflows/docs.yml`, validado por `just docs-build` (`mkdocs build --strict`).
- **`just` + `uv` + `ruff` + `pytest`:** automação (`justfile`), lockfile reproduzível (`uv.lock`) e gate de qualidade (`just check`).
- **Configuração (`.env`):** credenciais e URLs fora do Git (`.env.example`, `web/backend/.env.example`, `web/frontend/.env.example`).
