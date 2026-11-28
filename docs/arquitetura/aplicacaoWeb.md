# Aplicação Web e Assistente Felícia

A camada de consumo voltada ao lojista é uma aplicação web publicada na **Vercel**, separada do ambiente local de engenharia de dados (Dagster + DuckDB + PostgreSQL local). O site e a assistente **Felícia** leem **exclusivamente** as tabelas publicadas no **Supabase**; nenhum preço digitado pelo lojista é gravado ou registrado em log ([ADR 0004](../adr/0004-preco-produto-so-relacional.md)).

## Topologia em produção

```mermaid
flowchart LR
    Nav["Navegador do Lojista"]
    FE["web/frontend<br/>Next.js 16 + React 19 (Vercel)<br/>https://inflatrack.vercel.app"]
    BE["web/backend<br/>FastAPI (Vercel Python)<br/>/api/* via rewrite"]
    SUPA[("Supabase<br/>Auth + Postgres<br/>(public.users + 6 tabelas publicadas)")]
    LLM["Proxy LiteLLM<br/>(OpenAI-compatible)<br/>gpt-5.4-mini"]
    LOCAL["Ambiente Local<br/>Dagster + dbt + DuckDB + Postgres<br/>(just publicar-site)"]

    Nav -->|"HTTPS + cookies HttpOnly"| FE
    FE -->|"/api/* (mesmo domínio)"| BE
    BE -->|"Auth REST + SQLAlchemy/psycopg"| SUPA
    BE -->|"httpx (/v1/chat/completions)"| LLM
    LOCAL -->|"Publicação transacional (6 tabelas)"| SUPA
```

## Peças da aplicação

### 1. Frontend (`web/frontend/`)

- **Stack:** Next.js 16.4 (App Router + Turbopack), React 19, Tailwind CSS v4, Recharts, Lucide React e React Toastify.
- **Proteção de rotas (`proxy.ts`):** verifica a presença dos cookies `inflatrack_access_token` ou `inflatrack_refresh_token` em `/` e redireciona visitantes sem sessão para `/login`.
- **Rewrite de API (`next.config.ts`):** todas as chamadas do navegador vão para `/api/*` no domínio do site, e o Next faz rewrite para `BACKEND_URL`. Isso mantém os cookies `HttpOnly` (`SameSite=lax`, `Secure` em produção) no domínio do site, evitando bloqueio de cookies entre domínios.
- **Telas e abas:**
  - `/login` e `/cadastro` (com seleção da UF do lojista);
  - `/` (Dashboard em 4 abas):
    1. **Visão geral:** KPIs de IPCA e INPC em 12 meses, tendência nos últimos 3 meses e ranking por setor;
    2. **Produtos:** simulador de reajuste (`POST /api/reajuste`) com autocomplete local (~377 subitens em cache de 24 h), indicador de confiança (`alta` quando `erro_tipico_pct <= 2,0 p.p.`, `baixa` acima disso) e top 10 itens com maior alta prevista na praça;
    3. **Praças:** comparação regional do impacto em R$ 100 nos últimos 12 meses (IPCA e INPC), destacando Brasil e o estado da conta;
    4. **Relatórios:** evolução histórica IPCA × INPC, sazonalidade mensal por grupo, poder de compra de R$ 100 desde 2006 e salário mínimo nominal × corrigido pelo IPCA.
- **Cache no navegador:** `getComCache` (`app/dashboard/formato.tsx`) armazena respostas `GET` de dashboard, produtos e destaques por 24 h em `localStorage`, com botão de atualização manual.

### 2. Backend (`web/backend/`)

- **Stack:** FastAPI, Uvicorn, SQLAlchemy 2, `psycopg[binary]` 3 (`NullPool`, `prepare_threshold=None` para compatibilidade com o transaction pooler do Supabase), `httpx` e `email-validator`.
- **Independência do pipeline:** não importa o pacote `inflatrack` nem acessa o DuckDB ou o PostgreSQL local.
- **Autenticação:** delegada ao Supabase Auth (`/auth/v1/signup`, `/auth/v1/token`, `/auth/v1/user`, `/auth/v1/logout`), com tokens armazenados apenas em cookies `HttpOnly` e sincronização de `public.users` via trigger (`migrations/002_users.sql`) + upsert.
- **Rotas:** `/health`, `/auth/{register,login,me,logout}`, `/dashboard`, `/produtos`, `/reajuste`, `/previsoes/destaques` e `/chat`.

### 3. Assistente conversacional Felícia (`web/backend/chat.py` + `web/frontend/app/felicia-chat.tsx`)

- **Sem estado no servidor:** para rodar em funções serverless na Vercel sem perder contexto entre instâncias e sem carregar dependências pesadas (Google ADK e a biblioteca Python `litellm` foram removidos), `chat.py` chama diretamente `POST {LITELLM_PROXY_URL}/v1/chat/completions` via `httpx`.
- **Histórico no navegador:** o componente `felicia-chat.tsx` mantém o estado da conversa no cliente e envia as últimas **10 mensagens anteriores** (`role` restrito a `user` e `assistant`) a cada pergunta.
- **Laço de ferramentas (até 5 rodadas):**
  - `consultar_inflacao()`: lê o último mês divulgado no Brasil (KPIs, setores e praças) em `dashboard_localidade`;
  - `buscar_produto(nome)`: procura até 10 subitens com previsão em `subitem`;
  - `prever_reajuste(codigo_subitem, uf, preco_atual)`: calcula preço sugerido, faixa de erro e confiança usando `uf_praca`, `previsao_subitem` e `resumo_subitem` (nunca persiste o preço informado).

### 4. Tabelas no Supabase (`web/backend/migrations/`)

| Migration | Tabelas | Papel |
|---|---|---|
| `002_users.sql` | `public.users` | Cadastro espelhado de `auth.users` (`email`, `user_id`, `name`, `state`) com RLS por `auth.uid()` |
| `003_publicacao_inflatrack.sql` | `previsao_subitem`, `subitem`, `uf_praca`, `resumo_subitem`, `painel_grafico` | Previsões do XGBoost, catálogo de busca, de-para UF → praça, resumo do último IPCA e gráficos prontos |
| `004_dashboard_localidade.sql` | `dashboard_localidade` | JSON pré-calculado do dashboard para cada uma das 17 praças |

> A migration `001_profiles.sql` permanece como esquema opcional legado de `public.profiles` e não é aplicada automaticamente por `database.py`.

## Guias operacionais relacionados

- [Como publicar dados no Supabase](../como_rodar/publicar_site.md)
- [Colocar o site no ar (Vercel + Supabase)](../como_rodar/deploy_vercel.md)
