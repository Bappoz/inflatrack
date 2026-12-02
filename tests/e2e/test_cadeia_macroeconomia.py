"""Ponta a ponta (Nível 5): das APIs do BCB até a vitrine do painel, com o código real.

A cadeia percorre, sem simular nenhuma etapa das fontes macroeconômicas:

    Boletins/taxas da fixture -> Bronze Delta -> loaders -> bronze.* no DuckDB
        -> dbt (Staging, Intermediate e Gold) -> cópia para o Postgres -> consulta analítica

Só o IPCA é sintético: ``gold.fct_inflacao_mensal`` e ``gold.dim_calendario`` entram prontos,
com taxa conhecida, para que o resultado do dbt (juro real e Selic 12m) possa ser conferido contra
a conta analítica feita aqui em Python (o oráculo), fora do SQL.

O dbt roda no arquivo temporário (``DBT_DUCKDB_PATH``) e escreve o ``target`` numa pasta
temporária, para não tocar no ``target/manifest.json`` que os testes do Dagster leem.
O teste da cópia para o Postgres usa um schema temporário e é pulado sem o Postgres no ar.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import uuid
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path

import duckdb
import psycopg
import pytest

from inflatrack.bronze import dolar, selic
from inflatrack.common.db import dsn_do_ambiente
from inflatrack.loaders import load_dolar, load_selic
from inflatrack.reverse_etl import exportar_serie

RAIZ = Path(__file__).resolve().parents[2]

IPCA_12M_PCT = Decimal("4.5000")


def _gerar_payloads_macro() -> tuple[
    str, str, dict[date, list[float]], dict[date, float], dict[date, list[float]]
]:
    """Gera payloads determinísticos de 14 meses (jan/2024 a fev/2025) para Dólar e Selic."""
    inicio = date(2024, 1, 1)
    fim = date(2025, 2, 28)

    dolar_boletins = []
    selic_registros = []

    dolar_por_mes: dict[date, list[float]] = {}
    fechamento_por_mes: dict[date, float] = {}
    selic_por_mes: dict[date, list[float]] = {}

    atual = inicio
    while atual <= fim:
        if atual.weekday() < 5:  # dias úteis
            mes_ref = date(atual.year, atual.month, 1)

            base = 5.0 + (atual.year - 2024) * 0.4 + (atual.month - 1) * 0.03
            dia_oscilacao = (atual.day % 7) * 0.005
            venda = round(base + dia_oscilacao, 4)
            compra = round(venda - 0.0050, 4)

            dolar_por_mes.setdefault(mes_ref, []).append(venda)
            fechamento_por_mes[mes_ref] = venda

            # 3 boletins intradiários: Abertura, Intermediário e Fechamento PTAX
            dolar_boletins.append(
                {
                    "cotacaoCompra": round(compra - 0.002, 4),
                    "cotacaoVenda": round(venda - 0.002, 4),
                    "dataHoraCotacao": f"{atual.isoformat()} 10:00:00.000",
                    "tipoBoletim": "Abertura",
                }
            )
            dolar_boletins.append(
                {
                    "cotacaoCompra": round(compra - 0.001, 4),
                    "cotacaoVenda": round(venda - 0.001, 4),
                    "dataHoraCotacao": f"{atual.isoformat()} 11:30:00.000",
                    "tipoBoletim": "Intermediário",
                }
            )
            dolar_boletins.append(
                {
                    "cotacaoCompra": compra,
                    "cotacaoVenda": venda,
                    "dataHoraCotacao": f"{atual.isoformat()} 13:00:00.000",
                    "tipoBoletim": "Fechamento PTAX",
                }
            )

            # Selic diária (~0.0425% a 0.0445% ao dia)
            taxa_dia = 0.0425 + (atual.month % 3) * 0.001
            selic_por_mes.setdefault(mes_ref, []).append(taxa_dia)
            selic_registros.append(
                {
                    "data": atual.strftime("%d/%m/%Y"),
                    "valor": f"{taxa_dia:.6f}",
                }
            )

        atual += timedelta(days=1)

    corpo_dolar = json.dumps({"value": dolar_boletins})
    corpo_selic = json.dumps(selic_registros)

    return corpo_dolar, corpo_selic, dolar_por_mes, fechamento_por_mes, selic_por_mes


@pytest.fixture(scope="module")
def macro_dados():
    """Gera os dados e oráculos uma única vez para o módulo."""
    return _gerar_payloads_macro()


@pytest.fixture(scope="module")
def gold(tmp_path_factory, macro_dados) -> tuple[Path, dict, dict, dict]:
    """Executa a cadeia inteira de Macroeconomia e entrega o DuckDB com a Gold pronta."""
    corpo_dolar, corpo_selic, dolar_mes, fechamento_mes, selic_mes = macro_dados
    pasta = tmp_path_factory.mktemp("cadeia_macro")
    banco = pasta / "analitico.duckdb"

    # 1. Bronze Delta Lake imutável
    delta_dolar = pasta / "dolar"
    delta_selic = pasta / "selic"
    dolar.gravar(delta_dolar, requisicao="teste_e2e_macro", corpo=corpo_dolar)
    selic.gravar(delta_selic, requisicao="teste_e2e_macro", corpo=corpo_selic)

    # 2. Carregadores no DuckDB analítico (Bronze)
    with duckdb.connect(str(banco)) as con:
        linhas_dolar = load_dolar.carregar_bronze(con, delta_dolar)
        linhas_selic = load_selic.carregar_bronze(con, delta_selic)
        assert linhas_dolar > 0
        assert linhas_selic > 0

        # 3. Injetar dim_calendario e fct_inflacao_mensal sintéticos
        con.execute("CREATE SCHEMA IF NOT EXISTS gold")
        con.execute(
            "CREATE TABLE gold.dim_calendario AS SELECT mes_referencia FROM "
            "(SELECT unnest(generate_series("
            "DATE '2024-01-01', DATE '2025-02-01', INTERVAL 1 MONTH))::date "
            "AS mes_referencia)"
        )
        con.execute(
            "CREATE TABLE gold.fct_inflacao_mensal (indice VARCHAR, nivel_categoria VARCHAR, "
            "codigo_localidade INTEGER, mes_referencia DATE, numero_indice DOUBLE, "
            "variacao_acum_12m_pct DOUBLE)"
        )
        for mes in sorted(dolar_mes.keys()):
            con.execute(
                "INSERT INTO gold.fct_inflacao_mensal VALUES ('IPCA', 'geral', 1, ?, 1000.0, ?)",
                [mes, float(IPCA_12M_PCT)],
            )

    # 4. Executar dbt build para os modelos Staging, Intermediate e Gold de Macroeconomia
    resultado = subprocess.run(
        [
            sys.executable,
            "-c",
            "from dbt.cli.main import cli; cli()",
            "build",
            "--project-dir",
            str(RAIZ),
            "--profiles-dir",
            str(RAIZ),
            "--target-path",
            str(pasta / "dbt_target"),
            "--log-path",
            str(pasta / "dbt_logs"),
            "--select",
            "stg_dolar__cotacao_diaria",
            "stg_selic__taxa_diaria",
            "int_macroeconomia__mensal",
            "fct_macroeconomia_mensal",
        ],
        env={**os.environ, "DBT_DUCKDB_PATH": str(banco)},
        capture_output=True,
        text=True,
        check=False,
    )
    assert resultado.returncode == 0, resultado.stdout[-3000:]
    return banco, dolar_mes, fechamento_mes, selic_mes


def _linha(banco: Path, mes: date) -> dict:
    with duckdb.connect(str(banco), read_only=True) as con:
        cursor = con.execute(
            "SELECT * FROM gold.fct_macroeconomia_mensal WHERE mes_referencia = ?", [mes]
        )
        colunas = [c[0] for c in cursor.description]
        linha = cursor.fetchone()
        assert linha is not None, f"Mês {mes} não encontrado em gold.fct_macroeconomia_mensal"
        return dict(zip(colunas, linha, strict=True))


def test_a_gold_tem_todos_os_meses_esperados(gold) -> None:
    banco, dolar_mes, _, _ = gold
    meses_esperados = sorted(dolar_mes.keys())
    with duckdb.connect(str(banco), read_only=True) as con:
        total, primeiro, ultimo = con.execute(
            "SELECT count(*), min(mes_referencia), max(mes_referencia) "
            "FROM gold.fct_macroeconomia_mensal"
        ).fetchone()

    assert total == len(meses_esperados)
    assert (primeiro, ultimo) == (meses_esperados[0], meses_esperados[-1])


def test_dolar_media_e_fechamento_batem_com_oraculo(gold) -> None:
    banco, dolar_mes, fechamento_mes, _ = gold
    for mes, cotacoes in dolar_mes.items():
        linha = _linha(banco, mes)
        media_esperada = sum(cotacoes) / len(cotacoes)
        fechamento_esperado = fechamento_mes[mes]

        assert float(linha["dolar_media"]) == pytest.approx(media_esperada, abs=1e-4)
        assert float(linha["dolar_fechamento"]) == pytest.approx(fechamento_esperado, abs=1e-4)


def test_selic_acumulada_mensal_bate_com_capitalizacao_composta(gold) -> None:
    banco, _, _, selic_mes = gold
    for mes, taxas in selic_mes.items():
        linha = _linha(banco, mes)
        # Capitalização composta exata: prod(1 + taxa/100) - 1
        fator_composto = 1.0
        for t in taxas:
            fator_composto *= 1.0 + (t / 100.0)
        selic_mes_esperada = (fator_composto - 1.0) * 100.0

        assert float(linha["selic_acumulada_mes_pct"]) == pytest.approx(
            selic_mes_esperada, abs=1e-4
        )


def test_os_11_primeiros_meses_nao_inventam_acumulado_12m(gold) -> None:
    banco, dolar_mes, _, _ = gold
    meses_ordenados = sorted(dolar_mes.keys())
    for mes in meses_ordenados[:11]:
        linha = _linha(banco, mes)
        assert linha["selic_acumulada_12m_pct"] is None
        assert linha["juro_real_12m_pct"] is None


def test_selic_12m_e_juro_real_batem_com_formula_de_fisher(gold) -> None:
    banco, dolar_mes, _, selic_mes = gold
    meses_ordenados = sorted(dolar_mes.keys())

    # A partir do 12º mês (índice 11 em diante), conferimos os acumulados de 12 meses
    for i in range(11, len(meses_ordenados)):
        mes_atual = meses_ordenados[i]
        janela_12m = meses_ordenados[i - 11 : i + 1]

        # Composição dos 12 fatores mensais
        fator_12m = 1.0
        for m in janela_12m:
            fator_mes = 1.0
            for t in selic_mes[m]:
                fator_mes *= 1.0 + (t / 100.0)
            fator_12m *= fator_mes

        selic_12m_esperada = (fator_12m - 1.0) * 100.0
        # Equação de Fisher: (1 + juro_nominal) / (1 + inflacao) - 1
        juro_real_esperado = (
            (1.0 + selic_12m_esperada / 100.0) / (1.0 + float(IPCA_12M_PCT) / 100.0) - 1.0
        ) * 100.0

        linha = _linha(banco, mes_atual)
        assert float(linha["selic_acumulada_12m_pct"]) == pytest.approx(
            selic_12m_esperada, abs=1e-3
        )
        assert float(linha["juro_real_12m_pct"]) == pytest.approx(juro_real_esperado, abs=1e-3)


# --- Cópia para o Postgres (schema serie) e Consulta Analítica ---------------------------------


@pytest.fixture
def dsn() -> str:
    dsn = dsn_do_ambiente()
    try:
        psycopg.connect(dsn, connect_timeout=3).close()
    except psycopg.OperationalError:
        pytest.skip("Postgres fora do ar")
    return dsn


@pytest.fixture
def schema(dsn: str):
    nome = f"teste_e2e_{uuid.uuid4().hex[:8]}"
    yield nome
    with psycopg.connect(dsn, autocommit=True) as pg:
        pg.execute(f"DROP SCHEMA IF EXISTS {nome} CASCADE")


def test_a_vitrine_postgres_devolve_o_que_a_gold_calculou(dsn, schema, gold) -> None:
    """Mesmas métricas e valores: DuckDB (Gold) -> Postgres (schema temporário da cópia)."""
    banco, _, _, _ = gold
    with exportar_serie.conectar(banco, dsn) as conexao:
        exportar_serie.exportar(conexao, ("fct_macroeconomia_mensal",), schema)

    with psycopg.connect(dsn) as pg:
        pg_linhas = pg.execute(
            f"SELECT mes_referencia, dolar_media, dolar_fechamento, selic_acumulada_mes_pct, "
            f"selic_acumulada_12m_pct, juro_real_12m_pct "
            f"FROM {schema}.fct_macroeconomia_mensal ORDER BY mes_referencia"
        ).fetchall()

    with duckdb.connect(str(banco), read_only=True) as con:
        gold_linhas = con.execute(
            "SELECT mes_referencia, dolar_media, dolar_fechamento, selic_acumulada_mes_pct, "
            "selic_acumulada_12m_pct, juro_real_12m_pct "
            "FROM gold.fct_macroeconomia_mensal ORDER BY mes_referencia"
        ).fetchall()

    assert len(pg_linhas) == len(gold_linhas) > 0
    assert pg_linhas == gold_linhas
