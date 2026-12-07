# InflaTrack

Plataforma de dados analítica e preditiva que responde ao pequeno e médio lojista **quanto a inflação do setor dele subiu, qual é a previsão para o próximo mês e qual reajuste aplicar para não perder margem**.

Projeto Integrado da disciplina **Banco de Dados 2** — Engenharia de Software, FCTE/UnB. Squad Tio IPCA.

- **Aplicação Web (produção):** [https://inflatrack.vercel.app/](https://inflatrack.vercel.app/)
- **Documentação (MkDocs / GitHub Pages):** [https://bappoz.github.io/inflatrack/](https://bappoz.github.io/inflatrack/)

## Pergunta de gestão

> Dado o setor, a praça e o período, qual foi a inflação acumulada dos produtos que este lojista vende — e qual o reajuste mínimo para preservar a margem?

O catálogo de perguntas de negócio e seu mapeamento atual estão em [`docs/visaoGeral/consultas.md`](docs/visaoGeral/consultas.md).

## Visão rápida da arquitetura

```text
Fontes públicas (IBGE, BCB, Alpha Vantage, World Bank, DIEESE, INMET, Open-Meteo, NOAA)
  + CDC lógico do OLTP do lojista (Postgres public, sem CNPJ — LGPD)
  │
  ▼
Bronze (Delta Lake em data/parquet/<fonte>/) ──► DuckDB (bronze.* -> dbt silver.* -> dbt gold.*)
                                                      │
         ┌────────────────────────────────────────────┼──────────────────────────────────────┐
         ▼                                            ▼                                      ▼
Postgres local (schema serie)             gold.fct_previsao_subitem                  Postgres local (schema atacado)
  ──► Metabase (BI interno, :3001)        (XGBoost walk-forward, 17 praças)          Preços de atacadista só no OLTP
                                                      │                              (ADR 0004 — nunca vai à Bronze)
                                                      ▼
                                          Publicação transacional (6 tabelas)
                                                      │
                                                      ▼
                                          Supabase (Auth + Postgres)
                                                      │
                                                      ▼
                              Site Web na Vercel: Next.js 16 (web/frontend)
                              ──/api/*──► FastAPI (web/backend) ──► Assistente Felícia (LiteLLM)
```

## Subir o ambiente local do zero

Requisitos: Docker Compose v2, [`uv`](https://docs.astral.sh/uv/), [`just`](https://just.systems) e Node.js 20+ (para o frontend web).

```bash
git clone https://github.com/Bappoz/inflatrack.git && cd inflatrack
cp .env.example .env    # preencha ALPHAVANTAGE_API_KEY, METABASE_* e, se for publicar no site, SUPABASE_DB_URL
uv sync --all-groups    # instala dependências de dados, dev e docs
just up                 # sobe o Postgres 16 e aplica migrations/0001..0008 na primeira subida
```

> Em um volume do Postgres criado anteriormente, aplique migrations novas com `just migrar <arquivo>.sql`. O `justfile` é a fonte canônica dos comandos (`just --list`).

### 1. Pipeline de dados (Dagster + dbt + Metabase)

```bash
just orquestrador                          # Dagster em http://localhost:3002 (DAGSTER_PORT)
```

Na interface do Dagster:
1. Execute **`popular_banco_job`** para preencher a Bronze de todas as fontes (incluindo o histórico completo do IPCA/INPC, ~20–30 min na primeira execução, e o importador de preços de atacadista de exemplo).
2. O banco do lojista nasce vazio: rode `just simular-cdc` e execute **`transacional_job`** se quiser dados demonstrativos na P5.
3. Execute **`analitico_job`** para carregar IPCA/PIB no DuckDB, rodar `dbt build` (Silver + Gold + testes) e copiar a Gold para o schema `serie` do Postgres.
4. Para subir o painel interno do Metabase em [http://localhost:3001](http://localhost:3001):

```bash
just painel-up                             # Postgres + cópia `serie` + Metabase + criação do painel
```

Para uma amostra rápida sem rodar o histórico inteiro:

```bash
just seed-amostra                          # 3 meses do IPCA atual (agregado 7060)
just pib                                   # Contas Nacionais Trimestrais (SIDRA 1846, ~10 s)
just seed-dolar && just seed-selic         # séries do BCB
```

Detalhes completos em [`docs/pipeline/orquestracao.md`](docs/pipeline/orquestracao.md) e [`docs/visaoGeral/onboarding.md`](docs/visaoGeral/onboarding.md).

### 2. Previsão (E4) e publicação no Supabase

O modelo preditivo (**XGBoost único para todas as 17 localidades**, validado em *walk-forward* nos 478 subitens do IPCA — ver [`docs/evidencias/e4/avaliacao_todas_pracas.md`](docs/evidencias/e4/avaliacao_todas_pracas.md)) roda localmente e publica 6 tabelas agregadas/públicas no Supabase (nenhum preço de produto nem dado pessoal sai do ambiente local, conforme o [ADR 0004](docs/adr/0004-preco-produto-so-relacional.md)):

```bash
just previsao                              # materializa gold.fct_previsao_subitem (~5 min)
just publicar-site                         # publica as 6 tabelas no Supabase numa transação (exige SUPABASE_DB_URL)
```

O mesmo fluxo existe no Dagster como **`predicao_job`** (e **`dashboard_job`** atualiza o dashboard de inflação diariamente às 20h30). Passo a passo em [`docs/como_rodar/publicar_site.md`](docs/como_rodar/publicar_site.md).

### 3. Aplicação Web (Next.js + FastAPI + Felícia)

O site consome exclusivamente o Supabase e o proxy LiteLLM (para a assistente **Felícia**).

- **Backend (`web/backend/`):** API FastAPI com autenticação via Supabase Auth (cookies `HttpOnly`), endpoints do dashboard, simulador de reajuste e chat da Felícia (`POST /chat` com ferramentas `consultar_inflacao`, `buscar_produto` e `prever_reajuste`). Ver [`web/backend/README.md`](web/backend/README.md).
- **Frontend (`web/frontend/`):** Next.js 16 + React 19 + Recharts com login/cadastro, 4 abas (Visão geral, Produtos, Praças, Relatórios) e chat flutuante da Felícia com histórico no navegador. Ver [`web/frontend/README.md`](web/frontend/README.md).
- **Deploy em produção (Vercel + Supabase):** [`docs/como_rodar/deploy_vercel.md`](docs/como_rodar/deploy_vercel.md).

### 4. Qualidade, testes e documentação

```bash
just check                                 # ruff format + ruff check + dbt parse + pytest (pipeline/orquestração)
just dbt-test                              # testes analíticos do dbt (Silver, Gold e Predição)
just docs                                  # MkDocs local com live-reload em http://localhost:8000
just docs-build                            # valida links e compila a documentação (--strict)
```

Testes da aplicação web:

```bash
# Backend (FastAPI)
uv run --with-requirements web/backend/requirements.txt --with pytest pytest web/backend/tests

# Frontend (Next.js)
cd web/frontend && npx next typegen && npx tsc --noEmit && npm run lint && npm run build
```

### Visualização local dos bancos

- **PostgreSQL (Adminer):** `just db-ui` → [http://localhost:8080](http://localhost:8080) (`ADMINER_PORT`; servidor `db`, usuário/senha/banco `inflatrack`).
- **DuckDB UI (somente leitura):** `just duckdb-ui` → [http://localhost:4213](http://localhost:4213).

## Fontes de dados

### Referência de Inflação Nacional (SIDRA/IBGE)

| Agregado | Índice | Período | Linhas com valor | Observação |
|---|---|---|---|---|
| [2938](https://sidra.ibge.gov.br/Tabela/2938) | IPCA | jul/2006 – dez/2011 | ~798 mil | **Não tem** acumulada em 12 meses; só 12 localidades |
| [1419](https://sidra.ibge.gov.br/Tabela/1419) | IPCA | jan/2012 – dez/2019 | ~2,19 mi | 464 categorias (POF 2008-2009) |
| [7060](https://sidra.ibge.gov.br/Tabela/7060) | IPCA | jan/2020 – | ~1,71 mi | 457 categorias (POF 2017-2018) |
| [7063](https://sidra.ibge.gov.br/Tabela/7063) | INPC | jan/2020 – | ~1,7 mi | Famílias de 1 a 5 salários mínimos |
| [1737](https://sidra.ibge.gov.br/Tabela/1737) | IPCA | dez/1979 – | ~562 pontos | Número-índice (base dez/1993 = 100), só Brasil e índice geral |

### Variáveis Macroeconômicas, Climáticas e Relacionais

| Fonte | Indicador | Período | Frequência | Papel no Projeto |
|---|---|---|---|---|
| [SIDRA 1846 (IBGE)](https://sidra.ibge.gov.br/Tabela/1846) | Contas Nacionais Trimestrais (PIB e setores) | 1996T1 – | Trimestral | Valor adicionado por setor e demanda (Brasil) |
| [BCB Olinda / PTAX](https://olinda.bcb.gov.br/olinda/servico/PTAX/versao/v1/aplicacao#!/recursos) | Dólar Comercial (compra e venda) | 2020 – | Diária (dias úteis) | Repasse cambial e custos de importação |
| [BCB SGS (Série 11)](https://www3.bcb.gov.br/sgspub/consultarvalores/telaCvsSelecionarSeries.paint) | Taxa SELIC efetiva diária | 2020 – | Diária (dias úteis) | Política monetária e juro real |
| [Alpha Vantage](https://www.alphavantage.co/) | Commodities e Energia (9 séries) | 1986/1992 – | Diária / Mensal | Petróleo (WTI/Brent), gás natural, grãos, café, açúcar e índice global |
| [World Bank API](https://data.worldbank.org/) | PIB Internacional (China, EUA e Rússia) | 1960/1989 – | Anual | Demanda global e choques externos sobre commodities |
| [DIEESE](https://www.dieese.org.br/analisecestabasica/salarioMinimo.html) | Salário Mínimo Nominal e Necessário | 1994 – | Mensal | Paralelo entre poder de compra familiar e inflação |
| [INMET (BDMEP)](https://portal.inmet.gov.br/) | Dados do Clima Diário (estações e polos agrícolas) | 2006 – | Diária | Choques climáticos, anomalias e índice de seca SPI-3 |
| [Open-Meteo](https://open-meteo.com/) | Clima provisório (modelo) | Dias após último BDMEP | Diária | Cobre o atraso de ~1 mês do BDMEP; sai quando o dado oficial chega (CC BY 4.0) |
| [NOAA (CPC)](https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/enso/roni/) | RONI (El Niño / La Niña) | 1950 – | Mensal | Sinal climático global antecedente sobre safras e alimentos |
| **PostgreSQL `public`** | Cadastro, produtos, reajustes e vendas do lojista | — | Contínuo (CDC) | Comparação de margem e histórico SCD2 (CNPJ pseudonimizado via HMAC) |
| **PostgreSQL `atacado`** | Tabelas de preços de atacadistas (hoje exemplo fictício) | — | Lote (CSV) | Referência de custo de compra, mantida só no relacional ([ADR 0004](docs/adr/0004-preco-produto-so-relacional.md)) |

Três armadilhas do SIDRA tratadas pela ingestão:
1. **A cesta muda:** entre 2006 e 2026, 43 subitens mudaram de nome mantendo o código (`1111004` "Leite pasteurizado" → "Leite longa vida"), 111 saíram e 103 entraram — modelado em `classificacao_versao` e `gold.dim_cesta_ipca_scd2`.
2. **`-` é ambíguo:** sozinho é marcador de ausente; `-0.67` é deflação real.
3. **Teto de 50.000 valores/requisição:** um mês do 7060 tem ~31.076 valores; dois meses devolvem HTTP 400 — paginação mensal é imposição da origem.

## Estrutura do repositório

| Caminho | Papel |
|---|---|
| `migrations/` | Esquema físico do PostgreSQL local (`0001` a `0007`: `public`, `serie` e `atacado`) |
| `src/inflatrack/clients/` | Clientes HTTP das origens (SIDRA, PIB, Olinda, SGS, Alpha Vantage, World Bank, DIEESE, INMET, Open-Meteo, NOAA) |
| `src/inflatrack/bronze/` | Coleta das fontes e escrita nas tabelas Delta Lake (`data/parquet/<fonte>/`) |
| `src/inflatrack/loaders/` | Carga das tabelas Delta da Bronze para o schema `bronze.*` no DuckDB |
| `src/inflatrack/cdc/` | CDC lógico (`pgoutput`) do Postgres do lojista para a Bronze, sem CNPJ |
| `src/inflatrack/atacado/` | Importação de preços de atacadistas direto no schema `atacado` do Postgres (ADR 0004) |
| `src/inflatrack/predicao/` | Série multi-praça, modelos (ingênuas, regressões, XGBoost), validação *walk-forward*, previsão mensal e exportação de gráficos |
| `src/inflatrack/reverse_etl/` | Cópia da Gold para `serie` no Postgres (`exportar_serie.py`) e publicação transacional no Supabase (`publicar_site.py`, `dashboard_site.py`) |
| `dbt/` | Projeto `dbt-duckdb`: seeds, macros, staging/intermediate (Silver), marts (Gold), `predicao/fct_previsao_subitem.py` e testes analíticos |
| `orchestration/` | Ativos, partições, 16 jobs, 14 agendamentos e 12 *asset checks* no Dagster |
| `notebooks/` | Avaliação *walk-forward* dos modelos (`avaliacao_modelos.ipynb` e `avaliacao_todas_pracas.ipynb`) |
| `web/backend/` | API FastAPI (auth Supabase, dashboard, simulador de reajuste, assistente Felícia via LiteLLM) + migrations Supabase `001`–`004` + testes |
| `web/frontend/` | Aplicação Next.js 16 / React 19 (login, cadastro, dashboard em 4 abas e chat da Felícia) |
| `scripts/` | Utilitários (`metabase_painel.py`, `explain_serie.py`, `duckdb_ui.py`, `gerar_diagramas.py`, `init_db.py`) e consultas SQL (`scripts/sql/`) |
| `tests/` | Pirâmide de testes Python (`unit/`, `integration/`, `orchestration/`, `e2e/`, `fixtures/`) |
| `docs/` e `mkdocs.yml` | Documentação completa publicada no GitHub Pages, ADRs, dicionário de dados e evidências E1–E4 |
| `AI-USAGE.md` | Registro contínuo do uso de IA pela Squad (exigido pela disciplina) |

## Entregas e evidências

- **E1 (Modelagem e caracterização):** [`docs/evidencias/evidencias.md`](docs/evidencias/evidencias.md) e [`docs/evidencias/evidencias_macro.md`](docs/evidencias/evidencias_macro.md)
- **E2 (Bronze em Delta Lake):** [`docs/evidencias/e2/index.md`](docs/evidencias/e2/index.md) (`just e2` e `just e2-ipca`)
- **E3 (Dagster, dbt Silver/Gold, SCD2, CDC, vitrine `serie` e Metabase):** [`docs/evidencias/e3/release_notes.md`](docs/evidencias/e3/release_notes.md)
- **E4 (Avaliação preditiva, publicação Supabase e site na Vercel):** [`docs/evidencias/e4/avaliacao_modelos.md`](docs/evidencias/e4/avaliacao_modelos.md), [`docs/evidencias/e4/avaliacao_todas_pracas.md`](docs/evidencias/e4/avaliacao_todas_pracas.md), [`docs/como_rodar/publicar_site.md`](docs/como_rodar/publicar_site.md) e [`docs/como_rodar/deploy_vercel.md`](docs/como_rodar/deploy_vercel.md)

## Licença

Código sob MIT ([`LICENSE`](LICENSE)). Os dados mantêm os termos de uso do IBGE, Banco Central, World Bank, DIEESE, INMET, Open-Meteo (CC BY 4.0) e NOAA.
