# SRS inicial — Café Rewards

> **Referencia de Foundation.** Conserva propuestas previas. Para programar rige el [alcance vigente de la demo](../project/MVP_SCOPE.md).

**Estado:** borrador de Foundation, elaborado sin levantamiento ni aprobación. Esta especificación integra las fuentes canónicas y establece qué falta para basar el diseño en necesidades confirmadas.

## Propósito, contexto e interfaces

El sistema organiza la fidelización en una sucursal; el [MVP](../project/MVP_SCOPE.md) define actores, módulos, exclusiones y aceptación. Fuente de origen: solicitud inicial incluida en CAFE-REWARDS-FOUNDATION-001 y sus restricciones. Las operaciones actuales de la cafetería no se conocen.

El sistema se usará desde navegador, con formularios y cámara cuando esté autorizada; existe una alternativa de identificación pendiente de definir. El pago ocurre fuera del sistema; no se asume integración con servicios de cobro. Operaciones, flujos y datos detallados quedan para análisis y diseño. El [acta](../project/PROJECT_CHARTER.md) contiene los supuestos de contexto.

## Especificación por referencia

| Tema | Fuente única |
|---|---|
| Comportamiento y criterios | [Requisitos funcionales](FUNCTIONAL_REQUIREMENTS.md) |
| Calidad y verificación | [Requisitos no funcionales](NON_FUNCTIONAL_REQUIREMENTS.md) |
| Políticas del programa | [Reglas de negocio](BUSINESS_RULES.md) |
| Escenarios iniciales | [Casos de uso](use-cases/README.md) |
| Cobertura y evidencia esperada | [Matriz de trazabilidad](TRACEABILITY_MATRIX.md) |
| Restricciones técnicas | [Arquitectura](../architecture/ARCHITECTURE.md), [AGENTS.md](../../AGENTS.md) |

## Pendiente de confirmación

- Origen y formato de la referencia de compra, qué importes son elegibles y proceso real de devoluciones/anulaciones.
- Datos mínimos de registro, contacto, retención y acceso por rol; alternativa cuando no hay cámara.
- Recompensas iniciales, disponibilidad, tasa y estadísticas útiles.
- Criterios cuantitativos de calidad, entornos y participantes de evaluación.

**Dependencias:** realizar [ENT-001](elicitation/INTERVIEW.md) y [ENC-001](elicitation/SURVEY.md), analizar resultados y tratarlos como evidencia con procedencia y límites. **Criterio de finalización:** documentar resultados reales, resolver contradicciones, revisar requisitos individualmente, rastrear fuentes y pruebas, y registrar aprobación o disenso del responsable correspondiente. No avanzar automáticamente tras elaborar la SRS.
