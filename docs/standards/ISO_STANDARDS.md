# Normas ISO aplicadas al proyecto

Café Rewards adopta prácticas seleccionadas para definir, construir y verificar el MVP. La correspondencia entre prácticas y entregables es una propuesta académica, no una declaración de conformidad. Las fichas públicas de ISO confirman las tres ediciones; no se realizó una revisión exhaustiva del texto normativo ni se reproducen cláusulas.

## ISO/IEC/IEEE 29148:2018 — Ingeniería de requisitos

**Nombre oficial:** *Systems and software engineering — Life cycle processes — Requirements engineering*. **Edición:** segunda, publicada en noviembre de 2018. [Ficha oficial ISO](https://www.iso.org/standard/72089.html). El catálogo indica que una revisión está en desarrollo; no se usa ese borrador como referencia.

**Objetivo y justificación.** Organizar la obtención, especificación y gestión de requisitos durante el ciclo de vida. Es pertinente porque la solicitud inicial expresa una necesidad, pero no confirma el proceso actual, las excepciones ni los criterios de aceptación.

| Aplicación y actividad | Entregable | Evidencia futura |
|---|---|---|
| Entrevistar al negocio y encuestar usuarios; separar observaciones de supuestos. | [Entrevista](../requirements/elicitation/INTERVIEW.md) y [encuesta](../requirements/elicitation/SURVEY.md). | Registro autorizado de entrevista y resultados agregados, sin datos innecesarios. |
| Revisar claridad, prioridad, conflictos y verificabilidad; acordar criterios de aceptación. | [SRS](../requirements/SRS.md), catálogos RF/RNF y reglas de negocio. | Comentarios resueltos y constancia de decisiones del responsable. |
| Relacionar origen, requisito, regla, caso de uso y prueba; revisar impacto de cambios. | [Matriz de trazabilidad](../requirements/TRACEABILITY_MATRIX.md). | Vínculos revisados, resultados vinculados y registro de cambios. |

**Límite.** Los instrumentos no se han aplicado y la especificación es preliminar. Ni la aceptación del cliente ni una revisión normativa completa están acreditadas.

## ISO/IEC 25010:2023 — Calidad del producto

**Nombre oficial:** *Systems and software engineering — Systems and software Quality Requirements and Evaluation (SQuaRE) — Product quality model*. **Edición:** segunda, publicada en noviembre de 2023. [Ficha oficial ISO](https://www.iso.org/standard/78176.html). La [vista pública de la adopción GSO](https://gso-sims-preview-doc-aws.s3-eu-west-1.amazonaws.com/gso-iso-iec-25010-2025-en.html) confirma la nomenclatura de la edición 2023.

**Objetivo y justificación.** Proporcionar un vocabulario de calidad del producto para convertir expectativas generales en requisitos medibles. Se usa como guía en los [RNF](../requirements/NON_FUNCTIONAL_REQUIREMENTS.md) y el [plan de calidad](../quality/QUALITY_PLAN.md).

| Característica | Aplicación y actividad | Entregable o evidencia futura |
|---|---|---|
| Adecuación funcional | Verificar que compra, acreditación, canje y anulación satisfagan los criterios. | Matriz RF–CP y resultados. |
| Eficiencia de desempeño | Medir p95 con la concurrencia propuesta sobre el servidor y PostgreSQL. | Protocolo y mediciones, RNF-001. |
| Compatibilidad | Ejecutar recorridos en Chrome, Firefox, Edge y Safari; registrar versiones. | Matriz de navegadores, RNF-005. |
| Capacidad de interacción | Observar registro de compras y comprobar formularios y vistas responsivas. | Evaluación de tareas y capturas, RNF-004 y RNF-006. |
| Fiabilidad | Verificar atomicidad, concurrencia y restauración reproducible. | Evidencias SQL y de recuperación, RNF-007 y RNF-008. |
| Seguridad | Verificar Argon2id, permisos de servidor, propiedad, privacidad y QR opacos. | Casos positivos y negativos, RNF-002, RNF-003 y RNF-010. |
| Mantenibilidad | Revisar módulos y medir cobertura de la lógica crítica. | Revisión y reporte focalizado, RNF-009. |
| Flexibilidad | Revisar que se pueda ejecutar el mismo monolito en entornos locales acordados sin cambios en la lógica. | Guía local probada en los entornos declarados; no implica escalamiento distribuido. |
| Seguridad operacional (*safety*) | Revisar si un fallo crea peligros para personas, bienes o entorno; el MVP no controla equipos, pagos ni procesos físicos críticos. | Análisis de aplicabilidad en el registro de riesgos; no se propone un ensayo especializado salvo hallazgo que lo justifique. |

**Límite.** La tabla no establece nuevas metas ni sustituye la evaluación de calidad en uso. Los umbrales de los RNF son propuestas del proyecto y no valores exigidos por ISO. Aún no existen mediciones del producto.

## ISO/IEC/IEEE 12207:2026 — Ciclo de vida del software

**Nombre oficial:** *Systems and software engineering — Software life cycle processes*. **Edición:** segunda, publicada en abril de 2026; sustituye a la edición 2017 retirada. [Ficha oficial ISO](https://www.iso.org/standard/90219.html).

**Objetivo y justificación.** Dar un marco común para los procesos a lo largo del ciclo de vida. Es útil para distinguir las actividades de ingeniería de su calendarización: la adaptación académica de Scrum organiza el trabajo por iteraciones y no sustituye el análisis, la verificación ni la validación.

| Aplicación y actividad | Entregable | Evidencia futura |
|---|---|---|
| Planificar, analizar y diseñar el alcance, los procesos, los datos y el control de acceso. | [Roadmap](../project/ROADMAP.md), SRS, modelos y decisiones de arquitectura. | Criterios de fase, revisiones y trazabilidad. |
| Implementar e integrar por incrementos; verificar contratos, reglas e integridad en PostgreSQL. | Incrementos, pruebas y configuración de CI futura. | Revisión de cambios y resultados reproducibles. |
| Validar el producto con el cliente y comprobar la rúbrica por separado. | Guion de demostración y documento final. | Observaciones, aprobación explícita si se obtiene y evidencia de demostración. |
| Gestionar configuración, incidencias y mantenimiento básico. | Backlog, cambios, migraciones futuras numeradas y guía de respaldo/restauración. | Historial de decisiones y evidencia de recuperación local. |

**Límite.** No se ejecuta el ciclo de vida completo en Foundation. No se pretende certificar al equipo, cubrir todos los procesos de la norma ni acreditar operación comercial.
