# Macroeconomia (Dólar e Selic) — Dicionário de Dados

## Contexto

Modelagem das duas séries diárias do Banco Central do Brasil: cotação do **Dólar Comercial (PTAX)** pela API Olinda (`CotacaoDolarPeriodo`) e **Taxa SELIC efetiva diária** (série 11 do SGS).

Desde a Entrega 3, ambas seguem integralmente o pipeline Medallion no arquivo único `data/duckdb/inflatrack.duckdb` ([ADR 0002](../adr/0002-duckdb-unico.md)):

1. **Coleta e Bronze Delta:** `src/inflatrack/bronze/dolar.py` e `src/inflatrack/bronze/selic.py` gravam payload bruto + tabelas extraídas em `data/parquet/dolar/` e `data/parquet/selic/`.
2. **Carga DuckDB (`bronze.*`):** `src/inflatrack/loaders/load_dolar.py` e `src/inflatrack/loaders/load_selic.py` espelham o Delta em `bronze.dolar_boletim` e `bronze.selic_taxa`.
3. **Silver (`dbt`):** `silver.stg_dolar__cotacao_diaria`, `silver.stg_selic__taxa_diaria` e `silver.int_macroeconomia__mensal` agregam os dias úteis publicados ao grão mensal (`mes_referencia = YYYY-MM-01`).
4. **Gold (`dbt` → `serie`):** `gold.fct_macroeconomia_mensal` cruza câmbio, juros e IPCA de 12 meses do Brasil (calculando o juro real de 12 meses) e é copiada para `serie.fct_macroeconomia_mensal` no PostgreSQL local.

!!! info "Sem dado pessoal"
    Cotação de referência e taxa de juros oficiais, ambas agregados nacionais. Nenhuma pessoa é identificável.

!!! note "Relação com o ADR 0003 (calendário civil)"
    Na Entrega 1, os carregadores legados (`ingest_dolar.py` e `ingest_selic.py`, hoje removidos) geravam as tabelas `dolar_cotacao` e `selic_taxa` com calendário civil preenchido via `ffill()` e coluna `observado`. Na trilha atual (E3/E4), a Bronze guarda apenas os dias úteis publicados e a Silver agrega diretamente para o grão mensal, contando `dias_uteis_dolar` e `dias_uteis_selic` — ver [ADR 0003](../adr/0003-bcb-macro.md#estado-de-implementacao).

## Modelo Conceitual

<div class="diagrama">
--8<-- "docs/assets/diagramas/esquema-macroeconomia.svg"
</div>

## Camadas atuais (Bronze → Silver → Gold)

| Camada | Tabela / Modelo | Caminho / Schema | Papel |
|---|---|---|---|
| **Raw (Delta)** | `dolar_resposta`, `selic_resposta` | `data/parquet/{dolar,selic}/resposta/` | Payloads JSON originais indexados por SHA-256 |
| **Bronze (Delta)** | `dolar_boletim`, `selic_taxa_dia` | `data/parquet/{dolar,selic}/{boletim,taxa_dia}/` | Boletins intradiários do PTAX e taxas diárias da Selic tipadas, particionados por ano |
| **Bronze (DuckDB)** | `bronze.dolar_boletim`, `bronze.selic_taxa` | `inflatrack.duckdb` | Espelhamento incremental do Delta Lake |
| **Silver (Staging)** | `silver.stg_dolar__cotacao_diaria`, `silver.stg_selic__taxa_diaria` | `dbt/models/staging/{dolar,selic}/` | Deduplicação do último boletim útil do dia (Dólar) e padronização de tipos (`DECIMAL(18,6)`) |
| **Silver (Intermediate)** | `silver.int_macroeconomia__mensal` | `dbt/models/intermediate/` | Grão mensal (`mes_referencia = YYYY-MM-01`): médias mensais, fechamento, variações, médias móveis (3m, 6m, 12m), volatilidade e contagem de `dias_uteis_*` |
| **Gold** | `gold.fct_macroeconomia_mensal` | `dbt/models/marts/macro/` | Fato mensal cruzando Dólar, Selic acumulada/anualizada, IPCA 12m Brasil e juro real 12m; copiada para `serie.fct_macroeconomia_mensal` |

### `gold.fct_macroeconomia_mensal`

Uma linha por mês (`mes_referencia = YYYY-MM-01`), do primeiro ao último mês com Dólar ou Selic, ligada à `gold.dim_calendario`.

| Campo | Descrição |
|---|---|
| `mes_referencia` | Primeiro dia do mês (`DATE`, PK / FK `dim_calendario`) |
| `dolar_*` | Média mensal, fechamento, variação mensal e médias móveis do Dólar PTAX de venda |
| `selic_acumulada_12m_pct` | Produto composto das 12 taxas Selic mensais acumuladas (nulo nos primeiros 11 meses) |
| `ipca_12m_pct` | IPCA acumulado em 12 meses, índice geral, Brasil (`gold.fct_inflacao_mensal`) |
| `juro_real_12m_pct` | `(1 + Selic 12m) / (1 + IPCA 12m) - 1`, em % |

!!! danger "A série 11 do SGS é taxa efetiva ao dia"
    `taxa_dia_pct` representa o percentual efetivo de um dia útil (ordem de grandeza `0,05%`), e **não** a taxa anualizada nem a meta do Copom (série 432). A anualização e o acumulado em 12 meses são feitos por **composição**, nunca por multiplicação linear.

## Exemplos de Uso (Gold)

```sql
-- Câmbio, Selic 12m, IPCA 12m e juro real nos últimos 12 meses no DuckDB
SELECT mes_referencia,
       selic_acumulada_12m_pct,
       ipca_12m_pct,
       juro_real_12m_pct
FROM gold.fct_macroeconomia_mensal
ORDER BY mes_referencia DESC
LIMIT 12;
```

## Referências

- [API Olinda/PTAX — cotações de moedas](https://dadosabertos.bcb.gov.br/dataset/taxas-de-cambio-todos-os-boletins-diarios)
- [Sistema Gerenciador de Séries Temporais (SGS) — série 11](https://www3.bcb.gov.br/sgspub/localizarseries/localizarSeries.do?method=prepararTelaLocalizarSeries)
- Modelos dbt: `dbt/models/staging/dolar/`, `dbt/models/staging/selic/`, `dbt/models/intermediate/int_macroeconomia__mensal.sql` e `dbt/models/marts/macro/fct_macroeconomia_mensal.sql`
- Caracterização das origens: [Dólar Comercial (BCB/Olinda)](../fontes/dolar.md) e [Taxa SELIC (BCB/SGS)](../fontes/selic.md)
- Decisões: [ADR 0002 — DuckDB único](../adr/0002-duckdb-unico.md) e [ADR 0003 — Séries macro diárias](../adr/0003-bcb-macro.md)
