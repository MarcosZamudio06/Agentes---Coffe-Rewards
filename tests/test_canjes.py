from concurrent.futures import ThreadPoolExecutor
from html import unescape
from pathlib import Path
import re
from threading import Barrier
from uuid import uuid4

import psycopg
import pytest
from fastapi.testclient import TestClient
from segno import make_qr

from empleado_pruebas import entrar_empleado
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
    assert "Confirmar canje" in respuesta.text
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
    assert 'aria-label="Canjear Espresso"' not in respuesta.text
    assert respuesta.text.count('class="cliente-producto"') == 9


def test_canje_persistente_idempotente_costo_historico_y_privado(base_canjes, http):
    assert _entrar(http, "marina@example.com").status_code == 303
    espresso = _recompensa(base_canjes, "Espresso")
    formulario = _formulario(http, espresso)
    respuesta = http.post("/recompensas/canjear", data={**formulario, "costo": "1"},
                          follow_redirects=False)
    assert respuesta.status_code == 303
    confirmacion = http.get(respuesta.headers["location"])
    assert "Canje confirmado" in confirmacion.text and "50 puntos descontados" in confirmacion.text
    assert re.search(r'id="saldo-puntos"[^>]*>\s*180\s*', http.get("/inicio").text)
    with psycopg.connect(base_canjes) as bd:
        bd.execute("UPDATE recompensas SET costo_puntos=60, activa=false WHERE id=%s", (espresso,))
    repetida = http.post("/recompensas/canjear", data=formulario, follow_redirects=False)
    assert repetida.status_code == 303
    assert repetida.headers["location"] == respuesta.headers["location"]
    assert _solicitudes(base_canjes) == []
    assert _canjes(base_canjes) == [("marina@example.com", 50, -50)]
    assert "50 puntos descontados" in http.get(respuesta.headers["location"]).text
    cappuccino = _recompensa(base_canjes, "Cappuccino")
    otra = http.post("/recompensas/canjear", data={**formulario, "recompensa_id": str(cappuccino)})
    assert otra.status_code == 409
    assert _canjes(base_canjes) == [("marina@example.com", 50, -50)]
    assert http.post("/salir", data={"csrf": formulario["csrf"]}, follow_redirects=False).status_code == 303
    assert _entrar(http, "ana@example.com").status_code == 303
    csrf_ana = _csrf(http.get("/recompensas"))
    assert http.post("/recompensas/canjear", data={**formulario, "csrf": csrf_ana}).status_code == 409
    assert "Canje confirmado" not in http.get(respuesta.headers["location"]).text
    assert "Historial de canjes" not in http.get("/recompensas").text


def test_comprobante_qr_solo_del_canje_confirmado_y_del_perfil(base_canjes, http):
    assert _entrar(http, "marina@example.com").status_code == 303
    espresso = _recompensa(base_canjes, "Espresso")
    formulario = _formulario(http, espresso)
    assert "data-comprobante-canje" not in http.get("/recompensas", params={"elegir": espresso}).text
    respuesta = http.post("/recompensas/canjear", data=formulario, follow_redirects=False)
    assert respuesta.status_code == 303
    destino = respuesta.headers["location"]
    confirmado = http.get(destino)
    assert confirmado.headers["cache-control"] == "no-store"
    assert "data-comprobante-canje" in confirmado.text
    with psycopg.connect(base_canjes) as bd:
        operacion = bd.execute("SELECT operacion FROM canjes").fetchone()[0]
    referencia = f"CAFE-CANJE:{operacion}"
    assert "Comprobante de demostración" not in confirmado.text
    assert "CAFE-CANJE:" not in confirmado.text
    imagen = re.search(r'src="(data:image/svg\+xml[^"]+)"', confirmado.text)[1]
    assert unescape(imagen) == make_qr(referencia).svg_data_uri(border=4, dark="#000", light="#fff")
    assert imagen in http.get(destino).text
    assert _canjes(base_canjes) == [("marina@example.com", 50, -50)]
    assert http.post("/salir", data={"csrf": formulario["csrf"]}).history[0].status_code == 303
    assert _entrar(http, "ana@example.com").status_code == 303
    ajeno = http.get(destino)
    assert "data-comprobante-canje" not in ajeno.text and referencia not in ajeno.text


