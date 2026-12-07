# Diário de bordo — Pedro Henrique Américo de Sá

## Semana de 2026-09-22 a 2026-09-28 (Entrega 1)

**O que medi**

- Extração de 1.700+ observações diárias da taxa Selic via API pública do SGS (série 11) e mais de 4.000 boletins cambiais da API Olinda/PTAX do Banco Central desde 2020.
- A API Olinda publica múltiplos boletins intradiários por dia útil; a deduplicação seleciona o boletim de fechamento, gerando ~252 cotações úteis por ano que viravam ~365 linhas/ano após o preenchimento do calendário civil contínuo.
- O preenchimento contínuo por *forward fill* marcava ~32% das linhas com `observado = false` (fins de semana e feriados bancários), permitindo cruzamentos temporais com vendas de sábado e domingo na concepção inicial.
- Tempo de resposta médio da API Olinda em 0,8 s por consulta semestral; volume em disco da carga inicial inferior a 3 MB.

**O que me surpreendeu**

- A série 11 do SGS fornece a taxa Selic efetiva diária em percentual ao dia (ordem de grandeza de ~0,04% a 0,05%), e não a meta anual estabelecida pelo Copom (série 432). Confundir as duas inflaria a taxa de juros em centenas de vezes, corrompendo completamente o cálculo de juro real.
- A API Olinda do BCB entrega cotações de compra e venda separadas no recurso `CotacaoDolarPeriodo`. O Dólar de venda é o indicador que efetivamente impacta a formação de custos do pequeno varejista importador de matérias-primas.

**O que decidi**

- Formalizar no [ADR 0003](../adr/0003-bcb-macro.md) o preenchimento do calendário civil via *forward fill* com a coluna sentinela `observado`, garantindo a distinção entre dado publicado e dado esticado.
- Implementar clientes dedicados em Python (`dolar_olinda.py` e `selic_sgs.py`) com tratamento de exceções específicas, retentativas e validação rígida de contrato JSON.

---

## Semana de 2026-10-06 a 2026-10-13 (Entrega 2)

**O que medi**

- Transição da aterrissagem direta para armazenamento colunar imutável em Delta Lake: tabelas `dolar_boletim` e `selic_taxa_dia` particionadas sob `data/parquet/`.
- Separação entre payload bruto auditável em `resposta/` (indexado por SHA-256) e dados tipados colunares em `boletim/` e `taxa_dia/`.
- Idempotência rigorosa comprovada: reexecutar a ingestão contra as APIs do Banco Central com os mesmos intervalos resultou em 0 linhas duplicadas e nenhuma versão vazia criada no log de transações do Delta Lake (`_delta_log/`).
- Criação de 32 testes unitários puros cobrindo edge cases de rede, fins de semana, viradas de ano e respostas malformadas da API Olinda e do SGS.

**O que me surpreendeu**

- Realizar transformação de dados e acoplamento direto com o banco durante a extração de rede tornava os pipelines lentos e frágeis. O isolamento do dado bruto em Delta Lake viabilizou reprocessamentos analíticos em fração de segundo sem demandar novas requisições de rede aos servidores do Banco Central.
- A biblioteca `deltalake` em Python exige tipos de dados PyArrow estritos; esquemas com campos nulos implícitos quebravam a validação na criação dos arquivos Parquet.

**O que decidi**

- Isolar o ciclo de extração e ingestão na camada Bronze Delta (`src/inflatrack/bronze/dolar.py` e `src/inflatrack/bronze/selic.py`).
- Implementar testes de integração automatizados específicos para validação do armazenamento Delta Lake (`tests/integration/test_bronze_dolar.py` e `tests/integration/test_bronze_selic.py`).

---

## Semana de 2026-10-26 a 2026-11-02 (Entrega 3)

**O que medi**

- Carga desacoplada do Delta Lake para o DuckDB analítico: `bronze.dolar_boletim` e `bronze.selic_taxa` carregados em ~0,22 s via `common.bronze.carregar_duckdb`, com idempotência garantida na segunda execução (0 linhas duplicadas).
- O modelo dbt Silver Intermediate `int_macroeconomia__mensal.sql` consolidou Câmbio e Juros no grão canônico mensal (`mes_referencia = YYYY-MM-01`), aplicando cálculo acumulado composto via produtória de fatores diários, médias móveis (3m, 6m, 12m) e volatilidade.
- O modelo dbt Gold `fct_macroeconomia_mensal.sql` cruzou câmbio, Selic 12m e IPCA 12m (juro real de Fisher) e foi exportado para a vitrine relacional do PostgreSQL (`serie.fct_macroeconomia_mensal`) via `reverse_etl.exportar_serie`.
- Implementação inicial dos `@asset_check` de SLA e Freshness (`orchestration/assets/checks.py`) integrado ao Dagster, sob o pool `duckdb_writer`.
- Otimização de consulta com covering index (`EXPLAIN (ANALYZE, BUFFERS)`) em protótipo de série histórica no PostgreSQL (11,23 ms → 0,045 ms; 56 → 3 buffers lidos), conceito consolidado na vitrine `serie` da E3.

