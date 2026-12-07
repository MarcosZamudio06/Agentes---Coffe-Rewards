# Café Rewards — Guía de exposición

Presentar un recorrido verificable: **correo ficticio → compra ya pagada → puntos → canje → saldo e historial**. Esta guía no registra una exposición ya realizada.

## Propuesta de 10 diapositivas

| N.º | Tema | Qué mostrar y qué decir |
|---:|---|---|
| 1 | Portada | Completar los datos institucionales antes de exponer. «Café Rewards demuestra un programa local de puntos con datos ficticios». |
| 2 | Problema y objetivo | Mostrar la pregunta de la entrega: cómo explicar un saldo e impedir que una referencia vuelva a acreditar puntos. «Es una necesidad del encargo, no una observación de campo». |
| 3 | Alcance y límites | Mostrar el [alcance vigente](../project/MVP_SCOPE.md). «El correo solo identifica un perfil ficticio. No se cobra ni se entrega un pedido; el canje es de demostración». |
| 4 | Requisitos y levantamiento | Mostrar la [trazabilidad](../requirements/TRACEABILITY_MATRIX.md) y los tramos RF-006–RF-009. «Entrevista y encuesta están preparadas, pero todavía no se aplicaron». |
| 5 | Procesos y diseño conceptual | Mostrar el [proceso AS-IS/TO-BE](../modeling/processes/procesos.svg) y, de ser útil, [BPMN-001](../modeling/bpmn/BPMN-001.svg). «El AS-IS es hipotético; el TO-BE describe el flujo propuesto de la demo». |
| 6 | Arquitectura y datos | Mostrar la [arquitectura](../modeling/arquitectura.svg) y el [ER físico ampliado](../modeling/README.md#modelo-físico-ampliado-task-010011). «FastAPI y PostgreSQL corren en el equipo local; el saldo se deriva de los movimientos». |
| 7 | Acreditación e integridad | Mostrar la [secuencia](../modeling/secuencia-compra.svg). «Compra y movimiento se confirman juntos o se revierten juntos. La referencia única impide otro registro». |
| 8 | Método y resultados | Mostrar la [evidencia de la ampliación](../quality/TASK-009-011.md) y explicar Rojo → Verde, incluido el ensayo de canjes concurrentes. No es una certificación ISO ni una evaluación de madurez. |
| 9 | Demo en vivo | Entrar con Marina, acreditar una referencia propia, canjear un Espresso y comparar el saldo. Usar el guion de abajo. |
| 10 | Cierre | Resumir lo comprobado y abrir el [informe](FINAL_REPORT.md) o el [inventario](../project/ACADEMIC_DELIVERABLES.md). «Faltan rúbrica oficial, portada definitiva, aplicación autorizada de instrumentos y dictamen». |

## Guion de la demostración futura

1. **Preparar el entorno** con el [README](../../README.md#arranque-local); usar solo `127.0.0.1:5434` para PostgreSQL.
2. **Entrar como Marina** con `marina@example.com`. Registrar el saldo de partida del perfil; si ya se usó, tomar el valor actual y no reiniciar datos.
3. **Acreditar** una compra en **Compras → Pendientes**. La referencia, el importe y los puntos aparecen en el historial. Recargar para comprobar que la referencia ya no aparece en Pendientes.
4. **Canjear** un Espresso en **Recompensas**. Comparar el saldo real con el saldo posterior de la confirmación y comprobar los 50 puntos descontados.
5. **Cambiar de cuenta** y entrar con `ana@example.com`. Su actividad no debe mostrar las operaciones del perfil anterior.

## Si la demo en vivo no está disponible

Usar las [capturas reales de TASK-009/010/011](../quality/TASK-009-011.md#capturas) e identificarlas como evidencia de un ensayo aislado. [TASK-008](../quality/TASK-008_UI_UX.md#capturas) conserva las capturas del recorrido manual anterior.
