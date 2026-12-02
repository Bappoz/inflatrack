"""Ponta a ponta (Nível 5): Camada Semântica (`dbt/models/semantic/`) e paridade com a vitrine.

Executa `dbt build` real sobre os modelos `sem_metricas_inflacao` e `sem_recomendacao_reajuste`
(e todos os seus testes de schema e singulares) em um DuckDB temporário com fatos/dimensões Gold
controlados, conferindo:

1. Fórmulas oficiais das perguntas P1, P2, P3, P4 e P5 contra oráculo matemático em Python;
2. Ordem exata das colunas geradas pelo dbt contra a `migrations/0008_serie_semantica.sql`
   (garante que `exportar_serie.py` nunca falhe por divergência de schema);
3. Paridade linha a linha entre DuckDB (`gold.sem_*`) e PostgreSQL (`serie.sem_*`) quando o
   Postgres estiver no ar.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
import uuid
from datetime import date, datetime
from decimal import Decimal
from pathlib import Path

import duckdb
import psycopg
import pytest

from inflatrack.common.db import dsn_do_ambiente
from inflatrack.reverse_etl import exportar_serie

RAIZ = Path(__file__).resolve().parents[2]
MIGRATION_0008 = RAIZ / "migrations" / "0008_serie_semantica.sql"


def _popular_gold_controlada(banco: Path) -> None:
    """Cria tabelas `gold.*` mínimas com números exatos para conferir a camada semântica."""
    with duckdb.connect(str(banco)) as con:
        con.execute("CREATE SCHEMA IF NOT EXISTS gold")

        con.execute(
            """
            CREATE TABLE gold.dim_calendario (
                mes_referencia DATE,
                ano SMALLINT,
                mes SMALLINT,
                trimestre SMALLINT,
                semestre SMALLINT,
                ano_mes VARCHAR,
                trimestre_inicio DATE,
                ultimo_dia DATE
            )
            """
        )
        meses = [
            (date(2006, 1, 1), 2006, 1, 1, 1, "2006-01", date(2006, 1, 1), date(2006, 1, 31)),
            (date(2025, 1, 1), 2025, 1, 1, 1, "2025-01", date(2025, 1, 1), date(2025, 1, 31)),
            (date(2026, 1, 1), 2026, 1, 1, 1, "2026-01", date(2026, 1, 1), date(2026, 1, 31)),
            (date(2026, 2, 1), 2026, 2, 1, 1, "2026-02", date(2026, 1, 1), date(2026, 2, 28)),
        ]
        con.executemany("INSERT INTO gold.dim_calendario VALUES (?, ?, ?, ?, ?, ?, ?, ?)", meses)

        con.execute(
            """
            CREATE TABLE gold.dim_localidade (
                codigo_localidade INTEGER,
                nome_localidade VARCHAR,
                tipo_localidade VARCHAR,
                uf VARCHAR
            )
            """
        )
        con.executemany(
            "INSERT INTO gold.dim_localidade VALUES (?, ?, ?, ?)",
            [
                (1, "Brasil", "pais", None),
                (3501, "São Paulo", "regiao_metropolitana", "SP"),
            ],
        )

        con.execute(
            """
            CREATE TABLE gold.dim_cesta_ipca_scd2 (
                id_versao_cesta VARCHAR,
                indice VARCHAR,
                codigo_categoria VARCHAR,
                agregado SMALLINT,
                estrutura_cesta VARCHAR,
                versao SMALLINT,
                nome_categoria VARCHAR,
                codigo_pai VARCHAR,
                nivel_categoria VARCHAR,
                vigencia_inicio DATE,
                vigencia_fim DATE,
                versao_atual BOOLEAN,
                peso_brasil_inicio_pct DECIMAL(12, 4),
                peso_brasil_fim_pct DECIMAL(12, 4)
            )
            """
        )
        con.executemany(
            "INSERT INTO gold.dim_cesta_ipca_scd2 VALUES "
            "(?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            [
                (
                    "IPCA_7169_v1",
                    "IPCA",
                    "7169",
                    7060,
                    "POF2018",
                    1,
                    "Índice geral",
                    None,
                    "geral",
                    date(2006, 1, 1),
                    None,
                    True,
                    Decimal("100.0000"),
                    Decimal("100.0000"),
                ),
                (
                    "IPCA_7170_v1",
                    "IPCA",
                    "7170",
                    7060,
                    "POF2018",
                    1,
                    "Alimentação e bebidas",
                    "7169",
                    "grupo",
                    date(2006, 1, 1),
                    None,
                    True,
                    Decimal("21.0000"),
                    Decimal("21.0000"),
                ),
                (
                    "IPCA_1101002_v1",
                    "IPCA",
                    "1101002",
                    7060,
                    "POF2018",
                    1,
                    "Arroz",
                    "7170",
                    "subitem",
                    date(2006, 1, 1),
                    None,
                    True,
                    Decimal("0.6000"),
                    Decimal("0.6000"),
                ),
            ],
        )

        con.execute(
            """
            CREATE TABLE gold.fct_inflacao_mensal (
                indice VARCHAR,
                codigo_categoria VARCHAR,
                codigo_localidade INTEGER,
                mes_referencia DATE,
                id_versao_cesta VARCHAR,
                nivel_categoria VARCHAR,
                agregado_origem SMALLINT,
                variacao_mensal_pct DECIMAL(12, 4),
                variacao_acum_ano_pct DECIMAL(12, 4),
                variacao_acum_12m_pct DECIMAL(12, 4),
                origem_acum_12m VARCHAR,
                peso_mensal_pct DECIMAL(12, 4),
                numero_indice DECIMAL(28, 13),
                media_movel_3m_pct DECIMAL(12, 4),
                media_movel_6m_pct DECIMAL(12, 4),
                media_movel_12m_pct DECIMAL(12, 4),
                desvio_padrao_12m_pct DECIMAL(12, 4),
                variacao_mensal_lag_1m_pct DECIMAL(12, 4),
                variacao_mensal_lag_2m_pct DECIMAL(12, 4),
                variacao_mensal_lag_3m_pct DECIMAL(12, 4)
            )
            """
        )
        # Base jan/2006 = 2500.0; jan/2026 = 5000.0 (dobrou -> poder de compra = R$ 50,00; +100%)
        # Sazonalidade jan (Brasil geral): 2006 (0.60), 2025 (0.40), 2026 (0.80) -> média 0.60
        # Diferença regional jan/2026 (Alimentação): SP = 7.25%, Brasil = 5.00% -> +2.25 p.p.
        linhas_inflacao = [
            (
                "IPCA",
                "7169",
                1,
                date(2006, 1, 1),
                "IPCA_7169_v1",
                "geral",
                1737,
                Decimal("0.6000"),
                Decimal("0.6000"),
                Decimal("5.7000"),
                "publicado",
                Decimal("100.0000"),
                Decimal("2500.0000000000000"),
                None,
                None,
                None,
                None,
                None,
                None,
                None,
            ),
            (
                "IPCA",
                "7169",
                1,
                date(2025, 1, 1),
                "IPCA_7169_v1",
                "geral",
                7060,
                Decimal("0.4000"),
                Decimal("0.4000"),
                Decimal("4.5000"),
                "publicado",
                Decimal("100.0000"),
                Decimal("4750.0000000000000"),
                None,
                None,
                None,
                None,
                None,
                None,
                None,
            ),
            (
                "IPCA",
                "7169",
                1,
                date(2026, 1, 1),
                "IPCA_7169_v1",
                "geral",
                7060,
                Decimal("0.8000"),
                Decimal("0.8000"),
                Decimal("4.8000"),
                "publicado",
                Decimal("100.0000"),
                Decimal("5000.0000000000000"),
                None,
                None,
                None,
                None,
                None,
                None,
                None,
            ),
            (
                "IPCA",
                "7170",
                1,
                date(2026, 1, 1),
                "IPCA_7170_v1",
                "grupo",
                7060,
                Decimal("1.0000"),
                Decimal("1.0000"),
                Decimal("5.0000"),
                "publicado",
                Decimal("21.0000"),
                None,
                None,
                None,
                None,
                None,
                None,
                None,
                None,
            ),
            (
                "IPCA",
                "7170",
                3501,
                date(2026, 1, 1),
                "IPCA_7170_v1",
                "grupo",
                7060,
                Decimal("1.2000"),
                Decimal("1.2000"),
                Decimal("7.2500"),
                "publicado",
                Decimal("21.0000"),
                None,
                None,
                None,
                None,
                None,
                None,
                None,
                None,
            ),
            # Subitem não deve entrar em sem_metricas_inflacao (apenas geral e grupo).
            (
                "IPCA",
                "1101002",
                3501,
                date(2026, 1, 1),
                "IPCA_1101002_v1",
                "subitem",
                7060,
                Decimal("1.5000"),
                Decimal("1.5000"),
                Decimal("8.0000"),
                "publicado",
                Decimal("0.6000"),
                None,
                None,
                None,
                None,
                None,
                None,
                None,
                None,
            ),
        ]
        con.executemany(
            "INSERT INTO gold.fct_inflacao_mensal VALUES (" + ", ".join(["?"] * 20) + ")",
            linhas_inflacao,
        )

        con.execute(
            """
            CREATE TABLE gold.fct_macroeconomia_mensal (
                mes_referencia DATE,
                juro_real_12m_pct DECIMAL(12, 4)
            )
            """
        )
        con.execute(
            "INSERT INTO gold.fct_macroeconomia_mensal VALUES (?, ?)",
            [date(2026, 1, 1), Decimal("8.1234")],
        )

        con.execute(
            """
            CREATE TABLE gold.fct_salario_minimo_mensal (
                mes_referencia DATE,
                ganho_real_12m_pct DECIMAL(12, 4)
            )
            """
        )
        con.execute(
            "INSERT INTO gold.fct_salario_minimo_mensal VALUES (?, ?)",
            [date(2026, 1, 1), Decimal("2.5000")],
        )

        con.execute(
            """
            CREATE TABLE gold.dim_produto_preco_scd2 (
                id_versao_preco VARCHAR,
                id_produto BIGINT,
                versao SMALLINT,
                id_lojista BIGINT,
                nome_produto VARCHAR,
                codigo_subitem_ipca VARCHAR,
                preco_brl DECIMAL(14, 2),
                custo_brl DECIMAL(14, 2),
                evento_de_abertura VARCHAR,
                vigencia_inicio TIMESTAMPTZ,
                vigencia_fim TIMESTAMPTZ,
                versao_atual BOOLEAN
            )
            """
        )
        ts = datetime(2025, 1, 1, 0, 0, 0)
        con.executemany(
            "INSERT INTO gold.dim_produto_preco_scd2 VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            [
                (
                    "p1_v1",
                    101,
                    1,
                    1,
                    "Arroz 5kg Loja A",
                    "1101002",
                    Decimal("20.00"),
                    Decimal("14.00"),
                    "cadastro",
                    ts,
                    None,
                    True,
                ),
                (
                    "p2_v1",
                    102,
                    1,
                    1,
                    "Arroz 1kg Loja A",
                    "1101002",
                    Decimal("10.00"),
                    Decimal("7.00"),
                    "cadastro",
                    ts,
                    None,
                    True,
                ),
                (
                    "p3_v1",
                    201,
                    1,
                    2,
                    "Arroz 5kg Loja B",
                    "1101002",
                    Decimal("25.00"),
                    Decimal("17.00"),
                    "cadastro",
                    ts,
                    None,
                    True,
                ),
            ],
        )

        con.execute(
            """
            CREATE TABLE gold.fct_reajuste_lojista (
                id_produto BIGINT,
                mes_referencia DATE,
                id_versao_preco VARCHAR,
                id_lojista BIGINT,
                hash_estabelecimento VARCHAR,
                codigo_localidade INTEGER,
                codigo_subitem_ipca VARCHAR,
                preco_brl DECIMAL(14, 2),
                custo_brl DECIMAL(14, 2),
                quantidade_vendida DECIMAL(14, 3),
                receita_brl DECIMAL(14, 2),
                margem_pct DECIMAL(12, 4),
                variacao_preco_mensal_pct DECIMAL(12, 4),
                ipca_mensal_pct DECIMAL(12, 4),
                origem_ipca VARCHAR,
                mes_ipca_referencia DATE,
                variacao_preco_12m_pct DECIMAL(12, 4),
                variacao_custo_12m_pct DECIMAL(12, 4),
                ipca_acum_12m_pct DECIMAL(12, 4),
                ipca_acum_desde_cadastro_pct DECIMAL(12, 4),
                defasagem_12m_pct DECIMAL(12, 4),
                reajuste_minimo_pct DECIMAL(12, 4)
            )
            """
        )
        con.executemany(
            "INSERT INTO gold.fct_reajuste_lojista VALUES (" + ", ".join(["?"] * 22) + ")",
            [
                # Produto 101 (critico: reajuste 6.00% -> 20.00 * 1.06 = 21.20)
                (
                    101,
                    date(2026, 1, 1),
                    "p1_v1",
                    1,
                    "hash_loja_1",
                    3501,
                    "1101002",
                    Decimal("20.00"),
                    Decimal("14.00"),
                    Decimal("100.000"),
                    Decimal("2000.00"),
                    Decimal("30.0000"),
                    Decimal("0.0000"),
                    Decimal("1.5000"),
                    "local",
                    date(2026, 1, 1),
                    Decimal("2.0000"),
                    Decimal("5.0000"),
                    Decimal("8.0000"),
                    Decimal("8.0000"),
                    Decimal("6.0000"),
                    Decimal("6.0000"),
                ),
                # Produto 102 (atencao: reajuste 3.50% -> 10.00 * 1.035 = 10.35)
                (
                    102,
                    date(2026, 1, 1),
                    "p2_v1",
                    1,
                    "hash_loja_1",
                    3501,
                    "1101002",
                    Decimal("10.00"),
                    Decimal("7.00"),
                    Decimal("50.000"),
                    Decimal("500.00"),
                    Decimal("30.0000"),
                    Decimal("0.0000"),
                    Decimal("1.5000"),
                    "local",
                    date(2026, 1, 1),
                    Decimal("4.5000"),
                    Decimal("4.0000"),
                    Decimal("8.0000"),
                    Decimal("8.0000"),
                    Decimal("3.5000"),
                    Decimal("3.5000"),
                ),
                # Produto 201 (sem_defasagem: reajuste 0.00% -> 25.00)
                (
                    201,
                    date(2026, 1, 1),
                    "p3_v1",
                    2,
                    "hash_loja_2",
                    3501,
                    "1101002",
                    Decimal("25.00"),
                    Decimal("17.00"),
                    Decimal("80.000"),
                    Decimal("2000.00"),
                    Decimal("32.0000"),
                    Decimal("1.0000"),
                    Decimal("1.5000"),
                    "local",
                    date(2026, 1, 1),
                    Decimal("10.0000"),
                    Decimal("5.0000"),
                    Decimal("8.0000"),
                    Decimal("8.0000"),
                    Decimal("-2.0000"),
                    Decimal("0.0000"),
                ),
            ],
        )


@pytest.fixture(scope="module")
def banco_semantico(tmp_path_factory) -> Path:
    pasta = tmp_path_factory.mktemp("camada_semantica")
    banco = pasta / "analitico.duckdb"
    _popular_gold_controlada(banco)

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
            "sem_metricas_inflacao",
            "sem_recomendacao_reajuste",
            "assert_sem_metricas_inflacao_chave_unica",
            "assert_sem_recomendacao_reajuste_chave_unica",
        ],
        env={**os.environ, "DBT_DUCKDB_PATH": str(banco)},
        capture_output=True,
        text=True,
        check=False,
    )
    assert resultado.returncode == 0, resultado.stdout[-3000:]
    return banco


def test_sem_metricas_inflacao_filtra_apenas_geral_e_grupo(banco_semantico: Path) -> None:
    with duckdb.connect(str(banco_semantico), read_only=True) as con:
        niveis = {
            r[0]
            for r in con.execute(
                "SELECT DISTINCT nivel_categoria FROM gold.sem_metricas_inflacao"
            ).fetchall()
        }
        total = con.execute("SELECT count(*) FROM gold.sem_metricas_inflacao").fetchone()[0]

    assert niveis == {"geral", "grupo"}
    assert total == 5  # excluiu a linha de subitem (1101002)


def test_p2_p3_p4_e_contexto_macro_batem_com_oraculo(banco_semantico: Path) -> None:
    with duckdb.connect(str(banco_semantico), read_only=True) as con:
        # P2 + P3 + contexto macro/SM em jan/2026 Brasil geral
        br_geral = con.execute(
            """
            SELECT media_historica_mes_pct, poder_de_compra_100_brl,
                   inflacao_acum_desde_2006_pct, diferenca_vs_brasil_12m_pp,
                   juro_real_12m_pct, ganho_real_sm_12m_pct
            FROM gold.sem_metricas_inflacao
            WHERE indice = 'IPCA' AND codigo_categoria = '7169'
              AND codigo_localidade = 1 AND mes_referencia = DATE '2026-01-01'
            """
        ).fetchone()

        # P4: São Paulo vs Brasil no grupo Alimentação (7170) em jan/2026
        sp_grupo = con.execute(
            """
            SELECT variacao_acum_12m_pct, ipca_brasil_12m_pct, diferenca_vs_brasil_12m_pp
            FROM gold.sem_metricas_inflacao
            WHERE indice = 'IPCA' AND codigo_categoria = '7170'
              AND codigo_localidade = 3501 AND mes_referencia = DATE '2026-01-01'
            """
        ).fetchone()

    assert br_geral == (
        Decimal("0.6000"),
        Decimal("50.00"),
        Decimal("100.0000"),
        Decimal("0.0000"),
        Decimal("8.1234"),
        Decimal("2.5000"),
    )
    assert sp_grupo == (Decimal("7.2500"), Decimal("5.0000"), Decimal("2.2500"))


def test_p5_recomendacao_reajuste_calcula_preco_sugerido_e_urgencia(banco_semantico: Path) -> None:
    with duckdb.connect(str(banco_semantico), read_only=True) as con:
        linhas = con.execute(
            """
            SELECT id_lojista, id_produto, nome_produto, nome_subitem_ipca,
                   preco_brl, reajuste_minimo_pct, preco_sugerido_brl, faixa_urgencia
            FROM gold.sem_recomendacao_reajuste
            ORDER BY id_produto
            """
        ).fetchall()

    assert linhas == [
        (
            1,
            101,
            "Arroz 5kg Loja A",
            "Arroz",
            Decimal("20.00"),
            Decimal("6.0000"),
            Decimal("21.20"),
            "critico",
        ),
        (
            1,
            102,
            "Arroz 1kg Loja A",
            "Arroz",
            Decimal("10.00"),
            Decimal("3.5000"),
            Decimal("10.35"),
            "atencao",
        ),
        (
            2,
            201,
            "Arroz 5kg Loja B",
            "Arroz",
            Decimal("25.00"),
            Decimal("0.0000"),
            Decimal("25.00"),
            "sem_defasagem",
        ),
    ]


def _colunas_na_migration_0008(tabela: str) -> list[str]:
    sql = MIGRATION_0008.read_text(encoding="utf-8")
    m = re.search(
        rf"create table if not exists serie\.{tabela}\s*\((.*?)\);",
        sql,
        flags=re.IGNORECASE | re.DOTALL,
    )
    assert m is not None, f"serie.{tabela} não encontrada em {MIGRATION_0008.name}"
    colunas = []
    for linha in m.group(1).splitlines():
        limpa = linha.strip()
        if not limpa or limpa.startswith("--"):
            continue
        colunas.append(limpa.split()[0])
    return colunas


@pytest.mark.parametrize("tabela", ["sem_metricas_inflacao", "sem_recomendacao_reajuste"])
def test_ordem_das_colunas_da_gold_bate_exatamente_com_migration_0008(
    banco_semantico: Path, tabela: str
) -> None:
    """`exportar_serie.py` falha se a ordem das colunas divergir entre Gold e migration `0008`."""
    with duckdb.connect(str(banco_semantico), read_only=True) as con:
        colunas_gold = [
            row[0]
            for row in con.execute(
                "SELECT column_name FROM information_schema.columns "
                "WHERE table_schema = 'gold' AND table_name = ? ORDER BY ordinal_position",
                [tabela],
            ).fetchall()
        ]
    assert colunas_gold == _colunas_na_migration_0008(tabela)


@pytest.fixture
def dsn() -> str:
    dsn = dsn_do_ambiente()
    try:
        psycopg.connect(dsn, connect_timeout=3).close()
    except psycopg.OperationalError:
        pytest.skip("Postgres fora do ar")
    return dsn


@pytest.fixture
def schema_temp(dsn: str):
    nome = f"teste_semantica_{uuid.uuid4().hex[:8]}"
    yield nome
    with psycopg.connect(dsn, autocommit=True) as pg:
        pg.execute(f"DROP SCHEMA IF EXISTS {nome} CASCADE")


def test_paridade_duckdb_e_postgres_na_camada_semantica(
    dsn: str, schema_temp: str, banco_semantico: Path
) -> None:
    """Mesma métrica, mesmo valor: DuckDB (`gold.sem_*`) === PostgreSQL (`serie.sem_*`)."""
    tabelas = ("sem_metricas_inflacao", "sem_recomendacao_reajuste")
    with exportar_serie.conectar(banco_semantico, dsn) as conexao:
        exportar_serie.exportar(conexao, tabelas, schema_temp)

    with psycopg.connect(dsn) as pg, duckdb.connect(str(banco_semantico), read_only=True) as con:
        for tabela in tabelas:
            pg_linhas = pg.execute(f"SELECT * FROM {schema_temp}.{tabela}").fetchall()
            dk_linhas = con.execute(f"SELECT * FROM gold.{tabela}").fetchall()
            assert len(pg_linhas) == len(dk_linhas) > 0
            assert pg_linhas == dk_linhas
