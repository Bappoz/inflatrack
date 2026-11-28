# Governança de Dados, LGPD e Controle de Acesso

A governança do **InflaTrack** organiza três pilares exigidos para uma plataforma analítica e preditiva que cruza séries públicas com dados de pequenos e médios lojistas:

1. **Conhecer o que existe e de onde vem** — [Catálogo e Linhagem](catalogo_e_linhagem.md): inventário consolidado de ativos por camada (OLTP, Bronze Delta, Silver/Gold DuckDB, vitrine `serie` no Postgres local e publicação no Supabase), responsáveis da Squad e mapa de linhagem ponta a ponta.
2. **Proteger dados pessoais e comerciais sensíveis** — [Análise LGPD e Proteção de Preços](lgpd.md): classificação de dados pessoais (CNPJ de MEI e `nome_fantasia` no OLTP local; `email`, `name` e `state` no Supabase Auth/`public.users`), bases legais, retenção e descarte, distinção técnica entre pseudonimização (`HMAC-SHA256`) e anonimização, risco de reidentificação por cruzamento e lacunas conhecidas de exclusão no CDC.
3. **Limitar quem vê e quem escreve cada tabela** — [Controle de Acesso](controle_de_acesso.md): matriz de papéis e privilégios mínimos no PostgreSQL local (`inflatrack_pipeline`, `metabase_leitor`, `lojista_app`) e no Supabase (`anon`, `authenticated`, dono do projeto com RLS), além do roadmap de RLS por estabelecimento no ambiente local.

---

## Princípios de governança adotados no projeto

| Princípio | Regra prática no InflaTrack | Onde é garantido |
| :--- | :--- | :--- |
| **Fonte única da verdade** | A camada `gold.*` no DuckDB é a única fonte analítica; `serie.*` (Postgres) e as tabelas publicadas no Supabase são cópias recriáveis. | `exportar_serie.py`, `publicar_site.py`, `migrations/0005` |
| **Isolamento de preços (ADR 0004)** | Preços de atacadista (`atacado.*`) nunca saem do Postgres relacional; preços digitados no simulador/Felícia no site nunca são persistidos nem registrados em log. | [ADR 0004](../adr/0004-preco-produto-so-relacional.md), `web/backend/app.py` |
| **Sem laço de retroalimentação** | A publicação lógica `inflatrack_cdc` lista explicitamente apenas 5 tabelas de `public`; nunca lê `serie` nem `atacado`. | `migrations/0004_evolucao_oltp_cdc_e_consultas.sql` |
| **Allowlist na saída do CDC** | Em `lojista`, só as colunas de `COLUNAS_LOJISTA` saem para a Bronze; `cnpj` é substituído por `hash_estabelecimento` (`HMAC-SHA256`) e `nome_fantasia` não sai do OLTP. | `src/inflatrack/cdc/transacional.py` |
| **Histórico imutável (insert-only)** | Tabelas históricas (`reajuste`, `reajuste_custo`, `venda_mensal`, `observacao`, `atacado.preco`) bloqueiam `UPDATE` via trigger; correções são novas inserções. | `migrations/0004`, `migrations/0007` |
| **Separação de leitura do BI** | O Metabase lê exclusivamente o schema `serie` no PostgreSQL (nunca abre o arquivo `inflatrack.duckdb`), evitando lock de escrita no pipeline. | `docker-compose.yml`, `migrations/0005` |

---

## Responsáveis por domínio (Squad Tio IPCA)

| Domínio | Responsável | Escopo principal |
| :--- | :--- | :--- |
| **IPCA/INPC, OLTP, CDC e Gold central** | Lucas Andrade Zanetti | SIDRA/IBGE, `migrations/0001`–`0005`, `cdc/transacional.py`, `fct_inflacao_mensal`, `fct_reajuste_lojista`, `dim_cesta_ipca_scd2`, `dim_produto_preco_scd2` |
| **Macroeconomia, Dagster e Qualidade** | Pedro Henrique Américo de Sá | Dólar (Olinda), Selic (SGS), `fct_macroeconomia_mensal`, agendamentos e checks de SLA/frescura no Dagster |
| **PIB Setorial, Commodities, BI e Predição** | João Pedro Lopes da Cruz | PIB (SIDRA 1846), Commodities (Alpha Vantage), painel Metabase (`scripts/sql/metabase/`), modelo preditivo (`src/inflatrack/predicao/`) |
| **Clima, Salário Mínimo e Atacado** | Johnnatan de Salles Sanches | Clima (INMET BDMEP + Open-Meteo), ENSO (RONI/NOAA), Salário Mínimo (DIEESE), `atacado.*` (`migrations/0007`) |
| **PIB Internacional, Governança e Docs** | Artur Fernandes Galdino | PIB China/EUA/Rússia (World Bank), catálogo de dados, linhagem, análise LGPD, controle de acesso e diário de bordo |
