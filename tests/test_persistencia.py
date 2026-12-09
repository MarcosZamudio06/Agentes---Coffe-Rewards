import os
import re
from decimal import Decimal
from pathlib import Path
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from empleado_pruebas import EMPLEADO_PRUEBA, configurar_empleado, entrar_empleado


@pytest.fixture
def base_aislada(monkeypatch, request):
    url = os.environ.get("CAFE_TEST_DATABASE_URL")
    if not url:
        pytest.skip("Configura CAFE_TEST_DATABASE_URL con una base local desechable.")

    import psycopg
    from psycopg import sql
    from psycopg.conninfo import conninfo_to_dict, make_conninfo

    parametros = conninfo_to_dict(url)
    if (
        parametros.get("host") != "127.0.0.1"
        or parametros.get("hostaddr", "127.0.0.1") != "127.0.0.1"
        or parametros.get("port") != "5434"
        or parametros.get("dbname") != "cafe_rewards_test"
        or parametros.get("service")
    ):
        pytest.fail("Usa cafe_rewards_test en 127.0.0.1:5434, sin servicio.")
    base_demo = os.environ.get("CAFE_DATABASE_URL")
    if base_demo and parametros["dbname"] == conninfo_to_dict(base_demo).get("dbname"):
        pytest.fail("Usa una base de pruebas desechable distinta de la base de demo.")

    url_local = make_conninfo(url, hostaddr="127.0.0.1", connect_timeout=3)
    esquema = "cafe_prueba_" + uuid4().hex
    identificador = sql.Identifier(esquema)
    url_aislada = make_conninfo(url_local, options=f"-c search_path={esquema}")
    scripts = Path(__file__).resolve().parents[1] / "sql"
    with psycopg.connect(url_local, autocommit=True) as administrador:
        identidad = administrador.execute(
            "SELECT current_database(), host(inet_server_addr()), inet_server_port()"
        ).fetchone()
        assert identidad == ("cafe_rewards_test", "127.0.0.1", 5434)
        administrador.execute(sql.SQL("CREATE SCHEMA {}").format(identificador))
        try:
            with psycopg.connect(url_aislada) as conexion:
                for archivo in (
                    "esquema.sql", "clientes_demo.sql", "001_perfiles_referencias.sql",
                    "002_recompensas_canjes.sql",
                    *(() if getattr(request, "param", None) == "previa_003" else ("003_remediacion_academica.sql",)),
                    *(() if getattr(request, "param", None) == "previa_004" else ("004_entrega_canjes.sql",)),
                ):
                    conexion.execute((scripts / archivo).read_text(encoding="utf-8"))
            monkeypatch.setenv("CAFE_DATABASE_URL", url_aislada)
            configurar_empleado(monkeypatch)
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
        "pago_confirmado": "1",
    }
    with TestClient(aplicacion) as cliente:
        formulario["csrf"] = entrar_empleado(cliente)
        seleccion = cliente.get("/empleado", params={"codigo": "DEMO-001"})
        assert seleccion.status_code == 200
        assert "Ana Rivera" in seleccion.text
        _verificar_saldo(seleccion.text, 0)

        respuesta = cliente.post("/empleado/compras", data=formulario, follow_redirects=False)
        assert respuesta.status_code == 303
        historial = cliente.get(respuesta.headers["location"])
        assert historial.status_code == 200
        assert "DEMO-VENTA" in historial.text
        _verificar_saldo(historial.text, puntos)

        duplicado = cliente.post("/empleado/compras", data=formulario, follow_redirects=False)
        assert duplicado.status_code == 409

    with TestClient(aplicacion) as cliente_nuevo:
        entrar_empleado(cliente_nuevo)
        recarga = cliente_nuevo.get("/empleado", params={"codigo": "DEMO-001"})
    assert recarga.status_code == 200
    assert "Ana Rivera" in recarga.text
    assert "DEMO-VENTA" in recarga.text
    _verificar_saldo(recarga.text, puntos)

    compras, movimientos = _filas_guardadas(base_aislada)
    assert compras == [("DEMO-VENTA", Decimal(importe))]
    assert len(movimientos) == 1
    assert sum(acreditados for _, acreditados in movimientos) == puntos
    import psycopg
    with psycopg.connect(base_aislada) as bd:
        assert bd.execute("SELECT pago_confirmado_por, pago_confirmado_en IS NOT NULL FROM compras").fetchone() == (
            EMPLEADO_PRUEBA, True,
        )


def test_cliente_inexistente_no_genera_compra_ni_puntos(base_aislada):
    from principal import aplicacion

    with TestClient(aplicacion) as cliente:
        respuesta = cliente.post(
            "/empleado/compras",
            data={"codigo": "DEMO-999", "referencia": "DEMO-VENTA", "importe": "159",
                  "pago_confirmado": "1", "csrf": entrar_empleado(cliente)},
        )

    assert respuesta.status_code == 404
    assert _filas_guardadas(base_aislada) == ([], [])


