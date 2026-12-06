# Café Rewards — Guía de exposición

Presentar un recorrido verificable: **compra ya pagada → puntos → saldo e historial → rechazo del duplicado**. La exposición explica tanto lo que funciona como lo que se dejó fuera. Esta es una propuesta de guion, no un registro de una exposición ya realizada.

## Propuesta de 10 diapositivas

| N.º | Tema | Qué mostrar y qué decir |
|---:|---|---|
| 1 | Portada | Completar los datos institucionales antes de exponer. «Café Rewards demuestra un programa local de puntos con datos ficticios». |
| 2 | Problema y objetivo | Mostrar la pregunta de la entrega: cómo explicar un saldo e impedir que una referencia vuelva a acreditar puntos. «Es una necesidad del encargo, no una observación de campo». |
| 3 | Alcance y límites | Mostrar el [alcance vigente](../project/MVP_SCOPE.md). «La compra ya está pagada; esta aplicación no cobra ni utiliza autenticación, QR o canjes». |
| 4 | Requisitos y levantamiento | Mostrar la [trazabilidad](../requirements/TRACEABILITY_MATRIX.md) y los tramos RF-006–RF-009. «Entrevista y encuesta están preparadas, pero todavía no se aplicaron». |
| 5 | Procesos y diseño conceptual | Mostrar el [proceso AS-IS/TO-BE](../modeling/processes/procesos.svg) y, de ser útil, [BPMN-001](../modeling/bpmn/BPMN-001.svg). «El AS-IS es hipotético; el TO-BE describe el flujo propuesto de la demo». |
| 6 | Arquitectura y datos | Mostrar la [arquitectura](../modeling/arquitectura.svg) y el [ER físico](../modeling/entidad-relacion.svg). «FastAPI y PostgreSQL corren en el equipo local; las clases conceptuales no son las tablas reales». |
| 7 | Acreditación e integridad | Mostrar la [secuencia](../modeling/secuencia-compra.svg). «Compra y movimiento se confirman juntos o se revierten juntos. La referencia única impide otro registro». |
| 8 | Método y resultados | Mostrar [18/18 pruebas](../quality/VALIDATION_REPORT.md), cuatro integraciones, y resumir el desarrollo Rojo → Verde. «Se confirmó el alcance académico; no es una certificación ISO ni una evaluación de madurez». |
| 9 | Demo en vivo | Consultar a Marina, registrar 159 MXN, mostrar los 15 puntos adicionales y recargar. Repetir la referencia para mostrar el rechazo. Usar el guion de abajo. |
| 10 | Cierre | Resumir lo comprobado y abrir el [informe](FINAL_REPORT.md) o el [inventario](../project/ACADEMIC_DELIVERABLES.md). «Faltan rúbrica oficial, portada definitiva, aplicación autorizada de instrumentos y dictamen». |

## Guion de la demostración futura

1. **Preparar el entorno.** Seguir el [arranque local](../../README.md#arranque-local): confirmar PostgreSQL en el **puerto 5434**, usar la base `cafe_rewards`, generar el CSS con Tailwind y arrancar FastAPI en `127.0.0.1:8000`. No utilizar los puertos 5432 o 5433 ni reaplicar los scripts.
2. **Mostrar la base de comparación.** Consultar `DEMO-003`, Marina Flores, reservada con **0 compras y 0 puntos al cierre de TASK-006**. Confirmar en pantalla el saldo antes de presentar. Si cambió en otra exposición, tomar el saldo actual como referencia; no borrar ni reinicializar nada.
3. **Registrar una sola compra nueva.** Anotar una referencia ficticia que no se haya usado, por ejemplo `EXPO-AAAAMMDD-HHMM` con la fecha y hora de la presentación. Registrar 159 MXN. Mostrar la confirmación, los 15 puntos adicionales y la referencia en el historial.
4. **Comprobar persistencia.** Recargar o volver a consultar por código; mostrar que el saldo y la compra se conservan.
5. **Comprobar el duplicado.** Enviar exactamente la misma referencia, con el mismo importe, solo para mostrar el rechazo. Volver a consultar el código y señalar que no hubo otra compra ni más puntos.

No ejecutar el guion para generar evidencias durante TASK-007. Las acciones de escritura quedan reservadas para la futura exposición autorizada.

## Si la demo en vivo no está disponible

Usar las tres capturas reales de TASK-006: [compra aceptada](../quality/task-006-compra.png), [saldo e historial posteriores en ventana estrecha](../quality/task-006-pantalla-estrecha.png) y [rechazo por duplicado](../quality/task-006-referencia-duplicada.png). Identificarlas como evidencia del ensayo con Diego (`DEMO-002`), no como resultados de la demostración en vivo ni del cliente reservado.
