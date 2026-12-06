# Validación mínima de la demo

Plan mínimo aplicado a la demo. Los resultados finales pertenecen a [TASK-006](VALIDATION_REPORT.md): **18/18 pruebas aprobadas**, cuatro integraciones con PostgreSQL y un recorrido manual en navegador. TASK-007 reutiliza esa evidencia y no lanza nuevas pruebas.

| Comprobación | Evidencia esperada |
|---|---|
| TASK-005: página inicial | Prueba HTTP local: estado 200 y título esperado. |
| CP-019, cálculo | $159 MXN → 15 puntos; $9 MXN → 0; un importe no positivo se rechaza. |
| CP-004, tramo feliz | La compra y su crédito quedan persistidos; el saldo y el historial lo reflejan. |
| CP-005, duplicado | Una misma referencia no origina otra compra ni otro crédito. |

Para pruebas de persistencia, usar PostgreSQL en la misma instalación local, con datos aislados y desechables: un esquema temporal por ejecución o una transacción revertida si todas las escrituras de la prueba comparten esa transacción. No limpiar la base de la demostración; no sustituir PostgreSQL por SQLite para evaluar sus restricciones. Registrar PASS, FAIL o NOT_EXECUTED solo según evidencia.

**Guion manual:** elegir un cliente ficticio, registrar $159 MXN con una referencia nueva, observar 15 puntos adicionales y el registro en el historial, recargar y volver a enviar la referencia; el saldo debe quedar igual. Preparar el cliente y saldo de inicio antes de exponer.

**Límites:** la revisión de escritorio y ventana estrecha no sustituye una evaluación de usuarios, accesibilidad certificada, pruebas de carga o móvil físico. No se ejecutó CI. Los CP de la [línea base histórica](QUALITY_FOUNDATION.md) no son obligaciones activas; sus identificadores no se reutilizan ni se acreditan íntegramente por cubrir un tramo del MVP.
