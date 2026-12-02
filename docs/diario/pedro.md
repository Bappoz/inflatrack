# Diário de bordo - Pedro Henrique Américo de Sá

## Semana de 2026-09-22 a 2026-09-28 (Entrega 1)

**O que medi**

- Coletei mais de 1.700 observações diárias da taxa Selic na API do SGS (série 11) e mais de 4.000 boletins de câmbio na API Olinda/PTAX do Banco Central desde 2020.
- A API Olinda publica vários boletins no mesmo dia útil. Filtrando pelo boletim de fechamento, ficam cerca de 252 cotações por ano, que viravam 365 linhas depois de preencher o calendário civil.
- Com o preenchimento por *forward fill*, cerca de 32% das linhas ficavam com `observado = false` (fins de semana e feriados bancários), o que na ideia inicial serviria para cruzar com vendas feitas no sábado e no domingo.
- A API Olinda respondeu em média em 0,8 s por consulta semestral, e a carga inicial ocupou menos de 3 MB em disco.

**O que me surpreendeu**

- A série 11 do SGS traz a taxa Selic efetiva diária em percentual ao dia (por volta de 0,04% a 0,05%), e não a meta anual do Copom (série 432). Se eu tivesse usado a série errada, o cálculo de juro real ficaria completamente fora de escala.
- O recurso `CotacaoDolarPeriodo` devolve cotação de compra e de venda separadas. Para o custo do varejista com insumos importados, a referência certa é o dólar de venda.

**O que decidi**

- Registrar no [ADR 0003](../adr/0003-bcb-macro.md) o preenchimento do calendário civil com *forward fill* e a coluna `observado`, para separar dado publicado de dado repetido.
- Escrever clientes próprios em Python (`dolar_olinda.py` e `selic_sgs.py`) com tratamento de erro de rede, retentativas e checagem dos campos do JSON.

---

## Semana de 2026-10-06 a 2026-10-13 (Entrega 2)

**O que medi**

- Migrei a carga de dólar e Selic para Delta Lake em `data/parquet/`, nas tabelas `dolar_boletim` e `selic_taxa_dia`.
- Separei a resposta bruta em `resposta/` (com hash SHA-256) das tabelas tipadas `boletim/` e `taxa_dia/`.
- Rodei a ingestão duas vezes para os mesmos períodos e o resultado foi 0 linhas duplicadas e nenhuma versão nova vazia no `_delta_log/`.
- Escrevi 32 testes unitários cobrindo falhas de rede, fins de semana, virada de ano e respostas quebradas da Olinda e do SGS.

**O que me surpreendeu**

- Fazer transformação e gravar direto no banco durante a coleta deixava o script lento e mais difícil de depurar. Guardar o dado bruto em Delta Lake permitiu reprocessar tudo localmente em menos de um segundo, sem bater nas APIs do Banco Central de novo.
- A biblioteca `deltalake` exige tipos PyArrow bem definidos. Colunas sem tipo explícito ou só com nulos quebravam a escrita do Parquet.

**O que decidi**

- Separar extração e gravação na Bronze Delta (`src/inflatrack/bronze/dolar.py` e `src/inflatrack/bronze/selic.py`).
- Cobrir a gravação em Delta Lake com testes de integração próprios (`tests/integration/test_bronze_dolar.py` e `tests/integration/test_bronze_selic.py`).

---

## Semana de 2026-10-26 a 2026-11-02 (Entrega 3)

**O que medi**

- Carreguei `bronze.dolar_boletim` e `bronze.selic_taxa` do Delta para o DuckDB em cerca de 0,22 s usando `common.bronze.carregar_duckdb`, com 0 duplicatas na segunda execução.
- No dbt, o modelo Silver `int_macroeconomia__mensal.sql` consolidou câmbio e Selic no grão mensal (`mes_referencia = YYYY-MM-01`), com acumulado composto, médias móveis (3, 6 e 12 meses) e volatilidade.
- Na Gold, `fct_macroeconomia_mensal.sql` juntou câmbio, Selic 12m e IPCA 12m (juro real de Fisher) e foi exportado para o Postgres (`serie.fct_macroeconomia_mensal`) via `reverse_etl.exportar_serie`.
- Criei os primeiros `@asset_check` de frescura e volume no Dagster (`orchestration/assets/checks.py`) usando o pool `duckdb_writer`.
- Testei um índice de cobertura em uma consulta de série histórica no Postgres com `EXPLAIN (ANALYZE, BUFFERS)`: o tempo caiu de 11,23 ms para 0,045 ms e os buffers lidos caíram de 56 para 3, o que ajudou a embasar o formato da vitrine `serie`.

