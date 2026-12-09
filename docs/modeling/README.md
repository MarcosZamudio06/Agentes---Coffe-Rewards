# Modelado académico de Café Rewards

Las figuras distinguen **hipótesis**, **diseño conceptual** y **recorrido local**. El AS-IS no se observó en una cafetería. En el TO-BE no se procesan pagos: se usa evidencia interna, y el cliente confirma directamente sus canjes después de las verificaciones automáticas de [CR-001](../management/CR-001.md); [CR-002](../management/CR-002.md) añade el registro de entrega posterior; [CR-003](../management/CR-003.md) incorpora la captura por cámara al mismo recorrido. La [matriz RF–CU](../requirements/TRACEABILITY_MATRIX.md) define la trazabilidad de los modelos.

| Vista | Nivel representado | Evidencia o fuente |
|---|---|---|
| [Procesos AS-IS y TO-BE](processes/README.md) | Hipótesis y objetivo académico | [Alcance](../project/MVP_SCOPE.md) y [ENT-001 pendiente](../requirements/elicitation/INTERVIEW.md). |
| [BPMN-001](bpmn/README.md) | TO-BE de compra y acreditación | CU-003; fuente editable no ejecutable con decisión de pago. |
| [BPMN-002](bpmn/README.md#bpmn-002--canje-autónomo) | TO-BE de canje | CU-005 y CU-009; confirmación autónoma y registro posterior por el empleado. |
| [Casos de uso UML](uml/README.md#casos-de-uso) | Sistema conceptual y tramos locales | Tres actores y nueve fichas; CU-002–CU-005 y CU-009 con tramos locales. |
| [Modelo de dominio](dominio.svg) | Sistema conceptual | Conceptos de negocio, incluido el antecedente histórico de solicitud. |
| [Clases UML](uml/README.md#clases) | Sistema conceptual | Doce clases, no equivalentes a clases Python. |
| [Entidad–relación](entidad-relacion.svg) | PostgreSQL físico | Esquema y migraciones acumuladas. |
| [Arquitectura](arquitectura.svg) | Monolito local | Presentación, reglas, persistencia y límite transaccional. |
| [Secuencia de compra](secuencia-compra.svg) | Tramo local CU-003 | Comprueba pago externo de forma interna antes de acreditar. |
| [Secuencia de canje](secuencia-canje.svg) | Tramo local CU-005 | Confirmación, validación, débito atómico y comprobante QR. |
| [Secuencia de entrega](secuencia-entrega.svg) | Tramo local CU-009 | Cámara o entrada manual; consulta sin escritura, confirmación única y estado para el titular. |

## Clases conceptuales

| N.º | Clase | Responsabilidad |
|---:|---|---|
| 1 | Usuario | Identidad conceptual para autenticación y acceso. |
| 2 | Cliente | Participante que tiene historial y confirma sus propios canjes. |
| 3 | Empleado | Operador que atesta un pago externo y registra entregas autorizadas. |
| 4 | Administrador | Configuración, supervisión y anulaciones (diseño futuro). |
| 5 | Compra | Registro de consumo con referencia, importe y evidencia de pago externo. |
| 6 | MovimientoPuntos | Efecto de una compra o un canje sobre el saldo. |
| 7 | Recompensa | Beneficio con costo en puntos y vigencia. |
| 8 | Canje | Resultado de la confirmación autónoma, con su costo histórico aplicado. |
| 9 | CodigoQR | Identificador opaco de cliente en el diseño futuro; no es el comprobante de canje. |
| 10 | ProgramaFidelizacion | Configuración y políticas de acumulación y canje. |
| 11 | SolicitudCanje | Antecedente histórico sin débito propio; no se crean nuevas solicitudes. |
| 12 | EntregaRecompensa | Operación posterior a un canje persistido: fecha, empleado, registro único y ningún débito adicional. |

## Modelo físico ampliado

El [DDL original](../../sql/esquema.sql) se conserva. La [migración 001](../../sql/001_perfiles_referencias.sql) añade correos precargados y referencias con cliente e importe. Una referencia consumida apunta a una compra con la misma identidad. La [migración 002](../../sql/002_recompensas_canjes.sql) añade catálogo y canjes. Cada movimiento tiene **una compra o un canje como origen, nunca ambos**, y el saldo se deriva de sus movimientos.

La [migración 003](../../sql/003_remediacion_academica.sql) añade `pago_confirmado_en` y `pago_confirmado_por` a referencias y compras. Estos campos no se completan retrospectivamente. `solicitudes_canjes` guarda la operación, cliente, recompensa y costo solicitado; el estado pendiente/confirmado se deriva de su vínculo único al canje. La confirmación conserva `confirmada_por`; el vínculo compuesto evita que apunte a un canje de otro cliente, recompensa u operación. La tabla se conserva únicamente por compatibilidad: no se insertan solicitudes nuevas, ni se aprueban o debitan pendientes heredados. Cualquier canje puede no tener solicitud asociada. El cliente confirma nuevos canjes sin aprobación humana; solo el canje persistido da lugar a un comprobante.

[004](../../sql/004_entrega_canjes.sql) establece la unicidad de `canjes.operacion` y guarda el estado, la fecha y el identificador de empleado de la entrega en la misma fila. No hay tabla de empleados ni una tabla física de entregas. Los metadatos deben ser nulos si el estado es pendiente o histórico sin verificar y completos si es entregado.

## Modelo físico original (TASK-006, histórico)

[Consultar la figura histórica de tres tablas](entidad-relacion-task-006.svg). Su propósito es documentar el esquema de cierre de TASK-006, no describir el estado actual. Las figuras actuales tampoco acreditan un proceso real ni aprobación académica; consulta el [plan de calidad](../quality/QUALITY_PLAN.md) y el informe de ejecución.
