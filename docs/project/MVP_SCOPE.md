# Alcance vigente de Café Rewards

Aplicación local de fidelización para una cafetería con datos ficticios. Se conserva la atestación de compra de la remediación académica. [CR-001](../management/CR-001.md) autoriza el canje autónomo. [CR-002](../management/CR-002.md) añade el registro de la entrega como operación posterior e independiente. [CR-003](../management/CR-003.md) añade lectura con cámara a la verificación del empleado.

| Actor | Recorrido |
|---|---|
| Cliente ficticio | Identificarse por correo precargado, acreditar referencias propias con pago atestado, confirmar canjes con puntos propios y consultar el QR, su referencia textual y el estado de entrega desde su historial. |
| Empleado ficticio autorizado | Iniciar sesión con una credencial configurada fuera del código, atestar pagos externos simulados y registrar manualmente compras. No autoriza el canje. Puede escanear un comprobante o introducir su referencia, verificarlo y registrar su entrega una sola vez si está pendiente. |

- Un punto por cada $10 MXN completos. La evidencia de pago es interna: referencia, fecha de atestación y operador; la aplicación no cobra ni consulta a un tercero. Compra, crédito y consumo de la referencia se confirman juntos.
- El cliente confirma su canje. El servidor valida recompensa, costo, saldo e idempotencia y guarda canje y débito en una transacción. No se crean solicitudes pendientes; las anteriores se conservan sin convertirlas en débitos.
- El QR contiene solo la referencia de un **canje ya confirmado**. No identifica al cliente ni concede permisos. La verificación no cambia datos. La entrega confirma fecha y actor sin otro débito ni cambios de saldo, compras o costo histórico. Los canjes previos quedan sin entrega verificable.
- La cámara se usa solo para leer comprobantes en Recompensas del empleado: permiso por interacción, contexto seguro, decodificación local sin almacenar ni enviar fotogramas y alternativa manual o lector externo como teclado. Verificar no registra la entrega. Véanse [compatibilidad y pruebas](../quality/QR_CAMERA_SCANNER.md).
- Un correo precargado identifica un perfil ficticio; conocerlo basta para acceder como cliente. No hay identificación del portador, conciliación histórica, prevención integral de fraude, autenticación productiva ni registro público. No hay pagos, caja, POS, administración avanzada, reportes, inventario, devoluciones, vencimientos ni despliegue comercial.
- PostgreSQL en `127.0.0.1:5434`; `cafe_rewards` para demo y `cafe_rewards_test` con esquemas desechables para pruebas. La migración agrega estructura sin inferir pagos ni autorizaciones sobre historial.

Las capturas y resultados de [TASK-006](../quality/VALIDATION_REPORT.md), [TASK-008](../quality/TASK-008_UI_UX.md) y [TASK-009/010/011](../quality/TASK-009-011.md) se conservan como cortes históricos. No constituyen una aprobación docente ni una validación con la cafetería.
