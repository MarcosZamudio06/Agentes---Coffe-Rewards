# Informe de Foundation — Café Rewards

> **Corte histórico de FASE 00.** El bloqueo de Git, el alcance conceptual en ese momento y las pruebas no ejecutadas describen exclusivamente aquella fase. El estado vigente figura en el [backlog](../management/BACKLOG.md), el [alcance aprobado](MVP_SCOPE.md) y el [informe final](../academic/FINAL_REPORT.md).

| Campo | Resultado |
|---|---|
| TASK-ID | CAFE-REWARDS-FOUNDATION-001 |
| Estado | **BLOCKED** para el cierre formal; documentación preparada para revisión. |
| Fase | FASE 00 — Foundation |
| Bloqueo | El directorio entregado no contiene metadatos Git ni pertenece a un repositorio. No se autorizó inicializar Git; quedaron bloqueadas sus dos comprobaciones nativas. |

## Resumen ejecutivo

La línea base documental delimita el MVP, describe el diseño y los controles previstos, y vincula requisitos, casos de uso y verificaciones. Los requisitos y las reglas son propuestas; no se ejecutaron pruebas del producto, no se levantaron datos con la cafetería y no se acredita aceptación académica o comercial.

## Archivos creados

| Rutas | Propósito |
|---|---|
| [AGENTS.md](../../AGENTS.md), [README.md](../../README.md), [docs/README.md](../README.md) | Instrucciones permanentes, entrada al proyecto e índice documental. |
| [PROJECT_CHARTER.md](PROJECT_CHARTER.md), [MVP_SCOPE.md](MVP_SCOPE.md), [ACADEMIC_DELIVERABLES.md](ACADEMIC_DELIVERABLES.md), [DEVELOPMENT_METHODOLOGY.md](DEVELOPMENT_METHODOLOGY.md), [ROADMAP.md](ROADMAP.md), [FOUNDATION_REPORT.md](FOUNDATION_REPORT.md) | Acta, alcance, rúbrica, Scrum adaptado, fases y evidencia de esta tarea. |
| [SRS.md](../requirements/SRS.md), [FUNCTIONAL_REQUIREMENTS.md](../requirements/FUNCTIONAL_REQUIREMENTS.md), [NON_FUNCTIONAL_REQUIREMENTS.md](../requirements/NON_FUNCTIONAL_REQUIREMENTS.md), [BUSINESS_RULES.md](../requirements/BUSINESS_RULES.md), [TRACEABILITY_MATRIX.md](../requirements/TRACEABILITY_MATRIX.md) | Especificación preliminar, catálogos de requisitos y reglas y trazabilidad a pruebas propuestas. |
| [elicitation/INTERVIEW.md](../requirements/elicitation/INTERVIEW.md), [elicitation/SURVEY.md](../requirements/elicitation/SURVEY.md), [use-cases/README.md](../requirements/use-cases/README.md) | Guion de entrevista, instrumento de encuesta y catálogo inicial de casos de uso. |
| [modeling/README.md](../modeling/README.md), [processes/README.md](../modeling/processes/README.md), [bpmn/README.md](../modeling/bpmn/README.md), [uml/README.md](../modeling/uml/README.md) | Conceptos iniciales y condiciones de entrega para los artefactos de modelado pendientes. |
| [ARCHITECTURE.md](../architecture/ARCHITECTURE.md), [ARCHITECTURE_DECISIONS.md](../architecture/ARCHITECTURE_DECISIONS.md) | Monolito modular, integridad, seguridad, ejecución futura y registro central de decisiones. |
| [ISO_STANDARDS.md](../standards/ISO_STANDARDS.md), [MATURITY_MODELS.md](../standards/MATURITY_MODELS.md) | Tres normas con ediciones verificadas y comparación de cinco modelos. |
| [QUALITY_PLAN.md](../quality/QUALITY_PLAN.md) | Pruebas futuras, evidencia esperada y diseño de un único workflow de CI. |
| [BACKLOG.md](../management/BACKLOG.md), [RISK_REGISTER.md](../management/RISK_REGISTER.md), [CHANGE_LOG.md](../management/CHANGE_LOG.md), [FINAL_REPORT_OUTLINE.md](../academic/FINAL_REPORT_OUTLINE.md) | Trabajo pendiente, riesgos, control de cambios y esquema del informe académico. |

