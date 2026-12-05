# Café Rewards — instrucciones para Codex

Proyecto académico, local y de una sola sucursal. Antes de programar, leer el [alcance vigente](docs/project/MVP_SCOPE.md) y la [primera tarea](docs/project/INICIO_CODEX.md). Los documentos históricos no amplían el alcance.

## Límites

- Esta revisión prepara la programación; no crea aplicación, base, dependencias ni workflow. Empezar la tarea `TASK-005` solo cuando el usuario envíe la instrucción de inicio indicada en la guía.
- Usar Python, FastAPI y páginas HTML con Jinja2 y CSS/Tailwind compilado localmente. Formularios HTML antes que JavaScript; agregarlo solo cuando simplifique la interacción. Un solo servidor de aplicación.
- Usar PostgreSQL local, Psycopg 3 y SQL parametrizado; sin ORM, Docker, frontend separado ni despliegue. No configurar staging ni un entorno de pruebas permanente.
- Usar solo datos ficticios. Escuchar únicamente en loopback para la demo. Calcular puntos y validar importes en el servidor; garantizar referencia única y confirmar compra y acreditación en la misma transacción.
- No añadir autenticación multirol, QR/cámara, pagos, caja, administración, reportes ni canje en la primera entrega. Si la rúbrica exige una ampliación, acordarla antes de implementarla.
- Código nuevo, interfaz y documentación en español, salvo nombres impuestos por herramientas o estándares. Mantener los nombres actuales de los documentos para preservar sus enlaces. Mantener los IDs existentes y no reutilizarlos para otros conceptos.

## Forma de trabajo

Un cambio pequeño y demostrable por vez: prueba que falla por el motivo esperado → implementación mínima → prueba que pasa. No afirmar validaciones que no se ejecutaron. Consultar el [plan de calidad](docs/quality/QUALITY_PLAN.md) para aislamiento de datos y evidencia mínima.

Preservar cambios existentes. No ejecutar commits, pushes, merges, renombrar ramas ni desplegar sin autorización. Si se autoriza un commit, usar Conventional Commits sin `Co-Authored-By` ni atribución de IA.
