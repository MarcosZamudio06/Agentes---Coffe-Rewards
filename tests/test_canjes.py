from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re
from threading import Barrier
from uuid import uuid4

import psycopg
import pytest
from fastapi.testclient import TestClient

from empleado_pruebas import EMPLEADO_PRUEBA, entrar_empleado
from test_perfiles import _csrf, _entrar, base_perfiles, http
from test_persistencia import base_aislada


def test_recompensas_exige_sesion(http):
    respuesta = http.get("/recompensas", follow_redirects=False)
    assert respuesta.status_code == 303
    assert respuesta.headers["location"] == "/"
    assert respuesta.headers["cache-control"] == "no-store"


@pytest.fixture
def base_canjes(base_perfiles):
    semilla = Path(__file__).resolve().parents[1] / "sql" / "recompensas_demo.sql"
    with psycopg.connect(base_perfiles) as bd:
        for _ in range(2):
            bd.execute(semilla.read_text(encoding="utf-8"))
    return base_perfiles


def _recompensa(bd_url, nombre):
    with psycopg.connect(bd_url) as bd:
        return bd.execute("SELECT id FROM recompensas WHERE nombre = %s", (nombre,)).fetchone()[0]


def _formulario(http, recompensa_id):
    respuesta = http.get("/recompensas", params={"elegir": recompensa_id})
    assert respuesta.status_code == 200
    assert "Solicitar canje" in respuesta.text
    coincidencia = re.search(r'action="/recompensas/canjear".*?</form>', respuesta.text, re.S)
    assert coincidencia
    return {
        "csrf": _csrf(respuesta),
        "recompensa_id": str(recompensa_id),
        "operacion": re.search(r'name="operacion" value="([^"]+)"', coincidencia[0])[1],
        "costo_confirmado": re.search(r'name="costo_confirmado" value="([^"]+)"', coincidencia[0])[1],
    }


def _canjes(bd_url):
    with psycopg.connect(bd_url) as bd:
        return bd.execute("""
            SELECT cl.correo, c.puntos_descontados, m.puntos
            FROM canjes c JOIN clientes cl ON cl.id = c.cliente_id
            LEFT JOIN movimientos_puntos m ON m.canje_id = c.id
            ORDER BY c.id
        """).fetchall()


def _confirmar(operacion):
    from principal import aplicacion

    with TestClient(aplicacion) as empleado:
        csrf = entrar_empleado(empleado)
        return empleado.post(
            f"/empleado/canjes/{operacion}/confirmar", data={"csrf": csrf}, follow_redirects=False,
        )


def _solicitudes(bd_url):
    with psycopg.connect(bd_url) as bd:
        return bd.execute("""
            SELECT operacion::text, canje_id, confirmada_por FROM solicitudes_canjes
            ORDER BY operacion
        """).fetchall()


def test_catalogo_idempotente_y_canje_no_disponible(base_canjes, http):
    assert _entrar(http, "marina@example.com").status_code == 303
    respuesta = http.get("/recompensas")
    assert respuesta.status_code == 200
    assert respuesta.text.count('class="cliente-producto"') == 10
    assert "Espresso" in respuesta.text and "Te faltan 20 puntos" in respuesta.text
    with psycopg.connect(base_canjes) as bd:
        assert bd.execute("SELECT COUNT(*) FROM recompensas WHERE activa").fetchone() == (10,)
        bd.execute("UPDATE recompensas SET activa=false WHERE nombre='Espresso'")
    respuesta = http.get("/recompensas")
    assert 'aria-label="Solicitar Espresso"' not in respuesta.text
    assert respuesta.text.count('class="cliente-producto"') == 9


