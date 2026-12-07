# Retrospectiva do Ciclo de Vida Percorrido — Squad Tio IPCA (InflaTrack)

> Síntese da Semana 16: reconstrução dos cinco estágios do ciclo de vida da engenharia de dados percorridos pelo **InflaTrack** entre agosto e dezembro de 2026, revisando as decisões que mais custaram, os gatilhos de ADR que dispararam na prática e o que mudou no repertório da Squad.

---

## 1. Reconstrução do Ciclo de Vida (Estágio a Estágio)

| Estágio do Ciclo de Vida | Como começamos (E1 — set/2026) | Onde chegamos (E4 — dez/2026) | Principal lição aprendida |
| :--- | :--- | :--- | :--- |
| **1. Geração / Origem (OLTP)** | Scripts isolados baixando SIDRA e BCB; `classificacao_versao` sobrescrevia nomes em conflito. | PostgreSQL 16 (`migrations/0001..0007`) com `observacao` insert-only (~6M linhas), `classificacao_versao` com vigência histórica (SCD2), OLTP do lojista (`REPLICA IDENTITY FULL`) e schema isolado `atacado` (ADR 0004). | Dado público governamental **muda retroativamente e muda de esquema** (43 subitens do IPCA renomeados, 111 saíram, 103 entraram): modelar vigência e *insert-only* desde o início evita reescrever a base depois. |
| **2. Armazenamento** | Arquivos `.json.gz` avulsos em `data/raw/` e múltiplos caminhos/formatos de Parquet legados. | Formato aberto **Delta Lake sobre Parquet** em `data/parquet/<fonte>/` (`resposta/` com SHA-256 + tabelas extraídas) + arquivo único **DuckDB** (`inflatrack.duckdb`) para OLAP (ADR 0002). | Preservar o payload bruto imutável com hash SHA-256 permitiu reprocessar anos inteiros em segundos sem sobrecarregar APIs externas (como o limite de 25 req./dia da Alpha Vantage e o BDMEP do INMET). |
| **3. Ingestão** | Execução manual por scripts sem política de falha ou captura de mudanças do OLTP. | 11 fontes públicas idempotentes (modo `acrescentar` ou `substituir_particao`) + **CDC lógico (`pgoutput`)** sem Kafka/Debezium com pseudonimização HMAC-SHA256 do CNPJ (ADR 0005), orquestrados por 16 jobs e 14 schedules no Dagster. | Testar falhas reais (HTTP 503, API do INMET retornando 404, cota estourada com HTTP 200, slot de CDC retendo WAL de tabelas não publicadas) ensinou mais do que qualquer diagrama idealizado. |
| **4. Transformação** | Transformações misturadas dentro dos scripts de coleta Python e views SQL manuais. | **dbt-duckdb** com 34 modelos versionados (12 Staging, 9 Intermediate mensais incluindo `int_clima__spi_mensal.py`, 12 Marts em Star Schema com 2 SCD2 e 1 modelo preditivo `fct_previsao_subitem.py`) + 307 testes analíticos e 12 *asset checks* de frescura/SLA. | Fixar um contrato único de grão (**`mes_referencia = YYYY-MM-01`**) e desacoplar ingestão de transformação tornou possível 5 pessoas trabalharem em paralelo sem conflitos permanentes. |
| **5. Disponibilização e Governança** | Consultas SQL manuais e ideia inicial de ler o DuckDB diretamente do painel. | Consumo duplo via vitrine `serie` `UNLOGGED` no Postgres (Metabase local, `EXPLAIN` 107,8 ms → 0,27 ms) + **ETL reverso transacional** para o Supabase servindo o site em produção (`inflatrack.vercel.app`) e a assistente **Felícia**, com RLS, Catálogo, Linhagem, Análise LGPD e CI (ADR 0006). | Um painel bonito sem definição governada, sem controle de acesso e sem consumidor operacional não fecha o ciclo; separar o motor de cálculo (DuckDB) das vitrines de leitura eliminou contenção e viabilizou produção web gratuita. |

---

## 2. Gatilhos de ADR que Dispararam ao Longo do Semestre

Um dos pontos mais valiosos da metodologia de ADRs da disciplina foi observar gatilhos disparando **de verdade** durante a construção:

1. **ADR 0003 (Calendário civil diário do BCB) — Gatilho disparado e decisão formalmente substituída:**
   - Foi criado na E1 assumindo vendas diárias do lojista. Na E3, o domínio consolidou `venda_mensal` e o grão mensal (`mes_referencia = YYYY-MM-01`). Além disso, manter `ffill` em fins de semana introduzia risco silencioso na capitalização composta da Selic. O ADR foi formalmente marcado como **substituído pelo grão mensal na E3**.
2. **ADR 0002 (DuckDB único) — Limite de concorrência atingido na prática:**
   - Em `2026-10-30`, abrir o Metabase conectado ao `inflatrack.duckdb` travou o `dbt build` e os loaders. Em vez de abandonar o DuckDB, o incidente moldou a arquitetura definitiva: pool `duckdb_writer` (limite 1) no Dagster + isolamento total do Metabase lendo exclusivamente do schema `serie` no PostgreSQL.
