# Café Rewards — Informe final académico

## 1. Portada provisional

**Proyecto:** Café Rewards — demostración local de fidelización para una cafetería.  
**Estado:** expediente actualizado para CR-003; [verificación y estado del escáner](../quality/QR_CAMERA_SCANNER.md). La [validación de CR-002](../quality/REDEMPTION_VALIDATION.md) se mantiene como antecedente. La corrección académica anterior permanece en revisión. Se conservan la aceptación histórica del arquitecto y las 18 pruebas de TASK-006 como evidencia de su corte; no sustituyen las pruebas nuevas ni el dictamen docente.

| Campo institucional | Valor |
|---|---|
| Institución, facultad y programa | Pendiente |
| Asignatura y grupo | Pendiente |
| Autoría | Pendiente |
| Docente | Pendiente |
| Lugar y fecha de entrega | Pendiente |

## 2. Índice

| Contexto | Diseño e ingeniería | Evidencia y cierre |
|---|---|---|
| [1. Portada provisional](#1-portada-provisional) · [2. Índice](#2-índice) · [3. Introducción](#3-introducción) | [11. Especificación de requisitos](#11-especificación-de-requisitos) · [12. Reglas de negocio](#12-reglas-de-negocio) | [19. Gestión del proyecto](#19-gestión-del-proyecto) · [20. Aseguramiento de la calidad](#20-aseguramiento-de-la-calidad) |
| [4. Planteamiento del problema](#4-planteamiento-del-problema) · [5. Justificación](#5-justificación) | [13. Análisis y modelado](#13-análisis-y-modelado) · [14. Arquitectura del software](#14-arquitectura-del-software) | [21. Pruebas y resultados](#21-pruebas-y-resultados) · [22. Demostración del producto](#22-demostración-del-producto) |
| [6. Objetivo general](#6-objetivo-general) · [7. Objetivos específicos](#7-objetivos-específicos) | [15. Diseño de base de datos](#15-diseño-de-base-de-datos) · [16. Implementación](#16-implementación) | [23. Conclusiones](#23-conclusiones) |
| [8. Alcance y limitaciones](#8-alcance-y-limitaciones) · [9. Metodología de desarrollo](#9-metodología-de-desarrollo) · [10. Levantamiento de requisitos](#10-levantamiento-de-requisitos) | [17. Normas ISO](#17-normas-iso) · [18. Modelos de madurez](#18-modelos-de-madurez) | [24. Referencias](#24-referencias) · [25. Anexos](#25-anexos) |

## 3. Introducción

Café Rewards es una demostración local de fidelización para una cafetería. Un cliente ficticio consulta puntos, acredita referencias con pago atestado y canjea autónomamente sus recompensas. El empleado conserva la atestación de compras y puede registrar una entrega única de una recompensa previamente canjeada. No se procesan pagos ni se trata el correo como autenticación productiva.

## 4. Planteamiento del problema

El encargo plantea cómo acreditar puntos por compras de forma que pueda explicarse de dónde proviene un saldo y que volver a enviar una referencia no produzca una segunda acreditación. Es una necesidad formulada para el proyecto, no un problema observado en una cafetería. No se conoce cómo opera hoy el negocio, cómo identifica sus compras ni si dispone de un programa de fidelización.

## 5. Justificación

El recorrido acotado permite verificar un problema de ingeniería completo: recibir un importe válido, calcular un resultado reproducible y confirmar de forma inseparable la compra y sus puntos. Los datos ficticios y la ejecución local hacen posible una exposición que no dependa de un servicio externo. La evidencia no permite afirmar que el sistema aumente la frecuencia de compra ni medir su utilidad real para un negocio.

## 6. Objetivo general

Demostrar la acreditación de compras con evidencia interna de pago, el canje autónomo regulado por CR-001 y la validación de comprobantes mediante cámara o referencia manual, seguida de una única entrega sin otro débito, con trazabilidad a las pruebas de CR-002 y CR-003.

## 7. Objetivos específicos

1. Especificar el recorrido y separar sus criterios de las ampliaciones conceptuales.
2. Representar procesos, casos de uso, dominio, arquitectura y persistencia sin confundir el diseño conceptual con el esquema real.
3. Verificar el cálculo, la integridad transaccional, la persistencia y el rechazo de duplicados y datos inválidos.
4. Preparar una exposición reproducible que use datos ficticios y declare qué evidencia y aprobaciones siguen pendientes.

## 8. Alcance y limitaciones

El [alcance vigente](../project/MVP_SCOPE.md) comprende perfiles ficticios, registro manual de empleado, atribución de pago y acreditación por referencia propia y canje autónomo. El pago ocurre fuera de Café Rewards. El QR referencia al canje: el empleado autenticado lo captura con cámara o introduce la referencia y la verifica. La consulta no registra la entrega; esta se confirma por separado y no modifica el saldo. La cámara necesita permiso, navegador compatible y contexto seguro. No se autentica al portador. Quedan fuera anulación, conciliación histórica, prevención integral de fraude, administración avanzada, inventario, POS, pagos reales, despliegue comercial y autenticación productiva.

## 9. Metodología de desarrollo

Se aplicó un proceso **incremental** con alcance y evidencia por entrega. TASK-005 verificó el arranque; TASK-004/HU-002 y TASK-006 comprobaron el núcleo en PostgreSQL; TASK-008 y TASK-009/010/011 ampliaron la interfaz y los recorridos; esta remediación corrige dos desviaciones observadas. El [estudio comparativo](../project/DEVELOPMENT_METHODOLOGY.md) contrasta Cascada, Espiral, Scrum, XP e incremental por costo de coordinación, momento de verificación, respuesta al cambio y trazabilidad. Se adoptaron prácticas de prueba primero donde existe evidencia, no ceremonias Scrum ni XP completo.

## 10. Levantamiento de requisitos

Las fuentes disponibles fueron el encargo del proyecto, los catálogos de Foundation y las decisiones registradas sobre el alcance. [ENT-001](../requirements/elicitation/INTERVIEW.md) y [ENC-001](../requirements/elicitation/SURVEY.md) están preparados para una aplicación autorizada, con captura en blanco. No se identificaron participantes ni se recabaron entrevistas, encuestas, firmas, observaciones de campo ni resultados estadísticos. El proceso actual y las reglas del negocio deberán contrastarse cuando se pueda realizar el levantamiento con consentimiento.

## 11. Especificación de requisitos

La [especificación](../requirements/SRS.md) remite a 16 [requisitos funcionales](../requirements/FUNCTIONAL_REQUIREMENTS.md) y 10 [no funcionales](../requirements/NON_FUNCTIONAL_REQUIREMENTS.md), con sus identificadores preservados. La [trazabilidad](../requirements/TRACEABILITY_MATRIX.md) separa los tramos implementados y verificados de las relaciones conceptuales. RF-006 exige evidencia de pago y RF-011 permite el canje autónomo autorizado por [CR-001](../management/CR-001.md). RF-016 describe la captura del comprobante y la entrega autenticada de un canje confirmado, no su aprobación. Ni la identificación manual ni el QR de comprobante satisfacen RF-005.


### Tabla 16. Requisitos funcionales por caso de uso

Nota de CR-001: CU-005 realiza el RF-011 autónomo. Se mantienen las dependencias conceptuales y la equivalencia exacta con la Tabla 17.

La [matriz canónica](../requirements/TRACEABILITY_MATRIX.md#relaciones-rfcu) define los tipos y la evidencia por criterio. La Tabla 16 orienta la lectura por caso de uso; la Tabla 17 ofrece los mismos enlaces en sentido inverso. Realización conceptual no equivale a implementación. La numeración se conserva para responder a la evaluación: el PDF técnico disponible no contiene las páginas numeradas de las dos tablas originales.

<!-- tabla-16:inicio -->
| CU | Realización | Dependencia | Consulta | Transversal |
|---|---|---|---|---|
| CU-001 | RF-001 | — | — | — |
| CU-002 | RF-002 | — | — | RF-003 |
| CU-003 | RF-006, RF-007 | RF-005 | — | RF-003 |
| CU-004 | RF-004, RF-008, RF-009 | — | — | RF-003 |
| CU-005 | RF-010, RF-011 | RF-005, RF-008 | — | RF-003 |
| CU-006 | RF-012, RF-013 | — | — | RF-003 |
| CU-007 | RF-014 | RF-002 | — | RF-003 |
| CU-008 | RF-015 | — | RF-006, RF-007, RF-011 | RF-003 |
| CU-009 | RF-016 | RF-011 | — | RF-003 |
<!-- tabla-16:fin -->

### Tabla 17. Casos de uso por requisito funcional

Nota de CR-001: RF-011 se realiza en CU-005; CU-008 solo consulta resultados en el modelo conceptual y no ejecuta canjes.

<!-- tabla-17:inicio -->
| RF | Realización | Dependencia | Consulta | Transversal |
|---|---|---|---|---|
| RF-001 | CU-001 | — | — | — |
| RF-002 | CU-002 | CU-007 | — | — |
| RF-003 | — | — | — | CU-002, CU-003, CU-004, CU-005, CU-006, CU-007, CU-008, CU-009 |
| RF-004 | CU-004 | — | — | — |
| RF-005 | — | CU-003, CU-005 | — | — |
| RF-006 | CU-003 | — | CU-008 | — |
| RF-007 | CU-003 | — | CU-008 | — |
| RF-008 | CU-004 | CU-005 | — | — |
| RF-009 | CU-004 | — | — | — |
| RF-010 | CU-005 | — | — | — |
| RF-011 | CU-005 | CU-009 | CU-008 | — |
| RF-012 | CU-006 | — | — | — |
| RF-013 | CU-006 | — | — | — |
| RF-014 | CU-007 | — | — | — |
| RF-015 | CU-008 | — | — | — |
| RF-016 | CU-009 | — | — | — |
<!-- tabla-17:fin -->

La [justificación de las cinco discrepancias](../requirements/TRACEABILITY_MATRIX.md#decisión-de-las-cinco-discrepancias) explica por qué RF-004 se realiza conceptualmente en CU-004, RF-005 es una dependencia de CU-003 y CU-008 solo consulta los resultados de RF-006, RF-007 y RF-011.

## 12. Reglas de negocio

| Regla | Aplicación o límite en el MVP |
|---|---|
| RN-001 — Acumulación | Un punto por cada 10 MXN completos, sin redondeo al alza. |
| RN-002 — Registro único | Una referencia con evidencia de pago identifica una sola compra; el duplicado no añade otro movimiento. |
| RN-003 — Canjes | El cliente confirma con sus propios puntos; el backend revalida saldo, recompensa y precio, confirma canje y débito juntos y emite el QR. |
| RN-004 — Naturaleza de los puntos | El saldo se consulta por cliente ficticio. La demo no transfiere, monetiza ni aplica vencimientos a los puntos. |
| RN-005 — Anulación | Propuesta conceptual; deshacer una transacción fallida no equivale a anular una compra confirmada. |
| RN-006 — Entrega única | El operador verifica y registra una entrega por canje pendiente, sin débito. Históricos sin evidencia quedan bloqueados. |

Las [reglas completas](../requirements/BUSINESS_RULES.md) conservan su formulación de Foundation. Lo verificado en la demo no acredita aceptación de las reglas por la cafetería.

## 13. Análisis y modelado

El AS-IS es una hipótesis por contrastar con ENT-001. El TO-BE deja el cobro fuera de Café Rewards, incorpora atestación de pago y canje directo de cliente conforme a CR-001. El [BPMN-002](../modeling/bpmn/BPMN-002.bpmn) documenta el canje sin autorización humana y la entrega posterior registrada solo por el empleado.

![Figura 1. Proceso AS-IS hipotético y recorrido TO-BE de la demostración.](../modeling/processes/procesos.svg)

La [fuente BPMN editable no ejecutable](../modeling/bpmn/BPMN-001.bpmn) documenta actores, condiciones y finales alternativos. El SVG facilita su lectura sin modelador.

![Figura 2. BPMN de la demostración.](../modeling/bpmn/BPMN-001.svg)

![BPMN-002. Canje autónomo y entrega única.](../modeling/bpmn/BPMN-002.svg)

Las nueve [fichas](../requirements/use-cases/README.md) conservan tres actores conceptuales. ADMIN, registro público, identidad QR y anulación no se implementan. Los roles de cliente y operador de la demo no son el modelo completo de cuentas de Foundation.

![Figura 3. Casos de uso conceptuales y tramos de la demo.](../modeling/uml/casos-de-uso.svg)

El dominio y las clases UML relacionan conceptos y multiplicidades; no equivalen a módulos Python ni a tablas físicas.

![Figura 4. Dominio conceptual y conceptos fuera de la demo.](../modeling/dominio.svg)

![Figura 5. Clases UML, responsabilidades y multiplicidades.](../modeling/uml/clases.svg)

## 14. Arquitectura del software

La [arquitectura](../architecture/ARCHITECTURE.md) conserva un monolito local: presentación (FastAPI, Jinja2, HTML y Tailwind), servicios (validación y reglas de compra, canje y entrega) y persistencia (Psycopg 3 y SQL parametrizado). Los servicios coordinan las transacciones; los módulos de acceso a datos no deciden la elegibilidad. No se añadió ORM ni infraestructura.

![Figura 6. Presentación, reglas y persistencia del monolito.](../modeling/arquitectura.svg)

## 15. Diseño de base de datos

El [esquema original](../../sql/esquema.sql) tenía tres tablas. Las migraciones vigentes agregan referencias, recompensas, canjes y solicitudes; [003](../../sql/003_remediacion_academica.sql) agrega evidencia de pago y vincula solicitudes a canjes sin alterar operaciones históricas. Los importes mantienen `NUMERIC(12, 2)`, las marcas temporales usan `TIMESTAMPTZ` y el saldo se deriva de créditos no negativos y débitos de canje. No se creó una columna redundante de saldo. [004](../../sql/004_entrega_canjes.sql) añade unicidad global de la referencia y estado, fecha y empleado de la entrega en la fila de canje; marca el historial como no verificable, sin cambiar los débitos.

![Figura 7. Esquema físico vigente con claves y cardinalidades.](../modeling/entidad-relacion.svg)

## 16. Implementación

**RF-006.** La compra precargada sin atestación se rechaza. Cuando el pago está atestado, compra, crédito y consumo de referencia se confirman juntos. El registro manual también exige atestación por empleado autenticado.

![Figura 8. Secuencia de atestación, compra y acreditación.](../modeling/secuencia-compra.svg)

**RF-011.** El cliente confirma el canje sin operador. El servicio valida la sesión, el costo vigente y el saldo, y registra canje y débito en una transacción. Repetir la operación no descuenta otra vez; el comprobante se obtiene por GET después del commit. Las solicitudes anteriores quedan como historial sin conversiones ni cambios de saldo.

![Figura 9. Secuencia de canje autónomo y recuperación del comprobante.](../modeling/secuencia-canje.svg)

**RF-016.** Consultar la referencia POST con CSRF no escribe; confirmar usa una transición condicional del estado pendiente, con fecha PostgreSQL e identificador de sesión. Solo el éxito de escritura confirmado hace posible el aviso de entrega, cuyos datos se releen por GET. No se vuelve a canjear ni se estima el estado a partir del catálogo. [CR-003](../management/CR-003.md) añade captura y decodificación local en el navegador, sin almacenar ni transmitir fotogramas. El escáner libera la cámara y envía solo la referencia por el formulario que ya verificaba el canje; no requiere esquema ni rutas nuevos.

![Secuencia de validación y de registro único de entrega.](../modeling/secuencia-entrega.svg)

## 17. Normas ISO

| Referencia | Práctica aplicada y evidencia |
|---|---|
| ISO/IEC/IEEE 29148:2018 | Catalogar requisitos y criterios e identificar su procedencia; vincular los tramos comprobados a la matriz y preparar los instrumentos de levantamiento. |
| ISO/IEC 25010:2023 | Interpretar evidencia de adecuación funcional, integridad y usabilidad básica. La estructura pequeña y la guía de arranque son evidencia descriptiva para mantenibilidad, no una medición integral. |
| ISO/IEC/IEEE 12207:2026 | Relacionar alcance, diseño, implementación incremental, integración, verificación y documentación de entrega mediante tareas y cambios registrados. |

Para CR-002, la especificación de RF-016 y ambas proyecciones son evidencia de ingeniería de requisitos. Sesión, CSRF, transición condicional, comprobación de concurrencia e inspección de interacción ilustran prácticas de calidad del producto; solicitud, migración, verificación y custodia de evidencia ilustran actividades de ciclo de vida.

La [correspondencia detallada](../standards/ISO_STANDARDS.md) usa prácticas seleccionadas como referencia. No afirma conformidad integral ni certificación.

## 18. Modelos de madurez

La [comparación](../standards/MATURITY_MODELS.md) incluye CMMI, SPICE, MoProSoft, MPS.BR y TMMi. MoProSoft es la referencia principal para ordenar el trabajo y su evidencia; TMMi aporta criterios complementarios para documentar casos, resultados y límites de prueba. En CR-002, el plan y riesgos ilustran administración del proyecto específico, y requisitos, cambio, pruebas y resultados ilustran desarrollo y mantenimiento. La comparación permite explicar esa selección, pero no equivale a una evaluación formal ni justifica declarar un nivel alcanzado.

## 19. Gestión del proyecto

El [plan del proyecto](../project/PROJECT_PLAN.md) incluye EDT, estimación PERT, dependencias, responsables por rol, hitos y cronograma. El roadmap original no fijaba fechas ni esfuerzo. Los cortes Git del 5 y 6 de diciembre acreditan entregables en esas fechas, no horas ni duración real.

| Periodo | Esfuerzo esperado | Calendario y límite |
|---|---:|---|
| Reconstrucción retrospectiva | 44 h-persona | Inicio, duración y horas reales no registrados; se consignan solo los cortes históricos con fuente. |
| Corrección y preparación de entrega | 17,83 h-persona | Calendario prospectivo de cinco días relativos con 4 h/día y una persona como supuesto; dictamen externo sin fecha. |

[CR-002](../management/CR-002.md) es una ampliación posterior: 23 h-persona estimadas, seis días relativos, sin horas efectivas registradas. El [plan de CR-003](../project/PROJECT_PLAN.md#ampliación-posterior-cr-003) estima 14 h-persona; tampoco son horas registradas.

El [backlog](../management/BACKLOG.md) identifica el trabajo y el [registro de cambios](../management/CHANGE_LOG.md) conserva DEF-001 y DEF-002 como correcciones de la línea base, no como rebaja de sus criterios.

## 20. Aseguramiento de la calidad

El [plan de calidad](../quality/QUALITY_PLAN.md) registra entradas, precondiciones, pasos, resultados esperados y vínculos a evidencia por criterio. Se verifica el límite HTTP y el efecto persistido en conexiones independientes mediante esquemas desechables. La matriz separa PASS, cobertura parcial y criterios no ejecutados o conceptuales.

## 21. Pruebas y resultados

La línea base local anterior a la corrección obtuvo **40 aprobadas, sin omisiones**. Dos pruebas nuevas reprodujeron los defectos: se acreditaba sin evidencia y una solicitud debitaba puntos sin empleado. La suite corregida obtuvo **54 aprobadas sin omisiones** sobre PostgreSQL aislado. El navegador comprobó 230 → 245 puntos tras la compra, 245 al solicitar y 195 al confirmar como empleado. El [acta](../quality/ACADEMIC_REMEDIATION.md#evidencia-de-ejecución) detalla transacciones, migración, trazabilidad y límites. El [informe TASK-006](../quality/VALIDATION_REPORT.md) conserva las 18 pruebas y el ensayo histórico por separado.

La verificación posterior del canje autónomo, la conservación de datos y las revisiones de documentación se registran en el [informe de CR-001](../quality/REDEMPTION_SIMPLIFICATION.md#verificación). Esta ejecución no reemplaza la evidencia anterior. La [validación de CR-002](../quality/REDEMPTION_VALIDATION.md) registra los resultados propios sobre PostgreSQL aislado y el recorrido de 230 → 180 → 180 puntos.

El [informe CR-003](../quality/QR_CAMERA_SCANNER.md) registra la regresión y separa pruebas de lógica, permisos simulados, decodificación en navegador con fuente de video simulada y comprobaciones con hardware. Con Chrome, una fuente de video simulada y PostgreSQL aislado se recorrió 230 → 180 → 180 puntos con un canje, un débito y una entrega; se rechazó el mismo comprobante después de usarlo. Esa fuente no acredita una cámara física ni la instalación del certificado en un teléfono.

## 22. Demostración del producto

La [guía de exposición](PRESENTATION_GUIDE.md) conserva la sesión de empleado para atestar pagos, nunca para aprobar canjes. El cliente confirma y abre su QR desde el historial. El empleado, en sesión separada, escanea el comprobante o introduce su referencia, verifica el resultado y confirma expresamente una sola entrega; el cliente recarga el historial y observa el estado. Las [pruebas y capturas de CR-001](../quality/REDEMPTION_SIMPLIFICATION.md) se distinguen del ensayo histórico de remediación.

## 23. Conclusiones

La corrección académica anterior reúne trazabilidad, planificación, metodología, pruebas y arquitectura. CR-001 simplifica solo RF-011 para eliminar esperas innecesarias; conserva RF-006 y las demás correcciones. CR-002 agrega la entrega única y no sustituye el canje autónomo. CR-003 agiliza la captura de la misma referencia; ni entrega al escanear ni elimina la entrada manual. Ningún QR autoriza y el dictamen anterior no aprueba estos incrementos.

La remediación y TASK-007 permanecen en revisión académica. Quedan pendientes el cotejo con las Tablas 16 y 17 del ejemplar original evaluado, la rúbrica oficial, la portada institucional, la aplicación autorizada de instrumentos y el dictamen del docente y de la cafetería según su competencia.

## 24. Referencias

- ISO/IEC/IEEE. [29148:2018 — Ingeniería de requisitos](https://www.iso.org/standard/72089.html).
- ISO/IEC. [25010:2023 — Modelo de calidad del producto](https://www.iso.org/standard/78176.html).
- ISO/IEC/IEEE. [12207:2026 — Procesos del ciclo de vida del software](https://www.iso.org/standard/90219.html).
- Object Management Group. [BPMN 2.0.2](https://www.omg.org/spec/BPMN/2.0.2/).
- Café Rewards. [Acta](../project/PROJECT_CHARTER.md), [alcance de la demo](../project/MVP_SCOPE.md), [SRS](../requirements/SRS.md) y [validación](../quality/VALIDATION_REPORT.md).

## 25. Anexos

- [Acta de corrección](../quality/ACADEMIC_REMEDIATION.md), [plan del proyecto](../project/PROJECT_PLAN.md) y [casos de prueba](../quality/QUALITY_PLAN.md).
- [Inventario provisional y pendientes](../project/ACADEMIC_DELIVERABLES.md).
- [Instrumento de entrevista](../requirements/elicitation/INTERVIEW.md) e [instrumento de encuesta](../requirements/elicitation/SURVEY.md), sin aplicación.
- [Fichas CU-001 a CU-009](../requirements/use-cases/README.md), [matriz](../requirements/TRACEABILITY_MATRIX.md) e [índice de diagramas](../modeling/README.md).
- [Validación de TASK-006 con capturas](../quality/VALIDATION_REPORT.md) y [guía de exposición](PRESENTATION_GUIDE.md).
