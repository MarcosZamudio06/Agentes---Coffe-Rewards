"""Consultas y acreditación de compras para perfiles ficticios."""
from fidelizacion import (
    ClienteNoEncontrado,
    ReferenciaDuplicada,
    _conectar,
    calcular_puntos,
)


class ReferenciaNoDisponible(Exception):
    pass


def buscar_perfil(correo: str):
    with _conectar() as conexion:
        return conexion.execute(
            "SELECT id, nombre, correo FROM clientes WHERE correo = %s", (correo,)
        ).fetchone()


def saldo_cliente(conexion, cliente_id: int) -> int:
    fila = conexion.execute(
        """
        SELECT COALESCE(SUM(m.puntos), 0) AS saldo
        FROM movimientos_puntos m
        LEFT JOIN compras c ON c.id = m.compra_id
        LEFT JOIN canjes ca ON ca.id = m.canje_id
        WHERE c.cliente_id = %s OR ca.cliente_id = %s
        """,
        (cliente_id, cliente_id),
    ).fetchone()
    return fila["saldo"]


def consultar_perfil(cliente_id: int):
    with _conectar() as conexion:
        perfil = conexion.execute(
            "SELECT id, nombre, correo FROM clientes WHERE id = %s AND correo IS NOT NULL",
            (cliente_id,),
        ).fetchone()
        if perfil is None:
            raise ClienteNoEncontrado
        return perfil, saldo_cliente(conexion, cliente_id)


def historial_compras(cliente_id: int, limite: int | None = None):
    with _conectar() as conexion:
        return conexion.execute(
            """
            SELECT c.id, c.referencia, c.importe, c.fecha, m.puntos
            FROM compras c JOIN movimientos_puntos m ON m.compra_id = c.id
            WHERE c.cliente_id = %s ORDER BY c.fecha DESC, c.id DESC LIMIT %s
            """,
            (cliente_id, limite),
        ).fetchall()


def compras_pendientes(cliente_id: int):
    with _conectar() as conexion:
        return conexion.execute(
            """
            SELECT referencia, importe, fecha
            FROM referencias_pendientes WHERE cliente_id = %s AND compra_id IS NULL
            ORDER BY fecha DESC, referencia
            """,
            (cliente_id,),
        ).fetchall()


def bloquear_perfil(conexion, cliente_id: int) -> None:
    """Serializa operaciones sobre el libro de un único cliente."""
    perfil = conexion.execute(
        "SELECT id FROM clientes WHERE id = %s AND correo IS NOT NULL FOR UPDATE",
        (cliente_id,),
    ).fetchone()
    if perfil is None:
        raise ClienteNoEncontrado


def acreditar_compra(cliente_id: int, referencia: str) -> int:
    with _conectar() as conexion:
        bloquear_perfil(conexion, cliente_id)
        pendiente = conexion.execute(
            """
            SELECT importe, fecha, compra_id FROM referencias_pendientes
            WHERE referencia = %s AND cliente_id = %s FOR UPDATE
            """,
            (referencia, cliente_id),
        ).fetchone()
        if pendiente is None:
            raise ReferenciaNoDisponible
        if pendiente["compra_id"] is not None:
            raise ReferenciaDuplicada

        compra = conexion.execute(
            """
            INSERT INTO compras (cliente_id, referencia, importe, fecha)
            VALUES (%s, %s, %s, %s)
            ON CONFLICT (referencia) DO NOTHING
            RETURNING id
            """,
            (cliente_id, referencia, pendiente["importe"], pendiente["fecha"]),
        ).fetchone()
        if compra is None:
            raise ReferenciaDuplicada

        conexion.execute(
            "INSERT INTO movimientos_puntos (compra_id, puntos) VALUES (%s, %s)",
            (compra["id"], calcular_puntos(pendiente["importe"])),
        )
        conexion.execute(
            "UPDATE referencias_pendientes SET compra_id = %s WHERE referencia = %s",
            (compra["id"], referencia),
        )
        return compra["id"]
