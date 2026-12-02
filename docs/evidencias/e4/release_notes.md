# Release Notes — Entrega 4 (Plataforma Completa, Governada e Publicada)

- **Squad:** Tio IPCA (`inflatrack`) — Banco de Dados 2 (FCTE/UnB — 2026.2)
- **Integrantes:** Artur Fernandes Galdino (`241010923`), João Pedro Lopes da Cruz (`241011170`), Johnnatan de Salles Sanches (`241011330`), Lucas Andrade Zanetti (`241039645`) e Pedro Henrique Américo de Sá (`241025980`)
- **Data:** 2026-12-01
- **Aplicação Web em produção:** [https://inflatrack.vercel.app/](https://inflatrack.vercel.app/)
- **Documentação (GitHub Pages):** [https://bappoz.github.io/inflatrack/](https://bappoz.github.io/inflatrack/)

---

## 1. Resumo da Entrega 4

A Entrega 4 fecha o ciclo de vida da engenharia de dados no estágio de **disponibilização, consumo operacional, governança e defesa**. Sobre a fundação da E3 (11 fontes públicas em Delta Lake + CDC lógico do lojista + dbt Silver/Gold com SCD2 + Dagster + Metabase), a E4 entrega:

1. **Modelo preditivo validado temporalmente (*walk-forward*):** `gold.fct_previsao_subitem` (modelo dbt Python com XGBoost único para as 17 praças e 478 subitens do IPCA), reduzindo o MAE em **+28,9%** frente ao baseline ingênuo (1,699 vs. 2,389 p.p.) nos 36 meses de validação fora da amostra ([Avaliação dos Modelos](avaliacao_modelos.md), [Avaliação em Todas as Praças](avaliacao_todas_pracas.md)).
2. **Isolamento relacional de preços de atacadista ([ADR 0004](../../adr/0004-preco-produto-so-relacional.md)):** schema `atacado` (`migrations/0007_preco_atacadista.sql`), importador `inflatrack.atacado.importar_tabela`, ativo `atacado_postgres` / `atacado_job` e testes automatizados garantindo que preços nunca vazam para Bronze, Silver, Gold ou Supabase.
3. **ETL reverso transacional para consumo operacional ([ADR 0006](../../adr/0006-disponibilizacao-e-etl-reverso.md)):** `src/inflatrack/reverse_etl/publicar_site.py` e `dashboard_site.py` (ativo `site_supabase` em `dashboard_job` e `predicao_job`) publicando 6 tabelas agregadas no Supabase em transação única, com allow-list (`PAINEL_DO_SITE`), bloqueio de colunas de preço e recusa de cargas vazias.
4. **Aplicação Web em produção + Assistente Felícia (`web/`):** Next.js 16 + FastAPI na Vercel com autenticação Supabase (cookies `HttpOnly`/`SameSite=Lax`/`Secure`), dashboard por praça em 4 abas, simulador de reajuste com indicador de confiança e assistente conversacional **Felícia** (chamada direta ao proxy LiteLLM com *tool calling* sobre o Supabase e histórico mantido apenas no navegador).
5. **Governança, Catálogo, Linhagem, LGPD e Controle de Acesso ([Governança](../../governanca/index.md)):** inventário ponta a ponta, análise formal de LGPD (diferenciando pseudonimização HMAC-SHA256 de anonimização, bases legais, retenção, descarte e risco de reidentificação) e RLS ativo em todas as 7 tabelas expostas no Supabase (`public.users` restrita por `auth.uid() = user_id`; tabelas publicadas somente leitura), somado à matriz de papéis do Postgres local.
6. **Portfólio completo de 6 ADRs + Retrospectiva do Semestre:** numeração fechada (`0001` a `0006`, incluindo o ADR 0005 de CDC × lote, o ADR 0006 de disponibilização/ETL reverso e o registro honesto do gatilho disparado no ADR 0003) e [Retrospectiva do Ciclo de Vida](../../diario/retrospectiva.md).
7. **CI/CD e validação em clone limpo:** `.github/workflows/ci.yml` (4 jobs: pipeline Python, backend web, frontend Next.js e MkDocs `--strict`), `scripts/verificar_clone_limpo.sh` e comando unificado `just check-all`.

---

## 2. O que Entrou por Frente (PRs #22 a #28 + Fechamento)

| Frente / Entrega | Principais Artefatos | Referência |
| :--- | :--- | :--- |
| **Clima completo (BDMEP + Open-Meteo + SPI-3 + ENSO)** | `clients/{inmet,open_meteo,noaa}.py`, `int_clima__spi_mensal.py`, `fct_clima_mensal`, `fct_clima_polo_mensal`, `fct_enso_mensal`, `migrations/0006_serie_clima.sql`, `painel_clima.toml` | PR #22, [clima_bdmep.md](../e3/clima_bdmep.md) |
| **Preços atacadista + Modelo Preditivo + Publicação Supabase + Site + Felícia** | `migrations/0007_preco_atacadista.sql`, `src/inflatrack/predicao/`, `dbt/models/predicao/fct_previsao_subitem.py`, `reverse_etl/{publicar_site,dashboard_site}.py`, `web/backend/` (`002..004`), `web/frontend/` | PR #25, [aplicacaoWeb.md](../../arquitetura/aplicacaoWeb.md) |
| **Alinhamento completo da documentação E4** | `README.md`, `docs/arquitetura/*`, `docs/dicionario/*` (incluindo `supabase.md` e `atacado.md`), `docs/pipeline/*`, `docs/visaoGeral/*` | PR #26 |
| **Correção de testes e bugs críticos (Pipeline, Backend e Frontend)** | Fixes em orquestração/CDC/DSN, refresh concorrente/cookies/rate limit em `web/backend/app.py`, markdown da Felícia e ocultação do chat em rotas públicas no frontend | PR #27 |
| **Governança, LGPD, Controle de Acesso, CI e Clone Limpo** | `docs/governanca/{index,catalogo_e_linhagem,lgpd,controle_de_acesso}.md`, `.github/workflows/ci.yml`, `scripts/verificar_clone_limpo.sh` | PR #28 |
| **Fechamento E4: Portfólio de ADRs, Diário, Retrospectiva, Release Notes e Fix `just check`** | `pyproject.toml` (`testpaths = ["tests"]`), `justfile` (`test-web`, `check-all`), remoção de `.DS_Store`, `docs/adr/0005-cdc-vs-lote.md`, `docs/adr/0006-disponibilizacao-e-etl-reverso.md`, revisão ADRs `0002`–`0004`, `docs/diario/{pedro,retrospectiva}.md`, correções em `docs/governanca/` | Branch `docs/e4-pedro-docs-adrs-e-fixes` |

---

## 3. Como Reproduzir e Validar em Máquina Limpa

### Validação rápida sem Docker nem credenciais externas

```bash
git clone https://github.com/Bappoz/inflatrack.git && cd inflatrack
./scripts/verificar_clone_limpo.sh
```

Ou via receitas do `justfile`:

```bash
uv sync --all-groups --group docs
just check-all          # ruff format/check + dbt parse + pytest (tests/) + pytest (web/backend) + mkdocs --strict
```

### Subida completa do pipeline, previsão e painéis

```bash
cp .env.example .env    # preencher ALPHAVANTAGE_API_KEY, METABASE_* e SUPABASE_DB_URL (se publicar no site)
just up                 # sobe Postgres 16 com migrations 0001..0007
just orquestrador       # Dagster em http://localhost:3002 (rodar popular_banco_job -> analitico_job)
just painel-up          # vitrine serie + Metabase em http://localhost:3001
just previsao           # materializa gold.fct_previsao_subitem (~5 min)
just publicar-site      # publica as 6 tabelas no Supabase em transação única
```

---

## 4. Transparência: Limitações Conhecidas e Evoluções Mapeadas

- **Subitens de alta volatilidade no modelo preditivo:** itens ligados a safra e choques de curto prazo (ex.: batata, arroz, café, açúcares) apresentam erro típico mais alto que serviços e preços administrados; o simulador web e a Felícia expõem explicitamente o indicador de confiança (`alta` quando `erro_tipico_pct <= 2,0 p.p.`, `baixa` acima disso) e o clima ficou fora do modelo de aplicação por ter piorado o MAE na validação *walk-forward* ([Avaliação dos Modelos](avaliacao_modelos.md)).
- **Camada semântica unificada no `dbt` (`dbt/models/semantic/`):** a pasta já está configurada em `dbt_project.yml` e `orchestration/assets/dbt_assets.py`, mas permanece como evolução dedicada em branch de código própria para centralizar as métricas hoje calculadas entre `scripts/sql/metabase/` e `dashboard_site.py` sem introduzir risco de regressão na véspera da defesa.
- **RLS no PostgreSQL local vs. Supabase:** no Supabase (produção web), todas as 7 tabelas operam com RLS ativo (`public.users` isolado por `auth.uid() = user_id`). No PostgreSQL local, `lojista_app` segue bloqueado (sem `GRANT`) em `serie.fct_reajuste_lojista` e `serie.dim_produto_preco_scd2` até a ativação da migration de RLS multi-tenant local ([Controle de Acesso](../../governanca/controle_de_acesso.md)).
- **Propagação de `DELETE` no CDC / Delta Lake:** a lacuna de exclusão lógica em `int_transacional__mensal.sql` e o plano de mitigação (*crypto-shredding* / expurgo periódico) estão documentados explicitamente em [Análise LGPD](../../governanca/lgpd.md).
- **Preços de atacadista:** a carga atual usa `data/atacado/tabela_exemplo.csv` com `ficticio = true` até a disponibilidade de coleta real contínua (gatilho registrado no [ADR 0004](../../adr/0004-preco-produto-so-relacional.md)).
