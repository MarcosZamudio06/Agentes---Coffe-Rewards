# CR-003 — Verificación de lectura QR con cámara

| Dato | Resultado |
|---|---|
| Trabajo | `CAFE-REWARDS-QR-CAMERA-SCANNER-001` |
| Estado | **IN_REVIEW** — criterios locales satisfechos con el alcance descrito; sin revisión arquitectónica formal ni aceptación docente |
| SHA inicial | `0d19730f086bf1b9fe0ac14fe5839c0b5ebb9791` |
| Entorno verificado | Google Chrome (motor Chromium) **158.0.8127.108**, Playwright **1.65.3**, macOS **27.0.1 ARM64**, Python **3.14.6**, Node.js **24.14.1** |
| Cámara probada | Dispositivo de captura **simulado** de Chromium con fuente Y4M; no se utilizó una cámara física. Las pruebas de rechazo/capacidad simulan las respuestas de la API por separado. |
| Datos | Perfiles ficticios, dos sesiones de navegador, FastAPI en loopback y esquemas desechables de `cafe_rewards_test` en 127.0.0.1:5434 |

## Resultado del recorrido

El cliente canjeó **Espresso** por **50 puntos**. El saldo pasó de **230 a 180**. El empleado escaneó el video generado con la referencia de ese mismo canje, comprobada en PostgreSQL. Chromium entregó fotogramas al navegador y **jsQR decodificó localmente** el QR; la pista se detuvo antes de consultar al servidor. La consulta mostró el resultado sin modificar el canje. Solo el botón **Confirmar entrega** escribió en PostgreSQL; el saldo siguió en **180** y el historial del cliente mostró **Entregado**. El segundo escaneo del mismo QR no ofreció confirmar la entrega. Resultado final: **1 canje, 1 débito de −50 y 1 entrega**.

## Implementación y archivos

- `plantillas/empleado/canjes.html`, `estilos/entrada.css`: escáner en línea, estado accesible, selectores de cámara, acción para volver a escanear y método manual.
- `estaticos/escaner-qr.js`, `estaticos/vendor/jsQR.js`, `estaticos/vendor/jsQR.LICENSE`, `package.json`, `package-lock.json`: **jsQR 1.4.0**, Apache-2.0, único paquete de ejecución nuevo. Frente a html5-qrcode 2.3.9, se eligió decodificación QR sin interfaz genérica ni otros formatos y control directo del stream mediante MediaDevices. La distribución local pesa 256 885 bytes; no se requiere CDN, carga de imágenes, micrófono ni `BarcodeDetector`. La versión está fijada, no se presupone mantenimiento activo.
- `tests/escaner-qr.test.cjs`, `tests/test_escaner_navegador.py` y `tests/test_trazabilidad.py`: lógica, recorrido en navegador y relaciones documentales. Playwright es opcional y solo de prueba.
- `README.md`, `AGENTS.md`, `.gitignore` y `docs/`: arranque, límites, [CR-003](../management/CR-003.md), RF-016, CU-009, trazabilidad, SRS, RNF, backlog, riesgo, plan de proyecto y calidad, informe y guía académica; BPMN-002, secuencia de entrega y TO-BE. Las Tablas 16 y 17 conservan las mismas relaciones.
- El flujo de cliente, formato QR, rutas de CR-002, sesión, CSRF, confirmación explícita y atomicidad permanecen sin cambios. No hay migración nueva ni cambios a la base demo.

**Recuperación histórica:** el SHA inicial no rastreaba [CR-002](../management/CR-002.md), su [informe](REDEMPTION_VALIDATION.md), su carpeta de [evidencias](redemption-validation/) ni [la secuencia de entrega](../modeling/secuencia-entrega.svg). Los entregables locales sí existían y se habilitaron para Git por excepciones acotadas. El informe anterior y sus evidencias se conservan sin reescritura; únicamente se actualizó el modelo de secuencia para el TO-BE de CR-003. No se realizó staging, commit ni push.

## Verificación

| Modalidad | Ejecución | Resultado |
|---|---|---|
| Regresión antes de cambios | Pytest con PostgreSQL de pruebas | 79 aprobadas |
| Lógica JavaScript | `npm run prueba:qr` | 5 aprobadas: gesto explícito, formato, envío único por cámara/formulario, cierre, permiso tardío, cambio de cámara y errores |
| Browser con Y4M | Chrome + Playwright + FastAPI + PostgreSQL | Lectura real del video simulado, verificación/entrega HTTP, teclado, Escape, cancelación, navegación, cierre de sesión y reapertura |
| Browser con API simulada | Playwright, sin cámara física | Denegación, ausencia, incompatibilidad, contexto inseguro y cámara ocupada; el método manual se comprobó con un POST real |
| Suite integrada final | Pytest con `CAFE_TEST_BROWSER=1` y PostgreSQL aislado | **89 aprobadas**, 0 fallidas, 0 omitidas; 1 aviso heredado de Starlette/AnyIO |
| HTTPS | Ensayo de arranque Uvicorn en loopback, certificado temporal mkcert, CA explícita en curl | HTTP 200 sobre TLS; sin instalar la CA ni probar un teléfono |
| Hardware / otros navegadores | Cámara frontal, trasera o USB físicas; Safari, Firefox, teléfonos por HTTPS | **No ejecutado**; no se afirma compatibilidad comprobada |

RED inicial: el GET autenticado devolvió 200 pero no ofrecía el control de escaneo. RED de corrección: el arnés aceptó dos envíos cuando se mezcló el QR con un segundo envío manual; el bloqueo compartido dejó una sola consulta. El backend heredado cubre comprobante histórico, fallo controlado de verificación y concurrencia de entrega.

## Evidencias

