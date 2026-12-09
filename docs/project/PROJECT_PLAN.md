# Plan del proyecto — Café Rewards

**Propósito:** entregar y defender un MVP académico local de fidelización, con requisitos, modelos, comportamiento y pruebas coherentes. Se conserva el alcance de una sucursal y datos ficticios: compra externa acreditable, saldo, historial, catálogo, canje autónomo y registro de entrega de recompensas. Se excluyen cobro, POS, almacenamiento de credenciales reales, operación comercial y despliegue. El plan no sustituye el [alcance vigente](MVP_SCOPE.md) ni acredita la aprobación docente.

## Línea base y reconstrucción

El [roadmap](ROADMAP.md) y el [plan de ocho fases de Foundation](FOUNDATION_REPORT.md) ordenaban el trabajo por resultados; no se encontraron fechas comprometidas, capacidad histórica, horas registradas ni una línea base de esfuerzo. Por ello la **variación plan–ejecución histórica no es calculable**. Los siguientes cortes identifican cuándo ya existía evidencia, no cuándo comenzó o terminó el trabajo.

| Fecha local del corte Git | Evidencia | Hitos y límite |
|---|---|---|
| 2026-12-05, **c125bc5** | [Alcance](MVP_SCOPE.md), [acta](PROJECT_CHARTER.md), [SRS](../requirements/SRS.md), [arquitectura](../architecture/ARCHITECTURE.md) y arranque de TASK-005 en el primer commit. | Línea base documental propuesta, diseño inicial e interfaz inicial. El planteamiento es verificable; no equivale a validación de requisitos con la cafetería. |
| 2026-12-06, **753f3a4** | Esquema SQL, [modelos](../modeling/README.md), [informe TASK-006](../quality/VALIDATION_REPORT.md) e [informe integrado](../academic/FINAL_REPORT.md). El ensayo de TASK-006 conserva la referencia ENSAYO-T006-20261205-R1; la fecha Git identifica el corte que contiene el informe. | Modelado integrado, núcleo funcional, persistencia validada históricamente, interfaz demostrada, pruebas funcionales y expediente TASK-007 preparado. Los resultados no prueban las nuevas correcciones. |
| 2026-12-06, **9d1d1f8** | Código, migraciones y [evidencias TASK-009/010/011](../quality/TASK-009-011.md). | Perfiles, referencias y catálogo/canje ampliados. Seguían en revisión; el canje histórico del cliente no satisface la confirmación exigida por RF-011. |

## EDT y estimación PERT

**O**, **M** y **P** son horas-persona optimistas, más probables y pesimistas; cada fila es un paquete de trabajo. El esfuerzo esperado es **E = (O + 4M + P) / 6**. La estimación es por juicio técnico: el escenario optimista reutiliza los artefactos y el entorno local; el probable incluye una vuelta de revisión; el pesimista incluye retrabajo técnico, no esperas externas. Ejemplo: R2 = (3 + 4×5 + 10) / 6 = 5,50 h-persona. Se suman valores sin redondear. Las dependencias son del producto de trabajo descrito, no certifican una secuencia de ejecución histórica.

Roles por proponer o confirmar: **DEV** ejecuta y prepara evidencia; **ARQ** realiza revisión técnica/arquitectónica; **RP** es responsable del proyecto y autoriza alcance/entrega. El docente evalúa y la cafetería valida necesidades; no se les imputan horas. Recursos: una estación de trabajo, repositorio local, Python/FastAPI/Jinja2/Tailwind, PostgreSQL local, datos ficticios y esquemas de prueba desechables.

