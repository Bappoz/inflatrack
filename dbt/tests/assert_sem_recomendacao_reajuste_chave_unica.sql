-- Grão declarado: uma linha por produto do lojista x mês.
select id_produto, mes_referencia, count(*) as linhas
from {{ ref('sem_recomendacao_reajuste') }}
group by all
having count(*) > 1
