"""Pantallas SSR y formularios del recorrido del cliente."""
import logging
import re
from pathlib import Path
from uuid import UUID, uuid4
from zoneinfo import ZoneInfo

import psycopg
from fastapi import APIRouter, Form, Request, Response
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from segno import make_qr

from fidelizacion import ClienteNoEncontrado, PagoNoConfirmado, ReferenciaDuplicada, ReferenciaNoDisponible
from perfiles import (
    acreditar_compra,
    buscar_perfil,
    compras_pendientes,
    consultar_perfil,
    historial_compras,
)
from recompensas import (
    CostoDeRecompensaModificado,
    OperacionDeCanjeReutilizada,
    RecompensaNoDisponible,
    SaldoInsuficiente,
    canjear,
    consultar_recompensas,
)
from sesion_demo import cerrar_sesion, crear_sesion, csrf_valido, fijar_cookie, sesion_actual


rutas_cliente = APIRouter()
plantillas = Jinja2Templates(directory=Path(__file__).resolve().parent / "plantillas")
_NO_CACHE = {"Cache-Control": "no-store"}
_REGISTRO = logging.getLogger(__name__)
_CORREO = re.compile(r"[^@\s]+@[^@\s]+\.[^@\s]+")
_MESES = "ene feb mar abr may jun jul ago sept oct nov dic".split()
_HORA_LOCAL = ZoneInfo("America/Mexico_City")


def _fecha_corta(fecha):
    local = fecha.astimezone(_HORA_LOCAL)
    return f"{local.day} {_MESES[local.month - 1]} {local.year}"


plantillas.env.filters["fecha_corta"] = _fecha_corta


def redirigir(ruta: str) -> RedirectResponse:
    return RedirectResponse(ruta, status_code=303, headers=_NO_CACHE)


def pagina_cliente(solicitud: Request, plantilla: str, *, estado: int = 200, **datos) -> Response:
    return plantillas.TemplateResponse(
        request=solicitud,
        name=f"cliente/{plantilla}.html",
        context={"cliente": None, "seccion": plantilla, **datos},
        status_code=estado,
        headers=_NO_CACHE,
    )


def fallo_bd(solicitud, excepcion, *, mensaje="No pudimos consultar tus datos. Intenta de nuevo."):
    estado = 503 if isinstance(excepcion, psycopg.OperationalError) else 500
    if isinstance(excepcion, (psycopg.errors.UndefinedColumn, psycopg.errors.UndefinedTable)):
        _REGISTRO.error(
            "Esquema de PostgreSQL incompatible en %s %s (SQLSTATE %s).",
            solicitud.method, solicitud.url.path, excepcion.sqlstate,
        )
        mensaje = "La base de datos de la demo no está preparada. Revisa las migraciones del README."
    return pagina_cliente(solicitud, "estado", estado=estado, mensaje=mensaje)


def cargar_perfil(solicitud: Request):
    sesion = sesion_actual(solicitud)
    if not sesion or sesion.cliente_id is None:
        return redirigir("/")
    try:
        cliente, saldo = consultar_perfil(sesion.cliente_id)
    except ClienteNoEncontrado:
        respuesta = redirigir("/")
        cerrar_sesion(solicitud, respuesta)
        return respuesta
    except psycopg.Error as excepcion:
        return fallo_bd(solicitud, excepcion)
    return sesion, {"cliente": cliente, "saldo": saldo, "csrf": sesion.csrf}


def _acceso(solicitud, sesion=None, **datos):
    if sesion is None:
        identificador, sesion = crear_sesion(solicitud)
        respuesta = pagina_cliente(solicitud, "acceso", csrf=sesion.csrf, **datos)
        fijar_cookie(respuesta, identificador)
        return respuesta
    return pagina_cliente(solicitud, "acceso", csrf=sesion.csrf, **datos)


@rutas_cliente.get("/", response_class=HTMLResponse)
def acceso(solicitud: Request):
    sesion = sesion_actual(solicitud)
    if sesion and sesion.cliente_id is not None:
        return redirigir("/inicio")
    return _acceso(solicitud, sesion)


@rutas_cliente.post("/acceso", response_class=HTMLResponse)
def entrar(solicitud: Request, correo: str = Form(""), csrf: str = Form("")):
    sesion = sesion_actual(solicitud)
    if sesion and sesion.cliente_id is not None:
        return redirigir("/inicio")
    if not csrf_valido(sesion, csrf):
        return _acceso(solicitud, sesion, estado=403, error="Vuelve a intentar el acceso.")
    correo = correo.strip().lower()
    if len(correo) > 254 or "\0" in correo or not _CORREO.fullmatch(correo):
        return _acceso(
            solicitud, sesion, estado=422, correo=correo[:254],
            error="Introduce un correo electrónico válido.",
        )
    try:
        cliente = buscar_perfil(correo)
    except psycopg.Error as excepcion:
        return fallo_bd(solicitud, excepcion)
    if cliente is None:
        return _acceso(
            solicitud, sesion, estado=404, correo=correo,
            error="No encontramos ese correo. Usa uno de los perfiles ficticios de la demo.",
        )

    identificador, _ = crear_sesion(solicitud, cliente["id"])
    respuesta = redirigir("/inicio")
    fijar_cookie(respuesta, identificador)
    return respuesta


