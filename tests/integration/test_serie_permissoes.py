"""Vitrine `serie` (migration 0005): quem lê e quem escreve. Precisa de `just up`.

Tudo roda numa transação desfeita no fim, com ``SET LOCAL ROLE``: nada fica no banco. Sem Postgres,
ou com um banco que ainda não recebeu a migration 0005, os testes são pulados.
"""

import psycopg
import pytest

from inflatrack.common.db import dsn_do_ambiente
from inflatrack.reverse_etl import exportar_serie


@pytest.fixture
def pg():
    try:
        conexao = psycopg.connect(dsn_do_ambiente(), connect_timeout=3)
    except psycopg.OperationalError:
        pytest.skip("Postgres fora do ar")
    with conexao:
        existe = conexao.execute("select to_regclass('serie.fct_inflacao_mensal')").fetchone()[0]
        if existe is None:
            pytest.skip("banco sem a migration 0005")
        yield conexao
        conexao.rollback()


INSERT_LOCALIDADE = (
    "insert into serie.dim_localidade (codigo_localidade, nome_localidade, tipo_localidade)"
    " values (-1, 'Teste', 'pais')"
)


def test_lojista_le_a_serie_oficial_mas_nao_escreve(pg) -> None:
    pg.execute("set local role lojista_app")

    pg.execute("select count(*) from serie.fct_inflacao_mensal")
    with pytest.raises(psycopg.errors.InsufficientPrivilege):
        pg.execute(INSERT_LOCALIDADE)


@pytest.mark.parametrize("tabela", ["fct_reajuste_lojista", "dim_produto_preco_scd2"])
def test_lojista_nao_le_os_precos_de_outras_lojas(pg, tabela: str) -> None:
    """Sem RLS (E4), um GRANT nestas tabelas abriria os preços de uma loja para todas as outras."""
    pg.execute("set local role lojista_app")

    with pytest.raises(psycopg.errors.InsufficientPrivilege):
        pg.execute(f"select count(*) from serie.{tabela}")


def test_painel_le_tudo_e_nao_escreve(pg) -> None:
    pg.execute("set local role metabase_leitor")

    for tabela in exportar_serie.TABELAS:
        pg.execute(f"select count(*) from serie.{tabela}")
    with pytest.raises(psycopg.errors.InsufficientPrivilege):
        pg.execute(INSERT_LOCALIDADE)


def test_so_o_pipeline_escreve_e_alcanca_todas_as_tabelas_copiadas(pg) -> None:
    pg.execute("set local role inflatrack_pipeline")

    pg.execute(INSERT_LOCALIDADE)
    for tabela in exportar_serie.TABELAS:
        pg.execute(f"delete from serie.{tabela} where false")


def test_todas_as_tabelas_copiadas_existem_na_migration(pg) -> None:
    existentes = {
        linha[0]
        for linha in pg.execute(
            "select table_name from information_schema.tables where table_schema = 'serie'"
        ).fetchall()
    }

    assert set(exportar_serie.TABELAS) <= existentes


@pytest.mark.parametrize("tabela", ["fct_clima_mensal", "fct_clima_polo_mensal", "fct_enso_mensal"])
def test_lojista_le_o_clima_que_e_dado_publico(pg, tabela: str) -> None:
    """Clima é público (migration 0006): o lojista lê, mas não escreve."""
    if pg.execute(f"select to_regclass('serie.{tabela}')").fetchone()[0] is None:
        pytest.skip("banco sem a migration 0006")
    pg.execute("set local role lojista_app")

    pg.execute(f"select count(*) from serie.{tabela}")
    with pytest.raises(psycopg.errors.InsufficientPrivilege):
        pg.execute(f"delete from serie.{tabela} where false")


def test_lojista_le_camada_semantica_publica_mas_nao_escreve(pg) -> None:
    """`serie.sem_metricas_inflacao` (migration 0008) é pública: lojista lê e não escreve."""
    if pg.execute("select to_regclass('serie.sem_metricas_inflacao')").fetchone()[0] is None:
        pytest.skip("banco sem a migration 0008")
    pg.execute("set local role lojista_app")

    pg.execute("select count(*) from serie.sem_metricas_inflacao")
    with pytest.raises(psycopg.errors.InsufficientPrivilege):
        pg.execute("delete from serie.sem_metricas_inflacao where false")


def test_rls_isolamento_multi_tenant_em_sem_recomendacao_reajuste(pg) -> None:
    """RLS (migration 0008): cada lojista vê só as próprias recomendações; sem sessão vê zero."""
    if pg.execute("select to_regclass('serie.sem_recomendacao_reajuste')").fetchone()[0] is None:
        pytest.skip("banco sem a migration 0008")

    insert_sql = (
        "insert into serie.sem_recomendacao_reajuste ("
        "id_lojista, hash_estabelecimento, id_produto, nome_produto, codigo_subitem_ipca, "
        "nome_subitem_ipca, codigo_localidade, nome_localidade, uf, mes_referencia, "
        "mes_ipca_referencia, origem_ipca, preco_brl, custo_brl, margem_pct, "
        "variacao_preco_12m_pct, ipca_acum_12m_pct, defasagem_12m_pct, reajuste_minimo_pct, "
        "preco_sugerido_brl, faixa_urgencia"
        ") values ("
        "%s, %s, %s, %s, '1101002', 'Arroz', 3501, 'São Paulo', 'SP', date '2026-09-01', "
        "date '2026-09-01', 'local', 20.00, 14.00, 30.0000, 0.0000, 6.0000, 6.0000, 6.0000, "
        "21.20, 'critico')"
    )
    pg.execute(insert_sql, (9001, "hash_loja_9001", 900101, "Arroz Loja A"))
    pg.execute(insert_sql, (9002, "hash_loja_9002", 900201, "Arroz Loja B"))

    pg.execute("set local role lojista_app")

    # Sem app.id_lojista definido, o lojista não enxerga nenhuma linha.
    assert pg.execute("select id_lojista from serie.sem_recomendacao_reajuste").fetchall() == []

    # Com app.id_lojista = 9001, enxerga apenas a Loja A.
    pg.execute("select set_config('app.id_lojista', '9001', true)")
    linhas_a = pg.execute(
        "select id_lojista, nome_produto from serie.sem_recomendacao_reajuste"
    ).fetchall()
    assert linhas_a == [(9001, "Arroz Loja A")]

    # Com app.id_lojista = 9002, enxerga apenas a Loja B.
    pg.execute("select set_config('app.id_lojista', '9002', true)")
    linhas_b = pg.execute(
        "select id_lojista, nome_produto from serie.sem_recomendacao_reajuste"
    ).fetchall()
    assert linhas_b == [(9002, "Arroz Loja B")]

    # Mesmo na própria linha, lojista_app não pode escrever nem apagar.
    with pytest.raises(psycopg.errors.InsufficientPrivilege):
        pg.execute("delete from serie.sem_recomendacao_reajuste where id_lojista = 9002")