def test_canje_persistente_idempotente_costo_historico_y_privado(base_canjes, http):
    assert _entrar(http, "marina@example.com").status_code == 303
    espresso = _recompensa(base_canjes, "Espresso")
    formulario = _formulario(http, espresso)
    respuesta = http.post("/recompensas/canjear", data={**formulario, "costo": "1", "cliente_id": "1"},
                          follow_redirects=False)
    assert respuesta.status_code == 303
    assert _confirmar(formulario["operacion"]).status_code == 303
    confirmacion = http.get(respuesta.headers["location"])
    assert "Canje confirmado" in confirmacion.text and "50 puntos descontados" in confirmacion.text
    assert re.search(r'id="saldo-puntos"[^>]*>\s*180\s*', http.get("/inicio").text)
    with psycopg.connect(base_canjes) as bd:
        bd.execute("UPDATE recompensas SET costo_puntos=60, activa=false WHERE id=%s", (espresso,))
    repetida = http.post("/recompensas/canjear", data=formulario, follow_redirects=False)
    assert repetida.status_code == 303
    assert repetida.headers["location"] == respuesta.headers["location"]
    assert _confirmar(formulario["operacion"]).status_code == 303
    (operacion, canje_id, empleado), = _solicitudes(base_canjes)
    assert operacion == formulario["operacion"] and canje_id is not None and empleado == EMPLEADO_PRUEBA
    assert _canjes(base_canjes) == [("marina@example.com", 50, -50)]
    assert "50 puntos descontados" in http.get(respuesta.headers["location"]).text
    cappuccino = _recompensa(base_canjes, "Cappuccino")
    otra = http.post("/recompensas/canjear", data={**formulario, "recompensa_id": str(cappuccino)})
    assert otra.status_code == 409
    assert _canjes(base_canjes) == [("marina@example.com", 50, -50)]
    assert http.post("/salir", data={"csrf": formulario["csrf"]}, follow_redirects=False).status_code == 303
    assert _entrar(http, "ana@example.com").status_code == 303
    assert "Canje confirmado" not in http.get(respuesta.headers["location"]).text
    assert "Canjes recientes" not in http.get("/recompensas").text


def test_comprobante_qr_solo_del_canje_confirmado_y_del_perfil(base_canjes, http):
    assert _entrar(http, "marina@example.com").status_code == 303
    espresso = _recompensa(base_canjes, "Espresso")
    formulario = _formulario(http, espresso)
    assert "data-comprobante-canje" not in http.get("/recompensas", params={"elegir": espresso}).text
    respuesta = http.post("/recompensas/canjear", data=formulario, follow_redirects=False)
    assert respuesta.status_code == 303
    destino = respuesta.headers["location"]
    assert "data-comprobante-canje" not in http.get(destino).text
    assert _confirmar(formulario["operacion"]).status_code == 303
    confirmado = http.get(destino)
    assert confirmado.headers["cache-control"] == "no-store"
    assert "data-comprobante-canje" in confirmado.text
    with psycopg.connect(base_canjes) as bd:
        operacion = bd.execute("SELECT operacion FROM canjes").fetchone()[0]
    referencia = f"CAFE-CANJE:{operacion}"
    assert referencia in confirmado.text
    imagen = re.search(r'src="(data:image/svg\+xml[^"]+)"', confirmado.text)[1]
    assert imagen in http.get(destino).text
    assert _canjes(base_canjes) == [("marina@example.com", 50, -50)]
    assert http.post("/salir", data={"csrf": formulario["csrf"]}).history[0].status_code == 303
    assert _entrar(http, "ana@example.com").status_code == 303
    ajeno = http.get(destino)
    assert "data-comprobante-canje" not in ajeno.text and referencia not in ajeno.text


def test_canje_rechaza_saldo_insuficiente_y_desactivacion(base_canjes, http):
    assert _entrar(http, "marina@example.com").status_code == 303
    costosa = _recompensa(base_canjes, "Café y postre")
    formulario = {
        "csrf": _csrf(http.get("/recompensas")), "operacion": str(uuid4()),
        "recompensa_id": str(costosa), "costo_confirmado": "250",
    }
    insuficiente = http.post("/recompensas/canjear", data=formulario)
    assert insuficiente.status_code == 409
    assert "Te faltan 20 puntos" in insuficiente.text
    espresso = _recompensa(base_canjes, "Espresso")
    formulario = _formulario(http, espresso)
    with psycopg.connect(base_canjes) as bd:
        bd.execute("UPDATE recompensas SET activa=false WHERE id=%s", (espresso,))
    assert http.post("/recompensas/canjear", data=formulario).status_code == 404
    assert _canjes(base_canjes) == []


