-- Camada Semântica (E4) — Métrica oficial de defasagem e recomendação mínima de reajuste do
-- lojista (Pergunta P5; PLAN_E3_E4.md, Seção 5.2).
--
-- Grão declarado: uma linha por produto do lojista x mês (mes_referencia = YYYY-MM-01).
-- Consome apenas tabelas do grupo `gold` (fct_reajuste_lojista e dimensões), mantendo o
-- analitico_job desacoplado do treino mensal do XGBoost (grupo `predicao`).
-- Na vitrine PostgreSQL (`serie.sem_recomendacao_reajuste`, migration 0008), esta tabela é
-- protegida por Row Level Security (RLS) por `id_lojista` para o papel `lojista_app`.

with reajuste as (
    select * from {{ ref('fct_reajuste_lojista') }}
),

cesta_atual as (
    select
        codigo_categoria,
        nome_categoria
    from {{ ref('dim_cesta_ipca_scd2') }}
    where indice = 'IPCA'
      and versao_atual = true
    qualify row_number() over (partition by codigo_categoria order by vigencia_inicio desc) = 1
),

cesta_vigente as (
    select
        codigo_categoria,
        nome_categoria,
        vigencia_inicio,
        vigencia_fim
    from {{ ref('dim_cesta_ipca_scd2') }}
    where indice = 'IPCA'
)

select
    r.id_lojista,
    r.hash_estabelecimento,
    r.id_produto,
    coalesce(dp.nome_produto, 'Produto #' || cast(r.id_produto as varchar)) as nome_produto,
    r.codigo_subitem_ipca,
    coalesce(cv.nome_categoria, ca.nome_categoria, r.codigo_subitem_ipca) as nome_subitem_ipca,
    r.codigo_localidade,
    l.nome_localidade,
    l.uf,
    r.mes_referencia,
    r.mes_ipca_referencia,
    r.origem_ipca,
    r.preco_brl,
    r.custo_brl,
    r.margem_pct,
    r.variacao_preco_12m_pct,
    r.ipca_acum_12m_pct,
    r.defasagem_12m_pct,
    r.reajuste_minimo_pct,
    cast(
        round(r.preco_brl * (1 + coalesce(r.reajuste_minimo_pct, 0) / 100), 2)
        as decimal(14, 2)
    ) as preco_sugerido_brl,
    case
        when r.reajuste_minimo_pct is null or r.reajuste_minimo_pct <= 0 then 'sem_defasagem'
        when r.reajuste_minimo_pct < 5 then 'atencao'
        else 'critico'
    end as faixa_urgencia
from reajuste as r
inner join {{ ref('dim_localidade') }} as l
    on l.codigo_localidade = r.codigo_localidade
left join {{ ref('dim_produto_preco_scd2') }} as dp
    on dp.id_versao_preco = r.id_versao_preco
left join cesta_vigente as cv
    on cv.codigo_categoria = r.codigo_subitem_ipca
   and r.mes_referencia >= cv.vigencia_inicio
   and (cv.vigencia_fim is null or r.mes_referencia < cv.vigencia_fim)
left join cesta_atual as ca
    on ca.codigo_categoria = r.codigo_subitem_ipca
