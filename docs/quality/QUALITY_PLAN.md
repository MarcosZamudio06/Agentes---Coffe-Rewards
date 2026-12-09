# Validación mínima de la demo

Plan mínimo aplicado a la demo. Los resultados finales pertenecen a [TASK-006](VALIDATION_REPORT.md): **18/18 pruebas aprobadas**, cuatro integraciones con PostgreSQL y un recorrido manual en navegador. TASK-007 reutiliza esa evidencia y no lanza nuevas pruebas.

| Comprobación | Evidencia esperada |
|---|---|
| TASK-005: página inicial | Prueba HTTP local: estado 200 y título esperado. |
| CP-019, cálculo | $159 MXN → 15 puntos; $9 MXN → 0; un importe no positivo se rechaza. |
| CP-004, tramo feliz | La compra y su crédito quedan persistidos; el saldo y el historial lo reflejan. |
| CP-005, duplicado | Una misma referencia no origina otra compra ni otro crédito. |

Para pruebas de persistencia, usar PostgreSQL en la misma instalación local, con datos aislados y desechables: un esquema temporal por ejecución o una transacción revertida si todas las escrituras de la prueba comparten esa transacción. No limpiar la base de la demostración; no sustituir PostgreSQL por SQLite para evaluar sus restricciones. Registrar PASS, FAIL o NOT_EXECUTED solo según evidencia.

**Guion manual:** elegir un cliente ficticio, registrar $159 MXN con una referencia nueva, observar 15 puntos adicionales y el registro en el historial, recargar y volver a enviar la referencia; el saldo debe quedar igual. Preparar el cliente y saldo de inicio antes de exponer.

**Límites:** la revisión de escritorio y ventana estrecha no sustituye una evaluación de usuarios, accesibilidad certificada, pruebas de carga o móvil físico. No se ejecutó CI. Los CP de la [línea base histórica](QUALITY_FOUNDATION.md) no son obligaciones activas; sus identificadores no se reutilizan ni se acreditan íntegramente por cubrir un tramo del MVP.

## Remediación académica: casos por criterio

La tabla inicial y el informe TASK-006 son históricos. La remediación se ejecutó contra PostgreSQL de pruebas. CP-033–036 y el tramo de autorización de canje de CP-039/040 quedan como evidencia histórica; no se aplican al requisito actualizado por CR-001. La atestación de RF-006 y la validación documental permanecen vigentes. Usar un esquema nuevo por prueba, perfiles ficticios y una conexión PostgreSQL independiente para comprobar efectos. Los pasos HTTP usan FastAPI TestClient salvo que se indique navegador real. La columna de resultados enlaza el [acta de ejecución](ACADEMIC_REMEDIATION.md); no equivale a aprobar Foundation completa.

