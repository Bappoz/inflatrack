# Onboarding

Guia para subir o ambiente local do **InflaTrack** (pipeline de dados, painéis e aplicação web) a partir de um clone limpo.

## Pré-Requisitos

- **Docker Compose v2** — PostgreSQL 16 (OLTP do lojista, referência do IPCA, `atacado` e vitrine `serie`), Adminer e Metabase.
- **Python 3.12+** e [`uv`](https://docs.astral.sh/uv/) — gerencia o ambiente a partir de `pyproject.toml` e `uv.lock`.
- [`just`](https://just.systems) — executor das receitas canônicas (`justfile`).
- **Node.js 20+** — apenas para rodar o frontend web (`web/frontend/`).
- **Chave gratuita da [Alpha Vantage](https://www.alphavantage.co/support/#api-key)** — necessária apenas para coletar commodities (cota de 25 requisições/dia; cada coleta completa consome 9).

---

## Variáveis de ambiente

O `justfile` carrega o `.env` da raiz automaticamente (`set dotenv-load := true`). O arquivo não é versionado — copie o modelo:

```bash
cp .env.example .env
```

| Variável | Para que serve | Padrão |
|---|---|---|
| `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB` | Credenciais do Postgres local (Compose e ingestão) | `inflatrack` |
| `POSTGRES_HOST`, `POSTGRES_PORT` | Endereço do Postgres local visto pelos scripts Python | `localhost`, `5432` |
| `DAGSTER_PORT` | Porta da interface do Dagster (`just orquestrador`) | `3002` |
| `ADMINER_PORT` | Porta da interface Adminer (`just db-ui`) | `8080` |
| `CDC_CHAVE_PSEUDONIMO` | Chave HMAC-SHA256 que pseudonimiza o CNPJ no CDC (LGPD) | `troque-esta-chave-em-cada-ambiente` |
| `ALPHAVANTAGE_API_KEY` | Autentica a coleta de commodities e energia | _(vazio — obrigatório para commodities)_ |
| `SUPABASE_DB_URL` | Connection string do Supabase (Session/Transaction pooler) usada por `just publicar-site` e `site_supabase` | _(vazio — obrigatório para publicar no site)_ |
| `METABASE_PORT`, `METABASE_DB_PASSWORD` | Porta do Metabase e senha do banco interno do Metabase | `3001`, `metabase` |
| `METABASE_EMAIL`, `METABASE_SENHA` | Login administrativo do Metabase usado por `just metabase-painel` | _(vazio)_ |
| `METABASE_PG_USER`, `METABASE_PG_PASSWORD` | Usuário somente-leitura (`metabase_leitor`) criado no Postgres para o Metabase ler apenas `serie` | `metabase_painel`, `troque-esta-senha` |

Para a aplicação web (`web/backend/` e `web/frontend/`), existem modelos separados: `web/backend/.env.example` e `web/frontend/.env.example`.

---

## Subir o pipeline do zero

```bash
git clone https://github.com/Bappoz/inflatrack.git && cd inflatrack
cp .env.example .env
uv sync --all-groups    # dependências de produção, dev e docs
just up                 # sobe o Postgres 16 e aplica migrations/0001..0008 na primeira subida
```

> Em um volume já existente do Postgres, migrations novas não rodam sozinhas: use `just migrar <arquivo>.sql` (ex.: `just migrar 0007_preco_atacadista.sql` e `just migrar 0008_serie_semantica.sql`).

### Caminho recomendado (via Dagster)

```bash
just orquestrador       # interface em http://localhost:3002
```

1. Lance **`popular_banco_job`** para preencher a Bronze de todas as fontes (incluindo o histórico completo do IPCA/INPC e o atacadista de exemplo; num clone limpo leva ~30 min por causa do SIDRA).
2. Para dados demonstrativos na P5 (lojista), rode `just simular-cdc` e depois o **`transacional_job`**.
3. Lance **`analitico_job`** (cargas do IPCA/PIB no DuckDB, `dbt build` completo e cópia da Gold para o schema `serie`).
4. Suba o Metabase e recrie o painel versionado:

```bash
just painel-up          # sobe Metabase em http://localhost:3001 e recria o painel
```

5. Para gerar a previsão mensal do XGBoost e publicar as 6 tabelas no Supabase do site:

```bash
just previsao           # materializa gold.fct_previsao_subitem (~5 min)
just publicar-site      # publica no Supabase numa transação (exige SUPABASE_DB_URL)
```

---

## Carregando fontes isoladamente (caminho manual)

Cada fonte tem receitas próprias no `justfile`. Fontes analíticas vão para Delta Lake → DuckDB e não exigem Postgres (exceto IPCA, CDC e atacado):

| Fonte | Comando principal | Destino | Observação |
|---|---|---|---|
| [IPCA/INPC](../fontes/sidra.md) (amostra) | `just seed-amostra` | Delta + Postgres | 3 meses do agregado 7060 (teste rápido) |
| [IPCA/INPC](../fontes/sidra.md) (completo) | `just seed` + `just ipca-load` | Delta + Postgres → DuckDB | 886 req., ~21 min; confira com `just verificar-carga` |
| [PIB e Setores](../fontes/pib.md) | `just pib` | Delta → DuckDB | ~10 s, 32 requisições |
| [Dólar](../fontes/dolar.md) e [Selic](../fontes/selic.md) | `just seed-dolar` / `just seed-selic` | Delta → DuckDB | 1 requisição cada, segundos |
| [Commodities](../fontes/commodities.md) | `just seed-commodities` | Delta → DuckDB | 9 req., ~2 min (cota 25/dia) |
| [PIB Internacional](../fontes/pib_china.md) | `just bronze-pib-internacional` + `just pib-internacional-load` | Delta → DuckDB | China, EUA e Rússia |
| [Salário Mínimo](../fontes/salario_minimo.md) | `just salario-minimo` | Delta → DuckDB | 1 requisição HTML no DIEESE |
| [Clima](../fontes/clima.md) | `just clima` | Delta → DuckDB | Catálogo INMET + pacotes BDMEP + provisório Open-Meteo |
| [El Niño / La Niña](../fontes/enso.md) | `uv run python -m inflatrack.bronze.enso coletar` + `load_enso` | Delta → DuckDB | Série RONI do NOAA |
| [CDC Transacional](../dicionario/transacional.md) | `just simular-cdc` + `just bronze-transacional` + `just transacional-load` | Postgres → Delta → DuckDB | Sem CNPJ (HMAC) |
| [Preços de Atacadista](../dicionario/atacado.md) | `just atacado-importar` | Postgres (`atacado`) | Só relacional (ADR 0004); exige IPCA carregado |

---

## Subir a aplicação web localmente (`web/`)

A aplicação web lê diretamente do Supabase (não depende do DuckDB nem do Postgres local):

1. **Backend FastAPI (`web/backend/`):** copie `web/backend/.env.example` para `web/backend/.env`, preencha `SUPABASE_*`, `DATABASE_URL`, `DIRECT_URL` e `LITELLM_*`, aplique o esquema (`python database.py`) e rode `uvicorn app:app --reload --port 8000`. Ver `web/backend/README.md`.
2. **Frontend Next.js (`web/frontend/`):** rode `cd web/frontend && npm ci && npm run dev` (acesso em `http://localhost:3000`, com rewrite `/api/* → http://localhost:8000`). Ver `web/frontend/README.md` e [Deploy na Vercel](../como_rodar/deploy_vercel.md).

---

## Onde os dados locais ficam

| Caminho | O que é |
|---|---|
| `data/parquet/<fonte>/` | Camada Bronze em tabelas **Delta Lake** (incluindo `<fonte>_resposta` com o payload original e SHA-256) |
| `data/duckdb/inflatrack.duckdb` | Banco analítico único com schemas `bronze`, `silver` e `gold` |
| Postgres local (Docker) | Schemas `public` (IPCA + OLTP lojista), `serie` (vitrine UNLOGGED do Metabase) e `atacado` (preços de atacadista) |
| `data/raw/dieese/` e `data/parquet/dieese/` | Artefatos legados mantidos apenas para compatibilidade com a tabela E1 `main.salario_minimo` |

O papel de cada camada está em [Arquitetura Medallion](../arquitetura/arquiteturaMedallion.md).

---

## Comandos do dia a dia

```bash
just check        # ruff format + ruff check + dbt parse + pytest
just dbt          # duckdb-init + dbt build (Silver, Gold e testes)
just dbt-test     # só os testes analíticos do dbt
just docs         # documentação local em http://localhost:8000
just docs-build   # compila validando links (--strict)
just psql         # abre o psql no Postgres local
just db-ui        # Adminer em http://localhost:8080
just duckdb-ui    # interface somente-leitura do DuckDB em http://localhost:4213
```

!!! tip "Comandos Canônicos"
    O `justfile` é a fonte canônica dos comandos do projeto. Execute `just --list` para ver todas as receitas disponíveis.
