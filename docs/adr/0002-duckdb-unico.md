# 0002 — Um único arquivo DuckDB para todas as fontes analíticas

- **Status:** adotado; loaders, dbt e checks do Dagster usam o arquivo único
- **Data:** 2026-09-25
- **Revisado em:** 2026-12-01
- **Decisores:** Squad InflaTrack

## Contexto

Com a entrada das Contas Nacionais Trimestrais ([SIDRA 1846](../fontes/pib.md))
ao lado das commodities da Alpha Vantage, a camada analítica passou a ter mais
de uma fonte. A pergunta que apareceu: **um DuckDB por fonte, ou um só?**

Números medidos em 2026-09-25:

| Fonte | Observações | Tamanho na camada servida |
|---|---|---|
| Commodities (Alpha Vantage) | 26.781 | 9 séries |
| Contas Nacionais (SIDRA 1846) | 2.806 | 23 setores |

Duas ordens de grandeza abaixo do que justificaria particionar por arquivo. O
transacional do lojista e o histórico do IPCA continuam no Postgres — este ADR
trata só da camada analítica.

## Alternativas

**A. Um arquivo por fonte** (`commodities.duckdb`, `pib.duckdb`).

- ✅ Isola falha de carga: corromper um não derruba o outro.
- ✅ Cada fonte tem seu ciclo de reprocessamento.
- ❌ Todo cruzamento exige `ATTACH` explícito **em cada sessão**. A consulta
  deixa de ser portátil: quem abrir o arquivo errado vê metade do mundo.
- ❌ Não há integridade referencial entre bancos anexados no DuckDB. `pib_valor`
  não poderia referenciar `pib_setor` se estivessem separados por fonte.
- ❌ Multiplica artefato: cada nova fonte vira mais um arquivo a versionar,
  distribuir e documentar.

**B. Um arquivo único, tabelas e views por fonte.** *(escolhida)*

- ✅ Cruzar fontes é `JOIN`, não `ATTACH`. E cruzar é o produto: *"o comércio
  encareceu porque o frete subiu, ou porque a agropecuária caiu?"* só se
  responde com PIB setorial e commodities na mesma consulta.
- ✅ FK real dentro de cada fonte (`pib_valor` → `pib_setor`).
- ✅ Um artefato para distribuir para a Squad.
- ⚠️ O isolamento passa a ser por **prefixo de tabela e por view**, não por
  arquivo. Exige disciplina de nomenclatura (`pib_*`, `commodity_*`).
- ⚠️ DuckDB permite um único processo escritor por arquivo. Com as cargas
  rodando em sequência (`just pib`, depois as commodities) isso não morde; se
  virarem paralelas, morde.

**C. Opção nula — Manter toda a camada analítica no PostgreSQL local (sem DuckDB).**

- ✅ Um único banco no projeto inteiro, sem lock exclusivo de arquivo, suporte nativo a múltiplos escritores e leitores concorrentes (Metabase + loaders + dbt rodando juntos).
- ✅ Sem necessidade de etapa de cópia (`exportar_serie.py`) para o BI ler os dados.
- ❌ Armazenamento orientado a linha: agregações analíticas multifonte sobre milhões de observações (1,66M linhas na Gold + ~9M na Bronze do IPCA + 110k medições de clima) e o preparo de matrizes colunares para o treino *walk-forward* do XGBoost consomem muito mais I/O e memória dentro do teto de **2 GB** do contêiner Postgres no Compose.
- ❌ Misturaria carga analítica pesada (dbt + modelos Python + leitura de Parquet/Delta) no mesmo servidor que mantém o OLTP do lojista e o slot de replicação lógica (como confirmado depois pelo incidente real de WAL de `2026-11-11`).

## Medição

| Aspecto medido | Resultado no domínio | Evidência / Reprodução |
|---|---|---|
| Volume inicial que motivou a decisão (2026-09-25) | 26.781 cotações de commodities + 2.806 valores do PIB | `docs/fontes/commodities.md` e `docs/fontes/pib.md` |
| Carga unificada de fontes Delta → DuckDB (E3) | Dólar + Selic em ~0,22 s; PIB Internacional (396 linhas) em 0,18 s; idempotência 0 duplicatas | `tests/integration/test_bronze_*.py`, `docs/diario/artur.md` |
| Concorrência com leitor externo (Metabase → DuckDB) | **Lock exclusivo bloqueia `dbt build` e loaders** mesmo com Metabase em modo somente leitura | Testado na prática em `2026-10-30`; mitigado com pool `duckdb_writer` e cópia para `serie` no Postgres ([ADR 0006](0006-disponibilizacao-e-etl-reverso.md)) |
| Suíte analítica `dbt` sobre o arquivo único | 36 modelos (12 staging, 9 intermediate, 12 marts, 2 semantic, 1 predição) + 337 testes compilados num só banco | `uv run dbt parse` / `just dbt-test` |