def test_canje_rechaza_saldo_insuficiente_y_desactivacion(base_canjes, http):
    assert _entrar(http, "marina@example.com").status_code == 303
    espresso = _recompensa(base_canjes, "Espresso")
    formulario = _formulario(http, espresso)
    with psycopg.connect(base_canjes) as bd:
        bd.execute("""
            UPDATE movimientos_puntos SET puntos = CASE WHEN compra_id = (
                SELECT min(c.id) FROM compras c JOIN clientes cl ON cl.id=c.cliente_id
                WHERE cl.correo='marina@example.com'
            ) THEN 20 ELSE 0 END
            WHERE compra_id IN (
                SELECT c.id FROM compras c JOIN clientes cl ON cl.id=c.cliente_id
                WHERE cl.correo='marina@example.com'
            )
        """)
    insuficiente = http.post("/recompensas/canjear", data=formulario)
    assert insuficiente.status_code == 409 and "Te faltan 30 puntos" in insuficiente.text
    assert "data-comprobante-canje" not in insuficiente.text
    assert re.search(r'id="saldo-puntos"[^>]*>\s*20\s*', http.get("/inicio").text)
    with psycopg.connect(base_canjes) as bd:
        bd.execute("UPDATE recompensas SET activa=false WHERE id=%s", (espresso,))
    assert http.post("/recompensas/canjear", data=formulario).status_code == 404
    assert _canjes(base_canjes) == [] and _solicitudes(base_canjes) == []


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
    assert _canjes(base_canjes) == [("marina@example.com", 65, -65)]


def test_fallo_del_debito_revierte_el_canje(base_canjes, http):
    assert _entrar(http, "marina@example.com").status_code == 303
    formulario = _formulario(http, _recompensa(base_canjes, "Espresso"))
    with psycopg.connect(base_canjes) as bd:
        bd.execute("ALTER TABLE movimientos_puntos ADD CONSTRAINT prueba_rechaza_debito CHECK (puntos >= 0)")
    respuesta = http.post("/recompensas/canjear", data=formulario)
    assert respuesta.status_code == 500 and "data-comprobante-canje" not in respuesta.text
    assert _canjes(base_canjes) == [] and _solicitudes(base_canjes) == []
    assert re.search(r'id="saldo-puntos"[^>]*>\s*230\s*', http.get("/inicio").text)


@pytest.mark.parametrize("misma_operacion", [False, True], ids=["sobregiro", "reenvio"])
def test_canjes_concurrentes_no_sobregiran_el_saldo(base_canjes, monkeypatch, misma_operacion):
    from principal import aplicacion
    import recompensas

    barrera = Barrier(2, timeout=10)
    operacion_compartida = str(uuid4())
    recompensa = _recompensa(base_canjes, "Matcha latte")  # 150 de 230: solo un canje cabe.
    modulo = recompensas.datos if misma_operacion else recompensas
    nombre = "bloquear_operacion_canje" if misma_operacion else "bloquear_perfil"
    bloquear = getattr(modulo, nombre)

    def entrar_en_paralelo(conexion, clave):
        # Las dos conexiones alcanzan el bloqueo real que debe serializarlas.
        barrera.wait()
        bloquear(conexion, clave)

    def confirmar_cliente():
        with TestClient(aplicacion) as cliente:
            assert _entrar(cliente, "marina@example.com").status_code == 303
            formulario = _formulario(cliente, recompensa)
            if misma_operacion:
                formulario["operacion"] = operacion_compartida
            return cliente.post("/recompensas/canjear", data=formulario, follow_redirects=False)

    monkeypatch.setattr(modulo, nombre, entrar_en_paralelo)
    with ThreadPoolExecutor(max_workers=2) as ejecutor:
        operaciones = [ejecutor.submit(confirmar_cliente) for _ in range(2)]
        respuestas = [s.result(timeout=15) for s in operaciones]
    assert sorted(r.status_code for r in respuestas) == ([303, 303] if misma_operacion else [303, 409])
    if misma_operacion:
        assert respuestas[0].headers["location"] == respuestas[1].headers["location"]
    assert _solicitudes(base_canjes) == []
    assert _canjes(base_canjes) == [("marina@example.com", 150, -150)]
    with TestClient(aplicacion) as cliente:
        assert _entrar(cliente, "marina@example.com").status_code == 303
        assert re.search(r'id="saldo-puntos"[^>]*>\s*80\s*', cliente.get("/inicio").text)


