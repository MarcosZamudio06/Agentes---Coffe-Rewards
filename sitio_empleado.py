"""Acceso local de un único empleado ficticio y operaciones propias de la demo."""
import os
import re
from hashlib import sha256
from pathlib import Path
from secrets import compare_digest
from urllib.parse import urlencode
from uuid import UUID

import psycopg
from fastapi import APIRouter, Depends, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from fidelizacion import (
    ClienteNoEncontrado, PagoNoConfirmado, ReferenciaDuplicada, ReferenciaNoDisponible,
    confirmar_pago_referencia, referencia_con_pago_confirmado,
)
from recompensas import (
    CostoDeRecompensaModificado, RecompensaNoDisponible, SaldoInsuficiente, SolicitudNoEncontrada,
    confirmar_canje, consultar_solicitudes_pendientes, solicitud_con_canje_confirmado,
)
from sesion_demo import Sesion, cerrar_sesion, crear_sesion, csrf_valido, fijar_cookie, sesion_actual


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


def _acceso(solicitud, *, estado=200, error=None):
    sesion = sesion_actual(solicitud)
    identificador = None
    if sesion is None:
        identificador, sesion = crear_sesion(solicitud)
    respuesta = plantillas.TemplateResponse(
        request=solicitud, name="empleado/acceso.html",
        context={"csrf": sesion.csrf, "error": error}, status_code=estado, headers=NO_CACHE,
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
def entrar_empleado(solicitud: Request, clave: str = Form(""), csrf: str = Form("")):
    empleado_id, version = _configuracion_empleado()
    if (
        not csrf_valido(sesion_actual(solicitud), csrf)
        or not 12 <= len(clave) <= 128
        or not compare_digest(sha256(clave.encode()).digest(), version)
    ):
        return _acceso(solicitud, estado=403, error="No pudimos validar el acceso de empleado.")
    identificador, _ = crear_sesion(solicitud, empleado_id=empleado_id, version_empleado=version)
    respuesta = redirigir_empleado("/empleado")
    fijar_cookie(respuesta, identificador)
    return respuesta


@rutas_empleado.post("/salir")
def salir_empleado(solicitud: Request, csrf: str = Form(""), sesion: Sesion = Depends(exigir_empleado)):
    exigir_csrf(sesion, csrf)
    respuesta = redirigir_empleado("/empleado/acceso")
    cerrar_sesion(solicitud, respuesta)
    return respuesta


def _operaciones(solicitud, sesion, *, estado=200, mensaje=None, operacion=None):
    try:
        pendientes = consultar_solicitudes_pendientes(operacion)
    except psycopg.Error as excepcion:
        pendientes = ()
        if mensaje is None:
            estado = 503 if isinstance(excepcion, psycopg.OperationalError) else 500
            mensaje = "No se pudieron consultar las solicitudes. Vuelve a intentarlo."
    return plantillas.TemplateResponse(
        request=solicitud, name="empleado/operaciones.html", status_code=estado, headers=NO_CACHE,
        context={
            "csrf": sesion.csrf, "pendientes": pendientes, "mensaje": mensaje, "error": estado >= 400,
            "operacion": operacion,
        },
    )


@rutas_empleado.get("/canjes", response_class=HTMLResponse)
def ver_canjes(
    solicitud: Request, operacion: UUID | None = None, resultado: str = "",
    canje: UUID | None = None, referencia: str = "",
):
    sesion = sesion_empleado(solicitud)
    if sesion is None:
        return redirigir_empleado("/empleado/acceso")
    estado, mensaje = 200, None
    try:
        if resultado == "confirmado" and canje is not None and solicitud_con_canje_confirmado(canje):
            mensaje = "La solicitud tiene un canje confirmado."
        elif (
            resultado == "pago" and 1 <= len(referencia) <= 100 and "\0" not in referencia
            and referencia_con_pago_confirmado(referencia)
        ):
            mensaje = "La referencia cuenta con confirmación interna de pago."
    except psycopg.Error as excepcion:
        estado = 503 if isinstance(excepcion, psycopg.OperationalError) else 500
        mensaje = "No se pudo verificar el resultado guardado."
    return _operaciones(solicitud, sesion, estado=estado, mensaje=mensaje, operacion=operacion)


@rutas_empleado.post("/canjes/{operacion}/confirmar", response_class=HTMLResponse)
def confirmar_solicitud(
    solicitud: Request, operacion: UUID, csrf: str = Form(""),
    sesion: Sesion = Depends(exigir_empleado),
):
    exigir_csrf(sesion, csrf)
    try:
        confirmar_canje(operacion, sesion.empleado_id)
    except (SolicitudNoEncontrada, ClienteNoEncontrado):
        estado, mensaje = 404, "No encontramos la solicitud."
    except RecompensaNoDisponible:
        estado, mensaje = 409, "La recompensa ya no está disponible. No se descontaron puntos."
    except SaldoInsuficiente:
        estado, mensaje = 409, "El saldo actual no alcanza. No se descontaron puntos."
    except CostoDeRecompensaModificado:
        estado, mensaje = 409, "El costo cambió. El cliente debe presentar una nueva solicitud."
    except psycopg.Error as excepcion:
        estado = 503 if isinstance(excepcion, psycopg.OperationalError) else 500
        mensaje = "No se pudo verificar el resultado. Consulta el estado antes de reintentar."
    else:
        return redirigir_empleado(f"/empleado/canjes?resultado=confirmado&canje={operacion}")
    return _operaciones(solicitud, sesion, estado=estado, mensaje=mensaje, operacion=operacion)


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
        return redirigir_empleado(f"/empleado/canjes?{consulta}")
    return _operaciones(solicitud, sesion, estado=estado, mensaje=mensaje)
