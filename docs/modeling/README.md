# Plan de análisis y modelado

Foundation propone conceptos y los artefactos a producir, no documenta procesos observados ni entrega diagramas. El AS-IS se validará en [ENT-001](../requirements/elicitation/INTERVIEW.md); el TO-BE se contrastará con el [MVP](../project/MVP_SCOPE.md), no se presentará como práctica existente.

| Artefacto pendiente | Propósito | Dependencia y finalización |
|---|---|---|
| Procesos AS-IS y TO-BE | Separar situación observada y proceso objetivo. | Entrevista real para AS-IS; revisión de alcance y operación objetivo para TO-BE. [Plan](processes/README.md). |
| BPMN | Mostrar decisiones y transferencias entre participantes en el flujo priorizado. | Procesos contrastados y alcance confirmado; revisar entradas, salidas y excepciones. [Plan](bpmn/README.md). |
| Diagrama de casos de uso | Relacionar los tres actores y los ocho casos dentro del límite del sistema. | Fichas de casos revisadas; identificar alcances y relaciones justificadas. [Plan UML](uml/README.md). |
| Modelo de dominio | Describir conceptos del problema y relaciones sin tecnología. | Vocabulario y reglas revisados; validar conceptos con participantes. |
| Diagrama de clases | Mostrar responsabilidades y vínculos estáticos, no imponer clases a Python. | Modelo de dominio y casos disponibles; justificar relaciones y multiplicidades. [Plan UML](uml/README.md). |
| Diagrama entidad-relación | Representar entidades persistentes, relaciones y cardinalidades. | Diseño de datos en FASE 03, después de dominio; revisar integridad e historial de operaciones. |

## Clases conceptuales propuestas

| N.º | Concepto | Propósito en el dominio |
|---:|---|---|
| 1 | Usuario | Persona con identidad para autenticación y acceso. |
| 2 | Cliente | Participante con puntos, historial y derecho a solicitar recompensas. |
| 3 | Empleado | Operador que identifica clientes y registra compras y canjes. |
| 4 | Administrador | Responsable de configuración, supervisión y anulaciones autorizadas. |
| 5 | Compra | Registro de consumo ya pagado con referencia y estado. |
| 6 | MovimientoPuntos | Efecto histórico y auditable de una operación sobre el saldo. |
| 7 | Recompensa | Beneficio con costo en puntos, vigencia y disponibilidad manual. |
| 8 | Canje | Registro de una entrega autorizada y del costo aplicado. |
| 9 | CodigoQR | Identificador opaco empleado para reconocer al cliente. |
| 10 | ProgramaFidelizacion | Configuración y políticas de acumulación y canje. |

Estas diez clases conceptuales **no implican diez tablas ni diez clases Python**. Un rol puede representarse sin herencia; no introducir polimorfismo o patrones solo para reflejar un diagrama.

## Separación de modelos

- **Modelo de dominio:** conceptos, vocabulario, relaciones e invariantes del negocio.
- **Diagrama de clases:** representación estática UML, con responsabilidades y relaciones justificadas.
- **Modelo entidad-relación:** entidades persistentes y cardinalidades independientes de SQL concreto.
- **Esquema relacional:** tablas, columnas, claves y restricciones lógicas derivadas de persistencia y normalización.
- **Implementación física:** tipos PostgreSQL, DDL, índices y procesos de migración, después de la fase autorizada.

**Estado:** plan y catálogo propuestos. **Información pendiente:** fuentes reales, relaciones, cardinalidades y decisiones de persistencia. **Criterio de finalización:** artefactos elaborados, revisados frente a requisitos, etiquetados como situación o propuesta y vinculados a evidencia real y versiones.
