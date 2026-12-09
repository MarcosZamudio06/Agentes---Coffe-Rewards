"""CR-003: Chromium con video Y4M simulado y una base PostgreSQL desechable."""

from contextlib import contextmanager
from importlib.metadata import version
import os
from pathlib import Path
import platform
import socket
import subprocess
import sys
from time import monotonic, sleep
from urllib.error import URLError
from urllib.parse import parse_qs, urlsplit
from urllib.request import urlopen
from uuid import uuid4

from fastapi.testclient import TestClient
import pytest
from segno import make_qr

from empleado_pruebas import CLAVE_PRUEBA, EMPLEADO_PRUEBA, configurar_empleado, entrar_empleado
from principal import aplicacion
from test_canjes import _foto_entrega, base_canjes
from test_perfiles import base_perfiles
from test_persistencia import base_aislada


RAIZ = Path(__file__).resolve().parents[1]
CANJES = "/empleado/canjes"
VERIFICAR = f"{CANJES}/verificar"
ENTREGAR = f"{CANJES}/entregar"
AVISO_AJENO = "El código QR no corresponde a un comprobante de Café Rewards"
BOTON_ESCANEAR = "[data-abrir-escaner]"
VIDEO = "[data-video-escaner]"
CAMARA = "[data-escaner]"
CAMARA_LISTA = f"""() => {{
    const video = document.querySelector('{VIDEO}');
    return video?.videoWidth > 0 && video.srcObject?.getVideoTracks()[0]?.readyState === 'live';
}}"""
# Se observa la API real: no se reemplaza el flujo ni el decodificador.
OBSERVAR_CAMARA = """
const medios = navigator.mediaDevices;
const original = medios.getUserMedia.bind(medios);
medios.getUserMedia = async (opciones) => {
  const peticiones = JSON.parse(sessionStorage.getItem("peticionesCamara") || "[]");
  sessionStorage.setItem("peticionesCamara", JSON.stringify([...peticiones, opciones]));
  const flujo = await original(opciones);
  for (const pista of flujo.getTracks()) {
    const detener = pista.stop.bind(pista);
    pista.stop = () => {
      if (pista.readyState === "live") {
        const cierres = Number(sessionStorage.getItem("cierresCamara") || 0);
        sessionStorage.setItem("cierresCamara", String(cierres + 1));
      }
      detener();
    };
  }
  return flujo;
};
"""


def test_cp_067_modulo_ofrece_escaner_y_formulario_manual(monkeypatch):
    configurar_empleado(monkeypatch)
    with TestClient(aplicacion) as cliente:
        entrar_empleado(cliente)
        respuesta = cliente.get(CANJES)
    assert respuesta.status_code == 200
    assert "data-abrir-escaner" in respuesta.text
    assert 'action="/empleado/canjes/verificar"' in respuesta.text
    assert "Verificar código" in respuesta.text


@pytest.fixture
def playwright_navegador():
    if os.getenv("CAFE_TEST_BROWSER") != "1":
        pytest.skip("Activa CAFE_TEST_BROWSER=1 para ejecutar Chromium con video simulado.")
    if not os.getenv("CAFE_TEST_DATABASE_URL"):
        pytest.fail("La prueba de navegador requiere CAFE_TEST_DATABASE_URL de cafe_rewards_test.")
    from playwright.sync_api import sync_playwright

    assert (RAIZ / "estaticos/inicio.css").is_file(), "Ejecuta npm run compilar:css antes de probar."
    with sync_playwright() as playwright:
        yield playwright


@pytest.fixture
def servidor_aislado(playwright_navegador, base_canjes, tmp_path):
    # base_aislada valida identidad/puerto y conecta solo a un esquema descartable.
    assert os.environ["CAFE_DATABASE_URL"] == base_canjes
    with socket.socket() as socket_local:
        socket_local.bind(("127.0.0.1", 0))
        puerto = socket_local.getsockname()[1]

    origen = f"http://127.0.0.1:{puerto}"
    archivo_log = tmp_path / "servidor.log"
    with archivo_log.open("w", encoding="utf-8") as log:
        proceso = subprocess.Popen(
            [sys.executable, "-B", "-m", "uvicorn", "principal:aplicacion",
             "--host", "127.0.0.1", "--port", str(puerto), "--no-access-log"],
            cwd=RAIZ, stdout=log, stderr=subprocess.STDOUT,
        )
        try:
            limite = monotonic() + 8
            while proceso.poll() is None and monotonic() < limite:
                try:
                    with urlopen(origen, timeout=0.5) as respuesta:
                        assert respuesta.status == 200
                    break
                except URLError:
                    sleep(0.1)
            else:
                pytest.fail(f"No se inició Uvicorn aislado; revisa {archivo_log.name} en {tmp_path}.")
            yield origen
        finally:
            if proceso.poll() is None:
                proceso.terminate()
            try:
                proceso.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proceso.kill()
                proceso.wait(timeout=5)


