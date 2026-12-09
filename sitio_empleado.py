"""Acceso local de un único empleado ficticio y operaciones propias de la demo."""
import os
import re
from hashlib import sha256
from pathlib import Path
from secrets import compare_digest
from urllib.parse import urlencode

import psycopg
from fastapi import APIRouter, Depends, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from fidelizacion import (
    PagoNoConfirmado, ReferenciaDuplicada, ReferenciaNoDisponible,
    confirmar_pago_referencia, referencia_con_pago_confirmado,
)
from recompensas import (
    CanjeNoEncontrado, ReferenciaCanjeAmbigua, ReferenciaCanjeInvalida, consultar_entrega, registrar_entrega,
)
from sesion_demo import (
    Sesion, anunciar_entrega, cerrar_sesion, consumir_aviso_entrega, crear_sesion,
    csrf_valido, fijar_cookie, sesion_actual,
)


rutas_empleado = APIRouter(prefix="/empleado")
plantillas = Jinja2Templates(directory=Path(__file__).resolve().parent / "plantillas")
NO_CACHE = {"Cache-Control": "no-store"}


def _configuracion_empleado():
    empleado_id = os.environ.get("CAFE_EMPLEADO_ID", "")
    clave = os.environ.get("CAFE_EMPLEADO_CLAVE", "")
    if (os.environ.get("CAFE_DEMO_EMPLEADO") != "1"
            or not re.fullmatch(r"[a-zA-Z0-9_-]{1,40}", empleado_id)
            or not 12 <= len(clave) <= 128):
        raise HTTPException(404, headers=NO_CACHE)
    return empleado_id, sha256(clave.encode()).digest()


def sesion_empleado(solicitud: Request) -> Sesion | None:
    empleado_id, version = _configuracion_empleado()
    sesion = sesion_actual(solicitud)
    if (
        sesion and sesion.empleado_id == empleado_id and sesion.version_empleado
        and compare_digest(sesion.version_empleado, version)
    ):
        return sesion
    return None


def exigir_empleado(solicitud: Request) -> Sesion:
    sesion = sesion_empleado(solicitud)
    if sesion is None:
        raise HTTPException(403, "Se requiere una sesión autorizada de empleado.", headers=NO_CACHE)
    return sesion


def exigir_csrf(sesion: Sesion, csrf: str) -> None:
    if not csrf_valido(sesion, csrf):
        raise HTTPException(403, "La sesión cambió. Vuelve a abrir el formulario.", headers=NO_CACHE)


def redirigir_empleado(url: str) -> RedirectResponse:
    return RedirectResponse(url, status_code=303, headers=NO_CACHE)


def _acceso(solicitud, *, estado=200, error=None, empleado_id=""):
    sesion = sesion_actual(solicitud)
    identificador = None
    if sesion is None:
        identificador, sesion = crear_sesion(solicitud)
    respuesta = plantillas.TemplateResponse(
        request=solicitud, name="empleado/acceso.html",
        context={"csrf": sesion.csrf, "error": error, "empleado_id": empleado_id},
        status_code=estado, headers=NO_CACHE,
    )
    if identificador:
        fijar_cookie(respuesta, identificador)
    return respuesta


@rutas_empleado.get("/acceso", response_class=HTMLResponse)
def acceso_empleado(solicitud: Request):
    if sesion_empleado(solicitud):
        return redirigir_empleado("/empleado")
    return _acceso(solicitud)


@rutas_empleado.post("/acceso", response_class=HTMLResponse)
def entrar_empleado(
    solicitud: Request, empleado_id: str = Form(""), clave: str = Form(""), csrf: str = Form(""),
):
    perfil_id, version = _configuracion_empleado()
    if (
        not csrf_valido(sesion_actual(solicitud), csrf)
        or not re.fullmatch(r"[a-zA-Z0-9_-]{1,40}", empleado_id)
        or not compare_digest(empleado_id, perfil_id)
        or not 12 <= len(clave) <= 128
        or not compare_digest(sha256(clave.encode()).digest(), version)
    ):
        return _acceso(
            solicitud, estado=403, error="No pudimos validar el acceso de empleado.",
            empleado_id=empleado_id,
        )
    identificador, _ = crear_sesion(solicitud, empleado_id=perfil_id, version_empleado=version)
    respuesta = redirigir_empleado("/empleado")
    fijar_cookie(respuesta, identificador)
    return respuesta


@rutas_empleado.post("/salir")
def salir_empleado(solicitud: Request, csrf: str = Form(""), sesion: Sesion = Depends(exigir_empleado)):
    exigir_csrf(sesion, csrf)
    respuesta = redirigir_empleado("/empleado/acceso")
    cerrar_sesion(solicitud, respuesta)
    return respuesta


def _operaciones(solicitud, sesion, *, estado=200, mensaje=None):
    return plantillas.TemplateResponse(
        request=solicitud, name="empleado/operaciones.html", status_code=estado, headers=NO_CACHE,
        context={"csrf": sesion.csrf, "mensaje": mensaje, "error": estado >= 400},
    )


@rutas_empleado.get("/pagos", response_class=HTMLResponse)
def ver_pagos(solicitud: Request, resultado: str = "", referencia: str = ""):
    sesion = sesion_empleado(solicitud)
    if sesion is None:
        return redirigir_empleado("/empleado/acceso")
    estado, mensaje = 200, None
    try:
        if (
            resultado == "pago" and 1 <= len(referencia) <= 100 and "\0" not in referencia
            and referencia_con_pago_confirmado(referencia)
        ):
            mensaje = "La referencia cuenta con confirmación interna de pago."
    except psycopg.Error as excepcion:
        estado = 503 if isinstance(excepcion, psycopg.OperationalError) else 500
        mensaje = "No se pudo verificar el resultado guardado."
    return _operaciones(solicitud, sesion, estado=estado, mensaje=mensaje)


