# Catálogo de Dados e Mapa de Linhagem

Este documento reúne o inventário consolidado dos ativos de dados do **InflaTrack** em todas as camadas e o fluxo de linhagem ponta a ponta — da coleta nas APIs públicas e do banco transacional do lojista até o Metabase, a aplicação web (`inflatrack.vercel.app`) e a assistente Felícia.

Para definições coluna a coluna de cada domínio, consulte o [Dicionário de Dados](../dicionario/dicionario.md).

---

## 1. Mapa de Linhagem Ponta a Ponta

```mermaid
flowchart LR
    subgraph Origens["0. Origens"]
        APIs["11 Fontes Públicas\nSIDRA IPCA/INPC, PIB, BCB Dólar/Selic,\nAlpha Vantage, DIEESE, INMET/Open-Meteo,\nNOAA RONI, World Bank"]
        PG_OLTP[("PostgreSQL Local\nschema public (OLTP)\nlojista, produto, reajuste,\nreajuste_custo, venda_mensal")]
        PG_Atacado[("PostgreSQL Local\nschema atacado (ADR 0004)\nfornecedor, produto, preco")]
    end

    subgraph Bronze["1. Camada Bronze"]
        Delta[("Delta Lake\ndata/parquet/<fonte>/\nresposta/ + tabela/")]
        DeltaCDC[("Delta Lake CDC\ndata/parquet/transacional/mudanca/\nCNPJ -> HMAC-SHA256")]
        DuckBronze[("DuckDB\nschema bronze.*")]
    end

    subgraph SilverGold["2. Camadas Silver e Gold (dbt-duckdb)"]
        DuckSilver[("DuckDB\nschema silver.*\n12 stg_* + 9 int_* mensais")]
        DuckGold[("DuckDB\nschema gold.*\n4 dim_* + 9 fct_* + 2 sem_*")]
    end

    subgraph Consumo["3. Consumo, Predição e Publicação"]
        PG_Serie[("PostgreSQL Local\nschema serie.*\nvitrine recriável da Gold")]
        Metabase["Metabase\npainel BI local\n(porta 3001)"]
        Modelo["Modelo Preditivo\nsrc/inflatrack/predicao/\nwalk-forward"]
        Supabase[("Supabase Postgres\ndashboard_localidade,\nprevisao_subitem, subitem,\nuf_praca, resumo_subitem,\npainel_grafico, public.users")]
        Site["Aplicação Web + Felícia\nNext.js + FastAPI (Vercel)"]
    end

    APIs -->|"coleta + hash SHA-256"| Delta
    PG_OLTP -->|"CDC pgoutput (allowlist + HMAC)"| DeltaCDC
    Delta -->|"loaders/load_*.py"| DuckBronze
    DeltaCDC -->|"load_transacional.py"| DuckBronze
    DuckBronze -->|"dbt staging + intermediate"| DuckSilver
    DuckSilver -->|"dbt marts (Star Schema + SCD2)"| DuckGold
    DuckGold -->|"exportar_serie.py (serie_postgres)"| PG_Serie
    PG_Serie -->|"somente leitura (metabase_leitor)"| Metabase
    DuckGold -->|"features sem vazamento temporal"| Modelo
    PG_Atacado -.->|"leitura direta em R$ (ADR 0004,\nnão entra no lakehouse)"| Modelo
    PG_Serie -->|"publicar_site.py (site_supabase)"| Supabase
    Modelo -->|"previsões + erro típico"| Supabase
    Supabase -->|"FastAPI DATABASE_URL + Auth"| Site
```

> **Invariante de não-vazamento:** o schema `atacado` (preços de fornecedores) e os preços digitados pelo usuário no site nunca entram em Delta Lake, DuckDB (`bronze`/`silver`/`gold`) ou Supabase. O CDC lê exclusivamente o schema `public` do PostgreSQL local e nunca lê `serie` nem `atacado`.

---

## 2. Catálogo Consolidado de Ativos por Camada

### 2.1 Banco Operacional e Atacado (PostgreSQL Local)

| Schema.Tabela | Tipo | Grão | Origem | Dados Pessoais / Sensíveis | Responsável |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `public.lojista` | OLTP (CRUD) | 1 linha por estabelecimento | Cadastro local | **Sim** (`cnpj`, `nome_fantasia` — MEI) | Lucas |
| `public.produto` | OLTP (CRUD) | 1 linha por produto do lojista | Cadastro local | Sensível comercial (preço/custo inicial) | Lucas |
| `public.reajuste` | Histórico insert-only | 1 linha por evento de mudança de preço | Operação do lojista | Sensível comercial | Lucas |
| `public.reajuste_custo` | Histórico insert-only | 1 linha por evento de mudança de custo | Operação do lojista | Sensível comercial | Lucas |
| `public.venda_mensal` | Histórico insert-only | 1 linha por produto × mês × versão de registro | Operação do lojista | Sensível comercial (receita/volume) | Lucas |
| `public.produto_preco_atual` | View derivada | 1 linha por produto | `produto` + último `reajuste` | Sensível comercial | Lucas |
| `public.localidade`, `classificacao`, `classificacao_versao`, `fonte`, `variavel`, `unidade`, `observacao` | Referência IBGE | Referência / observação histórica | `migrations/0001`, `0003`, `0004` + carga SIDRA | Não (dado público) | Lucas |
| `atacado.fornecedor`, `atacado.produto`, `atacado.preco`, `atacado.preco_atual` | Relacional isolado (ADR 0004) | Fornecedor / produto / preço vigente | `just atacado-importar` (`migrations/0007`) | **Sensível comercial** (não sai do Postgres) | João Pedro |

