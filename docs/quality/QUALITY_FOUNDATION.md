# Plan de calidad y pruebas

> **Referencia de Foundation.** Conserva propuestas previas. Para programar rige el [alcance vigente de la demo](../project/MVP_SCOPE.md).

Estrategia propuesta: Pytest para automatizar reglas y ocho recorridos pequeños de integración, navegador para observar el uso real y una comprobación HTTP de rendimiento. **Todas las pruebas del producto están NOT_EXECUTED.** La revisión documental de Foundation no sustituye estos resultados.

## Pruebas automatizadas

### Unitarias

| ID | Objeto y criterios |
|---|---|
| CP-019 | Parametrizar el cálculo: $150 → 15, $159 → 15, $9 → 0 con tasa $10 MXN; comprobar fronteras decimales, rechazo de importe negativo y de tasa cero, negativa o inválida. |
| CP-020 | Validar entradas, recompensa inactiva o no disponible, costo no positivo, saldo insuficiente y saldo exactamente igual al costo. Una autorización inválida no se transforma en permiso por el valor del QR. |
| CP-021 | Comprobar que una reversión usa puntos originales, impide saldo negativo y no vuelve a deducir al repetir una anulación; validar también que la anulación de una compra sin puntos registra compensación de efecto cero sin cambiar el saldo. |
| CP-022 | Verificar hash Argon2id, contraseña válida e inválida y necesidad de no almacenar/registrar texto claro. Usar datos de prueba ficticios e inspección sin publicar hashes. |

Usar parametrización con Pytest cuando reduzca duplicación; no introducir frameworks de mocking adicionales sin necesidad. Véase el objetivo de cobertura [RNF-009](../requirements/NON_FUNCTIONAL_REQUIREMENTS.md): 80 % propuesto de líneas en lógica crítica de puntos y canjes, medible con `pytest-cov` si se autoriza. No aplicar ese umbral a plantillas, archivos de configuración o módulos sin lógica relevante.

### Integración principal

Usar FastAPI TestClient y **PostgreSQL separado** de desarrollo, con credenciales exclusivas. Fixtures pequeñas preparan/limpian datos ficticios; verificar explícitamente que la conexión selecciona una base de prueba antes de poblar o limpiar. Afirmar respuesta HTTP y estado persistido, no solo el mensaje. No sustituir PostgreSQL por SQLite para evaluar restricciones, bloqueos o transacciones.

| ID | Escenario | Respuesta y efecto esperado en PostgreSQL |
|---|---|---|
| CP-001 | Registro de cliente | Acepta alta válida; exactamente un usuario CUSTOMER y perfil con credencial protegida; rechaza datos inválidos o duplicados sin registros parciales. |
| CP-002 | Inicio de sesión | Acepta credenciales válidas; existe la sesión esperada; las inválidas no crean una sesión. Comprobar expiración, logout e invalidación. |
| CP-003 | Rechazo de acceso no autorizado | Sin sesión, rol indebido, propiedad ajena o token CSRF inválido: rechazo sin revelar datos ni cambiar tablas; revisar el inventario completo de rutas protegidas. |
| CP-004 | Registro de compra y acreditación | Acepta compra pagada con datos y tasa válidos, persiste compra y efecto exacto en puntos; compra impaga/importe inválido no escribe; comprobar que una tasa posterior no cambia el historial. |
| CP-005 | Prevención de compras duplicadas | Tras repetir referencia existente, rechazo sin una segunda compra ni acreditación. |
| CP-006 | Canje válido | Confirmación por empleado y registro histórico con costo aplicado más deducción exacta; una modificación del catálogo no reescribe el canje. |
| CP-007 | Canje con saldo insuficiente | Rechazo sin canje ni débito; extender con recompensa inactiva/no disponible. |
| CP-008 | Anulación de compra | ADMIN autorizado cambia estado y compensa sin eliminar compra; confirmar rechazo por rol o saldo insuficiente y, ante repetición, ausencia de segundo movimiento. |

Cobertura focalizada posterior: **CP-023** ejecuta intentos concurrentes desde conexiones independientes para una misma referencia y para canjes o anulaciones que compiten por el mismo saldo; comprobar máximo un efecto por referencia/anulación y nunca saldo negativo. **CP-024** fuerza un fallo controlado entre escrituras de compra, canje y anulación (uno por operación); verificar rollback de filas y saldo y ausencia de efectos parciales. No crear un marco de pruebas adicional.

## Pruebas manuales de navegador

Para todos los casos, **«—» significa no obtenido y sin evidencia**. Registrar navegador, versión, tamaño y entorno, incluyendo capturas depuradas o acta cuando se ejecute. No incorporar Playwright, Cypress ni Selenium en este alcance.

