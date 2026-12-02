# Stack tecnológica e fronteiras da plataforma

- **Status:** registro da stack em uso (atualizado na E4)
- **Data:** 2026-10-18
- **Atualizado em:** 2026-12-01

> Esta página organiza as justificativas tecnológicas de toda a plataforma (pipeline de dados,
> modelagem preditiva e aplicação web). As decisões individuais formalizadas ficam nos ADRs
> (`0001` a `0006`).

## Contexto

O InflaTrack combina três cargas com requisitos distintos:
1. **Séries públicas analíticas**, ingeridas em lote, preservadas com histórico imutável e cruzadas em SQL para BI e previsão.
2. **Dados operacionais e preços de produtos**, que exigem integridade relacional, transações e isolamento de privacidade (sem passar pelo Lakehouse, conforme o [ADR 0004](../adr/0004-preco-produto-so-relacional.md)).
3. **Aplicação web pública com assistente de IA**, hospedada em ambiente serverless gratuito (Vercel + Supabase), desacoplada do ambiente local de processamento.

## Decisões em uso

### Pipeline de dados e modelagem analítica

| Tecnologia | Papel e justificativa | Estado e custo conhecido |
|---|---|---|
| **Python 3.12** | Runtime único para clientes HTTP, ingestão Delta, loaders, CDC, predição, Dagster e backend web. | Em uso. Clientes ainda misturam `httpx` e `requests` (consolidar em `httpx` é melhoria opcional). |
| **PostgreSQL 16.4** | Banco relacional local (`migrations/0001..0008`) com 3 schemas: `public` (OLTP do lojista + referência IPCA), `serie` (vitrine `UNLOGGED` lida pelo Metabase, incluindo camada semântica) e `atacado` (preços de atacadista). Roda com `wal_level=logical` para o CDC (`pgoutput`). | Em uso via Docker Compose. RLS multi-tenant por `id_lojista` ativo em `serie.sem_recomendacao_reajuste` (`migrations/0008_serie_semantica.sql`). |
| **DuckDB** | Banco analítico embarcado (`data/duckdb/inflatrack.duckdb`) com schemas `bronze`, `silver` e `gold` ([ADR 0002](../adr/0002-duckdb-unico.md)). Permite `JOIN` multifonte sem operar servidor OLAP separado. | Em uso. Aceita um único processo escritor por vez; serializado pelo pool `duckdb_writer` no Dagster. |
| **Delta Lake sobre Parquet** | Formato da camada Bronze em `data/parquet/<fonte>/`. Registra commits/versões sobre Parquet e guarda o payload bruto com SHA-256 em `<fonte>_resposta`. | Em uso em todas as fontes. Artefatos legados `.html.gz`/`.parquet` sobram apenas no salário mínimo por compatibilidade E1. |
| **PyArrow + pandas** | Intercâmbio tabular entre coletores, Delta Lake, DuckDB e treino do modelo. | Em uso. |
| **dbt-core + dbt-duckdb** | 36 modelos versionados (`staging`, `intermediate`, `marts` com SCD2, `semantic` e `predicao`), 7 seeds, 2 macros e 337 testes analíticos de unicidade, integridade e negócio. | Em uso. Dois modelos rodam em Python dentro do processo dbt (`int_clima__spi_mensal.py` e `fct_previsao_subitem.py`). Exige `dbt parse` após mudar `.yml`. |
| **Dagster + dagster-dbt** | Orquestração orientada a ativos: 16 jobs, 14 agendamentos, partições (mês no SIDRA, ano no PIB), *retry* com backoff, pool `duckdb_writer` e 12 *asset checks* de frescura/volume. | Em uso. 4 agendamentos (SIDRA + `dashboard_job`) iniciam ativos; os demais iniciam desligados para proteger cotas externas. |
| **SciPy** | Cálculo do índice de seca SPI-3 (`scipy.stats.gamma` e `scipy.stats.norm`) em `src/inflatrack/common/spi.py`. | Em uso em `int_clima__spi_mensal.py`. |
| **XGBoost + Jupyter + Matplotlib** | Avaliação *walk-forward* (36 meses, 478 subitens × 17 praças em `notebooks/`) e previsão mensal em produção (`gold.fct_previsao_subitem`, XGBoost único sem clima). | Em uso desde a E4 (`pyproject.toml`). |
| **Metabase** | Painéis internos versionados em `scripts/sql/metabase/` (`painel.toml` e `painel_clima.toml`). Lê apenas `serie` no Postgres local com usuário somente-leitura (`metabase_leitor`). | Em uso via perfil `bi` do Docker Compose (`just painel-up`). |

### Aplicação web, publicação e assistente (E4)

