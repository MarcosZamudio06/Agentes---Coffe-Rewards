# Referencias ISO y evidencia del MVP

Café Rewards aplica de forma selectiva prácticas de requisitos, calidad y ciclo de vida. Las ediciones se contrastaron con las fichas públicas de ISO. Las tablas relacionan prácticas del proyecto con evidencia disponible; no se revisaron exhaustivamente cláusulas ni se declara conformidad, certificación o aptitud para producción.

## ISO/IEC/IEEE 29148:2018 — Ingeniería de requisitos

La [ficha oficial](https://www.iso.org/standard/72089.html) describe procesos y elementos de información de la ingeniería de requisitos. En el proyecto se separan la solicitud inicial, las hipótesis por confirmar y los criterios que sí se pudieron probar.

| Práctica seleccionada | Entregable y evidencia | Límite |
|---|---|---|
| Preparar el levantamiento y documentar fuentes. | [SRS](../requirements/SRS.md), [ENT-001](../requirements/elicitation/INTERVIEW.md) y [ENC-001](../requirements/elicitation/SURVEY.md). | Instrumentos sin aplicar; el AS-IS no está observado. |
| Especificar y clasificar requisitos, reglas y escenarios. | Catálogos RF/RNF/RN desde el SRS y [ocho fichas](../requirements/use-cases/README.md) con identificadores estables. | El diseño conceptual no se presenta como implementación. |
| Verificar criterios y rastrear su evidencia. | [Matriz](../requirements/TRACEABILITY_MATRIX.md) enlaza los tramos RF-006–RF-009 con [pruebas e inspección real](../quality/VALIDATION_REPORT.md). | Verificación técnica del alcance de demo, no aprobación de requisitos por el cliente. |

## ISO/IEC 25010:2023 — Modelo de calidad del producto

Se utiliza la [ficha oficial del modelo SQuaRE](https://www.iso.org/standard/78176.html) como vocabulario para interpretar evidencias, no como un conjunto de umbrales impuestos por ISO.

| Criterio de la demo | Evidencia obtenida | Límite |
|---|---|---|
| Adecuación funcional | Compra pagada, cálculo de puntos en servidor, recarga de saldo e historial; 18/18 en la suite de TASK-006 y ensayo en navegador. | Cobertura de RF-006–RF-009 solo en los tramos vigentes. |
| Integridad de datos | [DDL](../../sql/esquema.sql) con claves, restricciones y referencias; la integración provocó un fallo de acreditación y confirmó la reversión de la compra. | Sin prueba de respaldo/restauración ni métricas operativas. |
| Prevención de duplicados | Restricción `UNIQUE` sobre referencia; el navegador recibió 409 y PostgreSQL conservó una compra y un movimiento para la referencia del ensayo. | No se ejecutó prueba de concurrencia. |
| Usabilidad básica y capacidad de interacción | Formularios legibles, saldo e historial visibles y avisos diferenciados; inspección en escritorio y ventana de 390 px con [capturas reales](../quality/VALIDATION_REPORT.md). | No hubo estudio con usuarios, matriz multinavegador, teléfono físico ni certificación de accesibilidad. |
| Mantenibilidad | División acotada entre [rutas](../../principal.py), [reglas y datos](../../fidelizacion.py), plantillas y scripts SQL; [guía de arranque](../../README.md) y pruebas reproducibles. | Evidencia estructural, no cobertura medida ni auditoría de mantenibilidad. |

Desempeño, seguridad de producción y recuperación no se dan por evaluados; los RNF históricos conservan sus metas como propuestas. El MVP no cobra ni controla procesos físicos.

## ISO/IEC/IEEE 12207:2026 — Ciclo de vida del software

La [ficha oficial](https://www.iso.org/standard/90219.html) presenta un marco de procesos de ciclo de vida que no prescribe una metodología específica. La edición 2026 sucede a la de 2017, retirada.

| Actividad practicada | Entregable y evidencia |
|---|---|
| Definir alcance, diseñar e implementar por incrementos. | [Alcance](../project/MVP_SCOPE.md), [arquitectura](../architecture/ARCHITECTURE.md), iteraciones Rojo → Verde y etapas de [desarrollo](../project/DEVELOPMENT_METHODOLOGY.md). |
| Integrar y verificar. | PostgreSQL de demo y de pruebas separados; pruebas automatizadas con cuatro integraciones reales y verificación de ausencia de esquemas temporales remanentes. |
| Validar la demostración y preparar su revisión. | [Validación manual](../quality/VALIDATION_REPORT.md), capturas y [guion de exposición](../academic/PRESENTATION_GUIDE.md). |
| Gestionar cambios, riesgos y bloqueos. | [Backlog](../management/BACKLOG.md), [cambios](../management/CHANGE_LOG.md) y [riesgos](../management/RISK_REGISTER.md). |

No se afirma haber cubierto todo el ciclo de vida: no se desplegó, no se operó en producción, no hubo CI y el dictamen docente sigue pendiente. TASK-007 integra evidencia previa sin volver a ejecutar pruebas.

## Aplicación parcial a CR-002

| Referencia ya adoptada | Evidencia de la práctica | Límite |
|---|---|---|
| ISO/IEC/IEEE 29148:2018 | [CR-002](../management/CR-002.md) traza origen, alcance, RF-016, RN-006, CU-009, criterios y Tablas 16/17 con la [matriz](../requirements/TRACEABILITY_MATRIX.md). | No valida requisitos con usuarios reales. |
| ISO/IEC 25010:2023 | Adecuación funcional: flujo único; fiabilidad: condiciones de carrera y rollback; seguridad: sesión, CSRF y QR sin datos personales; mantenibilidad: separación de capas y migración; capacidad de interacción: formularios y ancho de ventana. Véase [registro ejecutado](../quality/REDEMPTION_VALIDATION.md). | Sin auditoría, estudio de usuarios, matriz de dispositivos ni evaluación integral de calidad. |
| ISO/IEC/IEEE 12207:2026 | Actualización de requisitos, implementación incremental, verificación y gestión del cambio/configuración: solicitud, base Git, artefactos y evidencia reproducible. | Sin cobertura del ciclo de vida completo ni operación productiva. |
