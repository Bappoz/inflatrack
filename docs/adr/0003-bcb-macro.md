# 0003 — Calendário civil para séries diárias do Banco Central

- **Status:** substituído pelo grão mensal na E3 *(gatilho de revisão disparado: o OLTP passou a registrar `venda_mensal` em vez de vendas diárias)*
- **Data:** 2026-09-25
- **Revisado em:** 2026-12-01
- **Decisores:** Squad InflaTrack

> **Registro de decisão revista no semestre (retrospectiva de ADRs):** este ADR foi proposto e implementado na E1/E2 quando se presumia cruzamento diário com vendas do lojista. Na E3, a modelagem confirmou que o domínio de remarcação do lojista e o IPCA operam no **grão mensal (`mes_referencia = YYYY-MM-01`)** e que o OLTP grava `venda_mensal`. O gatilho disparou na prática e a decisão foi formalmente superada pela agregação mensal direta na Silver (`int_macroeconomia__mensal`).

## Contexto

As APIs Olinda/PTAX (Dólar comercial) e SGS série 11 (Taxa Selic efetiva diária) do Banco Central publicam dados **somente em dias úteis** (~252 observações/ano). Na concepção inicial da E1, presumia-se que o lojista registraria vendas diárias — inclusive em sábados, domingos e feriados —, de modo que um `JOIN` direto por `data_referencia` deixaria ~32% dos dias do ano sem cotação cambial nem taxa de juros.

**Caracterização da carga (medida na E1/E2):**
- Dólar PTAX (2020–2026): ~4.000+ boletins intradiários brutos deduplicados para ~252 dias úteis/ano (~1.700 dias úteis no histórico; ~365 linhas/ano se expandido para calendário civil).
- Selic SGS série 11 (2020–2026): ~252 taxas efetivas diárias/ano (ordem de grandeza `0,04%–0,05%` ao dia, **não** a meta anual do Copom — série 432).
- Volume em disco: < 3 MB no total; leitura 100% local no arquivo único do DuckDB ([ADR 0002](0002-duckdb-unico.md)).

## Alternativas consideradas

### A. Opção nula — Armazenar apenas os dias úteis publicados pelo BCB

Manter somente as datas devolvidas pelas APIs Olinda e SGS, deixando que cada consulta ou modelo analítico trate lacunas de fins de semana e feriados.

- **Por que é viável:** zero dado sintético/imputado na base, menor número de linhas (~32% menor) e fidelidade estrita à origem.
- **O que cobra:** qualquer consumidor que cruzar por data diária precisa reimplementar `ASOF JOIN` ou regra de "último valor conhecido", abrindo margem para divergências silenciosas entre consultas; por outro lado, **para agregações mensais**, trabalhar só com dias úteis evita inflar a média ou a capitalização composta da Selic com dias repetidos.

### B. Calendário civil completo com *forward fill* e coluna sentinela `observado` *(adotada na E1/E2)*

Reindexar a série para todos os 365 dias civis (`freq="D"`), carregar o último valor útil conhecido (`ffill`) com lookback defensivo de 10 dias e marcar as linhas imputadas com `observado = false`.

- **O que oferece:** `JOIN` diário direto por igualdade de data sem perder vendas de fim de semana, mantendo filtro explícito (`WHERE observado`) para análises estatísticas puras.
- **O que cobra:** cria ~32% de linhas artificiais (`observado = false`), exige lookback defensivo e falha na borda inicial quando não existe cotação anterior; além disso, **comete erro grave se alguém compuser a Selic diária sem filtrar `observado = true`**, pois capitalizaria juros em sábados e domingos.

### C. Preservar dias úteis na Bronze Delta e consolidar no grão mensal na Silver (`dbt`) *(adotada na E3 — decisão vigente)*

A Bronze Delta (`bronze/dolar.py` e `bronze/selic.py`) guarda **apenas os boletins e taxas reais publicados pelo BCB**; a camada Silver (`stg_dolar__cotacao_diaria`, `stg_selic__taxa_diaria` e `int_macroeconomia__mensal`) deduplica o fechamento PTAX, computa média, fechamento, médias móveis (3m/6m/12m), volatilidade e a **capitalização composta exata da Selic** (`exp(sum(ln(1 + taxa/100))) - 1`) exclusivamente sobre os dias úteis publicados, registrando `dias_uteis_dolar` e `dias_uteis_selic`.

