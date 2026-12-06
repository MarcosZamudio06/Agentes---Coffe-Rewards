# Primera tarea para Codex — TASK-005

> **Instrucción histórica, no activa.** TASK-005 fue completada y aceptada. El arranque actual está en el [README](../../README.md). El texto siguiente conserva las instrucciones previas al desarrollo.

**Objetivo:** preparar el arranque local del monolito sin adelantar módulos. La aplicación todavía no existe. Para iniciar esta tarea, copiar el mensaje del final en un chat de Codex abierto en el proyecto.

## Alcance de la tarea

1. Leer [AGENTS.md](../../AGENTS.md), el [alcance](MVP_SCOPE.md) y la [arquitectura](../architecture/ARCHITECTURE.md). Inspeccionar el repositorio sin alterar el trabajo existente.
2. Comprobar qué herramientas locales están disponibles. No suponer versiones, credenciales ni un servicio PostgreSQL en ejecución. No instalar servicios del sistema ni cambiar bases existentes sin permiso.
3. **Rojo:** escribir una prueba HTTP pequeña para la página inicial: respuesta 200 y el título «Café Rewards». Mostrar que falla antes de crear esa página.
4. **Verde:** crear solo FastAPI, una plantilla Jinja2, el CSS Tailwind compilado localmente y las dependencias Python mínimas, y repetir la prueba. La página debe indicar que la compra aún no está implementada.
5. Documentar en el README los comandos comprobados de arranque y de prueba. Verificar la página en loopback. Si falta un requisito, indicar cuál y qué validación quedó pendiente.

**Listo cuando:** la prueba pasa, la aplicación sirve la página inicial y su CSS local, y el arranque queda reproducible desde el README. Esta tarea no necesita una conexión a PostgreSQL: el esquema y las pruebas de persistencia van con la primera compra.

**No incluir:** compras, entradas de demostración en una base, ORM, Docker, CI, QR, canjes, autenticación, despliegues, commits ni pushes.

## Mensaje para copiar en Codex

> Empieza únicamente TASK-005 según docs/project/INICIO_CODEX.md. Lee AGENTS.md y el alcance vigente. Preserva los cambios existentes. Escribe primero la prueba de la página inicial y registra Rojo → Verde con evidencia. Prepara solo el arranque local con FastAPI, Jinja2 y Tailwind local; actualiza el README con los pasos comprobados. No implementes módulos, no crees bases, no instales servicios del sistema y no hagas commits ni pushes. Detente al cerrar la tarea y reporta los resultados y cualquier bloqueo.