| ID | Precondiciones | Pasos | Resultado esperado | Resultado obtenido | Estado | Evidencia |
|---|---|---|---|---|---|---|
| CP-009 | Aplicación futura; datos ficticios nuevos. | Abrir registro, enviar datos válidos; repetir con dato duplicado. | Alta como CUSTOMER; duplicado no crea otra cuenta y muestra mensaje claro. | — | NOT_EXECUTED | — |
| CP-010 | Cuentas de los tres roles. | Iniciar sesión con cada rol; probar contraseña errónea; cerrar sesión y volver a página protegida. | Menú y accesos del rol; error comprensible; la sesión anterior no da acceso. | — | NOT_EXECUTED | — |
| CP-011 | CUSTOMER autenticado con compras y puntos de muestra. | Navegar con teclado a perfil, catálogo e historial; comparar saldo e historiales con datos esperados. | Perfil y datos propios, saldo consistente, compras y movimientos legibles, catálogo vigente con disponibilidad. | — | NOT_EXECUTED | — |
| CP-012 | CUSTOMER autenticado y un QR ficticio. | Abrir perfil y mostrar el QR; decodificar su contenido con el lector de prueba. | QR visible, opaco, sin datos personales ni credenciales. | — | NOT_EXECUTED | — |
| CP-013 | EMPLOYEE autenticado, cámara autorizada en contexto seguro y códigos válidos e inválidos. | Escanear válidos e inválidos; denegar cámara; comprobar alternativa autorizada. | Identifica solo al cliente válido, muestra datos mínimos, no otorga permisos y ofrece alternativa sin cámara. | — | NOT_EXECUTED | — |
| CP-014 | EMPLOYEE autenticado, cliente identificado y referencia ficticia pagada. | Registrar compra; consultar saldo; volver a introducir la referencia. | Se registra una vez, el saldo refleja el cálculo y el duplicado no suma puntos. Registrar tiempos/errores de uso cuando corresponda. | — | NOT_EXECUTED | — |
| CP-015 | EMPLOYEE autenticado, cliente identificado y recompensas de prueba. | Simular petición presencial; confirmar válido; intentar con saldo insuficiente y con recompensa no disponible. | Válido descuenta una vez; intentos inválidos no alteran saldo ni historial. | — | NOT_EXECUTED | — |
| CP-016 | ADMIN y un rol no autorizado; catálogo y compras ficticias. | Crear/editar/activar/desactivar recompensa y cambiar disponibilidad y costo; cambiar tasa; dar de alta/editar/deshabilitar/reactivar empleado; consultar clientes, compras, canjes y conteos; anular compra válida y probar desde rol no autorizado. | Controles conforme al rol, cambios prospectivos, sesiones de empleado deshabilitado invalidadas, supervisión coherente y compensación única sin borrar datos. | — | NOT_EXECUTED | — |
| CP-017 | Navegadores modernos disponibles y datos de demostración. | Repetir acceso, consulta, compra y canje en Chrome, Firefox, Edge y Safari; revisar 360, 768, 1280 y 1920 px CSS y navegación por teclado. | Formularios, navegación y mensajes accesibles en tamaños evaluados; sin pérdida de datos o controles por tamaño; registrar fallos por combinación. | — | NOT_EXECUTED | — |
| CP-018 | Base ficticia con operaciones, herramientas PostgreSQL y base de restauración separada. | Generar respaldo con `pg_dump`, restaurar y reconciliar saldos, conteos y restricciones. | Restauración reproducible y verificable, no equivalente a demostrar RPO/RTO de producción. | — | NOT_EXECUTED | — |

## Otras verificaciones propuestas

- **CP-025 — Rendimiento:** script HTTP pequeño en FASE 06, no TestClient ni plataforma de carga. Uvicorn y PostgreSQL reales con fixture y CPU/memoria, SO, versiones y red registrados. Separar lotes de saldo, compras y canjes, cada uno con 100 solicitudes válidas propuestas, 10 usuarios concurrentes, calentamiento excluido y datos que permitan distinguir colisiones. Calcular P95 de extremo a extremo por operación, registrar volumen y errores; meta < 2 s sin errores inesperados. No extrapolar a producción.
- **CP-026 — Mantenibilidad:** revisión de límites de módulos y reporte de cobertura acotado a lógica crítica con método de RNF-009.
- **CP-027 — Privacidad y seguridad de transporte:** revisar propiedad, exposición de campos y registros sin datos sensibles; verificar solo en un entorno HTTPS candidato los atributos de cookie y transporte. Decodificar QR de prueba y probar su no equivalencia a credencial.
- **CP-028 — Usabilidad:** sesión guiada por guion de evaluación, sin ayuda operativa, sobre compra; registrar intentos válidos, completados y porcentaje, con objetivo de RNF-004. No confundir la ejecución técnica de CP-014 con una evaluación de usuarios.
- **CP-029 — Naturaleza de los puntos:** revisar que no exista transferencia, retiro en dinero ni tarea de vencimiento dentro del MVP y probar que un saldo histórico no vence al consultar en una fecha posterior.

## Integración continua futura

Crear en **FASE 04**, no en Foundation, un único workflow `.github/workflows/ci.yml` con **un job principal** en un runner Ubuntu administrado por GitHub. Disparadores: pull request hacia `main` y push a `main`.

1. Checkout del repositorio.
2. Configurar la versión de Python verificada para el proyecto.
3. Instalar dependencias con pip desde `requirements.txt`.
4. Instalar o configurar y arrancar PostgreSQL como servicio local del runner; crear base desechable con credenciales exclusivas de pruebas.
5. Aplicar scripts SQL numerados a la base desechable.
6. Ejecutar Ruff y exigir resultado satisfactorio.
7. Ejecutar Pytest con el entorno de prueba explícito y exigir resultado satisfactorio.
8. Registrar el resultado en el log del workflow, sin credenciales ni datos sensibles.

Sin `services:` con imágenes, Docker, `continue-on-error`, matrices, múltiples jobs, workflows reutilizables complejos, gates empresariales, imágenes, publicación, release pipelines, CD, despliegues, benchmarks en CI ni infraestructura externa.

**Cierre de evidencia:** identificar revisión del código, comando, entorno, fecha, casos y resultado; registrar defectos con BUG-XXX. Usar únicamente PASS, FAIL, BLOCKED, NOT_EXECUTED o NOT_APPLICABLE para resultados de validación; usar lo no ejecutado como pendiente.
