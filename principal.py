from pathlib import Path
from urllib.parse import urlencode

import psycopg
from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from fidelizacion import (
    ClienteNoEncontrado,
    ReferenciaDuplicada,
    consultar_cliente,
    interpretar_importe,
    registrar_compra,
)


DIRECTORIO_PROYECTO = Path(__file__).resolve().parent

aplicacion = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
aplicacion.mount(
    "/estaticos",
    StaticFiles(directory=DIRECTORIO_PROYECTO / "estaticos"),
    name="estaticos",
)
plantillas = Jinja2Templates(directory=DIRECTORIO_PROYECTO / "plantillas")


def _pagina(
    solicitud,
    codigo="",
    cliente=None,
    saldo=0,
    historial=(),
    error=None,
    confirmacion=None,
    estado=200,
):
    return plantillas.TemplateResponse(
        request=solicitud,
        name="inicio.html",
        context={
            "codigo": codigo,
            "cliente": cliente,
            "saldo": saldo,
            "historial": historial,
            "error": error,
            "confirmacion": confirmacion,
        },
        status_code=estado,
    )


def _error_bd(solicitud, codigo, excepcion):
    if isinstance(excepcion, psycopg.OperationalError):
        return _pagina(
            solicitud, codigo, error="No se pudo conectar a PostgreSQL local.", estado=503
        )
    return _pagina(
        solicitud, codigo, error="No se pudo completar la operación en PostgreSQL.", estado=500
    )


def _texto_valido(texto: str, limite: int) -> bool:
    return 1 <= len(texto) <= limite and "\0" not in texto


@aplicacion.get("/", response_class=HTMLResponse)
def inicio(solicitud: Request, codigo: str = "", compra: str = ""):
    codigo = codigo.strip()
    if not codigo:
        return _pagina(solicitud)
    if not _texto_valido(codigo, 40):
        return _pagina(solicitud, error="Introduce un código válido.", estado=422)

    try:
        cliente, saldo, historial = consultar_cliente(codigo)
    except ClienteNoEncontrado:
        return _pagina(solicitud, codigo, error="No se encontró el cliente.", estado=404)
    except psycopg.Error as excepcion:
        return _error_bd(solicitud, codigo, excepcion)

    confirmacion = None
    if compra and any(str(fila["compra_id"]) == compra for fila in historial):
        confirmacion = "Compra registrada. Los puntos se acreditaron al cliente."
    return _pagina(solicitud, codigo, cliente, saldo, historial, confirmacion=confirmacion)


@aplicacion.post("/compras", response_class=HTMLResponse)
def crear_compra(
    solicitud: Request,
    codigo: str = Form(""),
    referencia: str = Form(""),
    importe: str = Form(""),
):
    codigo, referencia = codigo.strip(), referencia.strip()
    if not _texto_valido(codigo, 40):
        return _pagina(solicitud, error="Introduce un código válido.", estado=422)
    if not _texto_valido(referencia, 100):
        return _pagina(
            solicitud, codigo, error="Introduce una referencia de hasta 100 caracteres.",
            estado=422,
        )
    try:
        importe_validado = interpretar_importe(importe)
    except ValueError as excepcion:
        return _pagina(solicitud, codigo, error=str(excepcion), estado=422)

    try:
        compra = registrar_compra(codigo, referencia, importe_validado)
    except ClienteNoEncontrado:
        return _pagina(solicitud, codigo, error="No se encontró el cliente.", estado=404)
    except ReferenciaDuplicada:
        return _pagina(
            solicitud, codigo, error="La referencia ya está registrada. No se sumaron puntos.",
            estado=409,
        )
    except psycopg.Error as excepcion:
        return _error_bd(solicitud, codigo, excepcion)

    consulta = urlencode({"codigo": codigo, "compra": compra})
    return RedirectResponse(url=f"/?{consulta}", status_code=303)
