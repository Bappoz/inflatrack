# Visão Geral da Arquitetura

O InflaTrack combina três frentes complementares:

| Frente | O que guarda / faz | Volume | Escrita |
|---|---|---|---|
| **Referência pública (Medallion)** | Séries do IBGE (IPCA, INPC, Contas Nacionais), Banco Central (dólar, Selic), Alpha Vantage (commodities e energia), Banco Mundial (PIB de China, EUA e Rússia), DIEESE (salário mínimo), INMET/Open-Meteo (clima) e NOAA (RONI/ENSO) | ~4,7 mi linhas de IPCA; ~6,4 mi com INPC (~9,1 mi na Bronze); demais séries somam dezenas de MB | Lote orquestrado pelo Dagster (diária, mensal, trimestral ou anual) |
| **Transacional e Atacado (PostgreSQL local)** | Lojista, produto, reajuste, custo, venda mensal (`public`) e tabelas de preços de atacadistas (`atacado`) | Baixo | Transacional no OLTP (`public`); lote CSV direto em `atacado` (nunca vai à Bronze — [ADR 0004](../adr/0004-preco-produto-so-relacional.md)) |
| **Consumo Web e Predição (E4)** | Modelo preditivo XGBoost (`gold.fct_previsao_subitem`), publicação transacional de 6 tabelas no Supabase, site Next.js 16 + API FastAPI na Vercel e assistente **Felícia** | ~1 MB no Supabase (~4 mil previsões + 17 dashboards JSON) | Publicação atômica mensal/diária pelo pipeline local (`site_supabase`); site é somente leitura nas tabelas publicadas |

A ponte entre o catálogo de produtos e a inflação oficial é a FK `codigo_subitem_ipca`: ela liga cada produto ao subitem do IPCA. As demais fontes entram como variáveis explicativas — dizem **por que** o preço se moveu, enquanto o IPCA diz **quanto**.

## Fontes de dados

Doze origens públicas (oito provedores externos) mais o CDC do OLTP e a base relacional de preços de atacadista. Só a Alpha Vantage exige chave de API (gratuita, 25 req./dia) e só o DIEESE usa extração HTML. A lista completa está em [Catálogo de Fontes](fonteDados.md).

| Fonte | Origem | Frequência | Papel no projeto |
|---|---|---|---|
| [IPCA/INPC](../fontes/sidra.md) | SIDRA (IBGE) | Mensal | Alvo (inflação oficial e previsão por subitem/praça) |
| [Commodities e Energia](../fontes/commodities.md) | Alpha Vantage | Diária e mensal | Feature macro/custos |
| [Dólar Comercial](../fontes/dolar.md) | Olinda/PTAX (BCB) | Diária (dias úteis) | Feature cambial |
| [Taxa SELIC](../fontes/selic.md) | SGS série 11 (BCB) | Diária (dias úteis) | Feature de juros |
| [PIB e Setores](../fontes/pib.md) | SIDRA 1846 (IBGE) | Trimestral | Feature de atividade econômica (Brasil) |
| [PIB da China](../fontes/pib_china.md) | Banco Mundial | Anual | Feature de demanda global |
| [PIB dos EUA](../fontes/pib_usa.md) | Banco Mundial | Anual | Feature macro externa |
| [PIB da Rússia](../fontes/pib_russia.md) | Banco Mundial | Anual | Feature de choques de oferta |
| [Salário Mínimo](../fontes/salario_minimo.md) | DIEESE (HTML) | Mensal | Poder de compra e ganho real |
| [Dados do Clima](../fontes/clima.md) | INMET (BDMEP) + Open-Meteo | Diária | Choques climáticos, anomalias e SPI-3 (14 polos + praças) |
| [El Niño / La Niña](../fontes/enso.md) | NOAA (RONI) | Mensal | Sinal climático antecedente |
| [Transacional (Lojista)](../dicionario/transacional.md) | PostgreSQL (`public`, via CDC) | Contínuo (lote horário) | Comparação de margem e SCD2 de preços (sem CNPJ) |
| [Preços de Atacadista](../dicionario/atacado.md) | CSV → PostgreSQL (`atacado`) | Lote | Referência de custo só no relacional (ADR 0004) |

As séries públicas e o CDC seguem até a Gold no DuckDB (dbt), onde alvo e features se cruzam por `mes_referencia`. Da Gold saem dois caminhos de consumo:
1. **BI interno:** cópia para o schema `serie` (`UNLOGGED`) do PostgreSQL local, lido pelo **Metabase** (painel do lojista + painel de validação do clima).
2. **Produto Web e Previsão:** modelo **XGBoost** (`gold.fct_previsao_subitem`) e publicação transacional de 6 tabelas no **Supabase**, consumidas pelo site na **Vercel** ([Aplicação Web e Felícia](aplicacaoWeb.md)).