def test_canje_autonomo_descuenta_y_entrega_comprobante(base_canjes, http, monkeypatch):
    monkeypatch.delenv("CAFE_DEMO_EMPLEADO", raising=False)
    assert _entrar(http, "marina@example.com").status_code == 303
    formulario = _formulario(http, _recompensa(base_canjes, "Espresso"))
    respuesta = http.post("/recompensas/canjear", data=formulario, follow_redirects=False)
    assert respuesta.status_code == 303
    assert _canjes(base_canjes) == [("marina@example.com", 50, -50)]
    assert _solicitudes(base_canjes) == []
    assert re.search(r'id="saldo-puntos"[^>]*>\s*180\s*', http.get("/inicio").text)
    confirmado = http.get(respuesta.headers["location"])
    assert "Canje confirmado" in confirmado.text
    assert "data-comprobante-canje" in confirmado.text


def test_canje_rechaza_anonimo_csrf_y_cliente_ajeno(base_canjes, http):
    from principal import aplicacion

    assert _entrar(http, "marina@example.com").status_code == 303
    formulario = _formulario(http, _recompensa(base_canjes, "Espresso"))
    with TestClient(aplicacion) as anonimo:
        rechazada = anonimo.post("/recompensas/canjear", data=formulario, follow_redirects=False)
        assert rechazada.status_code == 303 and rechazada.headers["location"] == "/"
    assert http.post("/recompensas/canjear", data={**formulario, "csrf": "incorrecto"}).status_code == 403
    with psycopg.connect(base_canjes) as bd:
        ana = bd.execute("SELECT id FROM clientes WHERE correo='ana@example.com'").fetchone()[0]
    assert http.post("/recompensas/canjear", data={**formulario, "cliente_id": ana}).status_code == 403
    assert http.post("/recompensas/canjear", data={**formulario, "costo_confirmado": 1}).status_code == 409
    assert _canjes(base_canjes) == [] and _solicitudes(base_canjes) == []
    assert re.search(r'id="saldo-puntos"[^>]*>\s*230\s*', http.get("/inicio").text)


def test_canje_intencional_distingue_operaciones_y_repite_solo_una(base_canjes, http):
    assert _entrar(http, "marina@example.com").status_code == 303
    espresso = _recompensa(base_canjes, "Espresso")
    primero, segundo = [_formulario(http, espresso) for _ in range(2)]
    assert primero["operacion"] != segundo["operacion"]
    destinos = []
    for formulario in (primero, segundo, primero):
        respuesta = http.post("/recompensas/canjear", data=formulario, follow_redirects=False)
        assert respuesta.status_code == 303
        destinos.append(respuesta.headers["location"])
    assert destinos[0] == destinos[2] != destinos[1]
    assert _canjes(base_canjes) == [("marina@example.com", 50, -50)] * 2
    assert re.search(r'id="saldo-puntos"[^>]*>\s*130\s*', http.get("/inicio").text)


def test_get_recupera_qr_tras_fallo_del_generador_sin_otro_debito(base_canjes, http, monkeypatch):
    import sitio_cliente

    assert _entrar(http, "marina@example.com").status_code == 303
    formulario = _formulario(http, _recompensa(base_canjes, "Espresso"))
    respuesta = http.post("/recompensas/canjear", data=formulario, follow_redirects=False)
    assert respuesta.status_code == 303
    destino = respuesta.headers["location"]

    def fallar(*_):
        raise RuntimeError("simulación de fallo de render")

    with monkeypatch.context() as temporal:
        temporal.setattr(sitio_cliente, "make_qr", fallar)
        html = http.get(destino).text
        assert "Canje confirmado" in html and "Volver a cargar el QR" in html
        assert "data:image/svg" not in html
    historial = http.get("/recompensas").text
    assert destino in historial and "Ver comprobante" in historial
    recuperado = http.get(destino).text
    assert "data:image/svg" in recuperado
    assert "CAFE-CANJE:" not in recuperado
    assert _canjes(base_canjes) == [("marina@example.com", 50, -50)]


