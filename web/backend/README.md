# InflaTrack Web API (`web/backend`)

API Python/FastAPI que atende o site do InflaTrack (`web/frontend/`). Ela não depende do pacote `inflatrack` nem do banco analítico local: toda autenticação e leitura de dados acontece contra o **Supabase** (Auth + PostgreSQL), e a assistente **Felícia** conversa diretamente com um **proxy LiteLLM** (formato OpenAI) usando `httpx`.

## Endpoints

| Método e rota | Autenticação | Papel |
|---|---|---|
| `GET /health` | Pública | Healthcheck (`{"status": "ok"}`) |
| `POST /auth/register` | Pública | Cria conta no Supabase Auth e sincroniza `public.users` (`name`, `email`, `state`) |
| `POST /auth/login` | Pública | Autentica no Supabase Auth e grava cookies `HttpOnly` (`inflatrack_access_token`, `inflatrack_refresh_token`) |
| `GET /auth/me` | Cookie de sessão | Valida/renova sessão no Supabase Auth e devolve `{id, email, nome, state}` |
| `POST /auth/logout` | Cookie de sessão | Encerra sessão no Supabase Auth (quando há access token) e remove cookies |
| `GET /dashboard` | Cookie de sessão | Lê `dashboard_localidade` e `painel_grafico` (`p3_salario_minimo_real`) no Supabase, recortando `history` por `periodo` |
| `GET /produtos` | Cookie de sessão | Lista todos os subitens do IPCA com previsão publicada (~377 itens) para filtro local no navegador |
| `POST /reajuste` | Cookie de sessão | Calcula o preço sugerido (`preco_atual * (1 + variacao_prevista_pct / 100)`) e faixa de erro sem gravar nem logar o preço (ADR 0004) |
| `GET /previsoes/destaques` | Cookie de sessão | Retorna os 10 subitens com maior alta prevista para o próximo mês na `localidade` |
| `POST /chat` | Cookie de sessão | Conversa com a assistente **Felícia** (recebe `message` e até 10 itens de `history` do navegador; executa até 5 rodadas de ferramentas: `consultar_inflacao`, `buscar_produto` e `prever_reajuste`) |

## Executar localmente

Com Python 3.12+ (a partir da raiz do repositório):

```bash
python3.12 -m venv web/backend/.venv
source web/backend/.venv/bin/activate
python -m pip install -r web/backend/requirements.txt
```

Ou com `uv`:

```bash
uv run --with-requirements web/backend/requirements.txt --directory web/backend uvicorn app:app --reload --port 8000
```

### Variáveis de ambiente

Copie [`web/backend/.env.example`](.env.example) para `web/backend/.env` (não versionado) e configure:

| Variável | Uso |
|---|---|
| `SUPABASE_URL`, `SUPABASE_PUBLISHABLE_KEY` | Autenticação no Supabase Auth |
| `DATABASE_URL` | Conexão PostgreSQL do Supabase (pooler, porta `6543`, `sslmode=require`) usada pelo SQLAlchemy para `public.users` e tabelas publicadas (`003`/`004`) |
| `DIRECT_URL` | Conexão direta ou session pooler (porta `5432`) usada apenas por `python database.py` para aplicar `migrations/002_users.sql` |
| `CORS_ORIGINS` | Origens permitidas (em produção, a URL do site; como o frontend usa rewrite `/api/*`, o navegador fala no mesmo domínio) |
| `COOKIE_SECURE` | `false` em `localhost`; **`true` em produção (HTTPS)** |
| `LITELLM_PROXY_URL`, `LITELLM_API_KEY` | URL e chave do proxy LiteLLM usado pela Felícia |
| `LITELLM_MODEL` | Nome do modelo no proxy (padrão `gpt-5.4-mini`, **sem** o prefixo `openai/`) |

> URLs `postgres://` e `postgresql://` usam o driver `psycopg` 3 (`NullPool`, `prepare_threshold=None`), compatível com o transaction pooler do Supabase. O parâmetro `pgbouncer` (de URLs copiadas do Prisma) é removido automaticamente.

### Aplicar esquema no Supabase e subir a API

```bash
cd web/backend
.venv/bin/python database.py                                  # aplica migrations/002_users.sql via DIRECT_URL
.venv/bin/python -m uvicorn app:app --reload --port 8000
```

As tabelas do dashboard e da previsão são criadas pelas migrations `migrations/003_publicacao_inflatrack.sql` e `migrations/004_dashboard_localidade.sql` no SQL Editor do Supabase e populadas pelo pipeline local (`just publicar-site` — ver [`docs/como_rodar/publicar_site.md`](../../docs/como_rodar/publicar_site.md)).

## Estrutura e migrations

| Arquivo | Papel |
|---|---|
| `app.py` | Aplicação FastAPI, rotas, cookies de sessão e registro das ferramentas da Felícia |
| `chat.py` | Cliente `httpx` para `/v1/chat/completions` do proxy LiteLLM e laço de `tool_calls` (sem estado no servidor) |
| `publicacao.py` | Consultas às 6 tabelas publicadas no Supabase (`dashboard_localidade`, `previsao_subitem`, `subitem`, `uf_praca`, `resumo_subitem`, `painel_grafico`) e cálculo de reajuste |
| `database.py` | Engine SQLAlchemy (`psycopg` 3 + `NullPool`), upsert de `public.users` e comando `migrate()` |
| `vercel.json` | Configuração do deploy serverless na Vercel (exclui `tests/`, `migrations/`, `.venv/`, `README.md`) |
| `migrations/001_profiles.sql` | Esquema legado opcional de `public.profiles` (não aplicado por `database.py`) |
| `migrations/002_users.sql` | Tabela `public.users` (PK `email`, `user_id` FK para `auth.users`, `state`, RLS e triggers de sincronização com Supabase Auth) |
| `migrations/003_publicacao_inflatrack.sql` | Tabelas `previsao_subitem`, `subitem`, `uf_praca`, `resumo_subitem`, `painel_grafico` (RLS leitura pública, escrita só pelo dono) |
| `migrations/004_dashboard_localidade.sql` | Tabela `dashboard_localidade` com JSON pré-calculado por praça |

## Testes

```bash
uv run --with-requirements web/backend/requirements.txt --with pytest pytest web/backend/tests -v
```

## Deploy

O passo a passo de deploy na Vercel + Supabase está em [`docs/como_rodar/deploy_vercel.md`](../../docs/como_rodar/deploy_vercel.md).
