# Café Rewards — Guía de exposición

Presentar un recorrido verificable: **pago atestado → acreditación → canje autónomo → QR → validación → entrega única**. Esta guía no registra una exposición ya realizada.

## Propuesta de 10 diapositivas

| N.º | Tema | Qué mostrar y qué decir |
|---:|---|---|
| 1 | Portada | Completar los datos institucionales antes de exponer. «Café Rewards demuestra un programa local de puntos con datos ficticios». |
| 2 | Problema y objetivo | Mostrar la pregunta de la entrega: cómo explicar un saldo e impedir que una referencia vuelva a acreditar puntos. «Es una necesidad del encargo, no una observación de campo». |
| 3 | Alcance y límites | Mostrar el [alcance vigente](../project/MVP_SCOPE.md). «El correo solo identifica un perfil ficticio. No se cobra ni se gestiona un pedido; registrar la entrega de una recompensa no verifica la identidad del portador». |
| 4 | Requisitos y levantamiento | Mostrar la [trazabilidad](../requirements/TRACEABILITY_MATRIX.md) y los criterios RF-006, RF-011 y RF-016 y sus casos. «Entrevista y encuesta están preparadas, pero todavía no se aplicaron». |
| 5 | Procesos y diseño conceptual | Mostrar el [proceso AS-IS/TO-BE](../modeling/processes/procesos.svg) y, de ser útil, [BPMN-002](../modeling/bpmn/BPMN-002.svg). «El AS-IS es hipotético; el TO-BE describe el flujo propuesto de la demo». |
| 6 | Arquitectura y datos | Mostrar la [arquitectura](../modeling/arquitectura.svg) y el [ER físico ampliado](../modeling/entidad-relacion.svg). «FastAPI y PostgreSQL corren en el equipo local; el saldo se deriva de los movimientos». |
| 7 | Acreditación e integridad | Mostrar la [secuencia](../modeling/secuencia-compra.svg). «Compra y movimiento se confirman juntos o se revierten juntos. La referencia única impide otro registro». |
| 8 | Método y resultados | Mostrar la [evidencia de CR-003](../quality/QR_CAMERA_SCANNER.md) y explicar la diferencia entre video simulado y cámara física. [CR-002](../quality/REDEMPTION_VALIDATION.md) conserva la evidencia de unicidad y concurrencia. No es una certificación ISO ni una evaluación de madurez. |
| 9 | Demo en vivo | Entrar con Marina, canjear un Espresso, verificar el QR en mostrador y mostrar el rechazo de reutilización. Usar el guion de abajo. |
| 10 | Cierre | Resumir lo comprobado y abrir el [informe](FINAL_REPORT.md) o el [inventario](../project/ACADEMIC_DELIVERABLES.md). «Faltan rúbrica oficial, portada definitiva, aplicación autorizada de instrumentos y dictamen». |

## Guion de la demostración futura

1. **Preparar el entorno** con el [README](../../README.md#arranque-local); conservar datos y aplicar la migración solo en el destino autorizado.
2. **Entrar como Marina** con `marina@example.com` y registrar su saldo inicial. Usar otro perfil de navegador para el empleado ficticio.
3. Para exponer la entrega con **230 puntos de semilla**, dejar intactas las compras. En Recompensas, elegir un **Espresso (50 puntos)**, revisar y confirmar como cliente. El saldo baja a **180**; queda un QR pendiente de entrega.
4. Como empleado, abrir **Recompensas**, pulsar **Escanear QR**, conceder permiso y colocar el comprobante dentro del recuadro. La vista previa se cierra al detectar el código; mostrar los datos devueltos por el servidor. Si no hay cámara compatible o permiso, pegar la referencia y pulsar **Verificar código**. Confirmar entrega solo si está pendiente; entregar el producto únicamente al ver el aviso de registro.
5. **Recargar el historial** del cliente: estado Entregado, fecha, mismo QR histórico y saldo **180**. Pulsar **Escanear otro QR** y volver a presentar el mismo comprobante como empleado: comprobante ya utilizado, sin botón de confirmación.
6. Para mostrar **RF-006**, usar una referencia separada después del ensayo de entrega: atestar la compra externa por `$159` y acreditar como titular; esto suma 15 puntos. Cambiar a `ana@example.com` demuestra que no se exponen las operaciones de Marina.

## Si la demo en vivo no está disponible

Consultar el [arranque y la preparación de cámara](../../README.md) antes de exponer. No usar HTTP con una IP privada para esperar acceso a la cámara del teléfono. Si la cámara no se puede utilizar, ejecutar el método manual y mostrar las [capturas CR-003](../quality/QR_CAMERA_SCANNER.md) identificando su modalidad. Las [capturas de CR-002](../quality/REDEMPTION_VALIDATION.md#evidencias-de-navegador) son el antecedente manual. La [remediación](../quality/ACADEMIC_REMEDIATION.md) conserva el recorrido histórico con aprobación; no presentarlo como vigente.
