# Registro central de decisiones arquitectónicas

> **Referencia de Foundation.** Conserva propuestas previas. Para programar rige el [alcance vigente de la demo](../project/MVP_SCOPE.md).

Las restricciones **ESTABLISHED** proceden del encargo inicial; no son evidencia de validación con el cliente. Los detalles **PROPOSED** requieren revisión. Los estados de la tabla pertenecen a Foundation; para distinguir lo construido de lo conceptual, consultar la [arquitectura vigente](ARCHITECTURE.md). En esta línea base todavía no se habían implementado sesiones, QR ni CI. El estado vigente se indica al final.

| ID y tema | Contexto | Decisión | Justificación | Alternativas y tradeoffs | Consecuencias | Estado |
|---|---|---|---|---|---|---|
| ADR-001 — Arquitectura monolítica modular | Una sucursal y equipo académico; interfaces a mantener reducidas. | Una aplicación con presentación, servicios y funciones de datos. | Se entiende el flujo extremo a extremo sin operar múltiples servicios. | Archivo único ahorra estructura inicial pero mezcla responsabilidades; servicios separados añaden infraestructura prohibida. | Un proceso de aplicación; límites internos se verifican por revisión. | ESTABLISHED; agrupación física concreta PROPOSED. |
| ADR-002 — Python y FastAPI como backend | El equipo debe demostrar Python y desarrollo HTTP tradicional. | Python, FastAPI, Uvicorn, Pydantic y OpenAPI en desarrollo. | Validación y documentación HTTP integradas con stack acotado. | Un framework más opinado traería estructuras no solicitadas; HTTP manual obliga a construir infraestructura. | Verificar versiones compatibles en FASE 04 y manejar I/O bloqueante conscientemente. | ESTABLISHED; diseño de rutas y versiones PROPOSED. |
| ADR-003 — HTML, CSS, Tailwind y JavaScript Vanilla | Interfaz mantenible sin aplicación frontend adicional. | HTML5, CSS3, Tailwind CSS local y JavaScript Vanilla. Preferir Tailwind CLI independiente. | Menor carga de herramientas y estáticos locales para demostración. | CSS sin Tailwind reduce herramientas, pero incumple el encargo; SPA incrementa complejidad y queda excluida. | Probar compilación local y navegadores; no usar CDN de desarrollo. | ESTABLISHED para frontend tradicional y Tailwind; elección de binario/configuración PROPOSED. |
| ADR-004 — Jinja2 para renderizar | Se reutilizan vistas de autenticación y roles. | Renderizado del servidor con layouts, componentes y formularios. | Una interfaz comprensible sin duplicar estructura ni estado del cliente. | HTML repetido no necesita motor pero dificulta mantenimiento; SPA exige más herramientas. | Los cambios dinámicos puntuales usan Fetch cuando sean necesarios. | ESTABLISHED; organización de plantillas PROPOSED. |
| ADR-005 — PostgreSQL y SQL nativo sin ORM | La evaluación requiere demostrar diseño relacional y SQL. | PostgreSQL, Psycopg 3, SQL parametrizado y scripts SQL numerados. | Consultas, restricciones y transacciones visibles y reproducibles. | ORM reduciría SQL manual pero incumple el requisito; SQLite no demuestra semántica PostgreSQL. | Se necesita una instancia local, datos de prueba aislados y revisión del SQL. | ESTABLISHED; registro físico de migraciones y permisos concretos PROPOSED. |
| ADR-006 — Sesiones | Se deben invalidar accesos sin introducir proveedores externos. | Cookies con identificadores opacos y estado del lado servidor en PostgreSQL; protección CSRF. | Revocación central en infraestructura ya prevista. | Sesión solo en cookie simplifica almacenamiento pero dificulta invalidación central; JWT no es mecanismo principal autorizado. | Controlar expiración, revocación, flags y permisos de operaciones. | ESTABLISHED para sesiones; TTL, almacenamiento específico y parámetros PROPOSED. |
| ADR-007 — Movimientos auditables de puntos | Se necesitan reversos, histórico y explicabilidad de saldo. | Guardar movimientos vinculados a su causa; compensar sin sobrescribir; serializar escrituras sobre el mismo cliente. | Explica cómo se obtuvo el saldo sin un sistema de Event Sourcing. | Solo saldo facilita lecturas pero pierde historial; saldo derivado evita sincronizar duplicados, aunque puede requerir más consulta; saldo materializado requiere mantener ambos atómicamente. | Precisar en FASE 03 saldo derivado o persistido, restricciones y orden de bloqueo; probar concurrencia. | ESTABLISHED para auditoría e integridad; técnica de saldo y bloqueo PROPOSED. |
| ADR-008 — Identificación mediante QR opaco | El QR reemplaza tarjeta, no autorización. | Identificador opaco, qrcode y html5-qrcode, validación en servidor y alternativa autorizada. | Minimiza exposición y mantiene continuidad si la cámara falla. | Incluir email facilitaría lectura humana pero expondría datos; código solo manual no demuestra el requisito QR. | Requiere validación de cámara, asociación y alternativa; nunca concede permisos. | ESTABLISHED para QR opaco; ciclo de vida y mecanismo alternativo PROPOSED. |
| ADR-009 — Ejecución local sin Docker | El equipo debe explicar el arranque de cada componente. | venv/pip, servidor Uvicorn y PostgreSQL local; sin Docker ni frontend separado. | Mantiene arquitectura y entorno pequeños. | Contenedores simplificarían homogeneidad pero están excluidos; estudiar diferencias por sistema operativo. | Documentar instalación, usuarios, permisos y verificación en entornos del equipo. | ESTABLISHED; instrucciones detalladas por sistema PROPOSED. |
| ADR-010 — Pruebas y CI simplificadas | Se requiere evidencia académica proporcionada y repetible. | Pytest, TestClient, PostgreSQL aislado, Ruff; único job Ubuntu en GitHub Actions sin contenedores ni CD. | Verifica reglas e integración con una secuencia breve. | Solo pruebas manuales no dan evidencia repetible; matrices/automatización E2E agregan costo y quedan fuera. | Exigir CI sin ocultar fallos y pruebas manuales de navegador como complemento. | ESTABLISHED para pruebas pequeñas y CI sencillo; fixtures, umbral y versiones PROPOSED. |

