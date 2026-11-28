# Previsão (Gold) e Publicação Web (Supabase) — Dicionário de Dados

## Contexto

Esta página documenta a saída do modelo preditivo da Entrega 4 (`gold.fct_previsao_subitem` no DuckDB) e as tabelas mantidas no **Supabase** para atender a aplicação web (`web/frontend` + `web/backend`) e a assistente **Felícia**.

Por decisão arquitetural ([ADR 0004](../adr/0004-preco-produto-so-relacional.md)), **nenhum preço de produto nem dado privado de lojista** é publicado nas tabelas analíticas do Supabase. A tradução da variação prevista em reais (`preco_atual * (1 + variacao_prevista_pct / 100)`) acontece sob demanda na API, sem gravar o preço informado.

---

## Gold no DuckDB

### `gold.fct_previsao_subitem`

Gerada pelo modelo Python do dbt `dbt/models/predicao/fct_previsao_subitem.py` (`just previsao` / `predicao_job`), usando o modelo **XGBoost único sem clima** treinado sobre todas as 17 localidades. Uma linha por **(praça × subitem)** para o mês seguinte ao último IPCA divulgado (~4.045 linhas).

| Campo | Tipo | Descrição |
|---|---|---|
| `codigo_localidade` | INTEGER (PK) | Código IBGE da localidade (1 = Brasil + 16 praças) |
| `codigo_subitem` | VARCHAR (PK) | Código natural do subitem do IPCA |
| `mes_base` | DATE | Último mês com IPCA divulgado usado no treino |
| `mes_previsto` | DATE | Mês seguinte (`mes_base + 1 mês`) |
| `variacao_prevista_pct` | DOUBLE | Variação mensal prevista em pontos percentuais |
| `erro_tipico_pct` | DOUBLE | Erro médio absoluto (MAE, em p.p.) do modelo nesse subitem nos últimos 12 meses (`>= 0`) |
| `gerado_em` | TIMESTAMPTZ | Carimbo temporal da geração da previsão |

---

## Tabelas no Supabase (`web/backend/migrations/`)

### 1. Usuários (`002_users.sql`)

#### `public.users`

Espelho público dos usuários autenticados no `auth.users` do Supabase Auth, mantido por triggers (`on_auth_user_created_public_user`, `on_auth_user_updated_public_user`) e upsert no endpoint `POST /auth/register`. Protegida por RLS (`auth.uid() = user_id`). Senhas nunca são armazenadas nesta tabela.

| Campo | Tipo | Chave / Restrição | Descrição |
|---|---|---|---|
| `email` | TEXT | PK, índice único em `lower(email)` | E-mail normalizado em minúsculas |
| `user_id` | UUID | UNIQUE, FK `auth.users(id)` ON DELETE CASCADE | Identificador no Supabase Auth |
| `name` | TEXT | NOT NULL | Nome de exibição do lojista |
| `state` | TEXT | CHECK UF brasileira (27 siglas) | Estado (UF) informado no cadastro |
| `created_at` | TIMESTAMPTZ | NOT NULL DEFAULT `now()` | Data de criação do registro |

> `001_profiles.sql` mantém um esquema opcional legado (`public.profiles`) não aplicado automaticamente por `database.py`.

---

### 2. Tabelas publicadas pelo pipeline (`003_publicacao_inflatrack.sql` e `004_dashboard_localidade.sql`)

Publicadas atomicamente (apaga e reescreve na mesma transação) por `src/inflatrack/reverse_etl/publicar_site.py` (`just publicar-site`, ativo `site_supabase` no `predicao_job` e no `dashboard_job`). O publicador recusa gravar se alguma tabela estiver vazia ou se qualquer gráfico contiver coluna com nome de preço ou custo.

#### `previsao_subitem` (~4.045 linhas)
Cópia direta de `gold.fct_previsao_subitem`. Chave primária: `(codigo_localidade, codigo_subitem)`. `erro_tipico_pct >= 0`.

