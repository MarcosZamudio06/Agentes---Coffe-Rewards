# Validación mínima de la demo

No se ejecutaron pruebas de producto durante esta revisión. Usar Pytest y una pasada manual; no preparar QA separado, contenedores, pruebas de carga ni automatización de navegador.

| Comprobación | Evidencia esperada |
|---|---|
| TASK-005: página inicial | Prueba HTTP local: estado 200 y título esperado. |
| CP-019, cálculo | $159 MXN → 15 puntos; $9 MXN → 0; un importe no positivo se rechaza. |
| CP-004, tramo feliz | La compra y su crédito quedan persistidos; el saldo y el historial lo reflejan. |
| CP-005, duplicado | Una misma referencia no origina otra compra ni otro crédito. |

Para pruebas de persistencia, usar PostgreSQL en la misma instalación local, con datos aislados y desechables: un esquema temporal por ejecución o una transacción revertida si todas las escrituras de la prueba comparten esa transacción. No limpiar la base de la demostración; no sustituir PostgreSQL por SQLite para evaluar sus restricciones. Registrar PASS, FAIL o NOT_EXECUTED solo según evidencia.

**Guion manual:** elegir un cliente ficticio, registrar $159 MXN con una referencia nueva, observar 15 puntos adicionales y el registro en el historial, recargar y volver a enviar la referencia; el saldo debe quedar igual. Preparar el cliente y saldo de inicio antes de exponer.

**CI:** omitir por defecto. Si la rúbrica la exige y ya hay pruebas locales reproducibles, usar un único job que ejecute las pruebas acordadas, sin Docker ni despliegue. Los demás casos CP de la línea base no son obligaciones activas; no reutilizar sus IDs.