[Bitácora de ejecución de navegador](qr-camera-scanner/ejecucion-navegador.txt).

- Inicio: [390 px](qr-camera-scanner/01-modulo-movil-390.png) · [1280 px](qr-camera-scanner/12-modulo-escritorio-1280.png).
- Captura: [QR del cliente](qr-camera-scanner/02-cliente-qr-movil.png) · [escáner activo con video simulado](qr-camera-scanner/03-escaner-activo-video-simulado.png) · [recompensa identificada tras decodificar](qr-camera-scanner/04-qr-decodificado-recompensa-pendiente.png).
- Entrega: [confirmación](qr-camera-scanner/05-entrega-confirmada.png) · [historial actualizado](qr-camera-scanner/06-historial-cliente-entregado.png) · [reutilización rechazada](qr-camera-scanner/07-reutilizacion-rechazada.png).
- Recuperación: [QR ajeno](qr-camera-scanner/08-qr-ajeno-sin-navegacion.png) · [referencia inexistente](qr-camera-scanner/09-comprobante-inexistente.png) · [permiso denegado simulado](qr-camera-scanner/13-permiso-denegado-simulado.png) · [método manual con POST real](qr-camera-scanner/14-metodo-manual-post-real.png).
- Responsive: [escáner a 320 px](qr-camera-scanner/10-escaner-ancho-320.png) · [escáner a 1280 px](qr-camera-scanner/11-escaner-ancho-1280.png); comprobación automatizada sin desplazamiento horizontal a **320, 390, 768 y 1280 px**.

## Matriz de aceptación

| ID | Estado | Evidencia y alcance |
|---|---|---|
| AC-001 | PASS | CR-003 registra solicitante, alcance, riesgos y estado. |
| AC-002 | PASS | CP-067: control visible en Chrome y plantilla autenticada. |
| AC-003 | PASS | CP-068: cero peticiones al cargar; una por gesto, sin audio. |
| AC-004 | PASS | CP-068: video visible, pista activa y dimensiones válidas en Chrome con dispositivo Y4M simulado; hardware pendiente. |
| AC-005 | PASS | CP-069: decodificador local obtuvo la referencia persistida desde el video. |
| AC-006 | PASS | CP-069/070/078: POST de consulta existente con referencia y CSRF; un envío por lectura. |
| AC-007 | PASS | CP-071/085: QR ajeno/URL no navega ni consulta ni entrega. |
| AC-008 | PASS | CP-072: referencia válida inexistente recibe HTTP 404 y aviso. |
| AC-009 | PASS | CP-070/079: estado queda pendiente tras consulta; confirmación separada. |
| AC-010 | PASS | CP-073: segundo escaneo sin acción de entrega ni escrituras. |
| AC-011 | PASS | CP-080: 180 puntos antes y después de entregar; un débito. |
| AC-012 | PASS | CP-067/074/082: método manual accesible; POST real después de una denegación simulada. |
| AC-013 | PASS | CP-077: Escape/cancelación liberan pista; también se prueba el permiso tardío en Node. |
| AC-014 | PASS | CP-069/078: pista detenida antes del POST y sin envío repetido. |
| AC-015 | PASS | CP-074/075: respuestas de API simuladas, más caso de cámara ocupada; avisos y retorno manual visibles. |
| AC-016 | PASS | CP-076: `isSecureContext=false` simulado e inspección de cero peticiones de cámara; no equivale a prueba HTTP por LAN. |
| AC-017 | PASS | Chromium a 320/390/768/1280 px; sin overflow horizontal. |
| AC-018 | PASS | Recurso versionado coincide con npm; todas las peticiones de la página de empleado permanecieron en loopback. |
| AC-019 | PASS | CP-083/084: sesión cliente y CSRF incorrecto reciben 403 en ambas rutas; PostgreSQL no cambia. |
| AC-020 | PASS | 79 pruebas base; suite integrada de 89 al finalizar. |
| AC-021 | PASS | 5 instancias Node y 9 pruebas de módulo/navegador (incluidas en Pytest); [CP-067–086](QUALITY_PLAN.md#cr-003-lectura-de-comprobantes-con-cámara). |
| AC-022 | PASS | Requisitos, modelos, documentación académica y equivalencia de trazas comprobados. |
| AC-023 | PASS | Capturas reales de Chrome de ambas modalidades; no son fotografías ni prueba física. |
| AC-024 | PASS | Cliente canjeó autónomamente y conservó QR, historial y saldo esperado. |
| AC-025 | PASS | Sin cambios a SQL/migraciones; solo esquemas desechables en la prueba. |
| AC-026 | PASS | [Instrucciones para computadora y teléfono](../../README.md#probar-la-cámara); TLS solo se comprobó en loopback. |
| AC-027 | PASS | Documentación, evidencias, licencia y recursos disponibles para Git sin forzar staging. |
| AC-028 | PASS | Se distinguen hardware, sistemas, simulaciones y contextos realmente comprobados. |

## Repetición y pendientes

Sigue el [arranque local](../../README.md#arranque-local), [la prueba de cámara](../../README.md#probar-la-cámara) y [los comandos de regresión](../../README.md#pruebas). El navegador puede dejar pendiente una solicitud nativa no contestada: Cancelar devuelve el flujo al método manual y una pista tardía se detiene sin reabrir la vista; el botón de reabrir se habilita al resolverse esa solicitud para evitar permisos o streams simultáneos.

Los riesgos residuales son calidad de lectura bajo luz/reflejos reales, permisos y selección de cámaras por navegador y dispositivo, confianza HTTPS local en móviles, historial de mantenimiento de jsQR y uso de una copia del QR antes del primer uso. Pendientes: ensayo físico y revisión arquitectónica. El QR no acredita la identidad de quien lo presenta.