#### `subitem` (~377 linhas)
Catálogo de subitens do IPCA que possuem previsão publicada, usado pela busca local do site (`GET /produtos`) e pela ferramenta `buscar_produto` da Felícia.

| Campo | Tipo | Descrição |
|---|---|---|
| `codigo_subitem` | TEXT (PK) | Código natural do subitem (`1101002`, etc.) |
| `nome` | TEXT | Nome vigente em `gold.dim_cesta_ipca_scd2` |
| `codigo_grupo` | TEXT | Primeiro dígito do código (grupo do IPCA) |
| `nome_grupo` | TEXT | Nome vigente do grupo (ex.: `Alimentação e bebidas`) |

#### `uf_praca` (27 linhas)
De-para de cada UF brasileira para a praça do IPCA correspondente (UFs sem praça medida pelo IBGE apontam para `1` — Brasil).

| Campo | Tipo | Descrição |
|---|---|---|
| `uf` | CHAR(2) (PK) | Sigla da UF (`SP`, `DF`, etc.) |
| `codigo_localidade` | INTEGER | Código IBGE da praça (ou `1` para Brasil) |
| `nome_praca` | TEXT | Nome de exibição da praça |

#### `resumo_subitem` (~4.045 linhas)
Último IPCA divulgado por praça e subitem, exibido como contexto no simulador de reajuste e na Felícia.

| Campo | Tipo | Descrição |
|---|---|---|
| `codigo_localidade` | INTEGER (PK) | Código IBGE da praça |
| `codigo_subitem` | TEXT (PK) | Código do subitem |
| `mes_referencia` | DATE | Último mês divulgado do IPCA |
| `variacao_mensal_pct` | DOUBLE | Variação mensal do último mês divulgado |
| `variacao_12m_pct` | DOUBLE | Variação acumulada em 12 meses |

#### `painel_grafico` (6 linhas)
Resultados pré-calculados dos 6 gráficos permitidos do painel (`p1_inflacao_12m_por_setor`, `p4_brasil_x_regiao`, `p4_brasil_ipca_x_inpc_5_anos`, `p2_sazonalidade_por_mes`, `p3_poder_de_compra_desde_2006` e `p3_salario_minimo_real` — a `p5` fica fora por conter preço de lojista).

| Campo | Tipo | Descrição |
|---|---|---|
| `id` | TEXT (PK) | Identificador do gráfico (nome do arquivo `.sql` sem extensão) |
| `titulo`, `grafico`, `eixo_x` | TEXT | Metadados visuais do `painel.toml` |
| `eixo_y`, `linhas` | JSONB | Séries e linhas prontas em JSON |
| `ate_o_mes` | TEXT | Último mês coberto pelo gráfico |
| `publicado_em` | TIMESTAMPTZ | Instante da publicação |

#### `dashboard_localidade` (17 linhas)
JSON completo do dashboard de inflação para cada uma das 17 localidades (Brasil + 16 praças), lido por `GET /dashboard` (que recorta `history` conforme `periodo`) e pela ferramenta `consultar_inflacao` da Felícia.

| Campo | Tipo | Descrição |
|---|---|---|
| `codigo_localidade` | INTEGER (PK) | Código IBGE da localidade (`1` = Brasil, `3501` = RM São Paulo, `5300108` = Brasília, etc.) |
| `dados` | JSONB | Objeto contendo `latest_month`, `location_options`, `kpis`, `sectors`, `locations`, `history`, `seasonality` e `purchasing_power` |
| `publicado_em` | TIMESTAMPTZ | Instante da publicação |

## Referências

- [Arquitetura da Aplicação Web e Felícia](../arquitetura/aplicacaoWeb.md)
- [Como publicar no site (Supabase)](../como_rodar/publicar_site.md)
- [ADR 0004 — Preço de produto só no banco relacional](../adr/0004-preco-produto-so-relacional.md)
