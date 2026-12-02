# Análise LGPD e Proteção de Dados

Este documento registra o enquadramento do **InflaTrack** à Lei Geral de Proteção de Dados Pessoais (Lei nº 13.709/2018 — LGPD), distinguindo dados públicos estatísticos, dados pessoais de usuários/MEIs e dados comerciais sensíveis.

---

## 1. Inventário de Dados Pessoais e Sensíveis

O InflaTrack combina dois ambientes com naturezas de dados distintas:

| Ambiente / Tabela | Campos | Classificação LGPD | Por que é dado pessoal ou sensível? |
| :--- | :--- | :--- | :--- |
| **Postgres local — `public.lojista`** | `cnpj`, `nome_fantasia` | **Dado pessoal (indireto/direto para MEI)** | Embora pessoa jurídica em regra não seja titular da LGPD, o **MEI** (público-alvo central do InflaTrack) confunde-se com a pessoa física titular, e seu `nome_fantasia` frequentemente contém o nome civil do empreendedor. |
| **Postgres local — `public.produto`, `reajuste`, `reajuste_custo`, `venda_mensal`** | Preços, custos, quantidades e receita | **Dado comercial confidencial** (ligado ao `id_lojista`) | Isoladamente não identifica pessoa física, mas vinculado a um MEI revela faturamento e margem individual. |
| **Postgres local — `atacado.*`** | Preços e fornecedores de atacado | **Dado comercial confidencial** (ADR 0004) | Protegido por contrato de isolamento: nunca sai do banco relacional local. |
| **Supabase — `auth.users` e `public.users`** | `email`, `name`, `state`, `user_id` | **Dado pessoal (Art. 5º, I)** | Identifica diretamente o usuário cadastrado na plataforma web (`inflatrack.vercel.app`). |
| **Aplicação Web — `/reajuste` e `/chat` (Felícia)** | Preço digitado pelo lojista e histórico de conversa | **Dado transitório (não persistido no servidor)** | O preço informado em `/reajuste` não é gravado em banco nem registrado em log (ADR 0004). O histórico de até 10 mensagens da Felícia fica apenas no navegador do usuário e trafega em TLS apenas durante a chamada à API do modelo LLM. |
| **Séries públicas (IBGE, BCB, DIEESE, INMET, NOAA, World Bank, Alpha Vantage)** | Índices agregados e séries macro/climáticas | **Dado público / não pessoal** | Fora do escopo de proteção de dados pessoais da LGPD. |

---

## 2. Bases Legais, Finalidade e Minimização

| Tratamento | Dados envolvidos | Base legal (LGPD) | Finalidade específica |
| :--- | :--- | :--- | :--- |
| **Cadastro e autenticação na plataforma web** | `email`, `name`, `state`, `user_id` | **Execução de contrato / procedimentos preliminares** (Art. 7º, V) | Autenticar a sessão via cookies `HttpOnly`, personalizar a praça/UF padrão do dashboard e restringir acesso autenticado às rotas da API. |
| **Comparação de reajuste do lojista no ambiente local (OLTP → CDC → Gold)** | `id_lojista`, `cnpj` (pseudonimizado na saída), produtos, reajustes e vendas | **Execução de contrato** (Art. 7º, V) e **legítimo interesse** para relatórios do próprio lojista (Art. 7º, IX) | Calcular a defasagem entre o reajuste praticado pelo estabelecimento e o IPCA do subitem correspondente na sua praça. |
| **Simulação de reajuste (`/reajuste`) e chat (`/chat`)** | Preço digitado (em memória), código do subitem, UF, texto da pergunta | **Execução de contrato** (Art. 7º, V) | Responder em tempo real ao pedido explícito do usuário sem retenção no servidor. |

**Minimização aplicada na prática:**
- O cadastro web coleta apenas 3 campos de perfil (`name`, `email`, `state`) — não pede CPF, CNPJ, telefone nem endereço.
- Na saída do CDC (`src/inflatrack/cdc/transacional.py`), `COLUNAS_LOJISTA` usa **allowlist** (`id`, `codigo_localidade`, `codigo_grupo_ipca`, `criado_em`): qualquer coluna pessoal adicionada no futuro à tabela `public.lojista` fica bloqueada por padrão.
- `nome_fantasia` é descartado no CDC e nunca chega à camada Bronze.

---

## 3. Pseudonimização vs. Anonimização (Art. 13, § 4º)

Uma decisão técnica central do projeto é **não chamar de "anonimização" o que na verdade é pseudonimização**:

- No módulo [`src/inflatrack/cdc/transacional.py`](https://github.com/Bappoz/inflatrack/blob/main/src/inflatrack/cdc/transacional.py), o `cnpj` do lojista é substituído por:
  ```text
  hash_estabelecimento = HMAC-SHA256(chave = CDC_CHAVE_PSEUDONIMO, mensagem = cnpj)
  ```
- **Por que HMAC com chave secreta e não SHA-256 puro?** O espaço de CNPJs válidos no Brasil tem ordem de $10^{12}$ combinações (12 dígitos + 2 verificadores) e uma lista pública da Receita Federal; um SHA-256 sem chave seria revertido por dicionário/força bruta em minutos.
- **Por que ainda é pseudonimização (e não anonimização)?** Segundo o Art. 13, § 4º da LGPD, pseudonimização é o tratamento por meio do qual um dado perde a possibilidade de associação direta a um indivíduo, *senão pelo uso de informação adicional mantida separadamente pelo controlador*. Como o controlador detém `CDC_CHAVE_PSEUDONIMO` (e o próprio `public.lojista` no OLTP com o `id` inteiro preservado em `id_lojista`), continua sendo possível reassociar `hash_estabelecimento` ao CNPJ original. Portanto, **as tabelas analíticas com `id_lojista` e `hash_estabelecimento` continuam sujeitas à LGPD**.
- **Onde o CNPJ ainda existe em claro:** na tabela `public.lojista` e nos arquivos de WAL do PostgreSQL local (enquanto retidos pelo slot de replicação lógica).

---

## 4. Risco de Reidentificação por Cruzamento de Bases

Mesmo removendo `cnpj` e `nome_fantasia` da camada analítica, um atacante com acesso a `gold.fct_reajuste_lojista` ou `serie.fct_reajuste_lojista` poderia **reidentificar um estabelecimento por quase-identificadores** (*linkage attack*):

1. **Combinação geográfica + setorial + catálogo:** a tripla `(codigo_localidade, codigo_grupo_ipca, conjunto de subitens/nomes de produto + datas de criação)` pode ser única em praças menores ou nichos específicos.
2. **Cruzamento com bases externas:** cruzar datas e valores de reajuste ou volumes de `venda_mensal` com notas fiscais, catálogos públicos de delivery/e-commerce ou base pública de CNPJs por CNAE e município permite inferir qual loja corresponde a um `hash_estabelecimento`.

**Mitigações adotadas e planejadas:**
- **Adotada no site/Supabase:** nenhum dado de `fct_reajuste_lojista` ou `dim_produto_preco_scd2` é publicado no Supabase (`publicar_site.py` publica apenas séries oficiais do IBGE e previsões por subitem/praça).
- **Adotada no Postgres local:** o papel `lojista_app` **não tem `SELECT`** em `serie.fct_reajuste_lojista` nem em `serie.dim_produto_preco_scd2` (`migrations/0005_serie_historica.sql`) enquanto não houver RLS por estabelecimento.
- **Planejada para produção multi-tenant:** habilitar RLS por `id_lojista` em `public.*` e `serie.*` (ver [Controle de Acesso](controle_de_acesso.md)) e aplicar agregação mínima (*k-anonymity*, ex.: $k \ge 5$ estabelecimentos por célula) antes de qualquer benchmark comparativo entre lojistas.

---

## 5. Retenção, Descarte e Direito de Eliminação (Art. 18, VI)

| Dado / Camada | Retenção atual | Mecanismo de descarte |
| :--- | :--- | :--- |
| **Supabase `auth.users` e `public.users`** | Enquanto a conta estiver ativa | `DELETE` em `auth.users` propaga em cascata (`ON DELETE CASCADE`) para `public.users`. |
| **Cookies de sessão e `localStorage` do site** | Access token (~1 h), refresh token (30 dias), cache de catálogo (24 h) | Limpos em `POST /auth/logout` (revogação no Supabase + `delete_cookie` com `HttpOnly`) e limpeza de chaves `inflatrack:*` no `localStorage`. Sessão expirada (`401`) limpa os cookies automaticamente. |
| **Postgres local `public.lojista` e histórico** | Enquanto o lojista existir no banco local | `DELETE FROM public.lojista WHERE id = ...` apaga em cascata `produto`, `reajuste`, `reajuste_custo` e `venda_mensal` (as triggers insert-only bloqueiam apenas `UPDATE`, preservando `DELETE` justamente para LGPD — ver `migrations/0004`). |
| **Delta Lake CDC (`data/parquet/transacional/mudanca/`) e DuckDB** | *Append-only* sem `VACUUM` | **Lacuna conhecida documentada abaixo.** |

### Lacuna conhecida de exclusão (`DELETE`) no CDC e plano de mitigação

Na auditoria técnica do código atual (`dbt/models/intermediate/int_transacional__mensal.sql` e `src/inflatrack/cdc/transacional.py`), foram identificados dois pontos de atenção para o exercício completo do direito de eliminação no ambiente analítico local:

1. **Propagação de `DELETE` na Silver (`int_transacional__mensal.sql`):**
   - A CTE `eventos` (via `int_transacional__precos.sql`) reconhece exclusão de produto (`excluido`), mas as CTEs `vendas` (`operacao in ('r', 'I')`) e `lojistas` (`operacao in ('r', 'I', 'U')`) **não filtram eventos `operacao = 'D'`**. Se um lojista for excluído do OLTP, o evento `'D'` chega ao Delta, mas as linhas históricas já derivadas na Silver/Gold permanecem materializadas.
2. **Imutabilidade do log Delta Lake:**
   - Como `data/parquet/transacional/mudanca/` é *append-only*, eventos anteriores (`'r'`, `'I'`, `'U'`) continuam nos arquivos Parquet mesmo após a gravação de um evento `'D'`.

**Plano de mitigação definido para evolução de produção:**
1. **Curto prazo (Silver/Gold):** considerar `operacao = 'D'` nas CTEs `lojistas` e `vendas` de `int_transacional__mensal.sql`, suprimindo da Gold e de `serie.*` qualquer lojista com evento de exclusão registrado.
2. **Médio prazo (Delta Lake):** adotar chave de pseudonimização por estabelecimento (*crypto-shredding*) ou rotina periódica de expurgo (`DELETE` no Delta + `VACUUM` após janela de retenção de auditoria) para cumprir pedidos formais de eliminação no Lakehouse.
3. **LLM externo (Felícia):** ao enviar perguntas ao provedor de IA (`LITELLM_PROXY_URL` / `LITELLM_API_KEY`, modelo padrão `gpt-5.4-mini`), instruir na interface que o usuário não digite dados pessoais sensíveis (CPF, CNPJ, telefone) no chat; o backend não anexa e-mail nem nome do usuário no prompt enviado ao modelo.