3. **ADR 0005 (CDC lógico via slot SQL) — Estouro real de `max_slot_wal_keep_size`:**
   - Em `2026-11-11`, o slot do CDC foi invalidado sem nenhuma mudança do lojista porque cópias da Gold para `serie` geravam ~1 GB de WAL cada e o slot só avançava quando havia mensagem publicada. A correção — avançar o slot mesmo sem mensagem + tornar `serie.*` `UNLOGGED` (reduzindo o WAL de ~1 GB para 250 kB) — virou teste automatizado.
4. **ADR 0004 (Preço de produto só no relacional) — Mudança de rota baseada em evidência:**
   - O PR #21 tentou ingerir a Cesta Básica do PROCON pelo Lakehouse, mas a auditoria revelou que não havia série aberta em CSV (apenas PDFs/DOCX) e que levar preços comerciais ao Lakehouse aumentava o risco de exposição. A Squad pivotou para treinar o modelo sobre a variação oficial do IPCA (histórico real desde 2006) e manter preços de atacadista isolados em `atacado.*` no Postgres.

---

## 3. A Decisão que Mais Custou à Squad (e o que Faríamos Diferente)

Duas decisões cobraram o preço mais alto em retrabalho e horas de depuração:

1. **Adiar a padronização de pastas e do `dbt` até a virada E2 → E3:** na E1/E2 cada integrante organizou seus scripts (`ingest_*`, `bronze_*`, `setup_duckdb_*`) de um jeito diferente, exigindo uma grande faxina antes de a E3 decolar. *Com mais evidência, teríamos definido o contrato `clients/` → `bronze/` → `loaders/` → `dbt/` já na Semana 7.*
2. **Subestimar o tempo de integração das fontes mais instáveis (Clima INMET) e do consumo final:** a rota diária da API do INMET morreu (HTTP 404), exigindo reengenharia completa para os pacotes anuais do BDMEP + Open-Meteo provisório + regra 3/5 da OMM + SPI-3 + ENSO. No modelo preditivo, a surpresa honesta foi medir em *walk-forward* que **o clima piorou o MAE do XGBoost** (1,73 → 1,79 p.p.) sem defasagens mais longas — e a Squad optou por **não** forçar variáveis que degradam o erro fora da amostra apenas para "parecer complexo".

---

## 4. O que Mudou na Nossa Visão de Engenharia de Dados (Semana 1 vs. Semana 16)

- **Na Semana 1:** víamos Banco de Dados 2 como escolha de SGBD + escrita de queries SQL mais rápidas e um script de ingestão para alimentar gráficos ou um notebook de ML.
- **Na Semana 16:** entendemos que a plataforma de dados é um **sistema vivo de garantias verificáveis** — onde a qualidade do dado é garantida por testes de distribuição (que pegam erros silenciosos como `0.0 °C` virando `NULL`, WTI negativo real em abr/2020 ou subitens renomeados pelo IBGE), onde **reprodutibilidade em máquina limpa** vale mais do que código que "só roda na minha máquina", e onde privacidade (diferença real entre pseudonimização e anonimização sob a LGPD) e **transparência sobre o que o modelo erra** (indicador de confiança para itens voláteis como batata, arroz e café) são parte central da engenharia, não acessórios.

---

## 5. O que Ficou de Fora e Próximos Passos

Mantendo transparência total sobre os limites do que foi entregue até a defesa final:

1. **Camada Semântica unificada no `dbt` (`dbt/models/semantic/`):** a pasta e o mapeamento no `dbt_project.yml` e no Dagster já estão prontos, mas as fórmulas das 5 perguntas ainda vivem separadas entre `scripts/sql/metabase/` e `src/inflatrack/reverse_etl/dashboard_site.py`. Consolidá-las em `gold.sem_*` + `migrations/0008_serie_semantica.sql` com teste E2E de paridade é o próximo passo imediato planejado.
2. **RLS multi-tenant no PostgreSQL local:** hoje o RLS está 100% ativo e demonstrado no Supabase (`public.users` + tabelas publicadas), enquanto no Postgres local a proteção é ainda mais restritiva (`lojista_app` sem `GRANT` nas tabelas privadas de `serie`). Habilitar RLS por `id_lojista` em `public.*` e `serie.*` completa o cenário multi-tenant local.
3. **Propagação de `DELETE` no CDC / *crypto-shredding* no Delta Lake:** documentada honestamente em [Análise LGPD](../governanca/lgpd.md#lacuna-conhecida-de-exclusao-delete-no-cdc-e-plano-de-mitigacao).
4. **Coleta real de preços de atacadistas e defasagens longas de clima:** testar o gatilho de revisão do ADR 0004 quando houver série real de notas fiscais/atacadistas e reavaliar clima + ENSO no XGBoost com janelas específicas por grupo de alimentos (6–16 meses).
