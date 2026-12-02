-- Camada Semântica (E4) — Métricas oficiais de inflação, sazonalidade, poder de compra e
-- comparação regional (Perguntas P1, P2, P3 e P4; PLAN_E3_E4.md, Seção 5.2).
--
-- Grão declarado: uma linha por índice (IPCA/INPC) x categoria (geral ou grupo) x localidade x mês.
-- Fonte única da verdade para painel (Metabase), consumo web e auditorias: concentra as fórmulas
-- oficiais num único modelo versionado e testado pelo dbt.

with inflacao as (
    select
        f.indice,
        f.codigo_categoria,
        c.nome_categoria,
        f.nivel_categoria,
        f.codigo_localidade,
        l.nome_localidade,
        l.uf,
        f.mes_referencia,
        cal.ano,
        cal.mes as mes_numero,
        f.variacao_mensal_pct,
        f.variacao_acum_ano_pct,
        f.variacao_acum_12m_pct,
        f.peso_mensal_pct,
        f.numero_indice
    from {{ ref('fct_inflacao_mensal') }} as f
    inner join {{ ref('dim_localidade') }} as l
        on l.codigo_localidade = f.codigo_localidade
    inner join {{ ref('dim_calendario') }} as cal
        on cal.mes_referencia = f.mes_referencia
    left join {{ ref('dim_cesta_ipca_scd2') }} as c
        on c.id_versao_cesta = f.id_versao_cesta
    where f.nivel_categoria in ('geral', 'grupo')
),

-- P4: referência nacional (Brasil, codigo_localidade = 1) no mesmo índice, categoria e mês.
brasil as (
    select
        indice,
        codigo_categoria,
        mes_referencia,
        variacao_acum_12m_pct as ipca_brasil_12m_pct
    from inflacao
    where codigo_localidade = 1
),

-- P2: sazonalidade histórica (média da variação mensal naquele mês do ano, naquela praça/categoria).
sazonalidade as (
    select
        indice,
        codigo_categoria,
        codigo_localidade,
        mes_numero,
        cast(round(avg(variacao_mensal_pct), 4) as decimal(12, 4)) as media_historica_mes_pct
    from inflacao
    where variacao_mensal_pct is not null
    group by all
),

-- P3: número-índice base de jan/2006 (IPCA geral Brasil, série 1737) para perda de poder de compra.
base_2006 as (
    select numero_indice as numero_indice_2006
    from {{ ref('fct_inflacao_mensal') }}
    where indice = 'IPCA'
      and codigo_localidade = 1
      and nivel_categoria = 'geral'
      and mes_referencia = date '2006-01-01'
      and numero_indice is not null
    limit 1
),

macro as (
    select mes_referencia, juro_real_12m_pct
    from {{ ref('fct_macroeconomia_mensal') }}
),

salario as (
    select mes_referencia, ganho_real_12m_pct as ganho_real_sm_12m_pct
    from {{ ref('fct_salario_minimo_mensal') }}
)

select
    i.indice,
    i.codigo_categoria,
    coalesce(i.nome_categoria, i.codigo_categoria) as nome_categoria,
    i.nivel_categoria,
    i.codigo_localidade,
    i.nome_localidade,
    i.uf,
    i.mes_referencia,
    i.ano,
    i.mes_numero,
    i.variacao_mensal_pct,
    i.variacao_acum_ano_pct,
    i.variacao_acum_12m_pct,
    i.peso_mensal_pct,
    s.media_historica_mes_pct,
    case
        when i.indice = 'IPCA'
         and i.codigo_localidade = 1
         and i.nivel_categoria = 'geral'
         and i.mes_referencia >= date '2006-01-01'
         and i.numero_indice is not null
         and b.numero_indice_2006 is not null
        then cast(round(100 * b.numero_indice_2006 / nullif(i.numero_indice, 0), 2) as decimal(14, 2))
    end as poder_de_compra_100_brl,
    case
        when i.indice = 'IPCA'
         and i.codigo_localidade = 1
         and i.nivel_categoria = 'geral'
         and i.mes_referencia >= date '2006-01-01'
         and i.numero_indice is not null
         and b.numero_indice_2006 is not null
        then cast(round((i.numero_indice / nullif(b.numero_indice_2006, 0) - 1) * 100, 4) as decimal(12, 4))
    end as inflacao_acum_desde_2006_pct,
    br.ipca_brasil_12m_pct,
    cast(
        round(i.variacao_acum_12m_pct - br.ipca_brasil_12m_pct, 4)
        as decimal(12, 4)
    ) as diferenca_vs_brasil_12m_pp,
    m.juro_real_12m_pct,
    sm.ganho_real_sm_12m_pct
from inflacao as i
left join brasil as br
    on br.indice = i.indice
   and br.codigo_categoria = i.codigo_categoria
   and br.mes_referencia = i.mes_referencia
left join sazonalidade as s
    on s.indice = i.indice
   and s.codigo_categoria = i.codigo_categoria
   and s.codigo_localidade = i.codigo_localidade
   and s.mes_numero = i.mes_numero
left join base_2006 as b
    on true
left join macro as m
    on m.mes_referencia = i.mes_referencia
left join salario as sm
    on sm.mes_referencia = i.mes_referencia
