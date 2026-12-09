# Registro de cambios y solicitudes

## Línea base inicial

| Referencia | Cambio | Procedencia | Estado y evidencia |
|---|---|---|---|
| CAFE-REWARDS-FOUNDATION-001 | Creación de documentación de inicio, alcance, requisitos candidatos, arquitectura y controles. | Encargo del responsable del proyecto. | Trabajo autorizado solo para Foundation; línea base elaborada para revisión. Evidencia: [informe de Foundation](../project/FOUNDATION_REPORT.md). Sin aprobación del cliente registrada. |

## Ajuste a la demostración académica

El responsable solicitó simplificar la documentación y preparar el inicio de la programación. El [alcance vigente](../project/MVP_SCOPE.md) concentra la entrega en compra, puntos, saldo e historial. QR, administración, carga y CI ya no son condiciones de inicio. El canje sencillo queda condicionado a la rúbrica. No hay aprobación registrada del docente ni de la cafetería, y no se ha iniciado la implementación.

En aquel ajuste se encontró un repositorio Git local en `master` sin commits, con la documentación sin seguimiento. Esa observación y el bloqueo de Git de Foundation son estados históricos, no describen el cierre actual.

## Incrementos y cierre académico

| Referencia | Decisión y resultado | Evidencia |
|---|---|---|
| TASK-005 | Arranque local y primera prueba HTTP, de Rojo a Verde, sin habilitar compras ni requerir PostgreSQL. | [Corte técnico inicial](../../README.md#evidencia-previa). |
| TASK-004 / HU-002 | El esquema mínimo y la compra con acreditación atómica se construyeron dentro del alcance. El impedimento de pruebas PostgreSQL se mantuvo explícito hasta verificar el clúster autorizado en 5434. | [Cierre técnico](../../README.md#evidencia-previa) y [esquema SQL](../../sql/esquema.sql). |
| TASK-006 | Validación funcional aceptada por el arquitecto: 18/18, ensayo en navegador y tres capturas. | [Resultados y límites](../quality/VALIDATION_REPORT.md). |
| TASK-007 | Se congelaron aplicación y datos. Se integró la entrega documental para revisión; no equivale a aceptación académica. | [Informe final](../academic/FINAL_REPORT.md), [inventario y pendientes](../project/ACADEMIC_DELIVERABLES.md). |
| TASK-008 | El arquitecto autorizó reabrir solo presentación e interacción. Se rediseñó el recorrido móvil y se conservó el contexto ante errores de compra. El núcleo de negocio y el esquema permanecen congelados. | [Evidencia comparativa y validación](../quality/TASK-008_UI_UX.md). En revisión visual; no implica un nuevo dictamen. |

## Ampliación al recorrido del cliente

El arquitecto autorizó TASK-009 (identidad editorial móvil), TASK-010 (perfiles ficticios, correo y referencias propias) y TASK-011 (catálogo y canje transaccional). El [alcance vigente](../project/MVP_SCOPE.md) reemplaza las exclusiones previas sobre sesión y canje sin alterar la evidencia histórica, la sucursal única ni el carácter académico y local de la demo. Las tres tareas quedan en revisión visual y funcional; no hay aprobación de producción ni de la rúbrica.

## Procedimiento futuro

1. Registrar CR-XXX: fecha, solicitante, origen, necesidad, criterios y estado.
2. Analizar impacto en alcance, tiempo, RF/RNF/RN, casos, riesgos, ADR y pruebas; identificar opciones y limitaciones.
3. Obtener y registrar decisión explícita del responsable y, si corresponde, validación del cliente. Si se rechaza o posterga, documentar motivos sin alterar la línea base.
4. Aplicar cambios autorizados y enlazar evidencia, artefactos, versión y validación. Mantener identificadores estables y el historial previo.

**Criterio de cierre de un CR:** decisión, persona responsable, razón y evidencia verificables. No se crearán registros ficticios.

## Corrección de las desviaciones observadas por el docente — 07/12/2026

Solicitante: responsable del proyecto, a partir de la evaluación docente. Autorización: encargo explícito CAFE-REWARDS-ACADEMIC-REMEDIATION-001. Estas son correcciones de defectos para restaurar la línea base, no cambios retroactivos al significado de los requisitos. No se atribuye una aprobación docente o de cafetería.

| ID | Especificado → observado | Impacto y alternativas | Decisión aplicada | Componentes y verificación |
|---|---|---|---|---|
| DEF-001 · RF-006 CA1–CA2 | Acreditar solo una compra pagada → se aceptaba la referencia sin evidencia de pago (RED: 303 en vez de 409). | Afectaba compra, crédito y saldo; asumir que una precarga equivale a pago no demuestra el criterio. Integrar un pago real excede el alcance. | Exigir atestación interna de un empleado autenticado y registrar fecha/actor; una referencia sin evidencia no escribe ningún crédito. No inferir evidencia de filas previas. | Servicios de compra, rutas de empleado/cliente, persistencia y migración 003. CP-031, CP-032 y CP-037 en el [plan](../quality/QUALITY_PLAN.md). |
| DEF-002 · RF-011 CA1–CA4 | El cliente solicita y un empleado confirma → el cliente ejecutaba el débito (RED: canje de 50 y movimiento de −50). | Afectaba el libro, el estado del canje y el QR; ocultar el botón no controla la ruta. Una administración multirol no es necesaria. | Separar solicitud sin débito de confirmación por operador autenticado; revalidar condiciones y persistir canje, movimiento y vínculo conjuntamente. QR solo al confirmar. | Servicios de canje, sesión, plantillas, persistencia y migración 003. CP-033 a CP-037 en el [plan](../quality/QUALITY_PLAN.md). |

Estado: remediación en revisión académica. El [informe de remediación](../quality/ACADEMIC_REMEDIATION.md) separa lo reproducido, lo corregido y lo que aún requiere revisión externa.

## CR-001 — 07/12/2026

[Solicitud autorizada](CR-001.md): se reemplaza la aprobación humana de RF-011 por canje autónomo con comprobante. Se mantienen la atestación de RF-006, la separación de capas, el historial y la evidencia de la remediación. No supone aceptación del cliente real ni dictamen docente. Véase el [resultado](../quality/REDEMPTION_SIMPLIFICATION.md).

## CR-002 — 09/12/2026

El responsable del proyecto académico solicitó la [validación y entrega única mediante QR](CR-002.md), posterior a CR-001 y separada del canje autónomo. RF-016, RN-006 y CU-009 se incorporan sin modificar RF-006 ni restaurar aprobaciones previas. Se registra una extensión académica, no un cambio de stack ni una aprobación externa. El [informe de ejecución](../quality/REDEMPTION_VALIDATION.md) registra el estado y la evidencia.

## CR-003 — Lectura del comprobante con cámara

El responsable académico solicitó [capturar referencias de canje mediante cámara](CR-003.md), conservando el formulario manual, el canje autónomo y la entrega única. Se amplían RF-016 y CU-009 sin alterar RF-005, RF-011 ni RN-006. El [informe de verificación](../quality/QR_CAMERA_SCANNER.md) distingue regresión, simulación y cámara física; no reemplaza las evidencias anteriores.
