-- 0008 — Camada Semântica na vitrine `serie` + Row Level Security (RLS) multi-tenant local.
--
-- Cópias de `gold.sem_metricas_inflacao` (métricas oficiais das perguntas P1–P4) e
-- `gold.sem_recomendacao_reajuste` (métrica oficial da pergunta P5 com preço sugerido e urgência).
--
-- Mesmas regras das migrations 0005 e 0006:
-- * Quem preenche é `inflatrack.reverse_etl.exportar_serie` (DELETE + INSERT sem recriar a tabela),
--   preservando índices, permissões e políticas de RLS.
-- * As colunas estão na mesma ordem exata dos modelos em `dbt/models/semantic/`.
-- * `serie.sem_recomendacao_reajuste` habilita RLS por `id_lojista` para o papel `lojista_app`,
--   aplicando privilégio mínimo em nível de linha também no PostgreSQL local (sem alterar a
--   contenção de `serie.fct_reajuste_lojista` e `serie.dim_produto_preco_scd2`).
--
-- Reexecutável: tudo usa `if not exists` / `drop policy if exists`. Num volume existente:
-- `just migrar 0008_serie_semantica.sql`.

begin;

-- Métricas oficiais de inflação, sazonalidade, poder de compra e comparação regional (P1–P4).
-- Dado 100% público.
create table if not exists serie.sem_metricas_inflacao (
    indice                        text           not null,
    codigo_categoria              text           not null,
    nome_categoria                text           not null,
    nivel_categoria               text           not null,
    codigo_localidade             integer        not null,
    nome_localidade               text           not null,
    uf                            text,
    mes_referencia                date           not null,
    ano                           smallint       not null,
    mes_numero                    smallint       not null,
    variacao_mensal_pct           numeric(12, 4),
    variacao_acum_ano_pct         numeric(12, 4),
    variacao_acum_12m_pct         numeric(12, 4),
    peso_mensal_pct               numeric(12, 4),
    media_historica_mes_pct       numeric(12, 4),
    poder_de_compra_100_brl       numeric(14, 2),
    inflacao_acum_desde_2006_pct  numeric(12, 4),
    ipca_brasil_12m_pct           numeric(12, 4),
    diferenca_vs_brasil_12m_pp    numeric(12, 4),
    juro_real_12m_pct             numeric(12, 4),
    ganho_real_sm_12m_pct         numeric(12, 4)
);
comment on table serie.sem_metricas_inflacao is
    'Camada semântica (P1–P4): uma linha por índice x categoria (geral/grupo) x localidade x mês. Cópia de gold.sem_metricas_inflacao.';

create index if not exists sem_metricas_inflacao_consulta_idx
    on serie.sem_metricas_inflacao (indice, codigo_localidade, nivel_categoria, mes_referencia desc);

-- Recomendação oficial de reajuste por produto do lojista x mês (P5).
-- Contém dados privados por `id_lojista`: protegida por RLS abaixo.
create table if not exists serie.sem_recomendacao_reajuste (
    id_lojista                bigint         not null,
    hash_estabelecimento      text           not null,
    id_produto                bigint         not null,
    nome_produto              text           not null,
    codigo_subitem_ipca       text           not null,
    nome_subitem_ipca         text           not null,
    codigo_localidade         integer        not null,
    nome_localidade           text           not null,
    uf                        text,
    mes_referencia            date           not null,
    mes_ipca_referencia       date,
    origem_ipca               text,
    preco_brl                 numeric(14, 2) not null,
    custo_brl                 numeric(14, 2) not null,
    margem_pct                numeric(12, 4),
    variacao_preco_12m_pct    numeric(12, 4),
    ipca_acum_12m_pct         numeric(12, 4),
    defasagem_12m_pct         numeric(12, 4),
    reajuste_minimo_pct       numeric(12, 4),
    preco_sugerido_brl        numeric(14, 2) not null,
    faixa_urgencia            text           not null
);
comment on table serie.sem_recomendacao_reajuste is
    'Camada semântica (P5): uma linha por produto do lojista x mês, protegida por RLS por id_lojista. Cópia de gold.sem_recomendacao_reajuste.';

create index if not exists sem_recomendacao_reajuste_lojista_idx
    on serie.sem_recomendacao_reajuste (id_lojista, mes_referencia desc, id_produto);

-- Permissões: somente o pipeline escreve; Metabase lê tudo; lojista lê a série pública e
-- apenas as próprias linhas de recomendação (via RLS).
grant select, insert, delete on serie.sem_metricas_inflacao, serie.sem_recomendacao_reajuste
    to inflatrack_pipeline;
grant select on serie.sem_metricas_inflacao, serie.sem_recomendacao_reajuste
    to metabase_leitor, lojista_app;

-- Row Level Security (RLS) multi-tenant em serie.sem_recomendacao_reajuste:
-- * `lojista_app` só enxerga linhas cujo `id_lojista` corresponde a `app.id_lojista` na sessão;
--   sem a variável de sessão definida (ou vazia), devolve 0 linhas.
-- * `metabase_leitor` mantém visão administrativa de leitura no BI local.
-- * `inflatrack_pipeline` mantém acesso de leitura/escrita para recarga atômica.
alter table serie.sem_recomendacao_reajuste enable row level security;

drop policy if exists lojista_ve_so_propria_recomendacao on serie.sem_recomendacao_reajuste;
create policy lojista_ve_so_propria_recomendacao
    on serie.sem_recomendacao_reajuste
    for select
    to lojista_app
    using (id_lojista = nullif(current_setting('app.id_lojista', true), '')::bigint);

drop policy if exists metabase_le_recomendacoes on serie.sem_recomendacao_reajuste;
create policy metabase_le_recomendacoes
    on serie.sem_recomendacao_reajuste
    for select
    to metabase_leitor
    using (true);

drop policy if exists pipeline_gerencia_recomendacoes on serie.sem_recomendacao_reajuste;
create policy pipeline_gerencia_recomendacoes
    on serie.sem_recomendacao_reajuste
    for all
    to inflatrack_pipeline
    using (true)
    with check (true);

commit;
