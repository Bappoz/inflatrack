# 0006 — Disponibilizar dados por vitrine PostgreSQL (`serie`) e publicação transacional no Supabase em vez de expor o DuckDB ou arquivos estáticos

- **Status:** aceito e implementado na E4 (`dbt/models/semantic/`, `migrations/0008_serie_semantica.sql` e publicação Supabase)
- **Data:** 2026-12-01
- **Decisores:** Squad InflaTrack

## Contexto

Na Entrega 4, o InflaTrack precisa disponibilizar os resultados calculados na camada Gold do DuckDB (`data/duckdb/inflatrack.duckdb`) para **consumidores distintos**:

1. **Painel analítico interno (Metabase local, porta `3001`)** — consultas SQL exploratórias, `EXPLAIN (ANALYZE, BUFFERS)` e painéis de validação (inflação + clima).
2. **Aplicação web em produção (`https://inflatrack.vercel.app/` — Next.js + FastAPI na Vercel)** — dashboard interativo por praça (4 abas) e simulador de reajuste com previsão do modelo XGBoost.
3. **Assistente conversacional (Felícia via LiteLLM)** — consultas em tempo real por *tool calling* (`consultar_inflacao`, `buscar_produto`, `prever_reajuste`) sem estado no servidor.

**Caracterização da carga de consumo (números reais do domínio):**

- `gold.fct_inflacao_mensal`: **1.662.314 linhas** (dez/1979 a out/2026, 17 localidades, 478 subitens).
- `gold.fct_previsao_subitem`: **6.509 séries** (17 praças × subitens com histórico válido) previstas mensalmente pelo XGBoost.
- `dashboard_localidade` (Supabase): **17 linhas JSONB** (~25 KB por praça, ~425 KB no total) com KPIs, setores, praças, sazonalidade e poder de compra pré-calculados.
- Padrão de acesso: **>99% leitura concorrente** nas telas web e no BI; escritas em lote apenas ao fim de `analitico_job`, `dashboard_job` (diário às 20h30) e `predicao_job` (mensal).
- Latência alvo: `< 300 ms` nas consultas de tela e `< 5 s` em relatórios agregados.

**Restrições não funcionais:**

- **Lock de arquivo do DuckDB:** aceita apenas um processo escritor por vez; uma conexão externa aberta bloqueia `dbt build` e loaders ([ADR 0002](0002-duckdb-unico.md)).
- **Custo zero (free tier):** aplicação publicada em funções serverless na Vercel + PostgreSQL gerenciado no Supabase (500 MB), sem acesso de rede à máquina local onde o Dagster roda.
- **Privacidade e isolamento de preços (LGPD + [ADR 0004](0004-preco-produto-so-relacional.md)):** nenhum preço de atacadista, preço digitado pelo lojista nem dado de `fct_reajuste_lojista` pode ser publicado no banco público da web.

## Alternativas consideradas

### A. Opção nula — Exportar arquivos CSV ou Parquet agendados

O pipeline exportaria arquivos `.csv` / `.parquet` após o `dbt build` para consumo manual ou carregamento estático no frontend.

- **Por que é viável:** zero infraestrutura adicional de banco em nuvem, sem gestão de schema nem credenciais extras; atende bem relatórios mensais simples de leitura única.
- **Por que foi descartada:** não suporta busca filtrada rápida por subitem e UF sem carregar megabytes no cliente, não oferece autenticação nem controle de acesso em nível de linha (RLS em `public.users`), não atende *tool calling* dinâmico da assistente Felícia e exige redeploys frequentes ou sincronização frágil de arquivos a cada rodada mensal.

### B. Conectar Metabase e backend web diretamente ao arquivo DuckDB

Tanto o BI quanto a API leriam direto de `data/duckdb/inflatrack.duckdb`.

- **O que oferece:** elimina totalmente a etapa de cópia (`exportar_serie.py`) e evita duplicação de tabelas.
- **O que cobra (medido na prática):** em teste real (`2026-10-30`), uma única conexão aberta do Metabase no `inflatrack.duckdb` — mesmo somente leitura — travou o `dbt build` e os loaders com erro de lock de arquivo. Além disso, funções serverless na Vercel são efêmeras e não montam disco local compartilhado.

