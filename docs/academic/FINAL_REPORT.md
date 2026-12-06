# Café Rewards — Informe final académico

## 1. Portada provisional

**Proyecto:** Café Rewards — demostración local de fidelización para una cafetería.  
**Estado:** el arquitecto aceptó el MVP funcional, la validación de TASK-006 (18/18) y la integración académica según las evidencias reportadas. El desarrollo funcional está cerrado y no quedan bloqueos funcionales. TASK-007 permanece `IN_REVIEW` exclusivamente por pendientes académicos externos.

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

Café Rewards es una aplicación web local para demostrar un recorrido sencillo de fidelización en una sola sucursal. Una persona, en el papel de quien atiende el negocio, identifica por código a un cliente ficticio, registra una compra ya pagada y consulta los puntos y el historial. El aporte académico consiste en relacionar los requisitos, el diseño y la verificación de ese recorrido sin atribuir al producto funciones que solo se plantearon de forma conceptual.

## 4. Planteamiento del problema

El encargo plantea cómo acreditar puntos por compras de forma que pueda explicarse de dónde proviene un saldo y que volver a enviar una referencia no produzca una segunda acreditación. Es una necesidad formulada para el proyecto, no un problema observado en una cafetería. No se conoce cómo opera hoy el negocio, cómo identifica sus compras ni si dispone de un programa de fidelización.

## 5. Justificación

El recorrido acotado permite verificar un problema de ingeniería completo: recibir un importe válido, calcular un resultado reproducible y confirmar de forma inseparable la compra y sus puntos. Los datos ficticios y la ejecución local hacen posible una exposición que no dependa de un servicio externo. La evidencia no permite afirmar que el sistema aumente la frecuencia de compra ni medir su utilidad real para un negocio.

## 6. Objetivo general

Demostrar y documentar el registro local de compras ya pagadas, la acreditación consistente de puntos y su consulta persistente, con evidencia trazable para la revisión académica.

## 7. Objetivos específicos

1. Especificar el recorrido y separar sus criterios de las ampliaciones conceptuales.
2. Representar procesos, casos de uso, dominio, arquitectura y persistencia sin confundir el diseño conceptual con el esquema real.
3. Verificar el cálculo, la integridad transaccional, la persistencia y el rechazo de duplicados y datos inválidos.
4. Preparar una exposición reproducible que use datos ficticios y declare qué evidencia y aprobaciones siguen pendientes.

## 8. Alcance y limitaciones

El [alcance vigente](../project/MVP_SCOPE.md) comprende la selección de un cliente precargado por código, el registro por referencia e importe, la acreditación y la consulta de saldo e historial. No hay cobros, autenticación, QR, canje, anulación, panel administrativo, operación multisucursal ni despliegue. Tampoco se verificaron carga, recuperación operativa, accesibilidad certificada o uso en un teléfono físico. La tasa de puntos y la referencia de compra son supuestos de la demo, no acuerdos comerciales.

## 9. Metodología de desarrollo

La solicitud inicial se tradujo en requisitos, reglas y criterios acotados; después se eligió una arquitectura local. En TASK-005 se observó primero el fallo esperado porque aún no existía el módulo `principal`, y luego pasó la prueba de arranque. En HU-002, el primer corte sin base de datos produjo 13 fallos esperados antes de implementar, y luego 14 pruebas aprobadas con 4 omitidas por el impedimento de PostgreSQL. La integración en el clúster autorizado en el puerto 5434 permitió cerrar TASK-004 y HU-002 con evidencia real. TASK-006 verificó el recorrido y TASK-007 integra el material con el MVP congelado. Este proceso se describe en la [metodología](../project/DEVELOPMENT_METHODOLOGY.md); no se atribuyen ceremonias, reuniones ni estimaciones no registradas.

## 10. Levantamiento de requisitos

