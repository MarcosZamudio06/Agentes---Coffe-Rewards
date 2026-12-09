# UML — modelo conceptual y tramos de la demostración

Las [nueve fichas CU](../../requirements/use-cases/README.md) mantienen los actores CUSTOMER, EMPLOYEE y ADMIN. CUSTOMER confirma de forma autónoma el canje; EMPLOYEE autorizado atesta pago externo y no participa en CU-005. En CU-009 EMPLOYEE verifica y confirma el registro; CUSTOMER presenta su comprobante. ADMIN solo existe en el modelo conceptual.

## Casos de uso

![Límite del sistema, tres actores y nueve casos CU-001 a CU-009](casos-de-uso.svg)

Los tramos de CU-002 a CU-005 y CU-009 que se resaltan no acreditan el caso completo de Foundation. En el diagrama las líneas unen actores con casos; no representan precedencias ni supuestos `include` o `extend`. Los tipos de enlace RF–CU se consultan en la [matriz canónica](../../requirements/TRACEABILITY_MATRIX.md#relaciones-rfcu).

## Clases

![Doce clases conceptuales con responsabilidades y multiplicidades](clases.svg)

- Usuario representa una identidad conceptual, no una jerarquía Python ni un módulo de cuentas. Un cliente puede tener de cero a muchas compras y canjes. Un QR de identidad conceptual pertenece a un cliente; no es el QR de comprobante de un canje confirmado.
- Una solicitud histórica puede vincularse con cero o un canje; los canjes nuevos no crean solicitudes. El titular confirma el canje y el sistema registra su único débito. La recompensa tiene de cero a muchos canjes. Un canje puede tener cero o una entrega registrada por el empleado, sin generar un movimiento de puntos adicional.
- Compra requiere evidencia de un pago externo en el recorrido de la demo; puede originar créditos o compensaciones en el dominio conceptual. Las compensaciones no se implementaron. El efecto sobre puntos no pertenece a una compra y a un canje simultáneamente.

El [esquema físico](../README.md#modelo-físico-ampliado) describe las tablas reales y no se deduce de las clases.
