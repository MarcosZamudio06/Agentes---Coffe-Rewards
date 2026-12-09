import re
from pathlib import Path

import psycopg
import pytest
from fastapi.testclient import TestClient

from empleado_pruebas import (
    CLAVE_PRUEBA, EMPLEADO_PRUEBA, atestar_pago, configurar_empleado, entrar_empleado,
)
from test_persistencia import base_aislada


def _csrf(respuesta):
    return re.search(r'name="csrf" value="([^"]+)"', respuesta.text)[1]


def _entrar(http, correo):
    formulario = http.get("/")
    return http.post("/acceso", data={"correo": correo, "csrf": _csrf(formulario)},
                     follow_redirects=False)


def test_acceso_empleado_identifica_el_perfil_y_rechaza_otro(http, monkeypatch):
    configurar_empleado(monkeypatch)
    acceso = http.get("/empleado/acceso")
    assert acceso.status_code == 200
    assert 'name="empleado_id"' in acceso.text

    credenciales = {"csrf": "invalido", "empleado_id": EMPLEADO_PRUEBA, "clave": CLAVE_PRUEBA}
    assert http.post("/empleado/acceso", data=credenciales, follow_redirects=False).status_code == 403

    credenciales = {"csrf": _csrf(acceso), "empleado_id": "OTRO-EMPLEADO", "clave": CLAVE_PRUEBA}
    rechazada = http.post("/empleado/acceso", data=credenciales, follow_redirects=False)
    assert rechazada.status_code == 403
    assert http.get("/empleado/pagos", follow_redirects=False).headers["location"] == "/empleado/acceso"

    credenciales["empleado_id"] = EMPLEADO_PRUEBA
    aceptada = http.post("/empleado/acceso", data=credenciales, follow_redirects=False)
    assert aceptada.status_code == 303
    assert aceptada.headers["location"] == "/empleado"
    assert http.get("/empleado/pagos", follow_redirects=False).status_code == 200


@pytest.fixture
def base_perfiles(base_aislada):
    scripts = Path(__file__).resolve().parents[1] / "sql"
    with psycopg.connect(base_aislada) as bd:
        for _ in range(2):
            for nombre in ("001_perfiles_referencias.sql", "perfiles_demo.sql"):
                bd.execute((scripts / nombre).read_text(encoding="utf-8"))
    return base_aislada


@pytest.fixture
def http():
    from principal import aplicacion

    with TestClient(aplicacion) as cliente:
        yield cliente


def test_solo_un_perfil_identificado_puede_ver_paginas_privadas(http):
    respuesta = http.get("/inicio", follow_redirects=False)
    assert respuesta.status_code == 303
    assert respuesta.headers["location"] == "/"
    assert respuesta.headers["cache-control"] == "no-store"


@pytest.mark.parametrize(("correo", "estado"), [("noexiste@example.com", 404), ("no-es-correo", 422)])
def test_rechaza_correo_sin_crear_perfil(base_perfiles, http, correo, estado):
    assert _entrar(http, correo).status_code == estado
    assert http.get("/inicio", follow_redirects=False).headers["location"] == "/"


def test_identifica_normaliza_y_separa_perfiles_al_cambiar_cuenta(base_perfiles, http):
    acceso = _entrar(http, " MARINA@EXAMPLE.COM ")
    assert acceso.status_code == 303
    assert "httponly" in acceso.headers["set-cookie"].lower()
    assert "samesite=strict" in acceso.headers["set-cookie"].lower()
    inicio = http.get("/inicio")
    assert "Hola, Marina." in inicio.text
    assert "230" in inicio.text
    assert inicio.headers["cache-control"] == "no-store"
    pendientes = http.get("/compras", params={"vista": "pendientes"})
    assert "PENDIENTE-MARINA-01" in pendientes.text
    assert "PENDIENTE-ANA-01" not in pendientes.text
    assert http.post("/salir", data={"csrf": _csrf(pendientes)}, follow_redirects=False).status_code == 303
    assert _entrar(http, "ana@example.com").status_code == 303
    assert "Hola, Ana." in http.get("/inicio").text
    pendientes = http.get("/compras", params={"vista": "pendientes"})
    assert "PENDIENTE-ANA-01" in pendientes.text
    assert "PENDIENTE-MARINA-01" not in pendientes.text


def test_semilla_reproducible_y_saldos_distintos(base_perfiles):
    with psycopg.connect(base_perfiles) as bd:
        cuentas = bd.execute("""
            SELECT correo, (SELECT COUNT(*) FROM compras WHERE cliente_id = cl.id),
              (SELECT COUNT(*) FROM referencias_pendientes WHERE cliente_id = cl.id AND compra_id IS NULL),
              (SELECT SUM(puntos) FROM compras c JOIN movimientos_puntos m ON m.compra_id = c.id
               WHERE c.cliente_id = cl.id)
            FROM clientes cl WHERE correo IS NOT NULL
        """).fetchall()
        assert len(cuentas) == 10
        assert all(compras == pendientes == 10 for _, compras, pendientes, _ in cuentas)
        assert len({saldo for *_, saldo in cuentas}) == 10
        assert bd.execute("""
            SELECT COUNT(*) FROM compras c LEFT JOIN movimientos_puntos m ON m.compra_id = c.id
            WHERE m.puntos IS DISTINCT FROM floor(c.importe / 10)::integer
        """).fetchone() == (0,)


