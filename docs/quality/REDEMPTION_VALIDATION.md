# CR-002 — Informe de validación y entrega única de recompensas

| Dato | Registro |
|---|---|
| Tarea | `CAFE-REWARDS-REDEMPTION-VALIDATION-001` |
| Solicitud | [CR-002](../management/CR-002.md), registrada el 09/12/2026 por encargo del responsable del proyecto académico |
| Rama y SHA de partida | `main`, `0a972d95703075bbefe834c17b4d1010ee6e5fcc` |
| Estado inicial del árbol | Árbol limpio en la primera inspección; apareció luego un cambio externo en `.gitignore` antes de las ediciones del producto. Se conservó sin modificarlo. |
| Estado final | **IN_REVIEW**: 35 criterios técnicos en PASS. Lista para revisión arquitectónica local; aún no aprobada. |
| Base demo | `cafe_rewards` no modificada. DDL y pruebas únicamente en esquemas desechables de `cafe_rewards_test`, loopback :5434. |

## Resumen ejecutivo

El canje sigue siendo una operación autónoma del cliente con un solo débito. Un empleado autenticado puede consultar su comprobante y registrar la entrega una vez; el cliente puede ver ese estado y conservar el QR. La entrega no cambia saldo, costo ni compras. El empleado no puede convertir un comprobante histórico en una entrega nueva.

## Flujo funcional y diseño

1. El cliente selecciona y confirma un Espresso de 50 puntos. El servidor valida la elegibilidad, confirma canje y débito juntos y emite un QR `CAFE-CANJE:<UUID>` con referencia copiable.
2. Con sesión de empleado, abrir **Recompensas**, introducir esa referencia como texto y verificar sin actualizar el canje. El resultado usa datos persistidos. El QR no autentica ni concede permisos.
3. Solo un canje pendiente puede transicionar: PostgreSQL condiciona el `UPDATE` al estado pendiente y devuelve la fila registrada. El operador se obtiene de la sesión y la fecha de PostgreSQL.
4. Tras el commit el empleado recibe un 303 y el GET relee el canje. Se muestra el mensaje de nueva entrega solo con un aviso de un uso unido a sesión y referencia y estado persistido coherente. Un intento repetido o perdedor no se anuncia como una entrega nueva.
5. El titular recarga historial o comprobante: muestra el estado entregado y la fecha. El QR queda disponible sin permitir otra entrega.

| Área | Cambios |
|---|---|
| `sitio_empleado.py`, `sitio_cliente.py`, `sesion_demo.py` | Formularios, autorización, CSRF, aviso de un uso y estado de comprobante del titular. El empleado conserva compras y pagos. |
| `recompensas.py`, `persistencia.py` | Validación de referencia, consulta sin escritura, transición única, error de ambigüedad y transacción. SQL parametrizado. |
| `sql/004_entrega_canjes.sql` | Unicidad global de `operacion`, estados, fecha y operador coherentes. |
| `plantillas/empleado/{canjes,navegacion,operaciones}.html`, `plantillas/cliente/recompensas.html`, `plantillas/componentes/entrega.html`, `plantillas/inicio.html` | Módulo de mostrador, navegación compartida, estado de entrega y comprobante del cliente. |
| `estilos/entrada.css`, `estaticos/interacciones.js` | Ajuste responsive y copia de referencia con alternativa manual. No escáner integrado. |
| `tests/test_canjes.py`, `tests/test_persistencia.py`, `tests/test_trazabilidad.py` | Casos CP-047–066, fixture migrado, verificación de tablas y modelos. |
| `AGENTS.md`, `README.md`, `docs/` | Nuevo alcance, instalación, CR, planificación, requisitos, modelos, informe y evidencia. |

### PostgreSQL

- Ejecutar 004 completa en **una transacción**. Primero bloquea la tabla para comprobar UUID duplicados antes de instalar la restricción única global; al hallar referencias ambiguas aborta, no elige filas ni actualiza saldos.
- Las filas existentes quedan `HISTORICO_SIN_VERIFICAR` con metadatos nulos. Las nuevas parten como `PENDIENTE`. `ENTREGADO` requiere fecha e identificador de empleado; ningún otro estado permite esos metadatos, y PostgreSQL rechaza estados fuera del catálogo.
- Aplicar 004 dos veces preserva la clasificación histórica, los movimientos y las entregas ya persistidas. No se cambia 001–003 ni se resembró la demo.

## Verificación