@rutas_empleado.post("/referencias/confirmar-pago", response_class=HTMLResponse)
def atestar_pago(
    solicitud: Request, referencia: str = Form(""), pago_confirmado: str = Form(""),
    csrf: str = Form(""), sesion: Sesion = Depends(exigir_empleado),
):
    exigir_csrf(sesion, csrf)
    referencia = referencia.strip()
    if not 1 <= len(referencia) <= 100 or "\0" in referencia:
        return _operaciones(solicitud, sesion, estado=422, mensaje="Introduce una referencia válida.")
    try:
        confirmar_pago_referencia(referencia, pago_confirmado=pago_confirmado == "1", empleado_id=sesion.empleado_id)
    except PagoNoConfirmado:
        estado, mensaje = 422, "Confirma el pago externo antes de guardar la evidencia."
    except ReferenciaNoDisponible:
        estado, mensaje = 404, "No se encontró la referencia precargada."
    except ReferenciaDuplicada:
        estado, mensaje = 409, "La referencia ya se acreditó. No se modificó el historial."
    except psycopg.Error as excepcion:
        estado = 503 if isinstance(excepcion, psycopg.OperationalError) else 500
        mensaje = "No se pudo verificar el resultado de la confirmación."
    else:
        consulta = urlencode({"resultado": "pago", "referencia": referencia})
        return redirigir_empleado(f"/empleado/pagos?{consulta}")
    return _operaciones(solicitud, sesion, estado=estado, mensaje=mensaje)


def _pagina_canjes(solicitud, sesion, *, estado=200, mensaje=None, referencia="", canje=None):
    return plantillas.TemplateResponse(
        request=solicitud, name="empleado/canjes.html", status_code=estado, headers=NO_CACHE,
        context={
            "csrf": sesion.csrf, "mensaje": mensaje, "error": estado >= 400,
            "referencia": referencia[:80], "canje": canje,
        },
    )


def _error_canje(solicitud, sesion, referencia, excepcion, *, escritura=False):
    if isinstance(excepcion, ReferenciaCanjeInvalida):
        estado, mensaje = 422, "Introduce la referencia completa del comprobante: CAFE-CANJE: seguido del código."
    elif isinstance(excepcion, CanjeNoEncontrado):
        estado, mensaje = 404, "No se encontró un canje válido para esta referencia."
    elif isinstance(excepcion, ReferenciaCanjeAmbigua):
        estado, mensaje = 409, "Esta referencia identifica más de un canje. No entregues la recompensa."
    else:
        estado = 503 if isinstance(excepcion, psycopg.OperationalError) else 500
        mensaje = (
            "No se pudo confirmar el registro de la entrega. Verifica el código antes de entregar."
            if escritura else "No se pudo verificar el comprobante. Inténtalo de nuevo."
        )
    return _pagina_canjes(solicitud, sesion, estado=estado, mensaje=mensaje, referencia=referencia)


_ERRORES_ENTREGA = (ReferenciaCanjeInvalida, CanjeNoEncontrado, ReferenciaCanjeAmbigua, psycopg.Error)


@rutas_empleado.get("/canjes", response_class=HTMLResponse)
def ver_canjes_empleado(solicitud: Request, referencia: str = "", aviso: str = ""):
    sesion = sesion_empleado(solicitud)
    if sesion is None:
        return redirigir_empleado("/empleado/acceso")
    if not referencia:
        return _pagina_canjes(solicitud, sesion)
    try:
        canje = consultar_entrega(referencia)
    except _ERRORES_ENTREGA as excepcion:
        return _error_canje(solicitud, sesion, referencia, excepcion)
    mensaje = None
    if (canje["estado_entrega"] == "ENTREGADO" and canje["empleado_entrega"] == sesion.empleado_id
            and consumir_aviso_entrega(sesion, aviso, f"CAFE-CANJE:{canje['operacion']}")):
        mensaje = "Entrega registrada correctamente. Puedes entregar la recompensa al cliente."
    return _pagina_canjes(solicitud, sesion, referencia=referencia, canje=canje, mensaje=mensaje)


@rutas_empleado.post("/canjes/verificar", response_class=HTMLResponse)
def verificar_canje_empleado(
    solicitud: Request, referencia: str = Form(""), csrf: str = Form(""),
    sesion: Sesion = Depends(exigir_empleado),
):
    exigir_csrf(sesion, csrf)
    try:
        canje = consultar_entrega(referencia)
    except _ERRORES_ENTREGA as excepcion:
        return _error_canje(solicitud, sesion, referencia, excepcion)
    return _pagina_canjes(solicitud, sesion, referencia=referencia, canje=canje)


@rutas_empleado.post("/canjes/entregar", response_class=HTMLResponse)
def entregar_canje_empleado(
    solicitud: Request, referencia: str = Form(""), csrf: str = Form(""),
    sesion: Sesion = Depends(exigir_empleado),
):
    exigir_csrf(sesion, csrf)
    try:
        registrada, canje = registrar_entrega(referencia, sesion.empleado_id)
    except _ERRORES_ENTREGA as excepcion:
        return _error_canje(solicitud, sesion, referencia, excepcion, escritura=True)
    if not registrada:
        return _pagina_canjes(solicitud, sesion, estado=409, referencia=referencia, canje=canje)

    referencia = f"CAFE-CANJE:{canje['operacion']}"
    consulta = urlencode({"referencia": referencia, "aviso": anunciar_entrega(sesion, referencia)})
    return redirigir_empleado(f"/empleado/canjes?{consulta}")
