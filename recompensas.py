"""Canjes autónomos y entregas de recompensas."""
import re
from uuid import UUID

import persistencia as datos
from perfiles import bloquear_perfil


class RecompensaNoDisponible(Exception):
    pass


class SaldoInsuficiente(Exception):
    def __init__(self, faltantes: int):
        self.faltantes = faltantes


class OperacionDeCanjeReutilizada(Exception):
    pass


class CostoDeRecompensaModificado(Exception):
    pass


def consultar_recompensas(cliente_id: int, canje_id: int | None = None, operacion: UUID | None = None):
    with datos.conectar() as conexion:
        catalogo = datos.catalogo_activo(conexion)
        recientes = datos.historial_canjes(conexion, cliente_id)
        if canje_id is None and operacion is not None:
            previo = datos.canje_por_operacion(conexion, cliente_id, operacion)
            canje_id = previo["id"] if previo else None
        confirmado = datos.canje_del_cliente(conexion, cliente_id, canje_id) if canje_id else None
    return catalogo, recientes, confirmado


def _validar_canje(conexion, cliente_id, recompensa_id, costo_confirmado):
    recompensa = datos.recompensa_para_canje(conexion, recompensa_id)
    if recompensa is None or not recompensa["activa"]:
        raise RecompensaNoDisponible
    costo = recompensa["costo_puntos"]
    if costo_confirmado != costo:
        raise CostoDeRecompensaModificado
    saldo = datos.saldo_cliente(conexion, cliente_id)
    if saldo < costo:
        raise SaldoInsuficiente(costo - saldo)
    return costo


def canjear(cliente_id: int, recompensa_id: int, operacion: UUID, costo_confirmado: int) -> int:
    with datos.conectar() as conexion:
        datos.usar_lectura_confirmada(conexion)
        datos.bloquear_operacion_canje(conexion, operacion)
        bloquear_perfil(conexion, cliente_id)
        previo = datos.canje_por_operacion(conexion, cliente_id, operacion)
        if previo is not None:
            if previo["recompensa_id"] != recompensa_id:
                raise OperacionDeCanjeReutilizada
            return previo["id"]
        if datos.operacion_de_canje_ocupada(conexion, operacion):
            raise OperacionDeCanjeReutilizada
        costo = _validar_canje(conexion, cliente_id, recompensa_id, costo_confirmado)
        canje = datos.guardar_canje(conexion, cliente_id, recompensa_id, costo, operacion)
        datos.guardar_debito(conexion, canje, -costo)
    return canje


class ReferenciaCanjeInvalida(Exception):
    pass


class CanjeNoEncontrado(Exception):
    pass


class ReferenciaCanjeAmbigua(Exception):
    pass


def _operacion_del_comprobante(referencia: str) -> UUID:
    referencia = referencia.strip()
    if not re.fullmatch(r"CAFE-CANJE:[0-9a-fA-F]{8}(?:-[0-9a-fA-F]{4}){3}-[0-9a-fA-F]{12}", referencia):
        raise ReferenciaCanjeInvalida
    return UUID(referencia.removeprefix("CAFE-CANJE:"))


def _buscar_canje_entrega(conexion, operacion):
    filas = datos.canjes_para_entrega(conexion, operacion)
    if not filas:
        raise CanjeNoEncontrado
    if len(filas) != 1:
        raise ReferenciaCanjeAmbigua
    return filas[0]


def consultar_entrega(referencia: str):
    operacion = _operacion_del_comprobante(referencia)
    with datos.conectar() as conexion:
        return _buscar_canje_entrega(conexion, operacion)


def registrar_entrega(referencia: str, empleado_id: str):
    operacion = _operacion_del_comprobante(referencia)
    with datos.conectar() as conexion:
        datos.usar_lectura_confirmada(conexion)
        canje = _buscar_canje_entrega(conexion, operacion)
        if canje["estado_entrega"] != "PENDIENTE":
            return False, canje
        registrada = datos.guardar_entrega_canje(conexion, canje["id"], empleado_id) is not None
        return registrada, _buscar_canje_entrega(conexion, operacion)