@pytest.mark.parametrize("referencia", ["HISTORICA-MARINA-01", "PENDIENTE-MARINA-01"])
def test_semilla_rechaza_colision_y_preserva_compra_legada(base_aislada, referencia):
    semilla = Path(__file__).resolve().parents[1] / "sql" / "perfiles_demo.sql"
    with psycopg.connect(base_aislada) as bd:
        legado = bd.execute("""
            INSERT INTO compras (cliente_id, referencia, importe)
            SELECT id, %s, 80 FROM clientes WHERE codigo = 'DEMO-001'
            RETURNING id, cliente_id, referencia, importe, fecha
        """, (referencia,)).fetchone()
        bd.execute("INSERT INTO movimientos_puntos (compra_id, puntos) VALUES (%s, 8)", (legado[0],))

    with pytest.raises(psycopg.errors.RaiseException, match=referencia):
        with psycopg.connect(base_aislada) as bd:
            bd.execute(semilla.read_text(encoding="utf-8"))

    with psycopg.connect(base_aislada) as bd:
        assert bd.execute("SELECT id, cliente_id, referencia, importe, fecha FROM compras").fetchall() == [legado]
        assert bd.execute("SELECT compra_id, puntos FROM movimientos_puntos").fetchall() == [(legado[0], 8)]
        assert bd.execute("SELECT count(*) FROM clientes WHERE correo IS NOT NULL").fetchone() == (0,)
        assert bd.execute("SELECT count(*) FROM referencias_pendientes").fetchone() == (0,)


def test_semilla_no_pisa_codigo_legado_con_correo_distinto(base_aislada):
    semilla = Path(__file__).resolve().parents[1] / "sql" / "perfiles_demo.sql"
    with psycopg.connect(base_aislada) as bd:
        bd.execute("INSERT INTO clientes (codigo, nombre) VALUES ('CLIENTE-MARINA', 'Legado')")
    with pytest.raises(psycopg.errors.RaiseException, match="CLIENTE-MARINA"):
        with psycopg.connect(base_aislada) as bd:
            bd.execute(semilla.read_text(encoding="utf-8"))
    with psycopg.connect(base_aislada) as bd:
        assert bd.execute("SELECT nombre, correo FROM clientes WHERE codigo='CLIENTE-MARINA'").fetchone() == ("Legado", None)


def _confirmar_pago_marina():
    from principal import aplicacion

    with TestClient(aplicacion) as empleado:
        assert atestar_pago(empleado, "PENDIENTE-MARINA-01").status_code == 303


def test_semilla_conserva_referencia_ya_acreditada(base_perfiles, http):
    _confirmar_pago_marina()
    assert _entrar(http, "marina@example.com").status_code == 303
    formulario = {"csrf": _csrf(http.get("/compras")), "referencia": "PENDIENTE-MARINA-01"}
    assert http.post("/compras/acreditar", data=formulario, follow_redirects=False).status_code == 303

    semilla = Path(__file__).resolve().parents[1] / "sql" / "perfiles_demo.sql"
    with psycopg.connect(base_perfiles) as bd:
        bd.execute(semilla.read_text(encoding="utf-8"))
        assert bd.execute("""
            SELECT c.id = r.compra_id, c.importe, m.puntos
            FROM compras c JOIN referencias_pendientes r USING (referencia)
            JOIN movimientos_puntos m ON m.compra_id = c.id
            WHERE c.referencia = 'PENDIENTE-MARINA-01'
        """).fetchall() == [(True, 159, 15)]


def test_acredita_importe_precargado_una_vez_y_rechaza_otra_cuenta(base_perfiles, http):
    _confirmar_pago_marina()
    assert _entrar(http, "marina@example.com").status_code == 303
    historial = http.get("/compras")
    assert "HISTORICA-MARINA-01" in historial.text
    assert "HISTORICA-ANA-01" not in historial.text
    csrf = _csrf(historial)
    propio = {"csrf": csrf, "referencia": "PENDIENTE-MARINA-01", "importe": "99999",
              "cliente_id": "1"}
    assert http.post("/compras/acreditar", data={**propio, "referencia": "PENDIENTE-ANA-01"}).status_code == 404
    assert http.post("/compras/acreditar", data={**propio, "csrf": "incorrecto"}).status_code == 403
    assert http.post("/compras/acreditar", data=propio, follow_redirects=False).status_code == 303
    assert http.post("/compras/acreditar", data=propio).status_code == 409

    with psycopg.connect(base_perfiles) as bd:
        assert bd.execute("""
            SELECT cl.correo, c.importe, m.puntos, r.compra_id = c.id,
                   c.pago_confirmado_por, c.pago_confirmado_en = r.pago_confirmado_en
            FROM compras c JOIN clientes cl ON cl.id = c.cliente_id
            JOIN movimientos_puntos m ON m.compra_id = c.id
            JOIN referencias_pendientes r ON r.referencia = c.referencia
            WHERE c.referencia = 'PENDIENTE-MARINA-01'
        """).fetchall() == [("marina@example.com", 159, 15, True, EMPLEADO_PRUEBA, True)]


