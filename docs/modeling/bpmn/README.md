# BPMN-001 — Compra y acreditación

El modelo usa notación [BPMN 2.0.2 (OMG)](https://www.omg.org/spec/BPMN/2.0.2/): un *pool* para la demostración y dos carriles de responsabilidad (operación y aplicación), eventos de inicio y fin, tareas, compuertas exclusivas y flujos de secuencia. Es un modelo **no ejecutable** y no describe un proceso observado en una cafetería.

![BPMN de compra y acreditación con carriles y rutas de éxito o rechazo](BPMN-001.svg)

[Fuente BPMN editable con geometría](BPMN-001.bpmn). El pago ocurre fuera del sistema y antecede al evento de inicio. La primera decisión agrupa la validación de datos y la existencia del cliente. Si ambas comprobaciones pasan, se intenta registrar compra y puntos en una transacción; un duplicado o un error de persistencia termina sin nueva compra ni acreditación. La [secuencia técnica](../secuencia-compra.svg) distingue las respuestas HTTP y confirma que el 303 de éxito solo se devuelve después del COMMIT. El diagrama no incorpora QR, canje ni anulación.

**Trazabilidad:** [CU-003 y CU-004](../../requirements/use-cases/README.md), [RF-006–RF-009](../../requirements/TRACEABILITY_MATRIX.md) y [TASK-006](../../quality/VALIDATION_REPORT.md). Se comprobó la estructura del XML contra los esquemas oficiales de OMG; esto no acredita un proceso de campo ni la conformidad de un motor BPMN. Quedan pendientes el contraste con el proceso real y el dictamen académico.