Las fuentes disponibles fueron el encargo del proyecto, los catálogos de Foundation y las decisiones registradas sobre el alcance. [ENT-001](../requirements/elicitation/INTERVIEW.md) y [ENC-001](../requirements/elicitation/SURVEY.md) están preparados para una aplicación autorizada, con captura en blanco. No se identificaron participantes ni se recabaron entrevistas, encuestas, firmas, observaciones de campo ni resultados estadísticos. El proceso actual y las reglas del negocio deberán contrastarse cuando se pueda realizar el levantamiento con consentimiento.

## 11. Especificación de requisitos

La [especificación](../requirements/SRS.md) remite a 15 [requisitos funcionales](../requirements/FUNCTIONAL_REQUIREMENTS.md) y 10 [no funcionales](../requirements/NON_FUNCTIONAL_REQUIREMENTS.md), con sus identificadores preservados. La [trazabilidad](../requirements/TRACEABILITY_MATRIX.md) distingue únicamente los tramos verificados: RF-006 (compra y rechazos), RF-007 (cálculo y acreditación), RF-008 (saldo) y RF-009 (historial). La identificación por código no cubre RF-005, que se refiere a QR. La evidencia de uso en dos anchos y las pruebas de integridad son parciales; no validan todos los criterios no funcionales de Foundation.

## 12. Reglas de negocio

| Regla | Aplicación o límite en el MVP |
|---|---|
| RN-001 — Acumulación | Un punto por cada 10 MXN completos, sin redondeo al alza. |
| RN-002 — Registro único | Una referencia identifica una sola compra ya pagada; el duplicado no añade otro movimiento. |
| RN-003 — Canjes | Propuesta conceptual; el producto no realiza canjes. |
| RN-004 — Naturaleza de los puntos | El saldo se consulta por cliente ficticio. La demo no transfiere, monetiza ni aplica vencimientos a los puntos. |
| RN-005 — Anulación | Propuesta conceptual; deshacer una transacción fallida no equivale a anular una compra confirmada. |

Las [reglas completas](../requirements/BUSINESS_RULES.md) conservan su formulación de Foundation. Lo verificado en la demo no acredita aceptación de las reglas por la cafetería.

## 13. Análisis y modelado

El AS-IS plantea una secuencia hipotética por contrastar con ENT-001. El TO-BE propone el recorrido de la demo y sitúa el pago fuera de Café Rewards. El comportamiento de ese recorrido sí cuenta con evidencia técnica.

![Figura 1. Proceso AS-IS hipotético y recorrido TO-BE de la demostración.](../modeling/processes/procesos.svg)

BPMN-001 detalla el paso de la operación a la aplicación, con decisiones de validación y confirmación. Los rechazos terminan sin registrar una compra nueva. Las ocho figuras SVG se verificaron en un navegador. La [fuente BPMN editable no ejecutable](../modeling/bpmn/BPMN-001.bpmn) requiere un modelador compatible para editarse como diagrama; el SVG es la vista para lectura directa.

![Figura 2. BPMN de compra y acreditación con carriles, compuertas y finales alternativos.](../modeling/bpmn/BPMN-001.svg)

Las ocho [fichas de casos de uso](../requirements/use-cases/README.md) conservan tres actores conceptuales. Solo se verificaron tramos de CU-003 y CU-004: el expositor opera como empleado para registrar y consultar, sin cuentas ni autorización por rol.

![Figura 3. Casos de uso del sistema conceptual con los tramos de compra y consulta resaltados.](../modeling/uml/casos-de-uso.svg)

El modelo de dominio separa los conceptos de su representación técnica. El diagrama UML añade responsabilidades y relaciones a diez clases conceptuales, no a diez clases Python ni a diez tablas.

![Figura 4. Dominio conceptual con clientes, compras, puntos y conceptos fuera de la demo.](../modeling/dominio.svg)

![Figura 5. Clases UML conceptuales, responsabilidades y multiplicidades.](../modeling/uml/clases.svg)

## 14. Arquitectura del software

La [arquitectura implementada](../architecture/ARCHITECTURE.md) es un monolito local: FastAPI recibe formularios HTML, Jinja2 genera las vistas y Tailwind compila el CSS antes del arranque. Psycopg 3 ejecuta SQL parametrizado en PostgreSQL. La aplicación se verifica en loopback, sin ORM, frontend independiente ni infraestructura de producción.