### 2.2 Camada Bronze (Delta Lake + `bronze.*` no DuckDB)

Todas as tabelas Delta preservam as 4 colunas de rastreabilidade (`_id_resposta`, `_fonte`, `_requisicao`, `_ingerido_em`) e mantêm as respostas originais em `data/parquet/<fonte>/resposta/` com deduplicação por hash SHA-256.

| Fonte / Prefixo | Diretório Delta (`data/parquet/`) | Tabelas `bronze.*` (DuckDB) | Frequência / Dagster | Responsável |
| :--- | :--- | :--- | :--- | :--- |
| **IPCA / INPC (SIDRA)** | `ipca/` (`resposta/`, `observacao/`, `metadados/`) | `bronze.ipca_observacao`, `bronze.ipca_metadados` | Mensal (`dashboard_job` / `ipca_job`) | Lucas |
| **Transacional (CDC)** | `transacional/mudanca/` | `bronze.transacional_mudanca` | Sob demanda / incremental (`transacional_job`) | Lucas |
| **Dólar PTAX (BCB Olinda)** | `dolar/` | `bronze.dolar_boletim` | Diária (`macro_diario_job`) | Pedro |
| **Taxa Selic (BCB SGS)** | `selic/` | `bronze.selic_taxa` | Diária (`macro_diario_job`) | Pedro |
| **PIB Setorial (SIDRA 1846)** | `pib/` | `bronze.pib_valor` | Trimestral (`analitico_job`) | João Pedro |
| **Commodities (Alpha Vantage)** | `commodities/` | `bronze.commodities_cotacao` | Mensal/diária (`analitico_job`) | João Pedro |
| **Salário Mínimo (DIEESE)** | `salario_minimo/` | `bronze.salario_minimo_mes` | Mensal (`dashboard_job`) | Johnnatan |
| **Clima (INMET BDMEP + Open-Meteo)** | `clima/` (`estacao/`, `medicao/`) | `bronze.clima_estacao`, `bronze.clima_medicao` | Mensal/diária (`clima_job`) | Johnnatan |
| **ENSO (RONI / NOAA)** | `enso/` | `bronze.enso_roni` | Mensal (`clima_job`) | Johnnatan |
| **PIB Internacional (World Bank)** | `pib_internacional/` | `bronze.pib_internacional_indicador` | Anual (`analitico_job`) | Artur |

### 2.3 Camada Silver (`silver.*` no DuckDB via `dbt-duckdb`)

| Subcamada | Modelos (`dbt/models/`) | Papel |
| :--- | :--- | :--- |
| **Staging (12 views 1:1)** | `stg_ipca__observacao`, `stg_ipca__metadados`, `stg_transacional__mudanca`, `stg_dolar__cotacao_diaria`, `stg_selic__taxa_diaria`, `stg_pib__valor`, `stg_commodities__cotacao`, `stg_salario_minimo__mes`, `stg_clima__estacao`, `stg_clima__medicao_diaria`, `stg_enso__roni`, `stg_pib_internacional__indicador` | Limpeza de marcadores (`...`, `-`), tipagem estrita (`DECIMAL`/`DATE`), tratamento de nulos e calendário diário com flag `observado`. Sem `JOIN` entre fontes. |
| **Intermediate (9 modelos)** | `int_ipca__mensal`, `int_transacional__precos`, `int_transacional__mensal`, `int_macroeconomia__mensal`, `int_pib__mensal`, `int_commodities__mensal`, `int_salario_minimo__mensal`, `int_clima__anomalia_mensal`, `int_clima__spi_mensal` (Python/SciPy) | Crava todas as fontes no grão mensal (`mes_referencia = YYYY-MM-01`), calcula médias móveis, volatilidade, anomalias climáticas (SPI-3) e defasagens (*lags*). |

### 2.4 Camada Gold (`gold.*` no DuckDB) e Vitrine (`serie.*` no Postgres)