**O que me surpreendeu**

- O DuckDB opera com trava exclusiva em nível de arquivo para conexões de escrita: rodar verificações de asset checks concorrentemente com modelos dbt ou loaders causava colisões de lock (`IOException: Could not set lock on file`). A aplicação estrita do pool Dagster (`POOL_DUCKDB = "duckdb_writer"`) com limite 1 eliminou as falhas intermitentes.
- O cálculo da Selic acumulada mensal não pode ser uma soma aritmética linear simples das taxas diárias — nem incluir fins de semana preenchidos por *forward fill*. Foi necessário computar a capitalização composta exclusivamente sobre os dias úteis publicados: `exp(sum(ln(1 + taxa/100))) - 1`.

**O que decidi**

- Criar carregadores modulares dedicados em `src/inflatrack/loaders/load_dolar.py` e `src/inflatrack/loaders/load_selic.py`, eliminando DDLs manuais e reaproveitando `common.bronze.carregar_duckdb`.
- Definir contratos de severidade nos asset checks do Dagster: desvios de SLA temporal disparam alerta `WARN` (respeitando a defasagem natural de divulgação dos órgãos públicos), enquanto tabelas vazias ou abaixo do piso disparam falha `ERROR`.
- Documentar os contratos de frescura e SLAs em [SLA e Frescura](../evidencias/e3/sla_e_freshness.md).

---

## Semana de 2026-11-23 a 2026-12-01 (Entrega 4 — Auditoria Final, Portfólio de ADRs e Reprodutibilidade)

**O que medi**

- Auditoria completa do repositório contra as rubricas oficiais da disciplina (E1–E4, Portfólio de ADRs, Governança/LGPD e Reprodutibilidade): 34 modelos dbt e 307 testes compilando via `dbt parse`, `ruff check` limpo em `src/`, `orchestration/`, `web/backend/` e `tests/`, e 547 testes coletados em `tests/`.
- Ao reproduzir `just check` (`uv run pytest` sem argumentos), medi uma falha real de coleta: sem `testpaths = ["tests"]` no `pyproject.toml`, o pytest entrava em `web/backend/tests/test_app.py` e falhava com `ModuleNotFoundError: No module named 'fastapi'` (dependência isolada em `web/backend/requirements.txt`).
- Na revisão de links internos e âncoras do MkDocs, identifiquei 9 referências ao `cdc-vs-lote.md` ainda sem numeração, 1 âncora desatualizada para o ADR 0003 em `docs/dicionario/macroeconomia.md` e 3 arquivos `.DS_Store` versionados no Git.

**O que me surpreendeu**

- Mesmo com o CI (`.github/workflows/ci.yml`) verde, `just check` local falhava porque o CI passava caminhos explícitos (`pytest tests/unit tests/orchestration`), mascarando a ausência de `testpaths = ["tests"]` no `pyproject.toml`. Testar exatamente o comando prometido no `README.md` pegou o defeito antes da banca.
- Reavaliar o [ADR 0003](../adr/0003-bcb-macro.md) na reta final deixou claro que o próprio gatilho da decisão já havia disparado na E3: o projeto migrou para `venda_mensal` e grão mensal, tornando o calendário civil diário com `ffill` não apenas desnecessário, mas arriscado para a capitalização composta da Selic.

**O que decidi**

- Corrigir `pyproject.toml` (`testpaths = ["tests"]`), alinhar `just fmt`/`just lint` ao CI e unificar a verificação completa em `just check-all`.
- Consolidar o portfólio completo de ADRs: numerar `0005-cdc-vs-lote.md`, marcar formalmente o [ADR 0003](../adr/0003-bcb-macro.md) como **substituído pelo grão mensal na E3**, criar o [ADR 0006](../adr/0006-disponibilizacao-e-etl-reverso.md) cobrindo disponibilização e ETL reverso da E4, e completar as seções de opção nula, medição e gatilhos de revisão nos ADRs `0002` e `0004`.
- Registrar a [Retrospectiva do Semestre](retrospectiva.md) e o [Release Notes da Entrega 4](../evidencias/e4/release_notes.md), mantendo a transparência sobre a separação da implementação de código da camada semântica para branch própria sem risco de regressão na véspera da defesa.

---

## Retrospectiva pessoal (Semana 1 → Semana 16)

Na Semana 1 eu enxergava engenharia de dados basicamente como "puxar APIs com script Python e gravar num banco SQL". Ao percorrer o ciclo completo no InflaTrack — vendo na prática o lock exclusivo do DuckDB, a diferença entre `ffill` diário e capitalização composta mensal da Selic, o impacto de um índice de cobertura no `EXPLAIN` e como um `pytest` sem `testpaths` quebra a reprodutibilidade de um clone limpo — ficou claro que engenharia de dados é **projetar contratos, fronteiras e garantias verificáveis** entre cada estágio do dado.