### C. Views SQL ad-hoc escritas diretamente em cada cliente (sem contrato centralizado)

Cada tela (Metabase, FastAPI, Felícia) consultaria diretamente as tabelas fato brutas calculando acumulados, defasagens e recortes em SQLs separados.

- **O que oferece:** início mais rápido sem precisar modelar contratos intermediários.
- **O que cobra:** divergência silenciosa de métricas — se `scripts/sql/metabase/p1..p5.sql`, `dashboard_site.py` e a Felícia aplicarem filtros ou arredondamentos diferentes, duas telas exibem números incompatíveis para a mesma pergunta de negócio.

### D. Consumo duplo com vitrine `serie` no PostgreSQL + publicação transacional (ETL reverso *push*) no Supabase + camada semântica centralizada *(escolhida)*

Separar o motor de cálculo (DuckDB + dbt) dos bancos de leitura (PostgreSQL local `serie` para Metabase; Supabase para site + Felícia), com cópia atômica em transação única e contratos explícitos de publicação.

- **O que oferece:** isolamento total de concorrência do DuckDB, leitura indexada sub-milissegundo no Postgres (`EXPLAIN`), RLS nativo no Supabase, proteção contra vazamento de preços (allow-list `PAINEL_DO_SITE` + regex `_COLUNA_DE_PRECO`) e atualização atômica sem janela vazia.
- **O que cobra:** duplicação física de tabelas servidas em três lugares (DuckDB Gold → Postgres `serie` → Supabase), necessidade de manter migrations sincronizadas (`0005`, `0006` e `web/backend/migrations/003`, `004`) e defasagem entre o cálculo local e a publicação na nuvem.

## Medição

Todas as medições foram feitas com dados reais do domínio no repositório:

