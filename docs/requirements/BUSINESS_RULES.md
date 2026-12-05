# Reglas de negocio propuestas

> **Referencia de Foundation.** Conserva propuestas previas. Para programar rige el [alcance vigente de la demo](../project/MVP_SCOPE.md).

Las cinco reglas están **pendientes de aprobación**. Los casos definidos no representan prácticas verificadas de la cafetería. Véanse los [requisitos](FUNCTIONAL_REQUIREMENTS.md) y la [trazabilidad](TRACEABILITY_MATRIX.md).

## RN-001 — Acumulación

Por cada $10 MXN completos de consumo elegible se otorga un punto. No se redondea hacia arriba ni se arrastran fracciones de puntos por compra.

```text
points = floor(eligible_amount / amount_per_point)
```

Usar `Decimal` en Python y `NUMERIC` en PostgreSQL. El backend determina los puntos; la tasa debe ser positiva. Las compras conservan importe elegible, tasa aplicada y puntos obtenidos; cambiar la tasa solo afecta compras futuras. La definición de consumo elegible queda pendiente de validación. **Estado: PROPOSED.**

## RN-002 — Registro único de compras

La compra debe estar pagada antes de registrarse. Cada referencia de compra es única y genera puntos a lo sumo una vez, incluso ante repeticiones o concurrencia; no registrar cobros en el sistema. **Estado: PROPOSED.**

## RN-003 — Canjes

Solo se confirma un canje con recompensa activa y disponible y saldo suficiente. No se permiten saldos negativos. El costo aplicado queda en el registro histórico aunque la recompensa cambie. El canje es presencial y lo confirma un empleado autorizado; el QR no concede autoridad. **Estado: PROPOSED.**

## RN-004 — Naturaleza de los puntos

Los puntos son personales, no transferibles, no intercambiables por dinero y sin vencimiento durante el MVP. Un descuento como recompensa no equivale a dinero ni a retiro de saldo. **Estado: PROPOSED.**

## RN-005 — Anulación de compras

Solo ADMIN puede anular una compra. Se mantiene la compra original, se cambia su estado y se registra un movimiento compensatorio por los puntos originales, incluido el registro de efecto cero si no hubo puntos acreditados, sin borrar historial. Si el saldo disponible es insuficiente, bloquear sin cambios hasta resolución administrativa; no se autoriza un saldo negativo como excepción. Una segunda solicitud no compensa de nuevo. **Estado: PROPOSED.**