| Corte | Resultado |
|---|---|
| Línea base de Pytest, con PostgreSQL real | **56 aprobadas, 0 fallidas, 0 omitidas, 2,46 s**; un aviso de deprecación preexistente de Starlette/AnyIO. |
| RED focalizado · CP-048 | El módulo no existía: HTTP 404 al consultar el comprobante con empleado. |
| Suite funcional tras implementar, antes de actualizar el expediente | **77 aprobadas, 0 fallidas, 0 omitidas, 3,75 s**. 21 instancias nuevas para CP-047–066; CP-065 tiene dos variantes. |
| Comprobación estructural de trazabilidad tras actualizar el expediente | **3 PASS**: pruebas de relaciones, BPMN/modelos y casos numerados, ejecutadas directamente con Python. |
| Suite final candidata | **78 aprobadas, 0 fallidas, 0 omitidas, 4,34 s** con PostgreSQL real. Un aviso de deprecación heredado. [Salida de Pytest](redemption-validation/pytest-final.txt). |
| Integración de entrega concurrente · CP-054 | Dos conexiones PostgreSQL reales con backend PID distinto y barrera de sincronización; 303 y aviso solo para el ganador, 409 para el otro. Una fila entregada; saldo, compras y movimientos iguales a antes de la entrega. |
| Error, repetición y migración · CP-053, CP-061, CP-063–065 | Reenvío no cambia metadatos; el fallo entre UPDATE y commit revierte sin éxito falso; la migración se aplica dos veces y rechaza ambigüedad. |
| Regresiones | Acceso de cliente/empleado, compras, atestación de pagos externos, saldo e historial, aislamiento de perfiles, débito único, saldo insuficiente, idempotencia, recuperación QR y migraciones 001–003. |
| Navegador · Chromium 156.0.8078.48 | Dos sesiones aisladas; Entrada de cliente → Espresso → referencia copiada → empleado verifica → confirma entrega → cliente recarga historial → reutilización e inválido rechazados. Sin desborde horizontal en 320, 390, 768 y 1280 px. |

**Lectura independiente de PostgreSQL tras el recorrido:** saldo inicial 230; luego **180** tras canjear y **180** tras entregar. Una fila de canje de 50 con estado `ENTREGADO`, fecha no nula y actor ficticio `EMPLEADO-BROWSER` persistidos. Un débito y una entrega. El navegador empleó copia y pegado; no verificación con cámara ni lector físico.

## Evidencias de navegador

- Cliente: [catálogo 390 px](redemption-validation/01-catalogo-390.png), [confirmación](redemption-validation/02-confirmar-canje.png), [QR pendiente](redemption-validation/03-comprobante-pendiente.png), [historial entregado](redemption-validation/07-historial-entregado.png).
- Empleado: [módulo 1280 px](redemption-validation/04-modulo-1280.png), [verificación](redemption-validation/05-validacion.png), [entrega registrada](redemption-validation/06-entrega-registrada.png), [reutilización bloqueada](redemption-validation/08-reutilizacion-rechazada.png), [código inválido](redemption-validation/09-qr-invalido.png).
- Anchos complementarios: [cliente 320](redemption-validation/responsive-cliente-320.png), [empleado 320](redemption-validation/responsive-mostrador-320.png), [cliente 768](redemption-validation/responsive-cliente-768.png), [empleado 768](redemption-validation/responsive-mostrador-768.png).

Registro textual: [recorrido y consulta PostgreSQL](redemption-validation/verificacion.txt).

## Matriz de aceptación

