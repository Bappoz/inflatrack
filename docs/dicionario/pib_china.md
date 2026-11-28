# PIB da China (World Bank) — Dicionário de Dados

## Contexto

Desde a Entrega 3, a coleta e a modelagem de **China (`CHN`), EUA (`USA`) e Rússia (`RUS`)** foram unificadas no pipeline de PIB Internacional no banco analítico `data/duckdb/inflatrack.duckdb` ([ADR 0002](../adr/0002-duckdb-unico.md)):

- **Cliente HTTP:** `src/inflatrack/clients/worldbank.py` (indicadores `NY.GDP.MKTP.KD.ZG` e `NY.GDP.MKTP.CD`)
- **Bronze Delta:** `src/inflatrack/bronze/pib_internacional.py` (`just bronze-pib-china` ou `just bronze-pib-internacional`) → `data/parquet/pib_china/` (`resposta/` e `indicador/`)
- **Loader DuckDB:** `src/inflatrack/loaders/load_pib_internacional.py` → unifica os três países em `bronze.pib_internacional_indicador`
- **Silver e Gold (`dbt`):** `silver.stg_pib_internacional__indicador` → **`gold.fct_pib_internacional_anual`**

> Os scripts legados da E1 (`scripts/setup_duckdb_pib_china.sql`, `load_pib_china.py`, `ingest_pib_china.py` e a tabela `main.pib_china`) foram removidos na refatoração da E3.

!!! info "Sem dado pessoal"
    Agregado macroeconômico de um país, publicado por organismo multilateral. Nenhuma pessoa é identificável.

!!! warning "As duas colunas não são comparáveis entre si"
    `crescimento_pib_pct` é real (volume, descontada a inflação) e `pib_nominal_usd` é nominal em dólar corrente. A variação de `pib_nominal_usd` entre dois anos **não** reproduz `crescimento_pib_pct`: ela embute inflação chinesa e câmbio yuan/dólar. Para taxa de crescimento, use sempre `crescimento_pib_pct`.

## Modelo Conceitual

<div class="diagrama">
--8<-- "docs/assets/diagramas/esquema-pib-china.svg"
</div>

## Entidades atuais

### `bronze.pib_internacional_indicador` (Delta → DuckDB)

Tabela unificada na Bronze contendo os registros brutos extraídos de `CHN`, `USA` e `RUS` (com `_id_resposta`, `_fonte`, `_requisicao` e `_ingerido_em`), preservando nulos quando a API devolve `value: null`.

### `gold.fct_pib_internacional_anual` (dbt)

Tabela fato anual comparativa de China, EUA e Rússia (`dbt/models/marts/macro/fct_pib_internacional_anual.sql`). Para filtrar a China, use `pais_iso3 = 'CHN'`.

| Campo | Tipo | Descrição |
|---|---|---|
| `ano` | INTEGER | Ano civil da observação (desde 1960 para a China) |
| `data_referencia` | DATE | Primeiro dia do ano (`YYYY-01-01`) |
| `pais_iso3` | VARCHAR | Código ISO-3 do país (`'CHN'`, `'USA'`, `'RUS'`) |
| `pais_nome` | VARCHAR | Nome do país (`'China'`, etc.) |
| `crescimento_pib_pct` | DECIMAL | Crescimento real anual do PIB em % (`NY.GDP.MKTP.KD.ZG`); pode ser nulo em anos sem publicação |
| `pib_nominal_usd` | DECIMAL | PIB nominal a preços correntes em USD (`NY.GDP.MKTP.CD`); pode ser nulo |

> Esta tabela atualmente reside apenas no DuckDB (`gold`) e ainda não entra na cópia para `serie` no PostgreSQL.

## Exemplos de Uso (Gold)

```sql
-- Últimos 10 anos de crescimento real e PIB nominal da China
SELECT ano,
       crescimento_pib_pct,
       pib_nominal_usd / 1e12 AS pib_trilhoes_usd
FROM gold.fct_pib_internacional_anual
WHERE pais_iso3 = 'CHN'
  AND crescimento_pib_pct IS NOT NULL
ORDER BY ano DESC
LIMIT 10;

-- Cruzamento: crescimento chinês vs. preço médio anual do índice global de commodities (Silver)
SELECT p.ano,
       p.crescimento_pib_pct,
       AVG(c.media) AS indice_commodities_medio
FROM gold.fct_pib_internacional_anual p
JOIN silver.int_commodities__mensal c
  ON YEAR(c.mes_referencia) = p.ano
WHERE p.pais_iso3 = 'CHN'
  AND c.symbol = 'ALL_COMMODITIES'
  AND p.ano >= 2000
GROUP BY p.ano, p.crescimento_pib_pct
ORDER BY p.ano DESC;
```

## Referências

- [API de indicadores do Banco Mundial](https://datahelpdesk.worldbank.org/knowledgebase/articles/889392-about-the-indicators-api-documentation)
- [Crescimento do PIB (NY.GDP.MKTP.KD.ZG) — China](https://data.worldbank.org/indicator/NY.GDP.MKTP.KD.ZG?locations=CN)
- [PIB nominal em USD (NY.GDP.MKTP.CD) — China](https://data.worldbank.org/indicator/NY.GDP.MKTP.CD?locations=CN)
- Modelos dbt: `dbt/models/staging/pib_internacional/` e `dbt/models/marts/macro/fct_pib_internacional_anual.sql`
- Caracterização da origem: [PIB da China (World Bank)](../fontes/pib_china.md)
- Decisão do banco: [ADR 0002 — DuckDB único](../adr/0002-duckdb-unico.md)