@rutas_cliente.post("/salir")
def salir(solicitud: Request, csrf: str = Form("")):
    sesion = sesion_actual(solicitud)
    if not sesion or sesion.cliente_id is None:
        return redirigir("/")
    if not csrf_valido(sesion, csrf):
        return pagina_cliente(
            solicitud, "estado", estado=403, mensaje="La sesión cambió. Vuelve a abrir tu perfil."
        )
    respuesta = redirigir("/")
    cerrar_sesion(solicitud, respuesta)
    return respuesta


@rutas_cliente.get("/inicio", response_class=HTMLResponse)
def inicio_cliente(solicitud: Request):
    contexto = cargar_perfil(solicitud)
    if isinstance(contexto, Response):
        return contexto
    sesion, datos = contexto
    try:
        historial = historial_compras(sesion.cliente_id, limite=3)
    except psycopg.Error as excepcion:
        return fallo_bd(solicitud, excepcion)
    return pagina_cliente(solicitud, "inicio", historial=historial, **datos)


def _pagina_compras(solicitud, sesion, datos, vista, compra=None, *, estado=200, mensaje=None, referencia=""):
    try:
        historial = historial_compras(sesion.cliente_id) if vista == "historial" else ()
        pendientes = compras_pendientes(sesion.cliente_id) if vista == "pendientes" else ()
    except psycopg.Error as excepcion:
        if mensaje is not None:
            return pagina_cliente(solicitud, "estado", estado=estado, mensaje=mensaje)
        return fallo_bd(solicitud, excepcion, mensaje="No pudimos consultar tus compras. Intenta de nuevo.")
    confirmacion = next((fila for fila in historial if str(fila["id"]) == compra), None)
    texto_confirmacion = None
    if confirmacion:
        puntos = confirmacion["puntos"]
        unidad = "punto acreditado" if puntos == 1 else "puntos acreditados"
        texto_confirmacion = f"Compra registrada. {puntos} {unidad}."
    return pagina_cliente(
        solicitud, "compras", vista=vista, historial=historial, pendientes=pendientes,
        estado=estado, mensaje=mensaje, confirmacion=texto_confirmacion, referencia=referencia, **datos,
    )


@rutas_cliente.get("/compras", response_class=HTMLResponse)
def ver_compras(solicitud: Request, vista: str = "historial", compra: str | None = None):
    contexto = cargar_perfil(solicitud)
    if isinstance(contexto, Response):
        return contexto
    sesion, datos = contexto
    vista = "pendientes" if vista == "pendientes" else "historial"
    return _pagina_compras(solicitud, sesion, datos, vista, compra)


@rutas_cliente.post("/compras/acreditar", response_class=HTMLResponse)
def registrar_referencia(
    solicitud: Request, referencia: str = Form(""), csrf: str = Form("")
):
    contexto = cargar_perfil(solicitud)
    if isinstance(contexto, Response):
        return contexto
    sesion, datos = contexto
    referencia = referencia.strip()
    if not csrf_valido(sesion, csrf):
        return _pagina_compras(
            solicitud, sesion, datos, "pendientes", estado=403,
            mensaje="La sesión cambió. Selecciona de nuevo la compra.",
        )
    if not 1 <= len(referencia) <= 100 or "\0" in referencia:
        return _pagina_compras(
            solicitud, sesion, datos, "pendientes", estado=422,
            mensaje="Introduce una referencia válida.", referencia=referencia[:100],
        )
    try:
        compra = acreditar_compra(sesion.cliente_id, referencia)
    except (ClienteNoEncontrado, ReferenciaNoDisponible):
        estado, mensaje = 404, "No encontramos esa referencia en tu cuenta."
    except ReferenciaDuplicada:
        estado, mensaje = 409, "Esa compra ya está acreditada. Consulta tu historial."
    except PagoNoConfirmado:
        estado, mensaje = 409, "El pago aún no tiene confirmación de un empleado."
    except psycopg.Error as excepcion:
        estado = 503 if isinstance(excepcion, psycopg.OperationalError) else 500
        mensaje = "No pudimos confirmar la compra. Revisa tu historial antes de volver a intentarlo."
    else:
        return redirigir(f"/compras?compra={compra}")
    return _pagina_compras(
        solicitud, sesion, datos, "pendientes", estado=estado, mensaje=mensaje, referencia=referencia,
    )


