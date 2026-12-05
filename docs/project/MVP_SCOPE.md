# Alcance vigente de la demostración

Una sola sucursal, datos ficticios y una aplicación local. La persona que expone representa al empleado; identifica un cliente precargado por código de demostración, registra una compra ya pagada y verifica su saldo e historial. El cliente es un registro de demostración: no necesita cuenta propia en este alcance.

## Actores

- **Demo vigente:** la persona que expone actúa como empleado; el cliente es un registro ficticio, sin sesión propia.
- **Foundation:** planteó cliente, empleado y administrador como roles autenticados. Solo se retoma esa separación si la rúbrica la exige y se aprueba el cambio.

## Criterios de aceptación

| Paso | Evidencia esperada |
|---|---|
| Identificar cliente | Seleccionar un cliente ficticio por código; un código desconocido no permite registrar la compra. |
| Registrar compra | Introducir referencia no vacía y única e importe positivo; no se procesa el pago. |
| Acreditar puntos | Cada $10 MXN completos del importe de demostración dan 1 punto. Ejemplo: $159 MXN dan 15 puntos. El servidor calcula los puntos; la compra y su acreditación se confirman juntas. |
| Consultar resultado | Mostrar saldo e historial del cliente seleccionado. Los datos persisten después de recargar la página. |
| Rechazar duplicados | Volver a enviar la misma referencia no crea otra compra ni suma puntos. |

Los criterios aplican al tramo de demostración de **RF-006–RF-009** y a **RN-001, RN-002 y RN-004**. La identificación manual no se reporta como cumplimiento del QR de RF-005. La tasa y el origen de la referencia son supuestos de demostración, no acuerdos con la cafetería.

## Fuera de esta entrega

Registro público, acceso multirol, QR y cámara, administración, reportes, anulaciones, despliegues y sistemas de pago. Un canje sencillo se añade solo si lo requiere la rúbrica y el responsable lo autoriza; nunca sustituye el recorrido principal.

El [inventario académico](ACADEMIC_DELIVERABLES.md) conserva los entregables candidatos; no sustituye la rúbrica oficial. No declarar cumplida la rúbrica ni presentar instrumentos o supuestos como evidencia real.
