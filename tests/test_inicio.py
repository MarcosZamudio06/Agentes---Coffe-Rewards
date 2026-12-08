from xml.etree.ElementTree import fromstring

from fastapi.testclient import TestClient


def test_inicio_muestra_el_titulo():
    from principal import aplicacion

    with TestClient(aplicacion) as cliente:
        respuesta = cliente.get("/")

    assert respuesta.status_code == 200
    assert respuesta.headers["content-type"].split(";")[0] == "text/html"
    assert "<title>Café Rewards</title>" in respuesta.text


def test_favicon_local_responde_a_la_ruta_por_defecto():
    from principal import aplicacion

    with TestClient(aplicacion) as cliente:
        predeterminado = cliente.get("/favicon.ico", follow_redirects=False)
        estatico = cliente.get("/estaticos/favicon.svg")
        inicio = cliente.get("/")

    assert predeterminado.status_code == estatico.status_code == 200
    assert predeterminado.headers["content-type"] == estatico.headers["content-type"] == "image/svg+xml"
    assert predeterminado.content == estatico.content
    assert fromstring(estatico.content).tag == "{http://www.w3.org/2000/svg}svg"
    assert 'rel="icon" type="image/svg+xml" href="http://testserver/estaticos/favicon.svg"' in inicio.text
