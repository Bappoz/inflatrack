# 0004 — Preço de produto fica só no banco relacional

- **Status:** aceito e implementado (migration `0007_preco_atacadista.sql`)
- **Data:** 2026-11-19
- **Revisado em:** 2026-12-01
- **Decisores:** Squad InflaTrack

## Contexto

O modelo preditivo da E4 deve ajudar o lojista a decidir o reajuste do preço de venda para
acompanhar a variação dos seus custos. O custo do lojista é o preço que ele paga no atacado, e o
projeto não tinha nenhuma base com esses preços.

O PR #21 propôs a Cesta Básica do PROCON como essa base, pelo caminho das fontes analíticas:
Raw, Bronze em Delta, DuckDB, `stg`/`int` no dbt e uma fato na Gold. Dois problemas:

- a Squad decidiu que **preço de produto não passa pelas camadas Bronze, Silver e Gold**: ele fica
  só no banco relacional;
- o PROCON não publica preços como dado aberto. Há só relatórios em PDF ou DOCX por órgão (o
  Procon-SP traz, em convênio com o DIEESE, o preço de parte dos 39 produtos em gráficos e texto),
  e o CSV que o PR esperava não existe.

## Abordagens consideradas

1. **Atacadista simulado com histórico desde 2006**, gerado a partir do subitem do IPCA. Descartada:
   o modelo só reaprenderia a fórmula usada para gerar os dados.
2. **Coleta real a partir de agora** (loja online de um atacadista ou preço por nota fiscal).
   Descartada para a E4: sem histórico, não há o que treinar até a entrega. Fica como evolução.
3. **Escolhida: alvo real com tradução em R$.** O modelo aprende a variação do subitem do IPCA,
   real e com histórico desde 2006 na Gold. O Postgres guarda o preço de cada produto no
   atacadista. Na recomendação, o percentual previsto vira valor:
   `custo_previsto = preco_atual × (1 + variacao_prevista_do_subitem)`.

## Decisão

1. Preços de atacadista ficam no schema `atacado` do Postgres (`fornecedor`, `produto`, `preco`
   insert-only e a visão `preco_atual`), ligados ao subitem do IPCA pela mesma FK de
   `public.produto`.
2. Nenhuma tabela de `atacado` entra na publicação `inflatrack_cdc`, e nenhum código de `dbt/`,
   `src/inflatrack/bronze/`, `src/inflatrack/loaders/`, `src/inflatrack/cdc/` ou
   `src/inflatrack/reverse_etl/` cita o schema.
   `tests/unit/test_regra_preco_relacional.py` e `tests/integration/test_atacado_schema.py`
   guardam as duas regras.
3. A carga é `inflatrack.atacado.importar_tabela`: lê o CSV e grava direto no Postgres, sem Raw
   nem Delta. Roda pelo `atacado_job` do Dagster (diário, e dentro do `popular_banco_job`, depois
   do `ipca_job`) ou por `just atacado-importar`. O ativo `atacado_postgres` não tem dependentes
   nem entra no `analitico_job`; `tests/orchestration/test_atacado.py` guarda isso.
4. Enquanto não houver coleta real, a base tem um atacadista **fictício** (`ficticio = true`),
   como o lojista de demonstração.

## Medição e Evidência

Esta decisão é orientada por **restrição real de disponibilidade de dado e risco de vazamento de informação comercial**, não por latência de consulta — e foi verificada por três evidências reproduzíveis no repositório:

1. **Auditoria de fonte (PROCON / PR #21):** verificação empírica mostrou que o PROCON não disponibiliza série histórica aberta em CSV (apenas relatórios PDF/DOCX), inviabilizando ingestão reproduzível em máquina limpa.
2. **Qualidade do alvo real (IPCA por subitem):** no *walk-forward* de 36 meses em **478 subitens × 17 localidades** (`notebooks/avaliacao_todas_pracas.ipynb`, [evidência E4](../evidencias/e4/avaliacao_todas_pracas.md)), treinar o XGBoost sobre a variação oficial do subitem do IPCA reduziu o MAE em **+28,9%** (de 2,389 para 1,699 p.p.) sem depender de histórico sintético de preços.
3. **Verificação automática de fronteira:** `tests/unit/test_regra_preco_relacional.py`, `tests/integration/test_atacado_schema.py`, `tests/orchestration/test_atacado.py` e `tests/unit/test_publicar_site.py` garantem continuamente que nenhuma tabela de `atacado` nem coluna `preco`/`custo` cruza para Delta, DuckDB, dbt ou Supabase.

## Consequências

**O que ganhamos:**
- Isolamento estrito de dados comerciais sensíveis (preços de fornecedores e preços digitados pelo lojista no simulador web), reduzindo superfície de risco na LGPD e em acordos comerciais.
- Modelo preditivo treinado 100% sobre histórico real oficial (IPCA 2006–2026), sem risco de overfitting em dados sintéticos.

**O que perdemos:**
- O preço do atacadista não tem histórico analítico nem linhagem no dbt; quem precisar dele lê o Postgres diretamente (`atacado.preco_atual`), e o modelo não captura desvios específicos de um único fornecedor que descolarem do IPCA da praça.
- O código de predição/simulação traduz percentual em R$ apenas na camada de consumo (`preco_atual × (1 + variacao_prevista)`), em vez de prever diretamente o preço absoluto em reais.
- Os preços do **lojista** (`public.produto`, `reajuste`, `reajuste_custo`) continuam saindo pelo CDC para a Bronze, como definido na E3 ([ADR 0005](0005-cdc-vs-lote.md)). Esta decisão não muda esse caminho; se a regra também valer para eles, isso exige um ADR próprio.

**O que se torna irreversível (ou custo de reversão):**
- Nenhuma perda de dado na origem: `atacado.preco` é *insert-only* com `vigente_desde`, então todo o histórico futuro de preços reais importados fica preservado no Postgres. Caso a Squad decida levar preços reais ao Lakehouse no futuro, bastará incluir `atacado` na publicação CDC ou criar um loader dedicado e remover a guarda em `test_regra_preco_relacional.py`.

## Gatilho de revisão

Revisar esta decisão quando houver **coleta automatizada real de preços de atacadistas ou notas fiscais** com:

- Histórico contínuo de pelo menos **12 meses reais** (`ficticio = false`);
- Cobertura mínima de **100 produtos pareados** a subitens do IPCA; e
- Contrato explícito de confidencialidade/anonimização autorizando o uso desses preços no treinamento analítico para testar se prever em R$ supera o MAE atual do modelo sobre variação do IPCA (**1,699 p.p.**).
