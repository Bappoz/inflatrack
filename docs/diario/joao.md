# Diário de bordo — João Pedro Lopes da Cruz

## Semana de 2026-09-14 a 2026-09-28 (Entrega 1)

**O que medi**

- A primeira carga de amostra do IPCA no Postgres gravou 64.860 linhas do agregado 7060 (mai–jul/2026). Conferi a carga manualmente contra a API.
- Antes de decidir quantos arquivos DuckDB usar, medi as duas fontes que eu tinha: 26.781 cotações de commodities em 9 séries e 2.806 valores do PIB setorial em 23 setores ([ADR 0002](../adr/0002-duckdb-unico.md)).

**O que me surpreendeu**

- O `D4C` que o SIDRA devolve nos valores é o id interno da categoria, e não o código da cesta que gravamos em `classificacao`. Os dois só batiam por acaso no índice geral, então a FK quebrava a partir da segunda categoria.
- `LIKE ... INCLUDING DEFAULTS` não copia a coluna `identity` para a tabela temporária da carga.

**O que decidi**

- Usar um só arquivo DuckDB para todas as fontes analíticas, com prefixo por fonte. A pergunta do projeto cruza fontes, e com dois arquivos esse cruzamento precisaria de `ATTACH` em cada sessão ([ADR 0002](../adr/0002-duckdb-unico.md)).
- Organizar o site da documentação em arquitetura, dicionário de dados e pipeline, para que cada fonte tenha uma página própria.

---

## Semana de 2026-10-06 a 2026-10-14 (Entrega 2)

**O que medi**

- PIB (SIDRA 1846): 2.806 linhas em Delta, de 1996T1 a 2026T2, com 23 setores em cada um dos 122 trimestres e nenhum faltando. Reler a série inteira custa 32 requisições e cerca de 10 s ([evidência](../evidencias/e2/pib.md)).
- Commodities (Alpha Vantage): 31.880 linhas em 9 séries. Das 25 requisições diárias permitidas, as duas execuções completas gastaram 18 ([evidência](../evidencias/e2/commodities.md)).
- Na reexecução, o hash evitou gravar 31 de 31 respostas do PIB e 9 de 9 das commodities. A medição foi feita num dia só, e não numa semana.
- O zstd ocupa de 40% a 45% menos que o snappy nas tabelas de respostas, com o mesmo tempo de leitura.

**O que me surpreendeu**

- O caminho antigo das commodities descartava 5.069 datas com `"."`. Sem elas, sobram 26.781 linhas com preço, exatamente o número do plano.
- O WTI tem um preço negativo real: −36,98 dólares em 2020-04-20.
- Em 13/10, a última data do WTI era 06/10 (7 dias de atraso), e a das séries mensais era 01/07 (3 meses). O freshness de D+2 do plano não se sustenta para energia.
- A primeira ingestão depois da importação gravou 31 respostas novas sem acrescentar nenhuma linha. O ingestor antigo tinha regravado o JSON, então o hash era outro, mas os valores eram os mesmos.

**O que decidi**

- Reler a série inteira do PIB a cada execução, e não só o ano corrente e o anterior, como propunha o plano. Assim a revisão anual das Contas Nacionais, que pode alcançar anos mais antigos, também é capturada.
- Gravar a revisão de um trimestre como linha nova, sem apagar a anterior.
- Substituir a partição do símbolo das commodities quando a resposta muda. A API devolve a série inteira a cada chamada.
- Fazer o ingestor falhar com código 1 em qualquer erro da Alpha Vantage, inclusive o status 200 com cota esgotada. Antes o erro era só registrado no log, e a execução terminava com sucesso.
- Manter o WTI negativo na Bronze. O teste de distribuição do dbt deve tratar esse caso, em vez de descartá-lo.

---

## Semana de 2026-10-27 a 2026-11-05 (Entrega 3)

**O que medi**

- Retry: num SIDRA falso que devolve HTTP 503 no primeiro pedido, o Dagster tentou de novo uma vez e terminou com sucesso, com 46 linhas na Bronze ([evidência](../evidencias/e3/dagster_recuperacao.md)).
- Backfill de 2025 a 2026: uma execução só, 138 linhas lidas e 0 novas, porque o IBGE não revisou nada entre uma coleta e outra.
- Queda de dependência: movi a pasta Delta do PIB, com 97 arquivos. O loader falhou e o dbt não rodou. `bronze.pib_valor` continuou com 2.806 linhas e `silver.int_pib__mensal` com 8.510. Quando restaurei a pasta, os hashes dos 97 arquivos eram os mesmos, e a nova execução terminou com 8 asset checks aprovados.

**O que me surpreendeu**

- Uma conexão do Metabase aberta no arquivo DuckDB, mesmo somente leitura, faz o dbt e os loaders falharem com "arquivo já está sendo usado por outro processo".
- A versão gratuita do Metabase não exporta dashboards.
- O backfill do IPCA só dava erro na última partição, que era o mês que o IBGE ainda não tinha publicado.

**O que decidi**

- O Metabase lê só o Postgres (schema `serie`), e o contêiner dele nem monta a pasta do DuckDB. A Gold é copiada para `serie` com o ativo `serie_postgres`.
- O painel fica no Git: `scripts/metabase_painel.py` recria tudo pela API a partir dos SQLs versionados.
- Particionar o PIB por ano, com `BackfillPolicy.single_run`. O ingestor já fazia uma requisição por ano, então o número de chamadas continua o mesmo.
- Deixar as commodities sem retry, porque cada coleta gasta 9 das 25 requisições do dia.
- No backfill, pular com aviso o período que ainda não foi divulgado e materializar só o que veio. A partição pulada fica pendente até sair.

