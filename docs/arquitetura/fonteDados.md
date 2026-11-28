# Catálogo de Fontes de Dados

Todas as fontes externas e bases internas que alimentam o InflaTrack:

| Nome | Origem / Tipo | Descrição |
|---|---|---|
| [SIDRA (IPCA e INPC)](../fontes/sidra.md) | IBGE — API REST | Séries temporais oficiais dos índices de inflação (agregados 2938, 1419, 7060, 7063 e 1737), com variações mensais, acumuladas em 12 meses, pesos e número-índice por categoria e 17 localidades. É o alvo do produto e do modelo preditivo. |
| [Commodities e Energia](../fontes/commodities.md) | Alpha Vantage — API REST | Séries históricas de energia (Petróleo WTI, Brent, Gás Natural — diárias) e agrícolas/índice global (Trigo, Milho, Algodão, Açúcar, Café, `ALL_COMMODITIES` — mensais). |
| [Dólar Comercial](../fontes/dolar.md) | Banco Central — Olinda/PTAX | Cotação diária (dias úteis) de compra e venda do dólar americano. Usada para estimar repasse cambial e compor a Gold macroeconômica. |
| [Taxa SELIC](../fontes/selic.md) | Banco Central — SGS série 11 | Taxa Selic efetiva diária (% ao dia, dias úteis). Usada para custo de oportunidade, política monetária e juro real de 12 meses. |
| [PIB e Setores (SIDRA 1846)](../fontes/pib.md) | IBGE — Contas Nacionais Trimestrais | PIB a preços correntes, valor adicionado por atividade (agropecuária, indústria, comércio, transporte, energia, serviços) e componentes da demanda, trimestral desde 1996 (Brasil). |
| [PIB da China](../fontes/pib_china.md) | World Bank — API REST | Crescimento real anual e PIB nominal em USD da China (`CHN`), como indicador antecedente de demanda global por commodities. |
| [PIB dos EUA](../fontes/pib_usa.md) | World Bank — API REST | Crescimento real anual e PIB nominal em USD dos Estados Unidos (`USA`), como referência de atividade global e pressão cambial. |
| [PIB da Rússia](../fontes/pib_russia.md) | World Bank — API REST | Crescimento real anual e PIB nominal em USD da Rússia (`RUS`), como contexto de oferta global de energia e grãos/fertilizantes. |
| [Salário Mínimo](../fontes/salario_minimo.md) | DIEESE — HTML | Série mensal desde jul/1994 do salário mínimo nominal vigente e do salário mínimo necessário, cruzada com o IPCA para medir ganho real e poder de compra. |
| [Dados do Clima (INMET + Open-Meteo)](../fontes/clima.md) | INMET (API + BDMEP) e Open-Meteo | Catálogo de estações e medições diárias desde 2006 (temperatura, precipitação e umidade) para praças do IPCA e 14 polos agrícolas, com cálculo de anomalias e SPI-3. O Open-Meteo (CC BY 4.0) cobre provisoriamente os dias que o INMET ainda não publicou. |
| [El Niño / La Niña (RONI)](../fontes/enso.md) | NOAA (CPC) — texto | Índice RONI mensal desde 1950 para fases de El Niño e La Niña no Pacífico equatorial, sinal antecedente de choques em safras. |
| [Transacional (Lojista)](../dicionario/transacional.md) | PostgreSQL local (`public`, via CDC) | Cadastro, produtos, reajustes, custos e vendas mensais do lojista, capturados por CDC lógico (`pgoutput`) com pseudonimização HMAC do CNPJ (LGPD). |
| [Preços de Atacadista](../dicionario/atacado.md) | CSV → PostgreSQL local (`atacado`) | Tabelas de preços de atacadistas (hoje exemplo fictício) mantidas exclusivamente no banco relacional, sem passar pela Bronze/Silver/Gold ([ADR 0004](../adr/0004-preco-produto-so-relacional.md)). |