| Tabela | Tipo | Grão Declarado | Exportada para `serie.*`? | Consumidores |
| :--- | :--- | :--- | :---: | :--- |
| `dim_calendario` | Dimensão | 1 linha por mês (`mes_referencia`) | Sim | Todos os fatos / Metabase |
| `dim_localidade` | Dimensão | 1 linha por praça do IPCA (Brasil + 16 RMs/capitais) | Sim | Metabase, Supabase (`dashboard_localidade`) |
| `dim_cesta_ipca_scd2` | Dimensão SCD2 | 1 linha por versão de categoria da cesta IPCA/INPC | Sim | Metabase, `fct_inflacao_mensal` |
| `dim_produto_preco_scd2` | Dimensão SCD2 | 1 linha por versão de preço/custo de produto do lojista | Sim | Metabase (restrito — sem `GRANT` ao `lojista_app`) |
| `fct_inflacao_mensal` | Fato | 1 linha por índice × categoria × localidade × mês | Sim | Metabase, Modelo Preditivo, Supabase |
| `fct_reajuste_lojista` | Fato | 1 linha por produto do lojista × mês | Sim | Metabase (restrito — sem `GRANT` ao `lojista_app`) |
| `fct_macroeconomia_mensal` | Fato | 1 linha por mês | Sim | Metabase, Modelo Preditivo |
| `fct_salario_minimo_mensal` | Fato | 1 linha por mês | Sim | Metabase, Supabase (`painel_grafico` P3) |
| `fct_clima_mensal` | Fato | 1 linha por praça do IPCA × mês | Sim | Metabase, Modelo Preditivo |
| `fct_clima_polo_mensal` | Fato | 1 linha por polo agrícola (14 polos) × mês | Sim | Metabase, Modelo Preditivo |
| `fct_enso_mensal` | Fato | 1 linha por mês (índice RONI global) | Sim | Metabase, Modelo Preditivo |
| `fct_pib_internacional_anual` | Fato | 1 linha por país (CHN, USA, RUS, BRA) × ano | Não (uso analítico interno) | Análises externas |
| `fct_previsao_subitem` | Fato preditiva (dbt Python) | 1 linha por praça do IPCA × subitem (mês seguinte ao último divulgado) | Não (publicada direto no Supabase) | `publicar_site.py`, Site (`/reajuste`, `/previsoes/destaques`), Felícia |
| `sem_metricas_inflacao` | Camada Semântica (P1–P4) | 1 linha por índice × categoria (`geral`/`grupo`) × localidade × mês | Sim (`migrations/0008`) | Metabase, `lojista_app`, auditoria de métricas oficiais |
| `sem_recomendacao_reajuste` | Camada Semântica (P5) | 1 linha por produto do lojista × mês (com preço sugerido e urgência) | Sim (`migrations/0008`, com RLS por `id_lojista`) | Metabase, `lojista_app` (isolado por `app.id_lojista`) |

### 2.5 Publicação Web e Autenticação (Supabase Postgres)

| Tabela (`public.*` no Supabase) | Grão | Quem escreve | Quem lê | Dados Pessoais? |
| :--- | :--- | :--- | :--- | :---: |
| `auth.users` | 1 linha por conta | Supabase Auth | Supabase Auth | **Sim** (`email`, hash senha, metadados) |
| `public.users` | 1 linha por conta (`email` PK, `user_id` FK) | Trigger `sync_auth_user_to_public_users` + Backend `/auth/register` | Backend (`DATABASE_URL`) e usuário autenticado (RLS própria linha) | **Sim** (`email`, `name`, `state`) |
| `public.dashboard_localidade` | 1 linha por praça (17 linhas JSONB) | Pipeline local (`site_supabase`) | Backend `/dashboard` + Felícia | Não |
| `public.previsao_subitem` | 1 linha por praça × subitem | Pipeline local (`site_supabase`) | Backend `/reajuste`, `/previsoes/destaques` + Felícia | Não |
| `public.subitem` | 1 linha por subitem do IPCA | Pipeline local (`site_supabase`) | Backend `/produtos` + Felícia | Não |
| `public.uf_praca` | 1 linha por UF (27 linhas) | Pipeline local (`site_supabase`) | Backend `/reajuste` + Felícia | Não |
| `public.resumo_subitem` | 1 linha por praça × subitem (último mês) | Pipeline local (`site_supabase`) | Backend `/reajuste` + Felícia | Não |
| `public.painel_grafico` | 1 linha por gráfico do painel (`p3_salario_minimo_real`, etc.) | Pipeline local (`site_supabase`) | Backend `/dashboard` | Não |

---

## 3. Rastreabilidade e Reprodutibilidade

- **Versão dos dados brutos:** cada tabela Delta em `data/parquet/` é *append-only* sem `VACUUM`; toda linha carrega `_id_resposta` (SHA-256 do payload original em `resposta/`), `_requisicao` e `_ingerido_em`.
- **Orquestração e SLA:** os ativos, dependências e checks de frescura estão centralizados no Dagster ([Orquestração](../pipeline/orquestracao.md) e [Evidência de SLA](../evidencias/e3/sla_e_freshness.md)).
- **Reprodutibilidade do modelo preditivo:** cada rodada registra a janela temporal (*walk-forward*) sem vazamento do futuro; a avaliação está documentada em [Avaliação dos Modelos](../evidencias/e4/avaliacao_modelos.md) e [Avaliação em Todas as Praças](../evidencias/e4/avaliacao_todas_pracas.md).
