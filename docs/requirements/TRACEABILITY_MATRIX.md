# Matriz de trazabilidad — fuente canónica RF–CU

La tabla de relaciones de este documento es la **única fuente de asignaciones RF–CU**. Las Tablas 16 y 17 del [informe final](../academic/FINAL_REPORT.md) y el apartado de requisitos de cada [ficha CU](use-cases/README.md) son proyecciones de las mismas relaciones, no una segunda línea base. Consulta las formulaciones completas de [RF](FUNCTIONAL_REQUIREMENTS.md), [RNF](NON_FUNCTIONAL_REQUIREMENTS.md) y [RN](BUSINESS_RULES.md).

- **Realización:** el flujo ejecuta el requisito, incluso si ese ramal sigue siendo conceptual.
- **Dependencia:** el flujo necesita un resultado obtenido por otra operación; no implementa ese requisito.
- **Consulta:** el flujo lee el resultado previo para supervisarlo, sin ejecutar el registro original.
- **Transversal:** la autorización se verifica en varios casos, no es el objetivo funcional de esos flujos.

«Tramo demo» no significa que el requisito completo esté implementado. La evidencia histórica acredita solo el escenario ejecutado a esa fecha. Los CP de Foundation son referencias de diseño, no resultados de la suite actual. Los criterios se numeran conforme a su ficha RF. El antiguo RF-011 CA4 se conserva explícitamente en el antecedente de CR-001.

## Relaciones RF–CU