La [arquitectura](ARCHITECTURE.md) desarrolla estos criterios. Registrar solicitudes de modificación en el [control de cambios](../management/CHANGE_LOG.md). Ninguna propuesta habilita tecnologías prohibidas.

## ADR-011 — Separación mínima y atestación local

**Decisión vigente de la corrección académica (07/12/2026).** Mantener un monolito y concentrar SQL en un módulo de persistencia. Los servicios controlan el límite transaccional y las reglas; las rutas determinan actor y sesión. No se incorpora ORM, gestor de identidades, pasarela ni infraestructura distinta.

| Alternativa | Consecuencia |
|---|---|
| Conservar SQL y decisiones en una función | Menos módulos a corto plazo, pero no permite explicar ni comprobar el límite entre reglas y persistencia. |
| Introducir capas genéricas de repositorios, una autoridad externa o un sistema de cobro | Aumenta el costo y excede el alcance local. |
| Separar funciones Python y reutilizar sesión opaca con operador preconfigurado | Demuestra el control de backend y conserva la atomicidad; no constituye autenticación productiva ni verificación bancaria. |

Los ADR anteriores conservan sus estados históricos. Para QR, la demo vigente solo implementa un comprobante, no la identificación propuesta en ADR-008. La sesión implementada reside en memoria y no en PostgreSQL como proponía ADR-006.

## ADR-012 — Registro único de entrega tras canje autónomo

**Decisión de CR-002 (09/12/2026), pendiente de revisión arquitectónica.** Guardar estado, fecha y empleado en el propio canje; proteger su unicidad por UUID y cambiar el estado solo desde pendiente, con SQL condicional. La consulta no escribe. El QR no concede autoridad: el empleado conserva su sesión y CSRF; el GET de resultado relee PostgreSQL y no confía en un indicador del navegador.

| Alternativa | Tradeoff |
|---|---|
| Fila de canje con transición condicional | Menos tablas y controles para esta demo; modela un registro, no una logística de entregas parciales. |
| Tabla adicional de entregas con FK única | Permite evolucionar a otros metadatos sin tocar el canje; añade una relación y no aporta un recorrido adicional autorizado. |
| Estado solo en interfaz o emitir un segundo canje | No protege concurrentemente o altera el libro de puntos; se descartan. |

No se asume que los canjes anteriores se entregaron. No se retorna a la aprobación de CR-001; el cliente puede canjear con empleado deshabilitado. La prueba acotada se registra en [CR-002](../quality/REDEMPTION_VALIDATION.md).