| ID | Estado | Evidencia |
|---|---|---|
| AC-001 | PASS | [CR-002](../management/CR-002.md). |
| AC-002 | PASS | CP-047 y CP-066; 230 → 180 sin aprobación. |
| AC-003 | PASS | CP-048; módulo y navegación en Chromium. |
| AC-004 | PASS | CP-048; copia y verificación tal como se emitió el QR. |
| AC-005 | PASS | CP-049; 422 y mensaje de formato. |
| AC-006 | PASS | CP-050; 404 sin canje. |
| AC-007 | PASS | CP-048; nombre, imagen y registro asociado en mostrador. |
| AC-008 | PASS | CP-048/060; costo histórico incluso tras editar o desactivar catálogo. |
| AC-009 | PASS | CP-048/058; consulta y reapertura sin cambios. |
| AC-010 | PASS | CP-051/053/054; transición única, incluso por carrera. |
| AC-011 | PASS | CP-051; fecha persistida y mostrada. |
| AC-012 | PASS | CP-051; valor de sesión, no del formulario. |
| AC-013 | PASS | CP-052/053; sin acción ni otro registro. |
| AC-014 | PASS | CP-059; 180 tras entrega. |
| AC-015 | PASS | CP-059; mismo libro de puntos. |
| AC-016 | PASS | CP-054; dos conexiones reales, un ganador. |
| AC-017 | PASS | CP-062; recarga del historial y QR. |
| AC-018 | PASS | CP-055/056; aislamiento de sesión, acceso anónimo negado. |
| AC-019 | PASS | CP-057; rechazo aun con sesión válida. |
| AC-020 | PASS | CP-063; datos íntegros al repetir 004. |
| AC-021 | PASS | CP-063/064; sin fecha ni actor históricos inferidos. |
| AC-022 | PASS | Chromium, anchos 320/390/768/1280. |
| AC-023 | PASS | Suite final: 78 aprobadas. |
| AC-024 | PASS | 21 instancias para [CP-047–066](QUALITY_PLAN.md#cr-002-validación-y-entrega-única). |
| AC-025 | PASS | Chromium y lectura independiente de PostgreSQL. |
| AC-026 | PASS | [RF-016](../requirements/FUNCTIONAL_REQUIREMENTS.md#rf-016--validación-y-entrega-de-recompensas) y RN-006. |
| AC-027 | PASS | [CU-009](../requirements/use-cases/README.md#cu-009--validar-y-entregar-recompensa). |
| AC-028 | PASS | Proyecciones de las Tablas 16/17 y fichas comprobadas por test. |
| AC-029 | PASS | BPMN editable y referencias verificadas; siete SVG renderizados en Chromium, sin texto recortado tras la corrección visual. |
| AC-030 | PASS | Informe, guía de exposición e inventario actualizados; aprobación externa no registrada. |
| AC-031 | PASS | Controladores sin SQL, servicio de reglas y SQL parametrizado. |
| AC-032 | PASS | Sin nuevas dependencias ni capas; formularios y mismo QR. |
| AC-033 | PASS | Ejecuciones restringidas a esquemas en `cafe_rewards_test`. |
| AC-034 | PASS | Límites reales en [alcance](../project/MVP_SCOPE.md) y este informe. |
| AC-035 | PASS | [Guion reproducible](../academic/PRESENTATION_GUIDE.md) y recorrido completo ensayado. |

## Expediente y límites

[Informe final](../academic/FINAL_REPORT.md), [modelos editables](../modeling/README.md), [trazabilidad](../requirements/TRACEABILITY_MATRIX.md) y [plan de calidad](QUALITY_PLAN.md) reflejan CR-002. Las correspondencias de [ISO](../standards/ISO_STANDARDS.md) y [MoProSoft](../standards/MATURITY_MODELS.md) son ilustrativas de prácticas parciales. No se modificó CR-001 como antecedente.

No hay prevención integral de fraude, identidad del portador, autenticación productiva, conciliación histórica, cámara, escáner integrado, inventario, POS, cobro, administración avanzada, reembolsos, vencimientos ni despliegue comercial. Una confirmación en pantalla registra una acción del empleado; no comprueba que el cliente haya recibido el producto físico. No se verificó lector de hardware, móvil físico, navegadores adicionales ni CI remoto.

## Reproducción

1. Sigue [Arranque local](../../README.md#arranque-local) para configurar PostgreSQL y Python. Verifica base/host/puerto; la suite solo usa `CAFE_TEST_DATABASE_URL` y administra sus propios esquemas.
2. Solo sobre una demo autorizada, aplica las [migraciones necesarias](../../README.md#aplica-la-ampliación-de-datos), incluida 004 con `--single-transaction`. No vuelvas a sembrar datos para igualar el saldo del ejemplo.
3. [Compila Tailwind localmente](../../README.md#2-instala-las-dependencias-y-compila-tailwind), habilita la sesión del empleado siguiendo el README sin poner su clave en Git y ejecuta:

   ```sh
   python -B -m uvicorn principal:aplicacion --host 127.0.0.1 --port 8000
   ```

4. En `http://127.0.0.1:8000/`, entra como `marina@example.com` y canjea un Espresso. En otro perfil de navegador, accede a `/empleado/acceso`; abre `/empleado/canjes`, verifica la referencia y confirma la entrega. Recarga el historial del cliente y verifica de nuevo el mismo código en mostrador.
5. Ejecuta la suite desde el entorno virtual, con la conexión de pruebas configurada:

   ```sh
   python -B -m pytest -p no:cacheprovider -q -rs tests/
   ```

**Custodia Git:** sin staging, commits ni push. El cambio externo en `.gitignore` puede ocultar los nuevos archivos bajo `docs/` en la salida estándar de Git; no implica su ausencia del árbol de trabajo. No hay aprobación arquitectónica, docente, de la cafetería ni certificación normativa.

**Revisión nativa:** no se inició ni se emitió recibo. El pronóstico parcial reportó la recolección de la selección de archivos no seguidos (`intended_untracked_selection_required`); la selección ofrecida incluía los cuatro archivos nuevos de producto, no los documentos y capturas ignorados, y la proyección incluía el cambio externo de `.gitignore`. No se presentó un subconjunto como candidato completo. La revisión del arquitecto permanece pendiente.
