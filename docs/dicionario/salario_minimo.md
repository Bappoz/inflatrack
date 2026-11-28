# Salário Mínimo e Cesta Básica (DIEESE) — Dicionário de Dados

## Contexto

Esta seção detalha o schema físico da fonte de dados da Pesquisa Nacional da Cesta Básica de Alimentos (DIEESE) no banco analítico compartilhado (**DuckDB** em `data/duckdb/inflatrack.duckdb`), conforme o [ADR 0002](../adr/0002-duckdb-unico.md), e sua cópia na vitrine `serie` do PostgreSQL local.

A fonte fornece a série histórica mensal (desde julho de 1994) do salário mínimo oficial federal (nominal) e do salário mínimo necessário calculado com base no preceito constitucional (CF/88, art. 7º, IV) e no custo de vida apurado nas capitais.

No estado atual, os dados coletados são os salários nominal e necessário. Não há uma série independente de custo da cesta básica no Delta; portanto, ela não pode ser apresentada como medida observada até que a equipe incorpore uma fonte e tabela próprias.

---

## Modelo Conceitual

A série de salário mínimo atua como referência mensal de poder de compra e renda familiar, cruzada pela chave `mes_referencia` (`YYYY-MM-01`) na Gold com o IPCA geral do Brasil:

<div class="diagrama">
--8<-- "docs/assets/diagramas/esquema-salario-minimo.svg"
</div>

---

## Entidades

### Gold (pipeline atual): `gold.fct_salario_minimo_mensal`

Uma linha por mês, de jul/1994 ao último mês do DIEESE, no schema `gold` do DuckDB e copiada para `serie.fct_salario_minimo_mensal` no Postgres (lida pelo Metabase e publicada no site via `p3_salario_minimo_real`). Junta a Silver `int_salario_minimo__mensal` ao IPCA geral do Brasil de `fct_inflacao_mensal` pela `dim_calendario`. Modelo: `dbt/models/marts/macro/fct_salario_minimo_mensal.sql`.

| Coluna | Descrição |
|---|---|
| `mes_referencia` | Primeiro dia do mês (`YYYY-MM-01`). Chave. |
| `salario_nominal`, `salario_necessario` | Valores do DIEESE em R$. |
| `multiplos_salario_necessario` | `salario_necessario / salario_nominal`. |
| `variacao_nominal_pct`, `variacao_necessario_pct` | Variação mensal, em %. |
| `media_movel_nominal_3m` | Média do salário nominal nos últimos 3 meses. |
| `variacao_nominal_12m_pct` | Reajuste do salário mínimo nominal em 12 meses. Nulo nos 12 primeiros meses. |
| `ipca_12m_pct` | IPCA acumulado em 12 meses, índice geral, Brasil. |
| `ganho_real_12m_pct` | `(1 + reajuste nominal 12m) / (1 + IPCA 12m) - 1`, em %. Positivo quando o piso subiu acima da inflação. |
| `mes_base_real` | Mês do número-índice usado na correção (o mais recente do IPCA). |
| `salario_nominal_real`, `salario_necessario_real` | Os valores de cada mês em reais de `mes_base_real`, corrigidos pelo número-índice do IPCA. |

### Tabela legada (E1): `main.salario_minimo`

Mantida apenas por compatibilidade histórica da Entrega 1 (`scripts/sql/setup_duckdb_salario_minimo.sql`). Para novas análises, utilize `gold.fct_salario_minimo_mensal`.

| Coluna | Tipo (DuckDB) | Chave | Descrição |
|---|---|---|---|
| `ano_mes` | `VARCHAR(7)` | PK | Ano e mês de apuração no formato `YYYY-MM` (ex.: `2026-08`). |
| `data_referencia` | `DATE` | | Data canônica referente ao primeiro dia do mês (`YYYY-MM-01`). |
| `ano` | `SMALLINT` | | Ano civil da observação (ex.: `2026`). |
| `mes` | `TINYINT` | | Mês civil da observação (1 a 12). |
| `salario_nominal` | `DOUBLE` | | Salário mínimo oficial federal vigente fixado por lei no mês de referência (em R$). |
| `salario_necessario` | `DOUBLE` | | Salário mínimo calculado pelo DIEESE necessário para suprir as despesas básicas de uma família de quatro pessoas (em R$). |
| `multiplo_necessario_nominal` | `DOUBLE` | | Múltiplo derivado pela razão entre o salário necessário e o nominal (`salario_necessario / salario_nominal`). |

---

## Consultas de Exemplo (Gold)

```sql
-- Série recente com ganho real em 12 meses e valores corrigidos pelo IPCA
SELECT mes_referencia,
       salario_nominal,
       salario_necessario,
       round(multiplos_salario_necessario, 2) AS vezes_nominal,
       ganho_real_12m_pct,
       salario_nominal_real
FROM gold.fct_salario_minimo_mensal
WHERE mes_referencia >= DATE '2024-01-01'
ORDER BY mes_referencia DESC;
```

---

## Bronze em Delta

As duas tabelas gravadas pelo coletor (`src/inflatrack/bronze/salario_minimo.py`) em `data/parquet/salario_minimo/`, em formato Delta, espelhadas em `bronze.salario_minimo_mes` no DuckDB por `src/inflatrack/loaders/load_salario_minimo.py`.

### `salario_minimo_resposta`

Armazena o HTML original integral recebido do DIEESE. Uma linha por resposta **diferente** (deduplicada por `hash_corpo`).

| Campo | Tipo | Descrição |
|---|---|---|
| `id_resposta` | string | Identificador da resposta: o hash SHA-256 do corpo |
| `_fonte` | string | Sempre `"salario_minimo"` |
| `_requisicao` | string | URL consultada no portal do DIEESE |
| `_ingerido_em` | timestamp (UTC) | Momento do download |
| `status_http` | smallint, nulo | Status HTTP da resposta (200, ou nulo se importado do Raw) |
| `tipo_conteudo` | string, nulo | `Content-Type` retornado pelo servidor |
| `corpo` | string | O documento HTML na íntegra |
| `hash_corpo` | string | SHA-256 do corpo (idempotência) |
| `tamanho_bytes` | bigint | Tamanho do documento em bytes |

### `salario_minimo_mes`

Série temporal extraída com **todas as linhas** da tabela HTML, tipada e sem descarte.

| Campo | Tipo | Descrição |
|---|---|---|
| `ano_mes` | string | Identificador mensal no formato `YYYY-MM` (ex.: `2026-08`) |
| `data_referencia` | date | Primeiro dia do mês (`YYYY-MM-01`), chave canônica de junção |
| `ano` | smallint | Ano civil da observação |
| `mes` | smallint | Mês civil da observação (1 a 12) |
| `salario_nominal` | decimal(12,2) | Salário mínimo oficial federal vigente (em R$) |
| `salario_necessario` | decimal(12,2) | Salário mínimo necessário apurado pelo DIEESE (em R$) |
| `_id_resposta` | string | Chave estrangeira para `salario_minimo_resposta.id_resposta` |
| `_fonte` | string | Sempre `"salario_minimo"` |
| `_requisicao` | string | URL que originou a observação |
| `_ingerido_em` | timestamp (UTC) | Carimbo temporal da ingestão |

**Granularidade:** uma linha por mês apurado × `salario_nominal` × `salario_necessario`. Caso o DIEESE retifique um mês já divulgado, a alteração entra como **linha nova** (*insert-only*).

O modelo `silver.int_salario_minimo__mensal` consolida a última revisão de cada mês, calcula a razão entre salário necessário e nominal, as variações e a média móvel nominal de três meses.
