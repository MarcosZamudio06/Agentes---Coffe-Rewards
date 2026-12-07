"""Solicitud y confirmación de canjes sobre el libro de puntos."""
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


class SolicitudNoEncontrada(Exception):
    pass


def consultar_recompensas(cliente_id: int, canje_id: int | None = None, operacion: UUID | None = None):
    with datos.conectar() as conexion:
        catalogo = datos.catalogo_activo(conexion)
        recientes = datos.canjes_recientes(conexion, cliente_id)
        solicitudes = datos.solicitudes_del_cliente(conexion, cliente_id)
        solicitud = datos.solicitud_del_cliente(conexion, cliente_id, operacion) if operacion else None
        if solicitud is not None:
            canje_id = solicitud["canje_id"]
        confirmado = datos.canje_del_cliente(conexion, cliente_id, canje_id) if canje_id else None
    return catalogo, recientes, solicitudes, solicitud, confirmado


def _validar_canje(conexion, cliente_id, recompensa_id, costo_solicitado):
    recompensa = datos.recompensa_para_canje(conexion, recompensa_id)
    if recompensa is None or not recompensa["activa"]:
        raise RecompensaNoDisponible
    costo = recompensa["costo_puntos"]
    if costo_solicitado != costo:
        raise CostoDeRecompensaModificado
    saldo = datos.saldo_cliente(conexion, cliente_id)
    if saldo < costo:
        raise SaldoInsuficiente(costo - saldo)
    return costo


def solicitar_canje(cliente_id: int, recompensa_id: int, operacion: UUID, costo_solicitado: int) -> UUID:
    with datos.conectar() as conexion:
        datos.usar_lectura_confirmada(conexion)
        bloquear_perfil(conexion, cliente_id)
        previa = datos.bloquear_solicitud(conexion, operacion)
        if previa is not None:
            if previa["cliente_id"] != cliente_id or previa["recompensa_id"] != recompensa_id:
                raise OperacionDeCanjeReutilizada
            return operacion
        if datos.canje_por_operacion(conexion, cliente_id, operacion) is not None:
            raise OperacionDeCanjeReutilizada
        costo = _validar_canje(conexion, cliente_id, recompensa_id, costo_solicitado)
        if datos.guardar_solicitud(conexion, operacion, cliente_id, recompensa_id, costo) is None:
            raise OperacionDeCanjeReutilizada
    return operacion


def confirmar_canje(operacion: UUID, empleado_id: str) -> int:
    with datos.conectar() as conexion:
        datos.usar_lectura_confirmada(conexion)
        referencia = datos.solicitud_para_bloqueo(conexion, operacion)
        if referencia is None:
            raise SolicitudNoEncontrada
        cliente_id = referencia["cliente_id"]
        bloquear_perfil(conexion, cliente_id)
        solicitud = datos.bloquear_solicitud(conexion, operacion)
        if solicitud["canje_id"] is not None:
            return solicitud["canje_id"]
        recompensa_id = solicitud["recompensa_id"]
        costo = _validar_canje(conexion, cliente_id, recompensa_id, solicitud["costo_solicitado"])
        canje = datos.guardar_canje(conexion, cliente_id, recompensa_id, costo, operacion)
        datos.guardar_debito(conexion, canje, -costo)
        datos.enlazar_canje(conexion, operacion, canje, empleado_id)
    return canje


def consultar_solicitudes_pendientes(operacion: UUID | None = None):
    with datos.conectar() as conexion:
        return datos.solicitudes_pendientes(conexion, operacion)


def solicitud_con_canje_confirmado(operacion: UUID) -> bool:
    with datos.conectar() as conexion:
        return datos.solicitud_con_canje_confirmado(conexion, operacion)