def test_conserva_solicitudes_historicas_y_rechaza_aprobacion_obsoleta(base_canjes, http):
    from principal import aplicacion

    assert _entrar(http, "marina@example.com").status_code == 303
    espresso = _recompensa(base_canjes, "Espresso")
    pendiente, confirmada = [_formulario(http, espresso) for _ in range(2)]
    with psycopg.connect(base_canjes) as bd:
        cliente = bd.execute("SELECT id FROM clientes WHERE correo='marina@example.com'").fetchone()[0]
        previo = bd.execute("""
            INSERT INTO canjes (cliente_id,recompensa_id,puntos_descontados,operacion)
            VALUES (%s,%s,50,%s) RETURNING id
            """, (cliente, espresso, confirmada["operacion"])).fetchone()[0]
        bd.execute("INSERT INTO movimientos_puntos(canje_id,puntos) VALUES (%s,-50)", (previo,))
        bd.execute("""
            INSERT INTO solicitudes_canjes (operacion,cliente_id,recompensa_id,costo_solicitado)
            VALUES (%s,%s,%s,50)
            """, (pendiente["operacion"], cliente, espresso))
        bd.execute("""
            INSERT INTO solicitudes_canjes (operacion,cliente_id,recompensa_id,costo_solicitado,canje_id,confirmada_por)
            VALUES (%s,%s,%s,50,%s,'HISTORICO')
            """, (confirmada["operacion"], cliente, espresso, previo))
    antes = _solicitudes(base_canjes)
    assert http.post("/recompensas/canjear", data=pendiente).status_code == 409
    assert http.get(f"/recompensas?solicitud_canje={pendiente['operacion']}").status_code == 404
    legado = http.get(f"/recompensas?solicitud_canje={confirmada['operacion']}")
    assert legado.status_code == 200 and "data-comprobante-canje" in legado.text
    assert http.post("/recompensas/canjear", data=confirmada, follow_redirects=False).headers["location"] == f"/recompensas?canje={previo}"
    with TestClient(aplicacion) as empleado:
        csrf = entrar_empleado(empleado)
        ruta = f"/empleado/canjes/{pendiente['operacion']}/confirmar"
        assert empleado.post(ruta, data={"csrf": csrf}).status_code == 404
        assert "Canjes pendientes" not in empleado.get("/empleado/pagos").text
    assert _solicitudes(base_canjes) == antes
    assert _canjes(base_canjes) == [("marina@example.com", 50, -50)]


def test_empleado_no_muestra_pago_sin_atestacion_y_lo_verifica_al_recargar(base_canjes, http):
    csrf = entrar_empleado(http)
    parametros = {"resultado": "pago", "referencia": "PENDIENTE-MARINA-01"}
    mensaje = "La referencia cuenta con confirmación interna de pago."
    assert mensaje not in http.get("/empleado/pagos", params=parametros).text
    respuesta = http.post("/empleado/referencias/confirmar-pago", data={
        "csrf": csrf, "referencia": parametros["referencia"], "pago_confirmado": "1",
    }, follow_redirects=False)
    assert respuesta.status_code == 303
    assert mensaje in http.get(respuesta.headers["location"]).text


@pytest.mark.parametrize("base_aislada", ["previa_003"], indirect=True)
def test_migracion_003_habilita_pendientes_y_canje(base_canjes, http, caplog):
    assert _entrar(http, "marina@example.com").status_code == 303
    formulario = _formulario(http, _recompensa(base_canjes, "Espresso"))
    pendientes = "/compras?vista=pendientes"

    for respuesta in (
        http.get(pendientes),
        http.post("/recompensas/canjear", data=formulario, follow_redirects=False),
    ):
        assert respuesta.status_code == 500
        assert "La base de datos de la demo no está preparada" in respuesta.text
        assert "pago_confirmado_en" not in respuesta.text
        assert "solicitudes_canjes" not in respuesta.text
    assert "GET /compras" in caplog.text and "SQLSTATE 42703" in caplog.text
    assert "POST /recompensas/canjear" in caplog.text and "SQLSTATE 42P01" in caplog.text
    assert _canjes(base_canjes) == []

    migracion = Path(__file__).resolve().parents[1] / "sql" / "003_remediacion_academica.sql"
    with psycopg.connect(base_canjes) as bd:
        bd.execute(migracion.read_text(encoding="utf-8"))
    disponible = http.get(pendientes)
    assert disponible.status_code == 200 and "PENDIENTE-MARINA-01" in disponible.text
    canje = http.post("/recompensas/canjear", data=formulario, follow_redirects=False)
    assert canje.status_code == 303
    comprobante = http.get(canje.headers["location"])
    assert "data-comprobante-canje" in comprobante.text
    assert _canjes(base_canjes) == [("marina@example.com", 50, -50)]
    assert _solicitudes(base_canjes) == []
