"""Sesiones de demostración efímeras, confinadas a un proceso."""
from dataclasses import dataclass
from secrets import compare_digest, token_urlsafe
from threading import Lock
from time import monotonic

from fastapi import Request, Response


COOKIE = "cafe_demo"
_DURACION = 8 * 60 * 60
_LIMITE = 1024
_sesiones = {}
_cerrojo = Lock()


@dataclass(frozen=True)
class Sesion:
    cliente_id: int | None
    csrf: str
    caduca: float
    empleado_id: str | None = None
    version_empleado: bytes | None = None


def sesion_actual(solicitud: Request) -> Sesion | None:
    identificador = solicitud.cookies.get(COOKIE)
    with _cerrojo:
        sesion = _sesiones.get(identificador)
        if sesion and sesion.caduca <= monotonic():
            _sesiones.pop(identificador, None)
            return None
        return sesion


def crear_sesion(
    solicitud: Request, cliente_id: int | None = None, *,
    empleado_id: str | None = None, version_empleado: bytes | None = None,
) -> tuple[str, Sesion]:
    if cliente_id is not None and empleado_id is not None:
        raise ValueError("Una sesión no puede representar dos cuentas.")
    identificador = token_urlsafe(32)
    ahora = monotonic()
    sesion = Sesion(cliente_id, token_urlsafe(32), ahora + _DURACION, empleado_id, version_empleado)
    with _cerrojo:
        _sesiones.pop(solicitud.cookies.get(COOKIE), None)
        for clave, anterior in tuple(_sesiones.items()):
            if anterior.caduca <= ahora:
                _sesiones.pop(clave)
        if len(_sesiones) >= _LIMITE:
            _sesiones.pop(next(iter(_sesiones)))
        _sesiones[identificador] = sesion
    return identificador, sesion


def fijar_cookie(respuesta: Response, identificador: str) -> None:
    # Sin Secure porque la demostración escucha exclusivamente en HTTP loopback.
    respuesta.set_cookie(COOKIE, identificador, httponly=True, samesite="strict")


def cerrar_sesion(solicitud: Request, respuesta: Response) -> None:
    with _cerrojo:
        _sesiones.pop(solicitud.cookies.get(COOKIE), None)
    respuesta.delete_cookie(COOKIE, httponly=True, samesite="strict")


def csrf_valido(sesion: Sesion | None, csrf: str) -> bool:
    return bool(sesion and csrf.isascii() and compare_digest(sesion.csrf, csrf))