<!-- relaciones-rf-cu:inicio -->
| RF | CU | Tipo | Criterios RF | Reglas | CP de Foundation | Componente responsable | Implementación | Verificación |
|---|---|---|---|---|---|---|---|---|
| RF-001 | CU-001 | Realización | 1–2 | — | CP-001, CP-009, CP-022 | Alta de cuentas | Fuera de alcance | No implementado / NO EJECUTADO |
| RF-002 | CU-002 | Realización | 1–3 | — | CP-002, CP-010, CP-022 | Sesiones de cliente y de empleado | Tramo demo / conceptual | Parcial; consultar evidencia por criterio |
| RF-002 | CU-007 | Dependencia | 1, 3 | — | CP-010, CP-016 | Sesiones administrativas | Fuera de alcance | No implementado / NO EJECUTADO |
| RF-003 | CU-002 | Transversal | 1 | — | CP-003, CP-010 | Protección del ámbito | Tramo demo / conceptual | Parcial; consultar evidencia por criterio |
| RF-003 | CU-003 | Transversal | 1–2 | RN-002, RN-004 | CP-003, CP-014 | Autorización de empleado y titularidad de referencia | Tramo demo | Parcial; consultar evidencia por criterio |
| RF-003 | CU-004 | Transversal | 1–2 | RN-004 | CP-003, CP-011 | Acceso al perfil y consulta operativa | Tramo demo | Parcial; consultar evidencia por criterio |
| RF-003 | CU-005 | Transversal | 1–2 | RN-003, RN-004 | CP-003, CP-006, CP-007 | Sesión y titularidad del canje y comprobante | Tramo demo | [CR-001](../management/CR-001.md), CP-043 y CP-045 |
| RF-003 | CU-006 | Transversal | 3 | — | CP-003, CP-016 | Gestión administrativa | Fuera de alcance | No implementado / NO EJECUTADO |
| RF-003 | CU-007 | Transversal | 3 | — | CP-003, CP-016 | Gestión administrativa | Fuera de alcance | No implementado / NO EJECUTADO |
| RF-003 | CU-008 | Transversal | 3 | RN-005 | CP-003, CP-016 | Supervisión y anulación administrativas | Fuera de alcance | No implementado / NO EJECUTADO |
| RF-004 | CU-004 | Realización | 1–2 | — | CP-012, CP-027 | QR de identidad en perfil | Fuera de alcance | No implementado / NO EJECUTADO |
| RF-005 | CU-003 | Dependencia | 1–4 | — | CP-013, CP-027 | Identificación QR previa; no comprobante | Fuera de alcance | No implementado / NO EJECUTADO |
| RF-005 | CU-005 | Dependencia | 1–4 | — | CP-013, CP-020, CP-027 | Identificación QR previa; no comprobante | Fuera de alcance | No implementado / NO EJECUTADO |
| RF-006 | CU-003 | Realización | 1–2 | RN-002 | CP-004, CP-005, CP-014, CP-023, CP-024 | Compra y evidencia interna de pago | Tramo demo | CP-031–032; véase estado por criterio |
| RF-006 | CU-008 | Consulta | 1 | RN-005 | CP-021 | Consulta de compras registradas por CU-003 | Fuera de alcance | No implementado / NO EJECUTADO |
| RF-007 | CU-003 | Realización | 1–3 | RN-001, RN-002 | CP-004, CP-005, CP-019, CP-024 | Cálculo y registro de puntos | Tramo demo / conceptual | Parcial; consultar evidencia por criterio |
| RF-007 | CU-008 | Consulta | 1–2 | RN-005 | CP-021 | Consulta de puntos históricos de la compra | Fuera de alcance | No implementado / NO EJECUTADO |
| RF-008 | CU-004 | Realización | 1–2 | RN-004 | CP-003, CP-011, CP-014 | Saldo derivado del libro de puntos | Tramo demo / conceptual | Parcial; consultar evidencia por criterio |
| RF-008 | CU-005 | Dependencia | 1–2 | RN-003, RN-004 | CP-006, CP-007, CP-029 | Saldo necesario para decidir el canje | Tramo demo | Parcial; consultar evidencia por criterio |
| RF-009 | CU-004 | Realización | 1–2 | RN-004, RN-005 | CP-003, CP-008, CP-011, CP-029 | Compras propias y movimientos | Tramo demo / conceptual | Parcial; consultar evidencia por criterio |
| RF-010 | CU-005 | Realización | 1–2 | RN-003 | CP-011, CP-015 | Catálogo y disponibilidad académica | Tramo demo | Parcial; consultar evidencia por criterio |
| RF-011 | CU-005 | Realización | 1–11 | RN-003, RN-004 | CP-006, CP-007, CP-015, CP-020, CP-023, CP-024, CP-029 | Controlador, servicio de canje, persistencia y comprobante | Tramo demo | CP-041–046; [CR-001](../management/CR-001.md), [BPMN-002](../modeling/bpmn/BPMN-002.bpmn), [secuencia](../modeling/secuencia-canje.svg) |
| RF-011 | CU-008 | Consulta | 7, 11 | RN-005 | CP-021 | Consulta de canjes ya registrados por CU-005 | Fuera de alcance | No implementado / NO EJECUTADO |
| RF-012 | CU-006 | Realización | 1–4 | RN-003 | CP-006, CP-015, CP-016 | Administración del catálogo | Fuera de alcance | No implementado / NO EJECUTADO |
| RF-013 | CU-006 | Realización | 1–2 | RN-001 | CP-004, CP-016, CP-019 | Configuración de tasa | Fuera de alcance | No implementado / NO EJECUTADO |
| RF-014 | CU-007 | Realización | 1–3 | — | CP-003, CP-016 | Administración de empleados | Fuera de alcance | No implementado / NO EJECUTADO |
| RF-015 | CU-008 | Realización | 1–5 | RN-005 | CP-003, CP-008, CP-016, CP-021, CP-023, CP-024 | Supervisión, conteos y anulación | Fuera de alcance | No implementado / NO EJECUTADO |
| RF-003 | CU-009 | Transversal | 1–2 | RN-006 | — | Sesión de empleado y CSRF; estado propio en historial | Tramo demo | CP-055–058; [CR-002](../quality/REDEMPTION_VALIDATION.md) |
| RF-011 | CU-009 | Dependencia | 6–7 | RN-006 | — | Requiere canje confirmado y referencia; no vuelve a canjear | Tramo demo | CP-047 y CP-066; [CR-002](../quality/REDEMPTION_VALIDATION.md) |
| RF-016 | CU-009 | Realización | 1–21 | RN-006 | — | Captura de referencia local o manual; mismo controlador, servicio, 004 y lectura del titular | Tramo demo | CP-047–066 y CP-067–086; [CR-002](../quality/REDEMPTION_VALIDATION.md) y [CR-003](../quality/QR_CAMERA_SCANNER.md) |
<!-- relaciones-rf-cu:fin -->

