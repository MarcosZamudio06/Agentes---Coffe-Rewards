# BPMN de Café Rewards

## BPMN-001 — Compra y acreditación

El modelo usa notación [BPMN 2.0.2 (OMG)](https://www.omg.org/spec/BPMN/2.0.2/): un *pool* de la demo, dos carriles, eventos de inicio y fin, tareas y compuertas exclusivas. Es un **TO-BE no ejecutable**, no un proceso observado en una cafetería.

![BPMN de compra y acreditación con decisión de pago confirmado y rutas de rechazo](BPMN-001.svg)

[Fuente BPMN editable con geometría](BPMN-001.bpmn). La operación del cliente o empleado ocurre después del pago externo. El empleado autorizado atesta localmente que ese pago ocurrió. Para una referencia precargada, la aplicación valida cliente, datos y evidencia previa de pago; para un registro manual, la atestación del empleado forma parte del mismo registro. Sin evidencia no se entra a la tarea de compra y crédito. Un duplicado o error de persistencia termina sin una nueva compra ni acreditación. La [secuencia técnica](../secuencia-compra.svg) amplía este recorrido. El canje se modela por separado en BPMN-002.

**Trazabilidad:** [CU-003](../../requirements/use-cases/README.md#cu-003--registrar-compra-y-acumular-puntos), [RF-006 y RF-007](../../requirements/TRACEABILITY_MATRIX.md), [plan de pruebas](../../quality/QUALITY_PLAN.md). La estructura XML es comprobable; la revisión del proceso con la cafetería y la evaluación académica siguen pendientes.

## BPMN-002 — Canje autónomo

![BPMN de canje autónomo, con carriles de cliente y aplicación y decisiones de elegibilidad y persistencia](BPMN-002.svg)

[Fuente BPMN editable con geometría](BPMN-002.bpmn). El cliente confirma el costo mostrado; la aplicación valida automáticamente la operación y guarda canje y débito juntos. Si se rechaza o se revierte, no se entrega un QR válido. Si se confirma, el titular recibe el comprobante y puede reabrirlo sin volver a debitar. Este TO-BE no ejecutable no modela la entrega física.

**Trazabilidad:** [CR-001](../../management/CR-001.md), [CU-005 y RF-011](../../requirements/TRACEABILITY_MATRIX.md), [secuencia técnica](../secuencia-canje.svg) y [pruebas CP-041–046](../../quality/QUALITY_PLAN.md#cr-001-canje-autónomo-de-recompensas).