**O que me surpreendeu**

- O DuckDB trava o arquivo inteiro para escrita. Quando um asset check rodava junto com um loader ou com o dbt, dava erro de lock (`IOException: Could not set lock on file`). Colocar tudo no pool `POOL_DUCKDB = "duckdb_writer"` com limite 1 resolveu o problema.
- A Selic acumulada no mês não pode ser somada de forma simples nem contar dias repetidos por *forward fill*. Precisei calcular a capitalização composta só nos dias úteis publicados: `exp(sum(ln(1 + taxa/100))) - 1`.

**O que decidi**

- Criar os loaders `src/inflatrack/loaders/load_dolar.py` e `src/inflatrack/loaders/load_selic.py` reutilizando `common.bronze.carregar_duckdb`, sem manter SQL de criação de tabela na mão.
- Usar duas severidades nos asset checks do Dagster: atraso de calendário gera `WARN` (porque os órgãos públicos têm defasagem de publicação), enquanto tabela vazia ou abaixo do piso falha com `ERROR`.
- Registrar as regras de frescura e SLA em [SLA e Frescura](../evidencias/e3/sla_e_freshness.md).

---

## Semana de 2026-11-23 a 2026-12-01 (Entrega 4)

**O que medi**

- Fiz uma revisão geral do repositório comparando o que estava pronto com os itens da E1 até a E4: encontrei o projeto com 34 modelos dbt e 307 testes compilando no `dbt parse` e `ruff check` sem erros.
- Rodando `just check` localmente (`uv run pytest` sem argumentos), o pytest falhou na coleta porque tentou ler `web/backend/tests/test_app.py` e deu `ModuleNotFoundError: No module named 'fastapi'`, já que as dependências da API web ficam separadas em `web/backend/requirements.txt`.
- Revisando os links da documentação, achei 9 referências ao `cdc-vs-lote.md` sem numeração de ADR, 1 âncora quebrada para o ADR 0003 em `docs/dicionario/macroeconomia.md` e 3 arquivos `.DS_Store` commitados.
- Depois de adicionar a camada semântica (`sem_metricas_inflacao` e `sem_recomendacao_reajuste`), o dbt passou para 36 modelos e 337 testes. Os novos testes ponta a ponta da camada semântica e de macroeconomia rodaram com sucesso em banco DuckDB isolado.

**O que me surpreendeu**

- O CI do GitHub estava verde mesmo com `just check` quebrando localmente, porque o workflow passava os caminhos explícitos (`pytest tests/unit tests/orchestration`), escondendo a falta de `testpaths = ["tests"]` no `pyproject.toml`.
- Relendo o [ADR 0003](../adr/0003-bcb-macro.md), vi que o gatilho de revisão já tinha acontecido na E3: o projeto mudou para `venda_mensal` no grão mensal, então o calendário civil diário com `ffill` perdeu o sentido e ainda criava risco no cálculo composto da Selic.

**O que decidi**

- Adicionar `testpaths = ["tests"]` no `pyproject.toml`, alinhar `just fmt` e `just lint` ao CI, criar `just test-web` e `just check-all`, e limpar os `.DS_Store`.
- Fechar o portfólio de ADRs: numerar `0005-cdc-vs-lote.md`, marcar o [ADR 0003](../adr/0003-bcb-macro.md) como substituído pelo grão mensal na E3, escrever o [ADR 0006](../adr/0006-disponibilizacao-e-etl-reverso.md) para a E4 e completar as medições e alternativas nos ADRs `0002` e `0004`.
- Implementar a camada semântica no dbt (`sem_metricas_inflacao` para P1 a P4 e `sem_recomendacao_reajuste` para P5), criar a migration `0008_serie_semantica.sql` com RLS por `id_lojista` em `serie.sem_recomendacao_reajuste`, incluir os testes E2E em `tests/e2e/` e fechar a [Retrospectiva do Semestre](retrospectiva.md) e o [Release Notes da Entrega 4](../evidencias/e4/release_notes.md).

---

## Balanço do semestre (Semana 1 a Semana 16)

No começo do semestre eu achava que engenharia de dados era basicamente baixar dados de API em Python e salvar no banco. Passando por todas as etapas no InflaTrack, lidando com o lock do DuckDB, com o erro de misturar `ffill` diário no cálculo composto da Selic, com índice de cobertura no `EXPLAIN`, com RLS no Postgres e com um `pytest` sem `testpaths` quebrando o comando do README, deu para ver na prática que o trabalho pesado está em manter o pipeline confiável, reproduzível e bem testado de uma ponta à outra.