def test_precio_cambiado_exige_reconfirmacion_sin_debito(base_canjes, http):
    assert _entrar(http, "marina@example.com").status_code == 303
    espresso = _recompensa(base_canjes, "Espresso")
    formulario = _formulario(http, espresso)
    assert formulario["costo_confirmado"] == "50"
    with psycopg.connect(base_canjes) as bd:
        bd.execute("UPDATE recompensas SET costo_puntos=65 WHERE id=%s", (espresso,))

    respuesta = http.post("/recompensas/canjear", data=formulario, follow_redirects=False)
    assert respuesta.status_code == 409
    assert "El costo de esta recompensa cambió" in respuesta.text
    assert _canjes(base_canjes) == []
    assert re.search(r'id="saldo-puntos"[^>]*>\s*230\s*', http.get("/inicio").text)

    actual = _formulario(http, espresso)
    assert actual["costo_confirmado"] == "65"
    assert http.post("/recompensas/canjear", data=actual, follow_redirects=False).status_code == 303
    assert _confirmar(actual["operacion"]).status_code == 303
    assert _canjes(base_canjes) == [("marina@example.com", 65, -65)]


def test_fallo_del_debito_revierte_el_canje(base_canjes, http):
    assert _entrar(http, "marina@example.com").status_code == 303
    formulario = _formulario(http, _recompensa(base_canjes, "Espresso"))
    assert http.post("/recompensas/canjear", data=formulario, follow_redirects=False).status_code == 303
    with psycopg.connect(base_canjes) as bd:
        bd.execute("ALTER TABLE movimientos_puntos ADD CONSTRAINT prueba_rechaza_debito CHECK (puntos >= 0)")
    assert _confirmar(formulario["operacion"]).status_code == 500
    assert _canjes(base_canjes) == []
    assert _solicitudes(base_canjes) == [(formulario["operacion"], None, None)]
    assert re.search(r'id="saldo-puntos"[^>]*>\s*230\s*', http.get("/inicio").text)


def test_canjes_concurrentes_no_sobregiran_el_saldo(base_canjes, monkeypatch):
    from principal import aplicacion
    import recompensas

    barrera = Barrier(2, timeout=10)
    bloquear = recompensas.bloquear_perfil
    recompensa = _recompensa(base_canjes, "Matcha latte")  # 150 de 230: solo un canje cabe.

    def entrar_en_paralelo(conexion, cliente_id):
        # Ambas transacciones alcanzan el bloqueo real después de abrir conexiones distintas.
        barrera.wait()
        bloquear(conexion, cliente_id)

    operaciones = []
    with TestClient(aplicacion) as cliente:
        assert _entrar(cliente, "marina@example.com").status_code == 303
        for _ in range(2):
            formulario = _formulario(cliente, recompensa)
            assert cliente.post("/recompensas/canjear", data=formulario, follow_redirects=False).status_code == 303
            operaciones.append(formulario["operacion"])

    monkeypatch.setattr(recompensas, "bloquear_perfil", entrar_en_paralelo)
    with ThreadPoolExecutor(max_workers=2) as ejecutor:
        solicitudes = [ejecutor.submit(_confirmar, operacion) for operacion in operaciones]
        assert sorted(s.result(timeout=15).status_code for s in solicitudes) == [303, 409]
    assert _canjes(base_canjes) == [("marina@example.com", 150, -150)]
    with TestClient(aplicacion) as cliente:
        assert _entrar(cliente, "marina@example.com").status_code == 303
        assert re.search(r'id="saldo-puntos"[^>]*>\s*80\s*', cliente.get("/inicio").text)


