# CAFE-REWARDS-ACADEMIC-REMEDIATION-001

**Estado: en revisión académica.** Remediación registrada el 7 de diciembre de 2026. Base de comparación local: `main`, `9d1d1f8`, más trabajo previo sin commit del comprobante QR. La aprobación del docente y la validación de requisitos con la cafetería no forman parte de esta ejecución.

## Diagnóstico y corrección

| Observación | Hallazgo y causa | Corrección y evidencia |
|---|---|---|
| OBS-001 · UML y trazabilidad | Las fichas y la matriz no distinguían por igual realización, dependencia y consulta. En la observación docente, cinco pares divergían entre las Tablas 16 y 17. Ni el informe Markdown inicial ni la síntesis PDF local disponible contienen esas tablas numeradas; no se tuvo acceso al ejemplar original evaluado. | [Matriz canónica y justificación de cada par](../requirements/TRACEABILITY_MATRIX.md), [fichas](../requirements/use-cases/README.md), [Tablas 16 y 17 reconstruidas](../academic/FINAL_REPORT.md) y [diagramas](../modeling/README.md). |
| OBS-002 · Cronograma y esfuerzo | El roadmap ordenaba fases y dependencias, pero no mostraba ventanas ni esfuerzo registrado. Las fechas de Git prueban cortes, no horas trabajadas. | [Plan con EDT, PERT, hitos, dependencias y calendario](../project/PROJECT_PLAN.md); distingue cortes históricos, estimación retrospectiva y proyección. |
| OBS-003 · RF-006 CA1 y RF-011 CA4 | La precarga de una referencia se trataba como si probara un pago. La confirmación de cliente escribía directamente el canje y su débito. | [DEF-001 y DEF-002](../management/CHANGE_LOG.md): evidencia interna de pago y confirmación exclusiva por un operador autenticado; no se cambió el criterio para justificar el código anterior. |
| OBS-004 · Metodología | La evidencia mostraba cortes y pruebas primero, pero la selección no se justificaba frente a otras metodologías. | [Comparación de Cascada, Espiral, Scrum, XP e incremental](../project/DEVELOPMENT_METHODOLOGY.md) contrastada con el expediente. |
| OBS-005 · Casos de prueba | El plan vigente enumeraba comprobaciones, no fichas sistemáticas con entradas, procedimientos y resultados. | [CP-031–CP-040](QUALITY_PLAN.md) y acta de ejecución siguiente; Foundation permanece como antecedente, no como prueba nueva. |
| OBS-006 · Capas | Las funciones que calculaban o decidían también ejecutaban SQL en los módulos de reglas. | [Límites, dependencias y atomicidad](../architecture/ARCHITECTURE.md): rutas y plantillas, servicios que toman decisiones y funciones de persistencia parametrizada. |

## Evidencia de ejecución

Entorno: macOS, Python 3.14, PostgreSQL 17.12 en loopback, base autorizada `cafe_rewards_test`; esquemas desechables. No se escribió en `cafe_rewards`.

| Ejecución | Resultado observado |
|---|---|
| Línea base, `python -m pytest -q -p no:cacheprovider` | **40 aprobadas**, 1 advertencia de deprecación de TestClient; sin omisiones. |
| RED · `test_referencia_sin_pago_no_crea_compra_ni_credito` | **Falló por la causa esperada:** HTTP 303 cuando la compra sin evidencia debía rechazar con 409. |
| RED · `test_solicitud_pendiente_no_debita_ni_emite_comprobante` | **Falló por la causa esperada:** una solicitud creó un canje de 50 y un movimiento de −50. |
| RED de revisión · CP-040 | **Dos fallos esperados:** la pantalla anunciaba éxito sin un canje persistido o sin atestación de pago. No fue un fallo de escritura. |


| Comprobación final | Resultado obtenido |
|---|---|
| Suite completa · `python -B -m pytest -r a -o console_output_style=count -p no:cacheprovider` con `CAFE_TEST_DATABASE_URL` | **54/54 PASS**, 0 omitidas, 2,10 s; una advertencia de deprecación preexistente de Starlette/AnyIO, no un fallo. Incluye las cuatro parametrizaciones RED anteriores, corregidas. |
| CP-031–032 · pago y compra | Sin atestación HTTP 409, sin compra o crédito. El operador deja fecha y actor; tras acreditar $159 se guardan compra y +15 una vez. El duplicado, el importe inválido y el fallo controlado no dejan escrituras parciales. |
| CP-033–034 · autorización y repetición | Una solicitud pendiente conserva saldo y no emite QR. Cliente, anónimo y CSRF inválido reciben 403 al intentar confirmar. Autorización válida produce un solo débito (−50); repetir devuelve el resultado anterior y el QR queda visible al titular. |
| CP-035–036 · condiciones, concurrencia y rollback | Saldo corto, recompensa inactiva y costo cambiado rechazan la confirmación. Dos confirmaciones concurrentes para 150 sobre saldo de 230 resultan en 303 y 409; queda un débito y saldo 80. Un fallo del débito revierte el conjunto. |
| CP-037 · migración | 003 aplicada dos veces en un esquema previo; se conservaron 100 compras, 100 referencias, 1 canje y 101 movimientos del fixture, sin atestaciones o solicitudes retroactivas. |
| CP-038 · expediente | 2 pruebas documentales aprobadas en la suite. 11 archivos SVG/BPMN bien formados; verificación de referencias, casos de uso y proyecciones RF–CU. |
| CP-039 · navegador real | Chromium 156, cliente a 390 × 844 y empleado a 1280 × 900. Dos sesiones: 230 → 245 al acreditar → 245 al solicitar sin QR → 195 al autorizar, con comprobante. Sin desborde horizontal ni errores JavaScript en el recorrido. Una conexión independiente comprobó una acreditación +15 y un débito autorizado −50. |
| CP-040 · resultado de empleado | La pantalla no anuncia éxito sin una confirmación en PostgreSQL; en el recorrido real ambos avisos aparecen tras releer su evidencia. |
| Limpieza de pruebas | 0 esquemas con prefijo `cafe_prueba_` al finalizar. La migración no fue aplicada a la base demo. |

**Capturas del ensayo:** [solicitud pendiente](academic-remediation/01-solicitud-pendiente-390.png), [confirmación del empleado](academic-remediation/02-confirmacion-empleado-1280.png), [comprobante confirmado](academic-remediation/03-comprobante-confirmado-390.png). Son perfiles ficticios e ilustran ese recorrido, no una auditoría de accesibilidad ni una aprobación visual independiente.

## Preservación y límites

- No se modifica la semántica del QR histórico: es referencia de un comprobante, nunca autoridad.
- El estado pendiente no reserva ni gasta puntos. Un fallo al confirmar no marca la solicitud como ejecutada; si cambia el costo, el cliente puede presentar una nueva solicitud por el costo vigente.
- Una atestación es evidencia interna sobre un pago supuesto fuera del sistema, no un recibo bancario. Los registros anteriores se conservan sin backfill.
- La reversión del código y la del esquema son decisiones separadas. No borrar tablas ni columnas con datos. Volver a ejecutar el código anterior reabre las dos desviaciones: no usar esa versión sobre la base vigente para operar la demo. La evidencia QR anterior permanece como historial del proyecto.
- No se afirma aprobación docente, cotejo del ejemplar original evaluado, cobertura de todo Foundation, calidad de producción, CI remoto ni validación en dispositivo físico.
