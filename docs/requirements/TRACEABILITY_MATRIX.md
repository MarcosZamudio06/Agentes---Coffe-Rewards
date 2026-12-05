# Matriz de trazabilidad inicial

> **Referencia de Foundation.** Conserva propuestas previas. Para programar rige el [alcance vigente de la demo](../project/MVP_SCOPE.md).

El origen común es CAFE-REWARDS-FOUNDATION-001. Los módulos M01–M08 están en el [MVP](../project/MVP_SCOPE.md); los casos CU son solo identificaciones en [casos de uso](use-cases/README.md); los CP están definidos en el [plan de calidad](../quality/QUALITY_FOUNDATION.md). Los enlaces son asignaciones propuestas de cobertura, no resultados ni aprobación. **Todas las pruebas enlazadas están NOT_EXECUTED.**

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