| Aspecto medido | Resultado | Como reproduzir / Evidência |
|---|---|---|
| Conexão direta Metabase → DuckDB (Alt. B) | **Falha por lock exclusivo** durante `dbt build`/loaders | Teste operacional de `2026-10-30` ([ADR 0002](0002-duckdb-unico.md#atualizacao-apos-a-entrega-3-2026-11-09)) |
| Consulta na vitrine `serie.fct_inflacao_mensal` (1,66M linhas) sem índice × com índice | **107,8 ms → 0,27 ms** (**33.212 → 41** blocos lidos) | `just explain-serie` ([`scripts/explain_serie.py`](https://github.com/Bappoz/inflatrack/blob/main/scripts/explain_serie.py), [EXPLAIN](../evidencias/e3/explain_serie.md)) |
| Geração de WAL na cópia Gold → `serie` (tabela normal × `UNLOGGED`) | **~1 GB → 250 kB** por cópia (eliminou estouro do slot CDC) | `tests/integration/test_exportar_serie.py` e incidente de `2026-11-11` ([ADR 0005](0005-cdc-vs-lote.md)) |
| Integridade e não-vazamento na publicação para Supabase | Recusa publicação vazia e bloqueia qualquer coluna `preco`/`custo` | `tests/unit/test_publicar_site.py` e `tests/integration/test_publicar_site.py` |
| Isolamento de leitura e RLS no PostgreSQL local (`serie`) | `metabase_leitor` só lê; `lojista_app` isolado por `id_lojista` via RLS em `serie.sem_recomendacao_reajuste` e bloqueado nas tabelas privadas legadas | `migrations/0008_serie_semantica.sql`, `tests/integration/test_serie_permissoes.py` |
| Consistência da camada semântica (`gold.sem_*` × `serie.sem_*`) | 100% das fórmulas P1–P5 conferem contra oráculo Python e ordem de colunas bate 1:1 com a migration `0008` | `tests/e2e/test_camada_semantica.py` |

## Decisão

Adotamos a **Alternativa D**:

1. **Vitrine BI local (`serie.*` no PostgreSQL):** `src/inflatrack/reverse_etl/exportar_serie.py` (ativo `serie_postgres`) copia as tabelas da Gold listadas em `TABELAS` em uma única transação, mantendo-as `UNLOGGED` e preservando índices, `GRANT`s e futuras políticas de RLS (`DELETE` + `INSERT` sem `DROP/CREATE`). O Metabase lê exclusivamente de `serie` com o papel `metabase_leitor` e nunca monta `data/duckdb/`.
2. **ETL Reverso para consumo operacional (`publicar_site.py` + `dashboard_site.py`):** modelo **push agendado** pelo Dagster ao fim do `dashboard_job` (diário às 20h30) e do `predicao_job` (mensal), gravando em **transação única** 6 tabelas no Supabase (`previsao_subitem`, `subitem`, `uf_praca`, `resumo_subitem`, `painel_grafico`, `dashboard_localidade`), com RLS de somente leitura para `anon`/`authenticated` e recusa automática de publicações vazias ou com colunas de preço.
3. **Falha no destino (indisponibilidade do Supabase ou Postgres):** se o destino estiver fora do ar ou a transação falhar no meio, ocorre `ROLLBACK` automático — o site e o painel continuam servindo integralmente a última publicação válida, sem dados parciais, e o Dagster registra a falha para reexecução manual ou no próximo ciclo.
4. **Camada Semântica versionada (`dbt/models/semantic/`):** centraliza as fórmulas oficiais das 5 perguntas em `gold.sem_metricas_inflacao` (P1–P4) e `gold.sem_recomendacao_reajuste` (P5), exportadas para `serie.*` via `migrations/0008_serie_semantica.sql` (com RLS por `id_lojista`) e verificadas por teste E2E de paridade (`tests/e2e/test_camada_semantica.py`).

## Consequências

**O que ganhamos:**
- Zero contenção de lock no DuckDB durante transformações e ingestões.
- Latência sub-milissegundo no BI local e disponibilidade contínua na web (Vercel + Supabase) sem depender da máquina local da Squad ligada.
- Fronteira auditável de privacidade (LGPD + ADR 0004): somente agregados oficiais e previsões saem para a nuvem.

**O que perdemos:**
- **Defasagem temporal controlada:** o site só reflete novos índices após o `dashboard_job` / `predicao_job` concluir o push; não há atualização instantânea sob demanda a partir do site.
- **Custo de manutenção de contrato triplo:** toda mudança de coluna numa tabela Gold exige alinhar `migrations/0005`–`0006`, `exportar_serie.py` e/ou `web/backend/migrations/003`–`004` (se divergir, a cópia falha explicitamente antes de corromper).
- **Volatilidade de tabelas `UNLOGGED` em `serie`:** em caso de queda abrupta do contêiner Postgres local, `serie.*` volta vazia e requer reexecutar `just serie` (sem perda de dados, pois a Gold no DuckDB é a fonte da verdade).

**O que se torna irreversível (ou caro de reverter):**
- O acoplamento do backend web (`web/backend/publicacao.py`) ao contrato JSONB de `dashboard_localidade` e às 5 tabelas da migration `003`: trocar o mecanismo de publicação (por exemplo, para um data warehouse em nuvem consultado diretamente via SQL ou GraphQL) exige reescrever a camada de acesso a dados da API FastAPI e migrar os clientes do frontend/Felícia.

## Gatilho de revisão

Revisar esta decisão se qualquer uma das condições abaixo for atingida:

1. O consumo de armazenamento no Supabase ultrapassar **80% da cota gratuita (400 MB)** ou o payload de `dashboard_localidade` exceder **200 KB por praça**.
2. O tempo total de publicação (`just serie` + `just publicar-site`) ultrapassar **5 minutos** em regime normal.
3. O produto passar a exigir atualização **intradiária (< 5 minutos)** ou persistência multi-tenant de preços/reajustes reais do lojista na nuvem (o que exige revisão conjunta do [ADR 0004](0004-preco-produto-so-relacional.md)).
4. Ocorrer qualquer divergência de valores entre o painel Metabase e o site/Felícia antes da migração integral dos consumidores para a camada semântica `dbt/models/semantic/`.
