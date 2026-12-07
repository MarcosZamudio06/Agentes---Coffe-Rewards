# TASK-008 — Rediseño de Café Rewards

**Estado: `IN_REVIEW`.** Rediseño de la presentación y el flujo del empleado, sin cambios en el dominio ni en el esquema. Queda pendiente la revisión visual del arquitecto y del responsable del proyecto.

## Antes y después

| Antes | Después | Por qué |
|---|---|---|
| Encabezado alto, formulario de consulta permanente y saldo con poca jerarquía. | Barra compacta, búsqueda inicial y credencial espresso con el saldo como dato principal. | Distingue identificar al cliente de operar sobre su cuenta. |
| Formulario siempre abierto e historial por debajo de todos los campos. | **Registrar compra** abre una hoja en móvil o un diálogo centrado en escritorio. Sin JavaScript, el enlace abre el mismo formulario en línea. | El historial queda visible hasta iniciar una compra; no se duplica el formulario. |
| El 409 descartaba cliente, saldo, historial y borrador. | El error aparece junto a la referencia; el cliente y los valores se conservan. El 422 también permite corregir sin repetir la consulta. | El empleado puede distinguir una venta distinta de un envío duplicado sin perder su posición. |
| El historial tenía poca jerarquía y el estado vacío era solo una frase. | Filas con referencia, fecha y hora disponibles, importe y puntos; estado vacío que indica cómo iniciar. | Facilita comparar saldo y movimientos sin una tabla horizontal. |

**Diseño y habilidades aplicadas.** `emil-design-eng` y `animate`: escala táctil discreta, hoja de 230 ms al abrir y 180 ms al cerrar, curvas de salida y transiciones de transformación/opacidad sin animar el layout. `review-animations`: sin movimiento al abrir/cerrar por teclado ni secuencias repetidas al recargar; reducción de movimiento conserva solo un fundido. `mobile-native`: controles de al menos 44 px, entradas de 16 px, teclado decimal, áreas seguras y diálogo desplazable. `impeccable`: composición orientada a la operación, tokens y revisión de contraste; el detector estático no resolvió la URL CSS de Jinja, por lo que se comprobó la hoja real en el navegador. `webapp-testing`: casos, medidas y capturas en Chromium mediante Playwright.

**Decisiones de interacción.** La estimación no acredita puntos. El servidor confirma la operación por redirección `303` y usa exclusivamente una fila persistida del cliente para el aviso; no se anima un saldo estimado. Si una lectura secundaria falla, se preserva el estado HTTP del rechazo original y no se muestra un saldo ficticio. Ante un resultado incierto de escritura, la pantalla indica comprobar el historial antes de volver a enviar.

## Validación

| Verificación | Resultado |
|---|---|
| Suite inicial | **18/18**, incluidas cuatro integraciones reales. |
| Regresiones nuevas (RED) | **2 fallos esperados**: el duplicado perdía al cliente; el 422 perdía el saldo. |
| Primera suite con el rediseño | **17/20**: tres pruebas originales detectaron que un fallo de relectura convertía un rechazo 422 en 503. Se corrigió la precedencia sin editar esas pruebas. |
| Suite final | **20/20**, seis casos de integración, cero omitidos, 0.41 s; una advertencia de deprecación de Starlette/AnyIO. |
| Compra y recuperación reales | Inicio y consulta 200; compra de $159.50 → 303 y saldo 8 → 23; recarga sin reenvío; duplicado 409 (sin nueva compra), 422 con borrador y actividad conservados, código inexistente 404. Corrección a una referencia nueva e importe de $25.00 → 303 y saldo 25. Una conexión SQL independiente confirmó tres compras y tres movimientos, incluido el registro inicial de ensayo. |
| Responsive | **320 × 568, 360 × 800, 390 × 844, 430 × 932, 768 × 1024 y 1440 × 900**. Sin desbordamiento horizontal en inicio, cliente, vacío o diálogo; controles visibles medidos desde 44 px. |
| Accesibilidad comprobada | Apertura por teclado, foco dentro del diálogo, Escape y retorno de foco; confirmación con título distintivo y foco; formulario sin JS; sin desplazamiento del diálogo con movimiento reducido. Seis pares de contraste de texto/estado medidos, mínimo **5.33:1**. |
| Estado de envío | En Chromium emulado, el primer evento activa **Registrando…** y deshabilita confirmar; el segundo se cancela (comprobación DOM sin POST). El ensayo con una respuesta HTTP retenida por Playwright superó el tiempo límite y no se cuenta como prueba aprobada. La restricción real de referencia se comprobó por separado con HTTP y PostgreSQL. |