- **O que oferece:** alinha Dólar e Selic ao mesmo grão `mes_referencia = YYYY-MM-01` do IPCA e de `venda_mensal`, elimina risco de capitalizar juros em fins de semana e mantém a Bronze 100% fiel à origem.
- **O que cobra:** não suporta cruzamento diário pronto sem construir uma view diária dedicada na Silver.

## Medição

| Alternativa | Linhas/ano por série | Linhas artificiais (`observado = false`) | Risco na Selic composta | Alinhamento com IPCA / `venda_mensal` |
|---|---|---|---|---|
| **A. Opção nula (só dias úteis)** | ~252 | 0% | Nenhum | Exige agregação mensal |
| **B. Calendário civil (`ffill`, E1/E2)** | ~365 | ~32% (~113 dias/ano) | Alto se esquecer `WHERE observado` | Exige agregação mensal filtrada |
| **C. Bronze útil + Silver mensal (E3/E4)** | ~252 (Bronze) → **12 (Silver/Gold)** | 0% | **Eliminado** (validado em `int_macroeconomia__mensal`) | **Direto** (`mes_referencia = YYYY-MM-01`) |

Evidências no repositório:
- Carga e idempotência da Bronze Delta: `tests/integration/test_bronze_dolar.py` e `tests/integration/test_bronze_selic.py`.
- Cálculo mensal e juro real de Fisher (`fct_macroeconomia_mensal`): `dbt/models/intermediate/int_macroeconomia__mensal.sql`, `dbt/models/marts/macro/fct_macroeconomia_mensal.sql` e `dbt/tests/assert_macroeconomia_*.sql`.

## Decisão

1. **Decisão original (E1/E2):** Alternativa B foi implementada nos carregadores legados `ingest_dolar.py` e `ingest_selic.py`, junto à regra permanente de tratar a série SGS 11 como taxa efetiva **diária em percentual** (nunca anualizada nem confundida com a meta Copom — série 432).
2. **Revisão e substituição (E3/E4):** adotamos a **Alternativa C**. Os carregadores legados foram removidos na E3; a Bronze guarda somente dias úteis publicados pelo BCB e a Silver consolida tudo no grão mensal (`mes_referencia = YYYY-MM-01`). A regra sobre a semântica da série SGS 11 continua **plenamente vigente**.

## Consequências

**O que ganhamos (com a substituição pela Alternativa C):**
- Alinhamento nativo entre Dólar, Selic, IPCA (`fct_inflacao_mensal`) e `venda_mensal` do lojista sem gerar linhas sintéticas.
- Cálculo exato da Selic acumulada mensal e em 12 meses (capitalização composta apenas em dias úteis), conferido contra o IPCA na fórmula de Fisher (`juro_real_12m_pct`).
- Rastreabilidade completa de cobertura via `dias_uteis_dolar` e `dias_uteis_selic`.

**O que perdemos:**
- Não existe mais tabela diária pronta com fins de semana preenchidos no DuckDB; análises intradiárias ou diárias de vendas precisariam criar uma view dedicada com `ASOF JOIN` ou macro de *forward fill* no dbt.

**O que se torna irreversível (ou custo de reversão):**
- **Nada se torna irreversível.** Como a Bronze Delta (`data/parquet/dolar/boletim/` e `data/parquet/selic/taxa_dia/`) preserva integralmente todos os boletins e taxas originais por dia útil desde 2020, reimplementar uma view diária com calendário civil e `ffill` no dbt custa apenas um novo modelo SQL em `dbt/models/staging/`, sem reingerir nenhuma API.

## Gatilho de revisão

Reabrir a necessidade de calendário civil diário (criar modelo diário no dbt sobre a Bronze existente) se:

- O schema transacional do lojista evoluir de `venda_mensal` para **vendas diárias ou por cupom fiscal (PDV)** com exigência de cruzamento cambial no dia exato da transação; **ou**
- O modelo preditivo passar a exigir features de frequência diária/semanal em vez do horizonte mensal do IPCA.
