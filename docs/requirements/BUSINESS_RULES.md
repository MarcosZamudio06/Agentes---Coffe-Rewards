# Reglas de negocio propuestas

> **Referencia de Foundation.** Conserva propuestas previas. Para programar rige el [alcance vigente de la demo](../project/MVP_SCOPE.md).

Las cinco reglas están **pendientes de aprobación**. Los casos definidos no representan prácticas verificadas de la cafetería. Véanse los [requisitos](FUNCTIONAL_REQUIREMENTS.md) y la [trazabilidad](TRACEABILITY_MATRIX.md).

| Regla | Ámbito | Aplicación en la demo y límite |
|---|---|---|
| RN-001 | Tramo del MVP verificado | Tasa fija de un punto cada 10 MXN completos, sin redondeo al alza. La elegibilidad y la política comercial no se confirmaron. |
| RN-002 | Tramo corregido · DEF-001 | Una referencia precargada pertenece a un solo cliente y determina el importe. La acreditación exige fecha y operador de la atestación interna de pago; consumo y crédito se confirman juntos. |
| RN-003 | Autorizado · CR-001 | Canje directo por el cliente de la sesión si la recompensa está activa y tiene saldo suficiente. El costo real se valida antes de descontarlo una sola vez y emitir el comprobante. |
| RN-004 | Tramo ampliado · TASK-011 | El saldo suma créditos y débitos del cliente de la sesión; los puntos no se transfieren, monetizan ni vencen. Esto no verifica una política comercial. |
| RN-005 | Ampliación futura | No hay anulación ni compensación de compras confirmadas. El rollback verificado ante un fallo de acreditación no es una anulación. |

La evidencia aplicable a la demo está en el [acta de remediación](../quality/ACADEMIC_REMEDIATION.md) y en el [informe histórico](../quality/VALIDATION_REPORT.md). Las formulaciones que siguen conservan la propuesta conceptual de Foundation.

## RN-001 — Acumulación

Por cada $10 MXN completos de consumo elegible se otorga un punto. No se redondea hacia arriba ni se arrastran fracciones de puntos por compra.

```text
points = floor(eligible_amount / amount_per_point)
```

Usar `Decimal` en Python y `NUMERIC` en PostgreSQL. El backend determina los puntos; la tasa debe ser positiva. Las compras conservan importe elegible, tasa aplicada y puntos obtenidos; cambiar la tasa solo afecta compras futuras. La definición de consumo elegible queda pendiente de validación. **Estado: PROPOSED.**

## RN-002 — Registro único de compras

La compra debe estar pagada antes de registrarse. Cada referencia de compra es única y genera puntos a lo sumo una vez, incluso ante repeticiones o concurrencia; no registrar cobros en el sistema. **Estado: PROPOSED.**

## RN-003 — Canjes

El cliente de la sesión puede canjear directamente una recompensa activa y disponible con saldo suficiente, sin aprobación del empleado. El backend determina el costo, registra un único débito con su canje y genera el comprobante después de confirmar. No se admite saldo negativo. El costo aplicado no cambia retroactivamente y un precio modificado exige reconfirmación. El QR no autoriza entregas ni operaciones. [CR-001](../management/CR-001.md) sustituye la regla anterior para los nuevos canjes; no reescribe su historial.

## RN-004 — Naturaleza de los puntos

Los puntos son personales, no transferibles, no intercambiables por dinero y sin vencimiento durante el MVP. Un descuento como recompensa no equivale a dinero ni a retiro de saldo. **Estado: PROPOSED.**

## RN-005 — Anulación de compras

Solo ADMIN puede anular una compra. Se mantiene la compra original, se cambia su estado y se registra un movimiento compensatorio por los puntos originales, incluido el registro de efecto cero si no hubo puntos acreditados, sin borrar historial. Si el saldo disponible es insuficiente, bloquear sin cambios hasta resolución administrativa; no se autoriza un saldo negativo como excepción. Una segunda solicitud no compensa de nuevo. **Estado: PROPOSED.**
