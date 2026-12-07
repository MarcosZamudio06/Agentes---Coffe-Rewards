# SRS — Café Rewards

> **Referencia de Foundation.** Conserva propuestas previas. Para programar rige el [alcance vigente de la demo](../project/MVP_SCOPE.md).

**Estado:** especificación integrada para revisión académica. La línea base de Foundation es conceptual y se elaboró sin levantamiento de campo ni aprobación del cliente. La ejecución del MVP está documentada en el [informe de validación](../quality/VALIDATION_REPORT.md); no valida la especificación completa de Foundation.

## Propósito, contexto e interfaces

El [MVP vigente](../project/MVP_SCOPE.md) demuestra la fidelización en una sola sucursal usando datos ficticios. La fuente de origen es la solicitud inicial incluida en CAFE-REWARDS-FOUNDATION-001 y sus restricciones, no una descripción observada de la cafetería.

**MVP vigente:** el cliente ficticio consulta sus datos y acredita referencias propias con pago atestado internamente por el empleado. El operador preconfigurado usa sesión separada para atestar pagos, registrar manualmente compras y confirmar solicitudes de canje. Solicitar no descuenta puntos; confirmar vincula un canje y un débito atómicos. El QR es un comprobante del canje confirmado, no una credencial. No hay cámara, cobro ni servicio de pagos.

**Diseño conceptual:** Foundation considera cuentas y roles, QR y una alternativa de identificación autorizada aún por definir para ese contexto. Los demás escenarios documentados no son compromisos de implementación. El [acta](../project/PROJECT_CHARTER.md) conserva los supuestos, y las [fichas de casos de uso](use-cases/README.md) separan la propuesta del tramo ejecutado.

## Especificación por referencia

| Tema | Fuente única |
|---|---|
| Comportamiento y criterios | [Requisitos funcionales](FUNCTIONAL_REQUIREMENTS.md) |
| Calidad y verificación | [Requisitos no funcionales](NON_FUNCTIONAL_REQUIREMENTS.md) |
| Políticas del programa | [Reglas de negocio](BUSINESS_RULES.md) |
| Escenarios conceptuales y tramo de demo | [Casos de uso](use-cases/README.md) |
| Cobertura propuesta y evidencia obtenida | [Matriz de trazabilidad](TRACEABILITY_MATRIX.md) |
| Restricciones técnicas | [Arquitectura](../architecture/ARCHITECTURE.md), [AGENTS.md](../../AGENTS.md) |

## Pendiente de confirmación

- Origen y formato de la referencia de compra, qué importes son elegibles y proceso real de devoluciones/anulaciones.
- Datos mínimos de registro, contacto, retención y acceso por rol; alternativa cuando no hay cámara.
- Recompensas iniciales, disponibilidad, tasa y estadísticas útiles.
- Criterios cuantitativos de calidad, entornos y participantes de evaluación.

**Pendiente de intervención humana:** aplicar [ENT-001](elicitation/INTERVIEW.md) y [ENC-001](elicitation/SURVEY.md), si se autorizan, y registrar los hallazgos reales con procedencia y límites. La aprobación de requisitos requiere resolver contradicciones, revisar criterios y evidencia y registrar la decisión de la contraparte competente. Ninguna de estas actividades está acreditada por la demostración técnica.