def _pagina_recompensas(
    solicitud, contexto, *, elegir=None, canje=None, operacion=None, estado=200, mensaje=None,
):
    sesion, datos = contexto
    try:
        catalogo, recientes, confirmado = consultar_recompensas(
            sesion.cliente_id, canje, operacion,
        )
    except psycopg.Error as excepcion:
        return fallo_bd(solicitud, excepcion)

    elegida = None
    for recompensa in catalogo:
        diferencia = datos["saldo"] - recompensa["costo_puntos"]
        recompensa["faltantes"] = max(0, -diferencia)
        if diferencia >= 0:
            recompensa["restante"] = diferencia
            recompensa["operacion"] = uuid4()
        if recompensa["id"] == elegir:
            elegida = recompensa

    if elegir is not None:
        if elegida is None:
            estado, mensaje = 404, "Esta recompensa ya no está disponible."
        elif elegida["faltantes"]:
            estado, mensaje = 409, _mensaje_puntos(elegida["faltantes"])
            elegida = None
    confirmacion = comprobante = None
    if confirmado and elegir is None and estado == 200:
        puntos = confirmado["puntos_descontados"]
        unidad = "punto descontado" if puntos == 1 else "puntos descontados"
        confirmacion = f"Canje confirmado. {confirmado['nombre']} · {puntos} {unidad}."
        referencia = f"CAFE-CANJE:{confirmado['operacion']}"
        try:
            imagen_qr = make_qr(referencia).svg_data_uri(border=4, dark="#000", light="#fff")
        except Exception:
            # Solo falla la presentación: el canje persistido sigue disponible por GET.
            _REGISTRO.exception("No se pudo generar la imagen del comprobante de canje.")
            imagen_qr = None
        comprobante = {
            "id": confirmado["id"], "fecha": confirmado["fecha"],
            "detalle": f"{confirmado['nombre']} · {puntos} {unidad}",
            "qr": imagen_qr,
            "referencia": referencia, "estado_entrega": confirmado["estado_entrega"],
            "fecha_entrega": confirmado["fecha_entrega"],
        }
    elif (canje is not None or operacion is not None) and elegir is None and estado == 200:
        estado, mensaje = 404, "No encontramos ese comprobante en tu cuenta."
    return pagina_cliente(
        solicitud, "recompensas", catalogo=catalogo, recientes=recientes, elegida=elegida,
        estado=estado, mensaje=mensaje, confirmacion=confirmacion, comprobante=comprobante,
        **datos,
    )


def _mensaje_puntos(faltantes):
    return "Te falta 1 punto." if faltantes == 1 else f"Te faltan {faltantes} puntos."


@rutas_cliente.get("/recompensas", response_class=HTMLResponse)
def ver_recompensas(
    solicitud: Request, elegir: int | None = None, canje: int | None = None, solicitud_canje: UUID | None = None,
):
    contexto = cargar_perfil(solicitud)
    if isinstance(contexto, Response):
        return contexto
    if canje is not None and not 0 < canje <= 2147483647:
        return _pagina_recompensas(solicitud, contexto, estado=404, mensaje="No encontramos ese comprobante en tu cuenta.")
    return _pagina_recompensas(solicitud, contexto, elegir=elegir, canje=canje, operacion=solicitud_canje)


@rutas_cliente.post("/recompensas/canjear", response_class=HTMLResponse)
def confirmar_canje_cliente(
    solicitud: Request, recompensa_id: int = Form(0), operacion: str = Form(""), csrf: str = Form(""),
    costo_confirmado: int = Form(0), cliente_id: str = Form(""),
):
    contexto = cargar_perfil(solicitud)
    if isinstance(contexto, Response):
        return contexto
    sesion, _ = contexto
    if not csrf_valido(sesion, csrf):
        return _pagina_recompensas(
            solicitud, contexto, estado=403, mensaje="La sesión cambió. Elige de nuevo la recompensa.",
        )
    if cliente_id and cliente_id != str(sesion.cliente_id):
        return _pagina_recompensas(
            solicitud, contexto, estado=403, mensaje="Solo puedes canjear con tus propios puntos.",
        )
    try:
        if len(operacion) != 36 or not 0 < recompensa_id <= 2147483647:
            raise ValueError
        identificador = UUID(operacion)
    except ValueError:
        return _pagina_recompensas(
            solicitud, contexto, estado=422, mensaje="No reconocimos la operación. Elige de nuevo la recompensa.",
        )

    try:
        canje = canjear(sesion.cliente_id, recompensa_id, identificador, costo_confirmado)
    except ClienteNoEncontrado:
        respuesta = redirigir("/")
        cerrar_sesion(solicitud, respuesta)
        return respuesta
    except RecompensaNoDisponible:
        estado, mensaje = 404, "Esta recompensa ya no está disponible."
    except CostoDeRecompensaModificado:
        estado, mensaje = 409, "El costo de esta recompensa cambió. Revisa el precio y confirma de nuevo."
    except SaldoInsuficiente as excepcion:
        estado, mensaje = 409, _mensaje_puntos(excepcion.faltantes)
    except OperacionDeCanjeReutilizada:
        estado, mensaje = 409, "Esta operación ya se usó. Elige de nuevo la recompensa."
    except psycopg.Error as excepcion:
        return fallo_bd(
            solicitud, excepcion,
            mensaje="No pudimos comprobar el resultado. Revisa tu historial antes de volver a canjear.",
        )
    else:
        return redirigir(f"/recompensas?canje={canje}")

    contexto = cargar_perfil(solicitud)
    if isinstance(contexto, Response):
        return contexto
    return _pagina_recompensas(solicitud, contexto, estado=estado, mensaje=mensaje)