def test_solicitud_pendiente_no_debita_ni_emite_comprobante(base_canjes, http):
    assert _entrar(http, "marina@example.com").status_code == 303
    formulario = _formulario(http, _recompensa(base_canjes, "Espresso"))
    respuesta = http.post("/recompensas/canjear", data=formulario, follow_redirects=False)
    assert respuesta.status_code == 303
    assert _canjes(base_canjes) == []
    assert _solicitudes(base_canjes) == [(formulario["operacion"], None, None)]
    assert re.search(r'id="saldo-puntos"[^>]*>\s*230\s*', http.get("/inicio").text)
    pendiente = http.get(respuesta.headers["location"])
    assert "Solicitud pendiente" in pendiente.text
    assert "data-comprobante-canje" not in pendiente.text


def test_confirmacion_canje_exige_empleado_y_csrf(base_canjes, http):
    from principal import aplicacion

    assert _entrar(http, "marina@example.com").status_code == 303
    formulario = _formulario(http, _recompensa(base_canjes, "Espresso"))
    solicitud = http.post("/recompensas/canjear", data=formulario, follow_redirects=False)
    assert solicitud.status_code == 303
    ruta = f"/empleado/canjes/{formulario['operacion']}/confirmar"
    datos = {"csrf": formulario["csrf"], "empleado_id": EMPLEADO_PRUEBA}
    assert http.post(ruta, data=datos).status_code == 403
    with TestClient(aplicacion) as empleado:
        assert empleado.post(ruta, data=datos).status_code == 403
        csrf = entrar_empleado(empleado)
        consulta = empleado.get("/empleado/canjes", params={"operacion": formulario["operacion"]})
        assert consulta.status_code == 200
        assert ruta in consulta.text and "Marina Solís" in consulta.text
        assert empleado.post(ruta, data={"csrf": "incorrecto"}).status_code == 403
        assert _canjes(base_canjes) == []
        confirmacion = empleado.post(ruta, data={"csrf": csrf}, follow_redirects=False)
        assert confirmacion.status_code == 303
        assert "La solicitud tiene un canje confirmado." in empleado.get(confirmacion.headers["location"]).text
        assert ruta not in empleado.get("/empleado/canjes").text
    assert _canjes(base_canjes) == [("marina@example.com", 50, -50)]


@pytest.mark.parametrize("cambio", ["saldo", "actividad", "costo"])
def test_confirmacion_revalida_saldo_actividad_y_costo(base_canjes, http, cambio):
    assert _entrar(http, "marina@example.com").status_code == 303
    recompensa = _recompensa(base_canjes, "Matcha latte")  # Cuesta 150; saldo inicial 230.
    formulario = _formulario(http, recompensa)
    operacion = formulario["operacion"]
    assert http.post("/recompensas/canjear", data=formulario, follow_redirects=False).status_code == 303
    esperado = []
    if cambio == "saldo":
        otro = _formulario(http, recompensa)
        assert http.post("/recompensas/canjear", data=otro, follow_redirects=False).status_code == 303
        assert _confirmar(otro["operacion"]).status_code == 303
        esperado = [("marina@example.com", 150, -150)]
    elif cambio == "actividad":
        with psycopg.connect(base_canjes) as bd:
            bd.execute("UPDATE recompensas SET activa=false WHERE id=%s", (recompensa,))
    else:
        with psycopg.connect(base_canjes) as bd:
            bd.execute("UPDATE recompensas SET costo_puntos=160 WHERE id=%s", (recompensa,))
    assert _confirmar(operacion).status_code == 409
    assert (operacion, None, None) in _solicitudes(base_canjes)
    assert _canjes(base_canjes) == esperado


@pytest.mark.parametrize(
    ("parametros", "mensaje"),
    [
        ({"resultado": "confirmado", "canje": "6606a624-9c0d-4cab-8fef-819dee88f71c"},
         "La solicitud tiene un canje confirmado."),
        ({"resultado": "pago", "referencia": "PENDIENTE-MARINA-01"},
         "La referencia cuenta con confirmación interna de pago."),
    ],
    ids=["canje-inexistente", "referencia-sin-atestacion"],
)
def test_empleado_no_muestra_resultado_sin_confirmacion_persistida(base_canjes, http, parametros, mensaje):
    entrar_empleado(http)
    respuesta = http.get("/empleado/canjes", params=parametros)
    assert respuesta.status_code == 200
    assert mensaje not in respuesta.text