---

## Semana de 2026-11-10 a 2026-11-12 (Entrega 3, clima)

**O que medi**

- A primeira coleta do BDMEP, de 2006 a 2026, levou 10 min 37 s e trouxe 105.091 leituras diárias. Depois da correção do parser, `silver.stg_clima__medicao_diaria` ficou com 110.687 dias de 16 estações, e a coleta seguinte levou 12 s, sem nenhum download ([evidência](../evidencias/e3/clima_bdmep.md)).
- Em Brasília, de nov/2025 a out/2026, a temperatura do Open-Meteo ficou de 0,1 a 0,7 °C acima da medida pelo INMET. A chuva divergiu muito: em nov/2025, 275 mm medidos contra 134 mm do modelo.
- Conferências de sanidade: São Paulo em set/2024 tem anomalia de +3,0 °C e −57 mm de chuva, e Unaí no mesmo mês tem SPI-3 de −3,0 (seca extrema).
- O slot do CDC foi invalidado em 11/11. Cada cópia da Gold para `serie` gerava cerca de 1 GB de WAL. Com as tabelas `UNLOGGED`, uma cópia passou a gerar 250 kB.

**O que me surpreendeu**

- A rota de medições diárias da API do INMET responde 404. Só os pacotes anuais do portal funcionam.
- No pacote de 2019, os acentos do cabeçalho viraram `?`, e o parser leu a linha de fundação da estação como cabeçalho.
- As estações de Recife e Fortaleza pararam: Recife não está nos pacotes de 2024 e 2025.
- O slot do CDC retém WAL do servidor inteiro, e não só das tabelas publicadas. Como ele só avançava quando chegava mudança do lojista, as cópias da Gold encheram o limite.
- Com as 11 fontes começando juntas, o Windows matou processos do Dagster antes de qualquer código da fonte rodar.

**O que decidi**

- Trocar a fonte das medições pelos pacotes anuais do BDMEP. A coleta faz um HEAD por ano e só baixa o pacote que mudou.
- Cobrir os dias que o INMET ainda não publicou com o Open-Meteo, em tabela separada. O dado oficial sempre vence, e o `mes_fechado` tira esses meses do treino.
- Deixar Fortaleza e Recife sem valor na Gold (`cobertura_dias = 0`), sem preencher o buraco. A troca de estação fica para a Squad decidir.
- Fazer cada captura do CDC avançar o slot até o LSN do início, mesmo sem mensagem.
- Ligar `run_retries` só para processo que morreu, e não para erro de passo, para não gastar a cota das commodities.

---

## Semana de 2026-11-17 a 2026-11-19 (Entrega 4, modelos)

**O que medi**

- Primeira avaliação, com 45 subitens do Brasil e walk-forward de 36 meses (1.620 previsões por modelo): o XGBoost sem clima errou 1,734 p.p. de MAE, 21,5% melhor que repetir o mês anterior (2,209) ([evidência](../evidencias/e4/avaliacao_modelos.md)).
- Avaliação ampliada, com 478 subitens em 17 localidades (6.509 séries): o XGBoost único ficou 28,9% melhor que a ingênua, e ganhou de 25% a 31% em cada localidade ([evidência](../evidencias/e4/avaliacao_todas_pracas.md)).
- Nos 12 meses que ela não viu, a escolha por subitem ficou 30,7% melhor que a ingênua, contra 29,9% do XGBoost sozinho.

**O que me surpreendeu**

- O clima piorou o XGBoost: o MAE foi de 1,73 para 1,79 p.p.
- Lidas pelo nível, as regressões linear e logarítmica erraram cerca de 6 p.p., porque puxam o índice de volta para a reta. Lidas pela tendência, ficaram perto da ingênua.
- O XGBoost perdeu para a ingênua em 6 dos 45 subitens: arroz, café, feijão carioca, os dois açúcares e margarina. São produtos que seguem safra, câmbio e cotação internacional.
- Com todos os subitens, as regressões pela tendência melhoraram muito (+26% e +23%), porque serviços e preços administrados variam de forma regular.

**O que decidi**

- Usar o XGBoost fixo em todas as praças. A escolha por subitem ganha só cerca de 1% sobre ele, e o RMSE fica um pouco pior.
- Deixar o clima fora do modelo de aplicação até ele ser testado com defasagens mais longas.
- Guardar os preços de atacadista só no Postgres (schema `atacado`), fora do CDC e das camadas Bronze, Silver e Gold ([ADR 0004](../adr/0004-preco-produto-so-relacional.md)). O importador recusa preço ambíguo.

---

## Semana de 2026-11-24 a 2026-11-26 (Entrega 4, site)

**O que medi**

- O `dashboard_job` parecia travado, mas o arquivo DuckDB estava livre. A única vaga do pool `duckdb_writer` estava presa com um passo que tinha morrido e continuava como STARTED.

**O que me surpreendeu**

- O pooler do Supabase (porta 6543) não aceita prepared statements.
- O `google-adk` e o `litellm` eram os pacotes mais pesados do backend, e só serviam para a Felicia chamar o modelo.

**O que decidi**

- O site e a Felicia leem só o Supabase. O pipeline publica no fim do `dashboard_job`, por localidade, e recusa publicação vazia.
- A Felicia chama o proxy do LiteLLM direto, com no máximo 5 rodadas de ferramentas. O histórico fica no navegador (até 10 mensagens), e não numa sessão no servidor.
- A API passa a ficar sob `/api`, com a configuração de deploy da Vercel no repositório.
