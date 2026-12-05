# Product Backlog inicial

> **Referencia de Foundation.** Conserva propuestas previas. Para programar rige el [alcance vigente de la demo](../project/MVP_SCOPE.md).

Orden propuesto por dependencias, evidencia y riesgo. Solo el trabajo documental de FASE 00 está dentro de la autorización actual. No hay Sprint Backlog comprometido, integrantes asignados ni estimaciones acordadas; fechas y asignación se definirán al planear.

| Prioridad / ID | Resultado | Referencias | Dependencia y criterio de aceptación | Estado |
|---|---|---|---|---|
| 1 / TASK-001 | Línea base documental de Foundation. | CAFE-REWARDS-FOUNDATION-001; [rúbrica](../project/ACADEMIC_DELIVERABLES.md) | Encargo actual; informe con validaciones, límites y transición sin ejecutar. | IN_REVIEW |
| 2 / TASK-002 | Entrevista, encuesta y SRS revisados. | CAFE-REWARDS-REQUIREMENTS-001, ENT-001, ENC-001 | Foundation revisada, autorización explícita y participantes; evidencias reales y requisitos trazados. | NOT_STARTED |
| 3 / TASK-003 | Procesos, BPMN y UML revisados. | BPMN-001, CU-001–CU-008 | TASK-002; coherencia de modelos con procesos confirmados y requisitos. | NOT_STARTED |
| 4 / TASK-004 | Diseño de datos, rutas, páginas y seguridad. | ADR-001–ADR-010, RNF-003 y RNF-007 | TASK-003; propuesta revisada, concordancia entre permisos, modelo relacional, atomicidad y pruebas. | NOT_STARTED |
| 5 / TASK-005 | Base técnica y CI localmente reproducibles. | ADR-009, ADR-010 | TASK-004 más decisión de versiones; entorno limpio y workflow sencillo verificados. | NOT_STARTED |
| 6 / HU-001 | Como cliente, consultar mi perfil, QR, saldo e historial del programa. | RF-001–RF-005, RF-008, RF-009, RF-010 | TASK-005; acceso limitado a recursos propios; trazabilidad a CP. | NOT_STARTED |
| 7 / HU-002 | Como empleado, registrar compras pagadas y confirmar canjes de clientes identificados. | RF-005–RF-008, RF-010, RF-011 | TASK-005, HU-001 y catálogo/tasa iniciales aprobados; operaciones atómicas y sin duplicar o sobregirar. | NOT_STARTED |
| 8 / HU-003 | Como administrador, configurar el programa, gestionar empleados y supervisar operaciones. | RF-012–RF-015 | TASK-005 y operaciones de HU-002 para supervisión; permisos y reversos verificables. Separar catálogo/tasa base de supervisión para evitar dependencias circulares. | NOT_STARTED |
| 9 / TASK-006 | Validación de calidad y evidencias. | RNF-001–RNF-010 y [CP](../quality/QUALITY_PLAN.md) | Incremento demostrable; registrar resultados efectivos, defectos y limitaciones. | NOT_STARTED |
| 10 / TASK-007 | Entrega y demostración académica. | [Rúbrica](../project/ACADEMIC_DELIVERABLES.md) | TASK-006; documento final, dictamen y demo con evidencia/limitaciones declaradas. | NOT_STARTED |

Refinar alcance y granularidad según la [metodología](../project/DEVELOPMENT_METHODOLOGY.md). No confundir estas historias candidatas con trabajo aprobado.
