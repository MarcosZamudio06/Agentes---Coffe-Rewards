# Café Rewards — instrucciones para Codex

Proyecto académico, local y de una sola sucursal. Antes de programar, leer el [alcance vigente](docs/project/MVP_SCOPE.md) y el [backlog](docs/management/BACKLOG.md). Los documentos históricos no amplían el alcance.

## Límites

- `TASK-004`, `TASK-005`, `HU-002` y `TASK-006` están cerradas. El arquitecto aceptó el MVP y la integración de `TASK-007`, que sigue `IN_REVIEW` por pendientes académicos externos. `TASK-008` documenta el rediseño histórico del empleado. `TASK-009`, `TASK-010` y `TASK-011` autorizan refinamiento visual, acceso de clientes ficticios por correo, compras por referencia y catálogo con canje.
- Usar Python, FastAPI y páginas HTML con Jinja2 y CSS/Tailwind compilado localmente. Formularios HTML antes que JavaScript; agregarlo solo cuando simplifique la interacción. Un solo servidor de aplicación.
- Usar PostgreSQL local, Psycopg 3 y SQL parametrizado; sin ORM, Docker, frontend separado ni despliegue. No modificar bases existentes ni instalar servicios sin autorización. Las pruebas de persistencia requieren datos aislados y desechables; no configurar staging ni un entorno de pruebas permanente.
- Usar solo datos ficticios. Escuchar únicamente en loopback para la demo. El ensayo móvil opcional descrito en el README requiere autorización, HTTPS confiable, una instancia temporal y datos aislados; no cambia la configuración de la demo. Calcular puntos y validar importes en el servidor; garantizar referencia única y confirmar compra y acreditación en la misma transacción.
- Mantener la demo y PostgreSQL en loopback (`127.0.0.1:5434` para `cafe_rewards` y `cafe_rewards_test`). Las acciones del cliente toman su identidad de la sesión y los importes de referencias precargadas. El QR referencia únicamente un canje confirmado; CR-002 permite consultarlo y registrar una entrega única con sesión de empleado y CSRF. No identifica al cliente ni concede permisos. CR-003 permite usar la cámara del empleado en contexto seguro exclusivamente para leer ese comprobante, con decodificación local, método manual y confirmación de entrega independiente. No añadir escáner de identidad, autenticación multirol, pagos, caja, administración, reportes ni despliegue.
- CR-001 autoriza el canje autónomo con QR posterior. Conservar la atestación interna de pago de RF-006 y no convertir solicitudes históricas en débitos. Código nuevo, interfaz y documentación en español, salvo nombres impuestos por herramientas o estándares. Mantener los nombres actuales de los documentos para preservar sus enlaces. Mantener los IDs existentes y no reutilizarlos para otros conceptos.

## Forma de trabajo

Un cambio pequeño y demostrable por vez: prueba que falla por el motivo esperado → implementación mínima → prueba que pasa. No afirmar validaciones que no se ejecutaron. Consultar el [plan de calidad](docs/quality/QUALITY_PLAN.md) para aislamiento de datos y evidencia mínima.

Preservar cambios existentes. No ejecutar commits, pushes, merges, renombrar ramas ni desplegar sin autorización. Si se autoriza un commit, usar Conventional Commits sin `Co-Authored-By` ni atribución de IA.
