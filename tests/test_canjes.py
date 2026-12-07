from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re
from threading import Barrier

import psycopg
import pytest
from fastapi.testclient import TestClient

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
    respuesta = http.post("/recompensas/canjear", data={**formulario, "costo": "1", "cliente_id": "1"},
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


def test_canje_rechaza_saldo_insuficiente_y_desactivacion(base_canjes, http):
    from uuid import uuid4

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
    assert _canjes(base_canjes) == [("marina@example.com", 65, -65)]


def test_fallo_del_debito_revierte_el_canje(base_canjes, http):
    assert _entrar(http, "marina@example.com").status_code == 303
    formulario = _formulario(http, _recompensa(base_canjes, "Espresso"))
    with psycopg.connect(base_canjes) as bd:
        bd.execute("ALTER TABLE movimientos_puntos ADD CONSTRAINT prueba_rechaza_debito CHECK (puntos >= 0)")
    assert http.post("/recompensas/canjear", data=formulario).status_code == 500
    assert _canjes(base_canjes) == []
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

    monkeypatch.setattr(recompensas, "bloquear_perfil", entrar_en_paralelo)

    def intentar_canje():
        with TestClient(aplicacion) as cliente:
            assert _entrar(cliente, "marina@example.com").status_code == 303
            formulario = _formulario(cliente, recompensa)
            return cliente.post("/recompensas/canjear", data=formulario, follow_redirects=False).status_code

    with ThreadPoolExecutor(max_workers=2) as ejecutor:
        solicitudes = [ejecutor.submit(intentar_canje) for _ in range(2)]
        assert sorted(s.result(timeout=15) for s in solicitudes) == [303, 409]
    assert _canjes(base_canjes) == [("marina@example.com", 150, -150)]
    with TestClient(aplicacion) as cliente:
        assert _entrar(cliente, "marina@example.com").status_code == 303
        assert re.search(r'id="saldo-puntos"[^>]*>\s*80\s*', cliente.get("/inicio").text)
