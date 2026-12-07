# Alcance vigente de Café Rewards

Aplicación web local para una cafetería y datos ficticios. El cliente consulta saldo, compras y recompensas desde Inicio, Compras y Recompensas. La corrección académica ajusta dos desviaciones de TASK-010/011 sin agregar pagos ni un panel administrativo.

| Actor | Recorrido |
|---|---|
| Cliente ficticio | Identificarse por correo precargado, consultar sus datos, acreditar referencias propias con evidencia de pago anterior, solicitar recompensas sin débito y consultar el resultado. |
| Empleado ficticio autorizado | Iniciar sesión con una credencial configurada fuera del código, atestar pagos externos simulados y confirmar solicitudes de canje. Conserva el registro manual separado. |

- Un punto por cada $10 MXN completos. La evidencia de pago es interna: referencia, fecha de atestación y operador; la aplicación no cobra ni consulta a un tercero. Compra, crédito y consumo de la referencia se confirman juntos.
- La solicitud de canje no cambia el saldo. La confirmación revalida la recompensa, su costo y el saldo y guarda autorización, canje y débito de manera atómica e idempotente. La demo no administra disponibilidad por inventario ni implementa un rechazo definitivo; si la confirmación no prospera, la solicitud sigue pendiente y se indica la causa.
- El QR contiene solo la referencia de un **canje ya confirmado**. No identifica al cliente, no valida entregas y no autoriza operaciones.
- Un correo precargado identifica un perfil ficticio; conocerlo basta para acceder como cliente. No hay registro público, sistema multirol, cámara, escáner, pagos, caja, POS, administración, reportes, inventario ni despliegue.
- PostgreSQL en `127.0.0.1:5434`; `cafe_rewards` para demo y `cafe_rewards_test` con esquemas desechables para pruebas. La migración agrega estructura sin inferir pagos ni autorizaciones sobre historial.

Las capturas y resultados de [TASK-006](../quality/VALIDATION_REPORT.md), [TASK-008](../quality/TASK-008_UI_UX.md) y [TASK-009/010/011](../quality/TASK-009-011.md) se conservan como cortes históricos. No constituyen una aprobación docente ni una validación con la cafetería.
