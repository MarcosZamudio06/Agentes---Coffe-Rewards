from fastapi.testclient import TestClient


def test_inicio_muestra_el_titulo():
    from principal import aplicacion

    with TestClient(aplicacion) as cliente:
        respuesta = cliente.get("/")

    assert respuesta.status_code == 200
    assert respuesta.headers["content-type"].split(";")[0] == "text/html"
    assert "<title>Café Rewards</title>" in respuesta.text
