"""Acceso PostgreSQL: las consultas no deciden puntos, autorización ni transiciones."""
import os

import psycopg
from psycopg.conninfo import conninfo_to_dict
from psycopg.rows import dict_row


def conectar():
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


def usar_lectura_confirmada(conexion):
    conexion.execute("SET TRANSACTION ISOLATION LEVEL READ COMMITTED")


def filas_compras_manuales(conexion, codigo):
    return conexion.execute(
        """
        SELECT cl.codigo, cl.nombre, c.id AS compra_id, c.referencia,
               c.importe, c.fecha, m.puntos,
               COALESCE(SUM(m.puntos) OVER (), 0) AS saldo
        FROM clientes cl
        LEFT JOIN compras c ON c.cliente_id = cl.id
        LEFT JOIN movimientos_puntos m ON m.compra_id = c.id
        WHERE cl.codigo = %s AND cl.correo IS NULL
        ORDER BY c.fecha DESC, c.id DESC
        """, (codigo,),
    ).fetchall()


def cliente_manual(conexion, codigo):
    return conexion.execute(
        "SELECT id FROM clientes WHERE codigo = %s AND correo IS NULL", (codigo,),
    ).fetchone()


def referencia_registrada(conexion, referencia):
    return conexion.execute(
        "SELECT 1 FROM referencias_pendientes WHERE referencia = %s", (referencia,),
    ).fetchone()


def guardar_compra(conexion, cliente_id, referencia, importe, pago_por, *, fecha=None, pago_en=None):
    return conexion.execute(
        """
        INSERT INTO compras (cliente_id, referencia, importe, fecha, pago_confirmado_por, pago_confirmado_en)
        VALUES (%s, %s, %s, COALESCE(%s, CURRENT_TIMESTAMP), %s, COALESCE(%s, CURRENT_TIMESTAMP))
        ON CONFLICT (referencia) DO NOTHING RETURNING id
        """, (cliente_id, referencia, importe, fecha, pago_por, pago_en),
    ).fetchone()


def guardar_credito(conexion, compra_id, puntos):
    conexion.execute(
        "INSERT INTO movimientos_puntos (compra_id, puntos) VALUES (%s, %s)", (compra_id, puntos),
    )


def buscar_perfil(conexion, correo):
    return conexion.execute(
        "SELECT id, nombre, correo FROM clientes WHERE correo = %s", (correo,),
    ).fetchone()


def obtener_perfil(conexion, cliente_id):
    return conexion.execute(
        "SELECT id, nombre, correo FROM clientes WHERE id = %s AND correo IS NOT NULL",
        (cliente_id,),
    ).fetchone()


def bloquear_perfil(conexion, cliente_id):
    return conexion.execute(
        "SELECT id FROM clientes WHERE id = %s AND correo IS NOT NULL FOR UPDATE", (cliente_id,),
    ).fetchone()


def saldo_cliente(conexion, cliente_id):
    return conexion.execute(
        """
        SELECT COALESCE(SUM(m.puntos), 0) AS saldo
        FROM movimientos_puntos m
        LEFT JOIN compras c ON c.id = m.compra_id
        LEFT JOIN canjes ca ON ca.id = m.canje_id
        WHERE c.cliente_id = %s OR ca.cliente_id = %s
        """, (cliente_id, cliente_id),
    ).fetchone()["saldo"]


def historial_compras(conexion, cliente_id, limite):
    return conexion.execute(
        """
        SELECT c.id, c.referencia, c.importe, c.fecha, m.puntos
        FROM compras c JOIN movimientos_puntos m ON m.compra_id = c.id
        WHERE c.cliente_id = %s ORDER BY c.fecha DESC, c.id DESC LIMIT %s
        """, (cliente_id, limite),
    ).fetchall()


def compras_pendientes(conexion, cliente_id):
    return conexion.execute(
        """
        SELECT referencia, importe, fecha, pago_confirmado_en
        FROM referencias_pendientes WHERE cliente_id = %s AND compra_id IS NULL
        ORDER BY fecha DESC, referencia
        """, (cliente_id,),
    ).fetchall()


def bloquear_referencia(conexion, referencia, cliente_id=None):
    return conexion.execute(
        """
        SELECT cliente_id, importe, fecha, compra_id, pago_confirmado_en, pago_confirmado_por
        FROM referencias_pendientes
        WHERE referencia = %s AND (%s::integer IS NULL OR cliente_id = %s)
        FOR UPDATE
        """, (referencia, cliente_id, cliente_id),
    ).fetchone()


def referencia_con_pago_confirmado(conexion, referencia):
    return conexion.execute(
        """
        SELECT 1 FROM referencias_pendientes
        WHERE referencia = %s AND pago_confirmado_en IS NOT NULL
        """, (referencia,),
    ).fetchone() is not None


def guardar_evidencia_referencia(conexion, referencia, empleado_id):
    conexion.execute(
        """
        UPDATE referencias_pendientes SET pago_confirmado_por = %s, pago_confirmado_en = CURRENT_TIMESTAMP
        WHERE referencia = %s
        """, (empleado_id, referencia),
    )


