# Arquitectura vigente de la demo

Café Rewards es un monolito local. El navegador envía formularios HTML a un único servidor FastAPI con Uvicorn. Jinja2 renderiza las vistas; FastAPI sirve el CSS que Tailwind genera antes del arranque. No hay JavaScript necesario para el flujo, aplicación frontend separada ni ORM.

![Arquitectura implementada y compilación de Tailwind fuera del camino en ejecución](../modeling/arquitectura.svg)

| Responsabilidad | Elemento implementado |
|---|---|
| HTTP y vistas | [principal.py](../../principal.py), [plantilla Jinja2](../../plantillas/inicio.html) y estáticos locales. |
| Reglas y persistencia | [fidelizacion.py](../../fidelizacion.py): validación de importe con `Decimal`, cálculo entero de puntos, acceso mediante Psycopg 3 y SQL parametrizado. |
| Datos | PostgreSQL 17 local, `127.0.0.1:5434`. [Esquema SQL](../../sql/esquema.sql) y [datos ficticios](../../sql/clientes_demo.sql). No se guardan credenciales en los archivos del proyecto. |

Antes de acceder a la base se validan código, referencia e importe. La restricción única de referencia evita un segundo registro; las dos escrituras (compra y movimiento) se confirman o revierten juntas. La consulta posterior deriva el saldo del historial persistido. Véanse la [secuencia de registro](../modeling/secuencia-compra.svg), el [modelo físico](../modeling/README.md#modelo-físico-de-postgresql) y los [resultados de TASK-006](../quality/VALIDATION_REPORT.md).

La aplicación escucha en loopback (`127.0.0.1:8000`). Las instrucciones verificadas están en el [README](../../README.md). El alcance no incluye autenticación, pagos, red pública ni despliegue; los [ADR](ARCHITECTURE_DECISIONS.md) preservan las decisiones y propuestas de Foundation.
