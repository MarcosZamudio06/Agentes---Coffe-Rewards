# Registro inicial de riesgos

> **Referencia de Foundation.** Conserva propuestas previas. Para programar rige el [alcance vigente de la demo](../project/MVP_SCOPE.md).

Probabilidad e impacto son cualitativos y **provisionales**: baja, media, alta. Para priorizar multiplicar valores 1, 2 y 3: baja 1–2, media 3–4, alta 6–9. Estado inicial NOT_STARTED significa mitigación aún no verificada, no ausencia del riesgo. Responsable de cada fila pendiente de asignación.

| ID | Descripción | Probabilidad | Impacto | Prioridad | Mitigación prevista | Responsable | Estado |
|---|---|---|---|---|---|---|---|
| RISK-001 | Crecimiento hacia POS, ERP o varias sucursales. | Alta | Alta | Alta | Revisar exclusiones del MVP y exigir CR autorizado. | Pendiente | IN_PROGRESS |
| RISK-002 | Requisitos o reglas cambian durante desarrollo. | Alta | Media | Alta | Validar en levantamiento y rastrear cambios a reglas, pruebas y roadmap. | Pendiente | NOT_STARTED |
| RISK-003 | Retrasos por disponibilidad académica o del cliente. | Media | Alta | Alta | Priorizar flujos críticos, reservar revisiones y escalar impedimentos. | Pendiente | NOT_STARTED |
| RISK-004 | Dificultad de aprendizaje de FastAPI, SQL o modelado. | Media | Media | Media | Revisar ejemplos mínimos en fase autorizada, trabajo en pares y revisión técnica. | Pendiente | NOT_STARTED |
| RISK-005 | Consultas o restricciones PostgreSQL erróneas. | Media | Alta | Alta | Revisar SQL, datos ficticios y casos de integración con PostgreSQL real. | Pendiente | NOT_STARTED |
| RISK-006 | Inyección SQL por concatenación de valores externos. | Media | Alta | Alta | Parametrizar, validar entradas y revisar funciones de acceso a datos. | Pendiente | NOT_STARTED |
| RISK-007 | Accesos no autorizados a rutas u objetos de terceros. | Media | Alta | Alta | Permisos y propiedad en servidor, invalidación, CSRF y pruebas negativas. | Pendiente | NOT_STARTED |
| RISK-008 | Compra duplicada por reenvío o concurrencia. | Media | Alta | Alta | UNIQUE en referencia, transacción y verificación de efecto persistido. | Pendiente | NOT_STARTED |
| RISK-009 | Acreditación múltiple de la misma compra. | Media | Alta | Alta | Unicidad por origen, atomicidad y pruebas de repetición. | Pendiente | NOT_STARTED |
| RISK-010 | Canjes o anulaciones concurrentes provocan saldo negativo. | Media | Alta | Alta | Serializar escrituras sobre una fila estable; probar dos conexiones y reconciliar saldo. | Pendiente | NOT_STARTED |
| RISK-011 | Pérdida de información o respaldo no restaurable. | Baja | Alta | Media | Respaldo/restauración reproducible con datos ficticios y controles de integridad. | Pendiente | NOT_STARTED |
| RISK-012 | Cámara, permisos o contexto del navegador impiden lectura QR. | Alta | Media | Alta | Validar navegador/permiso, contexto seguro y alternativa autorizada. | Pendiente | NOT_STARTED |
| RISK-013 | Exposición de datos personales en QR, registros o evidencias. | Media | Alta | Alta | QR opaco, datos mínimos, evidencias depuradas y HTTPS cuando corresponda. | Pendiente | NOT_STARTED |
| RISK-014 | Falta de evidencias para la rúbrica. | Media | Alta | Alta | Registrar fuentes, estado real y trazabilidad en cada revisión. | Pendiente | NOT_STARTED |

## Estado observado al cierre documental

| Riesgo | Evidencia disponible y límite residual |
|---|---|
| RISK-001 | El alcance de demo y el congelamiento de TASK-007 limitan la expansión. Cualquier ampliación exige autorización; no incorporar POS o ERP. |
| RISK-002, RISK-003, RISK-014 | Los requisitos se clasificaron, los instrumentos están preparados y la evidencia del MVP fue integrada. Siguen pendientes rúbrica oficial, levantamiento real y dictamen. |
| RISK-005, RISK-008, RISK-009 | [La suite y el ensayo](../quality/VALIDATION_REPORT.md) comprobaron restricciones, rechazo de un duplicado, una única acreditación y reversión ante un fallo provocado. No se acredita prueba de concurrencia ni garantía operativa de producción. |
| RISK-006, RISK-007, RISK-010–RISK-013 | SQL parametrizado y datos ficticios limitan la exposición del riesgo en la demo. No hubo auditoría de seguridad, restauración ni pruebas de QR, canje, anulación o acceso por roles; no se declaran riesgos cerrados. |

Actualizar ante cambios relevantes. Cerrar cada riesgo solo con evidencia de mitigación suficiente o aceptación explícita del riesgo residual y responsable. La tabla de Foundation conserva su evaluación original.

## Ampliación CR-002

| ID | Riesgo residual | Probabilidad / impacto | Control del incremento | Seguimiento |
|---|---|---|---|---|
| RISK-015 | Reutilización o confirmaciones simultáneas del mismo QR. | Media / alta | Transición condicional en PostgreSQL, fecha y actor coherentes, confirmación después del commit. | DEV; CP-052–054, no mitiga la copia previa al primer uso. |
| RISK-016 | Clasificar historial sin evidencia o elegir un canje entre referencias ambiguas. | Baja / alta | Migración aborta ante duplicados; histórico no entregable, sin backfill de fecha o empleado. | DEV; CP-063–065; conciliación fuera de alcance. |
| RISK-017 | Confundir portador con titular o la confirmación interna con una auditoría de entrega física. | Media / media | Referencia sin datos personales, sesión de operador y guion de mostrador; comunicar los límites en la demo. | RP; no hay verificación de identidad, dispositivo ni control integral de fraude. |
| RISK-018 | Arrancar sobre esquema incompleto o aplicar DDL a la base equivocada. | Media / alta | Verificar host, puerto y base; aplicar 004 en transacción solo con autorización, sin resembrar; Pytest usa esquemas desechables. | DEV; seguir [arranque](../../README.md#arranque-local) y verificar antes de exponer. |

## Ampliación CR-003

| Riesgo | Control del incremento | Límite residual |
|---|---|---|
| RISK-012 · Permiso, cámara, navegador o contexto no compatible | Comprobar prerrequisitos, activar solo a solicitud, formularios manuales y mensajes recuperables. | Ensayar los equipos que se usarán en la exposición; la simulación no prueba hardware, controladores ni confianza HTTPS en móviles. |
| RISK-013 · Captura de imágenes o contenido ajeno | Decodificación local sin almacenamiento, envío exclusivo de referencia y CSRF; no interpretar URLs. | Las evidencias se obtienen con datos ficticios, sin personas ni fotogramas de una cámara física. |
| RISK-015 / RISK-017 · Repetición o falsa confianza en el portador | Bloqueo de detecciones duplicadas; consulta separada; confirmación explícita y transición atómica existente. | El QR copiado antes del primer uso no prueba identidad ni entrega física. |
| RISK-019 · Exposición por HTTPS de ensayo en red local | Demo por defecto en loopback; ensayo opcional y temporal solo en red privada autorizada, claves fuera de Git y PostgreSQL en loopback. | No es despliegue ni valida privacidad en producción. Cerrar el servidor de ensayo al terminar. |
