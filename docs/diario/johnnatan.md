# Diário de bordo — Johnnatan de Salles Sanches

## Semana de 2026-09-22 a 2026-09-28 (Entrega 1)

**O que medi**

- A página do DIEESE continha 420 linhas para a série de salário mínimo nominal e necessário.
- A consulta ao catálogo do INMET retornou 673 estações com metadados e geolocalização.

**O que me surpreendeu**

- A fonte do DIEESE era uma tabela HTML codificada em `ISO-8859-1`, enquanto o catálogo do INMET era uma resposta JSON. Foi preciso tratar formatos e codificações diferentes desde a caracterização das fontes.
- A listagem de estações do INMET funcionava sem token, mas isso não significava que a rota de medições diárias estivesse disponível.

**O que decidi**

- Documentar primeiro os fluxos e os esquemas físicos do salário mínimo e do clima, deixando a ingestão contínua de medições para uma etapa posterior, depois de validar a fonte.
- Separar a documentação por fonte, com dicionários de dados e exemplos de consulta para salário mínimo e clima.

---

## Semana de 2026-10-06 a 2026-10-13 (Entrega 2)

**O que medi**

- Implementei tabelas Bronze em Delta para o salário mínimo e o cadastro de estações do INMET, preservando respostas brutas e dados tipados.
- A segunda execução das ingestões não acrescentou linhas duplicadas. Os testes das duas fontes chegaram a 78 testes aprovados no total, incluindo os novos casos de parsing e gravação.
- A carga no DuckDB passou a suportar os modos de substituição e somente acréscimo, e os assets das duas fontes foram isolados no Dagster.

**O que me surpreendeu**

- A rota de medições `estacao/diaria` do INMET respondia HTTP 404, e o wrapper comunitário `inmetpy` estava descontinuado. O catálogo de estações, por si só, não resolvia a coleta histórica do clima.
- Os valores padrão usados pelo código antigo para tipo e situação da estação podiam transformar ausência de informação em dado aparentemente válido.

**O que decidi**

- Gravar a resposta bruta com hash e manter tabelas extraídas separadas, para permitir auditoria e reprocessamento sem duplicar os dados.
- Manter os valores ausentes como nulos, sem inventar estado operacional ou tipo de estação, e investigar o BDMEP como alternativa para as medições históricas.

---

## Semana de 2026-10-26 a 2026-11-12 (Entrega 3)

**O que medi**

- A carga histórica inicial pelo BDMEP processou 21 anos e gerou 110.687 registros diários de 16 estações, de 2006-01-01 a 2026-10-31. A Gold mensal resultou em 3.881 linhas para 16 praças, de janeiro de 2006 a outubro de 2026.
- Depois da ampliação para 30 estações, a Bronze chegou a 207.062 leituras diárias. A Gold passou a incluir 14 polos agrícolas; a cobertura média observada foi de 0,82 a 1,00 conforme o polo.
- O salário mínimo também ganhou modelo Silver mensal. Na validação registrada para a etapa, o `dbt build` completo passou com 277 testes e nenhum erro.
- O materializado do clima validou casos de sanidade como a anomalia de temperatura de +3,0 °C em São Paulo em setembro de 2024 e o SPI-3 de −3,0 em Unaí no mesmo mês. Os detalhes e as execuções estão na [evidência do clima pelo BDMEP](../evidencias/e3/clima_bdmep.md).

**O que me surpreendeu**

- Os arquivos anuais do BDMEP variavam de formato. Em 2019, caracteres corrompidos no cabeçalho fizeram a primeira leitura falhar; o parser precisou exigir todas as colunas esperadas.
- `0.0 °C` é uma medição válida, não ausência. A conversão de zeros e sentinelas precisava distinguir zero real de leitura faltante.
- O Open-Meteo ajudou a cobrir o atraso de publicação do BDMEP, mas é um modelo em grade, não uma estação. Em Brasília, a chuva modelada chegou a 134 mm contra 275 mm medidos em novembro de 2025.

**O que decidi**

- Usar os pacotes anuais do BDMEP como fonte oficial de medições e manter o Open-Meteo em uma série provisória separada. Quando houver medição oficial, ela prevalece; o provisório não deve sobrescrever nem se passar por observado.
- Calcular anomalias mensais com histórico anterior e manter defasagens de calendário para representar efeitos do clima nos alimentos, sem preencher lacunas com valores inventados.
- Acrescentar polos agrícolas, SPI-3 e RONI para complementar a leitura do clima e do ENSO, registrando limites de cobertura em vez de ocultá-los.

---

## Semana de 2026-11-09 a 2026-11-22 (Entrega 4)

**O que medi**

- O cadastro conectado ao Supabase Auth teve três testes de backend para o fluxo inicial; as mudanças posteriores de sessão, dashboard e estado de residência ampliaram a validação para 12 e 13 testes, respectivamente.
- Na carga focada do dashboard, quatro tabelas foram publicadas no schema `serie`, incluindo 1.662.001 linhas em `serie.fct_inflacao_mensal`. O build dbt direcionado passou em 71 testes e a execução Dagster passou em 65 checks.
- O frontend passou por lint e build de produção nos fluxos registrados; login e cadastro foram verificados com respostas simuladas, não com uma conta real do Supabase.

**O que me surpreendeu**

- Uma tela navegável e testes com autenticação simulada não comprovam que o fluxo remoto está pronto: o cadastro real, a entrega de e-mail e a aplicação de migrations no Supabase ainda dependem de validação no projeto remoto.
- Restringir o dashboard exigiu tratar sessão, renovação de cookies e acesso anônimo no backend, além de apenas esconder ou mostrar páginas no frontend.

**O que decidi**

- Encaminhar o cadastro e o login pelo backend FastAPI, manter a sessão em cookies `HttpOnly` e proteger as rotas que dependem de autenticação.
- Validar credenciais e cenários de sessão com testes simulados e documentar explicitamente o que ainda precisa de conferência no Supabase real.
- Incluir a UF no cadastro para dar contexto regional à experiência, validando a sigla também no backend.

---

## Balanço do semestre

Comecei caracterizando duas fontes pouco homogêneas: uma tabela HTML do DIEESE e um catálogo do INMET. O trabalho evoluiu de documentação e ingestões em Delta para um pipeline climático histórico, modelos mensais e uma integração web com autenticação. A principal lição foi separar dado observado de estimativa e distinguir o que os testes locais comprovam do que ainda depende de validação nas integrações reais.
