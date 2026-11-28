# InflaTrack Web Frontend (`web/frontend`)

Interface web do InflaTrack construída com **Next.js 16.4 (App Router + Turbopack)**, **React 19**, **Tailwind CSS v4** e **Recharts**. Publicada em produção na Vercel em [https://inflatrack.vercel.app/](https://inflatrack.vercel.app/).

## Funcionalidades e rotas

| Rota | Acesso | Descrição |
|---|---|---|
| `/login` | Pública | Autenticação via `POST /api/auth/login` (cookies `HttpOnly` no domínio do site) |
| `/cadastro` | Pública | Criação de conta (`name`, `email`, `state` / UF, senha) via `POST /api/auth/register` |
| `/` | Protegida (`proxy.ts`) | Dashboard do lojista em 4 abas: **Visão geral**, **Produtos** (simulador de reajuste e destaques de alta prevista), **Praças** (comparação regional de R$ 100 em 12 meses) e **Relatórios** (histórico IPCA/INPC, sazonalidade, poder de compra desde 2006 e salário mínimo real) |
| Assistente **Felícia** | Chat flutuante (`felicia-chat.tsx`) | Conversa via `POST /api/chat`, mantendo o histórico das últimas 10 mensagens no navegador |

## Como o frontend fala com a API

O navegador sempre chama caminhos sob `/api/*` no próprio domínio (`apiUrl` em `app/dashboard/formato.tsx`), e o `rewrites()` em `next.config.ts` repassa `/api/:path*` para `BACKEND_URL` (padrão `http://localhost:8000`). Isso mantém os cookies `HttpOnly` no domínio do site, permitindo que `proxy.ts` valide a presença da sessão em `/` e evitando problemas de cookies entre domínios em produção.

- `GET` de dashboard, produtos e destaques usam cache de 24 h em `localStorage` (`getComCache`), com botão de atualização manual que ignora o cache.
- Os dados de inflação e previsão vêm do backend FastAPI (`web/backend/`), que lê exclusivamente o Supabase.

## Variáveis de ambiente

Copie [`web/frontend/.env.example`](.env.example) para `web/frontend/.env.local` se precisar sobrescrever o padrão local:

| Variável | Padrão | Uso |
|---|---|---|
| `BACKEND_URL` | `http://localhost:8000` | Destino do rewrite `/api/:path*` (lida no **build**; na Vercel, refaça o deploy ao alterá-la) |
| `NEXT_PUBLIC_API_URL` | `/api` | **Não** cadastre com outro domínio em produção, ou o fluxo de cookies de login quebra |

## Executar localmente

Requisitos: Node.js 20+ e o backend rodando em `http://localhost:8000` (ver [`web/backend/README.md`](../backend/README.md)).

```bash
cd web/frontend
npm ci
npm run dev
```

Acesse [http://localhost:3000](http://localhost:3000).

## Verificação e build

```bash
cd web/frontend
npx next typegen      # gera os tipos de rotas do Next 16 (.next/types/) antes do tsc
npx tsc --noEmit      # verificação de tipos TypeScript
npm run lint          # ESLint
npm run build         # build de produção (Turbopack)
```

## Deploy

Veja o passo a passo completo em [`docs/como_rodar/deploy_vercel.md`](../../docs/como_rodar/deploy_vercel.md).
