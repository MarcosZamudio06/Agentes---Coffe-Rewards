# Registro de cambios y solicitudes

## Línea base inicial

| Referencia | Cambio | Procedencia | Estado y evidencia |
|---|---|---|---|
| CAFE-REWARDS-FOUNDATION-001 | Creación de documentación de inicio, alcance, requisitos candidatos, arquitectura y controles. | Encargo del responsable del proyecto. | Trabajo autorizado solo para Foundation; línea base elaborada para revisión. Evidencia: [informe de Foundation](../project/FOUNDATION_REPORT.md). Sin aprobación del cliente registrada. |

## Ajuste a la demostración académica

El responsable solicitó simplificar la documentación y preparar el inicio de la programación. El [alcance vigente](../project/MVP_SCOPE.md) concentra la entrega en compra, puntos, saldo e historial. QR, administración, carga y CI ya no son condiciones de inicio. El canje sencillo queda condicionado a la rúbrica. No hay aprobación registrada del docente ni de la cafetería, y no se ha iniciado la implementación.

La inspección de esta revisión encontró un repositorio Git local en `master` sin commits, con la documentación sin seguimiento. La observación anterior del informe describe el estado al ejecutar Foundation; no se inicializó ni modificó Git en esta revisión.

## Procedimiento futuro

1. Registrar CR-XXX: fecha, solicitante, origen, necesidad, criterios y estado.
2. Analizar impacto en alcance, tiempo, RF/RNF/RN, casos, riesgos, ADR y pruebas; identificar opciones y limitaciones.
3. Obtener y registrar decisión explícita del responsable y, si corresponde, validación del cliente. Si se rechaza o posterga, documentar motivos sin alterar la línea base.
4. Aplicar cambios autorizados y enlazar evidencia, artefactos, versión y validación. Mantener identificadores estables y el historial previo.

**Criterio de cierre de un CR:** decisión, persona responsable, razón y evidencia verificables. No se crearán registros ficticios.