| Tecnologia | Papel e justificativa | Estado e custo conhecido |
|---|---|---|
| **Supabase (Auth + Postgres)** | Banco gerenciado de produção do site: autentica usuários (`auth.users` sincronizado com `public.users`) e armazena as 6 tabelas pré-calculadas publicadas pelo pipeline local (`003` e `004`). | Em uso. Publicação transacional via `just publicar-site` (`prepare_threshold=None` para compatibilidade com o transaction pooler). |
| **FastAPI + SQLAlchemy + psycopg 3** | API REST leve em `web/backend/` (auth por cookies `HttpOnly`, dashboard, simulador de reajuste, destaques e `/chat`). Sem dependência do pacote `inflatrack`. | Em produção na Vercel (`web/backend/vercel.json`). Usa `NullPool` para serverless. |
| **Next.js 16 + React 19 + Tailwind v4 + Recharts** | Interface web do lojista em `web/frontend/`: login, cadastro, dashboard em 4 abas, simulador de reajuste e chat da Felícia. Faz rewrite `/api/* → BACKEND_URL` para manter cookies no mesmo domínio. | Em produção na Vercel ([inflatrack.vercel.app](https://inflatrack.vercel.app/)). |
| **Proxy LiteLLM (via `httpx`)** | Assistente conversacional **Felícia** chamando `/v1/chat/completions` (formato OpenAI, modelo padrão `gpt-5.4-mini`) com laço de até 5 rodadas de ferramentas e histórico das 10 últimas mensagens mantido no navegador. | Em produção. Substituiu Google ADK + biblioteca `litellm` (~245 MB) para caber em serverless e eliminar estado em memória. |

### Ferramental de engenharia e documentação

| Tecnologia | Papel | Estado |
|---|---|---|
| **Docker Compose + Adminer** | Postgres local, Metabase e inspeção visual (`just db-ui`). | Em uso (ambiente local). |
| **uv + just + Ruff + pytest** | Ambiente reproduzível (`uv.lock`), comandos canônicos (`justfile`), lint/formatação e testes em pirâmide. | Em uso. |
| **MkDocs Material** | Site estático de documentação no GitHub Pages com validação `--strict`. | Em uso (`.github/workflows/docs.yml`). |

## Itens consolidados no fechamento da E4 e evoluções futuras

| Item | Por que aparece no plano | Situação atual |
|---|---|---|
| **Camada semântica no dbt (`dbt/models/semantic/`)** | Centralizar fórmulas das perguntas de gestão (`gold.sem_*`) fora dos `.sql` do Metabase. | **Entregue** (`sem_metricas_inflacao` para P1–P4 e `sem_recomendacao_reajuste` para P5, com testes E2E em `tests/e2e/test_camada_semantica.py`). |
| **RLS por lojista no Postgres local** | Isolar linhas por `id_lojista` para consumo multi-tenant na vitrine `serie`. | **Entregue na camada semântica** (`migrations/0008_serie_semantica.sql` com RLS ativo em `serie.sem_recomendacao_reajuste` para `lojista_app`). Extensão às tabelas brutas de `public.*` e `serie.fct_reajuste_lojista` fica como evolução futura caso aplicações multi-tenant passem a lê-las diretamente. |
| **Governança / LGPD (`docs/governanca/`) e CI (`.github/workflows/ci.yml`)** | Formalizar catálogo/linhagem/LGPD e rodar testes automaticamente em PRs. | **Entregue** (`docs/governanca/`, `.github/workflows/ci.yml` com 4 jobs e `scripts/verificar_clone_limpo.sh`). |

## Alternativas consideradas e descartadas

- **Google ADK + biblioteca `litellm` no backend:** descartados na preparação do deploy na Vercel pelo tamanho instalado (~245 MB) e pelo `InMemorySessionService` incompatível com serverless; substituídos por chamadas diretas via `httpx` ao proxy LiteLLM com histórico no navegador.
- **`public.recomendacao_reajuste` local + `pgvector`:** substituídos na E4 pela publicação de `previsao_subitem` no Supabase + tradução em R$ sob demanda no site/Felícia (sem gravar preços do lojista) e busca por texto + sinônimos na Felícia.
- **MLflow:** não adotado; a reprodutibilidade da avaliação preditiva foi mantida com notebooks versionados (`notebooks/`) executados via `just modelo-notebook` e gráficos exportados em `docs/assets/e4/`.
- **Streamlit + Plotly:** descartados em favor de **Metabase** (BI interno) e **Next.js + Recharts** (aplicação web para o lojista).
- **Airflow no lugar de Dagster:** não escolhido porque o pipeline é orientado a ativos de dados, partições e frescura.
- **Debezium + Kafka para CDC:** descartados pelo overhead operacional e de memória (limite de 2 GB no Compose) frente ao volume baixo do OLTP — ver [ADR 0005 (CDC × lote)](../adr/0005-cdc-vs-lote.md).
- **Conectar Metabase ou site ao arquivo DuckDB:** rejeitado porque qualquer leitor externo trava escritas do dbt e dos loaders no DuckDB ([ADR 0002](../adr/0002-duckdb-unico.md)).