| ID · paquete | Evidencia/resultado | Predecesores | Rol | O | M | P | E | Estado |
|---|---|---|---|---:|---:|---:|---:|---|
| I1 · Inicio y planificación | Acta, alcance y roadmap de Foundation. | — | RP | 1 | 2 | 3 | 2,00 | Retrospectivo: documentado. |
| I2 · Levantamiento | [Guion ENT-001](../requirements/elicitation/INTERVIEW.md) e [instrumento ENC-001](../requirements/elicitation/SURVEY.md). | I1 | RP | 1 | 2 | 3 | 2,00 | Retrospectivo: instrumentos; aplicación externa pendiente. |
| I3 · Análisis de requisitos | SRS, reglas, casos y matriz preliminar. | I2 | DEV | 1 | 3 | 5 | 3,00 | Retrospectivo: propuesta, no aprobación externa. |
| D1 · Modelado UML y BPMN | Casos de uso, clases, dominio, procesos y BPMN de TASK-003/007. | I3 | DEV | 2 | 4 | 6 | 4,00 | Retrospectivo: modelos presentados, no AS-IS observado. |
| D2 · Diseño arquitectónico | Monolito local y restricciones de stack. | I3 | ARQ | 1 | 3 | 5 | 3,00 | Retrospectivo: diseño documentado. |
| D3 · Diseño de base de datos | [Esquema mínimo](../../sql/esquema.sql), TASK-004. | D2 | DEV | 1 | 2 | 3 | 2,00 | Retrospectivo: esquema verificado históricamente. |
| C1 · Arranque del núcleo | TASK-005, primera ruta funcional y primera prueba. | D2 | DEV | 1 | 2 | 3 | 2,00 | Retrospectivo: aceptado. |
| C2 · Desarrollo de interfaces | TASK-008/009, adaptación móvil e interfaz del cliente. | C1, C4 | DEV | 2 | 5 | 8 | 5,00 | Retrospectivo: revisión visual pendiente. |
| C3 · Gestión de compras | HU-002 y TASK-010: registro y referencias propias. | C1, D3 | DEV | 2 | 4 | 6 | 4,00 | Retrospectivo: recorridos demostrados; evidencia de pago pendiente en el candidato evaluado. |
| C4 · Gestión de puntos | HU-002: cálculo, movimientos, saldo e historial. | C3 | DEV | 2 | 5 | 8 | 5,00 | Retrospectivo: persistencia verificada. |
| C5 · Recompensas y canje | TASK-011, catálogo y canje transaccional. | C2, C4 | DEV | 2 | 4 | 6 | 4,00 | Retrospectivo: versión previa a la corrección de autoridad. |
| V1 · Pruebas funcionales y de integración | TASK-006 y regresiones/capturas TASK-009/010/011. | C2, C4, C5 | DEV | 2 | 4 | 6 | 4,00 | Retrospectivo: resultados históricos, no del candidato corregido. |
| V2 · Integración documental | Informe, modelos, guía y pendientes de entrega TASK-007; actualización para ampliación. | D1, V1 | DEV | 2 | 4 | 6 | 4,00 | Retrospectivo: integrado, no dictaminado. |
| R1 · Diagnóstico y reconciliación | Hallazgos, trazabilidad, fichas y modelos sincronizados; OBS-001. | V2 | DEV | 2 | 3 | 6 | 3,33 | Prospectivo: consultar evidencia de remediación. |
| R2 · Corrección técnica | Pago acreditable solo con evidencia interna, canje autorizado y separación SQL; OBS-003/006. | R1 | DEV | 3 | 5 | 10 | 5,50 | Prospectivo: consultar evidencia de remediación. |
| R3 · Verificación y expediente | Casos/evidencia de pruebas, método, plan e informe actualizado; OBS-002/004/005. | R2 | DEV | 2 | 4 | 8 | 4,33 | Prospectivo: consultar evidencia de remediación. |
| R4 · Revisión técnica final | Relectura del candidato, trazabilidad y resultados; decisión explícita de revisión. | R3 | ARQ | 1 | 2 | 5 | 2,33 | Prospectivo: no presupone aprobación. |
| E1 · Preparación de entrega académica | Preparar exposición y remitir solo con autorización del responsable. | R4 | RP | 1 | 2 | 5 | 2,33 | Prospectivo: autorización y fecha no comprometidas. |

| Fase | Esfuerzo esperado | Naturaleza |
|---|---:|---|
| Inicio y requisitos (I1–I3) | 7,00 h-persona | Reestimación retrospectiva. |
| Diseño (D1–D3) | 9,00 h-persona | Reestimación retrospectiva. |
| Construcción (C1–C5) | 20,00 h-persona | Reestimación retrospectiva. |
| Validación e integración (V1–V2) | 8,00 h-persona | Reestimación retrospectiva. |
| **Subtotal retrospectivo** | **44,00 h-persona** | No son horas trabajadas. |
| Remediación y revisión (R1–R4) | 15,50 h-persona | Estimación prospectiva desde el encargo de remediación. |
| Preparación de entrega (E1) | 2,33 h-persona | Estimación prospectiva; no incluye esperas de aprobación. |
| **Subtotal prospectivo** | **17,83 h-persona** | Cinco jornadas en el escenario de capacidad indicado. |
| **Total de referencia** | **61,83 h-persona** | Suma de estimaciones de naturalezas distintas; no es un consumo ni un compromiso. |

## Cronograma prospectivo (Gantt relativo)

Escenario de capacidad: **una persona equivalente, 4 h efectivas por día hábil**, 20 h en cinco días. Los roles no suponen tres personas disponibles simultáneamente. D1 es el primer día hábil habilitado tras el encargo; D2–D5 son días hábiles sucesivos. Dos barras en el mismo día representan tramos secuenciales, no solapamiento; duración en jornadas equivalentes = esfuerzo / 4. Con **17,83 / 4 = 4,46 jornadas equivalentes**, se necesita usar parte del quinto día. Si no se confirma la disponibilidad de revisión o autorización, se desplaza E1; no se fuerza una fecha docente.

