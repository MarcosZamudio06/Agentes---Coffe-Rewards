# Canje autónomo — informe de ejecución

| Dato | Resultado |
|---|---|
| Tarea | `CAFE-REWARDS-REDEMPTION-SIMPLIFICATION-001` |
| Control de cambios | [CR-001](../management/CR-001.md), 7 de diciembre de 2026; autorizado por el responsable del proyecto |
| Estado | **IN_REVIEW**: implementación y verificación local completas; revisión del arquitecto, aceptación del cliente real y dictamen docente no registrados |
| Línea base | `896d7b3`, árbol limpio en el preflight; conserva la [remediación académica anterior](ACADEMIC_REMEDIATION.md) |
| Demostración | **No modificada**. Se consultó en modo solo lectura; no se aplicó la migración 003 |

## Resumen del cambio

**Antes (RF-011 anterior):** el cliente pedía la recompensa → el sistema guardaba una solicitud pendiente → el empleado autorizaba → se debitaban los puntos y aparecía el QR. La [especificación anterior](../management/CR-001.md#antecedente-rf-011-en-la-línea-base-896d7b3) conserva el CA4 original y su evidencia.

**Ahora ([RF-011](../requirements/FUNCTIONAL_REQUIREMENTS.md#rf-011--canje-autónomo-de-recompensas)):** el cliente confirma en su sesión, el sistema descuenta los puntos y muestra el QR en un modal. No se habilitan solicitudes nuevas ni un puesto aprobador. RN-003 y CU-005 describen este mismo recorrido; RF-006 conserva la atestación de pago externo a cargo del empleado.

![Flujo BPMN del canje autónomo](../modeling/bpmn/BPMN-002.svg)

[Fuente BPMN editable](../modeling/bpmn/BPMN-002.bpmn) · [Secuencia técnica](../modeling/secuencia-canje.svg) · [Trazabilidad RF–CU](../requirements/TRACEABILITY_MATRIX.md)

El controlador valida sesión y CSRF y aplica POST → 303 → GET. El servicio serializa por referencia de operación y cliente, consulta el costo de PostgreSQL y registra el canje y el débito en una transacción. Una repetición de la misma operación devuelve el comprobante anterior; una operación distinta vuelve a validar el saldo. El GET no escribe. Si falla la imagen, se conserva el canje y es posible volver a cargar el QR desde el historial. El QR solo contiene una referencia opaca, no otorga permisos ni controla la entrega física.

## PostgreSQL

- **Demo `cafe_rewards` en `127.0.0.1:5434` (PostgreSQL 17.12):** no hay tabla `solicitudes_canjes` ni campos de atestación de 003. Antes y después se observó **un canje histórico**, con **un débito de 100 puntos**. No se aplicó DDL, no se resembró ni se cambiaron saldos. No se usaron los puertos 5432 ni 5433.
- **Pruebas `cafe_rewards_test`:** se reutilizó la [003 original](../../sql/003_remediacion_academica.sql) sin editarla. Se comprobó que aplicarla dos veces conserva el historial y que una solicitud heredada pendiente no descuenta ni genera comprobante. Una solicitud histórica con un canje persistido permite recuperar el QR original; no vuelve a la cola de aprobación. La tabla anterior queda por compatibilidad, sin nuevos registros en runtime.
- **Sin migración nueva:** 002 ya contiene canje, costo aplicado, operación y asociación única al movimiento; 003 mantiene la atestación de RF-006 y la compatibilidad histórica. No se requiere 004.

## Verificación

| Ejecución | Resultado |
|---|---|
| Regresión previa sobre la línea base | 54 aprobadas. |
| Rojo de CR-001 | Una confirmación de cliente devolvía 303, pero el canje de 50 y su débito aún no existían porque el backend dejaba la solicitud pendiente. |
| Pytest unitario, integración con PostgreSQL real y validación documental | **54 aprobadas, 0 omitidas, 2.31 s**. Un aviso de deprecación de Starlette/AnyIO ya observado en la línea base. |
| Chromium, aplicación y PostgreSQL reales en loopback | **230 → 180** al canjear un Espresso de 50, con el empleado deshabilitado. Historial y reapertura sin cargo; otro perfil recibe 404. Consulta independiente del esquema: un canje, un movimiento de canje, cero solicitudes. |
| Comprobante | Un decodificador independiente leyó el mismo QR en las capturas móvil y escritorio; la referencia coincide con el canje. No se añadió un escáner a la aplicación. |

Casos actuales: [CP-041–046](QUALITY_PLAN.md#cr-001-canje-autónomo-de-recompensas). Suite reproducible:

```sh
# Configura CAFE_TEST_DATABASE_URL para cafe_rewards_test en 127.0.0.1:5434.
python -B -m pytest -p no:cacheprovider -q -rs tests/
```

### Matriz de aceptación

| ID | Estado | Evidencia |
|---|---|---|
| AC-001 | Verificado | CR-001 registra autorización del responsable, sin atribuir aprobación externa. |
| AC-002 | Verificado | RF-011 vigente y sus 11 criterios; CA4 anterior reproducido en CR-001. |
| AC-003 | Verificado | CP-041 y Chromium: confirmación desde la sesión del cliente. |
| AC-004 | Verificado | CP-041 y CP-046: funciona sin operador; antigua ruta de aprobación devuelve 404. |
| AC-005 | Verificado | CP-041 y CP-042: 230 → 180, costo real y movimiento −50. |
| AC-006 | Verificado | CP-041 y CP-045: QR poscommit; recuperación ante fallo del generador. |
| AC-007 | Verificado | CP-045 y Chromium: historial del titular con reapertura del mismo comprobante. |
| AC-008 | Verificado | CP-042/043: rechazo por saldo insuficiente, inactividad, precio obsoleto, falta de sesión, CSRF inválido o cuenta ajena. |
| AC-009 | Verificado | CP-043/044: reenvío secuencial y simultáneo no añade débitos; UUID distintos válidos sí distinguen canjes. |
| AC-010 | Verificado | CP-044: dos operaciones concurrentes de 150 sobre 230 dejan un único débito y 80 puntos. |
| AC-011 | Verificado | CP-044: fallo forzado del movimiento deja el saldo original y ninguna fila parcial. |
| AC-012 | Verificado en local | CP-046, 003 aplicada dos veces en prueba y demo consultada en solo lectura. |
| AC-013 | Verificado | CP-031/032 y regresión del aviso: la compra sigue requiriendo atestación interna; consultar no simula éxito. |
| AC-014 | Verificado en repositorio | BPMN-002, secuencia, proceso, dominio y UML actualizados; BPMN-001 de la compra conservado. |
| AC-015 | Verificado | Pruebas documentales: Tabla 16, Tabla 17, matriz y fichas coinciden en las relaciones RF–CU. |
| AC-016 | Verificado | Plan con CP-041–046 y separación de la evidencia histórica. |
| AC-017 | Verificado | 54 pruebas locales y recorrido real de Chromium. No se ejecutó CI remota. |
| AC-018 | Verificado en repositorio | Controladores sin SQL; servicio decide y coordina; persistencia parametrizada. |
| AC-019 | Preservado; revisión externa pendiente | Continúan los [entregables inventariados](../project/ACADEMIC_DELIVERABLES.md), tres actores y once clases conceptuales. Sin dictamen ni cotejo con rúbrica oficial. |
| AC-020 | Verificado | El [informe final](../academic/FINAL_REPORT.md) justifica el cambio y la [guía](../academic/PRESENTATION_GUIDE.md) refleja el nuevo guion. |

## Evidencias

Capturas de Chromium sobre datos ficticios del esquema aislado, no maquetas:

1. [Confirmación · 390 × 844](redemption-simplification/cr001-01-confirmacion-390.png)
2. [Modal con QR · 390 × 844](redemption-simplification/cr001-02-comprobante-390.png)
3. [Historial · 390 × 844](redemption-simplification/cr001-03-historial-390.png)
4. [Modal con QR · 1280 × 900](redemption-simplification/cr001-04-comprobante-1280.png)

Se reutilizó el modal nativo y el estilo mobile-first: una acción primaria, QR de alto contraste, fecha y saldo como datos secundarios, estado de procesamiento existente y movimiento reducido cuando el sistema lo solicita. No se probaron hardware móvil físico, entregas, certificación de accesibilidad ni producción.

## Archivos y componentes

| Área | Cambios |
|---|---|
| Back-end | `sitio_cliente.py`, `recompensas.py`, `persistencia.py`: confirmación directa y lectura del recibo del titular. |
| Empleado | `sitio_empleado.py`, `plantillas/empleado/operaciones.html`, `plantillas/inicio.html`: retirados `GET /empleado/canjes` y `POST /empleado/canjes/{operacion}/confirmar`, la cola, el botón de aprobación y sus escrituras; se mantiene `POST /empleado/referencias/confirmar-pago` con vista `GET /empleado/pagos`. |
| Cliente | `plantillas/cliente/recompensas.html`: confirmación, saldo, fecha, historial, QR recuperable. No se añadió JavaScript ni CSS. |
| Pruebas | `tests/test_canjes.py`, `tests/test_trazabilidad.py`: comportamientos vigentes, regresión de RF-006 y estructura BPMN. |
| Expediente | `AGENTS.md`, `README.md`; `docs/management/` (CR-001, backlog, cambios); `docs/requirements/` (SRS, RF, RN, matriz y fichas); alcance e inventario en `docs/project/`; arquitectura, modelos, plan de calidad, informe y guía de exposición. |
| Conservado | SQL existente, acta de remediación, cronograma, estimaciones y comparación metodológica. No se modificó el índice Git ni se hicieron commits o push. |

## Aplicación autorizada de la migración y arranque

1. **Solo previa autorización para cambiar la demo.** Para una base local que ya tiene 001 y 002, confirma host, puerto y nombre de base según el [README](../../README.md#1-comprueba-postgresql-y-configura-la-conexión). Aplica solo 003, en transacción; no es necesario resembrar. Para una instalación nueva, sigue el orden completo del README.

   ```sh
   pg=/opt/homebrew/opt/postgresql@17/bin
   PGOPTIONS='-c search_path=public' "$pg/psql" "$CAFE_DATABASE_URL" -X -w \
     -v ON_ERROR_STOP=1 --single-transaction -f sql/003_remediacion_academica.sql
   ```

2. Con el entorno virtual activado, instala las dependencias y [compila Tailwind localmente](../../README.md#2-instala-las-dependencias-y-compila-tailwind). Arranca `python -B -m uvicorn principal:aplicacion --host 127.0.0.1 --port 8000`.
3. Ingresa como `marina@example.com`, abre **Recompensas**, elige Espresso y confirma. La sesión del empleado solo es necesaria para la parte de compras. Si el perfil no está recién sembrado, usa su saldo real; no reinicies ni borres datos para reproducir una cifra.
