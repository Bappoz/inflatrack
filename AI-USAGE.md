# Registro de uso de IA

Exigido pela [Política de Uso de IA](https://unb-bd2.github.io/PlanoEnsino/) da disciplina. Uma entrada por sessão em que assistente ou agente participou: a ferramenta, o que ela fez e o que a Squad conferiu depois.

## Como ler e como registrar

- As entradas estão **agrupadas por integrante**, em ordem cronológica dentro de cada um. O agrupamento segue quem fez o commit da entrada.
- Cada entrada responde a três perguntas: **o que a ferramenta fez**, **o que foi verificado e como**, e **o que não foi verificado**.
- Para registrar uma sessão nova, acrescente um título `### AAAA-MM-DD — Ferramenta (modelo) — assunto` ao fim da **sua** seção e uma linha na tabela abaixo.

## Resumo por integrante

| Integrante | Sessões | Período | Ferramentas |
|---|---|---|---|
| Lucas Zanetti | 10 | 2026-09-08 a 2026-11-28 | Claude Code (Opus 5.5) (4), Claude Code (Sonnet 5.5) (2), Claude Code (Opus 5) (1), Codex (2), Antigravity (1) |
| João Pedro Lopes da Cruz | 28 | 2026-09-14 a 2026-11-26 | Claude Code (Opus 5) (8), Claude Code (Opus 5.5) (15), Claude Code (Sonnet 5) (1), Claude Code (Sonnet 5.5) (3), Antigravity (Gemini 3.1 Pro) (1) |
| Artur Fernandes Galdino | 7 | 2026-09-25 a 2026-11-02 | Antigravity (Gemini 3.6 Flash) (1), Antigravity (Gemini 3.8 Flash) (6) |
| Pedro Américo | 6 | 2026-09-25 a 2026-12-01 | Antigravity (Gemini 3.1 Pro) (3), Antigravity (Gemini 3.8 Flash) (1), Antigravity (2) |
| Johnnatan Salles | 4 | 2026-09-28 a 2026-10-31 | Antigravity (Gemini 3.8 Flash) (3), GitHub Copilot (1) |


## Todas as sessões

| Data | Integrante | Ferramenta | Assunto |
|---|---|---|---|
| 2026-09-08 | Lucas Zanetti | Claude Code (Opus 5) | Levantamento das fontes e esqueleto do repositório |
| 2026-09-14 | João Pedro Lopes da Cruz | Claude Code (Sonnet 5) | Primeira subida do banco e correção de bugs na ingestão |
| 2026-09-22 | João Pedro Lopes da Cruz | Antigravity (Gemini 3.1 Pro) | Ingestão de Commodities e Energia via Alpha Vantage |
| 2026-09-24 | Lucas Zanetti | Claude Code (Opus 5.5) | Documentação da fonte IPCA/INPC no MkDocs |
| 2026-09-25 | João Pedro Lopes da Cruz | Claude Code (Opus 5) | Realinhamento dos caminhos de `data/` |
| 2026-09-25 | Artur Fernandes Galdino | Antigravity (Gemini 3.6 Flash) | Caracterização e Documentação do PIB da China |
| 2026-09-25 | Pedro Américo | Antigravity (Gemini 3.1 Pro) | Ingestão Banco Central (Dólar Comercial e Selic) |
| 2026-09-25 (Fase 2) | Pedro Américo | Antigravity (Gemini 3.1 Pro) | Finalização do Módulo de Macroeconomia |
| 2026-09-25 | João Pedro Lopes da Cruz | Claude Code (Opus 5) | Ingestão das Contas Nacionais Trimestrais (SIDRA 1846) |
| 2026-09-26 | Lucas Zanetti | Codex | Revisão do PR de Dólar e Selic |
| 2026-09-27 | João Pedro Lopes da Cruz | Claude Code (Opus 5) | Documentação da fonte Taxa SELIC (BCB/SGS) |
| 2026-09-27 (Fase 2) | João Pedro Lopes da Cruz | Claude Code (Opus 5) | Documentação do Dólar Comercial e remoção do `bcb.md` |
| 2026-09-27 (Fase 3) | João Pedro Lopes da Cruz | Claude Code (Opus 5) | Generalização das páginas de arquitetura |
| 2026-09-28 | Johnnatan Salles | Antigravity (Gemini 3.8 Flash) | Documentação, Pipeline e Dicionário de Dados do Salário Mínimo (DIEESE) e Clima Diário (INMET) |
| 2026-09-28 | João Pedro Lopes da Cruz | Claude Code (Opus 5) | Atualização da seção de Arquitetura para as fontes novas |
| 2026-09-28 | João Pedro Lopes da Cruz | Claude Code (Opus 5) | Discussão: migrar o IPCA para o DuckDB |
| 2026-09-28 | João Pedro Lopes da Cruz | Claude Code (Opus 5) | Arquitetura da E3: dbt, Dagster, MLflow e Streamlit |
| 2026-10-11 | João Pedro Lopes da Cruz | Claude Code (Opus 5.5) | Dagster como orquestrador |
| 2026-10-11 | João Pedro Lopes da Cruz | Claude Code (Opus 5.5) | `just` sem `sh` no Windows |
| 2026-10-11 | João Pedro Lopes da Cruz | Claude Code (Opus 5.5) | Lacunas da extração, commodities e testes do Dagster |
| 2026-10-11 | João Pedro Lopes da Cruz | Claude Code (Opus 5.5) | Correção: timeout do Postgres e ano fixo do PIB |
| 2026-10-11 | João Pedro Lopes da Cruz | Claude Code (Opus 5.5) | Plano de preparação da Bronze por base |
| 2026-10-11 | João Pedro Lopes da Cruz | Claude Code (Opus 5.5) | Revisão do plano da Bronze contra o padrão e contra toda a documentação |
| 2026-10-11 | João Pedro Lopes da Cruz | Claude Code (Opus 5.5) | E2 no plano e divisão de tarefas por pessoa |
| 2026-10-11 | João Pedro Lopes da Cruz | Claude Code (Opus 5.5) | Delta, fonte que some e tabela de respostas na Bronze |
| 2026-10-11 | Lucas Zanetti | Claude Code (Opus 5.5) | Bronze do IPCA em Delta (E2), diagramas e organização da documentação |
| 2026-10-12 | Johnnatan Salles | Antigravity (Gemini 3.8 Flash) | Bronze em Delta para Salário Mínimo (DIEESE) e Clima (INMET) na Entrega 2 |
| 2026-10-13 | Johnnatan Salles | Antigravity (Gemini 3.8 Flash) | Carga Bronze no DuckDB (dois modos) e isolamento dos módulos Dagster de Salário Mínimo e Clima |
| 2026-10-13 | Artur Fernandes Galdino | Antigravity (Gemini 3.8 Flash) | Implementação da Bronze do PIB da China em Delta Lake (E2) |
| 2026-10-13 | Artur Fernandes Galdino | Antigravity (Gemini 3.8 Flash) | Implementação da Bronze do PIB dos EUA e da Rússia em Delta Lake (E2) |
| 2026-10-13 | Pedro Américo | Antigravity (Gemini 3.8 Flash) | Implementação da Camada Bronze Delta de Dólar e Selic (E2) |
| 2026-10-13 | João Pedro Lopes da Cruz | Claude Code (Opus 5.5) | Helper da Bronze, E2 das commodities e do PIB e tarefas comuns dessas fontes |
| 2026-10-14 | João Pedro Lopes da Cruz | Claude Code (Sonnet 5.5) | Correção do build do MkDocs e retirada do plano de tarefas do site |
| 2026-10-14 | João Pedro Lopes da Cruz | Claude Code (Sonnet 5.5) | Consultas de diagnóstico: dbt Semantic Layer e aceite da E2 |
| 2026-10-18 | Lucas Zanetti | Codex (GPT-6) | Revisão dos ADRs e da stack tecnológica; guia detalhado em PDF para apresentação |
| 2026-10-29 | João Pedro Lopes da Cruz | Claude Code (Sonnet 5.5) | Metabase para visualizar o DuckDB e o Postgres |
| 2026-10-29 | João Pedro Lopes da Cruz | Claude Code (Opus 5.5) | Diagnóstico e desenho da Silver do PIB e das commodities |
| 2026-10-30 | João Pedro Lopes da Cruz | Claude Code (Opus 5.5) | Revisão do PLAN_E3_E4, conflito de merge, loaders Delta → DuckDB, base do dbt e Silver do PIB e das commodities |
| 2026-10-31 | Johnnatan Salles | GitHub Copilot | Bronze de medições INMET, Silver mensal de clima e salário, mapeamento de localidades e validação de limites da fonte |
| 2026-10-31 | Lucas Zanetti | Claude Code (Opus 5.5) | E3: IPCA e lojista até a Gold, CDC, SCD2, vitrine `serie` e EXPLAIN |
| 2026-11-01 | Pedro Américo | Antigravity (Gemini 3.1 Pro) | Camada Silver dbt de Macroeconomia, Dagster SLA/Freshness e Otimização EXPLAIN ANALYZE no PostgreSQL |
| 2026-11-02 | Artur Fernandes Galdino | Antigravity (Gemini 3.8 Flash) | Refatoração do PIB Internacional: Cliente WorldBank e Fusão da Camada Bronze (E3) |
| 2026-11-02 (Fase 2) | Artur Fernandes Galdino | Antigravity (Gemini 3.8 Flash) | Consolidação dos Testes e Loader do PIB Internacional no DuckDB (E3) |
| 2026-11-02 (Fase 3) | Artur Fernandes Galdino | Antigravity (Gemini 3.8 Flash) | Modelagem dbt (Silver/Gold) e Orquestração Dagster do PIB Internacional (E3) |
| 2026-11-02 (Fase 4) | Artur Fernandes Galdino | Antigravity (Gemini 3.8 Flash) | Limpeza de Legados, Unificação no Dagster e Diário de Bordo (E3) |
| 2026-11-08 | Lucas Zanetti | Claude Code (Opus 5.5) | Revisão e integração da E3: merge da `E3-pipeline`, execução do zero em clone limpo, correções de orquestração e Release Notes |
| 2026-11-09 | Lucas Zanetti | Claude Code (Sonnet 5.5) | Pendências da E3: salário mínimo na Gold e no painel, checks de frescura em todas as fontes e fusão `ingest_*`/`bronze_*` de clima e salário mínimo |
| 2026-11-09 | Lucas Zanetti | Claude Code (Sonnet 5.5) | Docs de arquitetura e ADRs desatualizados (dbt, Silver, Gold, Metabase) e primeiro teste E2E |
| 2026-11-09 | Johnnatan Salles | GitHub Copilot | Automação das medições INMET e preparo da Bronze antes do dbt |
| 2026-11-09 | João Pedro Lopes da Cruz | Claude Code (Sonnet 5.5 e Opus 5.5) | Comando `just painel-up` para pôr o Metabase no ar |
| 2026-11-11 | João Pedro Lopes da Cruz | Claude Code (Opus 5.5) | Revisão do PR #22 (clima): medições pelo BDMEP, `gold.fct_clima_mensal` e merge com a main |
| 2026-11-19 | João Pedro Lopes da Cruz | Claude Code (Opus 5.5) | Revisão do PR #21 (PROCON), preços de atacadista no Postgres (PR #23) e avaliação dos modelos de previsão (regressões x XGBoost) |
| 2026-11-26 | João Pedro Lopes da Cruz | Claude Code (Opus 5.5) | Preparo do deploy do site na Vercel: Felicia sem o Google ADK e API pelo domínio do site |
| 2026-11-09 | Johnnatan Salles | GitHub Copilot | Integração do cadastro de usuário com Supabase Auth via backend Python |
| 2026-11-09 | Johnnatan Salles | GitHub Copilot | Tabela pública de perfis sincronizada com Supabase Auth |
| 2026-11-09 | Johnnatan Salles | GitHub Copilot | Home simples e navegação de teste entre cadastro, login e home |
| 2026-11-09 | Johnnatan Salles | GitHub Copilot | Dashboard Dagster protegido por sessão Supabase e diagnóstico de login |
| 2026-11-09 | Johnnatan Salles | GitHub Copilot | Diagnóstico, carga inicial Gold e schedule focado do dashboard |
| 2026-11-09 | Johnnatan Salles | GitHub Copilot | Remoção do limite máximo de caracteres da senha |
| 2026-11-28 | Lucas Andrade Zanetti | Antigravity | Revisão completa do projeto (E4), atualização de documentação (PR #26), correção de testes e bugs críticos (PR #27), governança/LGPD e CI (PR #28) |
| 2026-12-01 | Pedro Américo | Antigravity | Auditoria completa pré-banca, fix de reprodutibilidade (`pyproject.toml`/`justfile`), portfólio de 6 ADRs (`0002`–`0006`), diário de bordo, retrospectiva, fixes de governança e Release Notes E4 |
| 2026-12-01 (Fase 2) | Pedro Américo | Antigravity | Implementação da Camada Semântica (`dbt/models/semantic/`), migration `0008_serie_semantica.sql` com RLS multi-tenant por `id_lojista`, testes E2E (`test_camada_semantica.py`, `test_cadeia_macroeconomia.py`) e sincronização da documentação |

---

## Lucas Zanetti

### 2026-09-08 — Claude Code (Opus 5) — levantamento das fontes e esqueleto do repositório

**O que a ferramenta fez**
- Consultou a API de metadados do IBGE (`servicodados.ibge.gov.br/api/v3/agregados`)
  e a API de valores (`apisidra.ibge.gov.br`) para caracterizar os agregados
  2938, 1419, 7060, 7063 e 1737: períodos, variáveis, categorias, localidades.
- Mediu, com requisição real: linhas com valor por mês de cada agregado, tamanho
  e tempo de resposta, teto de 50.000 valores por requisição, ganho do formato
  compacto `/f/c/h/n` e razão de compressão gzip.
- Comparou as listas de categorias das três tabelas de IPCA e levantou as
  renomeações de subitem com código estável (43), entradas (103) e saídas (111).
- Escreveu o esqueleto deste repositório: migrations, cliente da API, CLI de
  ingestão, justfile, README e o rascunho de `docs/adr/0001`.
- Preencheu parte da planilha de acompanhamento da disciplina.

**O que foi verificado e como**
- Sintaxe de todo o SQL de `migrations/` e `sql/` conferida com `pglast`
  (libpg_query, o parser do próprio PostgreSQL).
- `ruff check` e `ruff format` passam em `src/`.
- Os números de volume vieram de requisição real; os totais por agregado são
  **extrapolação** de um mês amostrado vezes o número de meses, e estão
  marcados como estimativa onde aparecem.

**O que NÃO foi verificado**
- O `docker compose up` não foi executado (daemon do Docker indisponível na
  máquina em que a sessão rodou). O esquema nunca foi aplicado num Postgres real
  e a ingestão nunca escreveu no banco. Isso é o primeiro passo da Squad.
- Nenhum benchmark de consulta foi rodado. O ADR ainda não tem medição.

**Decisões que continuam sendo da Squad**
- A escolha registrada em `docs/adr/0001` (insert-only x CRUD, normalização,
  carimbo de tempo) e as alternativas consideradas.
- O recorte de fontes: manter INPC e número-índice, ou cortar.

### 2026-09-24 — Claude Code (Opus 5.5) — documentação da fonte IPCA/INPC no MkDocs

**O que a ferramenta fez**
- Levou para o site as linhas do IPCA/INPC da planilha de acompanhamento,
  conferindo cada afirmação contra `migrations/`, `sidra.py` e `ingest.py`:
  seção 2 e leitura do armazenamento em `fontes/sidra.md`, dicionário
  `dicionario/sidra.md` e a seção do IPCA em `pipeline/pipelineDados.md`.
- Corrigiu links quebrados (`carga.md` removido, link para `src/`) que faziam
  `mkdocs build --strict` falhar.

**O que foi verificado e como**
- `just docs-build` (`mkdocs build --strict`) passa sem warning.
- Os dois exemplos SQL do dicionário foram validados só sintaticamente com
  `pglast`; não rodaram contra o banco (Docker indisponível na sessão).

**O que NÃO foi verificado**
- Números de volume foram reaproveitados da caracterização de 2026-09-08; nada
  foi medido de novo.

### 2026-09-26 — Codex — revisão do PR de Dólar e Selic

**O que a ferramenta fez**
- Revisou o PR #3, integrou a `main` e resolveu conflitos de documentação,
  navegação e automação.
- Alinhou Dólar e Selic ao DuckDB analítico único em
  `data/duckdb/inflatrack.duckdb` e moveu o esquema para
  `scripts/setup_duckdb_macro.sql`.
- Corrigiu caminhos da camada raw, datas finais estáticas, ausência do comando
  `seed-macro`, timeouts HTTP e propagação de falhas.
- Corrigiu a semântica da série SGS 11 para taxa efetiva diária e adicionou a
  coluna `observado` para distinguir publicações do BCB de valores preenchidos.
- Ampliou os testes para transformação do calendário e UPSERT idempotente.

**O que foi verificado e como**
- Oito testes automatizados passaram.
- Uma carga real de 19–25/09/2026 consultou Olinda/PTAX e SGS, gerou sete dias
  por tabela (cinco observados e dois preenchidos) e permitiu `JOIN` diário sem
  lacunas no mesmo DuckDB.
- A documentação foi compilada com `mkdocs build --strict`.

**O que NÃO foi verificado**
- A carga histórica completa desde 2020 e a Alpha Vantage não foram reexecutadas
  para evitar consumo desnecessário de tempo e cota externa.

### 2026-10-11 — Claude Code (Opus 5.5) — Bronze do IPCA em Delta (E2), diagramas e organização da documentação

**Pedidos:** (1) fazer a parte do IPCA/INPC do plano `tasks_entrega_2.md`; (2) trocar os
diagramas Mermaid por algo mais legível; (3) reorganizar este registro por integrante;
(4) melhorar a leitura da documentação sem mudar a estrutura das seções; (5) commits
separados e um PR.

**O que a ferramenta fez**
- Escreveu `src/inflatrack/bronze_ipca.py` (transformação sem descarte, checagens de esquema
  e volume, gravação de `ipca_resposta` e `ipca_observacao` em Delta, importação dos
  `.json.gz`) e ligou-o ao ingestor, mantendo a escrita no Postgres. Acrescentou
  `sidra.buscar_resposta`, que devolve o corpo como veio.
- Fez o agendamento do SIDRA reler os três meses anteriores a cada ciclo (política de dado
  atrasado), com teste.
- Escreveu `tests/test_ipca.py` (25 testes) com respostas reais do SIDRA como fixtures.
- Gerou os 12 diagramas SVG por `scripts/gerar_diagramas.py` e os colocou nas páginas.
- Reagrupou as 25 entradas deste arquivo por integrante, pelo autor do commit de cada uma,
  sem alterar o texto de nenhuma.
- Escreveu `docs/evidencias/e2/ipca.md` e a seção "Bronze em Delta" do dicionário.

**O que foi verificado e como**
- Carga histórica real dos cinco agregados (886 requisições, ~21 min): 9.116.436 linhas no
  Delta e 5.992.897 no Postgres; a diferença é exatamente o número de marcadores.
- Reexecução de jul–set/2026: nenhuma linha nova, nenhuma versão nova no Delta.
- Importação dos 886 `.json.gz` numa pasta vazia: resultado idêntico, linha a linha, ao da
  ingestão direta; segunda importação sem linha nova.
- `pytest`: 55 testes passam. `ruff` limpo nos arquivos alterados.
- `mkdocs build --strict` passa. Os diagramas foram conferidos em captura de tela do site,
  nos temas claro e escuro.

**Erros do plano e do código encontrados na verificação**
- As variáveis do 7060 são 63, 66, 69 e 2265; o plano citava a 2266, que só existe no 1737.
- `observacao.valor numeric(16,7)` grava como zero o número-índice de dez/1979 a ago/1982
  (33 meses). Registrado na evidência, **não corrigido**.
- O `main` estava com `mkdocs build --strict` quebrado (menu apontando para duas páginas
  ausentes); corrigido num commit à parte.
- Dois defeitos da própria ferramenta, corrigidos antes do PR: um teste com literal que o
  `gitleaks` tomou por segredo (reescrito, sem contornar o hook) e uma regra de CSS que fazia
  tabelas largas estourarem.

**O que NÃO foi verificado**
- A frequência real de revisão do IBGE: todo o histórico foi baixado numa única data.
- O agendamento rodando de verdade no Dagster em dias consecutivos; só o teste do que ele pede.
- A renderização em celular e em navegador que não seja o Chromium.
- 19 erros de `ruff` que já existiam nos arquivos de commodities continuam lá.

**Decisões que continuam sendo da Squad**
- Delta × Iceberg e o codec (medido: zstd ocupa menos da metade do snappy na tabela de
  respostas, com a mesma leitura). As tabelas estão em Delta com snappy, o padrão da biblioteca.
- O helper comum `inflatrack/bronze.py` não existia; a gravação ficou num módulo do IPCA.
- O diário de bordo das Semanas 7 a 10 não foi escrito pela ferramenta.

### 2026-10-18 — Codex (GPT-6) — revisão dos ADRs, justificativas da stack e guia de apresentação

**O que a ferramenta fez**
- Comparou ADRs, documentação arquitetural, plano E2/E3, migrations e evidências das fontes para alinhar as justificativas tecnológicas ao estado documentado.
- Moveu o registro geral da stack para `docs/arquitetura/stackTecnologica.md`, fora da numeração de ADRs. O plano reserva ADR 0004 para CDC/ingestão e Delta Lake versus Iceberg.
- Corrigiu o estado do ADR 0003: o calendário civil e o `forward fill` existem nos loaders legados do BCB, enquanto a Bronze Delta guarda só as observações publicadas e a migração para Silver ainda está pendente.
- Explicitou que commits/versões são registrados pelo Delta Lake, enquanto idempotência depende também de hashes e chaves da lógica de ingestão. Atualizou as páginas de arquitetura que descrevem essa fronteira.
- Apontou a implementação parcial do ADR 0001: observações são preservadas, mas o nome da classificação ainda é sobrescrito e a vigência histórica não pode ser reconstruída.
- Gerou `output/pdf/guia-apresentacao-inflatrack.pdf`, com arquitetura, justificativas e limites da stack, entregáveis documentados, evidências quantitativas, pendências, glossário, exemplo técnico e roteiro de apresentação.

**O que foi verificado e como**
- `uv run --group docs mkdocs build --strict` passou após corrigir o link do ADR 0002 na nova página da stack. O build ainda informa que três páginas existentes estão fora do menu; não são warnings de link.
- O PDF foi extraído com `pdftotext`, contém 14 páginas e foi renderizado com `pdftoppm`; todas as páginas foram inspecionadas visualmente.
- Os volumes quantitativos foram comparados com as nove páginas por fonte em `docs/evidencias/e2/` e o estado das tarefas com `tasks_entrega_2.md` e o índice `docs/evidencias/e2/index.md`.

**O que NÃO foi verificado**
- Nenhuma carga foi reexecutada contra as APIs nem banco/migration foi alterado.
- Não foram executados testes automatizados, benchmarks, protótipo de CDC ou experimento dbt; esses itens continuam fora da revisão documental.

**Decisões que continuam sendo da Squad**
- Concluir o ADR 0004 sobre Delta/Iceberg e mecanismo de CDC, e planejar Silver/Gold, histórico de classificação, clima diário e integração limpa da E2 conforme o plano.

### 2026-10-31 — Claude Code (Opus 5.5) — E3: IPCA e lojista até a Gold, CDC, SCD2, vitrine `serie` e EXPLAIN

**O que a ferramenta fez**
- Fundiu `ingest.py` e `bronze_ipca.py` em `bronze/ipca.py`, tirou a gravação em `data/raw/`, criou `ipca_metadados` no Delta e `common/db.py`, e separou os testes em `tests/unit/` e `tests/integration/`.
- Criou `load_ipca.py`, `load_transacional.py`, `orchestration/assets/ipca.py` e `orchestration/assets/transacional.py`, tirando o IPCA de `ingestao.py`.
- Escreveu as migrations `0004` (precisão do 1737, vigência da cesta, `reajuste_custo`, `venda_mensal`, gatilho insert-only, `REPLICA IDENTITY FULL` e publicação) e `0005` (schema `serie`, índice e papéis).
- Implementou o CDC (`cdc/transacional.py`, com decodificador do `pgoutput`) e a demonstração (`cdc/simular_mudancas.py`), e redigiu o ADR.
- Escreveu a Silver e a Gold do IPCA e do lojista, as duas SCD2, os testes singulares, a medição com `EXPLAIN` e a documentação.

**O que foi verificado e como**
- Pipeline refeito do zero num Postgres descartável, com os dados reais do IPCA e o lojista fictício: 114 de 114 itens do dbt nesta trilha; 127 de 127 no projeto, sem as trilhas de PIB e commodities, cuja Bronze não existe nesta máquina.
- `uv run pytest`: 205 testes passando, com Postgres no ar.
- Números conferidos contra o IBGE: 4,58% no índice geral em set/2026; -10,8650% contra -10,86% publicados para Arroz em Brasília; diferença máxima de 0,0326 p.p. entre o acumulado calculado e o publicado.
- Coleta real no SIDRA (`coletar`, agregados 7060 e 1737, um mês cada) e materialização no Dagster de `ipca_duckdb` e `transacional_delta`.
- Migrations `0004` e `0005` aplicadas a uma cópia do volume de desenvolvimento (5.992.897 linhas em `observacao`).

**Erros da ferramenta encontrados durante a verificação**
- Regra errada de 12/17 localidades no teste: corrigida depois de olhar o dado (elas entraram em 2014 e 2018).
- Janela de 12 meses da fato do lojista errada no mês ainda não publicado (mostrava -5,65% em vez de -10,87%): corrigida.
- Duas fontes do dbt com a mesma chave de ativo quebrando o Dagster, e sintaxe errada de `alter default privileges` na `0005`: corrigidas.

**O que NÃO foi verificado**
- As trilhas de PIB e commodities do `dbt build` nesta máquina, por falta da Bronze delas.
- As migrations no volume real de desenvolvimento, que continua intocado: só na cópia.
- O painel do Metabase e `just migrar` no compose padrão. A pergunta 1 continua lendo `public.observacao`; só o `JOIN` dela foi ajustado à nova vigência.
- A vazão do CDC. A causa do aborto ao terminar (`deltalake` + `pyarrow`, registrado no plano, Seção 6.3) não foi investigada; o código foi desviado dele.
- A carga completa do SIDRA não foi refeita (886 requisições): a Bronze é a de 2026-10-11, até set/2026.

**Decisões que continuam sendo da Squad**
- Numeração do ADR do CDC.
- Revisar as divergências do plano registradas na Seção 5.1.

---

### 2026-11-08 — Claude Code (Opus 5.5) — revisão e integração da E3 em clone limpo

**O que a ferramenta fez**
- Constatou que `feat/ajusteClima-entrega3` não tinha commits além da `E3`. A pedido, revisou a E3 contra a Seção 5 do `PLAN_E3_E4.md` e mergeou a `E3-pipeline` (João Pedro, 9 commits sem PR) na integração.
- Rodou a E3 do zero num clone limpo, com Postgres e Dagster próprios: `popular_banco_job`, `simular-cdc`, `analitico_job`, Metabase e `just metabase-painel`.
- Corrigiu três defeitos achados nessa execução: `pib_duckdb` pulado pelo Dagster no `pib_job` (a carga foi para o `analitico_job`), slot do CDC invalidado por WAL da carga do IPCA (o CDC passou a esperar o SIDRA no `popular_banco_job`) e o healthcheck do Postgres que liberava o `just up` durante as migrations. Escreveu primeiro os testes que falhavam nos dois primeiros.
- `just test` passou a rodar `dbt parse`; atualizou README (como reproduzir a E3), `docs/pipeline/orquestracao.md`, nav do MkDocs e escreveu `docs/evidencias/e3/release_notes.md`.

**O que foi verificado e como**
- No clone limpo: os 10 jobs de fonte em SUCCESS (32,8 min); 243 partições do IPCA com out/2026 pendente; `analitico_job` em SUCCESS depois da correção; `serie.fct_inflacao_mensal` com 1.662.314 linhas; as 6 perguntas do painel executadas pela API do Metabase com o usuário só-leitura, todas com linhas.
- `just check` (306 testes, nenhum pulado), `just dbt-test` (224/224) e `just docs-build`.

**Erros da ferramenta encontrados durante a verificação**
- O primeiro teste da invariante pegava os modelos do dbt (multi-asset de saída opcional) e o job implícito do Dagster: restringido a ativos particionados e jobs declarados.

**O que NÃO foi verificado**
- Medições do INMET: o endpoint diário respondeu 404 e depois derrubou a conexão; não deu para saber se exige token.
- O `popular_banco_job` inteiro de novo com a nova ordem do CDC: a ordem foi coberta por teste e o CDC rodou depois da carga, num slot recriado à mão.
- O volume de desenvolvimento local não foi tocado.

**Decisões que continuam sendo da Squad**
- Recriar o slot do CDC automaticamente quando ele se perde, ou manter a falha explícita de hoje.
- Levar o salário mínimo e o clima até a Gold, e fundir `ingest_*`/`bronze_*` dessas fontes.

---

### 2026-11-09 — Claude Code (Sonnet 5.5) — pendências da E3: salário mínimo na Gold, freshness em todas as fontes e fusão da Bronze

**O que a ferramenta fez**
- Fundiu `ingest_salario_minimo` + `bronze_salario_minimo` em `bronze/salario_minimo.py` e `ingest_clima` + `bronze_clima` em `bronze/clima.py` (subcomandos `coletar`, `checar`, `importar`, `load`); atualizou aliases do pacote, ativos do Dagster, `justfile` e testes.
- Criou `gold.fct_salario_minimo_mensal` (reajuste e ganho real em 12 meses, valores corrigidos pelo IPCA), acrescentou-a à migration `0005` e a `exportar_serie.TABELAS`, e abriu uma segunda pergunta da P3 no painel (`p3_salario_minimo_real.sql`).
- Reescreveu `orchestration/assets/checks.py` em torno de um `Sla` por fonte: checks de frescura e volume para IPCA, salário mínimo, PIB, PIB internacional, catálogo do clima e commodities, além dos três que já existiam.
- Atualizou `sla_e_freshness.md`, `orquestracao.md`, o dicionário do salário mínimo, as release notes e `GUIA-PROJETO.md`.

**O que foi verificado e como**
- `dbt build` dos três modelos (Silver e Gold do salário mínimo) numa cópia do DuckDB com o HTML de fixture do DIEESE: 17 de 17 PASS; valores conferidos à mão em meses de referência.
- Migration `0005`, cópia para `serie` (duas vezes, para provar o delete+insert), `tests/integration/test_serie_permissoes.py` (6 passaram) e a nova consulta da P3, lida com os papéis `metabase_leitor` e `lojista_app`, num Postgres descartável em projeto Compose separado, removido depois.
- `tests/orchestration/test_checks.py`: 33 passaram; os checks de IPCA e salário mínimo também rodaram contra o DuckDB real (69 dias de defasagem, SLA cumprido).
- `ruff check` sem erro; `pytest` completo: 309 passaram, 22 pulados (sem o Postgres do projeto no ar).
- Numa cópia isolada da árvore de trabalho (Postgres e portas próprios, dados reais; IPCA copiado do banco de desenvolvimento): `macro_job`, `commodities_job`, `pib_internacional_job`, `dieese_job`, `clima_job`, coleta do PIB (2015 a 2026) e `analitico_job` em SUCCESS, com os 9 checks de frescura passando dentro do Dagster; `just dbt-test` 230/230; `pytest` 331 passaram e 0 pulados; `just metabase-painel` com 7 perguntas. A cópia foi desmontada depois.
- A migration `0005` foi aplicada ao volume de desenvolvimento do usuário (`just migrar`): `serie.fct_salario_minimo_mensal` existe, com leitura para `metabase_leitor` e `lojista_app`.
- `mkdocs build --strict` sem erro depois das mudanças de documentação.

**Erros da ferramenta encontrados durante a verificação**
- Reescrevi `sla_e_freshness.md` inteiro, contra a regra de preservar a estrutura de documentos de entrega; restaurei o original e refiz só com acréscimos.

**O que NÃO foi verificado**
- As medições diárias do clima (`clima_medicoes`) seguem fora do pipeline e sem check; o endpoint do INMET não foi testado.
- O `popular_banco_job` inteiro e o CDC (`simular-cdc` e `transacional_job`) não foram rodados na cópia: o IPCA e o `bronze.transacional_mudanca` vieram do banco de desenvolvimento.

**Decisões tomadas pelo usuário depois da entrega**
- O prazo de 75 dias do SLA de IPCA e salário mínimo foi mantido e registrado em `sla_e_freshness.md`, seção 5.
- O Parquet e o raw legados da coleta do salário mínimo foram mantidos, por causa do loader da E1.

---

### 2026-11-09 (2) — Claude Code (Sonnet 5.5) — docs de arquitetura e ADRs desatualizados, e primeiro teste E2E

**O que a ferramenta fez**
- Atualizou, com diff mínimo por linha, as páginas que ainda chamavam dbt, Silver, Gold e painel de "planejados": `stackTecnologica.md`, `arquiteturaMedallion.md`, `visaoGeral.md`, `fluxoDados.md`, `componentes.md`, `contratoEtapas.md`, os rótulos "Streamlit" dos três diagramas SVG e os ADRs 0001 (`docs/arquitetura.md`), 0002 e 0003. O Metabase substituiu o Streamlit nas descrições.
- Descobriu, ao conferir o código, que o ADR 0003 (calendário civil com `forward fill`) não está implementado na trilha atual: os carregadores legados foram removidos e a Silver mensal só conta os dias úteis publicados. O ADR foi corrigido para dizer isso, sem declarar a decisão superada.
- Criou `tests/e2e/test_cadeia_salario_minimo.py` (6 testes): HTML do DIEESE até a consulta da P3 do painel, com o código real de Bronze, loader, dbt e cópia para o Postgres, e o IPCA sintético para ter um oráculo.
- Registrou a cobertura E2E (o que existe e o que falta) nas release notes.

**O que foi verificado e como**
- `tests/e2e`: 6 passaram, com o Postgres do projeto no ar. Quebrar as fórmulas do modelo `fct_salario_minimo_mensal` de propósito fez 2 testes falharem; o modelo foi restaurado e os 6 voltaram a passar.
- `mkdocs build --strict` sem erro depois das edições.
- Cada afirmação nova de documento foi conferida no código (nomes de tabelas Delta, modelos da Gold, contagem de testes dbt, quais fontes ainda gravam `data/raw/`).

**O que NÃO foi verificado**
- `docs/fontes/*`, `docs/dicionario/*` (exceto o salário mínimo) e `docs/visaoGeral/onboarding.md` não foram revisados: podem ter as mesmas referências antigas.
- A decisão formal da Squad no ADR 0001 (`Decisores`) não foi alterada: não há registro de aprovação.
- O E2E do salário mínimo não cobre o IPCA real, o CDC nem um job do Dagster.
- No volume de desenvolvimento do usuário, que não tem a migration `0004`, a suíte dá 327 passaram, 1 falha e 9 pulados (`test_renomear_na_cesta_...` e o CDC). Num Postgres descartável com todas as migrations: 337 passaram, 0 pulados. A `0004` não foi aplicada ao volume do usuário: não foi pedida.

**Decisões que continuam sendo da Squad**
- Marcar o ADR 0003 como superado pelo grão mensal ou reimplementar o calendário civil no dbt.
- Estender o E2E (IPCA, lojista e isolamento) na E4.

---

### 2026-11-28 — Antigravity — revisão completa (E4), atualização de documentação, correções críticas, governança/LGPD e CI

**O que a ferramenta fez**
- Auditou toda a documentação e o código do repositório (pipeline de dados, orquestração Dagster, dbt, backend FastAPI, frontend Next.js e deploy em produção em `inflatrack.vercel.app`) para mapear o estado real da Entrega 4 e o que faltava.
- **PR #26 (`docs/atualizar-documentacao-e4`):** atualizou 39 documentos existentes (READMEs, arquitetura, dicionários, fontes e guias operacionais), criou `docs/arquitetura/aplicacaoWeb.md` e `docs/dicionario/supabase.md`, e reorganizou `mkdocs.yml` (com `exclude_docs` para `handoff/` e `superpowers/`).
- **PR #27 (`fix/testes-e-bugs-criticos`):** corrigiu os 3 testes quebrados na `main` (`test_dashboard_job_is_focused_and_scheduled`, `test_popular_cobre_todos_os_jobs` e `test_dashboard_reads_the_published_locality_from_supabase`) e resolveu bugs críticos:
  - *Pipeline/CDC:* `fct_salario_minimo_mensal` em `TABELAS_DASHBOARD` e `dashboard_job`; agendamento do `analitico_job`; tratamento de `datetime`/`None` em `orchestration/assets/checks.py`; tags dinâmicas em `orchestration/popular.py`; proteção contra loop infinito em transação longa no CDC (`src/inflatrack/cdc/transacional.py`); suporte a `ds.Dataset` em `common/bronze.py`; `quote_plus` no DSN (`common/db.py`); serialização de `datetime` em `publicar_site.py`.
  - *Backend web:* limpeza de cookies em sessão expirada (`_SessionExpiredError`), `_cookie_secure()` fail-safe na Vercel, coalescing de refresh concorrente (`_REFRESH_INFLIGHT`), revogação de sessão no logout com apenas `refresh_token`, reutilização de conexão única por requisição via `ContextVar` (`_com_conexao_unica`), rate limit por usuário em `/chat`, validação de `uf` contra `BrazilianState`, `extra="forbid"` + limite de senha no login, retentativas 502/503/504 e proteção contra prompt injection em `chat.py`, escape de curingas `ILIKE` em `publicacao.py` e `"maxDuration": 60` em `web/backend/vercel.json`.
  - *Frontend web:* ocultação do chat da Felícia em `/login` e `/cadastro` com limpeza de estado ao desmontar, renderização segura de Markdown em React, separação de `/auth/me` do fetch do dashboard, troca IPCA/INPC sem refetch, limpeza de `inflatrack:*` no logout, sequenciamento de chamadas em `produtos.tsx`, normalização de acentos e correção de hidratação no cadastro.
- **PR #28 (`feat/governanca-lgpd-e-ci`):** criou a documentação de Governança e LGPD (`docs/governanca/index.md`, `catalogo_e_linhagem.md`, `lgpd.md`, `controle_de_acesso.md`) adicionada ao `mkdocs.yml`, o workflow de CI `.github/workflows/ci.yml` (4 jobs paralelos) e o script `scripts/verificar_clone_limpo.sh`.

**O que foi verificado e como**
- `mkdocs build --strict`: passou sem erros nem páginas órfãs após PR #26 (1,09 s) e após PR #28 (1,24 s).
- `ruff check src/ orchestration/ web/backend/ tests/`: 0 erros.
- `dbt parse --quiet`: 0 erros.
- `pytest tests/unit tests/orchestration -q`: 386 passaram, 0 falhas.
- `uv run --with-requirements web/backend/requirements.txt --with pytest pytest web/backend/tests -q`: 91 passaram, 0 falhas.
- Frontend (`web/frontend`): `npx next typegen`, `npx tsc --noEmit`, `npm run lint` e `npm run build` passaram sem erros.
- Validação de `.github/workflows/ci.yml` via `yaml.safe_load`, sintaxe de `scripts/verificar_clone_limpo.sh` via `bash -n`, e verificação de conflito entre `main`, PR #26, PR #27 e PR #28 via `git merge-tree --write-tree` (0 conflitos).
- Smoke test contra o deploy de produção (`https://inflatrack.vercel.app/`) validando login, dashboard, produtos, simulador de reajuste e resposta da Felícia.

**O que NÃO foi verificado**
- Testes de integração e E2E que dependem de PostgreSQL local e Docker rodando (`tests/integration/`, `tests/e2e/`) não foram executados nesta sessão.
- Execução real do workflow `.github/workflows/ci.yml` nos runners do GitHub Actions (será validada automaticamente após o merge dos PRs na `main`).
- Aplicação da migration de RLS por `id_lojista` no PostgreSQL local e propagação de `DELETE` de lojista em `int_transacional__mensal.sql` (documentados como plano de mitigação em `docs/governanca/`).

---

## João Pedro Lopes da Cruz

### 2026-09-14 — Claude Code (Sonnet 5) — primeira subida do banco e correção de bugs na ingestão

**O que a ferramenta fez**
- Subiu o Postgres pela primeira vez (`just up`), aplicando `migrations/` do
  zero num volume novo; conferiu as 9 tabelas criadas.
- Ao rodar `just seed` (agregado 2938), encontrou e corrigiu um bug em
  `ingest.py::carregar_periodo`: `create temp table carga (like observacao
  including defaults)` não copia a propriedade `generated always as identity`
  da coluna `id` — faltava `including identity`, o que quebrava todo `COPY`
  com violação de not-null.
- Ao rodar `just seed-amostra` (agregado 7060) com o primeiro bug corrigido,
  encontrou um segundo bug, mais sério: os valores do SIDRA (`/values`)
  identificam a categoria por `D4C`, que é o **id interno** da categoria
  (7169, 7170, 7171...), não pelo código natural (`1`, `11`, `1101002`...)
  que `sidra.categorias()` extrai do rótulo e que `classificacao.codigo` usa
  como chave. Os dois só coincidiam por acaso no índice geral (`7169`),
  quebrando a FK a partir da segunda categoria em diante. Corrigido
  construindo, em `sincronizar_cesta`, um mapa `id_sidra -> codigo` a partir
  dos metadados, e traduzindo `D4C` por esse mapa em `carregar_periodo`.
- Tratou o caso do agregado 1737 (série do índice geral desde 1979, sem
  dimensão de classificação — payload não tem `D4C`): mapeado para o
  sentinela `7169` (índice geral) em vez de estourar `KeyError`. Não foi
  possível confirmar em carga real porque `just seed` ainda não chegou a esse
  agregado nesta sessão.
- Corrigiu `nivel_do_codigo("7169")`, que classificava o índice geral como
  `"item"` por comprimento de string; agora reconhece o código sentinela e
  devolve `"geral"`. Como já havia uma linha gravada com o valor antigo (em
  `classificacao`, tabela de referência — não `observacao`/`reajuste`),
  corrigida com `UPDATE` pontual.
- Rodou `just seed-amostra` (agregado 7060, mai–jul/2026) com as correções:
  64.860 linhas inseridas, sem erro.
- Explicou ao usuário, ao longo da sessão, a leitura de `sql/verificar_carga.sql`
  (por que a segunda consulta fica vazia com o banco vazio) e escreveu
  consultas SQL ad-hoc para listar categorias da cesta.

**O que foi verificado e como**
- `just check` (ruff format + ruff check) passa em `src/` após as correções.
- A carga de amostra (7060, 3 meses) rodou de ponta a ponta contra o Postgres
  real, com `SELECT` manual conferindo que os valores gravados (variação
  mensal, acumulada em 12 meses, índice) batem com o que a API do SIDRA
  devolve para o mesmo período.
- `git diff` revisado manualmente antes de sugerir mensagem de commit;
  nenhum commit foi feito (pedido explícito do usuário).

**O que NÃO foi verificado**
- `just seed` completo (2938, 1419, 7060, 7063, 1737) não foi rodado nesta
  sessão — só a amostra do 7060. O agregado 1737 (índice geral sem
  classificação) não teve o caminho de código exercitado contra a API real.
- `pytest` não roda nada (`no tests ran`) — o projeto ainda não tem testes
  automatizados para `ingest.py`/`sidra.py`; a correção foi validada só por
  execução manual e inspeção do payload da API.
- `verificar-carga` não foi checado contra a série completa, só contra a
  amostra parcial de uma fonte.

**Decisões que continuam sendo da Squad**
- Adicionar teste automatizado que cubra a tradução `D4C -> codigo` e a
  criação da tabela `carga`, para não depender de execução manual contra a
  API real a cada regressão.

### 2026-09-22 — Antigravity (Gemini 3.1 Pro) — Ingestão de Commodities e Energia via Alpha Vantage

**O que a ferramenta fez**
- Escreveu o script de inicialização do banco analítico local `scripts/setup_duckdb.sql` (e o utilitário Python `scripts/init_db.py`).
- Ajustou o `PIVOT` da view DuckDB `vw_commodities_features` listando explicitamente as cotações na cláusula `IN (...)`, devido à limitação nativa do DuckDB de não suportar views com criação dinâmica de colunas a partir de dados.
- Implementou o client da API `src/inflatrack/alphavantage.py` tratando o rate limiting explícito do plano free da Alpha Vantage (pausas de ~13s).
- Desenvolveu as CLIs de ingestão `src/inflatrack/ingest_commodities.py` (download via API e armazenamento em formato apache parquet na camada *raw*) e carga `src/inflatrack/load_commodities.py` (leitura dos parquets e `UPSERT` direto no banco DuckDB).
- Adicionou as dependências de ambiente com o gerenciador `uv`: `duckdb`, `pandas`, `pyarrow`, `requests` e `python-dotenv`.
- Documentou a execução do novo pipeline de commodities em `docs/fontes/como_rodar.md`.

**O que foi verificado e como**
- A inicialização do banco rodou de forma funcional na máquina, confirmando a criação das tabelas corretas.
- O script de carga (`load_commodities.py`) foi verificado via geração de arquivos *mock* artificiais localmente usando pandas/pyarrow, provando a eficácia e tolerância a falhas na leitura dos arquivos em lote `data/commodities_raw/*.parquet` nativamente.
- O formato Wide Format para Machine Learning da View via `PIVOT` foi testado com sucesso conectando ao arquivo e usando `.df()` para inspecionar os tipos e colunas (9 features geradas + data da medição).

**O que NÃO foi verificado**
- O download real dos dados (requisições de rede à API Alpha Vantage) durante o processo, pois o `.env` estava propositalmente sem a chave de uso diário definida (`ALPHAVANTAGE_API_KEY=`).

**Decisões que continuam sendo da Squad**
- Preencher a chave `ALPHAVANTAGE_API_KEY` na configuração `.env`.
- Executar o download ponta-a-ponta para validar os schemas do JSON real retornado pela API e se os mesmos se encaixam no esperado.

### 2026-09-25 — Claude Code (Opus 5) — realinhamento dos caminhos de `data/`

**O que a ferramenta fez**
- Atualizou os scripts para a nova hierarquia de `data/` criada pela Squad:
  cru do IPCA em `data/raw/ipca-inpc/` (default do `--raw-dir` em `ingest.py`),
  cru das commodities em `data/raw/commodities_raw/`, Parquet em
  `data/parquet/` e banco em `data/duckdb/inflatrack.duckdb`
  (`load_commodities.py`, `scripts/init_db.py`, `src/dados_duck.py`).
- Tornou a ingestão de commodities de fato ELT: `ingest_commodities.py` agora
  grava a resposta da Alpha Vantage em JSON gzip na camada crua e só depois
  relê esse arquivo para gerar o Parquet — antes o Parquet nascia da resposta
  em memória e a camada crua não existia para essa fonte.

**O que foi verificado e como**
- Round-trip raw → Parquet de `ingest_commodities.py` exercitado primeiro com
  payload sintético (sem gastar cota da API), incluindo o descarte de valores
  `"."`.
- **Pipeline completo rodado do zero**, com `data/` renomeado para `data_old/`
  e a árvore reconstruída do nada: `scripts/init_db.py` criou
  `data/duckdb/inflatrack.duckdb`; `ingest_commodities --commodity ALL --modo
  historico` gerou os 9 `.json.gz` em `data/raw/commodities_raw/` e os 9
  `.parquet` em `data/parquet/`; `load_commodities` carregou 26.781 registros
  no DuckDB. As views foram inspecionadas com `src/dados_duck.py`
  (`vw_features_daily` até 2026-09-22, `vw_features_monthly` até 2026-07-01).
- **Conexão real com a Alpha Vantage:** 9 requisições HTTP bem-sucedidas
  (WTI, BRENT, NATURAL_GAS, WHEAT, CORN, COTTON, SUGAR, COFFEE,
  ALL_COMMODITIES), com o rate limiting de ~12 s entre chamadas funcionando.
  O schema do JSON real bate com o esperado por `process_response`. O total
  ficou 13 linhas acima do backup — os pregões novos das séries diárias.
- **Conexão real com o SIDRA:** `just up` subiu o Postgres e
  `ingest --agregado 7060 --de 2026-05 --ate 2026-07` fez 1 requisição à API
  de metadados (457 categorias sincronizadas) e 3 à API de valores, gravando
  `7060-202605/06/07.json.gz` em `data/raw/ipca-inpc/`. As três retornaram
  "0 linhas novas", o que confirma a idempotência: o volume `pgdata` sobreviveu
  e esses meses já estavam carregados. `observacao` segue com 5,9 mi de linhas
  nos cinco agregados.

**O que NÃO foi verificado**
- A inserção de linhas novas em `observacao`: como o volume `pgdata` não foi
  derrubado, a carga do IPCA só exercitou o caminho idempotente. Para ver o
  `COPY` inserindo de fato é preciso `just reset` antes.
- A carga histórica completa do IPCA (`just seed`, ~880 requisições ao SIDRA)
  não foi refeita — o histórico veio do backup em disco.

**Decisões que continuam sendo da Squad**
- Apagar ou manter `data_old/` (49 MB), que ficou no disco como backup.

### 2026-09-25 — Claude Code (Opus 5) — ingestão das Contas Nacionais Trimestrais (SIDRA 1846)

**Prompt da Squad**
Implementar a tabela [1846 do SIDRA](https://sidra.ibge.gov.br/tabela/1846) na
trilha existente: baixar pela API os indicadores que afetam o preço ao
consumidor (agropecuária, eletricidade e gás, serviços, comércio, transporte,
atividades financeiras, impostos sobre produtos, PIB, despesas de consumo,
exportação e importação), gravar o cru em `json.gz`, organizar em Parquet no
padrão do projeto e levar ao DuckDB — ponderando se atualizar o banco existente
ou criar um por fonte.

**O que a ferramenta fez**
- `src/inflatrack/pib.py`: catálogo da tabela 1846 — as 23 categorias da
  classificação `c11255`, a marcação de `grupo` (atividade / demanda /
  agregado) e o recorte de 12 indicadores do **núcleo** pedido pela Squad.
  Os nomes vêm dos metadados da API, não hardcoded; renomeação na origem se
  propaga sozinha.
- `src/inflatrack/ingest_pib.py`: CLI de ingestão ELT, um `json.gz` por ano em
  `data/raw/pib_raw/`, Parquet em `data/parquet/pib/`.
- `scripts/setup_duckdb_pib.sql` + `src/inflatrack/load_pib.py`: tabelas
  `pib_setor` / `pib_valor` e três views (`vw_pib_setor_trimestral`,
  `vw_pib_nucleo`, `vw_features_pib_trimestral`), com UPSERT idempotente.
- `scripts/init_db.py` passou a aplicar **todos** os `setup_duckdb*.sql`, não
  só o das commodities.
- Receitas `just pib-ingest`, `just pib-load` e `just pib`.
- Docs: `docs/fontes/pib.md` e `docs/adr/0002-duckdb-unico.md`, mais entradas
  na nav do MkDocs e nas tabelas de fontes e estrutura do README.
- Em pedidos seguintes da Squad na mesma sessão: linha da nova fonte na tabela
  de `docs/arquitetura/fonteDados.md` (ao lado de SIDRA e Alpha Vantage) e o
  grupo **Fonte Dados** da nav do MkDocs tornado retrátil — bastou remover
  `navigation.sections` das `features` do tema. Essa flag marca o grupo com a
  classe `md-nav__item--section`, que o CSS do Material renderiza como rótulo
  fixo e sem seta; sem ela o item vira `md-nav__item--nested`, com checkbox de
  toggle. `navigation.expand` foi mantida, então os grupos abrem expandidos e
  podem ser recolhidos — verificado no HTML gerado em `site/`.

**Decisão ponderada: um DuckDB ou um por fonte**
Optou-se por **manter o `inflatrack.duckdb` único**, com prefixo de tabela por
fonte. O critério foi o padrão de acesso, não o volume: a pergunta de gestão do
projeto é multifonte ("o comércio encareceu porque o frete subiu?"), e num
arquivo isso é `JOIN`, enquanto entre arquivos exige `ATTACH` em toda sessão e
impede FK entre as metades. O raciocínio completo, com as alternativas e as
quatro regras que tornam a escolha sustentável, está no ADR 0002.

**Armadilha concreta encontrada**
`inflatrack.load_commodities` lê `data/parquet/*.parquet` com glob raso e
pressupõe o esquema `(symbol, data_referencia, preco)`. Um Parquet de PIB solto
nessa pasta quebraria a carga das commodities — daí a subpasta
`data/parquet/pib/`. Também foi preciso guarda explícita em
`pib.trimestre_para_data`: o período da 1846 é `AAAATT` e não `AAAAMM`, e
reaproveitar `ingest.mes_para_data` transformaria o 3º trimestre em março sem
erro nenhum.

**O que foi verificado e como**
- **Conexão real com o SIDRA:** 1 requisição de metadados + 31 de valores (uma
  por ano, 1996–2026), todas HTTP 200, em ~9 s. Gerou 31 `json.gz` (22,5 KB) em
  `data/raw/pib_raw/` e 31 `.parquet` (202 KB) em `data/parquet/pib/`,
  totalizando 2.806 linhas — 2026 traz 46 (2 trimestres × 23), coerente com a
  periodicidade declarada nos metadados (fim em `202602`).
- **Carga no DuckDB:** 23 setores e 2.806 observações. `load_pib` rodado duas
  vezes seguidas manteve 2.806 — idempotência do UPSERT confirmada.
- **Não regrediu as commodities:** `commodity_cotacao` segue com 26.781 linhas
  e `vw_features_daily`/`vw_features_monthly` continuam listadas após a carga.
- Views inspecionadas com dado real: `vw_features_pib_trimestral` no 2T/2026
  devolve PIB de R$ 3,43 tri e as 12 colunas do núcleo; `vw_pib_nucleo` no mesmo
  trimestre mostra consumo das famílias em 61,68% do PIB e agropecuária com
  −18,81% contra o mesmo trimestre do ano anterior.
- `ruff check` e `ruff format --check` limpos nos três módulos novos;
  `mkdocs build --strict` passou.

**O que NÃO foi verificado**
- A hipótese econômica por trás do recorte do **núcleo** (que esses 12
  indicadores, e não outros, são os que mais pressionam o preço na prateleira) é
  uma sugestão da ferramenta a partir da lista da Squad — não foi testada
  estatisticamente contra a série do IPCA.
- Não há teste automatizado: o projeto ainda não tem `tests/`, e `just test`
  segue sem casos para esta fonte.
- A série da 1846 é de **valores correntes**, que misturam variação de preço e
  de quantidade. Para isolar preço seria preciso cruzar com a tabela de volume
  (deflator implícito) — fora do escopo deste pedido.

**Decisões que continuam sendo da Squad**
- O caminho da camada crua ficou em `data/raw/pib_raw/` (e não `data/pib_raw/`)
  para seguir a hierarquia criada no commit `adff981`. O flag `--raw-dir`
  permite mudar; se a Squad preferir a raiz, é trocar o default.
- Se vale trazer também a tabela de índices de volume da 1846 para separar
  preço de quantidade.
- Promover o ADR 0002 de "proposto" a "aceito".

---

### 2026-09-27 — Claude Code (Opus 5) — documentação da fonte Taxa SELIC (BCB/SGS)

**O que a ferramenta fez**
- Iniciou a quebra de `docs/fontes/bcb.md` em dois documentos por indicador,
  criando `docs/fontes/selic.md` na mesma estrutura de `docs/fontes/commodities.md`.
- Escreveu as quatro seções do documento a partir da leitura do código
  (`selic_sgs.py`, `ingest_selic.py`, `scripts/setup_duckdb_macro.sql`): série
  coletada, Fonte de Origem, Conjunto de Dados/Armazenamento, Carga de trabalho
  e Restrições da origem.
- Registrou dois fatos que não estavam documentados: a Selic **não tem camada
  Parquet** (a transformação é em memória entre o raw e o DuckDB), e cada rodada
  faz `UPSERT` do calendário inteiro da janela (~2.460 linhas) para incorporar
  1 dado novo, além de arquivar de novo o `.json.gz` da janela completa.
- Adicionou a página ao `nav` do `mkdocs.yml`.

**O que foi verificado e como**
- Todos os números de schema, formato de data, retentativa, timeout e semântica
  de `observado` foram lidos diretamente dos arquivos-fonte citados.
- A ausência de camada Parquet para a Selic foi confirmada por inspeção de
  `data/parquet/` (só commodities e PIB) e do fluxo de `ingest_selic.py`.

**O que NÃO foi verificado**
- Os tamanhos do raw (~15 KB por arquivo, ~4 MB/ano) são **estimativa**:
  `data/raw/bcb/` não existe nesta máquina, a carga da Selic nunca rodou aqui.
- "Frequência de leitura: alta" descreve o uso pretendido em notebooks de treino;
  não há notebooks no repositório para confirmar.
- `mkdocs build --strict` não foi executado após a edição do `nav`.

**Decisões que continuam sendo da Squad**
- ~~Se `docs/fontes/bcb.md` deve perder a parte da Selic~~ — resolvido na Fase 2
  abaixo: a Squad pediu a remoção do `bcb.md`.
- Se vale particionar o raw do BCB por ano para eliminar a redundância apontada.

### 2026-09-27 (Fase 2) — Claude Code (Opus 5) — documentação do Dólar Comercial e remoção do `bcb.md`

**O que a ferramenta fez**
- Criou `docs/fontes/dolar.md` na mesma estrutura das demais fontes, com as
  quatro seções preenchidas a partir de `dolar_olinda.py` e `ingest_dolar.py`.
- Registrou o que é específico do Olinda/PTAX: múltiplos boletins por dia útil
  (origem da deduplicação por `dataHoraCotacao`), data em `MM-DD-YYYY` entre
  aspas simples no valor do parâmetro, payload embrulhado na chave `value`, e
  carga anterior ao fechamento do câmbio gravando valor provisório.
- Reaproveitou o aviso `!!! abstract "Decisão Arquitetural (ADR)"` do antigo
  `bcb.md` na seção "Séries coletadas" do Dólar, e escreveu um equivalente para
  a Selic (série 11 é efetiva diária, não a meta do Copom — série 432).
- Substituiu a linha única de "Dólar e Selic" por duas linhas na tabela de
  `docs/arquitetura/fonteDados.md`, ajustou o `nav` do `mkdocs.yml` e removeu
  `docs/fontes/bcb.md`.

**O que foi verificado e como**
- `uv run mkdocs build --strict` passou depois da remoção: nenhum link órfão
  para `fontes/bcb.md` restou (conferido com busca no repositório).
- Antes de remover o `bcb.md`, foi conferido que suas seções de fluxo de carga
  já estavam duplicadas em `docs/pipeline/pipelineMacro.md`.
- A afirmação de que a troca SGS→Olinda está em um ADR foi **corrigida**: o
  ADR 0003 só cobre o calendário civil e a coluna `observado`. A página diz
  agora que essa decisão ainda não tem ADR próprio.

**O que NÃO foi verificado**
- Os tamanhos do raw do Dólar são estimativa; `data/raw/bcb/` não existe nesta
  máquina e a carga não foi executada.
- A contagem de boletins por dia útil devolvida pelo `CotacaoDolarPeriodo` não
  foi medida com requisição real; está descrita qualitativamente.

**Decisões que continuam sendo da Squad**
- Se a troca SGS→Olinda merece um ADR próprio ou uma seção no ADR 0003.
- Se vale particionar o raw do BCB por ano para eliminar as janelas repetidas.

### 2026-09-27 (Fase 3) — Claude Code (Opus 5) — generalização das páginas de arquitetura

**O que a ferramenta fez**
- Reescreveu `docs/arquitetura/arquiteturaMedallion.md`, que descrevia apenas o
  IPCA/SIDRA, para cobrir as seis fontes: tabela com o significado de cada
  camada no repositório e tabela com a trilha Raw → Bronze → Silver → Gold de
  cada fonte, com os caminhos e nomes de tabela reais.
- Registrou os três padrões de bronze que o repositório tem hoje: Parquet nas
  fontes analíticas, tabela temporária `carga` no IPCA e transformação apenas em
  memória nas séries do Banco Central.
- Atualizou `docs/arquitetura/visaoGeral.md`: nova seção de fontes com as seis
  origens e seus destinos, stack com os dois bancos (Postgres e DuckDB único) e
  as bibliotecas realmente usadas, e dois requisitos não funcionais que estavam
  implícitos (idempotência da carga e resiliência a falha de origem).

**O que foi verificado e como**
- Caminhos, nomes de tabela e de view foram lidos de `src/inflatrack/*.py` e
  `scripts/setup_duckdb*.sql`; as bibliotecas, de `pyproject.toml` e dos imports.
- `uv run --group docs mkdocs build --strict` passou após cada edição.
- O status "proposto" dos ADRs 0002 e 0003 foi conferido nos próprios arquivos
  antes de citá-los.

**O que NÃO foi verificado**
- Os volumes herdados do texto anterior (~4,7 mi linhas de IPCA, ~2,2 GB de
  carga) não foram remedidos nesta sessão.
- Os requisitos de latência continuam metas de projeto, sem medição.

**Decisões que continuam sendo da Squad**
- Se Dólar e Selic merecem uma view de gold própria no DuckDB (hoje o
  cruzamento é feito no `join` de cada notebook).
- Se o `verificar-carga` deve ganhar checagens equivalentes para as fontes que
  moram no DuckDB.

---

### 2026-09-28 — Claude Code (Opus 5) — atualização da seção de Arquitetura para as fontes novas

**O que a ferramenta fez**
- Reescreveu as quatro páginas de `docs/arquitetura/`: `visaoGeral.md`, `fluxoDados.md`,
  `arquiteturaMedallion.md` e `componentes.md`, que ainda descreviam seis fontes e
  ignoravam Salário Mínimo (DIEESE) e Clima (INMET).
- **Visão Geral:** passou a contar oito conjuntos de dados vindos de seis provedores,
  registrou que o DIEESE é a primeira origem sem API (raspagem de HTML) e acrescentou
  um requisito não funcional sobre acoplamento ao layout da origem.
- **Fluxo de Dados:** redesenhou o diagrama Mermaid com as seis origens e as cinco
  subpastas de raw, acrescentou a seção "Caminho das fontes analíticas" (o padrão
  cliente → ingestor → carregador), completou a tabela de cadência com PIB, PIB da
  China, DIEESE e INMET, e registrou a restrição de escritor único do DuckDB.
- **Medallion:** acrescentou as duas fontes novas à trilha de camadas, documentou o
  passo "texto para tabela" (HTML → DataFrame) na passagem raw → bronze, o reúso da
  coluna `observado` no clima e a primeira dimensão do lado analítico
  (`estacao_meteorologica`).
- **Componentes:** reescrito por **papel** em vez de por fonte, como pedido. Descreve o
  contrato dos três módulos (cliente da origem, ingestor, carregador), a assimetria
  entre migrations no Postgres e esquema declarado e reaplicado no DuckDB, a
  infraestrutura, a orquestração pelo `justfile` e a configuração por `.env`. A
  amarração com o código específico ficou numa tabela "Mapa dos módulos" ao fim.

**Avaliação pedida e recusada**
- A Squad pediu para avaliar se valia fundir `arquiteturaMedallion.md` e
  `componentes.md` num arquivo só. A recomendação foi **não fundir**: as duas páginas
  respondem perguntas diferentes (como o dado progride entre camadas × qual código
  executa cada passagem), e a fusão produziria uma página longa sem público único.
  O acoplamento entre elas foi resolvido com links cruzados.

**O que foi verificado e como**
- Todo caminho, nome de tabela, de view, de receita do `just` e de variável de ambiente
  foi lido do código antes de ser escrito: `src/inflatrack/*.py`,
  `scripts/setup_duckdb*.sql`, `scripts/init_db.py`, `justfile`, `docker-compose.yml`,
  `pyproject.toml` e `tests/`.
- Confirmado no código, e não na documentação anterior, que Dólar e Selic não têm
  `load_*.py`: o próprio `ingest_*.py` carrega. Isso virou uma nota explícita em
  Componentes.
- Confirmado que o DIEESE é parseado com `re` e `html` da biblioteca padrão, sem
  BeautifulSoup — a stack foi corrigida para dizer isso.
- `uv run --group docs mkdocs build --strict` passou, sem alerta novo.

**O que NÃO foi verificado**
- Nenhuma carga foi executada nesta sessão; nada foi conferido contra banco real.
- Os volumes herdados (~4,7 mi linhas de IPCA, ~2,2 GB) não foram remedidos.
- **Divergência encontrada e não corrigida:** `docs/pipeline/pipelineClima.md` afirma que
  a bronze do clima é Parquet particionado em `data/parquet/clima/ano=YYYY/mes=MM/`,
  mas `src/inflatrack/ingest_clima.py` grava dois arquivos planos
  (`estacoes.parquet` e `clima_diario.parquet`). As páginas de arquitetura seguem o
  código; a página de pipeline continua divergente.

**Decisões que continuam sendo da Squad**
- Resolver a divergência acima: ou o ingestor passa a particionar, ou a página de
  pipeline é corrigida.
- Se Salário Mínimo e Clima merecem views de gold próprias no DuckDB — hoje ambas
  estão marcadas como planejadas na trilha do Medallion.
- Se `just verificar-carga` deve ganhar checagens para as fontes que moram no DuckDB
  (pergunta que já vinha aberta da sessão anterior e segue aberta).

---

### 2026-09-28 — Claude Code (Opus 5) — discussão: migrar o IPCA para o DuckDB

Sessão de **análise, sem alteração de código ou de esquema**. A Squad perguntou se
mover o IPCA para o DuckDB quebraria o fluxo atual.

**O que a ferramenta fez**
- Reconstruiu o quadro a partir do código, e não da documentação: `migrations/0001`,
  `migrations/0002`, `migrations/0003`, `src/inflatrack/ingest.py`,
  `scripts/setup_duckdb*.sql`, `justfile` e os dois ADRs existentes. Registrou que a
  "discussão anterior" citada pela Squad **não está no repositório** (nem em ADR, nem em
  commit, nem neste arquivo).
- Mediu, com DuckDB e 6,4 mi de linhas sintéticas no formato de `observacao`:
  pergunta 1 (subitem+praça+variável, 24 meses) em **14 ms**, pergunta 3 (série inteira
  agregada) em **20 ms**, tabela em Parquet comprimido em **39,4 MB**, e confirmou que
  `ON CONFLICT DO NOTHING` funciona com o `UNIQUE` de 6 colunas que a carga usa hoje.
  Conclusão: desempenho não é o obstáculo e a semântica insert-only sobrevive.
- Confirmou que o DuckDB suporta FK dentro do arquivo (já em uso em
  `pib_valor → pib_setor`) e que a extensão `postgres` instala e carrega, então `ATTACH`
  de Postgres é possível.
- Identificou o obstáculo real: as **três FKs do transacional** apontando para a
  referência do IPCA (`lojista.codigo_localidade`, `lojista.codigo_grupo_ipca`,
  `produto.codigo_subitem_ipca`). FK entre engines não existe, e o comentário da própria
  migration diz que sem essa garantia "o painel calcula reajuste sobre a categoria
  errada e nada acusa o erro".
- Levantou os efeitos colaterais: pergunta 5 e pergunta 1 virariam cross-engine,
  `just verificar-carga` precisaria de reescrita, e a carga mais longa do projeto
  (`just seed`) passaria a bloquear as outras pela regra de escritor único do ADR 0002.
- Depois de a Squad apontar que o IPCA é o **alvo** do modelo preditivo, revisou o peso
  do argumento: todas as outras sete fontes estão documentadas como variáveis
  explicativas, todas as views de feature estão no DuckDB e o alvo está no Postgres —
  hoje não existe consulta única que monte a matriz de treino. Isso reforça mover o
  **fato**, não as dimensões, já que o treino consome as colunas de `observacao` e não
  os nomes de `classificacao_versao`.
- Levantou duas armadilhas de gold que a migração expõe: (a) sendo insert-only, uma
  revisão do IBGE deixa mais de uma linha por chave, e um `SELECT` de treino ingênuo
  duplica o mês revisado sem erro — precisa desempatar por `ingerido_em`; (b)
  granularidades diferentes (diária, mensal, trimestral, anual) exigem espinha mensal e
  defasagem, porque o IPCA do mês M só é publicado entre os dias 9 e 12 de M+1 e usar
  feature do próprio mês M vaza futuro. A variável 2265 (acumulado 12 meses) é função do
  alvo e não pode entrar como feature.

**Recomendação registrada**
- Mover só `observacao` para o DuckDB; dimensões ficam no Postgres e são replicadas
  read-only para o DuckDB, preservando FK real nos dois lados. Entregável que fecha a
  história: uma view `vw_treino_ipca_mensal`.

**O que foi verificado e como**
- Os números acima vieram de execução real de DuckDB nesta sessão, com dado
  **sintético** no formato do `observacao`.
- As FKs, restrições e comentários citados foram lidos das migrations, não da
  documentação.

**O que NÃO foi verificado**
- **O benchmark não usou dado real do IPCA.** A cardinalidade sintética aproxima a real
  (460 subitens, 17 localidades, 5 fontes, 560 meses, 4 variáveis), mas não a reproduz;
  os tempos devem ser refeitos sobre a série carregada antes de entrarem num ADR como
  medição.
- Nada foi medido no Postgres para comparação — a Medição do ADR 0001 continua pendente.
- Nenhuma linha de código, esquema ou migration foi alterada.

**Decisões que continuam sendo da Squad**
- Escolher entre mover só o fato, mover o IPCA inteiro, ou não mover antes de resolver a
  Medição do ADR 0001.
- Escrever o ADR 0004, que revisita o ADR 0002 (escopado explicitamente a "só a camada
  analítica") e decide o destino da Medição pendente do ADR 0001, que compara CRUD ×
  insert-only dentro do Postgres e perde o sentido como está escrita se o engine mudar.

---

### 2026-09-28 — Claude Code (Opus 5) — arquitetura da E3: dbt, Dagster, MLflow e Streamlit

**O que a ferramenta fez**
- Leu o checklist de aceite da E3 (`projeto-e3.md`) e da E4 e confrontou o plano da
  Squad com ele. Constatou que "medallion" **não aparece** na documentação da
  disciplina: o exigido é "transformações versionadas em ferramenta declarativa,
  organizadas em camadas". Medallion é meio, não requisito.
- Acessou `https://gov-hub.io/govhub/documentacao/arquitetura/componentes/` a pedido da
  Squad e extraiu o gabarito da página: `## Componente` → `**Papel**:` → tabela
  `Aspecto | Detalhe` → `**Responsabilidades**:`, com subseção extra do tipo
  "Quando usar X vs Y" nos casos ambíguos.
- Reescreveu `docs/arquitetura/componentes.md` nesse gabarito, com 14 componentes na
  ordem em que o dado os atravessa, cada um com linha `Status` distinguindo "Em uso" de
  "Planejado", e uma subseção "Quando usar DuckDB vs PostgreSQL".
- Reescreveu `docs/arquitetura/arquiteturaMedallion.md` para as quatro camadas do plano
  aprovado (Raw `.json.gz` → Bronze Parquet → Silver `dbt-duckdb` → Gold em tabelas do
  DuckDB), com o PostgreSQL explicitamente **em paralelo** ao medallion, e acrescentou a
  seção "Gold: o que a camada entrega" com o grão de cada tabela.
- Reescreveu `docs/arquitetura/fluxoDados.md`: diagrama por camada em vez de por fonte,
  percurso em seis etapas, e coluna de partição na tabela de cadência.
- Atualizou a stack e os requisitos não funcionais de `docs/arquitetura/visaoGeral.md`,
  trocou a coluna "Destino" da tabela de fontes por "Papel no modelo" (alvo × feature) e
  registrou em nota que o ADR da E3 ainda não existe.

**Medições feitas nesta sessão**
- `EXPLAIN ANALYZE` funciona no DuckDB, mas `EXPLAIN (ANALYZE, BUFFERS)` levanta
  `NotImplementedException`. Como o checklist da E3 pede essa sintaxe, isso passou a ser
  um motivo registrado para manter carga real no PostgreSQL.

**Recomendações que a Squad ouviu e decidiu NÃO seguir**
- A ferramenta recomendou **cortar ou adiar o MLflow**, por adicionar um terceiro engine
  de armazenamento sem que E3 ou E4 peçam rastreamento de experimento, sugerindo no
  lugar uma tabela `ml_experimento` no próprio DuckDB.
- A Squad decidiu manter o MLflow e o plano como está, com a justificativa explícita de
  que **o erro faz parte do processo de aprendizado**. A documentação foi escrita
  conforme a decisão da Squad, não conforme a recomendação.

**O que foi verificado e como**
- `uv run --group docs mkdocs build --strict` termina com código 0.
- Componentes marcados "Em uso" foram conferidos no repositório; os marcados "Planejado"
  (dbt, Dagster, MLflow, Streamlit, notebooks) **não existem em código** — a página os
  descreve como decisão registrada, e o campo `Status` diz isso em cada ficha.

**O que NÃO foi verificado**
- Nenhuma linha de dbt, Dagster, MLflow ou Streamlit foi escrita ou executada. Os
  campos de ficha técnica dessas peças (schemas, partições, backend) são intenção de
  projeto, não configuração conferida.
- A estrutura da página do GovHub foi lida por resumo automático do conteúdo publicado,
  não pelo código-fonte do repositório deles.

**Decisões que continuam sendo da Squad**
- Escrever o ADR da E3, comparando dbt × SQLMesh, Dagster × Airflow e ambos com a opção
  nula (`cron` chamando SQL), que o enunciado manda levar a sério antes de descartar.
- Decidir o destino da regra 2 do ADR 0002 (um `setup_duckdb_<fonte>.sql` por fonte), que
  a adoção do dbt torna obsoleta.
- Os quatro itens do checklist da E3 sobre os quais o plano ainda é silencioso:
  granularidade declarada do fato, teste de distribuição, freshness com SLA e a consulta
  otimizada com plano de execução antes e depois.

### 2026-10-11 — Claude Code (Opus 5.5) — Dagster como orquestrador

**Pedido:** "Coloque o dagster como o orquestrador desse repositório."

**O que a ferramenta fez**
- Seguiu o contrato já escrito em `docs/pipeline/orquestracao.md` (status "planejado") e
  criou `orchestration/`: um asset por etapa de ingestão/carga, chamando o mesmo `main(argv)`
  dos módulos de `src/inflatrack/` — nenhuma lógica de negócio mudou de lugar.
- Partição mensal só no IPCA/INPC; o asset `ipca` escolhe o agregado (2938, 1419, 7060)
  pelo mês, e um backfill vira uma execução única quebrada por agregado.
- Pool `duckdb_writer` com limite 1 em `.dagster/dagster.yaml`, retry 3× com backoff
  exponencial (exceto commodities, por causa da cota de 25 req./dia), jobs e agendamentos
  por grupo — todos nascem desligados.
- Receitas `just orquestrador` e `just materializar <job>`; `dagster` como dependência,
  `dagster-webserver` no grupo `dev`.

**O que foi verificado e como**
- `dagster definitions validate`, `pytest` (22 testes, 3 novos) e `mkdocs build --strict`.
- `pib_china_job` executado de ponta a ponta: o Banco Mundial deu timeout duas vezes e o
  retry recuperou na terceira tentativa.
- `macro_job`: o log mostra `selic` bloqueado pelo pool `duckdb_writer` até `dolar` terminar.
- `dagster dev` subiu e respondeu em `/server_info`.

**O que NÃO foi verificado**
- Os jobs do SIDRA (exigem Postgres no ar), commodities (gastariam cota), PIB, DIEESE e
  clima não foram executados pelo Dagster nesta sessão.
- Nenhum agendamento foi ligado nem observado disparando.

**Decisões que continuam sendo da Squad**
- Ligar os agendamentos e ajustar as cadências.
- Integração `dagster-dbt` e asset de publicação, quando o projeto dbt existir.

### 2026-10-11 — Claude Code (Opus 5.5) — `just` sem `sh` no Windows

**Pedido:** `just orquestrador` falhou no PowerShell com "could not find the shell `sh`".

**Diagnóstico:** no Windows o `just` roda toda receita em `sh` por padrão; o teste anterior
passou porque a ferramenta usa Git Bash, não o PowerShell de quem desenvolve. Todas as
receitas do `justfile` estavam quebradas nesse ambiente, não só a do Dagster.

**O que a ferramenta fez**
- `set windows-shell` para PowerShell (Linux/macOS seguem em `sh`).
- Tirou a sintaxe exclusiva de `sh`: `${VAR:-padrão}` virou `env()` do próprio `just`;
  `-f /dev/stdin < arquivo` em `verificar-carga` virou `docker compose cp` + `psql -f`.
- `DAGSTER_HOME` passou a ser `export` do `justfile`, valendo em qualquer shell.

**O que foi verificado e como**
- No PowerShell, com o Git removido do PATH (`sh` ausente), `just orquestrador` subiu a
  interface e `/server_info` respondeu.
- `just --dry-run` de `psql` e `verificar-carga` expande os comandos esperados.

**O que NÃO foi verificado**
- `just psql` e `just verificar-carga` não foram executados (Postgres não estava no ar).

### 2026-10-11 — Claude Code (Opus 5.5) — lacunas da extração, commodities e testes do Dagster

**Pedidos:** (1) listar o que falta no pipeline inicial de extração, sem escrever código;
(2) opinião sobre manter `json.gz` e Parquet dos mesmos dados; (3) corrigir a carga das
commodities que não criava as próprias tabelas; (4) testar o projeto com o Dagster em busca
de falhas, com autorização para rodar os comandos.

**O que a ferramenta fez**
- Levantamento: medições diárias do INMET nunca são baixadas (`clima_diario` vazio); a
  carga das commodities dependia de `init_db.py` manual; o IPCA não chega à camada
  analítica; faltam job de carga inicial, asset checks e freshness.
- Opinião registrada: manter Raw e Parquet; a redundância real são as tabelas dos
  `load_*`, que viram cópia do Parquet quando o dbt existir. A decisão ficou com a Squad.
- `load_commodities` passou a aplicar `scripts/setup_duckdb.sql`, como as outras cargas;
  2 testes novos (banco vazio e idempotência). Corrigiu na doc uma consulta para a view
  `vw_commodities_features`, que não existe mais.
- Testes do Dagster contra APIs e bancos reais: backfill do IPCA cruzando a troca de
  agregado (1419 → 7060), INPC, número-índice, macro, PIB, PIB da China, DIEESE, clima,
  dois jobs simultâneos no DuckDB, avaliação dos agendamentos e falha com Postgres parado.

**Falhas encontradas (não corrigidas nesta sessão)**
- Mês ainda não publicado: o SIDRA responde 200 com lista vazia, `ingest.py` sai com 0 e
  grava um Raw vazio; o Dagster marca a partição como materializada e o agendamento pula
  os dias seguintes — o mês nunca é carregado sozinho.
- `ingest_pib` tem `--ate 2026` fixo e o asset usa o padrão: a partir de 2027 não baixa o ano novo.
- `psycopg.connect` sem `connect_timeout`: com o Postgres fora, cada tentativa leva ~4 min
  no Windows; com 3 retries, ~20 min até a falha aparecer.
- O backoff real é 30 s, 90 s, 210 s, e não 30/60/120 como a documentação diz.

**Efeito colateral corrigido**
- Carregar set/2026 de INPC e número-índice abriu um buraco em ago/2026, apontado por
  `just verificar-carga`; o backfill de ago/2026 pelo Dagster fechou o buraco.

**O que NÃO foi verificado**
- Ingestão das commodities (gastaria 9 das 25 requisições diárias).
- Nenhum agendamento foi ligado; a lógica foi avaliada com `build_schedule_context`.

### 2026-10-11 — Claude Code (Opus 5.5) — correção: timeout do Postgres e ano fixo do PIB

**Pedido:** corrigir duas das falhas achadas nos testes do Dagster.

**O que a ferramenta fez**
- `ingest.py`: `connect_timeout=5` no `psycopg.connect` (constante `TIMEOUT_CONEXAO_S`).
- `ingest_pib.py`: `--ate` passou de `2026` fixo para `date.today().year`; a receita
  `pib-ingest` do `justfile` também (`ate=datetime("%Y")`).
- Testes escritos antes da correção, vistos falhando pelo motivo certo
  (`tests/test_ingest_conexao.py`). O do PIB simula 2027, porque hoje o valor fixo coincide
  com o ano corrente e o teste passaria sem a correção.

**O que foi verificado e como**
- Postgres parado: o ingestor desiste em 11 s (antes, 4min20s). Pelo Dagster, as 4
  tentativas falham em ~10 s cada e a execução termina em `RUN_FAILURE` em 6min29s (antes, ~20 min).
- Postgres de volta: o mesmo asset roda com sucesso, sem duplicar linhas.
- PIB pelo Dagster: mesmas 2.806 observações. Um ano sem dados (2027) na API real é
  ignorado, sem gravar arquivo, com código de saída 0.
- `pytest`: 26 testes passam.

**Pendente, por decisão de quem pediu**
- Mês não publicado pelo SIDRA tratado como sucesso (falha 1) e backoff errado na doc (falha 4).

### 2026-10-11 — Claude Code (Opus 5.5) — plano de preparação da Bronze por base

**Pedido:** separar as tarefas por base de dados, com a decisão da Squad de remover a camada
Raw e gravar direto em Parquet (Bronze) com tratamento leve; detalhar o que falta em cada
base para a próxima fase, num arquivo `.md`.

**O que a ferramenta fez**
- Criou `docs/pipeline/preparacao_bronze.md` (no menu, em Pipeline de Dados): o padrão
  comum que define "pronto" (o que é tratamento leve, contrato do arquivo, metadados,
  testes), um quadro do estado atual das 8 bases, as atividades e decisões de cada uma,
  as atividades comuns, os riscos de remover o Raw e uma ordem sugerida.
- O levantamento saiu do código e das execuções reais pelo Dagster desta sessão.

**Posição registrada**
- Antes, a ferramenta tinha recomendado manter o Raw. A Squad decidiu removê-lo; o plano
  segue a decisão e lista na seção 5 o que se perde e como reduzir.

**O que foi verificado e como**
- Cada afirmação sobre o código foi conferida por leitura; uma suposição errada (de onde
  vem `multiplo_necessario_nominal`) foi corrigida antes de publicar: é calculado em
  `dieese.py:123`.
- `mkdocs build --strict` passa e as âncoras da página batem com os links.

**O que NÃO foi verificado**
- API de medições do INMET: duas tentativas em 2026-10-11 terminaram com o servidor
  fechando a conexão (o endpoint de estações também falhou na segunda). Não se sabe se exige
  token nem qual é o formato real; o plano marca isso como primeira tarefa do Clima.

### 2026-10-11 — Claude Code (Opus 5.5) — revisão do plano da Bronze contra o padrão e contra toda a documentação

**Pedidos:** (1) recriar o plano, que tinha sumido do disco depois do commit `993a2f3`;
(2) revisar o plano para o padrão Parquet → DuckDB, com dbt-duckdb no tratamento, Dagster na
orquestração e tudo separado por base; (3) ler toda a documentação e completar o plano.

**O que a ferramenta fez**
- Recriou `docs/pipeline/preparacao_bronze.md`.
- Revisão 1: carga para `bronze.<base>_*` dentro da fase, bloco "Vai para o dbt" por base,
  um id único por base em todos os artefatos (aponta o `macro` que junta Dólar e Selic).
- Revisão 2: três subagentes leram em paralelo as orientações da disciplina, a arquitetura
  e as páginas de fontes/dicionários. A ferramenta conferiu no texto original e no código os
  achados antes de usá-los. Entrou no plano: encaixe nas Entregas (E2 em 13/10, E3 em 03/11),
  dois modos de carga (o IPCA é *insert-only* pelo ADR 0001), `valor_bruto`, testes dbt
  mínimos por base (incluindo distribuição), SLA de freshness por base, medições para os
  ADRs, política de dado atrasado, Postgres/CDC como obrigatórios, lacunas das consultas.

**Erros do próprio plano corrigidos com a verificação**
- Volume do IPCA: ~31 mil linhas/mês, não 21 mil (esse era o número após o descarte).
- Marcadores de ausente do SIDRA: quatro (`...`, `..`, `-`, `X`), não dois.
- PIB da China: o ingestor pivota os indicadores — há regra a levar ao dbt.
- `lastupdated` do Banco Mundial tinha sido afirmado sem verificação; virou item a conferir.
- Afirmação de um subagente descartada: o CLAUDE.md não está vazio.

**Bug encontrado**
- `inmet.py` transforma 0 °C em nulo pela cadeia de `or` (testado: `TEM_MIN = 0.0` → `None`).
  Registrado no plano, não corrigido.

**Alerta registrado**
- A E2 (13/10/2026) cobra CDC a partir do OLTP, tabela Iceberg/Delta, ADR do mecanismo de
  ingestão e diário de bordo, e nada disso existe no repositório. O plano não cabe no prazo.

### 2026-10-11 — Claude Code (Opus 5.5) — E2 no plano e divisão de tarefas por pessoa

**Pedidos:** (1) ler o enunciado da E2 no site da disciplina e completar o plano;
(2) dividir as atividades por base, uma pessoa por base, com carga parecida;
(3) conferir se o plano cobre toda a E2.

**O que a ferramenta fez**
- Leu `unb-bd2.github.io/PlanoEnsino/projeto/e2/` (idêntico à cópia local) e trocou a seção 5
  do plano por um roteiro por item do checklist. Conferiu no Postgres do projeto que os
  plugins `test_decoding`/`pgoutput` existem e que falta `wal_level=logical`.
- Criou `docs/pipeline/divisao_tarefas.md`: 8 pacotes (um por base), pontos de esforço
  relativo, tarefas comuns dadas às bases leves (todos entre 11 e 13 pontos), corte E2/E3,
  pares de revisão e dependências. Os pontos são estimativa da ferramenta, não medição.
- Na conferência da E2 contra o checklist e os critérios de avaliação (`avaliacao.md`),
  apontou lacunas: reprodutibilidade (30% da nota) só prevista para a E3, lote do IPCA fora
  do formato aberto, política de dado atrasado só para 2 bases, serialização do fluxo de CDC.

**Observação**
- O plano foi reformatado por um formatador do editor (provavelmente Prettier): as caixas
  `!!!` ficaram vazias e 40 listas aninhadas foram achatadas na página renderizada. A
  ferramenta apontou e não desfez, porque a mudança veio de quem edita.

### 2026-10-11 — Claude Code (Opus 5.5) — Delta, fonte que some e tabela de respostas na Bronze

**Pedidos:** (1) o Parquet já não faz o papel do Delta?; (2) Parquet + Delta basta se a fonte
sumir para sempre?; (3) melhor jeito de guardar o valor bruto; (4) atualizar plano e divisão
de tarefas nessa linha.

**O que a ferramenta fez**
- Demonstrou a diferença Parquet × Delta com o Parquet real do PIB da China, numa pasta
  temporária e com `deltalake` só para a demonstração: duas versões, `_delta_log/`, leitura da
  versão anterior a uma "revisão" e leitura pelo DuckDB com `delta_scan`. Nada foi instalado no
  projeto.
- Respondeu (sem código) que Parquet + Delta basta se a Bronze guardar tudo o que a fonte
  devolveu, com os metadados, e se houver cópia fora da máquina (`data/` está no `.gitignore`).
- Recomendou, e a Squad aceitou: uma tabela de respostas por base (corpo inteiro, hash para não
  repetir respostas iguais, só acrescenta, sem `VACUUM`) ao lado da tabela extraída;
  `valor_bruto` só no IPCA e no PIB.
- Atualizou `preparacao_bronze.md` (decisões, seção 2.2 nova, carga, medições, cada base,
  ADR 0005 com tabela de alternativas, importação de todo o Raw, cópia de segurança, seção 7)
  e `divisao_tarefas.md` (regras comuns, helper do P4, IPCA, ADR 0005 e HTML do P7).
- As duas caixas `!!!` quebradas pelo formatador do editor viraram citações (`>`), que o
  formatador não quebra. As listas aninhadas achatadas no resto do plano continuam como estavam.

**O que NÃO foi verificado**
- O tamanho da tabela de respostas com zstd em relação ao `.json.gz` é expectativa; o plano
  deixa a medição como tarefa (2.6).

### 2026-10-13 — Claude Code (Opus 5.5) — Helper da Bronze, E2 das commodities e do PIB e tarefas comuns dessas fontes

**Pedidos:** (1) executar as tarefas gerais e as da E2 das fontes commodities e PIB do plano
(`tasks_entrega_2.md`), com documentação curta; (2) fazer as tarefas comuns e de integração
(seção 4) referentes a essas duas fontes.

**O que a ferramenta fez**
- Escreveu o helper comum `src/inflatrack/bronze.py` (tabela de respostas, modos "só
  acrescenta" e "substitui partição" no Delta e no DuckDB) e fez o IPCA usá-lo para a
  tabela de respostas.
- Escreveu `bronze_pib.py` e ligou-o ao `ingest_pib.py`: `pib_resposta` e `pib_valor`, com
  importação do Raw e checagens. Ano passado vazio agora falha.
- Reescreveu `ingest_commodities.py`: erros e cota esgotada viram falha, Bronze em
  `commodities_resposta` e `commodities_cotacao`, importação do Raw e checagens. A chave da
  API não vai para `_requisicao`. Simplificou o asset do Dagster.
- Escreveu 26 testes (`test_bronze.py`, `test_pib.py`, `test_commodities.py`) com recortes
  de respostas reais, as receitas `bronze-pib*` e `bronze-commodities*`, as evidências
  `docs/evidencias/e2/pib.md` e `commodities.md` e as seções "Bronze em Delta" dos dicionários.
- Seção 4: separou os assets do PIB e das commodities em módulos próprios, com carregamento
  automático em `definitions.py`; mediu snappy × zstd × gzip; criou `just e2`, `.env.example`
  e a seção "Como reproduzir a E2" do README; escreveu `docs/evidencias/e2/index.md`, que junta
  as evidências e traz o modelo da página e as convenções conferidas; testou o grafo único
  do Dagster. O ingestor das commodities passou a parar antes de pedir qualquer coisa quando
  falta a chave.

**O que foi verificado e como**
- Execuções reais contra o SIDRA e a Alpha Vantage: importação, duas ingestões e checagem
  de cada fonte. A segunda ingestão não gravou nada nas duas fontes (mesma versão do Delta).
- O volume de referência do plano (26.781 cotações com preço) bateu exatamente.
- `pib_job` executado pelo Dagster com sucesso; `load_pib` e `load_commodities` continuam
  funcionando sobre o Parquet antigo.
- `just test` e `just e2` numa cópia limpa dos arquivos do repositório (sem `data/` e sem
  `.venv`): 84 testes passam, o PIB carrega do zero, e sem chave as commodities param sem fazer
  requisição. Esse teste revelou as 9 requisições inúteis sem chave, depois corrigidas.
- `pytest`: 84 testes passam. `ruff` limpo nos arquivos alterados. `mkdocs build --strict` passa.

**O que NÃO foi verificado**
- O `commodities_job` pelo Dagster e `just e2` com a chave na cópia limpa, para não passar da
  cota de 25 requisições do dia.
- O teste a partir de um `git clone` feito por outra pessoa (o da ferramenta não conta).
- O hash ao longo de uma semana: medido só num dia.
- Uma resposta real de cota esgotada: o teste usa o formato documentado.
- Uma revisão real do IBGE ou da Alpha Vantage; só a simulada nos testes.

**Decisões que continuam sendo da Squad**
- A janela relida do PIB ficou sendo a série inteira, e não os dois últimos anos do plano.
- O freshness de D+2 para energia: o atraso medido do WTI foi de 7 dias.
- Não foram feitos: o ADR 0004 (depende do CDC), o esqueleto do dbt e as tarefas da E3.
- O diário de bordo das Semanas 7 a 10 não foi escrito pela ferramenta.

### 2026-10-14 — Claude Code (Sonnet 5.5) — Correção do build do MkDocs e retirada do plano de tarefas do site

**O que a ferramenta fez**
- Leu o log de falha do build (`mkdocs build --strict`) e localizou a causa: dois links quebrados em `docs/evidencias/e2/pib_china.md` (um para `tasks_entrega_2.md`, que está fora de `docs/`, e uma âncora que não existe na página).
- A pedido, levantou onde `tasks_entrega_2.md` entra no site (a página `docs/pipeline/preparacao_bronze.md`, que o incluía por snippet, e a entrada no `nav`) e quais páginas apontavam para ela.
- Apagou `docs/pipeline/preparacao_bronze.md`, tirou a entrada do `mkdocs.yml` e trocou os links por texto ("das tasks que o grupo separou") em `ipca.md`, `clima.md`, `salario_minimo.md`, `pib_china.md` e `index.md` de `docs/evidencias/e2/`.

**O que foi verificado e como**
- Busca por todas as referências a `preparacao_bronze` e `tasks_entrega_2` antes de editar, e `git status` depois.

**O que NÃO foi verificado**
- `mkdocs build --strict` não foi executado depois das mudanças.
- A âncora `#importacao-do-raw-antigo` em `pib_china.md` ainda aponta para uma seção que não existe; a Squad ainda não decidiu entre mudar o link ou renomear o título.
- O docstring de `src/inflatrack/bronze.py` ainda cita `docs/pipeline/preparacao_bronze.md`.

**Decisões que continuam sendo da Squad**
- O que fazer com a âncora quebrada em `pib_china.md` e com o docstring de `bronze.py`.

### 2026-10-14 — Claude Code (Sonnet 5.5) — Consultas de diagnóstico: dbt Semantic Layer e aceite da E2

**O que a ferramenta fez**
- Verificou se o repositório usa o dbt Semantic Layer: não há projeto dbt, `semantic_models` nem MetricFlow; o dbt só existe como plano da E3 na documentação.
- Leu a página da E2 da professora e comparou o checklist de aceite com o repositório (código, `docker-compose.yml`, `justfile`, ADRs, evidências e tags do Git).
- Detalhou o que falta na ingestão em lote por fonte. Nenhum arquivo do projeto foi alterado, só este registro.

**O que foi verificado e como**
- Busca por arquivos e termos de dbt, CDC e Delta; leitura das tabelas de situação em `docs/evidencias/e2/`; `git tag -l`.

**O que NÃO foi verificado**
- O conteúdo da página da E2 veio de um resumo gerado pelo `WebFetch`, não da transcrição literal.
- Nenhuma ingestão foi executada; a situação de cada fonte vem da documentação, não de uma reexecução.

**Decisões que continuam sendo da Squad**
- Por onde começar: ADR 0004, CDC ou as evidências restantes.

### 2026-10-29 — Claude Code (Sonnet 5.5) — Metabase para visualizar o DuckDB e o Postgres

**O que a ferramenta fez**
- Acrescentou ao `docker-compose.yml` os serviços `metabase` (imagem `ghcr.io/motherduckdb/metabase-duckdb`, Debian, com o driver comunitário de DuckDB) e `metabase-db` (Postgres só para os metadados do Metabase), ambos no profile `bi`. A pasta `data/duckdb` é montada somente leitura por causa do escritor único do DuckDB.
- Acrescentou `METABASE_PORT` e `METABASE_DB_PASSWORD` ao `.env.example`. O arquivo estava deletado na árvore de trabalho; a ferramenta o recriou por engano só com as linhas novas, percebeu e restaurou o conteúdo de `HEAD`.
- Orientou o preenchimento do formulário de conexão do Metabase (host `db` para o Postgres, `/duckdb/inflatrack.duckdb` para o DuckDB).

**O que foi verificado e como**
- `docker compose --profile bi config -q` valida a sintaxe do compose.
- O uso da imagem Debian e o caminho do `.jar` vieram de uma leitura do README do driver via `WebFetch` (resumo gerado, não transcrição).

**O que NÃO foi verificado**
- Os contêineres não foram subidos: não se sabe se o driver abre o arquivo DuckDB em modo somente leitura, nem se o Metabase enxerga as tabelas.
- A tag `:latest` não está fixada; compatibilidade entre versões do Metabase e do driver não foi conferida.

**Decisões que continuam sendo da Squad**
- Fixar a versão da imagem e decidir se o Metabase entra na documentação de arquitetura e na E3 (camada de consumo).

### 2026-10-29 — Claude Code (Opus 5.5) — diagnóstico e desenho da Silver do PIB e das commodities

**O que a ferramenta fez**
- Leu o `PLANO.md` inteiro e levantou o que existe de Silver no repositório: nada (sem dbt, sem schema `silver`). Achou também que o PIB está no Delta mas não em `bronze.pib_valor` no DuckDB, o que é pré-requisito da Silver.
- Criou `CHECKLIST_IMPLEMENTACAO_E3.md` com as tarefas da Seção 5.3 do plano.
- Pesquisou na web como economistas alinham dado trimestral a modelo mensal: *ragged edge*, defasagem de divulgação, MIDAS e *bridge equations*, desagregação temporal, e viés de revisão (Croushore e Stark; Garcia, Medeiros e Vasconcelos, 2017). Apresentou as opções ao integrante.
- Explicou o papel de Silver (views por fonte) e Gold (`JOIN` por mês e localidade, defasagens para o modelo).

**Decisões tomadas pelo integrante**
- PIB mensal: valor do trimestre de referência para o painel e opção B (último trimestre divulgado e dois anteriores) para o modelo.
- Revisões do IBGE: usar a versão mais recente por `_ingerido_em`, **sem ADR**.
- A base do dbt fica com o Pedro; commodities na Silver em formato longo, em view.

**O que foi verificado e como**
- Consultas ao DuckDB e ao Delta: contagens, esquemas e o fato de as 2.806 linhas do PIB virem de uma única coleta (28/10/2026), o que torna o *vintage* inviável hoje.

**O que NÃO foi verificado**
- As fontes da pesquisa foram lidas por resumo do `WebSearch`, não na íntegra. A regra "PIB disponível 3 meses após o fim do trimestre" é uma aproximação, não o calendário oficial do IBGE.
- Nenhum código de Silver foi escrito ainda.

### 2026-10-30 — Claude Code (Opus 5.5) — revisão do PLAN_E3_E4, conflito de merge, base do dbt e Silver do PIB e das commodities

**O que a ferramenta fez**
- Comparou o `PLAN_E3_E4.md` (versão do Pedro) com o `CHECKLIST_IMPLEMENTACAO_E3.md` e corrigiu o plano onde o código contradizia: os loaders de PIB e commodities não tinham `DROP TABLE`, o problema era lerem Parquets legados.
- Auditou a entrega do Pedro rodando os testes numa cópia limpa do commit `4b6d0ef` (128 passam). Faltavam os arquivos de projeto do dbt, que o integrante assumiu.
- Resolveu o conflito do `git stash pop` em `load_commodities.py` e no teste, removendo a carga legada por decisão do integrante.
- Reescreveu `load_commodities.py` e `load_pib.py` para ler só do Delta e espelhar em `bronze.*` com `common.bronze.carregar_duckdb`. Aposentou `setup_duckdb.sql`, `setup_duckdb_commodities.sql` e `setup_duckdb_pib.sql`, e criou `tests/integration/test_load_pib.py`.
- Criou a base do dbt (`dbt_project.yml`, `profiles.yml`, macro de schema, `.gitignore`, `just dbt`), os seeds de setores do PIB e de commodities, `gold.dim_calendario`, `stg_pib__valor`, `int_pib__mensal`, `stg_commodities__cotacao`, `int_commodities__mensal` e 7 testes singulares.

**Decisões tomadas pelo integrante**
- A branch parte da do Pedro; a carga legada de commodities sai.
- O integrante assume só a parte do dbt que bloqueia os colegas, não as fontes de Dólar e Selic.
- Nenhum arquivo apagado pode fazer a Bronze se perder.

**O que foi verificado e como**
- `pytest` (138 passam), `ruff check` e `ruff format --check` limpos, e `dbt build` com 54/54 OK.
- Cargas reais nos dois loaders, rodadas duas vezes cada, sem duplicar. Antes, foi feito backup do `.duckdb`.
- A Silver foi comparada com as views legadas (nenhuma divergência no PIB; a média mensal do WTI bate 100%) e com fatos conhecidos (WTI negativo em abr/2020, divulgação do 2T/2026 em setembro).

**Erros encontrados e corrigidos na sessão**
- O `xfail` do teste do stash ("Delta falha no Windows") estava errado e foi removido.
- A unidade do COTTON no código (`USD/metric ton`) divergia da API (`cents per pound`) e foi corrigida.
- A própria ferramenta rodou sem querer um `git stash` no meio de um comando; ele foi recusado pelo Git por causa do conflito, e nada mudou.

**O que NÃO foi verificado**
- Dagster com dbt, retry, backfill e Metabase: ainda não implementados.

**Continuação na mesma data (2026-10-30)**
- Commits locais, sem push, separados por assunto: Metabase, loaders, base do dbt, Silver e este registro.
- Metabase movido para a porta 3001, porque a 3000 é do Dagster.
- Criou `orchestration/assets/dbt_assets.py` (modelos e testes do dbt como ativos e asset checks, no pool do DuckDB, com disparo `eager`) e ligou as sources do dbt aos ativos dos loaders por `meta.dagster.asset_key`, recurso conferido no código do dagster-dbt instalado.
- Criou `tests/orchestration/test_dbt_e_retry.py` (grafo, pool, grupos, checks, política de retry e uma falha HTTP 503 seguida de sucesso na nova tentativa) e o `dbt/README.md` para os colegas.
- Verificado: 146 testes passam, `ruff` limpo, `dbt build` 54/54, e `dagster asset materialize --select kind:dbt` com `RUN_SUCCESS`.
- Ainda NÃO feito: o backfill (aguarda a escolha entre IPCA e PIB por ano) e a demonstração de queda de dependência.

**Continuação (2026-10-30, tarde)**
- A pedido do integrante, retirou a linha de coautoria do Claude dos commits locais (reescrita de mensagens antes do push, conteúdo inalterado) e descartou o stash antigo.
- Backfill do PIB por ano no Dagster (`PIB_ANUAL`, `BackfillPolicy.single_run`, agendamento que relê o ano corrente e o anterior), com testes de nível 4 e retry testado pelo caminho real do ingestor (SIDRA falso com HTTP 503).
- Backfill real de 2025 a 2026: 138 linhas lidas do SIDRA e 0 novas na Bronze.
- Demonstração de queda de dependência: a pasta do Delta do PIB foi movida, o loader falhou, o dbt não executou e os dados ficaram intactos; a pasta foi restaurada com os hashes dos 97 arquivos idênticos, e a retomada terminou em `RUN_SUCCESS`. Registrado em `docs/evidencias/e3/dagster_recuperacao.md`.
- Pergunta 1 do Metabase ("inflação acumulada do meu setor em 12 meses"): consulta SQL sobre o IPCA oficial que já está no Postgres (`scripts/sql/metabase/p1_inflacao_12m_por_setor.sql`), **provisória** até existir a `gold.fct_inflacao_mensal`. Conferida contra o produto das 12 variações mensais: Índice geral 4,58% = 4,58% e Vestuário 3,34% = 3,34%; Alimentação 4,66% contra 4,64%, pelo arredondamento das mensais.
- Revisou o `PLAN_E3_E4.md` para a Squad: quadro "Atualização de 30/10", a regra de não apagar `setup_duckdb_*.sql` em uso, a correção do passo 7 da Seção 5.0 (Metabase lê a Gold na E3) e as tarefas já feitas riscadas.

**O que NÃO foi feito**
- A pergunta não foi criada dentro do Metabase: a configuração inicial já tinha sido feita pelo integrante, e a ferramenta não tem o login. A consulta e os passos foram entregues para ele criar.
- O lock entre o Metabase e o DuckDB continua sem teste.

**Continuação (2026-10-30, noite)**
- Painel do Metabase versionado no Git, a pedido do integrante, porque a exportação nativa do Metabase é paga (conferido na documentação): `scripts/sql/metabase/` (um `.sql` por pergunta e o `painel.toml`) e `scripts/metabase_painel.py`, que faz a configuração inicial, cria as conexões, a coleção, as perguntas e o dashboard pela API, sem duplicar. Testes unitários em `tests/unit/test_metabase_painel.py`.
- Verificado num Metabase descartável (porta 3091, removido depois): duas execuções sem duplicar e a pergunta 1 devolvendo os 10 setores com os valores conferidos. O campo de conexão do driver de DuckDB (`database_file`, `read_only`) foi lido do `metabase-plugin.yaml` do próprio driver.
- Achado: com o Metabase conectado ao `inflatrack.duckdb`, mesmo somente leitura, o dbt não consegue escrever ("arquivo já está sendo usado por outro processo"). O driver (DuckDB 1.4.1) lê o arquivo gravado pelo 1.5.5 sem problema. A forma de o painel ler a Gold ficou para o integrante decidir (cópia da Gold em arquivo separado, cópia no Postgres, ou parar o Metabase nas cargas).
- Explicou ao integrante a divisão entre o dbt (que define e calcula a Gold) e o DuckDB (onde os dados ficam e de onde vem a trava).

**O que NÃO foi feito**
- `just metabase-painel` não rodou no Metabase do integrante (falta o login no `.env`).

**Continuação (2026-10-30, fim do dia)**
- Por decisão do integrante, o Metabase passou a ler só o Postgres. A ferramenta criou `src/inflatrack/reverse_etl/exportar_serie.py` e o ativo `serie_postgres`, que copiam as tabelas da Gold listadas em `TABELAS` para o schema `serie`. A cópia apaga e insere numa transação, sem recriar a tabela.
- Antes de escrever, provou com a extensão `postgres` do DuckDB que a recarga mantém o índice criado no Postgres. Também tirou o mount do DuckDB do contêiner do Metabase.
- Verificado: 4 testes de integração com Postgres real (schema temporário), suíte com 161 testes, e o Dagster rodando `dbt` e depois `serie_postgres` com `RUN_SUCCESS` (588 linhas em `serie.dim_calendario`).
- Reestruturou o `PLAN_E3_E4.md` a pedido do integrante: sem o quadro de atualização no topo, a Seção 5 só com o que cada um ainda precisa fazer e o contexto técnico numa Seção 6.3 nova.
- Renomeou a branch para `E3` e commitou sem coautor.

**O que NÃO foi verificado**
- O asset `serie_postgres` com `AutomationCondition.eager` não foi visto disparando sozinho (o sensor de automação nasce desligado); só a execução manual.
- A regra "PIB disponível 5 meses após o início do trimestre" continua sendo uma aproximação do calendário do IBGE.

### 2026-11-09 — Claude Code (Sonnet 5.5 e Opus 5.5) — comando `just painel-up` para pôr o Metabase no ar

**O que a ferramenta fez**
- Respondeu, lendo o `justfile` e o `docker-compose.yml`, que não havia comando `just` para subir o contêiner do Metabase (só `just metabase-painel`, que monta o painel) e que a interface fica em `http://localhost:3001` (`METABASE_PORT`).
- Criou a receita `painel-up` no `justfile`: `just up` (Postgres), `just serie` (cópia da Gold para o schema `serie`), `docker compose --profile bi up -d --wait metabase` e, por último, `just metabase-painel`.
- Conferiu antes que `just serie` e `just duckdb-ui` abrem o DuckDB só para leitura, então os dois podem rodar juntos.

**O que foi verificado e como**
- `just --dry-run painel-up` lista os quatro comandos na ordem esperada.

**O que NÃO foi verificado**
- A receita não foi executada de verdade: não se sabe se os 150 s de espera do `/api/health` no `metabase_painel.py` bastam para a primeira subida do Metabase nesta máquina.
- Num volume do Postgres criado antes da migration 0005, o script para com erro pedindo a migration; esse caso não foi testado.

**Continuação na mesma data**
- O primeiro `just painel-up` do integrante falhou: `gold.dim_calendario` não existia. A ferramenta conferiu o DuckDB, abrindo só para leitura: havia só a Bronze, sem `bronze.ipca_*` e sem `bronze.transacional_mudanca`, embora o Delta das duas fontes já existisse.
- `just materializar transacional_job` falhou na primeira vez porque o `just duckdb-ui` estava aberto e travava a escrita no arquivo. A ferramenta não encerrou o processo, só avisou o integrante. Depois que ele fechou a interface, o job rodou e levou 312 linhas ao DuckDB.
- `just materializar analitico_job`: cargas do IPCA e do PIB no DuckDB, dbt com 264/264 OK e cópia para `serie`. Em seguida, `just painel-up` montou o dashboard (id 2, 7 perguntas).
- Nenhum dado foi criado ou editado à mão, e nenhum código mudou além da receita nova: só rodaram receitas e jobs que já existiam. O `simular-cdc` não foi executado.

**O que NÃO foi verificado**
- Os valores exibidos no painel não foram conferidos contra a fonte nesta sessão.

**Correção: origem das 312 mudanças do CDC**
- A ferramenta tinha dito que as 312 mudanças "já estavam no Delta". Não estavam. Pelo histórico do Delta, só 13 eram de 2026-11-03. As outras 299 estavam pendentes no slot de CDC e foram gravadas no Delta em 2026-11-09 às 08:16, pela primeira tentativa do `transacional_job` (o passo do CDC funcionou, só o do DuckDB falhou).
- Os eventos têm duas origens, conferidas no conteúdo de `depois` contra o código:
  - `inflatrack.cdc.simular_mudancas` (`just simular-cdc`): lojista "Mercadinho Demonstração" (`criado_em` fixo em 2025-09-01), produtos Arroz 5kg, Leite 1L e Feijão 1kg.
  - `tests/integration/test_cdc_transacional.py`: lojistas e produtos criados com `criado_em` = agora, custo de 700 centavos, apagados no fim do teste. Esses testes rodam no Postgres de desenvolvimento, e o slot de CDC captura tudo, então cada `just test` gera eventos para a Bronze. Os eventos são de 2026-11-03 a 2026-11-05.
- Nenhum evento veio de dado real de lojista nem foi inventado pela ferramenta.
- Não foi verificado se os eventos dos testes chegam à `gold.fct_reajuste_lojista` e ao painel.

### 2026-11-11 — Claude Code (Opus 5.5) — revisão do PR #22 (clima): BDMEP até a Gold

**O que a ferramenta fez**
- Revisou o PR #22 (`feat/ajusteClima`, do Johnnatan) a pedido do integrante. Achou o PR em conflito com a main (que tinha fundido `ingest_clima` e `bronze_clima` em `bronze/clima.py`) e agendando a coleta diária pela rota `estacao/diaria` da API do INMET.
- Testou a API: a rota diária responde 404 e a horária devolve 204 sem token. Os pacotes anuais do BDMEP, que a evidência da E2 já recomendava, estão no ar. Perguntou ao integrante antes de trocar a fonte, o ano inicial (2006), o formato da Gold e a inclusão de Fortaleza (A305) no de-para; seguiu o que ele escolheu.
- Resolveu os conflitos, portou as mudanças do PR para `bronze/clima.py` e implementou a coleta pelo BDMEP: o CSV de cada estação vai inteiro para `clima_resposta`, as leituras horárias viram um resumo por dia em `clima_medicao`, e um manifesto por pacote evita baixar de novo o que não mudou.
- Ajustou a Silver mensal (cobertura, extremos, chuva só com 80% dos dias, anomalia contra a normal só dos anos anteriores) e criou `gold.fct_clima_mensal` (praça do IPCA x mês, lags de 1 a 3 meses, `mes_fechado`). Criou também o check de frescura das medições.
- Tirou o `init_db` de dentro do ativo dbt do Dagster (orquestração importando `scripts/`): os loaders já aplicam o DDL. Manteve a melhoria do PR no `scripts/init_db.py` e o `just duckdb-init`.
- Pediu uma revisão independente do diff a um subagente. Corrigiu o que procedia: falha quando o pacote de um ano encerrado some ou não tem nenhuma estação, falha por arquivo sem descartar as outras estações, id repetido no lote, hora repetida no CSV, aviso quando o portal não manda `Last-Modified`, e grade e `mes_fechado` por praça. A revisão que volta ao valor anterior ficou registrada como limite.
- Copiou o Delta de clima e o DuckDB do integrante para `data/backup-old-lixo/` antes de gravar; nada foi apagado.

**O que foi verificado e como**
- Coleta real de 2006 a 2026 nos dados locais. A primeira passada falhou em 2019 (acentos do cabeçalho trocados por `?`); o parser foi corrigido com teste de regressão. A segunda passada releu tudo, trouxe 2019 e não mudou nenhum valor dos outros anos: 110.687 leituras de 16 estações.
- `dagster asset materialize --select '*gold/fct_clima_mensal'`: `RUN_SUCCESS`, check de frescura passando, dbt PASS=40. `dbt build` do projeto inteiro numa cópia do DuckDB: PASS=277.
- `pytest` com Postgres descartável (projeto compose e porta próprios, para não gerar eventos de CDC no banco de desenvolvimento): todos passaram, nenhum pulado. Inclui um teste E2E novo, do .zip à Gold, com anomalia, lag e cobertura conferidos contra contas feitas fora do SQL.
- Conferência de sanidade: São Paulo em set/2024 com +3,0 °C e −57 mm de chuva, a seca real daquele mês. Números completos em `docs/evidencias/e3/clima_bdmep.md`.

**O que NÃO foi verificado**
- O agendamento diário não rodou no `dagster dev`; só a materialização pela linha de comando.
- Recife (A301) e Fortaleza (A305) não têm dado recente; a troca por outra estação ficou para a Squad.
- O modelo preditivo ainda não existe: a utilidade das variáveis de clima para ele não foi medida.

**Continuação (2026-11-11): clima provisório pelo Open-Meteo**
- A pedido do integrante, pesquisou fontes grátis do clima do dia (Open-Meteo, NASA POWER, INMET com token, NOAA GHCN-Daily), testou as APIs ao vivo e comparou o Open-Meteo com o medido em Brasília. A temperatura ficou de 0,1 a 0,7 °C acima; a chuva divergiu muito. O integrante escolheu o Open-Meteo para cobrir os dias que o INMET ainda não publicou.
- Implementou o provisório no fluxo Medallion: cliente `clients/open_meteo.py` (uma chamada para as 16 estações), JSON no Raw, tabela Delta e DuckDB à parte (`clima_medicao_provisoria`), staging que só usa o provisório depois do último dia oficial (`fonte`, `observado = false`), `dias_provisorios` na Gold com `mes_fechado` só pelo oficial, ativos `clima_provisorio` e `clima_provisorio_duckdb` no `clima_job` e check de frescura de 5 dias.
- As coordenadas das estações entraram no seed de-para, tiradas do cabeçalho dos CSVs do BDMEP (a A305 não está no catálogo da API).
- Achou na execução real que o `dbt seed` falhava num banco com o seed antigo, de 3 colunas; passou a usar `full_refresh: true` no seed, com teste que falha sem a correção. Os testes novos da CLI acharam `--provisorio --estacao` recusado pela validação, e a validação foi corrigida.
- Atualizou a documentação da fonte, o dicionário, a orquestração, a Medallion, o SLA, a evidência e o README (atribuição CC BY 4.0).

**O que foi verificado e como (continuação)**
- `dagster job execute -j clima_job` com os dados locais: `RUN_SUCCESS`, 160 leituras provisórias (16 estações, 01 a 10/11/2026), os 3 checks de clima passando. A materialização até a Gold deu `RUN_SUCCESS` com dbt PASS=47.
- Nenhum dia provisório em data já publicada pelo INMET. O E2E cobre a sobreposição (provisório de 8 a 15/02, oficial até 10/02: só 11 a 15 entram).

**O que NÃO foi verificado (continuação)**
- A troca automática do provisório pelo oficial com um pacote real novo do INMET; só nos testes, com pacote sintético.
- O uso do Open-Meteo como não comercial foi lido nos termos, não confirmado com o Open-Meteo.

**Continuação (2026-11-11): regra de mês incompleto e pesquisa sobre clima e safras**
- O integrante questionou o corte de 80% na chuva. A ferramenta pesquisou o padrão da OMM (regra 3/5 para médias; nenhum dia faltando para totais) e mediu nos dados que a temperatura não tinha regra nenhuma (138 meses com média de menos da metade dos dias). Por escolha do integrante, aplicou a regra 3/5 à temperatura, à umidade e à chuva; nas médias só contam os dias já decorridos, no total de chuva também os ainda não decorridos.
- Pesquisou como se analisa clima para safras (boletim Conab/INMET, ZARC da Embrapa, estudos do Banco Central sobre clima e inflação de alimentos, índices SPI/SPEI, graus-dia, ENSO/RONI) e comparou com o que o projeto já coleta, sem implementar nada novo.
- Verificado: E2E com mês de 4 dias seguidos faltando (anulado) e de 5 espalhados (válido); `dbt build` completo numa cópia do banco com PASS=294; `pytest` com 413 passando. Não verificado: o efeito da regra nova no desempenho do modelo preditivo, que ainda não existe.

**Continuação (2026-11-11 e 12): polos agrícolas, SPI-3 e RONI**
- Implementou as três prioridades da pesquisa, com as escolhas do integrante: 14 estações em polos produtores (seed `seed_estacao_polo_agricola`, escolhidas pela cobertura medida em 2006, 2019 e 2025) e a Gold `fct_clima_polo_mensal`; o SPI-3 (McKee/OMM) só com anos anteriores (mínimo 10), em modelo Python do dbt com SciPy, dependência nova documentada na stack; e o RONI do NOAA como fonte nova (Bronze Delta, loader, `enso_job` semanal, check de frescura e `fct_enso_mensal` no formato do Banco Central, com `mes_publicacao` para evitar vazamento).
- Extraiu as colunas de clima das duas Gold para a macro `colunas_clima_mensal`.
- Achados no caminho: a grade do RONI cortava 1950–1978 e deixava sem lag o início de 1979 (os lags passaram a sair da série inteira); duas expectativas de teste da ferramenta estavam erradas (lag de 3 meses e valor de 1978) e foram corrigidas contra o arquivo real do NOAA.
- Verificado com os dados locais pelo Dagster: `clima_job` e `enso_job` com `RUN_SUCCESS` e checks passando, Gold com dbt PASS=92; `dbt build` completo numa cópia do banco com PASS=339; `pytest` com 439 passando (Postgres descartável). Sanidade: SPI-3 de set/2024 marca seca extrema em Unaí e severa em Patrocínio e Varginha; o maior RONI desde 1979 é jan/1983.
- Não verificado: o ganho das variáveis novas no modelo preditivo (que ainda não existe) e o agendamento semanal do `enso_job` no `dagster dev`.

**Continuação (2026-11-12): revisão da documentação e treino com clima no PLAN**
- A pedido do integrante, auditou a documentação contra as mudanças do clima e achou lacunas: componentes, fluxo de dados, índice do dicionário (ainda com as tabelas legadas), release notes, README do dbt e três diagramas, sendo que o `esquema-clima.svg` desenhava as tabelas da E1. Atualizou tudo e reescreveu os exemplos do dicionário do clima para a Gold, testando as consultas no banco.
- Ao regenerar os diagramas, viu que o gerador desfazia uma correção feita à mão nos SVGs ("Metabase" voltava a "Streamlit"). Corrigiu o gerador, e o `medallion.svg` passou a sair idêntico ao commitado.
- Acrescentou ao `PLAN_E3_E4.md` a Seção 2.4 (como treinar o modelo preditivo com clima: data de corte, só meses fechados, walk-forward sem ajuste na série inteira, defasagens por tipo de alimento, polo x grupo do IPCA, agregação antes de treinar, nulos, comparação com e sem clima) e atualizou a árvore de pastas e a situação do clima na 5.4.
- Verificado: `mkdocs build --strict` sem aviso; consultas de exemplo rodadas no DuckDB local. Não verificado: as regras da Seção 2.4 na prática, porque o modelo ainda não existe.

**Continuação (2026-11-12): painel de clima no Metabase**
- Criou a migration `0006_serie_clima.sql` (cópias das três Gold de clima em `serie`, colunas geradas da Gold real, permissões como as da 0005), incluiu as tabelas em `exportar_serie.TABELAS`, deu ao `metabase_painel.py` a opção `--painel` e montou o dashboard "InflaTrack — Clima (validação)" com 7 perguntas (`painel_clima.toml`).
- Aplicou no ambiente do integrante: migration no Postgres de desenvolvimento, `just serie` e sincronização do painel. A porta 3001 estava ocupada por outro projeto do integrante; em vez de parar o contêiner dele, subiu o Metabase na 3011 só naquela execução.
- Um teste escrito pelo terminal ficou com um caractere de controle na regex e passava a não testar nada; foi corrigido, e os arquivos alterados foram varridos atrás de caracteres desse tipo.
- Verificado: as 7 perguntas executadas pela API do Metabase, todas com dados; `pytest` com 444 passando. O painel mostrou estações paradas em Aracaju e Fortaleza (3% de cobertura em 12 meses).

**Continuação (2026-11-12): falhas no `popular_banco_job` e retry quando o processo morre**
- A pedido do integrante, sem mexer em código, investigou por que `commodities_job`, `enso_job` e `ipca_job` falharam no `popular_banco_job`. Leu os eventos dos runs no SQLite de `.dagster/history`, o código do Dagster instalado (1.13.26), o `target/dbt.log` e o log de eventos do Windows. Os três morreram do mesmo jeito: um processo criado pelo Dagster (do run, no IPCA; de um passo, nos outros dois) saiu com código 1, sem traceback e antes de o código da fonte rodar, quando as 11 fontes subiram juntas. O `pib_china_parquet` morreu igual e só passou na 3ª tentativa. Os três ficaram vermelhos porque o passo que caiu não tinha retry; o erro de gRPC do IPCA é efeito colateral da limpeza do run morto. A hipótese de falta de memória não foi confirmada: o Windows não registrou nada.
- Depois, a pedido do integrante, ligou o `run_retries` no `.dagster/dagster.yaml` (até 2 vezes, com `retry_on_asset_or_op_failure: false`: só o run cujo processo morreu é refeito, e erro de verdade num passo não gasta a cota das commodities). Fez a op do `popular_banco_job` seguir o run refeito, consultando as tags `dagster/will_retry` e `dagster/auto_retry_run_id` pelo GraphQL, e deu ao próprio job `dagster/max_retries=0`. Os testes vieram antes da implementação.
- Verificado: 96 testes de `tests/orchestration` passando, ruff limpo, a instância carregando a configuração nova e a query GraphQL validada contra o schema do Dagster. Pelos motivos gravados nos runs de hoje, `RUN_EXCEPTION` ou nenhum nos processos mortos e `STEP_FAILURE` no `transacional_job`, a configuração separa os dois casos.
- Não verificado: um retry automático de verdade no `dagster dev` (o `popular_banco_job` não foi rodado de novo) e a causa de os processos morrerem.

**Continuação (2026-11-12): por que o `transacional_job` falha**
- Sem mexer em código nem no banco, investigou o `inflatrack.cdc.transacional terminou com código 1`. Consultou o Postgres só lendo e achou o slot `inflatrack_cdc` com `wal_status = lost`, o que faz o coletor desistir. A ferramenta atribuiu a perda primeiro à carga do IPCA de hoje e depois se corrigiu pelo log do Postgres: o slot foi invalidado em 2026-11-11 às 13:38 UTC, 508 MB acima do limite de 2 GB.
- Causa, pelos checkpoints do log e pelas estatísticas das tabelas: o slot segura o WAL do servidor inteiro, e o WAL veio da cópia da Gold para `serie` (`DELETE` + `INSERT` de toda a `serie.fct_inflacao_mensal`, 1,66 milhão de linhas, ~1 GB de WAL por cópia), duas vezes em 2026-11-09 e uma em 2026-11-11. O coletor só avança o slot quando chegam mudanças das tabelas do lojista. Isso foi confirmado num Postgres 16 descartável: com escrita só fora da publicação, a leitura devolve 0 mensagens e o slot segura o WAL.
- Concluiu que o problema se repete numa instalação limpa depois de duas cópias para `serie`, mesmo com o agendamento horário do CDC ligado. Propôs avançar o slot até o LSN lido quando não houver mudanças e tornar `serie` `UNLOGGED` (ou trocar `DELETE` por `TRUNCATE`).
- Com a autorização do integrante, apagou o slot perdido e implementou as duas medidas, com os testes escritos antes: cada captura lê o slot só até o LSN do início e termina avançando até ele, mesmo sem mensagem; o exportador deixa cada tabela de `serie` `UNLOGGED` e só roda o `ALTER TABLE` quando ela ainda não é, para não travar o Metabase durante a cópia. Atualizou as docstrings e o ADR do CDC.
- Verificado: testes de integração no Postgres de desenvolvimento (escrita fora da publicação avança o slot; com `avancar=False` não avança; transação aberta durante a captura chega na seguinte; tabela da migration vira `UNLOGGED` com índice e dados; cópia de 50 mil linhas com menos de 1 MB de WAL), `pytest` com 454 passando, ruff limpo e `mkdocs build --strict`. Nos dados reais, `just serie` passou de ~1 GB para 250 kB de WAL por cópia, com as 11 tabelas `UNLOGGED`. O integrante rodou os jobs de novo e confirmou que funcionou.
- Não verificado: o comportamento das tabelas `UNLOGGED` depois de uma queda do Postgres (pela documentação, voltam vazias até o próximo `just serie`).

### 2026-11-19 — Claude Code (Opus 5.5) — revisão do PR #21 (PROCON) e nova abordagem para preços de produto

**O que a ferramenta fez**
- Revisou o PR #21 (Cesta Básica PROCON, autor Artur Fernandes Galdino) contra a regra do integrante de que preço de produto fica só no banco relacional, sem passar por Bronze, Silver e Gold. O PR faz exatamente esse caminho (Delta, DuckDB, `stg`/`int`/`fct_cesta_basica_mensal`) e foi considerado não apto para a main.
- Apontou também: os ativos do Dagster chamam `main(list(argv))` em funções `main()` sem parâmetro (todo run falharia com `TypeError`); sem arquivo, a ingestão carrega a fixture de testes, com preços inventados; o cliente HTTP não tem URL nem é chamado; `coalesce(codigo_localidade, 1)` joga praças não casadas no Brasil; e o PR tem conflitos com a main em 3 arquivos.
- Pesquisou na web se o PROCON publica preços de produtos como dados: só encontrou relatórios em PDF/DOCX (Procon-SP com DIEESE, Goiás, Anápolis, Rio Verde, Campina Grande), sem CSV, API ou conjunto no dados.gov.br. Abriu o PDF de outubro/2026 do Procon-SP: o preço aparece só para alguns dos 39 produtos, em gráficos e texto.
- Analisou o que do PR se aproveita (só os conversores de número e data em formato brasileiro) e recomendou uma branch nova a partir da main.
- Com o integrante, desenhou a nova abordagem: o modelo da E4 aprende a variação do subitem do IPCA (real, desde 2006) e uma base relacional de preços de atacadista traduz o percentual em R$. Escreveu design e plano em `docs/superpowers/` e o integrante aprovou.
- Implementou na branch `feat/precos-atacadista`: migration `0007` (schema `atacado` fora da publicação do CDC, `preco` insert-only, visão `preco_atual`), conversores de formato brasileiro com `Decimal` (vindos do PR #21), importador `just atacado-importar` direto no Postgres, atacadista fictício com 45 produtos de subitens reais, ADR 0004, dicionário e Seção 2.5 do `PLAN_E3_E4.md`. Os testes vieram antes do código.
- Um revisor independente (subagente) leu a branch inteira e apontou casos que gravariam dado errado numa tabela insert-only: `1.250` virando R$ 1,25, coluna a mais derrubando o importador com traceback, troca de embalagem ou subitem e rótulo `ficticio` ignorados em silêncio, preço com data futura como atual e `.gitignore` liberando qualquer CSV de `data/atacado/`. Cada um ganhou um teste que falhou antes da correção.
- A pedido do integrante, pôs a carga no Dagster: ativo `atacado_postgres` (grupo `atacado`, só Postgres), `atacado_job` diário às 6h e entrada no `popular_banco_job`, esperando o `ipca_job` (o importador exige os subitens em `classificacao`). A guarda que proibia `orchestration/` de citar `atacado` foi trocada por testes do grafo: o ativo não tem dependentes e não entra no `analitico_job`. Verificado: `atacado_job` executado contra o Postgres local com sucesso e `just check` com 507 testes passando.

**O que foi verificado e como**
- Assinaturas de `main()` do PR lidas com `ast` na branch do PR; conflitos pela simulação `git merge-tree` contra a `origin/main`.
- Conteúdo do PDF do Procon-SP lido página a página.
- Migration aplicada duas vezes no Postgres de desenvolvimento; importação real do exemplo (45 produtos; a segunda importação grava 0); `just check` com 501 testes passando; `mkdocs build --strict`; códigos dos 45 subitens conferidos na `classificacao`.

**O que NÃO foi verificado**
- Nenhum teste do PR #21 foi executado localmente.
- As fontes alternativas citadas (loja online do Atacadão, programas estaduais de preço por nota fiscal) não foram conferidas.
- Os preços do atacadista de exemplo são inventados; a migration não foi testada num `just reset` do zero.
- Pendências menores do revisor, não corrigidas: arquivo cp1252 dá erro pouco claro, nome de produto diferencia maiúsculas, a FK aceita código que não é subitem.

**Continuação (2026-11-19): avaliação dos modelos de previsão (PR empilhado, `feat/modelo-reajuste`)**
- Com o integrante, desenhou a avaliação: a pedido da professora, regressão linear e logarítmica (linhas de tendência sobre o índice do subitem) comparadas ao XGBoost, mais as duas previsões ingênuas da Regra 8. A avaliação fica num notebook, sem Dagster (escolha do integrante), e a praça é o Brasil (escolha do integrante, depois que um revisor-subagente mostrou que Brasília só tinha 39 dos 45 subitens no período de teste).
- Implementou, com os testes antes, `src/inflatrack/predicao/` (base sem vazamento, com o ENSO pela data de publicação e o clima só de mês fechado; os modelos; o walk-forward e as métricas nas mesmas linhas) e o notebook `notebooks/avaliacao_modelos.ipynb` (`just modelo-notebook`). Trocou o `XGBRegressor` pela API nativa do xgboost, para não trazer o scikit-learn.
- Achado no caminho: a regressão "pelo nível" (reta contra o último índice real) errava 6 p.p. por embutir uma volta para a reta. A ferramenta acrescentou a leitura "pela tendência" (2,26 p.p.) para a comparação ser justa, e registrou isso no design.
- Resultado: o XGBoost sem clima erra 1,73 p.p. contra 2,21 p.p. da ingênua (ganho de cerca de 21%), mas perde em 6 dos 45 subitens (arroz, café, feijão, os dois açúcares e margarina); o clima piorou o erro.
- Um revisor-subagente reproduziu os números e não achou vazamento nos modelos, mas apontou que o clima dos polos usava o `mes_fechado` de hoje (corrigido para o mês anterior, com teste que falhou antes) e que a conclusão subcontava os produtos em que o XGBoost perde (corrigida). Evidência em `docs/evidencias/e4/avaliacao_modelos.md`.
- A pedido do integrante, pôs os gráficos do notebook na página da evidência E4 do mkdocs, como PNG em `docs/assets/e4/`, mantendo o link para o `.ipynb`. O `just modelo-notebook` regrava as imagens junto, e um teste falha se elas divergirem do notebook.
- Não verificado: o desempenho em outras praças, ajuste de hiperparâmetros e as defasagens longas de clima da Regra 4.

**Continuação (2026-11-19): planejamento da fase de aplicação e avaliação em todas as praças (`feat/aplicacao-modelo`)**
- Com o integrante, planejou a fase de aplicação em três trabalhos: previsão e publicação, site e agente Google ADK. Leu o site existente na branch `feat/site` (Next.js + FastAPI + Supabase, de Johnnatan Salles) e o exemplo de agente ADK com LiteLLM enviado pelo integrante.
- Decisões do integrante:
  - treino local e publicação do mínimo no Supabase (plano gratuito);
  - o site faz `preço × (1 + variação)` com o preço digitado, sem gravá-lo;
  - caminho misto (gráficos do painel do lojista prontos, mais previsão e resumo para o agente);
  - retenção por substituição;
  - escolha de modelo por subitem;
  - avaliação ampliada como ponto de parada.

  Um revisor-subagente leu o design; a ferramenta decidiu a reserva (ingênua) para pares que o vencedor não prevê.
- Implementou, com os testes antes: base e walk-forward com várias praças (a praça na chave e como variável; regressões por `groupby`), a escolha por subitem com medição em meses que ela não viu (`escolha.py`) e o notebook `avaliacao_todas_pracas.ipynb`. Conferiu que a avaliação anterior, com uma praça, dá os mesmos números.
- Resultado:
  - o XGBoost único erra 1,70 p.p. contra 2,39 da ingênua (+29%) e ganha em todas as 17 localidades;
  - a escolha por subitem erra 1,64 contra 1,66 do XGBoost sozinho nos meses que não viu.

  A ferramenta parou aqui para o integrante revisar, como combinado.
- Depois do ponto de parada, o integrante escolheu o XGBoost fixo. A ferramenta simplificou o design (a previsão vai da Gold direto ao Supabase, sem cópia na `serie`) e implementou, com os testes antes:
  - `aplicacao.py` (previsão do mês seguinte e erro típico de 12 meses, com reserva pelo grupo);
  - o modelo Python do dbt `gold.fct_previsao_subitem`, num grupo próprio, sem automação e fora do `analitico_job`;
  - a migration do Supabase `web/backend/migrations/003_publicacao_inflatrack.sql` (5 tabelas, RLS com leitura pública);
  - `reverse_etl/publicar_site.py` (apaga e reescreve tudo numa transação);
  - o ativo `site_supabase`, o `predicao_job` mensal e as receitas `just previsao` e `just publicar-site`.

  Dois testes antigos foram ajustados para tratar a previsão como exceção explícita.
- Verificado:
  - `dbt build` real em 4m45s, com 4.045 previsões (17 praças, 377 subitens, mês previsto nov/2026) e os testes do dbt passando;
  - a coleta e a gravação dos dados reais num schema temporário desfeito no fim (cerca de 1,5 MB);
  - `anon` lê e não escreve.
- Não verificado: a publicação num Supabase de verdade (a URL fica para o integrante preencher), o site e o agente.

### 2026-11-26 — Claude Code (Opus 5.5) — Preparo do deploy do site na Vercel

**O que a ferramenta fez**
- Seguiu o guia `docs/handoff/deploy-vercel-supabase.md`. O integrante decidiu: backend num projeto próprio da Vercel, o mesmo Supabase como produção e os segredos cadastrados por ele no painel.
- Tirou o Google ADK e a biblioteca `litellm` da Felicia. O `chat.py` passou a chamar o proxy LiteLLM direto com `httpx`, com os esquemas das 3 ferramentas escritos à mão, no máximo 5 rodadas e uma nova tentativa quando o proxy responde 503 (partida a frio).
- O histórico da conversa saiu do servidor. O navegador envia as 10 últimas mensagens em `history`, e o backend recusa papéis diferentes de `user` e `assistant`.
- Fez o site chamar a API por `/api` no próprio domínio (rewrite do Next para `BACKEND_URL`), para os cookies de login funcionarem em produção.
- Criou a configuração da Vercel para o backend (`vercel.json`, `.python-version`, `.vercelignore`), os `.env.example` de produção e o guia `docs/como_rodar/deploy_vercel.md`. Removeu um `package.json` Node sem uso de `web/backend`.

**O que foi verificado e como**
- Os testes foram escritos antes do código, com o proxy simulado: 82 testes do backend passaram, e `ruff`, `tsc`, `eslint` e `npm run build` ficaram limpos.
- Uma conversa real de 3 perguntas com o proxy e o Supabase: a pergunta de continuação ("E o INPC?") foi entendida pelo histórico, com respostas de 8 a 13 s. A 1ª tentativa pegou um 503 de partida a frio.
- O `requirements.txt` instalado num ambiente limpo ocupa cerca de 58 MB (antes, só o chat ocupava uns 245 MB), e o backend importa só com ele.
- Com o build de produção local, `/api/health`, `/api/auth/me` e `/api/auth/login` passaram pelo rewrite.
- Contagem, só para leitura, das tabelas do Supabase: as 6 tabelas do dashboard têm dados.

**O que NÃO foi verificado**
- O build do backend na própria Vercel e o site na URL pública (o deploy ainda não foi feito).

---

## Artur Fernandes Galdino

### 2026-09-25 — Antigravity (Gemini 3.6 Flash) — Caracterização e Documentação do PIB da China

**O que a ferramenta fez**
- Mapeou os arquivos de contexto da pasta `Bancos 2/Planilha inicial` para auxiliar o integrante da squad na caracterização dos dados para a Primeira Entrega da disciplina.
- Auxiliou na escolha e justificativa técnica da inclusão do **PIB da China (World Bank API)** como variável macroeconômica explicativa da demanda por commodities.
- Preencheu tecnicamente os 5 blocos da planilha da disciplina (Fontes, Formatos, Modelos, Cargas/Engines e Pipeline) para o PIB da China.
- Criou o documento `docs/fontes/pib_china.md` no padrão MkDocs do repositório, detalhando volumetria, retenção, pureza e restrições da API do Banco Mundial.
- Atualizou o índice da arquitetura em `docs/arquitetura/fonteDados.md` e o menu de navegação em `mkdocs.yml`.

**O que foi verificado e como**
- Verificada a conformidade do formato de documentação comparando com `docs/fontes/commodities.md` e `docs/fontes/sidra.md`.
- Criada a migration `migrations/0004_pib_china.sql` e aplicada ao banco de dados PostgreSQL.
- Criado o script `src/inflatrack/ingest_pib_china.py` com padrão ELT (salva JSON em `data/raw/pib_china/` e faz UPSERT no banco).
- **Execução e validação real**: Ingestão ponta-a-ponta executada contra a API do Banco Mundial (`api.worldbank.org`), processando 66 anos de dados históricos (1960-2025) salvos na tabela `pib_china` do PostgreSQL.

**O que NÃO foi verificado**
- Testes de concorrência simultânea entre a ingestão das commodities e do PIB da China.

### 2026-10-13 — Antigravity (Gemini 3.8 Flash) — Implementação da Bronze do PIB da China em Delta Lake (E2)

**O que a ferramenta fez**
- Analisou o documento de diretrizes `tasks_entrega_2.md` e a convenção estabelecida no piloto da fonte IPCA (`src/inflatrack/bronze_ipca.py`).
- Implementou o módulo `src/inflatrack/bronze_pib_china.py`, gravando duas tabelas Delta Lake (`pib_china_resposta` e `pib_china_indicador`) em `data/parquet/pib_china/`.
- Manteve o formato longo com todos os campos da API do Banco Mundial (`indicador`, `ano`, `valor`, `indicador_nome`, `pais_id`, `pais_nome`, `pais_iso3`, `unidade`, `obs_status`, `decimal`) e metadados de linhagem (`_id_resposta`, `_fonte`, `_requisicao`, `_ingerido_em`).
- Implementou deduplicação por hash SHA-256 no corpo da requisição e verificação de duplicatas por chave lógica em Delta Lake.
- Adicionou função de migração/importação do histórico de `data/raw/pib_china/*.json.gz` para Delta Lake.
- Integrou a escrita em Delta no módulo legado `src/inflatrack/ingest_pib_china.py` para compatibilidade contínua.
- Adicionou receitas no `justfile` (`bronze-pib-china`, `bronze-pib-china-importar`, `bronze-pib-china-checar`).
- Desenvolveu testes automatizados em `tests/test_pib_china.py` cobrindo transformação em formato longo, checagens de regras de negócio e garantia de idempotência em Delta Lake.
- Elaborou o documento de evidência `docs/evidencias/e2/pib_china.md` e marcou as tarefas da E2 como concluídas em `tasks_entrega_2.md`.

**O que foi verificado e como**
- Execução real contra a API do Banco Mundial e validação da tabela de respostas e de indicadores.
- Teste de idempotência e reexecução: comprovado que rodar a ingestão pela segunda vez resulta em 0 linhas adicionadas e não altera versões.
- Validação estática com `ruff check` (0 erros).
- Execução da suíte completa de testes com `pytest` (58 testes passando, 6 deles do PIB da China).

**O que NÃO foi verificado**
- Modelos dbt na camada Silver (`stg_pib_china`) e carga para DuckDB (escopo delimitado para a E3).

### 2026-10-13 — Antigravity (Gemini 3.8 Flash) — Implementação da Bronze do PIB dos EUA e da Rússia em Delta Lake (E2)

**O que a ferramenta fez**
- Recuperou os documentos arquiteturais e dicionários de dados da branch `origin/docs/pib-usa-russia` (`docs/fontes/pib_usa.md`, `docs/fontes/pib_russia.md`, `docs/dicionario/pib_usa.md`, `docs/dicionario/pib_russia.md`).
- Implementou a camada Bronze em Delta Lake para os EUA em `src/inflatrack/bronze_pib_usa.py` (`pib_usa_resposta` e `pib_usa_indicador`) e para a Rússia em `src/inflatrack/bronze_pib_russia.py` (`pib_russia_resposta` e `pib_russia_indicador`).
- Tratou as particularidades da Rússia: preservação dos nulos históricos no período soviético (1960–1989), com validação específica de volume pós-1990.
- Criou os módulos de ingestão `src/inflatrack/ingest_pib_usa.py` e `src/inflatrack/ingest_pib_russia.py` mantendo compatibilidade com arquivos Parquet legados.
- Adicionou testes automatizados em `tests/test_pib_usa.py` e `tests/test_pib_russia.py` cobrindo formato longo, particularidade dos nulos e garantia de idempotência em Delta Lake.
- Adicionou receitas no `justfile` (`bronze-pib-usa`, `bronze-pib-usa-checar`, `bronze-pib-russia`, `bronze-pib-russia-checar`).
- Criou as evidências da Entrega 2 em `docs/evidencias/e2/pib_usa.md` e `docs/evidencias/e2/pib_russia.md` e integrou todas as páginas ao menu de navegação em `mkdocs.yml`.

**O que foi verificado e como**
- Coleta ao vivo na API do Banco Mundial para os dois países (`USA` e `RUS`), gravando com sucesso nas tabelas Delta Lake locais.
- Demonstração de reexecução e idempotência: segunda execução resultou em 0 linhas novas inseridas em ambos os países.
- `ruff check` limpo em todos os módulos novos e alterados (0 erros).
- `pytest` executado com sucesso: 64 testes passando (6 testes dos EUA e Rússia).
- `mkdocs build --strict` executado e aprovado com código 0 (sem links quebrados).

**O que NÃO foi verificado**
- Modelos dbt na camada Silver (`stg_pib_usa`, `stg_pib_russia`) e carga para DuckDB (escopo da E3).

### 2026-11-02 — Antigravity (Gemini 3.8 Flash) — Refatoração do PIB Internacional: Cliente WorldBank e Fusão da Camada Bronze (E3)

**O que a ferramenta fez**
- Consultou as diretrizes da Entrega 3 em `PLAN_E3_E4.md` e a regra de conformidade em `CLAUDE.md`.
- Extraiu o cliente compartilhado da API do Banco Mundial em `src/inflatrack/clients/worldbank.py` (`WorldBankClient`), com parametrização de endpoints, constantes dos indicadores (`NY.GDP.MKTP.KD.ZG` e `NY.GDP.MKTP.CD`), mapeamento dos países parceiros (`CHN`, `USA`, `RUS`) e integração com o objeto `Resposta` da camada Bronze.
- Desenvolveu testes unitários em `tests/unit/test_worldbank_client.py` com mocks de requisição HTTP e validação de esquemas e exceções (`WorldBankError`).
- Fundiu os 6 arquivos legados de ingestão e bronze da China, EUA e Rússia em um único módulo unificado e parametrizado: `src/inflatrack/bronze/pib_internacional.py`.
- Manteve compatibilidade retroativa total em `bronze_pib_china.py`, `bronze_pib_usa.py`, `bronze_pib_russia.py`, `ingest_pib_china.py`, `ingest_pib_usa.py` e `ingest_pib_russia.py` delegando para o módulo unificado.
- Adicionou as receitas unificadas `bronze-pib-internacional`, `bronze-pib-internacional-checar` e `bronze-pib-internacional-importar` no `justfile`.

**O que foi verificado e como**
- Bateria de testes unitários do novo cliente `test_worldbank_client.py` aprovada com 7/7 testes.
- Execução completa da suíte de testes de PIB (`tests/unit/test_worldbank_client.py`, `tests/integration/test_pib_china.py`, `test_pib_usa.py`, `test_pib_russia.py`) com 19 testes passando.
- Execução de toda a suíte de testes do repositório (`uv run pytest tests/unit/ tests/integration/`) resultando em 143 testes aprovados.
- Análise estática com `uv run ruff check` em todos os módulos criados e modificados com 0 erros.
- Verificação do build da documentação com `uv run mkdocs build --strict` aprovado com código 0.

**O que NÃO foi verificado**
- Modelagem analítica dbt na camada Silver/Gold (`dbt/models/staging/pib_internacional/`) e consolidação final dos carregadores DuckDB e Dagster (escopo das próximas etapas da E3).

### 2026-11-02 (Fase 2) — Antigravity (Gemini 3.8 Flash) — Consolidação dos Testes e Loader do PIB Internacional no DuckDB (E3)

**O que a ferramenta fez**
- Consolidou as baterias de testes em `tests/unit/test_pib_internacional.py` (12 testes cobrindo transformações longo e largo, validação de payload, regras temporais de corte e continuidade da Rússia) e `tests/integration/test_pib_internacional.py` (6 testes cobrindo idempotência em Delta Lake, validação de integridade e importação de raw).
- Criou o módulo de carga DuckDB unificado `src/inflatrack/loaders/load_pib_internacional.py` utilizando `common.bronze.carregar_duckdb` nos modos de espelhamento individual (`bronze.pib_<pais>_indicador`) e agregado (`bronze.pib_internacional_indicador`), sem dependência de DDLs manuais.
- Atualizou `src/inflatrack/loaders/load_pib_china.py` para compatibilidade com a tabela legada e delegação para o novo loader.
- Adicionou suíte de testes de integração do carregador em `tests/integration/test_load_pib_internacional.py`.
- Registrou o loader no `inflatrack/__init__.py` e adicionou a receita `pib-internacional-load` no `justfile`.

**O que foi verificado e como**
- Execução dos testes unitários e de integração de PIB: 25 testes aprovados.
- Teste de carga real no banco DuckDB analítico local (`data/duckdb/inflatrack.duckdb`): 132 linhas inseridas por país e 396 na tabela unificada na 1ª execução; 0 linhas na 2ª execução consecutiva, comprovando idempotência estrita.
- Execução completa da suíte do repositório (`uv run pytest tests/`): 182 testes aprovados.
- `uv run ruff check .` aprovado com 0 erros de estilo e conformidade.

**O que NÃO foi verificado**
- Modelos dbt na camada Silver/Gold (`dbt/models/staging/pib_internacional/`) e orquestração no Dagster (Etapas 5 e 6).

### 2026-11-02 (Fase 3) — Antigravity (Gemini 3.8 Flash) — Modelagem dbt (Silver/Gold) e Orquestração Dagster do PIB Internacional (E3)

**O que a ferramenta fez**
- Implementou os ativos Dagster do PIB Internacional em `orchestration/assets/pib_internacional.py` cobrindo extração Bronze e carga DuckDB (`bronze_pib_chn`, `bronze_pib_usa`, `bronze_pib_rus`, `bronze_pib_internacional_indicador`), com políticas de retry de rede (`RETRY_REDE`), agrupamento `pib_internacional` e concorrência controlada no pool `duckdb_writer` (`POOL_DUCKDB`).
- Limpou ativos legados específicos da China em `orchestration/assets/ingestao.py`, mantendo a suíte de orquestração limpa.
- Modelou a camada Silver e Gold no dbt:
  - `dbt/models/staging/pib_internacional/_pib_int__sources.yml`: declaração da fonte DuckDB (`bronze.pib_internacional_indicador`).
  - `dbt/models/staging/pib_internacional/stg_pib_internacional__indicador.sql`: deduplicação pela versão mais recente e padronização de datas com `make_date`.
  - `dbt/models/staging/pib_internacional/_pib_int__models.yml`: documentação e testes de `stg_pib_internacional__indicador` (not null e valores aceitos).
  - `dbt/models/marts/macro/fct_pib_internacional_anual.sql`: modelo dimensional Gold em formato largo unindo `crescimento_pib_pct` e `pib_nominal_usd` por país e ano.
  - `dbt/models/marts/macro/_macro__models.yml`: documentação e testes de integridade da tabela fato analítica `fct_pib_internacional_anual`.

**O que foi verificado e como**
- Suíte do Dagster executada com `uv run pytest tests/orchestration/` (21 testes passando).
- `dbt build --select +fct_pib_internacional_anual` executado com sucesso: 15 testes e modelos aprovados (100% OK).
- Consulta direta ao DuckDB comprovando presença dos dados analíticos de China, EUA e Rússia de 1960 a 2025 (66 anos cada país, 198 registros no total) com valores de crescimento e PIB em dólares consistentes.
- `uv run ruff check .` executado com 0 erros.

**O que NÃO foi verificado**
- Execução de backfill histórico em lote via Dagster UI ao vivo pelo navegador com orquestração completa em tempo real.

### 2026-11-02 (Fase 4) — Antigravity (Gemini 3.8 Flash) — Limpeza de Legados, Unificação no Dagster e Diário de Bordo (E3)

**O que a ferramenta fez**
- Executou a limpeza e remoção definitiva via `git rm` dos 11 arquivos legados do PIB da China, EUA e Rússia (`bronze_pib_*.py`, `ingest_pib_*.py`, `load_pib_china.py`, `setup_duckdb_pib_china.sql`, `test_pib_*.py`).
- Ajustou o `justfile` e `src/inflatrack/__init__.py` para apontar diretamente para os módulos unificados de PIB Internacional com parâmetro `--pais`.
- Unificou visualmente os ativos no Dagster, atribuindo `group_name="pib_internacional"` para todos os nós de PIB Internacional e atualizando o teste de integridade em `tests/orchestration/test_orchestration.py`.
- Escreveu o Diário de Bordo completo da Squad em `docs/diario/` (`index.md`, `e1.md`, `e2.md`, `e3.md`), reconstruindo todas as Semanas 1 a 13 do semestre letivo com base nos commits, evidências e medições reais.
- Configurou a navegação do Diário de Bordo no menu do `mkdocs.yml`.

**O que foi verificado e como**
- Suíte completa de 177 testes em `tests/` (`unit/`, `integration/`, `orchestration/`) executada com 100% de aprovação.
- `uv run ruff check .` aprovado com 0 erros.
- `uv run dbt build --select +fct_pib_internacional_anual` aprovado (15/15 OK).
- `uv run mkdocs build --strict` aprovado com código 0 em 2.57 segundos, sem links órfãos ou avisos.

**O que NÃO foi verificado**
- Execução em produção do Dagster em servidor externo (apenas ambiente local de desenvolvimento).

---

## Pedro Américo

### 2026-09-25 — Antigravity (Gemini 3.1 Pro) — Ingestão Banco Central (Dólar Comercial e Selic)

**O que a ferramenta fez**
- Analisou o cliente de API `src/inflatrack/bcb.py` focado no SGS (Sistema Gerenciador de Séries Temporais) do Banco Central do Brasil para buscar os códigos 1 (Dólar Venda Diário) e 11 (Taxa Selic Efetiva Diária).
- Verificou o script de ingestão CLI `src/inflatrack/ingest_bcb.py` que converte a saída JSON da API para tabelas Pandas e salva localmente em blocos Parquet (`dolar.parquet` e `selic.parquet`).

**O que foi verificado e como**
- A análise dos arquivos da squad confirmou que o formato em `ingest_bcb.py` é exatamente o padrão adotado na `ingest_commodities.py` previamente feita pelo time (Silver -> Parquet, CLI com argparse, etc.).
- Conferida a existência do `docker-compose.yml` base para PostgreSQL (`inflatrack`) e checagem da estrutura de diretórios (`migrations/`, `sql/`, `scripts/`).

**O que NÃO foi verificado**
- Não foi feita a conexão direta de rede para a API do BCB por dentro do ambiente sandbox de execução.
- O script `load_bcb.py` não foi escrito ainda, o que transportaria os arquivos parquet recém baixados para o DuckDB ou PostgreSQL do projeto.

**Decisões que continuam sendo da Squad**
- Definir como juntar todos esses dados na tabela fato final (DuckDB/dbt) e estruturar o pipeline de agendamento usando o orquestrador (Dagster) prometido no fluxo.

### 2026-09-25 (Fase 2) — Antigravity (Gemini 3.1 Pro) — Finalização do Módulo de Macroeconomia

**O que a ferramenta fez**
- Revisou os arquivos de ingestão e carga, aplicando a separação de responsabilidades para o Dólar (`dolar_olinda.py`, `ingest_dolar.py`, `load_dolar.py`) e Selic (`selic_sgs.py`, `ingest_selic.py`, `load_selic.py`).
- Criou os arquivos de teste automatizado na pasta `tests/` (`test_dolar_olinda.py` e `test_selic_sgs.py`), inaugurando a cobertura de testes do projeto via `pytest` e *Mocks*.
- Revisou a documentação no MkDocs para refletir a arquitetura implementada (API Olinda, Forward Fill e DuckDB), analisando as páginas `pipelineMacro.md`, `evidencias_macro.md`, `dicionario/macroeconomia.md` e o `adr_0002_macro.md`.

### 2026-10-13 — Antigravity (Gemini 3.8 Flash) — Camada Bronze Delta do Dólar e Selic (E2)

**O que a ferramenta fez**
- Elaborou os módulos da camada Bronze em formato Delta Lake (`src/inflatrack/bronze_dolar.py` e `src/inflatrack/bronze_selic.py`), substituindo os arquivos `.json.gz` por tabelas Delta de respostas (`dolar_resposta`, `selic_resposta`) e tabelas Delta de registros (`dolar_boletim`, `selic_taxa_dia`).
- No Dólar, implementou a retenção de todos os boletins intradiários (abertura, intermediários e fechamento) com tipagem PyArrow estrita e particionamento anual, viabilizando o cálculo de volatilidade intradiária (consulta C10) sem perda de dados na Bronze.
- Na Selic, implementou a extração dos valores originais diários publicados pelo Banco Central (série 11 do SGS), sem forward fill prematuro na Bronze, com validação de limites diários e particionamento anual.
- Implementou mecanismos de idempotência via hash SHA-256 do corpo e filtragem de registros existentes.
- Desenvolveu fixtures com dados reais em `tests/fixtures/dolar/olinda_amostra.json` e `tests/fixtures/selic/sgs_amostra.json`.
- Criou as suítes de testes unitários e de idempotência `tests/test_bronze_dolar.py` e `tests/test_bronze_selic.py`.
- Integrou a gravação Delta Bronze aos ingestores existentes `src/inflatrack/ingest_dolar.py` e `src/inflatrack/ingest_selic.py` com parâmetro `--bronze-dir`.
- Adicionou as receitas `bronze-dolar`, `bronze-dolar-checar`, `bronze-dolar-importar`, `bronze-selic`, `bronze-selic-checar`, `bronze-selic-importar` e `bronze-macro` no `justfile`.
- Executou carga histórica real (2020 a 2026): 1.703 boletins no Dólar e 1.701 taxas na Selic, comprovando idempotência na reexecução imediata (`resposta_nova=False`, `novas=0`).
- Documentou a entrega em `docs/evidencias/e2/macroeconomia.md`, atualizou `docs/dicionario/macroeconomia.md`, cadastrou as páginas no `mkdocs.yml`, corrigiu links do MkDocs em `pib_china.md` e marcou as tarefas 3.2 e 3.3 concluídas em `tasks_entrega_2.md`.

**O que foi verificado e como**
- Execução real contra as APIs do Banco Central (Olinda e SGS) via `just bronze-macro`.
- Verificação de integridade e esquemas via `just bronze-dolar-checar` e `just bronze-selic-checar` (código 0).
- Teste de idempotência e reexecução: comprovado que rodar a ingestão consecutivamente resulta em `resposta_nova=False` e `novas=0`.
- Suíte completa de testes do projeto via `uv run pytest` (68 testes aprovados).
- `uv run ruff check` e `uv run ruff format --check` limpos nos arquivos da frente.
- `uv run --group docs mkdocs build --strict` aprovado com código 0.

**O que NÃO foi verificado**
- Modelos dbt na camada Silver (`stg_dolar_*`, `stg_selic_*`) e migração final do DuckDB para o dbt-duckdb (escopo delimitado para a E3).

### 2026-11-01 — Antigravity (Gemini 3.1 Pro) — Camada Silver dbt de Macroeconomia, Dagster SLA/Freshness e Otimização EXPLAIN ANALYZE no PostgreSQL

**O que a ferramenta fez**
- Ajudou a implementar a camada Silver Staging no dbt para Dólar (`stg_dolar__cotacao_diaria.sql`) com deduplicação pelo último boletim diário de fechamento e Selic (`stg_selic__taxa_diaria.sql`) com cálculo de fator diário e taxa anualizada contínua, configurando sources conectadas aos assets Dagster via `meta.dagster.asset_key`.
- Ajudou a implementar o modelo Silver Intermediate consolidado (`int_macroeconomia__mensal.sql`) unificando Câmbio e Juros no grão canônico mensal (`mes_referencia = YYYY-MM-01`), com médias móveis (3m, 6m, 12m), volatilidade móvel (`stddev_samp`), variações percentuais e Selic composta acumulada mensal via `product(fator_diario)`.
- Criou testes de qualidade analítica dbt singulares em `dbt/tests/`: unicidade de grão (`assert_int_macroeconomia__mensal_chave_unica.sql`), continuidade temporal sem lacunas silenciosas (`assert_macroeconomia_sem_mes_faltando.sql`) e consistência estatística de limites físicos e econômicos (`assert_macroeconomia_valores_plausiveis.sql`).
- Ajudou a implementar Asset Checks de SLA, Freshness e integridade de volume no Dagster (`orchestration/assets/checks.py`) com severidade WARN/ERROR e metadados diagnósticos para Dólar (D-1 útil), Selic (D+1 útil) e tabela de consumo intermediária (Mensal até 45 dias), registrando a suíte em `tests/orchestration/test_checks.py`.
- Auxiliou a Elaborar o script de otimização SQL (`scripts/sql/explain_serie.sql`), a migration `migrations/0005_serie_historica.sql` e a evidência formal comparativa `docs/evidencias/e3/explain_serie_historica.md` demonstrando a aceleração de 161,5x e redução de 99,7% de buffers lidos no PostgreSQL através de um Covering Index (`INCLUDE (valor)`).

**O que foi verificado e como**
- Compilação do dbt: 8 modelos, 82 testes e 4 sources compilando sem erros via `dbt compile`.
- Execução dos testes dbt: 35 testes analíticos e de esquema aprovados com 100% de sucesso (`dbt test --select +int_macroeconomia__mensal`).
- Suíte completa do pytest: 206 testes aprovados, 4 pulados (Docker sem rede direta no sandbox) e 0 falhas em 7,62s.
- Cobertura de testes: 100% de cobertura nos clientes de API, 98,5% dos branches cobertos e mais de 90% das linhas operacionais nos módulos da trilha.
- Linting estrito: `ruff check .` com 0 erros.
- Execução real no PostgreSQL 16.4 via Docker dos planos de execução antes e depois com `EXPLAIN (ANALYZE, BUFFERS, VERBOSE, SETTINGS)`.

**O que NÃO foi verificado**
- Execução dos testes dbt de fontes de outros colegas que ainda não tiveram suas tabelas materializadas na máquina local (ex.: `commodities_cotacao`).
- Treinamento do modelo preditivo de Machine Learning na camada Gold (escopo da E4).

**Decisões que continuam sendo da Squad**
- Na unificação da branch E3, estender os asset checks de SLA/freshness e testes de qualidade analítica para as demais fontes (PIB, Commodities, Clima, Salário Mínimo e IPCA).
- Conciliar a migração 0005 de Pedro e Lucas para manter ambas as tabelas da vitrine no schema `serie` do PostgreSQL.

### 2026-12-01 — Antigravity — Auditoria final pré-banca, fix de reprodutibilidade, portfólio de ADRs, diário, retrospectiva e Release Notes E4

**O que a ferramenta fez**
- Auditou o repositório inteiro contra o Plano de Ensino (`avaliacao.md`, `adr.md`, `projeto-e4.md`) e o `PLAN_E3_E4.md`, identificando o bug em `just check` (`pytest` coletando `web/backend/tests/` sem `fastapi`), os 3 `.DS_Store` versionados, lacunas nos ADRs, inconsistências pontuais em `docs/governanca/` e ausência de `pedro.md`, `retrospectiva.md` e `release_notes.md` da E4.
- Adicionou `testpaths = ["tests"]` em `pyproject.toml`, ampliou `just fmt`/`just lint` para `src/ orchestration/ web/backend/ tests/`, criou `just test-web` e `just check-all`, atualizou `.gitignore` e removeu os 3 `.DS_Store`.
- Numerou `docs/adr/0005-cdc-vs-lote.md` (atualizando todos os 9 links internos), criou `docs/adr/0006-disponibilizacao-e-etl-reverso.md` (ADR obrigatório da E4), marcou formalmente o `docs/adr/0003-bcb-macro.md` como substituído pelo grão mensal na E3 e completou as seções de opção nula, medição e gatilhos de revisão em `0002-duckdb-unico.md` e `0004-preco-produto-so-relacional.md`.
- Criou `docs/diario/pedro.md`, `docs/diario/retrospectiva.md` e `docs/evidencias/e4/release_notes.md`; corrigiu `docs/governanca/lgpd.md` (`LITELLM_*`), `docs/governanca/catalogo_e_linhagem.md` (`int_clima__spi_mensal`, `fct_previsao_subitem`, responsável de `atacado.*`), a âncora do ADR 0003 em `docs/dicionario/macroeconomia.md` e atualizou `mkdocs.yml`.

**O que foi verificado e como**
- `ruff check src/ orchestration/ web/backend/ tests/` passou com 0 erros.
- `pytest --collect-only` confirmou 547 testes coletados em `tests/` sem invadir `web/backend/tests/`.
- `dbt parse --quiet` compilou os 34 modelos e 307 testes sem erros.
- Verificação de links internos e âncoras de `mkdocs.yml` e arquivos `.md` alterados sem referências quebradas.

**O que NÃO foi verificado**
- `mkdocs build --strict` completo na máquina local (o `.venv` local ainda precisa de `uv sync --group docs`; a validação estrita roda no job `docs` do `.github/workflows/ci.yml`).
- Os 5 testes que dependem de `scipy`/`xgboost` e os testes de integração com Postgres ativo (validados no CI e em ambiente com Docker no ar).

**Decisões que continuam sendo da Squad**
- Implementar a camada semântica `dbt/models/semantic/` em branch separada (`feat/e4-pedro-fechamento-banca`) após merge desta PR de documentação e fixes.
- Criar a tag `e4` após os merges finais e conferir se o deploy na Vercel já inclui os fixes do PR #27.

### 2026-12-01 (Fase 2) — Antigravity — Camada Semântica no dbt, Migration 0008 com RLS multi-tenant e Testes E2E

**O que a ferramenta fez**
- Implementou `dbt/models/semantic/sem_metricas_inflacao.sql` (P1–P4), `sem_recomendacao_reajuste.sql` (P5), `_semantic__models.yml` e os testes singulares `assert_sem_metricas_inflacao_chave_unica.sql` e `assert_sem_recomendacao_reajuste_chave_unica.sql`, mantendo desacoplamento total do grupo `predicao` (XGBoost) e sem alterar nenhuma tabela Gold existente.
- Criou `migrations/0008_serie_semantica.sql` (com RLS por `id_lojista` em `serie.sem_recomendacao_reajuste` para `lojista_app`), atualizou `src/inflatrack/reverse_etl/exportar_serie.py` e adicionou testes de isolamento multi-tenant em `tests/integration/test_serie_permissoes.py`.
- Resgatou `tests/e2e/test_cadeia_macroeconomia.py` e criou `tests/e2e/test_camada_semantica.py` (oráculo Python para P1–P5, verificação de ordem 1:1 das colunas contra a migration `0008` e paridade DuckDB ↔ Postgres `serie`).
- Sincronizou `docs/arquitetura/componentes.md`, `docs/governanca/catalogo_e_linhagem.md`, `docs/governanca/controle_de_acesso.md`, `docs/adr/0006-disponibilizacao-e-etl-reverso.md`, `docs/diario/retrospectiva.md` e `docs/evidencias/e4/release_notes.md`.

**O que foi verificado e como**
- `dbt parse --quiet` compilou todos os 36 modelos e testes sem erros.
- `ruff check src/ orchestration/ web/backend/ tests/` passou com 0 erros.
- `pytest tests/orchestration/ tests/unit/test_regra_preco_relacional.py` passou integralmente (114 passed).
- `pytest tests/e2e/test_cadeia_macroeconomia.py tests/e2e/test_camada_semantica.py -v` executou `dbt build` real em DuckDB temporário e aprovou 10/10 testes locais (2 pulados por Postgres fora do ar no sandbox), incluindo validação 1:1 da ordem das 21+21 colunas contra `migrations/0008_serie_semantica.sql`.

**O que NÃO foi verificado**
- Execução física da `migrations/0008_serie_semantica.sql` e dos testes de RLS contra o contêiner PostgreSQL rodando (`just up` / `just migrar 0008_serie_semantica.sql`).

**Decisões que continuam sendo da Squad**
- Aplicar `just migrar 0008_serie_semantica.sql` em volumes locais existentes do Postgres e criar a tag `e4` após o merge na `main`.

---

## Johnnatan Salles

### 2026-09-28 — Antigravity (Gemini 3.8 Flash) — Documentação, Pipeline e Dicionário de Dados do Salário Mínimo (DIEESE) e Clima Diário (INMET)

**O que a ferramenta fez**
- Caracterizou e adicionou duas novas fontes de dados ao projeto: **Salário Mínimo Nominal e Necessário (DIEESE)** e **Dados do Clima Diário (INMET)**.
- Elaborou os documentos de pipeline de dados em `docs/pipeline/pipelineSalarioMinimo.md` e `docs/pipeline/pipelineClima.md`, contendo diagramas conceituais Mermaid, fluxos ELT (Raw em gzip, Silver em Parquet e Gold no DuckDB compartilhado `inflatrack.duckdb`), garantias de idempotência e diagnóstico de falhas.
- Desenvolveu os dicionários de dados físicos em `docs/dicionario/salario_minimo.md` (tabela `salario_minimo`) e `docs/dicionario/clima.md` (dimensão `estacao_meteorologica` e fato `clima_diario`), com diagramas entidade-relacionamento (Mermaid) e consultas analíticas de exemplo (cruzamentos de chuva/geada com cotações de milho/café e poder de compra com inflação).
- Atualizou os índices e tabelas centrais do repositório: `docs/arquitetura/fonteDados.md`, `docs/dicionario/dicionario.md`, `mkdocs.yml` e `README.md`.

**O que foi verificado e como**
- `uv run mkdocs build --strict` executado e aprovado com código 0, sem alertas ou links quebrados.
- Testes reais de requisição HTTP realizados contra as origens durante a concepção:
  - Inspeção do HTML e encoding `ISO-8859-1` da tabela de 420 linhas do DIEESE.
  - Consulta ao endpoint de estações ativas do INMET (`https://apitempo.inmet.gov.br/estacoes/T`), confirmando o retorno de 673 estações com geolocalização e metadados.

**O que NÃO foi verificado**
- As CLIs de extração (`ingest_*.py`) e migrações SQL físicas para essas duas fontes não foram codificadas em disco nesta etapa, tendo sido documentadas arquiteturalmente conforme solicitado.

**Decisões que continuam sendo da Squad**
- Definir se a ingestão do clima coletará a totalidade das 673 estações nacionais ou aplicará filtro geográfico prévio para os principais polos produtores de commodities agrícolas.
- Definir a periodicidade de orquestração automatizada no Dagster/cron (mensal para o DIEESE, diária matinal para o INMET).


### 2026-10-12 — Antigravity (Gemini 3.8 Flash) — Bronze em Delta para Salário Mínimo (DIEESE) e Clima (INMET) na Entrega 2

**O que a ferramenta fez**
- Implementou a camada Bronze em Delta para a fonte Salário Mínimo (`src/inflatrack/bronze_salario_minimo.py`) gerando as tabelas `salario_minimo_resposta` e `salario_minimo_mes` em `data/parquet/salario_minimo/`, com deduplicação por `hash_corpo` e chave composta `(ano_mes, salario_nominal, salario_necessario)`, sem a coluna calculada `multiplo_necessario_nominal` (transferida para o dbt Silver).
- Diagnosticou e validou a API meteorológica do INMET (`apitempo.inmet.gov.br`), confirmando a estabilidade da listagem de estações (`/estacoes/T` com 671 estações sem autenticação/token), identificando a desativação da rota legada de medições diárias (`/estacao/diaria` retornando HTTP 404 Route not found) e a descontinuação do wrapper comunitário `inmetpy`. Documentou a estratégia para a E3 com base no repositório de arquivos históricos anuais do BDMEP.
- Implementou a camada Bronze em Delta para a fonte Dados do Clima (`src/inflatrack/bronze_clima.py`) gerando `clima_resposta` e `clima_estacao` em `data/parquet/clima/`, expurgando valores padrão inventados (`tipo="Automatica"` e `situacao="Operante"` agora preservam valor nulo original).
- Integrou os módulos Bronze aos ingestores existentes `ingest_salario_minimo.py` e `ingest_clima.py`, mantendo a geração concomitante dos Parquets legados para garantir estabilidade da carga DuckDB durante a transição da E2.
- Desenvolveu testes automatizados em `tests/test_salario_minimo.py` e `tests/test_clima.py` (23 novos testes, expandindo a suíte do projeto para 78 testes passando), alimentados por fixtures reais em `tests/fixtures/salario_minimo/salario_minimo.html` e `tests/fixtures/clima/estacoes.json`.
- Criou as páginas de evidência `docs/evidencias/e2/salario_minimo.md` e `docs/evidencias/e2/clima.md`, atualizou os esquemas Bronze nos dicionários de dados `docs/dicionario/salario_minimo.md` e `docs/dicionario/clima.md`, adicionou as páginas ao `mkdocs.yml` e configurou as receitas `bronze-salario-minimo`, `bronze-clima`, checagens e importações no `justfile`.
- Marcou como concluídas todas as tarefas das seções 3.7 e 3.8 do plano de trabalho `tasks_entrega_2.md`.

**O que foi verificado e como**
- Execuções reais e sucessivas dos comandos `just bronze-salario-minimo`, `just bronze-salario-minimo-checar`, `just bronze-clima` e `just bronze-clima-checar`, atestando a coleta completa das origens, checagens de continuidade e volume e idempotência (0 linhas novas na segunda rodada).
- Suíte completa de 78 testes executada via `pytest` e aprovada em 1.5s.
- Conformidade estrita de tipagem e estilo com `ruff check` em todos os arquivos modificados e criados.
- Compilação estrita da documentação com `just docs-build` (`mkdocs build --strict`) aprovada com código 0 e sem links quebrados.

**O que NÃO foi verificado**
- Ingestão contínua de medições pluviométricas e de temperatura diárias não foi executada nesta etapa (escopo planejado para a E3), tendo sido validado e entregue integralmente o catálogo cadastral das estações em Delta.

**Decisões que continuam sendo da Squad**
- Definir para a E3 se a extração de medições meteorológicas consumirá os pacotes anuais do BDMEP ou aplicará filtro por estações de capitais/polos de commodities.

### 2026-10-13 — Antigravity (Gemini 3.8 Flash) — Carga Bronze no DuckDB (dois modos) e isolamento dos módulos Dagster de Salário Mínimo e Clima

**O que a ferramenta fez**
- Implementou os dois modos de carga no DuckDB previstos pelo contrato de dados da Bronze (seção 2.3 do plano: modo `substitui` e modo `so_acrescenta`) para as fontes Salário Mínimo (`load_salario_minimo.py` / `bronze_salario_minimo.py`) e Clima (`load_clima.py` / `bronze_clima.py`), espelhando diretamente as tabelas Delta em `bronze.salario_minimo_mes` e `bronze.clima_estacao`.
- Atualizou os DDLs `setup_duckdb_salario_minimo.sql` e `setup_duckdb_clima.sql` criando o schema `bronze` e as definições físicas exatas das tabelas Bronze Delta.
- Isolou os módulos de assets do Dagster por fonte, criando `orchestration/assets/salario_minimo.py` e `orchestration/assets/clima.py`, e removeu os assets centralizados de `orchestration/assets/ingestao.py`.
- Modernizou `orchestration/definitions.py` com carregamento dinâmico via `pkgutil.iter_modules`, permitindo que cada fonte crie seu próprio módulo em `orchestration/assets/` de forma desacoplada.
- Adicionou testes automatizados para os dois modos de carga DuckDB em `tests/test_salario_minimo.py` e `tests/test_clima.py`, e novas receitas `bronze-salario-minimo-load` e `bronze-clima-load` no `justfile`.

**O que foi verificado e como**
- Suíte completa de 25 testes das duas fontes (`tests/test_salario_minimo.py` e `tests/test_clima.py`) executada e aprovada com sucesso via `pytest`.
- `ruff check` e `ruff format` executados e aprovados com código 0 nos módulos criados e alterados.
- Carregamento dinâmico dos assets do Dagster verificado em execução programática (`15 assets carregados`).

**O que NÃO foi verificado**
- Execução de pipeline end-to-end com Dagster UI aberto no navegador.

**Decisões que continuam sendo da Squad**
- Migração dos assets das outras fontes restantes (`ipca`, `dolar`, `selic`, `commodities`, `pib`, `pib_china`) de `ingestao.py` para seus próprios arquivos em `orchestration/assets/`.

### 2026-10-31 — GitHub Copilot — Ingestão e Silver de clima e salário mínimo (E3)

**O que a ferramenta fez**
- Corrigiu a conversão de zeros e sentinelas do INMET; implementou Delta de medições, loader DuckDB, coleta controlada por estação/período, asset Dagster manual, mapeamento explícito de estações e localidades e modelos dbt mensais para clima e salário mínimo.
- Atualizou a documentação das duas fontes e manteve os DDLs `setup_duckdb_clima.sql` e `setup_duckdb_salario_minimo.sql`, ainda usados pelos loaders.

**O que foi verificado e como**
- `uv run pytest tests/unit/test_inmet.py -q` e `uv run pytest tests/integration/test_clima.py -q` passaram; a integração cobre zero válido, sentinela como `NULL`, revisão histórica, idempotência e promoção ao DuckDB.
- `uv run dbt compile` dos modelos de clima, salário mínimo e dimensão de localidade passou; após regenerar o manifesto, `uv run pytest tests/orchestration/test_orchestration.py -q` passou.
- Mapeamento de estações conferido contra o fixture INMET e códigos de localidade contra `migrations/0003_seed_referencia.sql`.

**O que NÃO foi verificado**
- Nenhuma requisição real de medições foi feita; a disponibilidade atual do endpoint do INMET precisa ser confirmada. Fortaleza não possui estação correspondente no fixture, e o projeto não possui uma fonte independente para custo da cesta básica.
- O `dbt build` com tabelas Bronze reais, a coleta ponta a ponta e o clone limpo não foram executados.

### 2026-11-09 — GitHub Copilot — Integração do cadastro com Supabase Auth

**O que a ferramenta fez**
- Implementou uma API FastAPI em `web/backend` para criar usuários pelo endpoint de signup do Supabase Auth e conectou o formulário do frontend ao endpoint.
- Configurou o ambiente local com a URL e a chave publishable, sem armazenar nem usar a chave secreta.

**O que foi verificado e como**
- Três testes automatizados do backend passaram, cobrindo o encaminhamento ao Supabase simulado, validação da confirmação de senha e configuração ausente.
- `ruff check` e o lint do frontend passaram.
- O endpoint público de configurações do Supabase respondeu HTTP 200 e indicou signup habilitado; CORS autorizou a origem local do frontend.
- O formulário enviou os quatro campos esperados e exibiu a confirmação usando uma resposta de API simulada, sem criar um usuário real.

**O que NÃO foi verificado**
- Não foi feito cadastro real nem verificada a entrega de e-mail de confirmação. A chave secreta compartilhada na conversa não foi usada; a Squad deve rotacioná-la.

### 2026-11-09 — GitHub Copilot — Tabela pública de perfis do Supabase

**O que a ferramenta fez**
- Criou uma migration para `public.profiles`, vinculada a `auth.users`, com e-mail único, RLS e trigger para novos usuários; a migration também preenche perfis dos usuários já existentes.
- Documentou a execução da migration pelo SQL Editor do Supabase. A senha permanece exclusivamente no Auth.

**O que foi verificado e como**
- Revisão do SQL, das políticas de acesso e do fluxo do trigger; a migration é idempotente para reexecução.

**O que NÃO foi verificado**
- A migration não foi aplicada no projeto Supabase remoto nesta sessão; a tabela só aparecerá no Table Editor depois que a Squad executar o arquivo no SQL Editor.

### 2026-11-09 — GitHub Copilot — Home e navegação de teste

**O que a ferramenta fez**
- Criou a home em `/`, moveu a tela de login para `/login` e conectou o envio do formulário ao redirecionamento para a home.
- Ajustou o retorno do cadastro para `/login` e preservou os links entre as rotas.

**O que foi verificado e como**
- `npm run lint` passou.
- No navegador, a home exibiu o texto solicitado, o submit de login redirecionou para `/` e um cadastro simulado redirecionou para `/login`.

**O que NÃO foi verificado**
- O login continua sendo apenas uma navegação de teste; autenticação real não foi implementada nem validada.

### 2026-11-09 — GitHub Copilot — Dashboard protegido e diagnóstico de login

**O que a ferramenta fez**
- Ligou o login FastAPI ao Supabase Auth com cookies `HttpOnly`, renovação de sessão e logout; a home redireciona visitantes sem sessão e mostra o nome do perfil autenticado.
- Ajustou as respostas do login para distinguir e-mail não confirmado de credenciais inválidas.

**O que foi verificado e como**
- Doze testes automatizados passaram, cobrindo login simulado, cookies, perfil, acesso anônimo, dashboard e respostas de erro.
- Build e lint do frontend passaram; Ruff passou no backend.
- No navegador, requests simuladas verificaram bloqueio anônimo, saudação e saída sem criar usuário.

**O que NÃO foi verificado**
- Não foi feito login real no Supabase, pois isso exige as credenciais do usuário. A conta e o estado de confirmação devem ser conferidos no Supabase Auth.
- O Postgres local estava indisponível, então os dados reais do dashboard não foram carregados.

### 2026-11-09 — GitHub Copilot — Remoção do limite máximo da senha

**O que a ferramenta fez**
- Removeu do backend o limite máximo local de 128 caracteres, mantendo a exigência mínima de 8 caracteres.

**O que foi verificado e como**
- Os 12 testes do backend passaram; o teste de signup envia e confere integralmente uma senha de 256 caracteres.
- `ruff check` passou.

**O que NÃO foi verificado**
- Nenhuma senha longa foi enviada ao Supabase real; a chamada ficou simulada nos testes.

### 2026-11-09 — GitHub Copilot — Carga inicial do dashboard a partir da Gold

**O que a ferramenta fez**
- Diagnosticou que o Postgres do projeto estava vazio e a API apontava para a porta ocupada 5432; subiu o Postgres do Inflatrack em 5433 e atualizou o `.env` local ignorado pelo Git.
- Executou os backfills SIDRA de IPCA, INPC e número-índice, carregou a Bronze IPCA no DuckDB, aplicou seeds, gerou Gold de inflação e publicou as quatro tabelas usadas pelo dashboard em `serie`.
- Criou o `dashboard_job` e seu schedule diário às 20h30, com seleção restrita às Gold de inflação consumidas pela home; os schedules de outras fontes permanecem opt-in para proteger cotas. Atualizou a paleta da home para roxo, preto e branco.

**O que foi verificado e como**
- IPCA, INPC e número-índice terminaram com `RUN_SUCCESS`; 9.114.558 observações e 1.833 metadados entraram na Bronze do DuckDB.
- Build dbt direcionado concluiu com 71 testes aprovados; a execução Dagster focada passou 65 checks e publicou 1.662.001 linhas em `serie.fct_inflacao_mensal`.
- A consulta real do endpoint retornou dados até 09/2026, com IPCA 4,58%, INPC 4,29%, 10 setores, 17 praças e as séries históricas esperadas.
- Build/lint frontend, testes do schedule, Ruff e MkDocs strict passaram; o layout roxo/branco foi conferido no navegador em viewport mobile.

**O que NÃO foi verificado**
- A sessão autenticada real do usuário não foi reutilizada no navegador; o payload foi verificado diretamente na função de consulta e em testes simulados de UI.
- Outras fontes econômicas que não são necessárias aos gráficos atuais não foram coletadas.

### 2026-11-17 — GitHub Copilot — Estado de residência no cadastro

**O que a ferramenta fez**
- Adicionou ao formulário de cadastro um dropdown obrigatório com as 27 UFs e enviou a sigla escolhida à API.
- Validou a UF no backend e salvou a seleção nos metadados do usuário no Supabase Auth; atualizou a documentação do endpoint.

**O que foi verificado e como**
- 13 testes do backend passaram, incluindo envio da UF aos metadados e rejeição de sigla inválida.
- Lint direcionado e build de produção do frontend passaram.

**O que NÃO foi verificado**
- O cadastro não foi testado contra um projeto Supabase real; os testes de API simulam a chamada de autenticação.

### 2026-11-17 — GitHub Copilot — Instalação local do backend

**O que a ferramenta fez**
- Orientou a execução do frontend na subpasta correta e investigou a falha de importação de `pyarrow` no backend.
- Instalou o pacote local e suas dependências no ambiente virtual do backend e corrigiu o guia de instalação para incluir `pip install -e .`.

**O que foi verificado e como**
- A instalação no ambiente virtual do backend concluiu com sucesso.
- A importação de `web.backend.app` nesse ambiente retornou o título `Inflatrack Auth API`.

**O que NÃO foi verificado**
- O servidor HTTP e a autenticação real no Supabase não foram testados nesta correção de instalação.

### 2026-11-17 — GitHub Copilot — Liberação da porta do backend

**O que a ferramenta fez**
- Diagnosticou processos suspensos do Uvicorn que mantinham a porta 8000 ocupada e retomou os processos para concluir seu encerramento.
- Orientou a inicialização da API diretamente em `web/backend`.

**O que foi verificado e como**
- Uma execução temporária do backend a partir dessa pasta respondeu em `/openapi.json` com o título `Inflatrack Auth API`.
- O servidor temporário foi encerrado e a porta 8000 ficou livre para o usuário.

**O que NÃO foi verificado**
- O modo de recarga automática e a autenticação real não foram testados nesta verificação.

### 2026-11-17 — GitHub Copilot — Persistência de usuários com SQLAlchemy

**O que a ferramenta fez**
- Manteve Python/FastAPI e Supabase Auth, integrando SQLAlchemy ao cadastro para gravar nome, e-mail e UF em `public.users`.
- Adicionou conexão por `DATABASE_URL`, aplicação explícita do esquema por `DIRECT_URL` e compatibilidade com o parâmetro `pgbouncer` de URLs vindas do Prisma.
- Aplicou o esquema no Supabase e sincronizou os usuários existentes, preservando a política de acesso restrito ao próprio usuário.
- Atualizou o guia de execução e os exemplos de configuração sem registrar credenciais.

**O que foi verificado e como**
- 19 testes do backend passaram, incluindo upsert, indisponibilidade do banco e configuração das conexões; Ruff e verificação de whitespace passaram.
- A aplicação do esquema pela conexão direta e a consulta da tabela pela conexão da API funcionaram.
- Não restaram usuários do Auth sem registro correspondente em `public.users`; a conexão da API tem permissões de inserção e atualização.
- A importação da API a partir de `web/backend` funcionou.

**O que NÃO foi verificado**
- Não foi criada uma conta real de teste nem enviado e-mail de confirmação.
- O teste automatizado de upsert usa SQLite; a configuração do esquema e a conectividade foram verificadas no PostgreSQL real.

---

### 2026-11-09 — GitHub Copilot — Automação de clima e preparo do DuckDB

**O que a ferramenta fez**
- Incluiu coleta e carga de medições no `clima_job`, com as 15 estações do mapeamento e janela dos últimos 7 dias completos, conforme escolhas confirmadas pelo usuário. Preservou overrides para histórico e fixou as datas no tick diário.
- Reutilizou os DDLs existentes antes do dbt no just e no Dagster, respeitando `DBT_DUCKDB_PATH`, sem consultas à API, dados fictícios ou exclusão de cargas anteriores.
- Acrescentou testes de configuração, datas, grafo, idempotência e build de clima em banco vazio; atualizou a documentação da fonte e da orquestração.

**O que foi verificado e como**
- Testes automatizados das trilhas de clima e orquestração, incluindo execução real do dbt para modelos e testes de clima em DuckDB temporário sem ingestão.
- Ruff nos arquivos Python alterados, checagem de whitespace do diff e `just --dry-run dbt`, confirmando que a preparação antecede o build.
- O build isolado usa seleção indireta `cautious` e inclui os seeds necessários, sem exigir tabelas de fontes fora da trilha.

**O que NÃO foi verificado**
- Disponibilidade atual do endpoint de medições do INMET, coleta real das 15 estações, execução do agendador em produção ou build completo das demais fontes.
- A validação final por Pylance ficou indisponível por falha de conexão do servidor; a verificação executável foi feita pelos testes e pelo Ruff.

### 2026-11-24 — Claude Code — Resolução de merge, orientação de execução e chatbot Felicia

**O que a ferramenta fez**
- Resolveu o conflito de merge em `tests/orchestration/test_checks.py`, mantendo o teste do `dashboard_job` e os novos testes de SLA por fonte.
- Orientou a execução do frontend, do backend e do pipeline (`dashboard_job`), e explicou as URLs do Supabase e os limites de cadastro.
- Criou `web/backend/chat.py` (agente Google ADK com modelo via proxy LiteLLM e uma ferramenta que lê os dados do dashboard), o endpoint autenticado `POST /chat` e ligou o `felicia-chat.tsx` a ele.

**O que foi verificado e como**
- `pytest tests/orchestration/test_checks.py` (40 passaram) e `pytest web/backend/tests` (19 passaram), `ruff` no backend e `tsc`/`eslint` no frontend sem erros.

**O que NÃO foi verificado**
- Chamada real ao proxy LiteLLM: as credenciais não estavam no `.env`, e o nome do modelo (`LITELLM_MODEL`) é um palpite.
- O fluxo completo no navegador (login, abrir a Felicia e receber resposta).

### 2026-11-24 — Claude Code — Diagnóstico do `dashboard_job` travado no pool `duckdb_writer`

**O que a ferramenta fez**
- Explicou o erro "finished without success or failure event" (subprocesso do passo morreu) e como o `run_retries` do `.dagster/dagster.yaml` se aplica ao `dashboard_job`.
- Leu o armazenamento local do Dagster (`.dagster/history/runs/*.db`) e achou a causa do "bloqueio": a única vaga do pool `duckdb_writer` (tabela `concurrency_slots`) ficou presa com o passo morto `ipca_duckdb_check_ipca_freshness_e_volume` do run `7b2e4743`, que seguia como STARTED. O arquivo DuckDB não estava travado.
- Orientou terminar o run e liberar a vaga na UI; o integrante fez isso e o job rodou completo.
- Confirmou no `web/backend/app.py` que `GET /dashboard` lê o Postgres a cada requisição, sem cache.

**O que NÃO foi verificado**
- Por que o subprocesso morreu: os logs `.out`/`.err` do passo estavam vazios. Suspeita de memória, não confirmada.

### 2026-11-24 — Claude Code — Site e Felicia passam a ler só o Supabase

**O que a ferramenta fez**
- Discutiu com o integrante a mudança de arquitetura: treino e cálculos ficam no ambiente local, e o site e a Felicia leem só o que é publicado no Supabase.
- Mediu antes o tamanho da publicação, montando-a localmente sem enviar: cerca de 0,64 MB nas 5 tabelas que já existiam, mais 0,41 MB do dashboard das 17 praças. Ficou em torno de 1 MB.
- Moveu as consultas do dashboard do backend para `src/inflatrack/reverse_etl/dashboard_site.py`, criou a tabela `dashboard_localidade` (`web/backend/migrations/004_dashboard_localidade.sql`) e a incluiu na transação do `publicar_site`, que recusa a publicação sem o Brasil.
- Fez o `site_supabase` depender do `dashboard_serie_postgres` e o pôs no fim do `dashboard_job`.
- Criou `web/backend/publicacao.py`: o `GET /dashboard` lê o Supabase (`DATABASE_URL`) e recorta o período. A Felicia ganhou `buscar_produto` e `prever_reajuste` (preço x (1 + variação prevista) ± erro, sem gravar o preço).
- Escreveu os testes antes do código e atualizou `docs/como_rodar/publicar_site.md`.

**O que foi verificado e como**
- 93 testes passaram (`tests/unit` da publicação, `web/backend/tests`, `tests/integration/test_publicar_site.py` no Postgres local, `tests/orchestration/test_checks.py` e `test_predicao.py`), além do `ruff`.
- Coleta real sem envio: 17 praças, 407 KB; Brasil com IPCA 12m de 4,63% em 2026-10; recorte de 12 meses de 2025-11 a 2026-10.

**O que NÃO foi verificado**
- Publicação real no Supabase: falta aplicar a migração 004 no projeto e rodar o `dashboard_job`.
- A Felicia chamando as ferramentas novas com o modelo real (o proxy LiteLLM não está configurado).

### 2026-11-24 — Claude Code — Orientação de publicação e deploy

**O que a ferramenta fez**
- Explicou onde pegar a `SUPABASE_DB_URL` (Session pooler) e qual job gera a `gold.fct_previsao_subitem` (`predicao_job`, depois do `analitico_job`).
- Analisou o deploy na Vercel:
  - frontend Next.js com Root Directory `web/frontend`;
  - backend FastAPI melhor fora da Vercel, pelo tamanho do `google-adk` e pela sessão em memória da Felicia;
  - os cookies de sessão no domínio do backend quebrariam o login entre domínios, e a solução sugerida foi um rewrite `/api` no Next.
- Avaliou hospedar o backend no Supabase: as Edge Functions rodam Deno/TypeScript, não Python.

**O que NÃO foi verificado**
- Nenhum deploy foi feito; o tamanho exato do pacote Python na Vercel não foi medido.

### 2026-11-24 — Claude Code — Diagnóstico da publicação e desenho do dashboard do lojista

**O que a ferramenta fez**
- Achou por que o `site_supabase` falhava: no Supabase só existia a tabela da migração 004; as 5 da 003 não tinham sido criadas. Conferiu isso numa conexão só de leitura, sem gravar nada.
- Testou o proxy LiteLLM (respondeu em 3 s) quando a Felicia pareceu não responder; ela respondeu logo depois.
- Comparou o dashboard do site com os painéis do Metabase e propôs três abordagens. O integrante escolheu abas de verdade.
- Escreveu o desenho em `docs/superpowers/specs/2026-11-24-dashboard-lojista-design.md`.

**O que NÃO foi verificado**
- Nada foi implementado ainda; o desenho aguarda aprovação.

### 2026-11-24 — Claude Code — Dashboard do site para o pequeno lojista

**O que a ferramenta fez**
- Implementou o desenho aprovado: as abas Visão geral, Produtos, Praças e Relatórios passaram a funcionar, divididas em componentes em `web/frontend/app/dashboard/`, com textos em linguagem de lojista.
- A Visão geral ganhou uma frase de tendência. A aba Produtos é nova: um simulador de preço para qualquer produto e preço digitados e os 10 itens com maior alta prevista. A aba Relatórios ganhou o gráfico do salário mínimo real.
- No backend, criou `GET /produtos`, `POST /reajuste` (a mesma `publicacao.prever_reajuste` da Felicia) e `GET /previsoes/destaques`, e pôs o `minimum_wage` no `/dashboard`.
- A Felicia passou a procurar pela categoria genérica (Coca-Cola → refrigerante).
- Com dados reais, viu que o IPCA repete nomes entre consumo em casa (11xx) e fora de casa (12xx). A busca agora mostra essa diferença.
- Um revisor independente (subagente) apontou dois problemas, ambos corrigidos: a busca oferecia produtos sem previsão, e o preço "1.234" era lido como 1,234.
- Apagou o desenho e o plano temporários, como o integrante pediu.

**O que foi verificado e como**
- Testes escritos antes do código: 47 testes do backend passaram, e `tsc` e `eslint` do frontend ficaram limpos.
- Leituras reais no Supabase: arroz a R$ 25,50 em SP sai a R$ 26,58 (faixa de R$ 26,09 a R$ 27,06, previsão para 11/2026); os destaques de SP são passagem aérea, tomate e cebola; o salário mínimo tem 250 meses.

**O que NÃO foi verificado**
- As telas no navegador, logado: o backend em execução precisa ser reiniciado para carregar as rotas novas.
- A Felicia respondendo com a busca por categoria genérica, usando o modelo real.

### 2026-11-24 — Claude Code — Ajustes de uso no dashboard do lojista

**O que a ferramenta fez**
- Corrigiu o espaçamento do simulador, a rolagem lateral da aba Praças e o gráfico de poder de compra vazio nas praças: o número-índice só existe para o Brasil, e a praça passou a mostrar a série nacional com um aviso.
- Criou um cache de 24 h no navegador (`getComCache`) para o dashboard e os destaques; o botão de atualizar ignora o cache do dashboard.
- Trocou a busca de produtos por uma lista completa (377 itens, 35 KB) guardada no cache e filtrada no navegador, sem diferenciar acentos. `GET /produtos` passou a devolver a lista inteira.
- Redesenhou a aba Praças a pedido do integrante: quanto custam hoje R$ 100 em compras de 12 meses atrás, por região, com consumo amplo (IPCA) e básico (INPC), a diferença para o Brasil e opções de ordenação, com o Brasil e a região da conta fixos no topo.

**O que foi verificado e como**
- 50 testes do backend passaram (testes escritos antes do código), e `tsc` e `eslint` do frontend ficaram limpos; a lista e o filtro foram conferidos com os dados reais do Supabase.

**O que NÃO foi verificado**
- As telas novas no navegador.

### 2026-11-24 — Claude Code — Confiança da previsão no simulador

**O que a ferramenta fez**
- Voltou a aba Praças para barras, agora em reais (R$ 100 de 12 meses atrás), e corrigiu o texto do simulador para "caiu" ou "subiu" conforme o sinal.
- Explicou a faixa larga: o `erro_tipico_pct` é o MAE do XGBoost por subitem em 12 meses, e em 94% das previsões ele é maior que a variação prevista.
- Com o integrante, criou a confiança da previsão em `publicacao.prever_reajuste`, usada pelo simulador e pela Felicia:
  - "baixa" quando o erro típico passa de 2 p.p. (72 dos 377 itens no Brasil);
  - a faixa não cruza o preço atual contra a previsão;
  - com confiança baixa, a tela mostra o preço sugerido com um alerta, sem a faixa.
- Listou os itens mais estáveis e os mais voláteis, com dados reais do Supabase.

**O que foi verificado e como**
- 57 testes do backend passaram (testes escritos antes do código), e `tsc` e `eslint` ficaram limpos.

**O que NÃO foi verificado**
- A tela no navegador e a resposta da Felicia com o modelo real.

### 2026-11-24 — Claude Code — Avaliação de segurança de skills de design

**O que a ferramenta fez**
- Avaliou a segurança de duas skills de terceiros para o Claude Code: a taste-skill (tasteskill.dev) e a ui-ux-pro-max (aitmpl.com), lendo os sites, o SKILL.md, os scripts de instalação e o código das skills.
- Apontou os riscos: a taste-skill instala um hook que roda código ao fim de cada resposta; os instaladores via `npx` não fixam versão; a ui-ux-pro-max manda o agente instalar o Python com `sudo`.
- A pedido do integrante, baixou só a pasta da ui-ux-pro-max, numa pasta temporária isolada fora do projeto, sem permissão de administrador, e não a instalou.

**O que foi verificado e como**
- Buscas nos 23 CSVs e nos 3 scripts Python por instruções escondidas, segredos, acesso à rede e caracteres invisíveis não encontraram nada suspeito; os links apontam só para documentação oficial e para o Google Fonts.
- O script de busca rodou com uma consulta de teste e devolveu um design system de dashboard.

**O que NÃO foi verificado**
- Os scripts Node da taste-skill e o pacote npm `claude-code-templates`.

### 2026-11-24 — Claude Code — Instalação da skill ui-ux-pro-max e revisão visual do dashboard

**O que a ferramenta fez**
- Instalou a skill ui-ux-pro-max só neste projeto (`.claude/skills/`), copiando a versão já revisada em vez de usar o `npx`. A pedido do integrante, trocou o trecho que mandava instalar o Python com `sudo`, `brew` ou `winget` por uma regra de não instalar nada.
- Usou a skill para definir uma escala de tipos (12–32 px), contraste AA, botões de 44 px e foco visível, e aplicou isso ao dashboard num bloco de CSS no fim do `globals.css`. Manteve a paleta roxa e a fonte Geist.
- Fez o conteúdo ocupar a largura da tela (até 1760 px, com margem lateral proporcional), dividir a linha entre os cartões de indicador e esticar um painel sozinho na largura toda.
- Corrigiu problemas vistos nos prints: as abas sumiam no celular, os nomes dos setores apareciam cortados e o rodapé tinha letra de 10 px.

**O que foi verificado e como**
- Com uma conta de teste informada pelo integrante, um script local abriu o Edge sem janela, entrou no dashboard e tirou prints a 1920, 1366 e 390 px; os prints foram conferidos antes e depois de cada ajuste. A senha não foi gravada em arquivo.

**O que NÃO foi verificado**
- As abas Produtos, Praças e Relatórios por print; o modo escuro.
