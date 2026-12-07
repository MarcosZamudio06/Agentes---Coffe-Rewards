# Ampliación autorizada: TASK-009, TASK-010 y TASK-011

Café Rewards es una aplicación web local para una sola cafetería. El cliente ficticio entra con su correo precargado, consulta su saldo y actividad, acredita compras mediante referencias asignadas y canjea recompensas del catálogo. La interfaz prioriza el móvil: Inicio, Compras y Recompensas.

| Actor | Recorrido autorizado |
|---|---|
| Cliente de demostración | Identificarse, cambiar de cuenta, consultar el historial y acreditar referencias propias. Los importes provienen de PostgreSQL. |
| Cliente de demostración | Confirmar un canje ficticio contra el saldo real, ver su comprobante con QR y consultar los canjes previos. |
| Empleado de demostración | Usar el flujo histórico de compra manual en una pantalla separada y habilitada explícitamente. |

## Reglas y límites

- Un punto por cada $10 MXN completos. El pago se asume realizado fuera de la aplicación. Cada referencia acredita como máximo una vez; compra, crédito y consumo de la referencia se confirman juntos.
- Los canjes solo operan sobre recompensas activas y con saldo suficiente. Canje y débito se confirman juntos, el costo queda en el historial y no se permite gastar el mismo saldo dos veces.
- El QR del comprobante solo contiene una referencia del canje; no incluye datos personales ni sirve para identificar al cliente, validar entregas o volver a canjear.
- El correo solo identifica un perfil ficticio: quien lo conoce puede entrar. No es autenticación para producción. No hay registro público, contraseña, OTP, OAuth, cámara, escáner, pagos, caja, POS, administración, reportes, inventario, logística ni despliegue.
- Usar PostgreSQL local en `127.0.0.1:5434`, `cafe_rewards` para demo y `cafe_rewards_test` con esquemas desechables para pruebas. Ampliar con SQL incremental, sin eliminar registros.
- Los datos nuevos sustituyen el guion basado en el saldo cero de `DEMO-003`, no su historial. Las evidencias académicas previas permanecen intactas.

Los [criterios históricos de TASK-006](../quality/VALIDATION_REPORT.md) y [TASK-008](../quality/TASK-008_UI_UX.md) documentan el recorrido anterior. La [rúbrica oficial y otros pendientes](ACADEMIC_DELIVERABLES.md) no quedan aprobados por esta ampliación.
