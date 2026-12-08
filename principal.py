from pathlib import Path
from urllib.parse import urlencode

import psycopg
from fastapi import Depends, FastAPI, Form, Request
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from fidelizacion import (
    ClienteNoEncontrado,
    PagoNoConfirmado,
    ReferenciaDuplicada,
    consultar_cliente,
    interpretar_importe,
    registrar_compra,
)

from sesion_demo import Sesion, sesion_actual
from sitio_cliente import rutas_cliente
from sitio_empleado import (
    NO_CACHE, exigir_csrf, exigir_empleado, redirigir_empleado, rutas_empleado, sesion_empleado,
)


DIRECTORIO_PROYECTO = Path(__file__).resolve().parent

aplicacion = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
aplicacion.mount(
    "/estaticos",
    StaticFiles(directory=DIRECTORIO_PROYECTO / "estaticos"),
    name="estaticos",
)
aplicacion.include_router(rutas_cliente)
aplicacion.include_router(rutas_empleado)
plantillas = Jinja2Templates(directory=DIRECTORIO_PROYECTO / "plantillas")


@aplicacion.get("/favicon.ico")
def favicon():
    return FileResponse(DIRECTORIO_PROYECTO / "estaticos" / "favicon.svg", media_type="image/svg+xml")


def _url_cliente(codigo, **parametros):
    return "/empleado?" + urlencode({"codigo": codigo, **parametros})


def _pagina(
    solicitud, codigo="", datos=None, *, errores=None, borrador=None,
    abrir_compra=False, confirmacion=None, estado=200,
):
    cliente, saldo, historial = datos if datos is not None else (None, None, ())
    sesion = sesion_actual(solicitud)
    return plantillas.TemplateResponse(
        request=solicitud,
        name="inicio.html",
        context={
            "csrf": sesion.csrf if sesion else "",
            "codigo": codigo,
            "cliente": cliente,
            "saldo": saldo,
            "historial": historial,
            "errores": errores or {},
            "borrador": borrador,
            "abrir_compra": abrir_compra,
            "confirmacion": confirmacion,
            "url_cliente": _url_cliente(codigo),
            "url_registrar": _url_cliente(codigo, registrar="1") + "#registro",
        },
        status_code=estado,
        headers=NO_CACHE,
    )


def _estado_bd(excepcion):
    return 503 if isinstance(excepcion, psycopg.OperationalError) else 500


def _texto_valido(texto: str, limite: int) -> bool:
    return 1 <= len(texto) <= limite and "\0" not in texto


def _cliente_no_encontrado(solicitud, codigo, borrador=None):
    return _pagina(
        solicitud, codigo, borrador=borrador, estado=404,
        errores={"codigo": "No encontramos ese cliente. Revisa el código e inténtalo de nuevo."},
    )


def _recuperar_compra(solicitud, codigo, borrador, errores, estado):
    try:
        datos = consultar_cliente(codigo)
    except ClienteNoEncontrado:
        return _pagina(
            solicitud, codigo, borrador=borrador,
            errores={**errores, "codigo": "No encontramos ese cliente. Revisa el código."},
            estado=estado,
        )
    except psycopg.Error:
        return _pagina(
            solicitud, codigo, borrador=borrador,
            errores={
                **errores,
                "consulta": "No pudimos cargar el saldo ni el historial. Consulta al cliente de nuevo.",
            },
            # La relectura secundaria no cambia el resultado de la solicitud original.
            estado=estado,
        )
    return _pagina(
        solicitud, codigo, datos, borrador=borrador, errores=errores,
        abrir_compra=True, estado=estado,
    )


@aplicacion.get("/empleado", response_class=HTMLResponse)
def inicio(solicitud: Request, codigo: str | None = None, compra: str = "", registrar: str = ""):
    if sesion_empleado(solicitud) is None:
        return redirigir_empleado("/empleado/acceso")
    if codigo is None:
        return _pagina(solicitud)
    codigo = codigo.strip()
    if not _texto_valido(codigo, 40):
        return _pagina(
            solicitud, codigo, errores={"codigo": "Introduce un código de cliente válido."},
            estado=422,
        )

    try:
        datos = consultar_cliente(codigo)
    except ClienteNoEncontrado:
        return _cliente_no_encontrado(solicitud, codigo)
    except psycopg.Error as excepcion:
        return _pagina(
            solicitud, codigo, estado=_estado_bd(excepcion),
            errores={"consulta": "No pudimos consultar al cliente. Vuelve a intentarlo en un momento."},
        )

    confirmacion = next(
        (fila for fila in datos[2] if str(fila["compra_id"]) == compra and fila["puntos"] is not None),
        None,
    ) if compra else None
    return _pagina(
        solicitud, codigo, datos, confirmacion=confirmacion,
        abrir_compra=registrar == "1",
    )


@aplicacion.post("/empleado/compras", response_class=HTMLResponse)
def crear_compra(
    solicitud: Request,
    codigo: str = Form(""),
    referencia: str = Form(""),
    importe: str = Form(""),
    pago_confirmado: str = Form(""),
    csrf: str = Form(""),
    sesion: Sesion = Depends(exigir_empleado),
):
    exigir_csrf(sesion, csrf)
    codigo = codigo.strip()
    borrador = {"referencia": referencia, "importe": importe, "pago_confirmado": pago_confirmado == "1"}
    if not _texto_valido(codigo, 40):
        return _pagina(
            solicitud, codigo, borrador=borrador, estado=422,
            errores={"codigo": "Introduce un código de cliente válido."},
        )

    referencia = referencia.strip()
    errores = {}
    if not _texto_valido(referencia, 100):
        errores["referencia"] = "Introduce la referencia de compra (máximo 100 caracteres)."
    try:
        # El teclado decimal puede introducir coma; el dominio recibe una representación con punto.
        importe_validado = interpretar_importe(importe.replace(",", ".", 1))
    except ValueError as excepcion:
        errores["importe"] = str(excepcion)
    if errores:
        return _recuperar_compra(solicitud, codigo, borrador, errores, 422)

    try:
        compra = registrar_compra(
            codigo, referencia, importe_validado,
            pago_confirmado=pago_confirmado == "1", empleado_id=sesion.empleado_id,
        )
    except PagoNoConfirmado:
        return _recuperar_compra(
            solicitud, codigo, borrador,
            {"pago": "Confirma el pago externo antes de registrar la compra."}, 409,
        )
    except ClienteNoEncontrado:
        return _cliente_no_encontrado(solicitud, codigo, borrador)
    except ReferenciaDuplicada:
        return _recuperar_compra(
            solicitud, codigo, borrador,
            {"referencia": "Esta referencia ya está registrada. Usa otra para una compra distinta."},
            409,
        )
    except psycopg.Error as excepcion:
        return _recuperar_compra(
            solicitud, codigo, borrador,
            {"compra": "No pudimos confirmar la compra. Revisa el historial antes de volver a enviarla."},
            _estado_bd(excepcion),
        )

    return redirigir_empleado(_url_cliente(codigo, compra=compra))