![Figura 6. Flujo navegador, FastAPI y PostgreSQL; compilación de Tailwind separada de la ejecución.](../modeling/arquitectura.svg)

## 15. Diseño de base de datos

El [DDL](../../sql/esquema.sql) define exactamente tres tablas: `clientes`, `compras` y `movimientos_puntos`. El importe usa `NUMERIC(12, 2)`, la fecha usa `TIMESTAMPTZ` y los puntos son enteros no negativos. El código de cliente y la referencia de compra son únicos; la unicidad de `compra_id` en los movimientos limita el esquema físico a cero o un movimiento por compra. El flujo aceptado escribe exactamente uno, incluso si la acreditación es de cero puntos. El saldo se deriva de los movimientos y no se almacena como otra columna.

![Figura 7. Esquema físico PostgreSQL con tablas, tipos, claves, restricciones y cardinalidades.](../modeling/entidad-relacion.svg)

## 16. Implementación

La aplicación valida el código, la referencia y el importe antes del registro; calcula los puntos en el servidor y guarda compra y movimiento dentro de una sola transacción. Confirma el éxito solo cuando se completa esa transacción. En caso de fallo de acreditación se revierte la compra, y una referencia repetida se rechaza sin aumentar el saldo. Al consultar de nuevo, se recupera el historial persistido, sin necesitar el parámetro de confirmación de la compra.

![Figura 8. Secuencia real de registro con validación, transacción, confirmación y rechazos.](../modeling/secuencia-compra.svg)

## 17. Normas ISO

| Referencia | Práctica aplicada y evidencia |
|---|---|
| ISO/IEC/IEEE 29148:2018 | Catalogar requisitos y criterios e identificar su procedencia; vincular los tramos comprobados a la matriz y preparar los instrumentos de levantamiento. |
| ISO/IEC 25010:2023 | Interpretar evidencia de adecuación funcional, integridad y usabilidad básica. La estructura pequeña y la guía de arranque son evidencia descriptiva para mantenibilidad, no una medición integral. |
| ISO/IEC/IEEE 12207:2026 | Relacionar alcance, diseño, implementación incremental, integración, verificación y documentación de entrega mediante tareas y cambios registrados. |

La [correspondencia detallada](../standards/ISO_STANDARDS.md) usa prácticas seleccionadas como referencia. No afirma conformidad integral ni certificación.

## 18. Modelos de madurez

La [comparación](../standards/MATURITY_MODELS.md) incluye CMMI, SPICE, MoProSoft, MPS.BR y TMMi. MoProSoft es la referencia principal para ordenar el trabajo y su evidencia; TMMi aporta criterios complementarios para documentar casos, resultados y límites de prueba. La comparación permite explicar esa selección, pero no equivale a una evaluación formal ni justifica declarar un nivel alcanzado.

## 19. Gestión del proyecto

El [backlog](../management/BACKLOG.md) distingue el alcance por tarea y sus criterios de cierre. El [registro de cambios](../management/CHANGE_LOG.md) conserva decisiones y el [registro de riesgos](../management/RISK_REGISTER.md) recoge límites y asuntos por tratar. La integración no se dio por verificada mientras faltaba un destino PostgreSQL autorizado; se documentó la omisión y se incorporó el resultado real tras resolver el impedimento. TASK-007 prepara la revisión del expediente, que todavía depende del dictamen y de los insumos externos.

## 20. Aseguramiento de la calidad

El [plan de calidad](../quality/QUALITY_PLAN.md) y la trazabilidad relacionan los criterios con pruebas automatizadas, integraciones en esquemas aislados y comprobación manual. La restricción de referencia única y la transacción única atienden integridad y duplicados; la recarga verifica consulta persistente y la revisión visual aporta evidencia básica de usabilidad. Se preservó la distinción entre casos aprobados, casos no ejecutados y alcance conceptual. TASK-007 no repitió la suite ni realizó auditorías nuevas.

## 21. Pruebas y resultados

