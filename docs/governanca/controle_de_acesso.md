# Controle de Acesso e Segregação de Ambientes

O **InflaTrack** separa rigorosamente o acesso entre a **esteira analítica local** (PostgreSQL 16 + DuckDB + Metabase) e a **plataforma web em produção** (Supabase + FastAPI/Vercel + Next.js), aplicando o princípio do menor privilégio em ambos os ambientes.

---

## 1. Matriz de Papéis — PostgreSQL Local (`migrations/0005`, `0006` e `0008`)

No PostgreSQL local, três papéis sem login (`NOLOGIN`) separam as responsabilidades operacionais; os usuários de conexão herdam apenas o papel necessário:

| Papel (`pg_roles`) | Schema `public` (OLTP) | Schema `atacado` (ADR 0004) | Schema `serie` (público: calendário, localidade, cesta, inflação, macro, salário, clima, ENSO, `sem_metricas_inflacao`) | Schema `serie` (privado: `dim_produto_preco_scd2`, `fct_reajuste_lojista`, `sem_recomendacao_reajuste`) |
| :--- | :--- | :--- | :--- | :--- |
| **`inflatrack_pipeline`** | Leitura (CDC via slot lógico) | Sem acesso no lakehouse | `SELECT, INSERT, DELETE` (inclusive default privileges) | `SELECT, INSERT, DELETE` |
| **`metabase_leitor`** | Sem acesso | Sem acesso | `SELECT` (somente leitura, default privileges) | `SELECT` (painel administrativo local) |
| **`lojista_app`** | Restrito ao próprio estabelecimento | Sem acesso | `SELECT` apenas nas tabelas públicas oficiais | **RLS ativo em `sem_recomendacao_reajuste`** (`id_lojista = app.id_lojista`); **bloqueado (sem `GRANT`)** em `dim_produto_preco_scd2` e `fct_reajuste_lojista` |

### Garantias já implementadas nas migrations locais

- **`REVOKE ALL ON SCHEMA serie FROM PUBLIC` (`migrations/0005`):** nenhum usuário sem papel explícito enxerga a vitrine analítica.
- **Proteção contra vazamento entre lojistas em `serie`:** `migrations/0005_serie_historica.sql` concede `SELECT` ao papel `lojista_app` **apenas** nas tabelas públicas (`dim_calendario`, `dim_localidade`, `dim_cesta_ipca_scd2`, `fct_inflacao_mensal`, `fct_macroeconomia_mensal`, `fct_salario_minimo_mensal`, além do clima na `0006` e `sem_metricas_inflacao` na `0008`), deixando `dim_produto_preco_scd2` e `fct_reajuste_lojista` explicitamente sem permissão.
- **Row Level Security (RLS) multi-tenant local (`migrations/0008_serie_semantica.sql`):** `serie.sem_recomendacao_reajuste` habilita RLS por linha para `lojista_app`, filtrando estritamente por `id_lojista = nullif(current_setting('app.id_lojista', true), '')::bigint` (sem a variável de sessão, retorna 0 linhas; sem permissão de escrita/exclusão). Validado por `tests/integration/test_serie_permissoes.py`.
- **Preservação de permissões e RLS na recarga:** `exportar_serie.py` executa `DELETE` + `INSERT` dentro de transação sem recriar as tabelas (`DROP/CREATE`), preservando índices, `GRANT`s e políticas de RLS.
- **Isolamento do DuckDB:** o contêiner do Metabase (`docker-compose.yml`, profile `bi`) não monta `data/duckdb/`, garantindo que o BI nunca abra lock no arquivo analítico.

```sql
-- Política RLS ativa em migrations/0008_serie_semantica.sql:
ALTER TABLE serie.sem_recomendacao_reajuste ENABLE ROW LEVEL SECURITY;
CREATE POLICY lojista_ve_so_propria_recomendacao
    ON serie.sem_recomendacao_reajuste
    FOR SELECT
    TO lojista_app
    USING (id_lojista = nullif(current_setting('app.id_lojista', true), '')::bigint);
```

---

## 2. Matriz de Papéis e RLS — Supabase (Produção Web)

