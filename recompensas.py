"""Catálogo y transacción de canje sobre el libro de puntos."""
from uuid import UUID

from fidelizacion import _conectar
from perfiles import bloquear_perfil, saldo_cliente


class RecompensaNoDisponible(Exception):
    pass


class SaldoInsuficiente(Exception):
    def __init__(self, faltantes: int):
        self.faltantes = faltantes


class OperacionDeCanjeReutilizada(Exception):
    pass


class CostoDeRecompensaModificado(Exception):
    pass


def consultar_recompensas(cliente_id: int, canje_id: int | None = None):
    with _conectar() as conexion:
        catalogo = conexion.execute(
            """
            SELECT id, nombre, descripcion, costo_puntos, imagen
            FROM recompensas WHERE activa ORDER BY id
            """
        ).fetchall()
        recientes = conexion.execute(
            """
            SELECT ca.fecha, ca.puntos_descontados, r.nombre
            FROM canjes ca JOIN recompensas r ON ca.recompensa_id = r.id
            WHERE ca.cliente_id = %s ORDER BY ca.fecha DESC, ca.id DESC LIMIT 5
            """,
            (cliente_id,),
        ).fetchall()
        confirmado = None
        if canje_id is not None:
            confirmado = conexion.execute(
                """
                SELECT ca.puntos_descontados, r.nombre
                FROM canjes ca JOIN recompensas r ON ca.recompensa_id = r.id
                WHERE ca.cliente_id = %s AND ca.id = %s
                """,
                (cliente_id, canje_id),
            ).fetchone()
    return catalogo, recientes, confirmado


def canjear(cliente_id: int, recompensa_id: int, operacion: UUID, costo_confirmado: int) -> int:
    with _conectar() as conexion:
        conexion.execute("SET TRANSACTION ISOLATION LEVEL READ COMMITTED")
        bloquear_perfil(conexion, cliente_id)
        previo = conexion.execute(
            "SELECT id, recompensa_id FROM canjes WHERE cliente_id = %s AND operacion = %s",
            (cliente_id, operacion),
        ).fetchone()
        if previo is not None:
            if previo["recompensa_id"] != recompensa_id:
                raise OperacionDeCanjeReutilizada
            return previo["id"]

        recompensa = conexion.execute(
            "SELECT costo_puntos FROM recompensas WHERE id = %s AND activa FOR SHARE",
            (recompensa_id,),
        ).fetchone()
        if recompensa is None:
            raise RecompensaNoDisponible

        costo = recompensa["costo_puntos"]
        if costo_confirmado != costo:
            raise CostoDeRecompensaModificado
        saldo = saldo_cliente(conexion, cliente_id)
        if saldo < costo:
            raise SaldoInsuficiente(costo - saldo)

        canje = conexion.execute(
            """
            INSERT INTO canjes (cliente_id, recompensa_id, puntos_descontados, operacion)
            VALUES (%s, %s, %s, %s) RETURNING id
            """,
            (cliente_id, recompensa_id, costo, operacion),
        ).fetchone()
        conexion.execute(
            "INSERT INTO movimientos_puntos (canje_id, puntos) VALUES (%s, %s)",
            (canje["id"], -costo),
        )
        return canje["id"]
