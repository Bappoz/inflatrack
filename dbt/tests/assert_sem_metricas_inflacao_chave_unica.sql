-- Grão declarado: uma linha por índice x categoria (geral/grupo) x localidade x mês.
select indice, codigo_categoria, codigo_localidade, mes_referencia, count(*) as linhas
from {{ ref('sem_metricas_inflacao') }}
group by all
having count(*) > 1