Comando de suite: `python -B -m pytest -p no:cacheprovider -q -rs tests/`, con `CAFE_TEST_DATABASE_URL` configurada en `cafe_rewards_test` en `127.0.0.1:5434`. El navegador usó un esquema desechable independiente de esa misma base, con Uvicorn en `127.0.0.1:8018`. No se escribieron datos en `cafe_rewards` ni se usó `DEMO-003`. Se eliminó únicamente el esquema del ensayo visual; no se tocó ningún esquema preexistente.

Hubo dos pasadas visuales. Tras la primera se compactó la identificación, se aumentó la legibilidad de la moneda y se evitó la escala al accionar con teclado. Una revisión independiente señaló el anuncio de la confirmación tras la redirección; se añadió título y foco y se verificó esa corrección en navegador. Esto no equivale a aprobación visual.

## Capturas

Son capturas reales del navegador; no hay datos simulados en el render. Las primeras siete capturas posteriores son de 390 × 844, salvo cuando el contenido requiere desplazamiento.

| Estado | Antes | Después |
|---|---|---|
| Inicio | [Búsqueda anterior](task-008/antes-inicio.png) | [Inicio móvil](task-008/01-inicio-movil.png) |
| Cliente | [Vista anterior](task-008/antes-cliente.png) | [Credencial seleccionada](task-008/03-cliente-seleccionado.png) |
| Compra | — | [Hoja con estimación](task-008/04-formulario-movil.png) · [diálogo de escritorio](task-008/09-dialogo-escritorio.png) |
| Confirmación | — | [Al registrar](task-008/05-confirmacion.png) · [confirmación con foco, consultada de nuevo](task-008/10-confirmacion-accesible.png) |
| Duplicado | [409 sin contexto](task-008/antes-duplicado.png) | [409 con cliente, saldo y borrador](task-008/06-duplicado.png) |
| Actividad | — | [Historial con movimientos](task-008/07-historial.png) · [cliente sin compras](task-008/02-cliente-sin-compras.png) |
| Escritorio | — | [1440 × 900](task-008/08-escritorio.png) |

Las [evidencias históricas de TASK-006](VALIDATION_REPORT.md) no se modificaron.

## Archivos y límites

- `principal.py`: adaptador HTTP, contexto de errores y confirmación. `fidelizacion.py` y `sql/` permanecen intactos.
- `plantillas/base.html`, `plantillas/inicio.html` y `plantillas/componentes/` (buscador, formulario, historial e iconos): estructura, estados y marcado.
- `estilos/entrada.css` y `estaticos/interacciones.js`: tokens, layout, diálogo, estimación, prevención de reenvío y foco. `estaticos/inicio.css` se genera localmente con Tailwind; no se versiona.
- `tests/test_persistencia.py`: dos regresiones nuevas. `AGENTS.md`, `README.md`, backlog, registro de cambios, informe final y guía de exposición: solo actualizaciones de alcance, uso y referencias.

No se verificó un móvil físico, teclado virtual real ni lector de pantalla; tampoco una pérdida de conexión durante una escritura. No se declara conformidad de accesibilidad, aprobación académica ni preparación para producción. Si quedó abierto un Uvicorn iniciado antes del cambio, detén esa ejecución y vuelve a arrancarlo con el [README](../../README.md#3-arranca-fastapi-y-abre-la-aplicación) para cargar las rutas y plantillas juntas.
