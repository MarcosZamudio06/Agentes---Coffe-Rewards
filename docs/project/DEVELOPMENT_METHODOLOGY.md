# Método de desarrollo aplicado

El trabajo fue **incremental y dirigido por evidencia**. Cada incremento tuvo un alcance autorizado, un resultado observable y criterios para saber si se podía cerrar. No se documentaron ceremonias Scrum, sprints, estimaciones, reuniones ni asignaciones formales.

| Etapa | Trabajo realizado y evidencia |
|---|---|
| Alcance y requisitos | Foundation registró la solicitud, restricciones y propuestas. El [alcance de demo](MVP_SCOPE.md) redujo el recorrido a una sucursal y datos ficticios; el [SRS](../requirements/SRS.md) conserva la distinción respecto del diseño conceptual. |
| Diseño | Se eligió un monolito local con FastAPI, Jinja2, Tailwind y PostgreSQL con SQL directo. El [diseño vigente](../architecture/ARCHITECTURE.md) distingue lo construido de los ADR históricos. |
| Incrementos Rojo → Verde | TASK-005 pasó del fallo esperado por la ausencia de `principal` a una prueba de inicio aprobada. HU-002 pasó de fallos esperados por módulo/ruta ausentes a 14 aprobadas y 4 omitidas mientras faltaba un destino PostgreSQL de pruebas. El [README](../../README.md#evidencia-previa) conserva ambos cortes. |
| Integración PostgreSQL | Se usó el clúster autorizado en 5434, con bases de demo y prueba separadas. TASK-004 y HU-002 cerraron cuando la evidencia real cubrió persistencia, duplicado y reversión transaccional; no se convirtió la omisión inicial en un pase. |
| Validación y entrega | TASK-006 ejecutó 18 pruebas y un recorrido en navegador con capturas. TASK-007 integra informe, modelos y guía sin cambiar el producto ni repetir validaciones. |

El [backlog](../management/BACKLOG.md) registra estados y criterios respaldados por evidencia. El [registro de cambios](../management/CHANGE_LOG.md) conserva decisiones autorizadas, y el [registro de riesgos](../management/RISK_REGISTER.md) hace visibles impedimentos y límites residuales. Un bloqueo se notifica con la evidencia disponible y se cierra solo al disponer del requisito o permiso faltante. La aceptación del MVP por el arquitecto no equivale al dictamen docente ni a validación de la cafetería.
