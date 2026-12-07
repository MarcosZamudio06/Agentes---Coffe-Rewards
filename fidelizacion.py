import re
from decimal import Decimal

import persistencia as datos


def interpretar_importe(texto: str) -> Decimal:
    texto = texto.strip()
    if not re.fullmatch(r"[0-9]{1,10}(?:\.[0-9]{1,2})?", texto):
        raise ValueError("Introduce un importe en MXN con hasta dos decimales.")
    importe = Decimal(texto)
    if importe <= 0:
        raise ValueError("El importe debe ser mayor que cero.")
    return importe


def calcular_puntos(importe: Decimal) -> int:
    return int(importe // Decimal("10"))


class ClienteNoEncontrado(Exception):
    pass


class ReferenciaDuplicada(Exception):
    pass


class ReferenciaNoDisponible(Exception):
    pass


class PagoNoConfirmado(Exception):
    pass


def consultar_cliente(codigo: str):
    with datos.conectar() as conexion:
        filas = datos.filas_compras_manuales(conexion, codigo)
    if not filas:
        raise ClienteNoEncontrado
    primera = filas[0]
    cliente = {"codigo": primera["codigo"], "nombre": primera["nombre"]}
    historial = [fila for fila in filas if fila["compra_id"] is not None]
    return cliente, primera["saldo"], historial


def registrar_compra(codigo: str, referencia: str, importe: Decimal, *, pago_confirmado: bool,
                     empleado_id: str) -> int:
    if not pago_confirmado:
        raise PagoNoConfirmado
    with datos.conectar() as conexion:
        cliente = datos.cliente_manual(conexion, codigo)
        if cliente is None:
            raise ClienteNoEncontrado
        if referencia.upper().startswith(("PENDIENTE-", "HISTORICA-")) or datos.referencia_registrada(
            conexion, referencia,
        ):
            raise ReferenciaDuplicada
        compra = datos.guardar_compra(conexion, cliente["id"], referencia, importe, empleado_id)
        if compra is None:
            raise ReferenciaDuplicada
        datos.guardar_credito(conexion, compra["id"], calcular_puntos(importe))
    return compra["id"]


def confirmar_pago_referencia(referencia: str, *, pago_confirmado: bool, empleado_id: str) -> None:
    if not pago_confirmado:
        raise PagoNoConfirmado
    with datos.conectar() as conexion:
        pendiente = datos.bloquear_referencia(conexion, referencia)
        if pendiente is None:
            raise ReferenciaNoDisponible
        if pendiente["compra_id"] is not None:
            raise ReferenciaDuplicada
        if pendiente["pago_confirmado_en"] is None:
            datos.guardar_evidencia_referencia(conexion, referencia, empleado_id)


def referencia_con_pago_confirmado(referencia: str) -> bool:
    with datos.conectar() as conexion:
        return datos.referencia_con_pago_confirmado(conexion, referencia)