## Decisión de las cinco discrepancias

| Relación | Decisión sustentada en el flujo |
|---|---|
| RF-004 → CU-004 | **Realización conceptual.** El cliente puede abrir su QR de identidad desde su perfil en el diseño. La demo muestra saldo e historial, no genera ese identificador. Un QR de comprobante de canje no satisface RF-004. |
| RF-005 → CU-003 | **Dependencia conceptual.** La identificación del cliente ocurre antes de registrar la compra. El recorrido de la demo usa sesión propia o búsqueda manual en el puesto de empleado; no se registra ejecución de la identificación por QR ni se homologa automáticamente la alternativa. |
| RF-006 → CU-008 | **Consulta conceptual.** El administrador lee compras ya existentes y puede efectuar una anulación con RF-015; no confirma pagos ni registra compras. |
| RF-007 → CU-008 | **Consulta conceptual.** La operación usa puntos históricos para visualizar o compensar una compra. No vuelve a calcular ni acredita puntos de una venta. |
| RF-011 → CU-008 | **Consulta conceptual.** Los canjes aparecen como registros ya confirmados (con sus estados); consultar no autoriza, confirma ni vuelve a debitar. |

**Procedencia:** los cinco señalamientos pertenecen a la evaluación docente comunicada al proyecto. El PDF técnico disponible («Herramientas, alcance y modelos de Ingeniería de Software», 15 páginas) no presenta las Tablas 16/17 numeradas. En los equivalentes del repositorio se comprobó que las fichas mezclaban enlaces conceptuales y de supervisión y que la matriz no incluía los tres enlaces de consulta de CU-008. Las dos vistas corregidas se publican aquí y en el informe como reconstrucción, no como reproducción de las páginas evaluadas.

## Evidencia por criterio del tramo local