def test_duplicado_conserva_contexto_y_permite_corregir_referencia(base_aislada):
    from principal import aplicacion

    previa = {"codigo": "DEMO-001", "referencia": "VENTA-ANTERIOR", "importe": "159"}
    borrador = dict(previa, importe="24.50")
    with TestClient(aplicacion) as cliente:
        csrf = entrar_empleado(cliente)
        previa.update(csrf=csrf, pago_confirmado="1")
        borrador.update(csrf=csrf, pago_confirmado="1")
        assert cliente.post("/empleado/compras", data=previa, follow_redirects=False).status_code == 303
        respuesta = cliente.post("/empleado/compras", data=borrador)
        assert respuesta.status_code == 409
        assert "Ana Rivera" in respuesta.text
        _verificar_saldo(respuesta.text, 15)
        assert 'data-referencia="VENTA-ANTERIOR"' in respuesta.text
        assert re.search(r'<input[^>]*id="referencia"[^>]*value="VENTA-ANTERIOR"', respuesta.text)
        assert re.search(r'<input[^>]*id="importe"[^>]*value="24.50"', respuesta.text)
        assert re.search(r'<input[^>]*id="referencia"[^>]*aria-invalid="true"', respuesta.text)
        assert _filas_guardadas(base_aislada)[0] == [("VENTA-ANTERIOR", Decimal("159"))]

        corregida = cliente.post("/empleado/compras", data=dict(borrador, referencia="VENTA-CORREGIDA"))
        assert corregida.status_code == 200
        assert corregida.history[0].status_code == 303
        _verificar_saldo(corregida.text, 17)
        assert 'data-referencia="VENTA-CORREGIDA"' in corregida.text


def test_datos_invalidos_conservan_cliente_y_borrador(base_aislada):
    from principal import aplicacion

    with TestClient(aplicacion) as cliente:
        respuesta = cliente.post(
            "/empleado/compras",
            data={"codigo": "DEMO-002", "referencia": "", "importe": "0", "csrf": entrar_empleado(cliente)}
        )
    assert respuesta.status_code == 422
    _verificar_saldo(respuesta.text, 0)
    assert 'value="DEMO-002"' in respuesta.text
    assert re.search(r'<input[^>]*id="importe"[^>]*value="0"[^>]*aria-invalid="true"', respuesta.text)
    assert re.search(r'<input[^>]*id="referencia"[^>]*aria-invalid="true"', respuesta.text)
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
            "/empleado/compras",
            data={"codigo": "DEMO-001", "referencia": "DEMO-VENTA", "importe": "159",
                  "pago_confirmado": "1", "csrf": entrar_empleado(cliente)},
        )

    assert respuesta.status_code == 500
    assert _filas_guardadas(base_aislada) == ([], [])


def test_empleado_manual_requiere_atestacion(base_aislada):
    from principal import aplicacion

    formulario = {"codigo": "DEMO-001", "referencia": "VENTA-SIN-PAGO", "importe": "159"}
    with TestClient(aplicacion) as cliente:
        assert cliente.post("/empleado/compras", data=formulario).status_code == 403
        csrf = entrar_empleado(cliente)
        respuesta = cliente.post("/empleado/compras", data={**formulario, "csrf": csrf})
    assert respuesta.status_code == 409
    assert "Confirma el pago externo" in respuesta.text
    assert _filas_guardadas(base_aislada) == ([], [])


@pytest.mark.parametrize("base_aislada", ["previa_003"], indirect=True)
def test_migracion_003_preserva_historico_y_es_repetible(base_aislada):
    import psycopg

    ruta = Path(__file__).resolve().parents[1] / "sql"
    with psycopg.connect(base_aislada) as bd:
        for archivo in ("perfiles_demo.sql", "recompensas_demo.sql"):
            bd.execute((ruta / archivo).read_text(encoding="utf-8"))
        canje = bd.execute("""
            INSERT INTO canjes (cliente_id, recompensa_id, puntos_descontados, operacion)
            SELECT cl.id, r.id, r.costo_puntos, %s
            FROM clientes cl CROSS JOIN recompensas r WHERE cl.codigo='CLIENTE-MARINA' AND r.nombre='Espresso'
            RETURNING id
        """, (uuid4(),)).fetchone()[0]
        bd.execute("INSERT INTO movimientos_puntos (canje_id, puntos) VALUES (%s, %s)", (canje, -50))
        consultas = (
            "SELECT id, cliente_id, referencia, importe, fecha FROM compras ORDER BY id",
            "SELECT * FROM canjes ORDER BY id",
            "SELECT referencia, cliente_id, importe, fecha, compra_id FROM referencias_pendientes ORDER BY referencia",
            "SELECT * FROM movimientos_puntos ORDER BY id",
        )
        previo = [bd.execute(consulta).fetchall() for consulta in consultas]
        assert list(map(len, previo)) == [100, 1, 100, 101]
        for _ in range(2):
            bd.execute((ruta / "003_remediacion_academica.sql").read_text(encoding="utf-8"))
        assert [bd.execute(consulta).fetchall() for consulta in consultas] == previo
        for tabla in ("compras", "referencias_pendientes"):
            assert bd.execute(
                f"SELECT DISTINCT pago_confirmado_por, pago_confirmado_en FROM {tabla}"
            ).fetchall() == [(None, None)]
        assert bd.execute("SELECT COUNT(*) FROM solicitudes_canjes").fetchone() == (0,)
