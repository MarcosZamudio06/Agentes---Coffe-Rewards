# Inventario provisional de la entrega académica

No se localizó la **rúbrica oficial** en los archivos del proyecto ni en los adjuntos disponibles para TASK-007. Las cantidades son referencias de Foundation o del encargo de cierre, no requisitos confirmados por el docente. El arquitecto aceptó el resultado funcional del MVP; no hay dictamen académico ni aprobación de la cafetería.

| Entregable | Cantidad provisional | Cantidad elaborada | Estado real | Evidencia | Pendiente |
|---|---:|---|---|---|---|
| Informe final | 1 | 1 | Elaborado; listo para revisión | [Informe integrado](../academic/FINAL_REPORT.md) | Completar portada, contrastar con rúbrica y cotejar el original evaluado de las Tablas 16/17. |
| Guía de exposición | 1 | 1 | Elaborada; recorrido técnico ya ensayado | [Guía](../academic/PRESENTATION_GUIDE.md) | Presentación y dictamen del evaluador. |
| Entrevista | 1 aplicación | 1 guion / 0 aplicaciones | Instrumento elaborado; no aplicado | [ENT-001](../requirements/elicitation/INTERVIEW.md) | Autorizar, recabar consentimiento, aplicar y documentar hallazgos reales. |
| Encuesta | 1 aplicación | 1 cuestionario / 0 aplicaciones | Instrumento elaborado; no pilotado ni aplicado | [ENC-001](../requirements/elicitation/SURVEY.md) | Definir muestra y canal, hacer piloto y aplicar con autorización; analizar resultados reales. |
| Requisitos funcionales | 15 | 16 | CR-002 incorpora RF-016; tramos previos preservados | [RF](../requirements/FUNCTIONAL_REQUIREMENTS.md), [matriz](../requirements/TRACEABILITY_MATRIX.md) | Confirmación con contraparte; otras funciones fuera del MVP. |
| Requisitos no funcionales | 10 | 10 | Elaborados y clasificados; evidencia local parcial, sin evaluación integral | [RNF](../requirements/NON_FUNCTIONAL_REQUIREMENTS.md) | Criterios y evaluaciones formales solo si se autorizan. |
| Reglas de negocio | 5 | 6 | Aplicación acotada de RN-001–RN-004; RN-005 conceptual; RN-006 para entrega única | [RN](../requirements/BUSINESS_RULES.md) | Validar tasa, elegibilidad y políticas con la cafetería; sin aprobación registrada. |
| Fichas de casos de uso | 8 | 9 | Tramos CU-002 a CU-005 y CU-009, sin administración | [CU-001–CU-009](../requirements/use-cases/README.md) | Revisión de escenarios conceptuales y del alcance por la contraparte. |
| Actores | 3 como mínimo | 3 conceptuales | Modelados; cliente y operador local son ámbitos de demo, ADMIN es conceptual | [Casos y actores](../modeling/uml/README.md) | Contrastar con rúbrica y levantamiento. |
| Diagrama de procesos | 1 | 1 | Elaborado; AS-IS hipotético y TO-BE de demo separados | [Procesos](../modeling/processes/README.md) | Validar proceso actual mediante ENT-001. |
| BPMN | 1 | 2 | Compra con atestación y canje autónomo con entrega posterior; no acreditan procesos observados | [BPMN-001 y BPMN-002](../modeling/bpmn/README.md) | Revisión académica de la notación y alcance. |
| Diagrama de casos de uso | 1 | 1 | Elaborado; distingue propuesta y tramos MVP | [UML](../modeling/uml/README.md) | Revisión académica. |
| Modelo de dominio | 1 | 1 | Elaborado como modelo conceptual | [Modelo de dominio](../modeling/dominio.svg) | Contrastar conceptos y relaciones con la contraparte. |
| Diagrama de clases UML | 1 | 1 | Elaborado como diseño conceptual | [Clases UML](../modeling/uml/clases.svg) | Revisión académica. |
| Clases UML | 8 como mínimo | 12 conceptuales | Modeladas; no son clases Python ni tablas | [Catálogo y diagrama](../modeling/README.md) | Confirmar cantidad oficial con el docente. |
| Diagrama entidad-relación | 1 | 1 | Elaborado a partir del DDL implementado | [ER físico](../modeling/entidad-relacion.svg), [DDL y migraciones](../../sql/) | Revisión académica de la representación. |
| Diagrama de arquitectura | 1 | 1 | Elaborado sobre el MVP implementado | [Arquitectura](../architecture/ARCHITECTURE.md) | Revisión académica. |
| Diagrama de secuencia | 1 | 3 | Compra, canje y entrega, con decisiones separadas | [Compra](../modeling/secuencia-compra.svg), [canje](../modeling/secuencia-canje.svg), [entrega](../modeling/secuencia-entrega.svg) | Revisión académica. |
| Normas ISO de referencia | 3 | 3 | Prácticas vinculadas a evidencia; sin certificación | [Correspondencias ISO](../standards/ISO_STANDARDS.md) | Dictamen académico, no evaluación normativa integral. |
| Modelos de madurez comparados | 5 | 5 | Comparados; MoProSoft principal y TMMi complementario | [Comparación](../standards/MATURITY_MODELS.md) | Revisión académica; sin nivel formal asignado. |
| Validación y capturas | 1 informe; 3 capturas disponibles | 1 informe / 3 capturas reales | MVP verificado; resultado funcional aceptado por el arquitecto | [TASK-006](../quality/VALIDATION_REPORT.md) | Revisión de suficiencia académica; no se repiten pruebas ni compras para el expediente. |
| CR-002: cambio y verificación | No consta cantidad oficial | 1 CR y 1 informe, con capturas | Incremento posterior, sujeto a revisión | [CR-002](../management/CR-002.md), [pruebas y evidencias](../quality/REDEMPTION_VALIDATION.md) | Revisión del arquitecto y dictamen docente. |
| Plan y remediación | No consta cantidad oficial | 1 plan, 1 acta | PERT, cronograma, trazabilidad y evidencia proporcionada | [Plan](PROJECT_PLAN.md), [acta](../quality/ACADEMIC_REMEDIATION.md) | Revisión docente. |

**Elaborado**: el artefacto existe y está listo para leerse. **Implementado**: el comportamiento está en el código o esquema vigente. **Verificado**: se dispone de evidencia ejecutada y acotada. **Aprobado**: hay decisión explícita de quien tiene autoridad para ese alcance. La aceptación funcional no sustituye una aprobación del cliente ni del docente.

**Trámite humano:** aportar la rúbrica oficial, completar campos institucionales, aplicar ENT-001 y ENC-001 si corresponde con consentimiento, y registrar revisión y dictamen. No se asignan responsables individuales sin confirmación.