No Supabase (`web/backend/migrations/002_users.sql`, `003_publicacao_inflatrack.sql` e `004_dashboard_localidade.sql`), **todas as tabelas expostas têm Row Level Security (RLS) habilitado**:

| Tabela (`public.*` no Supabase) | RLS ativo? | Papel `anon` | Papel `authenticated` | Dono / conexão `DATABASE_URL` (backend + `publicar_site`) |
| :--- | :---: | :--- | :--- | :--- |
| `public.users` | **Sim** | Sem acesso (`REVOKE ALL`) | `SELECT` apenas da própria linha (`auth.uid() = user_id`) | Escrita controlada no cadastro (`save_user` + trigger `SECURITY DEFINER` com `search_path = ''`) |
| `public.dashboard_localidade` | **Sim** | `SELECT` (`leitura_publica`) | `SELECT` (`leitura_publica`) | `DELETE` + `INSERT` atômico em `publicar_site.py` |
| `public.previsao_subitem` | **Sim** | `SELECT` (`leitura_publica`) | `SELECT` (`leitura_publica`) | `DELETE` + `INSERT` atômico em `publicar_site.py` |
| `public.subitem` | **Sim** | `SELECT` (`leitura_publica`) | `SELECT` (`leitura_publica`) | `DELETE` + `INSERT` atômico em `publicar_site.py` |
| `public.uf_praca` | **Sim** | `SELECT` (`leitura_publica`) | `SELECT` (`leitura_publica`) | `DELETE` + `INSERT` atômico em `publicar_site.py` |
| `public.resumo_subitem` | **Sim** | `SELECT` (`leitura_publica`) | `SELECT` (`leitura_publica`) | `DELETE` + `INSERT` atômico em `publicar_site.py` |
| `public.painel_grafico` | **Sim** | `SELECT` (`leitura_publica`) | `SELECT` (`leitura_publica`) | `DELETE` + `INSERT` atômico em `publicar_site.py` |

> **Bloqueio de escrita por padrão:** como não existe nenhuma política RLS de `INSERT`, `UPDATE` ou `DELETE` para `anon` ou `authenticated` nas tabelas da `003` e `004`, o Postgres bloqueia qualquer tentativa de escrita mesmo que um `GRANT` acidental seja aplicado no futuro.

---

## 3. Controles de Segurança na Aplicação Web (FastAPI + Next.js)

| Camada | Controle aplicado | Implementação |
| :--- | :--- | :--- |
| **Sessão e cookies** | Tokens do Supabase nunca são expostos ao JavaScript do navegador: trafegam apenas em cookies `HttpOnly`, `SameSite=Lax` e `Secure` (habilitado por padrão na Vercel). | `web/backend/app.py` (`_set_session_cookies`, `_cookie_secure`) |
| **Rotas autenticadas** | `/auth/me`, `/dashboard`, `/produtos`, `/reajuste`, `/previsoes/destaques` e `/chat` validam sessão via `_authenticated_user` antes de consultar o banco ou o LLM. Sessão expirada (`401`) limpa os cookies automaticamente. | `web/backend/app.py` (`_SessionExpiredError`) |
| **Proteção de borda (Next.js)** | Proxy de rotas redireciona usuários sem cookie para `/login` e usuários logados fora de `/login` e `/cadastro`; chat da Felícia não é montado em rotas públicas. | `web/frontend/proxy.ts`, `web/frontend/app/felicia-chat.tsx` |
| **Validação de entrada e abuso** | Schemas Pydantic com `extra="forbid"`, validação de UF contra `BrazilianState`, limite de tamanho de senha e mensagens, escape de curingas `ILIKE` (`\`, `%`, `_`) e rate limit por usuário em `/chat` (20 req/min por padrão). | `web/backend/app.py`, `web/backend/publicacao.py` |
| **Gestão de segredos** | `.env` fora do Git (`.gitignore`), `.env.example` apenas com placeholders, `CDC_CHAVE_PSEUDONIMO` obrigatória para o CDC, segredos de produção injetados apenas via variáveis de ambiente na Vercel/Supabase. | `.gitignore`, `.env.example` |