def test_fallo_al_acreditar_no_consume_la_referencia(base_perfiles, http):
    _confirmar_pago_marina()
    assert _entrar(http, "marina@example.com").status_code == 303
    csrf = _csrf(http.get("/compras"))
    with psycopg.connect(base_perfiles) as bd:
        bd.execute("ALTER TABLE movimientos_puntos ADD CONSTRAINT prueba_acreditacion CHECK (puntos <> 15) NOT VALID")
    respuesta = http.post("/compras/acreditar", data={"csrf": csrf, "referencia": "PENDIENTE-MARINA-01"})
    assert respuesta.status_code == 500
    with psycopg.connect(base_perfiles) as bd:
        assert bd.execute("""
            SELECT compra_id FROM referencias_pendientes WHERE referencia = 'PENDIENTE-MARINA-01'
        """).fetchone() == (None,)
        assert bd.execute("SELECT COUNT(*) FROM compras WHERE referencia = 'PENDIENTE-MARINA-01'").fetchone() == (0,)


def test_empleado_opt_in_no_puede_acreditar_referencias_pendientes_ni_clientes_web(base_perfiles, http, monkeypatch):
    monkeypatch.delenv("CAFE_DEMO_EMPLEADO", raising=False)
    assert http.get("/empleado").status_code == 404
    monkeypatch.setenv("CAFE_DEMO_EMPLEADO", "1")
    formulario = {
        "codigo": "DEMO-001", "referencia": "PENDIENTE-MARINA-01", "importe": "159",
        "pago_confirmado": "1", "csrf": entrar_empleado(http),
    }
    assert http.post("/empleado/compras", data=formulario).status_code == 409
    assert http.post("/empleado/compras", data={**formulario, "codigo": "CLIENTE-MARINA", "referencia": "MANUAL"}).status_code == 404


def test_referencia_sin_pago_no_crea_compra_ni_credito(base_perfiles, http):
    assert _entrar(http, "marina@example.com").status_code == 303
    formulario = {
        "csrf": _csrf(http.get("/compras")),
        "referencia": "PENDIENTE-MARINA-01",
        "pago_confirmado": "1",
    }
    assert http.post("/compras/acreditar", data=formulario, follow_redirects=False).status_code == 409
    with psycopg.connect(base_perfiles) as bd:
        assert bd.execute(
            "SELECT COUNT(*) FROM compras WHERE referencia = %s", (formulario["referencia"],)
        ).fetchone() == (0,)
        assert bd.execute(
            "SELECT compra_id, pago_confirmado_por, pago_confirmado_en FROM referencias_pendientes WHERE referencia = %s",
            (formulario["referencia"],),
        ).fetchone() == (None, None, None)
        assert bd.execute("SELECT COUNT(*) FROM movimientos_puntos").fetchone() == (100,)


def test_atestacion_de_referencia_solo_por_empleado_no_acredita(base_perfiles, http):
    from principal import aplicacion

    ruta = "/empleado/referencias/confirmar-pago"
    formulario = {"referencia": "PENDIENTE-MARINA-01", "pago_confirmado": "1"}
    assert http.post(ruta, data=formulario).status_code == 403
    assert _entrar(http, "marina@example.com").status_code == 303
    csrf = _csrf(http.get("/compras"))
    assert http.post(ruta, data={**formulario, "csrf": csrf, "empleado_id": EMPLEADO_PRUEBA}).status_code == 403

    with TestClient(aplicacion) as empleado:
        csrf = entrar_empleado(empleado)
        assert empleado.post(ruta, data={**formulario, "csrf": "incorrecto"}).status_code == 403
        assert empleado.post(ruta, data={**formulario, "csrf": csrf, "pago_confirmado": ""}).status_code == 422
        atestacion = empleado.post(ruta, data={**formulario, "csrf": csrf}, follow_redirects=False)
        assert atestacion.status_code == 303
        assert "La referencia cuenta con confirmación interna de pago." in empleado.get(
            atestacion.headers["location"]
        ).text
        with psycopg.connect(base_perfiles) as bd:
            leer = """
                SELECT compra_id, pago_confirmado_por, pago_confirmado_en FROM referencias_pendientes
                WHERE referencia = 'PENDIENTE-MARINA-01'
            """
            evidencia = bd.execute(leer).fetchone()
            assert evidencia[:2] == (None, EMPLEADO_PRUEBA)
            assert evidencia[2] is not None
            assert bd.execute(
                "SELECT count(*) FROM compras WHERE referencia = 'PENDIENTE-MARINA-01'"
            ).fetchone() == (0,)
        assert empleado.post(ruta, data={**formulario, "csrf": csrf}, follow_redirects=False).status_code == 303
        with psycopg.connect(base_perfiles) as bd:
            assert bd.execute(leer).fetchone() == evidencia
            assert bd.execute("SELECT count(*) FROM movimientos_puntos").fetchone() == (100,)
