# Modelado de procesos — AS-IS y TO-BE

El **AS-IS es una hipótesis documental**, no una observación del comercio. No se sabe cómo se identifica al cliente ni cuál es su proceso de pago. [ENT-001](../../requirements/elicitation/INTERVIEW.md) está preparada para contrastarlo, pero no se aplicó.

El **TO-BE** tiene dos recorridos locales:

- **CU-003 — Compra:** el empleado autorizado atesta un pago externo; el servidor no acredita la referencia si la evidencia falta. Cuando procede, compra y crédito se confirman en la misma transacción.
- **CU-005 — Canje:** una solicitud del cliente no debita. El empleado confirma; el servidor vuelve a validar y la transacción guarda canje y débito juntos. Solo después se emite el comprobante del cliente.

![Hipótesis AS-IS y recorridos TO-BE de compra y canje](procesos.svg)

[BPMN-001](../bpmn/README.md) detalla el primer recorrido. Las secuencias de [compra](../secuencia-compra.svg) y [canje](../secuencia-canje.svg) distinguen las decisiones del servidor y la persistencia. Las [relaciones RF–CU](../../requirements/TRACEABILITY_MATRIX.md#relaciones-rfcu) preservan la diferencia entre realizar, depender o consultar; la supervisión y anulación de CU-008 son conceptuales.
