import os
import re
from decimal import Decimal

import psycopg
from psycopg.conninfo import conninfo_to_dict
from psycopg.rows import dict_row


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


def _conectar():
    url = os.environ.get("CAFE_DATABASE_URL")
    if not url:
        raise psycopg.OperationalError("Falta configurar la conexión local.")
    parametros = conninfo_to_dict(url)
    if (
        parametros.get("host") != "127.0.0.1"
        or parametros.get("hostaddr", "127.0.0.1") != "127.0.0.1"
        or parametros.get("port") != "5434"
        or parametros.get("dbname") not in {"cafe_rewards", "cafe_rewards_test"}
        or parametros.get("service")
    ):
        raise psycopg.OperationalError("Configura PostgreSQL local en 127.0.0.1:5434.")
    return psycopg.connect(url, row_factory=dict_row, hostaddr="127.0.0.1", connect_timeout=3)


def consultar_cliente(codigo: str):
    with _conectar() as conexion:
        filas = conexion.execute(
            """
            SELECT cl.codigo, cl.nombre, c.id AS compra_id, c.referencia,
                   c.importe, c.fecha, m.puntos,
                   COALESCE(SUM(m.puntos) OVER (), 0) AS saldo
            FROM clientes cl
            LEFT JOIN compras c ON c.cliente_id = cl.id
            LEFT JOIN movimientos_puntos m ON m.compra_id = c.id
            WHERE cl.codigo = %s AND cl.correo IS NULL
            ORDER BY c.fecha DESC, c.id DESC
            """,
            (codigo,),
        ).fetchall()

    if not filas:
        raise ClienteNoEncontrado
    primera = filas[0]
    cliente = {"codigo": primera["codigo"], "nombre": primera["nombre"]}
    historial = [fila for fila in filas if fila["compra_id"] is not None]
    return cliente, primera["saldo"], historial


def registrar_compra(codigo: str, referencia: str, importe: Decimal) -> int:
    with _conectar() as conexion:
        cliente = conexion.execute(
            "SELECT id FROM clientes WHERE codigo = %s AND correo IS NULL", (codigo,)
        ).fetchone()
        if cliente is None:
            raise ClienteNoEncontrado

        reservada = referencia.upper().startswith(("PENDIENTE-", "HISTORICA-"))
        if reservada or conexion.execute(
            "SELECT 1 FROM referencias_pendientes WHERE referencia = %s", (referencia,)
        ).fetchone():
            raise ReferenciaDuplicada

        compra = conexion.execute(
            """
            INSERT INTO compras (cliente_id, referencia, importe)
            VALUES (%s, %s, %s)
            ON CONFLICT (referencia) DO NOTHING
            RETURNING id
            """,
            (cliente["id"], referencia, importe),
        ).fetchone()
        if compra is None:
            raise ReferenciaDuplicada

        conexion.execute(
            "INSERT INTO movimientos_puntos (compra_id, puntos) VALUES (%s, %s)",
            (compra["id"], calcular_puntos(importe)),
        )
    return compra["id"]
