import re

CLAVE_PRUEBA = "clave-local-ficticia"
EMPLEADO_PRUEBA = "EMPLEADO-PRUEBA"


def configurar_empleado(monkeypatch):
    monkeypatch.setenv("CAFE_DEMO_EMPLEADO", "1")
    monkeypatch.setenv("CAFE_EMPLEADO_ID", EMPLEADO_PRUEBA)
    monkeypatch.setenv("CAFE_EMPLEADO_CLAVE", CLAVE_PRUEBA)


def csrf(respuesta):
    return re.search(r'name="csrf" value="([^"]+)"', respuesta.text)[1]


def entrar_empleado(cliente):
    acceso = cliente.get("/empleado/acceso", follow_redirects=False)
    assert acceso.status_code == 200
    respuesta = cliente.post(
        "/empleado/acceso",
        data={"csrf": csrf(acceso), "empleado_id": EMPLEADO_PRUEBA, "clave": CLAVE_PRUEBA},
        follow_redirects=False,
    )
    assert respuesta.status_code == 303
    return csrf(cliente.get("/empleado"))


def atestar_pago(cliente, referencia):
    return cliente.post(
        "/empleado/referencias/confirmar-pago", follow_redirects=False,
        data={"csrf": entrar_empleado(cliente), "referencia": referencia, "pago_confirmado": "1"},
    )
