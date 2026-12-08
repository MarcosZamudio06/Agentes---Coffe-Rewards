# Alcance vigente de Café Rewards

Aplicación local de fidelización para una cafetería con datos ficticios. Se conserva la atestación de compra de la remediación académica. [CR-001](../management/CR-001.md) autoriza el canje autónomo.

| Actor | Recorrido |
|---|---|
| Cliente ficticio | Identificarse por correo precargado, acreditar referencias propias con pago atestado, confirmar canjes con puntos propios y consultar el QR desde su historial. |
| Empleado ficticio autorizado | Iniciar sesión con una credencial configurada fuera del código, atestar pagos externos simulados y registrar manualmente compras. No participa en el canje. |

- Un punto por cada $10 MXN completos. La evidencia de pago es interna: referencia, fecha de atestación y operador; la aplicación no cobra ni consulta a un tercero. Compra, crédito y consumo de la referencia se confirman juntos.
- El cliente confirma su canje. El servidor valida recompensa, costo, saldo e idempotencia y guarda canje y débito en una transacción. No se crean solicitudes pendientes; las anteriores se conservan sin convertirlas en débitos.
- El QR contiene solo la referencia de un **canje ya confirmado**. No identifica al cliente, no valida entregas y no autoriza operaciones.
- Un correo precargado identifica un perfil ficticio; conocerlo basta para acceder como cliente. No hay registro público, sistema multirol, cámara, escáner, pagos, caja, POS, administración, reportes, inventario ni despliegue.
- PostgreSQL en `127.0.0.1:5434`; `cafe_rewards` para demo y `cafe_rewards_test` con esquemas desechables para pruebas. La migración agrega estructura sin inferir pagos ni autorizaciones sobre historial.

Las capturas y resultados de [TASK-006](../quality/VALIDATION_REPORT.md), [TASK-008](../quality/TASK-008_UI_UX.md) y [TASK-009/010/011](../quality/TASK-009-011.md) se conservan como cortes históricos. No constituyen una aprobación docente ni una validación con la cafetería.
