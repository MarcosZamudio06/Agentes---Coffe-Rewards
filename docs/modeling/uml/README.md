# UML — modelo conceptual y tramos de la demostración

Las [ocho fichas CU](../../requirements/use-cases/README.md) mantienen los actores CUSTOMER, EMPLOYEE y ADMIN. CUSTOMER solicita el canje; EMPLOYEE autorizado confirma y atesta pago externo. ADMIN solo existe en el modelo conceptual.

## Casos de uso

![Límite del sistema, tres actores y ocho casos CU-001 a CU-008](casos-de-uso.svg)

Los tramos de CU-002 a CU-005 que se resaltan no acreditan el caso completo de Foundation. En el diagrama las líneas unen actores con casos; no representan precedencias ni supuestos `include` o `extend`. Los tipos de enlace RF–CU se consultan en la [matriz canónica](../../requirements/TRACEABILITY_MATRIX.md#relaciones-rfcu).

## Clases

![Once clases conceptuales con responsabilidades y multiplicidades](clases.svg)

- Usuario representa una identidad conceptual, no una jerarquía Python ni un módulo de cuentas. Un cliente puede tener de cero a muchas compras y solicitudes. Un QR de identidad conceptual pertenece a un cliente; no es el QR de comprobante de un canje confirmado.
- Una solicitud de canje tiene de cero a un canje resultante. Un canje histórico puede no estar asociado a una solicitud; un canje nuevo sí. Solo la confirmación autorizada produce su débito único. La recompensa tiene de cero a muchos canjes.
- Compra requiere evidencia de un pago externo en el recorrido de la demo; puede originar créditos o compensaciones en el dominio conceptual. Las compensaciones no se implementaron. El efecto sobre puntos no pertenece a una compra y a un canje simultáneamente.

El [esquema físico](../README.md#modelo-físico-ampliado) describe las tablas reales y no se deduce de las clases.