El [plan de calidad](../quality/QUALITY_PLAN.md) especifica entradas, pasos y resultados esperados. Consulta los resultados de [CR-001](../quality/REDEMPTION_SIMPLIFICATION.md#verificación) y de la [remediación histórica](../quality/ACADEMIC_REMEDIATION.md#evidencia-de-ejecución), no los infieras del CP previsto. «Histórico» identifica evidencia anterior a esta corrección; no la convierte en verificación de un requisito completo.

| Criterio | Escenario local y mecanismo | Evidencia / estado |
|---|---|---|
| RF-002.1 | Entrada del cliente ficticio por correo precargado, no prueba posesión del correo; autenticación mínima de empleado para las operaciones correctivas. | [Perfiles](../../tests/test_perfiles.py): evidencia histórica de entrada del cliente. No acredita credenciales para todos los roles. |
| RF-002.2 | Correo inválido o no precargado no abre un perfil. | [Perfiles](../../tests/test_perfiles.py): evidencia histórica; gestión de cuentas deshabilitadas fuera de alcance. |
| RF-002.3 | Cambio o cierre de sesión; un cliente sin sesión no accede a su perfil. | [Perfiles](../../tests/test_perfiles.py): evidencia histórica; no acredita revocación integral de Foundation. |
| RF-003.1 | Protección backend de operaciones de empleado y de cliente para compra y canje. | [Perfiles](../../tests/test_perfiles.py) y [canjes](../../tests/test_canjes.py); solo el tramo local, no matriz de roles de Foundation. |
| RF-003.2 | Datos y referencias de otro perfil quedan fuera de su sesión. | [Perfiles](../../tests/test_perfiles.py) y [canjes](../../tests/test_canjes.py); sin QR de identidad ni permisos administrativos. |
| RF-003.3 | Separación de operaciones administrativas. | No implementado / NO EJECUTADO. |
| RF-006.1 | Antes de compra/puntos se exige evidencia local de pago externo; no se procesa el pago. Se contrasta estado persistido y compra a través de una conexión distinta. | [Perfiles](../../tests/test_perfiles.py) y [persistencia](../../tests/test_persistencia.py); [CP-031 y CP-032](../quality/QUALITY_PLAN.md); el ensayo TASK-006 por sí solo no acredita este criterio. |
| RF-006.2 | Pago no confirmado, referencia duplicada o importe inválido: no registrar compra ni movimiento adicional; un fallo intermedio deja las escrituras sin confirmar. | [Perfiles](../../tests/test_perfiles.py), [persistencia](../../tests/test_persistencia.py) y [validación de datos](../../tests/test_fidelizacion.py); [CP-031 y CP-032](../quality/QUALITY_PLAN.md). |
| RF-007.1 | $150 y $159 producen 15 puntos; $9 produce cero. | [Cálculo](../../tests/test_fidelizacion.py) y [TASK-006](../quality/VALIDATION_REPORT.md): tramo fijo histórico. |
| RF-007.2 | Registra compra y movimiento juntos; el fallo intermedio revierte toda escritura. | [Persistencia](../../tests/test_persistencia.py) y [perfiles](../../tests/test_perfiles.py). |
| RF-007.3 | Cambio de tasa y conservación de tasa aplicada. | No implementado / NO EJECUTADO. |
| RF-008.1 | El saldo propio refleja créditos y débitos de la demo. | [Perfiles](../../tests/test_perfiles.py) y [canjes](../../tests/test_canjes.py); compensaciones fuera de alcance. |
| RF-008.2 | Consulta por código en el recorrido de empleado autorizado. | [Persistencia](../../tests/test_persistencia.py) y evidencia histórica de [TASK-006](../quality/VALIDATION_REPORT.md); no verifica todos los permisos de Foundation. |
| RF-009.1 | Historial propio con referencia, fecha, importe y puntos. | [Perfiles](../../tests/test_perfiles.py) y [persistencia](../../tests/test_persistencia.py); no existe anulación ni su estado. |
| RF-009.2 | Se observa el efecto de créditos y débitos; el historial propio de canjes no expone registros de otros. | [Canjes](../../tests/test_canjes.py); no hay historial unificado de compensaciones. |
| RF-010.1 | Catálogo de recompensas activas, costo y disponibilidad según saldo. | [Canjes](../../tests/test_canjes.py). |
| RF-010.2 | Una recompensa inactiva o sin saldo suficiente no se ofrece como canjeable. | [Canjes](../../tests/test_canjes.py); no existe inventario ni panel de disponibilidad administrativa. |
| RF-011.1 | Selección de recompensa activa. | CP-041; [evidencia CR-001](../quality/REDEMPTION_SIMPLIFICATION.md#verificación). |
| RF-011.2 | Costo visible antes del POST. | CP-041; [evidencia CR-001](../quality/REDEMPTION_SIMPLIFICATION.md#verificación). |
| RF-011.3 | Revalidación de coste, saldo y actividad. | CP-042; [evidencia CR-001](../quality/REDEMPTION_SIMPLIFICATION.md#verificación). |
| RF-011.4 | Cliente confirma sin operador. El CA4 anterior queda en el antecedente de CR-001. | CP-041; [evidencia CR-001](../quality/REDEMPTION_SIMPLIFICATION.md#verificación). |
| RF-011.5 | Solo el costo vigente del backend determina el débito. | CP-042; [evidencia CR-001](../quality/REDEMPTION_SIMPLIFICATION.md#verificación). |
| RF-011.6 | Canje y movimiento son atómicos. | CP-044; [evidencia CR-001](../quality/REDEMPTION_SIMPLIFICATION.md#verificación). |
| RF-011.7 | Comprobante posterior, recuperable por GET, QR solo para persistidos. | CP-045; [evidencia CR-001](../quality/REDEMPTION_SIMPLIFICATION.md#verificación). |
| RF-011.8 | No se permite sobregiro ni con concurrencia. | CP-044; [evidencia CR-001](../quality/REDEMPTION_SIMPLIFICATION.md#verificación). |
| RF-011.9 | Repetición idempotente y operaciones independientes. | CP-043; [evidencia CR-001](../quality/REDEMPTION_SIMPLIFICATION.md#verificación). |
| RF-011.10 | Rollback completo ante el fallo controlado. | CP-044; [evidencia CR-001](../quality/REDEMPTION_SIMPLIFICATION.md#verificación). |
| RF-011.11 | Canje y comprobante solo para el titular. | CP-043/045; [evidencia CR-001](../quality/REDEMPTION_SIMPLIFICATION.md#verificación). |

| RF-016.1 | Sesión de empleado y acceso a Recompensas. | CP-048, 055–056; [CR-002](../quality/REDEMPTION_VALIDATION.md). |
| RF-016.2 | Formato, sesión y estado pendiente. | CP-048–049; [CR-002](../quality/REDEMPTION_VALIDATION.md). |
| RF-016.3 | Canje real en PostgreSQL; inexistente y ambigüedad. | CP-048, 050, 065; [CR-002](../quality/REDEMPTION_VALIDATION.md). |
| RF-016.4 | Datos del catálogo y costo histórico inmutable. | CP-048, 060; [CR-002](../quality/REDEMPTION_VALIDATION.md). |
| RF-016.5 | Estado pendiente, entregado e histórico. | CP-048, 052, 064; [CR-002](../quality/REDEMPTION_VALIDATION.md). |
| RF-016.6 | Verificación y comprobante de solo lectura. | CP-048, 058; [CR-002](../quality/REDEMPTION_VALIDATION.md). |
| RF-016.7 | Entrega previa aserción de estado. | CP-051; [CR-002](../quality/REDEMPTION_VALIDATION.md). |
| RF-016.8 | Fecha y empleado persistidos. | CP-051, 054; [CR-002](../quality/REDEMPTION_VALIDATION.md). |
| RF-016.9 | Sin acción, aviso ni nueva escritura al repetir. | CP-052–053; [CR-002](../quality/REDEMPTION_VALIDATION.md). |
| RF-016.10 | Códigos inválidos o inexistentes rechazados. | CP-049–050; [CR-002](../quality/REDEMPTION_VALIDATION.md). |
| RF-016.11 | Sin nuevo movimiento ni cambios de saldo o compras. | CP-059; [CR-002](../quality/REDEMPTION_VALIDATION.md). |
| RF-016.12 | Acceso de empleado y CSRF; aislamiento cliente/operador. | CP-055–057; [CR-002](../quality/REDEMPTION_VALIDATION.md). |
| RF-016.13 | Historial actualizado del titular y reapertura. | CP-062, 064; [CR-002](../quality/REDEMPTION_VALIDATION.md). |
| RF-016.14 | Dos conexiones independientes; un único ganador. | CP-054; [CR-002](../quality/REDEMPTION_VALIDATION.md). |
| RF-016.15 | Repetición de 004, histórico intacto y duplicados bloqueados. | CP-063–065; [CR-002](../quality/REDEMPTION_VALIDATION.md). |
| RF-016.16 | Escáner y entrada manual; recuperación por permiso, cámara o contexto. | CP-067, CP-074, CP-075, CP-076, CP-082. |
| RF-016.17 | Vista previa de video tras interacción explícita en contexto compatible. | CP-068. |
| RF-016.18 | Lectura local, formato exclusivo y ningún uso de datos como enlace. | CP-069, CP-071, CP-085. |
| RF-016.19 | Consulta única y validación en servidor con sesión y CSRF, sin entrega. | CP-070, CP-078, CP-083, CP-084. |
| RF-016.20 | Liberación de la cámara al cancelar o salir; nuevo inicio explícito. | CP-077, CP-081, CP-086. |
| RF-016.21 | Entrega independiente y única; faltante, reuso y saldo preservado. | CP-072, CP-073, CP-079, CP-080. |

Los criterios de RF-001, RF-004, RF-005 y RF-012–RF-015 son diseño fuera de alcance: **NO EJECUTADO**. La supervisión de CU-008 no acredita ninguno de los criterios de RF-006, RF-007 o RF-011.

## Métodos para requisitos no funcionales

El [catálogo RNF](NON_FUNCTIONAL_REQUIREMENTS.md#objetivos-y-protocolos-históricos-de-foundation) conserva objetivos y protocolos; no se certifica su cumplimiento íntegro.

<!-- metodos-rnf:inicio -->
| RNF | Método | CP previstos | Evidencia / límite |
|---|---|---|---|
| RNF-001 | Carga HTTP y P95, según protocolo | CP-025 | NO EJECUTADO |
| RNF-002 | Inspección de hash Argon2id y pruebas de credenciales | CP-001, CP-002, CP-022 | NO EJECUTADO |
| RNF-003 | Roles/propiedad y controles backend por operación; comprobación de estado posterior | CP-003, CP-010, CP-016 | Evidencia parcial en perfiles y canjes; no matriz completa |
| RNF-004 | Tasa de éxito de 10 intentos guiados por el mismo guion | CP-014, CP-028 | NO EJECUTADO con usuarios; solo ensayo interno histórico |
| RNF-005 | Matriz de navegadores y cámara donde corresponda | CP-013, CP-017 | [CR-003: CP-068, CP-074–076, CP-082](../quality/QR_CAMERA_SCANNER.md); Chrome con video simulado, sin validar cámara física ni toda la matriz |
| RNF-006 | Inspección visual y teclado en anchos objetivo | CP-017 | Capturas históricas; no acreditan todos los anchos y hardware |
| RNF-007 | Integración PostgreSQL, rollback, duplicados y concurrencia | CP-004, CP-005, CP-006, CP-007, CP-008, CP-023, CP-024 | Tramo compra/canje; anulación no implementada |
| RNF-008 | Backup y restauración en base distinta con cotejo | CP-018 | NO EJECUTADO |
| RNF-009 | Medición de cobertura y validación de lógica crítica | CP-019, CP-020, CP-021, CP-026 | Pruebas de lógica; umbral no medido |
| RNF-010 | Revisión de transporte, datos y ausencia de identidad/credenciales en QR | CP-003, CP-012, CP-013, CP-027 | Demo en loopback, datos ficticios; no HTTPS ni QR de identidad |
<!-- metodos-rnf:fin -->

## Reglas de negocio y verificación

<!-- reglas-rn:inicio -->
| RN | RF | CU | Escenario / límite |
|---|---|---|---|
| RN-001 | RF-007, RF-013 | CU-003, CU-006 | Cálculo fijo y crédito; cambio de tasa futuro |
| RN-002 | RF-006, RF-007 | CU-003 | Rechazo de pago no confirmado/duplicado y atomicidad |
| RN-003 | RF-010, RF-011, RF-012 | CU-005, CU-006 | Canje autónomo: disponibilidad, costo real, saldo y débito único |
| RN-004 | RF-008, RF-009, RF-011 | CU-004, CU-005 | Saldo propio derivado y débito de recompensa; sin transferencias |
| RN-005 | RF-015 | CU-008 | CP-008, CP-021; futuro, no confundir con rollback |
| RN-006 | RF-003, RF-011, RF-016 | CU-009 | CP-048, CP-051–054, CP-059–061, CP-063–065; CP-073, CP-079–080. Entrega única sin débito ni modificación del historial previo. |
<!-- reglas-rn:fin -->

Para actualizar: modifica primero las relaciones canónicas, proyecta por CU y por RF en el informe y por CU en las fichas, y ejecuta `python -m pytest tests/test_trazabilidad.py`. Conserva cambios históricos en Git y en el [registro de cambios](../management/CHANGE_LOG.md), no como otra matriz activa.