## Stack resumida

| Peça | Tecnologia | Papel | Estado |
|---|---|---|---|
| Raw / Bronze | Delta Lake sobre Parquet (`data/parquet/<fonte>/`) | Guarda payload original com SHA-256 (`<fonte>_resposta`) e tabelas tipadas idempotentes | Em uso em todas as fontes |
| Transformação | `dbt-core` + `dbt-duckdb` | 36 modelos entre Silver (`staging`/`intermediate`), Gold (`marts` com SCD2 e camada `semantic/`) e `predicao` (`fct_previsao_subitem.py`), além de 337 testes analíticos | Em uso |
| Banco analítico | DuckDB (`data/duckdb/inflatrack.duckdb`) | Schemas `bronze`, `silver` e `gold` em arquivo único ([ADR 0002](../adr/0002-duckdb-unico.md)) | Em uso |
| Banco relacional local | PostgreSQL 16.4 (Docker Compose) | `public` (OLTP + IPCA), `serie` (vitrine Metabase + camada semântica) e `atacado` (preços de atacadista); `wal_level=logical` para CDC | Em uso (`migrations/0001..0008`) |
| Orquestração | Dagster | 16 jobs, 14 agendamentos, partições, *retry*, pool `duckdb_writer` e 12 *asset checks* | Em uso |
| Predição e avaliação | `xgboost`, `scipy`, `pandas`, Jupyter Notebooks | Validação *walk-forward* nos 478 subitens × 17 praças e previsão mensal em produção | Em uso |
| BI interno | Metabase (Docker profile `bi`) | Painéis versionados em `scripts/sql/metabase/` lendo exclusivamente `serie` com usuário somente-leitura | Em uso (RLS por lojista ativo em `serie.sem_recomendacao_reajuste` via migration `0008`) |
| Aplicação Web e IA | Next.js 16 + FastAPI + Supabase + Proxy LiteLLM (Vercel) | Dashboard público autenticado, simulador de reajuste e assistente **Felícia** | Em produção ([inflatrack.vercel.app](https://inflatrack.vercel.app/)) |
| Documentação e automação | MkDocs Material + `just` + `uv` | Site estático no GitHub Pages (`--strict`) e receitas canônicas | Em uso |

O racional completo e as alternativas consideradas estão em [Stack Tecnológica](stackTecnologica.md).

## Requisitos não funcionais

| Requisito | Valor / Comportamento |
|---|---|
| Latência | < 300 ms nas telas principais (perguntas 1, 4 e 5); < 5 s nos relatórios (2 e 3) |
| Consistência | A, C e I obrigatórias no OLTP ao aplicar reajuste; publicações em `serie` e Supabase são atômicas em transação única |
| Durabilidade | Obrigatória na carga: reingerir ~2,2 GB do SIDRA não é aceitável |
| Disponibilidade | Média (ferramenta de planejamento, não ponto de venda); falha de publicação preserva os dados anteriores no site |
| Idempotência | Cargas Delta e loaders são reexecutáveis por chave/hash sem duplicar linhas |
| Concorrência no DuckDB | Um escritor por vez: Dagster serializa no pool `duckdb_writer`; Metabase e site nunca abrem o arquivo DuckDB |
| Resiliência das origens | Falha em uma fonte não corrompe o histórico nem derruba outras fontes no `popular_banco_job` |
| Privacidade / LGPD | Nenhuma fonte pública tem dado pessoal; no CDC o CNPJ vira `hash_estabelecimento` (HMAC-SHA256) e `nome_fantasia` é omitido; no site nenhum preço digitado é gravado (ADR 0004) |

## ADRs

- [ADR 0001 — Origem insert-only e dimensão de vigência da cesta](../arquitetura.md) *(implementado na E3; benchmark B × C pendente)*
- [ADR 0002 — Um único arquivo DuckDB para fontes analíticas](../adr/0002-duckdb-unico.md) *(adotado e em uso)*
- [ADR 0003 — Calendário civil para séries diárias do BCB](../adr/0003-bcb-macro.md) *(substituído pelo grão mensal na E3)*
- [ADR 0004 — Preço de produto fica só no banco relacional](../adr/0004-preco-produto-so-relacional.md) *(aceito e implementado na migration `0007`)*
- [ADR 0005 — CDC lógico em vez de lote](../adr/0005-cdc-vs-lote.md) *(aceito e adotado na E3)*
- [ADR 0006 — Disponibilização e ETL reverso](../adr/0006-disponibilizacao-e-etl-reverso.md) *(aceito e implementado na E4)*
- [Stack Tecnológica e Fronteiras](stackTecnologica.md) *(racional geral da plataforma)*
