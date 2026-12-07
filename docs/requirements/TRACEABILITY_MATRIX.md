# Matriz de trazabilidad

Para programar rige el [alcance vigente de la demo](../project/MVP_SCOPE.md). La evidencia anterior y las tablas de Foundation se conservan como referencia histórica.

## Ampliación autorizada en revisión

| Tarea | Requisitos y reglas | Evidencia prevista para dictamen |
|---|---|---|
| TASK-009 | RNF-005 y RNF-006, solo presentación y navegación | [Capturas reales por tamaño y estado](../quality/TASK-009-011.md#capturas). No acredita QR ni accesibilidad certificada. |
| TASK-010 | RF-002/003, RF-006–009; RN-001/002/004 | [Pruebas HTTP/PostgreSQL](../../tests/test_perfiles.py): correo, cambio de sesión, datos propios, referencia, duplicado y reversión. |
| TASK-011 | RF-008, RF-010/011; RN-003/004 | [Verificación del canje](../quality/TASK-009-011.md#verificación): catálogo, saldo, idempotencia, persistencia y concurrencia. |

## Tramos del MVP verificados

| RF | Tramo implementado | Evidencia de TASK-006 | Estado |
|---|---|---|---|
| RF-006 | Registro de compra ya pagada para cliente identificado; rechazo de duplicado, importe inválido y cliente inexistente. | [Recorrido manual](../quality/VALIDATION_REPORT.md#recorrido-manual-e-inspección-visual): 303 para el registro, 409 para el duplicado, 422 para el importe inválido y 404 para el cliente inexistente. Pytest comprobó además el rechazo del POST directo para el cliente inexistente. | PASS |
| RF-007 | Cálculo en el servidor con tasa fija de 10 MXN por punto completo; registro de compra y acreditación en una transacción. | [Suite existente](../quality/VALIDATION_REPORT.md#suite-existente): 159 MXN → 15 puntos, 9 MXN → 0 puntos y reversión al fallar la acreditación. | PASS |
| RF-008 | Consulta del saldo de un cliente ficticio identificado por código. | [Recorrido manual](../quality/VALIDATION_REPORT.md#recorrido-manual-e-inspección-visual): saldo de 0 a 15, sin aumento tras el duplicado. | PASS |
| RF-009 | Historial de compras con fecha, referencia, importe y puntos acreditados. | [Recorrido manual y evidencia](../quality/VALIDATION_REPORT.md): historial conservado al volver a consultar y confirmado en PostgreSQL. | PASS |

Estos resultados no validan los requisitos completos de Foundation. La identificación manual no valida RF-005 (QR), y no se declara cobertura de autenticación, cobros, canjes, anulaciones, configuración de tasas ni requisitos no funcionales de producción.

## Referencia histórica de Foundation

El origen común es CAFE-REWARDS-FOUNDATION-001. Los módulos M01–M08 corresponden a esa línea base; los casos CU son solo identificaciones en [casos de uso](use-cases/README.md); los CP están definidos en el [plan de calidad histórico](../quality/QUALITY_FOUNDATION.md). Los enlaces de las tablas siguientes son asignaciones propuestas, no resultados ni aprobación. El estado histórico `NOT_EXECUTED` de los casos de Foundation no sustituye los resultados parciales del MVP indicados arriba.

## Requisitos funcionales

| RF | Módulos | CU | RN relacionadas | CP previstos |
|---|---|---|---|---|
| RF-001 | M01, M02 | CU-001 | — | CP-001, CP-009, CP-022 |
| RF-002 | M01 | CU-002 | — | CP-002, CP-010, CP-022 |
| RF-003 | M01, M02, M08 | CU-002, CU-003, CU-004, CU-005, CU-006, CU-007, CU-008 | RN-004, RN-005 | CP-003, CP-010, CP-016, CP-027 |
| RF-004 | M02, M03 | CU-004 | — | CP-012, CP-027 |
| RF-005 | M03 | CU-003, CU-005 | — | CP-013, CP-020, CP-027 |
| RF-006 | M04, M05 | CU-003 | RN-002 | CP-004, CP-005, CP-014, CP-023, CP-024 |
| RF-007 | M05 | CU-003 | RN-001, RN-002 | CP-004, CP-005, CP-014, CP-019, CP-024 |
| RF-008 | M02, M05 | CU-004, CU-005 | RN-003, RN-004, RN-005 | CP-003, CP-011, CP-014, CP-029 |
| RF-009 | M02, M04, M05 | CU-004 | RN-004, RN-005 | CP-003, CP-008, CP-011, CP-029 |
| RF-010 | M06 | CU-005 | RN-003 | CP-011, CP-015 |
| RF-011 | M05, M07 | CU-005 | RN-003, RN-004 | CP-006, CP-007, CP-015, CP-020, CP-023, CP-024, CP-029 |
| RF-012 | M06, M08 | CU-006 | RN-003 | CP-006, CP-015, CP-016 |
| RF-013 | M05, M08 | CU-006 | RN-001 | CP-004, CP-016, CP-019 |
| RF-014 | M01, M08 | CU-007 | — | CP-003, CP-016 |
| RF-015 | M04, M05, M07, M08 | CU-008 | RN-005 | CP-003, CP-008, CP-016, CP-021, CP-023, CP-024 |

## Requisitos no funcionales

| RNF | Ámbito verificable | CP previstos |
|---|---|---|
| RNF-001 | RF-006, RF-008, RF-011 | CP-025 |
| RNF-002 | RF-001, RF-002, RF-014 | CP-001, CP-002, CP-022 |
| RNF-003 | RF-003 y operaciones protegidas de los demás RF | CP-003, CP-010, CP-016 |
| RNF-004 | RF-005, RF-006 | CP-014, CP-028 |
| RNF-005 | Presentación y QR | CP-013, CP-017 |
| RNF-006 | Presentación y navegación | CP-017 |
| RNF-007 | RF-006, RF-007, RF-011, RF-015 | CP-004, CP-005, CP-006, CP-007, CP-008, CP-023, CP-024 |
| RNF-008 | Datos persistidos y recuperación | CP-018 |
| RNF-009 | Lógica crítica de puntos y canjes | CP-019, CP-020, CP-021, CP-026 |
| RNF-010 | RF-003, RF-004, RF-005 y transporte | CP-003, CP-012, CP-013, CP-027 |

**Criterio de mantenimiento:** enlazar posteriormente cada fila a hallazgos reales ENT/ENC cuando proceda, criterio, revisión del código, evidencia y resultado. Ante un CR aprobado, actualizar requisito afectado, CU, diseño y CP; conservar los identificadores y la versión anterior en el historial.