| Actividad · dependencia | Inicio | Fin | Jornadas eq. | D1 | D2 | D3 | D4 | D5 | Hito/avance verificable |
|---|---|---|---:|:--:|:--:|:--:|:--:|:--:|---|
| R1 · V2 | D1 | D1 | 0,83 | ■ | | | | | Registro de hallazgos y relaciones resueltas. |
| R2 · R1 | D1 | D3 | 1,38 | ■ | ■ | ■ | | | Flujo de pago/canje y transacciones reproducibles. |
| R3 · R2 | D3 | D4 | 1,08 | | | ■ | ■ | | Correcciones documentadas y dictamen técnico de pruebas, con límites. |
| R4 · R3 | D4 | D4 | 0,58 | | | | ■ | | Revisión final registrada; puede dejar observaciones abiertas. |
| E1 · R4 | D4 | D5 | 0,58 | | | | ■ | ■ | Expediente y exposición preparados; entrega sujeta a autorización. |

La revisión docente, aplicación de instrumentos y validación con la cafetería son **hitos externos sin fecha ni esfuerzo comprometidos**; véase el [inventario de entregables](ACADEMIC_DELIVERABLES.md). El estado efectivo por paquete debe leerse en el [backlog](../management/BACKLOG.md), en el [registro de cambios](../management/CHANGE_LOG.md) y en los informes de ejecución; las barras no son porcentajes de avance.

## Seguimiento, riesgos y cierre

- Al terminar cada paquete, registrar fecha real, responsable, resultado, evidencia y desvío conocido. Reestimar esfuerzo restante si cambia una dependencia o se consume la capacidad; no corregir retroactivamente la reconstrucción.
- PostgreSQL no disponible: conservar el impedimento, no declarar integraciones aprobadas y reprogramar su ejecución sobre esquemas desechables. Pérdida o contaminación de datos: migración incremental, sin modificar la demo como parte de la verificación. Deriva documental: comparar tablas y relaciones con la matriz canónica. Véase el [registro de riesgos](../management/RISK_REGISTER.md).
- Registrar defectos que restauran requisitos y solicitudes que los cambian por separado. Obtener autorización antes de alterar la línea base o el stack; enlazar cada decisión a artefactos y pruebas. Las observaciones docentes no crean por sí solas una aprobación de alcance.
- Cierre técnico: coherencia del expediente, pruebas reproducibles y resultados registrados, datos previos preservados, reproducción documentada y límites visibles. Cierre académico: completar evidencias exigidas y registrar el dictamen del docente; un cierre técnico local no lo sustituye.

## Ampliación posterior CR-002

Registro: **09/12/2026**. Los hitos anteriores no cambian. Escenario prospectivo: una persona equivalente, 4 h efectivas por día hábil. D1 es el primer día hábil autorizado del incremento, no una fecha histórica. Las actividades de un mismo día no presuponen ejecución paralela. El arquitecto revisa tras la verificación, sin fecha comprometida.

| Paquete | Depende de | Estimación | Ventana relativa | Resultado |
|---|---|---:|---|---|
| VQ1 · Análisis y solicitud | CR-001 | 2 h | D1 | CR-002, alcance e IDs |
| VQ2 · Migración | VQ1 | 2 h | D1 | 004 incremental, repetición e histórico |
| VQ3 · Backend | VQ1–VQ2 | 3 h | D2 | Lectura y transición con sesión/CSRF |
| VQ4 · Interfaz de empleado | VQ3 | 2 h | D2–D3 | Consulta y confirmación diferenciadas |
| VQ5 · Interfaz de cliente | VQ3 | 2 h | D3 | Comprobante e historial actualizados |
| VQ6 · Pruebas | VQ2–VQ5 | 4 h | D3–D4 | Integración, migración y concurrencia |
| VQ7 · Documentación y modelos | VQ1, VQ3–VQ5 | 5 h | D4–D5 | Tablas 16/17, BPMN y expediente |
| VQ8 · Verificación final | VQ6–VQ7 | 3 h | D6 | Chromium, matriz AC y dossier para revisión |
| **Total prospectivo** | | **23 h-persona** | **6 días relativos** | Horas ejecutadas no registradas. |

La [evidencia de CR-002](../quality/REDEMPTION_VALIDATION.md) indica qué se ejecutó y el estado real. El tiempo de Pytest no se imputa como horas de trabajo.

## Ampliación posterior CR-003

Estimación prospectiva de 14 h-persona; no se imputan horas de ejecución. Los paquetes no modifican las fechas ni el dictamen de los incrementos anteriores.

| Paquete | Estimación | Resultado esperado |
|---|---:|---|
| QC1 · Requisitos y evaluación | 2 h | CR-003, RF-016/CU-009 y decisión del decodificador local. |
| QC2 · Captura y accesibilidad | 4 h | Escaneo, alternativa manual y verificación existente; sin migración. |
| QC3 · Verificación aislada | 5 h | Regresión, navegador, matriz AC y limitaciones de dispositivos. |
| QC4 · Evidencia y exposición | 3 h | Modelos actualizados, guía de ensayo y entrega para revisión arquitectónica. |

El [informe de verificación](../quality/QR_CAMERA_SCANNER.md) determina el estado efectivo, no esta estimación.