**Archivos preexistentes modificados o eliminados:** ninguno. La inspección inicial mostró un directorio vacío.

## Stack y alcance

Un servidor Python/FastAPI/Uvicorn con Pydantic, Jinja2, HTML5, CSS3, Tailwind CLI preferentemente independiente y JavaScript Vanilla. PostgreSQL mediante Psycopg 3 y SQL nativo parametrizado, sesiones de servidor con cookies, Argon2id, qrcode y html5-qrcode. Calidad con Pytest/TestClient y Ruff, documentación con OpenAPI/Swagger, entorno venv/pip y GitHub Actions simple. No se fijaron versiones. Sin ORM, SPA, React, Docker, microservicios ni despliegues automáticos; las restricciones completas están en [AGENTS.md](../../AGENTS.md).

El [MVP](MVP_SCOPE.md) cubre una sucursal, tres roles y ocho módulos: autenticación, clientes, QR opaco, compras ya pagadas, puntos, recompensas, canjes y administración. Incluye historial, reportes básicos y anulaciones autorizadas; excluye cobrar, facturar, operar caja o inventario, multisucursal y convertir o transferir puntos. No autoriza producción.

## Decisiones establecidas y pendientes

Los [diez ADR](../architecture/ARCHITECTURE_DECISIONS.md) separan las restricciones fijadas por el responsable de los detalles propuestos. Quedan pendientes la confirmación de requisitos, tasa inicial y consumo elegible, fuente de las referencias de compra, catálogo y disponibilidad, excepciones de anulación, permisos y alternativa de identificación. También quedan por acordar parámetros de sesión, estrategia física de saldo y bloqueo, herramientas compatibles, criterios de evaluación y responsables de entregables. Todo cambio de stack exige autorización expresa y actualización del ADR correspondiente.

## Matriz de validación documental

PASS confirma evidencia documental, no implementación ni aprobación del cliente. Las comprobaciones de producto y CI permanecen **NOT_EXECUTED**.

| N.º | Criterio | Resultado | Evidencia |
|---:|---|---|---|
| 1 | AGENTS.md | PASS | Archivo raíz con reglas, proceso, convenciones y estados. |
| 2 | Alcance del MVP | PASS | Alcance de una sucursal con inclusión, exclusión y aceptación. |
| 3 | Stack consistente | PASS | AGENTS.md, arquitectura y ADR coinciden; no se fijaron dependencias. |
| 4 | React ausente | PASS | Solo Markdown; React se menciona como prohibición. |
| 5 | Docker ausente | PASS | Sin archivos, servicios o configuración de Docker; solo referencia restrictiva. |
| 6 | ORM ausente | PASS | Sin módulos, dependencias ni configuración de ORM. |
| 7 | Python y FastAPI definidos | PASS | Stack de AGENTS.md y ADR-002. |
| 8 | PostgreSQL definido | PASS | Arquitectura, ADR-005 y guía futura de preparación. |
| 9 | HTML, CSS y Tailwind definidos | PASS | ADR-003, ADR-004 y arquitectura. |
| 10 | SQL nativo definido | PASS | SQL parametrizado, Psycopg 3 e integridad relacional en arquitectura. |
| 11 | Tres actores | PASS | CUSTOMER, EMPLOYEE y ADMIN en el alcance. |
| 12 | 15 RF | PASS | RF-001–RF-015, con criterios y estado. |
| 13 | 10 RNF | PASS | RNF-001–RNF-010, con métodos de evaluación. |
| 14 | Cinco reglas | PASS | RN-001–RN-005, pendientes de aprobación. |
| 15 | Ocho casos de uso | PASS | CU-001–CU-008 identificados; sin fichas completas. |
| 16 | Diez clases conceptuales | PASS | Diez conceptos propuestos; sin diagrama ni implementación. |
| 17 | Tres normas ISO analizadas | PASS | Fichas públicas oficiales consultadas; análisis sin declaración de conformidad. |
| 18 | Cinco modelos comparados | PASS | Matrices de origen, escala, costos de adopción y ajuste al equipo. |
| 19 | Rúbrica registrada | PASS | 15 filas con cantidades, criterios y estado real; no equivale a acreditación. |
| 20 | Pruebas simplificadas | PASS | Pytest, ocho integraciones principales, pruebas manuales y evidencias propuestas. |
| 21 | GitHub Actions simplificado | PASS | Un workflow futuro con un job Ubuntu y PostgreSQL local, sin contenedores. |
| 22 | Roadmap | PASS | Fases 00–07, con entradas y salidas. |
| 23 | Criterios de aceptación | PASS | Alcance del MVP, criterios por RF y verificaciones planificadas. |
| 24 | Riesgos | PASS | 14 riesgos con prioridad, mitigación y responsables por asignar. |
| 25 | Consistencia de IDs | PASS | Series comprobadas y referencias contrastadas contra los catálogos. |
| 26 | Referencias documentales | PASS | 164 enlaces relativos con sus destinos y anclas comprobados. Fuentes principales de las normas verificadas por separado. |
| 27 | Ausencia de secretos | PASS | Inspección del conjunto documental y búsqueda acotada de patrones de credenciales; sin hallazgos. |
| 28 | Sin implementación no autorizada | PASS | Solo 30 Markdown no vacíos; sin código, base de datos, dependencias o workflow. |
| 29 | `git diff --check` | BLOCKED | El comando nativo no puede comparar un repositorio inexistente (salida 129). Como control alternativo, `git diff --no-index --check` sin diagnósticos sobre cada Markdown. |
| 30 | `git status --short` | BLOCKED | Git devuelve `not a git repository` (salida 128). No hay rama ni índice que inspeccionar. |

