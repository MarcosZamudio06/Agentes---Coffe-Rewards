# Café Rewards — Guía de exposición

Presentar un recorrido verificable: **pago atestado → acreditación → solicitud sin débito → confirmación del empleado**. Esta guía no registra una exposición ya realizada.

## Propuesta de 10 diapositivas

| N.º | Tema | Qué mostrar y qué decir |
|---:|---|---|
| 1 | Portada | Completar los datos institucionales antes de exponer. «Café Rewards demuestra un programa local de puntos con datos ficticios». |
| 2 | Problema y objetivo | Mostrar la pregunta de la entrega: cómo explicar un saldo e impedir que una referencia vuelva a acreditar puntos. «Es una necesidad del encargo, no una observación de campo». |
| 3 | Alcance y límites | Mostrar el [alcance vigente](../project/MVP_SCOPE.md). «El correo solo identifica un perfil ficticio. No se cobra ni se entrega un pedido; el canje es de demostración». |
| 4 | Requisitos y levantamiento | Mostrar la [trazabilidad](../requirements/TRACEABILITY_MATRIX.md) y los criterios RF-006 y RF-011 y sus casos. «Entrevista y encuesta están preparadas, pero todavía no se aplicaron». |
| 5 | Procesos y diseño conceptual | Mostrar el [proceso AS-IS/TO-BE](../modeling/processes/procesos.svg) y, de ser útil, [BPMN-001](../modeling/bpmn/BPMN-001.svg). «El AS-IS es hipotético; el TO-BE describe el flujo propuesto de la demo». |
| 6 | Arquitectura y datos | Mostrar la [arquitectura](../modeling/arquitectura.svg) y el [ER físico ampliado](../modeling/entidad-relacion.svg). «FastAPI y PostgreSQL corren en el equipo local; el saldo se deriva de los movimientos». |
| 7 | Acreditación e integridad | Mostrar la [secuencia](../modeling/secuencia-compra.svg). «Compra y movimiento se confirman juntos o se revierten juntos. La referencia única impide otro registro». |
| 8 | Método y resultados | Mostrar la [evidencia de la corrección](../quality/ACADEMIC_REMEDIATION.md) y explicar Rojo → Verde, incluido el ensayo de canjes concurrentes. No es una certificación ISO ni una evaluación de madurez. |
| 9 | Demo en vivo | Entrar con Marina, acreditar una referencia propia, canjear un Espresso y comparar el saldo. Usar el guion de abajo. |
| 10 | Cierre | Resumir lo comprobado y abrir el [informe](FINAL_REPORT.md) o el [inventario](../project/ACADEMIC_DELIVERABLES.md). «Faltan rúbrica oficial, portada definitiva, aplicación autorizada de instrumentos y dictamen». |

## Guion de la demostración futura

1. **Preparar el entorno** con el [README](../../README.md#arranque-local); conservar datos y aplicar la migración solo en el destino autorizado.
2. **Entrar como Marina** con `marina@example.com` y registrar su saldo inicial. Usar otro perfil de navegador para el empleado ficticio.
3. **Acreditar** una compra de `$159` solo tras su atestación por el operador; mostrar el incremento de 15 puntos, el historial y el rechazo del duplicado.
4. **Solicitar** un Espresso de 50 puntos y verificar que el saldo no cambia. **Confirmar** en la sesión del empleado; el cliente vuelve a Recompensas y abre el comprobante QR con saldo actualizado. El QR no otorga permisos ni valida la entrega.
5. **Cambiar de cuenta** a `ana@example.com`; no debe verse la operación de Marina.

## Si la demo en vivo no está disponible

Presentar primero la [evidencia de remediación](../quality/ACADEMIC_REMEDIATION.md); las [capturas anteriores de TASK-009/010/011](../quality/TASK-009-011.md#capturas) corresponden al flujo anterior, no acreditan la autorización del empleado. [TASK-008](../quality/TASK-008_UI_UX.md#capturas) conserva las capturas del recorrido manual anterior.
