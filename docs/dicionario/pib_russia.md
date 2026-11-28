# PIB da Rússia (World Bank) — Dicionário de Dados

## Contexto

Série anual do PIB da Rússia (`RUS`) extraída da API do Banco Mundial (`NY.GDP.MKTP.KD.ZG` e `NY.GDP.MKTP.CD`). Desde a E3, compartilha o pipeline unificado de PIB Internacional no `data/duckdb/inflatrack.duckdb` ([ADR 0002](../adr/0002-duckdb-unico.md)):

- **Bronze Delta:** `data/parquet/pib_russia/` (`resposta/` e `indicador/`), gravada por `src/inflatrack/bronze/pib_internacional.py` (`just bronze-pib-russia`)
- **Bronze DuckDB:** `bronze.pib_internacional_indicador` (`src/inflatrack/loaders/load_pib_internacional.py`)
- **Silver e Gold (`dbt`):** `silver.stg_pib_internacional__indicador` → **`gold.fct_pib_internacional_anual`** (`pais_iso3 = 'RUS'`)

!!! info "Sem dado pessoal"
    Agregado macroeconômico global publicado por organismo multilateral. Nenhuma pessoa é identificável.

!!! warning "As duas colunas não são comparáveis entre si"
    `crescimento_pib_pct` é real (descontada a inflação) e `pib_nominal_usd` é nominal em dólar corrente.

## Entidade na Gold (`gold.fct_pib_internacional_anual`)

Uma linha por `(ano, pais_iso3)`. O histórico da Rússia inicia por volta de 1989/1990.

| Campo | Tipo | Descrição |
|---|---|---|
| `ano` | INTEGER | Ano civil de referência |
| `data_referencia` | DATE | Primeiro dia do ano (`YYYY-MM-01`) |
| `pais_iso3` | VARCHAR | `'RUS'` |
| `pais_nome` | VARCHAR | Nome do país |
| `crescimento_pib_pct` | DECIMAL | Crescimento real anual do PIB em % (`NY.GDP.MKTP.KD.ZG`); anulável |
| `pib_nominal_usd` | DECIMAL | PIB nominal em dólares correntes (`NY.GDP.MKTP.CD`); anulável |

## Exemplo de Uso (Gold)

```sql
-- PIB da Rússia x preço médio anual do Petróleo Brent (Silver)
SELECT r.ano,
       r.crescimento_pib_pct,
       AVG(c.media) AS brent_medio_usd
FROM gold.fct_pib_internacional_anual r
JOIN silver.int_commodities__mensal c
  ON YEAR(c.mes_referencia) = r.ano
WHERE r.pais_iso3 = 'RUS'
  AND c.symbol = 'BRENT'
  AND r.ano >= 2000
GROUP BY r.ano, r.crescimento_pib_pct
ORDER BY r.ano DESC;
```

## Referências

- [Crescimento do PIB (NY.GDP.MKTP.KD.ZG) — Rússia](https://data.worldbank.org/indicator/NY.GDP.MKTP.KD.ZG?locations=RU)
- [PIB nominal em USD (NY.GDP.MKTP.CD) — Rússia](https://data.worldbank.org/indicator/NY.GDP.MKTP.CD?locations=RU)
- Modelos dbt: `dbt/models/staging/pib_internacional/` e `dbt/models/marts/macro/fct_pib_internacional_anual.sql`
- Caracterização da origem: [PIB da Rússia (World Bank)](../fontes/pib_russia.md)
- Decisão do banco: [ADR 0002 — DuckDB único](../adr/0002-duckdb-unico.md)