TASK-006 registra **18/18 pruebas aprobadas**, cuatro de integración real con PostgreSQL 17.12 en el puerto 5434. La ejecución duró 0.36 s, sin fallos ni omisiones; hubo una advertencia de deprecación de Starlette/AnyIO y no quedaron esquemas de prueba. Las integraciones cubrieron el cálculo, la persistencia, el duplicado, el cliente inexistente y la reversión ante un fallo de acreditación.

En navegador, con Diego Robledo (`DEMO-002`), la compra de 159 MXN con referencia `ENSAYO-T006-20261205-R1` llevó el saldo de 0 a 15 puntos. La consulta posterior conservó la compra y PostgreSQL confirmó una sola compra y un solo movimiento. El duplicado devolvió 409, el importe cero 422 y la consulta del cliente inexistente 404. Se revisó un escritorio de 1200 px y una ventana de 390 × 844 px, no un dispositivo físico. El [informe de validación](../quality/VALIDATION_REPORT.md) contiene los casos y las limitaciones completas.

## 22. Demostración del producto

La [guía de exposición](PRESENTATION_GUIDE.md) usa el arranque documentado en el [README](../../README.md) y reserva a Marina Flores (`DEMO-003`), observada con 0 compras y 0 puntos al cierre de TASK-006. En la exposición futura se debe consultar primero su saldo, usar una referencia nueva para la compra y reenviar esa misma referencia solo para mostrar el rechazo. Las siguientes capturas corresponden al ensayo ya realizado con Diego, no a compras nuevas ni a Marina.

![Captura real 1. Confirmación de compra por 159 MXN, saldo de 15 puntos e historial.](../quality/task-006-compra.png)

![Captura real 2. Saldo e historial persistidos tras volver a consultar en una ventana de 390 px.](../quality/task-006-pantalla-estrecha.png)

![Captura real 3. Aviso visible de referencia duplicada sin nueva acreditación.](../quality/task-006-referencia-duplicada.png)

## 23. Conclusiones

El MVP demuestra el recorrido de compra ya pagada, acreditación y consulta persistente. La verificación técnica permite sostener el resultado dentro de ese alcance, no inferir que el sistema está listo para producción ni que las reglas corresponden a una práctica comercial validada. El dictamen del arquitecto acepta el cierre funcional y la integración académica, pero no equivale a aprobación docente ni a validación de la cafetería.

TASK-007 permanece `IN_REVIEW` hasta atender los [pendientes externos](../project/ACADEMIC_DELIVERABLES.md): obtener la rúbrica oficial, completar la portada institucional, aplicar la entrevista y la encuesta con autorización y consentimiento, obtener la aprobación docente y validar con la cafetería. No se registraron fechas, firmas ni aprobaciones externas.

## 24. Referencias

- ISO/IEC/IEEE. [29148:2018 — Ingeniería de requisitos](https://www.iso.org/standard/72089.html).
- ISO/IEC. [25010:2023 — Modelo de calidad del producto](https://www.iso.org/standard/78176.html).
- ISO/IEC/IEEE. [12207:2026 — Procesos del ciclo de vida del software](https://www.iso.org/standard/90219.html).
- Object Management Group. [BPMN 2.0.2](https://www.omg.org/spec/BPMN/2.0.2/).
- Café Rewards. [Acta](../project/PROJECT_CHARTER.md), [alcance de la demo](../project/MVP_SCOPE.md), [SRS](../requirements/SRS.md) y [validación](../quality/VALIDATION_REPORT.md).

## 25. Anexos

- [Inventario provisional y pendientes](../project/ACADEMIC_DELIVERABLES.md).
- [Instrumento de entrevista](../requirements/elicitation/INTERVIEW.md) e [instrumento de encuesta](../requirements/elicitation/SURVEY.md), sin aplicación.
- [Fichas CU-001 a CU-008](../requirements/use-cases/README.md), [matriz](../requirements/TRACEABILITY_MATRIX.md) e [índice de diagramas](../modeling/README.md).
- [Validación de TASK-006 con capturas](../quality/VALIDATION_REPORT.md) y [guía de exposición](PRESENTATION_GUIDE.md).