def enlazar_compra(conexion, referencia, compra_id):
    conexion.execute(
        "UPDATE referencias_pendientes SET compra_id = %s WHERE referencia = %s",
        (compra_id, referencia),
    )


def catalogo_activo(conexion):
    return conexion.execute(
        """
        SELECT id, nombre, descripcion, costo_puntos, imagen
        FROM recompensas WHERE activa ORDER BY id
        """,
    ).fetchall()


def canjes_recientes(conexion, cliente_id):
    return conexion.execute(
        """
        SELECT ca.id, ca.fecha, ca.puntos_descontados, r.nombre
        FROM canjes ca JOIN recompensas r ON ca.recompensa_id = r.id
        WHERE ca.cliente_id = %s ORDER BY ca.fecha DESC, ca.id DESC LIMIT 5
        """, (cliente_id,),
    ).fetchall()


def canje_del_cliente(conexion, cliente_id, canje_id):
    return conexion.execute(
        """
        SELECT ca.operacion, ca.puntos_descontados, r.nombre
        FROM canjes ca JOIN recompensas r ON ca.recompensa_id = r.id
        WHERE ca.cliente_id = %s AND ca.id = %s
        """, (cliente_id, canje_id),
    ).fetchone()


def canje_por_operacion(conexion, cliente_id, operacion):
    return conexion.execute(
        "SELECT id FROM canjes WHERE cliente_id = %s AND operacion = %s", (cliente_id, operacion),
    ).fetchone()


def recompensa_para_canje(conexion, recompensa_id):
    return conexion.execute(
        "SELECT activa, costo_puntos FROM recompensas WHERE id = %s FOR SHARE",
        (recompensa_id,),
    ).fetchone()


def solicitud_con_canje_confirmado(conexion, operacion):
    return conexion.execute(
        "SELECT 1 FROM solicitudes_canjes WHERE operacion = %s AND canje_id IS NOT NULL",
        (operacion,),
    ).fetchone() is not None


def solicitud_para_bloqueo(conexion, operacion):
    return conexion.execute(
        "SELECT cliente_id FROM solicitudes_canjes WHERE operacion = %s", (operacion,),
    ).fetchone()


def bloquear_solicitud(conexion, operacion):
    return conexion.execute(
        """
        SELECT cliente_id, recompensa_id, costo_solicitado, canje_id
        FROM solicitudes_canjes WHERE operacion = %s FOR UPDATE
        """, (operacion,),
    ).fetchone()


def guardar_solicitud(conexion, operacion, cliente_id, recompensa_id, costo):
    return conexion.execute(
        """
        INSERT INTO solicitudes_canjes (operacion, cliente_id, recompensa_id, costo_solicitado)
        VALUES (%s, %s, %s, %s) ON CONFLICT (operacion) DO NOTHING RETURNING operacion
        """, (operacion, cliente_id, recompensa_id, costo),
    ).fetchone()


def solicitudes_del_cliente(conexion, cliente_id):
    return conexion.execute(
        """
        SELECT s.operacion, s.canje_id, s.costo_solicitado, s.fecha, r.nombre
        FROM solicitudes_canjes s JOIN recompensas r ON s.recompensa_id = r.id
        WHERE s.cliente_id = %s ORDER BY s.fecha DESC, s.operacion LIMIT 5
        """, (cliente_id,),
    ).fetchall()


def solicitud_del_cliente(conexion, cliente_id, operacion):
    return conexion.execute(
        """
        SELECT s.operacion, s.canje_id, r.nombre
        FROM solicitudes_canjes s JOIN recompensas r ON s.recompensa_id = r.id
        WHERE s.cliente_id = %s AND s.operacion = %s
        """, (cliente_id, operacion),
    ).fetchone()


def solicitudes_pendientes(conexion, operacion):
    return conexion.execute(
        """
        SELECT s.operacion, s.costo_solicitado, s.fecha, r.nombre AS recompensa, cl.nombre AS cliente
        FROM solicitudes_canjes s
        JOIN recompensas r ON s.recompensa_id = r.id
        JOIN clientes cl ON s.cliente_id = cl.id
        WHERE s.canje_id IS NULL AND (%(operacion)s::uuid IS NULL OR s.operacion = %(operacion)s)
        ORDER BY s.fecha DESC, s.operacion LIMIT 50
        """, {"operacion": operacion},
    ).fetchall()


def guardar_canje(conexion, cliente_id, recompensa_id, costo, operacion):
    return conexion.execute(
        """
        INSERT INTO canjes (cliente_id, recompensa_id, puntos_descontados, operacion)
        VALUES (%s, %s, %s, %s) RETURNING id
        """, (cliente_id, recompensa_id, costo, operacion),
    ).fetchone()["id"]


def guardar_debito(conexion, canje_id, puntos):
    conexion.execute("INSERT INTO movimientos_puntos (canje_id, puntos) VALUES (%s, %s)", (canje_id, puntos))


def enlazar_canje(conexion, operacion, canje_id, empleado_id):
    conexion.execute(
        "UPDATE solicitudes_canjes SET canje_id = %s, confirmada_por = %s WHERE operacion = %s",
        (canje_id, empleado_id, operacion),
    )
