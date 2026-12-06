import os
import re
from decimal import Decimal
from pathlib import Path
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient


@pytest.fixture
def base_aislada(monkeypatch):
    url = os.environ.get("CAFE_TEST_DATABASE_URL")
    if not url:
        pytest.skip("Configura CAFE_TEST_DATABASE_URL con una base local desechable.")

    import psycopg
    from psycopg import sql
    from psycopg.conninfo import conninfo_to_dict, make_conninfo

    parametros = conninfo_to_dict(url)
    direcciones = {"localhost": "127.0.0.1", "127.0.0.1": "127.0.0.1", "::1": "::1"}
    direccion = direcciones.get(parametros.get("host"))
    if not direccion or not parametros.get("dbname") or parametros.get("service"):
        pytest.fail("La base de pruebas debe especificar host loopback y nombre de base, sin servicio.")
    base_demo = os.environ.get("CAFE_DATABASE_URL")
    if parametros["dbname"] == "cafe_rewards_demo" or (
        base_demo and parametros["dbname"] == conninfo_to_dict(base_demo).get("dbname")
    ):
        pytest.fail("Usa una base de pruebas desechable distinta de la base de demo.")

    url_local = make_conninfo(url, hostaddr=direccion, connect_timeout=3)
    esquema = "cafe_prueba_" + uuid4().hex
    identificador = sql.Identifier(esquema)
    url_aislada = make_conninfo(url_local, options=f"-c search_path={esquema}")
    scripts = Path(__file__).resolve().parents[1] / "sql"
    with psycopg.connect(url_local, autocommit=True) as administrador:
        administrador.execute(sql.SQL("CREATE SCHEMA {}").format(identificador))
        try:
            with psycopg.connect(url_aislada) as conexion:
                for archivo in ("esquema.sql", "clientes_demo.sql"):
                    conexion.execute((scripts / archivo).read_text(encoding="utf-8"))
            monkeypatch.setenv("CAFE_DATABASE_URL", url_aislada)
            yield url_aislada
        finally:
            administrador.execute(sql.SQL("DROP SCHEMA {} CASCADE").format(identificador))


def _filas_guardadas(url):
    import psycopg

    # Esta conexión es independiente de las que usa FastAPI.
    with psycopg.connect(url) as conexion:
        compras = conexion.execute(
            "SELECT referencia, importe FROM compras ORDER BY id"
        ).fetchall()
        movimientos = conexion.execute(
            "SELECT compra_id, puntos FROM movimientos_puntos ORDER BY id"
        ).fetchall()
    return compras, movimientos


def _verificar_saldo(html, puntos):
    assert re.search(rf'<dd id="saldo-puntos"[^>]*>\s*{puntos}\s*</dd>', html)


@pytest.mark.parametrize(("importe", "puntos"), [("159", 15), ("9", 0)])
def test_compra_persiste_muestra_saldo_y_rechaza_duplicado(base_aislada, importe, puntos):
    from principal import aplicacion

    formulario = {
        "codigo": "DEMO-001",
        "referencia": "DEMO-VENTA",
        "importe": importe,
        "puntos": "999",
    }
    with TestClient(aplicacion) as cliente:
        seleccion = cliente.get("/", params={"codigo": "DEMO-001"})
        assert seleccion.status_code == 200
        assert "Ana Rivera" in seleccion.text
        _verificar_saldo(seleccion.text, 0)

        respuesta = cliente.post("/compras", data=formulario, follow_redirects=False)
        assert respuesta.status_code == 303
        historial = cliente.get(respuesta.headers["location"])
        assert historial.status_code == 200
        assert "DEMO-VENTA" in historial.text
        _verificar_saldo(historial.text, puntos)

        duplicado = cliente.post("/compras", data=formulario, follow_redirects=False)
        assert duplicado.status_code == 409

    with TestClient(aplicacion) as cliente_nuevo:
        recarga = cliente_nuevo.get("/", params={"codigo": "DEMO-001"})
    assert recarga.status_code == 200
    assert "Ana Rivera" in recarga.text
    assert "DEMO-VENTA" in recarga.text
    _verificar_saldo(recarga.text, puntos)

    compras, movimientos = _filas_guardadas(base_aislada)
    assert compras == [("DEMO-VENTA", Decimal(importe))]
    assert len(movimientos) == 1
    assert sum(acreditados for _, acreditados in movimientos) == puntos


def test_cliente_inexistente_no_genera_compra_ni_puntos(base_aislada):
    from principal import aplicacion

    with TestClient(aplicacion) as cliente:
        respuesta = cliente.post(
            "/compras",
            data={"codigo": "DEMO-999", "referencia": "DEMO-VENTA", "importe": "159"},
        )

    assert respuesta.status_code == 404
    assert _filas_guardadas(base_aislada) == ([], [])


def test_si_falla_la_acreditacion_se_revierte_la_compra(base_aislada):
    import psycopg
    from principal import aplicacion

    with psycopg.connect(base_aislada) as conexion:
        conexion.execute(
            "ALTER TABLE movimientos_puntos ADD CONSTRAINT prueba_rechaza_15 CHECK (puntos <> 15)"
        )

    with TestClient(aplicacion, raise_server_exceptions=False) as cliente:
        respuesta = cliente.post(
            "/compras",
            data={"codigo": "DEMO-001", "referencia": "DEMO-VENTA", "importe": "159"},
        )

    assert respuesta.status_code >= 400
    assert _filas_guardadas(base_aislada) == ([], [])
