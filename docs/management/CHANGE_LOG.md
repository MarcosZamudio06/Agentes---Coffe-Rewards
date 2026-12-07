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