| Caso y traza | Precondiciones y entradas | Pasos | Resultado esperado | Evidencia de ejecución |
|---|---|---|---|---|
| CP-031 · RF-006 CA1–CA2; RF-007 CA1–CA2; CU-003 | Marina ficticia (230 puntos de semilla); referencia propia PENDIENTE-MARINA-01, $159, inicialmente sin atestación. | Acreditar como cliente; comprobar estado; un operador autenticado atesta el pago externo; acreditar y repetir; leer compra, evidencia, referencia, movimientos y saldo desde otra conexión. | Antes: 409, no se consume ni se crea compra o crédito. Después: 303, 15 puntos y fecha/actor persistidos; repetir no acredita otra vez. | [RF-006](ACADEMIC_REMEDIATION.md#evidencia-de-ejecución), [test_perfiles.py](../../tests/test_perfiles.py). |
| CP-032 · RF-006 CA1–CA2; RF-007 CA1–CA2; CU-003 | DEMO-001, saldo inicial 0; referencia manual nueva, $159; sesión de operador. | Registrar sin atestación y comprobar efectos; atestar explícitamente y registrar; repetir referencia; inducir incumplimiento de la restricción del movimiento para otra operación. | Sin atestación no se escribe; atestada: 15 puntos, una compra con actor y fecha; duplicado y fallo de movimiento no dejan escritos parciales. | [RF-006](ACADEMIC_REMEDIATION.md#evidencia-de-ejecución), [test_persistencia.py](../../tests/test_persistencia.py). |
| CP-033 · RF-011 CA4; RF-003 CA1–CA2 (tramo); CU-005 | Marina con saldo suficiente; Espresso activo, 50 puntos; dos sesiones de cliente y una sin autenticación. | Solicitar; leer saldo, canjes y movimientos; probar confirmación desde cliente y sin sesión; consultar la referencia desde otro cliente. | PENDIENTE, saldo igual, sin canje/débito ni QR; confirmar sin autorización no cambia datos y el tercero no obtiene el estado. | [RF-011](ACADEMIC_REMEDIATION.md#evidencia-de-ejecución), [test_canjes.py](../../tests/test_canjes.py). |
| CP-034 · RF-011 CA1, CA4; CU-005 | Solicitud de Espresso pendiente, saldo 230; sesión legítima de operador. | Confirmar y reenviar; consultar como cliente titular y leer canje, movimiento y vínculo en la BD. | Débito de 50 una sola vez; saldo 180; referencia confirmada, comprobante QR solo al final y para su titular. | [RF-011](ACADEMIC_REMEDIATION.md#evidencia-de-ejecución), [test_canjes.py](../../tests/test_canjes.py). |
| CP-035 · RF-011 CA2–CA3; CU-005 | Solicitud inicialmente elegible; en escenarios separados, cambia el costo, la recompensa se desactiva o una confirmación anterior reduce el saldo. | Confirmar la solicitud tras cada cambio; verificar filas y saldo. | No se aplica el precio obsoleto ni se produce débito de una recompensa inactiva o sin saldo; la solicitud no se da por confirmada. | [RF-011](ACADEMIC_REMEDIATION.md#evidencia-de-ejecución), [test_canjes.py](../../tests/test_canjes.py). |
| CP-036 · RF-011 CA1, CA3 y RNF-007 (tramo); CU-005 | Dos solicitudes de 150 para 230 puntos; en otro esquema, la BD rechaza la escritura del débito con una restricción controlada. | Confirmar concurrentemente desde conexiones independientes; forzar el error; reconectar y comparar. | Solo una confirmación gasta 150, quedan 80, no hay saldo negativo. En caso de error no hay canje, débito ni solicitud confirmada. | [RF-011](ACADEMIC_REMEDIATION.md#evidencia-de-ejecución), [test_canjes.py](../../tests/test_canjes.py). |
| CP-037 · RNF-007 (preservación); RF-006 y RF-011 | Esquema anterior a 003 con datos históricos ficticios. | Tomar instantánea, aplicar 003 dos veces y contrastar saldos, compras, canjes, referencias y campos nuevos. | Datos, saldo y vínculos históricos intactos, sin inventar atestación ni autorización. | [Migración](ACADEMIC_REMEDIATION.md#evidencia-de-ejecución). |
| CP-038 · OBS-001; 15 RF, 10 RNF, 5 RN, 8 CU | Matriz, dos tablas del informe y las ocho fichas vigentes. | Ejecutar el verificador documental; comparar pares y tipos en ambas direcciones. | Identificadores únicos, referencias existentes y cobertura canónica consistente. | [test_trazabilidad.py](../../tests/test_trazabilidad.py). |
| CP-039 · RF-006 CA1 y RF-011 CA4 (recorrido); RNF-004 (observación) | Aplicación y PostgreSQL de prueba; ventana móvil y escritorio, cliente y empleado en sesiones independientes. | Atestar una referencia, acreditarla, solicitar Espresso, comprobar saldo/estado, confirmar en sesión separada y volver a abrir el comprobante del cliente. | Se completa el recorrido y el saldo solo cambia con la acreditación y confirmación; el resultado es legible sin certificar usabilidad. | Véase el estado real en el [acta](ACADEMIC_REMEDIATION.md). |
| CP-040 · RF-006 CA1 y RF-011 CA1 (confirmación visual) | Operador autenticado; canje inexistente y referencia precargada sin atestación. | Consultar la pantalla de resultados con cada identificador; contrastar con la recarga de una operación real de CP-039. | No se anuncia un éxito sin datos persistidos; una confirmación comprobada sí puede mostrarse. | [Acta](ACADEMIC_REMEDIATION.md#evidencia-de-ejecución), [test_canjes.py](../../tests/test_canjes.py). |

## CR-001: canje autónomo de recompensas

Escenarios actuales en `cafe_rewards_test`; nunca ejecutar escrituras de prueba en la base demo. Los resultados se publican en el [informe de CR-001](REDEMPTION_SIMPLIFICATION.md#verificación).

| Caso | RF-011 CA | Ejecución | Resultado esperado | Prueba o evidencia |
|---|---|---|---|---|
| CP-041 | 1, 2, 4–7 | Elegir Espresso activo de 50 y confirmar como Marina con 230, sin operador habilitado. | HTTP 303; el recibo muestra 180, fecha, referencia y QR. Una fila de canje, un débito −50, ninguna solicitud. | test_canje_autonomo_descuenta_y_entrega_comprobante; Chromium |
| CP-042 | 3, 5, 7, 8 | Intentar un Espresso de 50 con saldo 20; repetir el caso con recompensa inactiva. En otro caso enviar precio alterado. | Rechazo sin débito ni QR; el precio del navegador no prevalece. | test_canje_rechaza_saldo_insuficiente_y_desactivacion; test_precio_cambiado_exige_reconfirmacion_sin_debito |
| CP-043 | 4, 9, 11 | Reenviar un UUID ya confirmado, iniciar otro UUID para la misma recompensa; comprobar anónimo, CSRF ajeno, otro perfil y costo manipulado. | Un débito por operación legítima. No se acepta usar puntos ajenos ni se entrega un comprobante ajeno. | test_canje_intencional_distingue_operaciones_y_repite_solo_una; test_canje_rechaza_anonimo_csrf_y_cliente_ajeno |
| CP-044 | 6, 8, 10 | Provocar un fallo al escribir el movimiento; en otro esquema enviar dos confirmaciones de 150 con conexiones concurrentes, con UUID distintos y con el mismo UUID. | Rollback sin estado parcial; un débito y saldo 80. Con UUID distintos solo se acepta uno; con UUID igual se devuelve el mismo comprobante. | test_fallo_del_debito_revierte_el_canje; test_canjes_concurrentes_no_sobregiran_el_saldo |
| CP-045 | 7, 9, 11 | Fallar el generador tras el commit, abrir el historial, recargar el comprobante y probar desde otro perfil. | Recupera el mismo QR sin otro débito; el perfil ajeno no lo obtiene. | test_get_recupera_qr_tras_fallo_del_generador_sin_otro_debito; test_comprobante_qr_solo_del_canje_confirmado_y_del_perfil |
| CP-046 | 4, 9 | Aplicar 003 dos veces en una base aislada con histórico. Añadir una solicitud previa pendiente y otra confirmada. Intentar usar la ruta de aprobación retirada. | No se altera el historial: pendiente no debita y el canje ya persistido conserva su comprobante; antigua aprobación HTTP 404. RF-006 se verifica aparte. | test_conserva_solicitudes_historicas_y_rechaza_aprobacion_obsoleta; test_migracion_003_preserva_historico_y_es_repetible |

**Regresión RF-006:** CP-031 y CP-032 permanecen vigentes. Repetir el tramo de CP-040 sobre atestación: el aviso de éxito de `/empleado/pagos` solo aparece tras comprobar la referencia en PostgreSQL.

## CR-002: validación y entrega única

Un esquema desechable por caso en `cafe_rewards_test` en loopback. El caso normal parte de un canje de Espresso del cliente ficticio Marina, salvo donde se prueban canje, migraciones o precondiciones. Contrastar efectos con conexiones PostgreSQL independientes y conservar la evidencia de regresión de RF-006, RF-011 y migraciones anteriores. El [informe de CR-002](REDEMPTION_VALIDATION.md#verificación) registra el estado ejecutado y las capturas de Chromium; los resultados de la tabla siguiente son esperados.

| ID | Escenario y traza | Entrada y pasos | Resultado esperado | Prueba en `tests/test_canjes.py` |
|---|---|---|---|---|
| CP-047 | Canje autónomo · RF-011.4–7 | Marina con 230, confirma Espresso de 50 y abre comprobante | 180; 1 canje, 1 débito, QR pendiente | `test_cp_047_canje_publica_qr_y_debita_una_vez` |
| CP-048 | Consulta válida · RF-016.1–6 | Empleado verifica referencia de Espresso | Estado pendiente y datos de costo histórico, sin cambio persistido | `test_cp_048_consulta_empleado_no_registra_entrega` |
| CP-049 | Código incorrecto · RF-016.10 | Empleado consulta un valor mal formado | 422, se permite cambiar la referencia, sin escritura | `test_rechaza_referencias (CP-049)` |
| CP-050 | Código inexistente · RF-016.10 | Consultar UUID válido ausente en PostgreSQL | 404, sin escritura | `test_rechaza_referencias (CP-050)` |
| CP-051 | Entrega · RF-016.7–8 | Confirmar la entrega de canje pendiente | 303 y fecha/empleado persistidos; el aviso no se repite | `test_cp_051_fecha_empleado_y_aviso_unico` |
| CP-052 | Reuso · RF-016.9 | Verificar un comprobante que ya se entregó | Entregado, sin acción nueva | `test_cp_052_qr_usado_sin_accion` |
| CP-053 | Reenvío · RF-016.9 | Repetir el POST de entrega | 409; metadatos originales intactos | `test_cp_053_repite_post_sin_modificar_entrega` |
| CP-054 | Carrera · RF-016.14, RNF-007 | Enviar dos confirmaciones por conexiones independientes | Un éxito y un rechazo; una sola entrega y 180 puntos | `test_cp_054_entrega_concurrente_con_conexiones_independientes` |
| CP-055 | Aislamiento · RF-016.12 | Cliente intenta verificar o entregar por ruta de empleado | Sin acceso ni cambios | `test_cp_055_cliente_no_opera_entregas` |
| CP-056 | Sin sesión · RF-016.12 | Abrir módulo y enviar formularios sin autenticación | No expone el canje ni modifica datos | `test_cp_056_anonimo_no_consulta_ni_entrega` |
| CP-057 | CSRF · RF-003.1 / RF-016.12 | Enviar formulario con token inválido | Rechazo aun con sesión de empleado | `test_cp_057_csrf_invalido` |
| CP-058 | Comprobante propio · RF-016.6,13 | Reabrir el comprobante pendiente desde cliente | No escribe el estado ni el saldo | `test_cp_058_abrir_comprobante_no_escribe` |
| CP-059 | Libro íntegro · RF-016.11 | Comparar compras, canjes, saldo y movimientos antes y después | Solo cambian tres campos de entrega; el libro no cambia | `test_cp_059_entrega_no_recalcula_puntos_ni_reescribe_compras` |
| CP-060 | Producto inactivo · RF-016.4,7 | Desactivar el catálogo para Espresso previamente canjeado | Entrega legítima sigue disponible; costo histórico de 50 | `test_cp_060_catalogo_inactivo_conserva_precio_historico` |
| CP-061 | Fallo de BD · RF-016.7, RNF-007 | Inducir fallo de persistencia durante la escritura | Rollback sin confirmación ni metadatos parciales | `test_cp_061_fallo_durante_escritura_revierte_y_no_confirma` |
| CP-062 | Historial actualizado · RF-016.13 | Reabrir historial tras entrega por otro ámbito | Mismo comprobante, estado entregado y fecha | `test_cp_062_historial_refleja_entrega_confirmada` |
| CP-063 | Repetir 004 · RF-016.15 | Migrar histórico, registrar una entrega nueva y reaplicar 004 | Débitos, estados, fecha y operador preservados | `test_cp_063_migracion_repetible_preserva_historico_y_entregado` |
| CP-064 | Histórico · RF-016.15 | Reabrir un comprobante creado antes de 004 y verificar como empleado | Estado no verificable, sin confirmación | `test_cp_064_historico_no_se_entrega` |
| CP-065 | Ambigüedad · RF-016.3,15 | Probar duplicado previo a 004 y simular ausencia de la restricción en prueba | Abortar 004 sin cambios y rechazar la consulta o entrega ambigua | `test_cp_065_migracion_aborta_por_duplicados_historicos; test_cp_065_si_falta_restriccion_rechaza_referencia_ambigua` |
| CP-066 | Empleado deshabilitado · RF-011.4 | Deshabilitar acceso de empleado y confirmar desde cliente | Canje autónomo y comprobante siguen disponibles | `test_cp_066_canje_autonomo_con_empleado_deshabilitado` |

**Navegador:** separar contextos de cliente y empleado, iniciar con 230 puntos, canjear Espresso por 50, verificar y confirmar con la referencia copiada. Recargar historial y rechazar la reutilización. Comprobar 320, 390, 768 y 1280 px, y contrastar saldo 180, un canje, un débito y una entrega mediante conexión independiente.

## CR-003: lectura de comprobantes con cámara

Usar perfiles ficticios y un esquema desechable de la base de pruebas. En el flujo integral, el cliente confirma Espresso por 50 puntos desde un saldo de 230; el QR de ese canje alimenta la fuente de video de prueba. En un segundo contexto, el empleado verifica, confirma y reescanea. Comprobar el historial del titular y, desde PostgreSQL, que el saldo termina en 180, con un canje, un débito y una entrega. No aplicar preparación ni migraciones a la demo.

| ID | Escenario | Procedimiento y resultado esperado |
|---|---|---|
| CP-067 | Entrada al módulo | Un empleado autenticado ve «Escanear QR» y el formulario manual; sin permiso solicitado al cargar. |
| CP-068 | Cámara compatible | Pulsar el botón; se solicita solo video y la vista previa presenta fotogramas con un marco legible. |
| CP-069 | Decodificación | Mostrar QR del canje persistido; el navegador extrae su referencia sin enviar imágenes y libera la cámara. |
| CP-070 | Pendiente | Leer el QR y comprobar los datos del canje y la acción de confirmar; todavía no se registra la entrega. |
| CP-071 | QR ajeno | Leer contenido de otro sistema; se informa y continúa el escaneo sin consulta ni entrega. |
| CP-072 | Canje inexistente | Leer referencia con UUID no persistido; error del servidor controlado y posibilidad de otra consulta. |
| CP-073 | Comprobante usado | Reescanear después de entregar; se avisa de la reutilización y no se ofrece confirmación. |
| CP-074 | Permiso denegado | Rechazar el acceso; aparece un mensaje comprensible y se conserva el método manual. |
| CP-075 | Sin cámara | Simular ausencia de dispositivo; aparece un error controlado y se conserva la entrada manual. |
| CP-076 | Contexto inseguro | Abrir un origen HTTP no confiable de ensayo; no se solicita cámara y se ofrece verificación manual. |
| CP-077 | Cancelación | Escanear, cancelar y comprobar el fin de las pistas; incluir respuesta de permiso tardía tras cancelar. |
| CP-078 | Detección repetida | Mantener el mismo QR ante el escáner; solo se emite un POST de consulta durante el procesamiento. |
| CP-079 | Entrega | Confirmar explícitamente una vez; releer el estado persistido y comprobar una sola entrega. |
| CP-080 | Saldo preservado | Comparar saldo y libro antes y después de entregar: 180, un débito de 50 y ningún débito nuevo. |
| CP-081 | Cambio de pantalla | Abandonar el módulo durante la captura; las pistas finalizan. |
| CP-082 | Navegador incompatible | Simular API de cámara no disponible manteniendo el contexto seguro; informar y permitir verificación manual. |
| CP-083 | Aislamiento | Acceder desde sesión de cliente al módulo y a sus operaciones; sin datos ni cambios. |
| CP-084 | CSRF | Alterar el token de consulta/entrega en sesión de empleado; el servidor rechaza la operación. |
| CP-085 | URL externa | Presentar un QR con URL; se rechaza como ajeno, sin navegar ni solicitar esa URL. |
| CP-086 | Reapertura | Volver a abrir después de cancelar o terminar; la cámara empieza otra sesión solo por interacción. |

**Controles adicionales:** error por cámara ocupada, cambio de cámara si existe más de una, histórico no verificable, error del servidor recuperable, manejo por teclado y diseño a 320, 390, 768 y 1280 px.

Registrar por separado **lógica JavaScript**, **permisos o APIs simulados**, **video simulado con decodificación real** y **cámara física**. Identificar navegador, sistema, dimensiones y origen de video. La aprobación de una modalidad no sustituye a otra. Publicar estados efectivos, matriz AC y capturas sanitizadas en el [informe de ejecución](QR_CAMERA_SCANNER.md).
