"""Consultas y acreditación de compras para perfiles ficticios."""
import persistencia as datos
from fidelizacion import (
    ClienteNoEncontrado,
    PagoNoConfirmado,
    ReferenciaDuplicada,
    ReferenciaNoDisponible,
    calcular_puntos,
)


def buscar_perfil(correo: str):
    with datos.conectar() as conexion:
        return datos.buscar_perfil(conexion, correo)


def consultar_perfil(cliente_id: int):
    with datos.conectar() as conexion:
        perfil = datos.obtener_perfil(conexion, cliente_id)
        if perfil is None:
            raise ClienteNoEncontrado
        return perfil, datos.saldo_cliente(conexion, cliente_id)


def historial_compras(cliente_id: int, limite: int | None = None):
    with datos.conectar() as conexion:
        return datos.historial_compras(conexion, cliente_id, limite)


def compras_pendientes(cliente_id: int):
    with datos.conectar() as conexion:
        return datos.compras_pendientes(conexion, cliente_id)


def bloquear_perfil(conexion, cliente_id: int) -> None:
    """Serializa operaciones sobre el libro de un único cliente."""
    if datos.bloquear_perfil(conexion, cliente_id) is None:
        raise ClienteNoEncontrado


def acreditar_compra(cliente_id: int, referencia: str) -> int:
    with datos.conectar() as conexion:
        datos.usar_lectura_confirmada(conexion)
        bloquear_perfil(conexion, cliente_id)
        pendiente = datos.bloquear_referencia(conexion, referencia, cliente_id)
        if pendiente is None:
            raise ReferenciaNoDisponible
        if pendiente["compra_id"] is not None:
            raise ReferenciaDuplicada
        if pendiente["pago_confirmado_en"] is None or pendiente["pago_confirmado_por"] is None:
            raise PagoNoConfirmado
        compra = datos.guardar_compra(
            conexion, cliente_id, referencia, pendiente["importe"], pendiente["pago_confirmado_por"],
            fecha=pendiente["fecha"], pago_en=pendiente["pago_confirmado_en"],
        )
        if compra is None:
            raise ReferenciaDuplicada
        datos.guardar_credito(conexion, compra["id"], calcular_puntos(pendiente["importe"]))
        datos.enlazar_compra(conexion, referencia, compra["id"])
        return compra["id"]