## Estado de la rúbrica

| Entregable | Requerido | Documentado | Estado real |
|---|---:|---:|---|
| Documento final | 1 | 0 | Esquema, no informe académico final. |
| Entrevista | 1 | 0 | Guion, no aplicada. |
| Encuesta | 1 | 0 | Instrumento, no aplicado. |
| BPMN | 1 | 0 | Previsto, no diagramado. |
| Diagrama de procesos | 1 | 0 | AS-IS y TO-BE pendientes; sin procesos inventados. |
| Requisitos funcionales | 15 | 15 | Elaborados como propuesta. |
| Requisitos no funcionales | 10 | 10 | Elaborados como propuesta. |
| Reglas de negocio | 5 | 5 | Elaboradas, no aprobadas. |
| Casos de uso | 8 | 8 identificados | Sin fichas detalladas. |
| Actores | ≥ 3 | 3 | Definidos, no validados. |
| Modelo de dominio | 1 | 0 | Catálogo conceptual, no modelo. |
| Diagrama de clases | 1 | 0 | Previsto, no diagramado. |
| Clases UML | ≥ 8 | 10 conceptos | Sin clases diagramadas. |
| Normas ISO analizadas | 3 | 3 | Análisis documental pendiente de revisión académica. |
| Modelos de madurez comparados | 5 | 5 | Comparados; sin evaluación formal de madurez. |

El [registro de entregables](ACADEMIC_DELIVERABLES.md) conserva responsables pendientes, dependencias y criterios de la rúbrica.

## Riesgos, bloqueos y estado de Git

Los riesgos principales son la expansión a punto de venta, una fuente de referencia de compra no confirmada, duplicidad, concurrencia, acceso indebido, compatibilidad de la cámara y falta de evidencia académica. Véanse las mitigaciones en el [registro de riesgos](../management/RISK_REGISTER.md). Los procesos actuales deben obtenerse con entrevista. Los instrumentos, resultados, revisiones y aprobaciones no se confunden entre sí.

Antes y después se comprobó que no hay repositorio Git. `main` es la convención futura, no la rama actual. No se ejecutaron `git init`, staging, commits, pushes, merges ni despliegues. Tampoco se instaló software ni se creó infraestructura. El registro de habilidades del proyecto no estaba disponible en el directorio vacío; se utilizó la habilidad documental instalada.

## Veredicto y siguiente paso

La documentación está **preparada para revisión**, no aprobada. Para cerrar el control de Git, comprobar los archivos en el proyecto versionado autorizado y ejecutar los dos comandos nativos; no inicializar ni copiar archivos sin aclarar si debe usarse un repositorio existente. Después de la revisión y autorización, la próxima tarea recomendada es **CAFE-REWARDS-REQUIREMENTS-001**. No se ejecutó en esta fase.