def _archivo_video(destino, *escenas):
    """Escribe YUV420 con gris neutro; cada escena es contenido QR y fotogramas."""
    ancho, alto = 640, 480
    with destino.open("wb") as salida:
        salida.write(f"YUV4MPEG2 W{ancho} H{alto} F15:1 Ip A1:1 C420jpeg\n".encode())
        croma = bytes([128]) * (ancho * alto // 2)
        for contenido, fotogramas in escenas:
            luma = bytearray([175]) * (ancho * alto)
            if contenido is not None:
                qr = make_qr(contenido)
                escala = 7
                lado, _ = qr.symbol_size(scale=escala, border=4)
                x, y = (ancho - lado) // 2, (alto - lado) // 2
                for fila, modulos in enumerate(qr.matrix_iter(scale=escala, border=4)):
                    inicio = (y + fila) * ancho + x
                    luma[inicio:inicio + lado] = bytes(16 if modulo else 235 for modulo in modulos)
            cuadro = b"FRAME\n" + luma + croma
            for _ in range(fotogramas):
                salida.write(cuadro)
    return destino


@contextmanager
def _chrome(playwright, video=None):
    opciones = ["--use-fake-device-for-media-stream", f"--use-file-for-fake-video-capture={video}"] if video else []
    navegador = playwright.chromium.launch(channel="chrome", headless=True, args=opciones, chromium_sandbox=True)
    try:
        yield navegador
    finally:
        navegador.close()


def _captura(pagina, nombre):
    ruta = os.getenv("CAFE_BROWSER_EVIDENCE")
    if ruta:
        carpeta = Path(ruta)
        carpeta.mkdir(parents=True, exist_ok=True)
        # Chrome puede repetir el encabezado sticky en la captura si el foco desplazó el documento.
        pagina.evaluate("window.scrollTo({ top: 0, behavior: 'instant' })")
        pagina.screenshot(path=carpeta / f"{nombre}.png", full_page=True, animations="disabled")


def _entrar_en_mostrador(pagina, origen):
    pagina.goto(origen + "/empleado/acceso")
    pagina.locator("[name=empleado_id]").fill(EMPLEADO_PRUEBA)
    pagina.locator("[name=clave]").fill(CLAVE_PRUEBA)
    pagina.get_by_role("button", name="Entrar como empleado").click()
    pagina.get_by_role("link", name="Recompensas").click()
    pagina.wait_for_url(origen + CANJES)


def _cierre(pagina):
    return pagina.evaluate("Number(sessionStorage.getItem('cierresCamara') || 0)")


def _solicitudes(pagina):
    return pagina.evaluate("JSON.parse(sessionStorage.getItem('peticionesCamara') || '[]')")


def _es_post(respuesta, ruta):
    return respuesta.request.method == "POST" and urlsplit(respuesta.url).path == ruta


def test_cp_068_069_070_073_078_079_080_083_084_086_video_del_canje(
    playwright_navegador, servidor_aislado, base_canjes, tmp_path,
):
    """Demostración integral del QR de un canje realmente creado desde el navegador."""
    from playwright.sync_api import expect

    origen = servidor_aislado
    with _chrome(playwright_navegador) as navegador_cliente:
        cliente = navegador_cliente.new_page(viewport={"width": 390, "height": 844})
        cliente.goto(origen)
        cliente.locator("#correo").fill("marina@example.com")
        cliente.get_by_role("button", name="Continuar").click()
        expect(cliente.locator("#saldo-puntos")).to_have_text("230")
        cliente.goto(origen + "/recompensas")
        cliente.get_by_role("link", name="Canjear Espresso", exact=True).click()
        cliente.get_by_role("button", name="Confirmar canje", exact=True).click()
        expect(cliente.get_by_role("img", name="Código QR de la referencia del canje")).to_be_visible()
        referencia = cliente.locator("[data-referencia-canje] code").inner_text()
        expect(cliente.locator(".cliente-pildora strong")).to_have_text("180")
        _captura(cliente, "02-cliente-qr-movil")

        pendiente = _foto_entrega(base_canjes)
        [canje] = pendiente[0]
        assert referencia == f"CAFE-CANJE:{canje[1]}"
        assert canje[2] == 50 and canje[4:] == ("PENDIENTE", None, None) and pendiente[3] == 180
        video = _archivo_video(tmp_path / "canje.y4m", (None, 45), (referencia, 30))

        with _chrome(playwright_navegador, video) as navegador_empleado:
            contexto = navegador_empleado.new_context(viewport={"width": 390, "height": 844})
            contexto.grant_permissions(["camera"], origin=origen)
            contexto.add_init_script(OBSERVAR_CAMARA)
            empleado = contexto.new_page()
            solicitudes, errores = [], []
            empleado.on("request", lambda peticion: solicitudes.append(peticion))
            empleado.on("pageerror", lambda error: errores.append(str(error)))
            _entrar_en_mostrador(empleado, origen)
            assert _solicitudes(empleado) == []
            _captura(empleado, "01-modulo-movil-390")

            with empleado.expect_response(lambda respuesta: _es_post(respuesta, VERIFICAR)) as consulta:
                empleado.locator(BOTON_ESCANEAR).press("Enter")
                empleado.wait_for_function(CAMARA_LISTA)
                _captura(empleado, "03-escaner-activo-video-simulado")
            assert consulta.value.status == 200
            datos = parse_qs(consulta.value.request.post_data)
            assert set(datos) == {"csrf", "referencia"} and datos["csrf"][0]
            assert datos["referencia"] == [referencia]
            expect(empleado.get_by_role("heading", name="Espresso", exact=True)).to_be_visible()
            resultado = empleado.locator(".entrega-resultado")
            for dato in ("Marina Solís", "50 puntos", "Pendiente de entrega", "Canjeado el", referencia):
                expect(resultado).to_contain_text(dato)
            expect(resultado.locator("img")).to_be_visible()
            assert _solicitudes(empleado) == [{"audio": False, "video": {"facingMode": {"ideal": "environment"}}}]
            assert _cierre(empleado) == 1
            assert _foto_entrega(base_canjes) == pendiente
            assert [urlsplit(p.url).path for p in solicitudes if p.method == "POST" and f"{CANJES}/" in p.url] == [VERIFICAR]
            _captura(empleado, "04-qr-decodificado-recompensa-pendiente")
            csrf_cliente = cliente.locator("input[name=csrf]").first.input_value()
            for ruta in (VERIFICAR, ENTREGAR):
                for sesion, csrf in ((cliente.context, csrf_cliente), (contexto, "incorrecto")):
                    rechazada = sesion.request.post(origen + ruta, form={"csrf": csrf, "referencia": referencia})
                    assert rechazada.status == 403 and "Marina Solís" not in rechazada.text()
            assert _foto_entrega(base_canjes) == pendiente

            with empleado.expect_response(lambda respuesta: _es_post(respuesta, ENTREGAR)) as entrega:
                empleado.get_by_role("button", name="Confirmar entrega").click()
            assert entrega.value.status == 303
            expect(empleado.get_by_text("Entrega registrada correctamente.", exact=False)).to_be_visible()
            _captura(empleado, "05-entrega-confirmada")
            final = _foto_entrega(base_canjes)
            [entregado] = final[0]
            assert entregado[:4] == canje[:4]
            assert entregado[4] == "ENTREGADO" and entregado[5] >= canje[3] and entregado[6] == EMPLEADO_PRUEBA
            assert final[1:] == pendiente[1:]
            assert [(identificador, puntos) for _, _, identificador, puntos in final[1] if identificador] == [
                (canje[0], -50),
            ]

            cliente.goto(origen + "/recompensas")
            expect(cliente.locator(".cliente-pildora strong")).to_have_text("180")
            expect(cliente.get_by_role("region", name="Historial de canjes")).to_contain_text("Entregado")
            _captura(cliente, "06-historial-cliente-entregado")

            expect(empleado.get_by_role("button", name="Escanear otro QR")).to_be_visible()
            with empleado.expect_response(lambda respuesta: _es_post(respuesta, VERIFICAR)) as reutilizado:
                empleado.get_by_role("button", name="Escanear otro QR").click()
            assert reutilizado.value.status == 200
            expect(empleado.get_by_text("Este comprobante ya fue utilizado. No entregues otra recompensa.")).to_be_visible()
            expect(empleado.get_by_role("button", name="Confirmar entrega")).to_have_count(0)
            assert _cierre(empleado) == 2
            assert [urlsplit(p.url).path for p in solicitudes if p.method == "POST" and f"{CANJES}/" in p.url] == [
                VERIFICAR, ENTREGAR, VERIFICAR,
            ]
            assert _foto_entrega(base_canjes) == final
            assert not errores
            assert all(p.url.startswith(origen + "/") for p in solicitudes)
            _captura(empleado, "07-reutilizacion-rechazada")
            print(f"Chrome {navegador_empleado.version}; Playwright {version('playwright')}; {platform.platform()}")
            print("Flujo PostgreSQL aislado: 230 → 180 → 180; 1 canje, 1 débito de -50, 1 entrega.")
            print("Captura: 2 sesiones Y4M, 2 pistas liberadas, 2 consultas y 1 entrega explícita; sin red externa.")


def test_cp_071_072_085_video_ajeno_con_url_e_inexistente(
    playwright_navegador, servidor_aislado, base_canjes, tmp_path,
):
    from playwright.sync_api import expect

    origen = servidor_aislado
    ajena = "https://example.invalid/codigo-ajeno"
    inexistente = f"CAFE-CANJE:{uuid4()}"
    video = _archivo_video(tmp_path / "ajeno-inexistente.y4m", (ajena, 45), (inexistente, 30))
    antes = _foto_entrega(base_canjes)
    with _chrome(playwright_navegador, video) as navegador:
        contexto = navegador.new_context(viewport={"width": 390, "height": 844})
        contexto.grant_permissions(["camera"], origin=origen)
        contexto.add_init_script(OBSERVAR_CAMARA)
        peticiones_ajenas = []

        def impedir_salida(ruta):
            peticiones_ajenas.append(ruta.request.url)
            ruta.abort()

        contexto.route("https://example.invalid/**", impedir_salida)
        pagina = contexto.new_page()
        operaciones = []
        pagina.on("request", lambda p: operaciones.append(p) if p.method == "POST" else None)
        _entrar_en_mostrador(pagina, origen)
        with pagina.expect_response(lambda respuesta: _es_post(respuesta, VERIFICAR)) as consulta:
            pagina.locator(BOTON_ESCANEAR).click()
            expect(pagina.get_by_text(AVISO_AJENO, exact=False)).to_be_visible()
            assert pagina.url == origen + CANJES and _cierre(pagina) == 0
            assert all(not p.url.endswith(VERIFICAR) for p in operaciones)
            assert not peticiones_ajenas
            _captura(pagina, "08-qr-ajeno-sin-navegacion")
        assert consulta.value.status == 404
        assert parse_qs(consulta.value.request.post_data)["referencia"] == [inexistente]
        expect(pagina.get_by_text("No se encontró un canje válido para esta referencia.")).to_be_visible()
        expect(pagina.get_by_role("button", name="Verificar código")).to_be_visible()
        expect(pagina.get_by_role("button", name="Confirmar entrega")).to_have_count(0)
        assert _cierre(pagina) == 1 and not peticiones_ajenas
        assert _foto_entrega(base_canjes) == antes
        _captura(pagina, "09-comprobante-inexistente")


def test_cp_077_081_086_teclado_cancelacion_navegacion_y_cuatro_anchos(
    playwright_navegador, servidor_aislado, tmp_path,
):
    from playwright.sync_api import expect

    origen = servidor_aislado
    video = _archivo_video(tmp_path / "sin-qr.y4m", (None, 5))
    with _chrome(playwright_navegador, video) as navegador:
        contexto = navegador.new_context(viewport={"width": 320, "height": 800})
        contexto.grant_permissions(["camera"], origin=origen)
        contexto.add_init_script(OBSERVAR_CAMARA)
        pagina = contexto.new_page()
        _entrar_en_mostrador(pagina, origen)
        assert _solicitudes(pagina) == []
        pagina.locator(BOTON_ESCANEAR).press("Enter")
        pagina.wait_for_function(CAMARA_LISTA)
        cancelar = pagina.get_by_role("button", name="Cancelar", exact=True)
        expect(cancelar).to_be_focused()
        for ancho in (320, 390, 768, 1280):
            pagina.set_viewport_size({"width": ancho, "height": 820})
            assert pagina.evaluate("document.documentElement.scrollWidth <= window.innerWidth"), ancho
            rectangulo = pagina.locator(VIDEO).bounding_box()
            assert rectangulo and rectangulo["width"] > 150 and rectangulo["height"] > 150, ancho
            assert rectangulo["x"] >= 0 and sum(rectangulo[k] for k in ("x", "width")) <= ancho, ancho
            if ancho in (320, 1280):
                _captura(pagina, f"{'10' if ancho == 320 else '11'}-escaner-ancho-{ancho}")

        cancelar.press("Escape")
        expect(pagina.locator(CAMARA)).to_be_hidden()
        expect(pagina.locator(BOTON_ESCANEAR)).to_be_focused()
        assert pagina.locator(VIDEO).evaluate("video => video.srcObject === null") and _cierre(pagina) == 1
        expect(pagina.get_by_role("button", name="Verificar código")).to_be_visible()

        pagina.locator(BOTON_ESCANEAR).click()
        pagina.wait_for_function(CAMARA_LISTA)
        assert len(_solicitudes(pagina)) == 2
        pagina.get_by_role("link", name="Compras", exact=True).click()
        pagina.wait_for_url(origen + "/empleado")
        assert _cierre(pagina) == 2
        pagina.get_by_role("link", name="Recompensas", exact=True).click()
        pagina.wait_for_url(origen + CANJES)
        _captura(pagina, "12-modulo-escritorio-1280")
        pagina.locator(BOTON_ESCANEAR).click()
        pagina.wait_for_function(CAMARA_LISTA)
        pagina.get_by_role("button", name="Cerrar sesión", exact=True).click()
        pagina.wait_for_url(origen + "/empleado/acceso")
        assert _cierre(pagina) == 3
        print("Sin overflow horizontal a 320/390/768/1280 px; Escape, navegación y logout liberaron cada pista.")


@pytest.mark.parametrize(("caso", "ajuste", "aviso"), [
    ("CP-074", "NotAllowedError", "Se ha denegado el acceso a la cámara."),
    ("CP-075", "NotFoundError", "No se encontró una cámara disponible."),
    ("CP-076", "inseguro", "Para utilizar la cámara necesitas acceder mediante localhost o una conexión HTTPS segura."),
    ("CP-082", "incompatible", "No se puede usar el escáner en este navegador."),
    ("camara_ocupada", "NotReadableError", "La cámara está ocupada o no se puede iniciar."),
])
def test_fallback_en_navegador_con_api_simulada(
    playwright_navegador, servidor_aislado, caso, ajuste, aviso,
):
    from playwright.sync_api import expect

    origen = servidor_aislado
    with _chrome(playwright_navegador) as navegador:
        contexto = navegador.new_context(viewport={"width": 390, "height": 844})
        if ajuste == "inseguro":
            contexto.add_init_script("Object.defineProperty(window, 'isSecureContext', { value: false });")
            contexto.add_init_script("navigator.mediaDevices.getUserMedia = () => { throw Error('Acceso inesperado'); };")
        elif ajuste == "incompatible":
            contexto.add_init_script("Object.defineProperty(navigator, 'mediaDevices', { value: undefined });")
        else:
            contexto.add_init_script(f"""
                window.permisosSolicitados = 0;
                navigator.mediaDevices.getUserMedia = () => {{
                  window.permisosSolicitados++;
                  return Promise.reject(new DOMException('Resultado simulado', '{ajuste}'));
                }};
            """)
        pagina = contexto.new_page()
        _entrar_en_mostrador(pagina, origen)
        assert pagina.evaluate("window.permisosSolicitados || 0") == 0
        pagina.locator(BOTON_ESCANEAR).press("Enter")
        expect(pagina.get_by_text(aviso, exact=False)).to_be_visible()
        assert pagina.evaluate("window.permisosSolicitados || 0") == (0 if ajuste in {"inseguro", "incompatible"} else 1)
        expect(pagina.locator(CAMARA)).to_be_hidden()
        boton_manual = pagina.get_by_role("button", name="Verificar código", exact=True)
        expect(boton_manual).to_be_visible()
        if caso == "CP-074":
            _captura(pagina, "13-permiso-denegado-simulado")
            referencia = f"CAFE-CANJE:{uuid4()}"
            pagina.locator("#referencia-canje").fill(referencia)
            with pagina.expect_response(lambda respuesta: _es_post(respuesta, VERIFICAR)) as consulta:
                boton_manual.click()
            assert consulta.value.status == 404
            assert parse_qs(consulta.value.request.post_data)["referencia"] == [referencia]
            expect(pagina.get_by_text("No se encontró un canje válido para esta referencia.")).to_be_visible()
            _captura(pagina, "14-metodo-manual-post-real")