## Decisão

**Alternativa B.** O critério é o padrão de acesso analítico colunar e multifonte dentro do teto de memória local: a pergunta de gestão do InflaTrack exige cruzar 11 fontes públicas + CDC e alimentar modelos Python (`int_clima__spi_mensal.py` e `fct_previsao_subitem.py`), e o custo do escritor único é plenamente controlável pelo Dagster na escala atual.

Regras que tornam B sustentável:

1. **Prefixo por fonte** em toda tabela: `commodity_*`, `pib_*`.
2. **Separar os formatos e esquemas de Bronze por caminho.** A carga legada de
   commodities lê `data/parquet/*.parquet` e espera `(symbol,
   data_referencia, preco)`. Novas fontes ficam em caminhos próprios, como
   `data/parquet/pib/`; as fontes em Delta Lake também usam uma pasta por
   tabela. Não misturar esquemas no glob legado.
3. **Cargas em sequência**, nunca em paralelo, enquanto o escritor for único.

## Consequências

**O que ganhamos:**
- `JOIN` direto entre todas as fontes analíticas e modelos Python (`dbt-duckdb` + `pandas`/XGBoost) sem servidor adicional e sem custo de nuvem.
- Um único arquivo analítico (`data/duckdb/inflatrack.duckdb`) fácil de inspecionar (`just duckdb-ui`) e descartável/recriável integralmente a partir da Bronze Delta.

**O que perdemos:**
- **Sem escritas paralelas:** todo loader, modelo dbt e asset check que abre o arquivo precisa entrar na fila do pool `duckdb_writer` (concorrência máxima = 1), serializando a etapa final do `popular_banco_job` e do `analitico_job`.
- **Sem leitores externos diretos:** Metabase e aplicação web não podem abrir o arquivo enquanto o pipeline roda, obrigando a manter uma cópia servida em `serie` no PostgreSQL e no Supabase ([ADR 0006](0006-disponibilizacao-e-etl-reverso.md)).
- **Ponto único de corrupção local:** uma falha abrupta de escrita pode travar o arquivo (como ocorrido com passo morto mantendo o slot do pool preso em `2026-11-24`), embora sem perda permanente porque a verdade bruta mora no Delta Lake.

**O que se torna irreversível (ou custo de reversão):**
- Os modelos dbt usam dialeto DuckDB (ex.: `make_date`, `asof left join`, modelos Python nativos do `dbt-duckdb`). Migrar a camada analítica para PostgreSQL ou ClickHouse/BigQuery exigiria reescrever essas funções específicas de dialeto e trocar o adaptador do dbt — custo moderado (alguns dias), mas sem perda de dados porque a Bronze em Delta Lake permanece aberta e independente de motor.

## Gatilho de revisão

Reabrir este ADR e avaliar migração da camada OLAP (para PostgreSQL dedicado, ClickHouse ou warehouse em nuvem) se:

- O arquivo `data/duckdb/inflatrack.duckdb` ultrapassar **10 GB** ou o `dbt build` completo exceder **15 minutos** por contenção de disco/memória;
- A fila no pool `duckdb_writer` passar a atrasar rotinas agendadas além do SLA declarado (> **10 minutos de espera** recorrente por lock);
- A plataforma passar a exigir **escritas concorrentes simultâneas** de múltiplos serviços ou alta disponibilidade multi-nó na camada analítica.

## Atualização após a Entrega 3 (2026-11-09)

A decisão se manteve e a prática a confirmou:

- **Cargas em sequência (regra 3)** deixou de depender de disciplina: o Dagster tem um pool
  `duckdb_writer` com limite 1 (`.dagster/dagster.yaml`), e todo ativo que abre o arquivo,
  inclusive os *asset checks* em só leitura, entra nele.
- **Leitores externos.** Uma conexão do Metabase aberta no arquivo impede o dbt e os loaders de
  escrever (testado em 2026-10-30). Por isso o painel nunca abre o DuckDB: o ativo
  `serie_postgres` copia as tabelas da Gold para o schema `serie` do PostgreSQL, e o Metabase
  lê de lá.
- **As regras 1 e 2 foram superadas.** O arquivo único hoje tem os schemas `bronze`, `silver`
  e `gold` (a Bronze espelha o Delta, e Silver e Gold são modelos dbt), e o glob legado de
  commodities não existe mais: toda fonte tem a sua pasta Delta em `data/parquet/<fonte>/`.
