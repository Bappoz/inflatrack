# PIB dos Estados Unidos (World Bank) — Dicionário de Dados

## Contexto

Série anual do PIB dos Estados Unidos (`USA`) extraída da API do Banco Mundial (`NY.GDP.MKTP.KD.ZG` e `NY.GDP.MKTP.CD`). Desde a E3, compartilha o pipeline unificado de PIB Internacional no `data/duckdb/inflatrack.duckdb` ([ADR 0002](../adr/0002-duckdb-unico.md)):

- **Bronze Delta:** `data/parquet/pib_usa/` (`resposta/` e `indicador/`), gravada por `src/inflatrack/bronze/pib_internacional.py` (`just bronze-pib-usa`)
- **Bronze DuckDB:** `bronze.pib_internacional_indicador` (`src/inflatrack/loaders/load_pib_internacional.py`)
- **Silver e Gold (`dbt`):** `silver.stg_pib_internacional__indicador` → **`gold.fct_pib_internacional_anual`** (`pais_iso3 = 'USA'`)

!!! info "Sem dado pessoal"
    Agregado macroeconômico global publicado por organismo multilateral. Nenhuma pessoa é identificável.

!!! warning "As duas colunas não são comparáveis entre si"
    `crescimento_pib_pct` é real (descontada a inflação) e `pib_nominal_usd` é nominal em dólar corrente.

## Entidade na Gold (`gold.fct_pib_internacional_anual`)

Uma linha por `(ano, pais_iso3)`. O histórico dos EUA começa em 1960.

| Campo | Tipo | Descrição |
|---|---|---|
| `ano` | INTEGER | Ano civil de referência |
| `data_referencia` | DATE | Primeiro dia do ano (`YYYY-01-01`) |
| `pais_iso3` | VARCHAR | `'USA'` |
| `pais_nome` | VARCHAR | Nome do país |
| `crescimento_pib_pct` | DECIMAL | Crescimento real anual do PIB em % (`NY.GDP.MKTP.KD.ZG`); anulável no ano mais recente |
| `pib_nominal_usd` | DECIMAL | PIB nominal em dólares correntes (`NY.GDP.MKTP.CD`); anulável |

## Exemplo de Uso (Gold)

```sql
-- Histórico recente do PIB norte-americano em trilhões de USD
SELECT ano,
       crescimento_pib_pct,
       pib_nominal_usd / 1e12 AS pib_trilhoes_usd
FROM gold.fct_pib_internacional_anual
WHERE pais_iso3 = 'USA'
  AND crescimento_pib_pct IS NOT NULL
ORDER BY ano DESC
LIMIT 10;
```

## Referências

- [Crescimento do PIB (NY.GDP.MKTP.KD.ZG) — EUA](https://data.worldbank.org/indicator/NY.GDP.MKTP.KD.ZG?locations=US)
- [PIB nominal em USD (NY.GDP.MKTP.CD) — EUA](https://data.worldbank.org/indicator/NY.GDP.MKTP.CD?locations=US)
- Modelos dbt: `dbt/models/staging/pib_internacional/` e `dbt/models/marts/macro/fct_pib_internacional_anual.sql`
- Caracterização da origem: [PIB dos EUA (World Bank)](../fontes/pib_usa.md)
- Decisão do banco: [ADR 0002 — DuckDB único](../adr/0002-duckdb-unico.md)
