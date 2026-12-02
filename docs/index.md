# InflaTrack

Plataforma de dados analítica e preditiva que responde ao pequeno e médio lojista **quanto a inflação do setor dele subiu, o que deve subir no mês seguinte e qual reajuste aplicar para não perder margem**.

Projeto Integrado da disciplina **Banco de Dados 2** — Engenharia de Software, FCTE/UnB (Squad Tio IPCA).

- **Site em produção:** [https://inflatrack.vercel.app/](https://inflatrack.vercel.app/)
- **Repositório:** [https://github.com/Bappoz/inflatrack](https://github.com/Bappoz/inflatrack)

---

## Pergunta de Gestão

> *Dado o setor, a praça e o período, qual foi a inflação acumulada dos produtos que este lojista vende — e qual o reajuste mínimo para preservar a margem?*

O catálogo completo das 11 perguntas de negócio e o status de atendimento de cada uma estão em [Consultas do Sistema](visaoGeral/consultas.md).

---

## O que a plataforma entrega hoje

| Frente | O que faz | Onde ver |
|---|---|---|
| **Ingestão e Bronze (Delta Lake)** | Coleta automatizada e idempotente das séries públicas (IPCA/INPC, PIB Brasil, Dólar, Selic, Commodities, PIB China/EUA/Rússia, Salário Mínimo, Clima INMET/Open-Meteo, ENSO NOAA) + CDC lógico do banco do lojista (sem CNPJ) | [Fontes de Dados](arquitetura/fonteDados.md), [Arquitetura Medallion](arquitetura/arquiteturaMedallion.md) |
| **Modelagem Analítica (DuckDB + dbt)** | 36 modelos entre Silver (`staging` + `intermediate` mensal), Gold (esquema estrela com SCD Tipo 2 da cesta do IPCA e do preço do lojista, macroeconomia, clima/SPI-3, ENSO e previsão mensal) e Camada Semântica (`sem_metricas_inflacao` e `sem_recomendacao_reajuste`) | [Componentes](arquitetura/componentes.md), [Dicionário de Dados](dicionario/dicionario.md) |
| **Orquestração (Dagster)** | 16 jobs, 14 agendamentos, partições por mês/ano, *retry* de rede, pool `duckdb_writer` e 12 *asset checks* de frescura/volume | [Orquestração](pipeline/orquestracao.md) |
| **Previsão de Preços (XGBoost)** | Modelo XGBoost único treinado em *walk-forward* nos 478 subitens × 17 localidades (`gold.fct_previsao_subitem`, ganho médio de +28,9% sobre a previsão ingênua) | [Avaliação em todas as praças](evidencias/e4/avaliacao_todas_pracas.md) |
| **Consumo (Metabase + Site Web + Felícia)** | Painel interno no Metabase (`serie` no Postgres local) e aplicação web pública na Vercel (Next.js 16 + FastAPI + Supabase + assistente conversacional **Felícia** via LiteLLM) | [Aplicação Web e Felícia](arquitetura/aplicacaoWeb.md), [Como publicar no site](como_rodar/publicar_site.md), [Deploy na Vercel](como_rodar/deploy_vercel.md) |

---

## Por onde começar

- **Subir o projeto do zero:** [Onboarding](visaoGeral/onboarding.md)
- **Entender a arquitetura e decisões:** [Visão Geral da Arquitetura](arquitetura/visaoGeral.md) e [ADRs](arquitetura.md)
- **Publicar dados e subir o site:** [Como publicar no site (Supabase)](como_rodar/publicar_site.md) e [Deploy na Vercel](como_rodar/deploy_vercel.md)
- **Acompanhar entregas e medições:** [Release Notes E4](evidencias/e4/release_notes.md), [Release Notes E3](evidencias/e3/release_notes.md) e [Avaliação de Modelos E4](evidencias/e4/avaliacao_modelos.md)
