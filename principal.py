from os import environ
from pathlib import Path
from urllib.parse import urlencode

import psycopg
from fastapi import Depends, FastAPI, Form, HTTPException, Request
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

from sitio_cliente import rutas_cliente


DIRECTORIO_PROYECTO = Path(__file__).resolve().parent

aplicacion = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
aplicacion.mount(
    "/estaticos",
    StaticFiles(directory=DIRECTORIO_PROYECTO / "estaticos"),
    name="estaticos",
)
aplicacion.include_router(rutas_cliente)
plantillas = Jinja2Templates(directory=DIRECTORIO_PROYECTO / "plantillas")


def _solo_empleado_demo():
    if environ.get("CAFE_DEMO_EMPLEADO") != "1":
        raise HTTPException(404)


def _url_cliente(codigo, **parametros):
    return "/empleado?" + urlencode({"codigo": codigo, **parametros})


def _pagina(
    solicitud, codigo="", datos=None, *, errores=None, borrador=None,
    abrir_compra=False, confirmacion=None, estado=200,
):
    cliente, saldo, historial = datos if datos is not None else (None, None, ())
    return plantillas.TemplateResponse(
        request=solicitud,
        name="inicio.html",
        context={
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


@aplicacion.get("/empleado", response_class=HTMLResponse, dependencies=[Depends(_solo_empleado_demo)])
def inicio(solicitud: Request, codigo: str | None = None, compra: str = "", registrar: str = ""):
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


@aplicacion.post("/empleado/compras", response_class=HTMLResponse, dependencies=[Depends(_solo_empleado_demo)])
def crear_compra(
    solicitud: Request,
    codigo: str = Form(""),
    referencia: str = Form(""),
    importe: str = Form(""),
):
    codigo = codigo.strip()
    borrador = {"referencia": referencia, "importe": importe}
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
        compra = registrar_compra(codigo, referencia, importe_validado)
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

    return RedirectResponse(url=_url_cliente(codigo, compra=compra), status_code=303)
