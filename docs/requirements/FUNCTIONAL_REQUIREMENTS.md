# Requisitos funcionales — propuesta inicial

> **Referencia de Foundation.** Conserva propuestas previas. Para programar rige el [alcance vigente de la demo](../project/MVP_SCOPE.md).

Los módulos y dependencias que se indican abajo pertenecen a Foundation; no describen un orden de implementación ni el alcance de la demo. Los estados `NOT_EXECUTED` de cada ficha corresponden a sus criterios históricos completos. La evidencia posterior solo acredita los tramos del [MVP vigente](../project/MVP_SCOPE.md) que constan en el [informe de validación](../quality/VALIDATION_REPORT.md) y en la [matriz](TRACEABILITY_MATRIX.md). No equivale a aprobación con el cliente.

## Clasificación para el cierre académico

| Requisito | Ámbito | Alcance real y límite |
|---|---|---|
| RF-001 | Diseño conceptual | El registro de cuentas está documentado; la demo solo tiene clientes ficticios precargados. |
| RF-002 | Tramo autorizado · TASK-010 | Entrada por correo precargado y salida de la sesión del cliente ficticio; no verifica posesión del correo ni implementa credenciales reales. |
| RF-003 | Tramo autorizado · TASK-010 | La sesión determina el perfil y la propiedad de cada operación del cliente. Un operador preconfigurado atesta pagos; el cliente canjea desde su sesión; no se implementa la administración de roles de Foundation. |
| RF-004 | Ampliación futura | Generar y mostrar un QR requiere autorización y diseño de identidad; no se implementó. |
| RF-005 | Ampliación futura | No se implementó QR de identidad. La referencia de un canje confirmado no satisface este requisito. |
| RF-006 | Tramo corregido · DEF-001 | La compra manual exige atestación de pago por el empleado autenticado. Una referencia propia precargada solo acredita tras una atestación interna persistida, sin obtener el importe ni el estado de pago del cliente. No se procesa el pago. |
| RF-007 | Tramo del MVP verificado | Tasa fija de un punto por cada 10 MXN completos y confirmación o reversión conjunta con la compra. No hay tasa configurable. |
| RF-008 | Tramo ampliado · TASK-010/011 | Saldo del cliente de la sesión derivado de créditos y débitos persistidos. |
| RF-009 | Tramo ampliado · TASK-010 | Historial propio con fecha, referencia, importe y puntos, separado de las referencias pendientes. |
| RF-010 | Tramo autorizado · TASK-011 | Catálogo de recompensas activas, costo, imagen y disponibilidad según saldo. |
| RF-011 | Autorizado · CR-001 | Canje autónomo con débito transaccional y QR consultable por su titular. Sin aprobación de empleado; el registro independiente de entrega corresponde a RF-016. |
| RF-012 | Ampliación futura | Administración de recompensas; no se implementó. |
| RF-013 | Ampliación futura | Tasa configurable; no se implementó. |
| RF-014 | Ampliación futura | Gestión administrativa de empleados; no se implementó. |
| RF-015 | Ampliación futura | Supervisión, reportes y anulación; no se implementaron. |
| RF-016 | Autorizado · CR-002 y CR-003 | El empleado captura el comprobante con cámara o por referencia manual, lo verifica y registra una entrega única sin débito. |

«Diseño conceptual» conserva capacidades de Foundation sin ejecución. «Ampliación futura» identifica extensiones fuera del alcance vigente, sin compromiso ni autorización de desarrollo.

## Fichas históricas de Foundation

## RF-001 — Registro de clientes

- **Descripción:** Crear una cuenta de cliente con los datos mínimos y una credencial.
- **Actor:** CUSTOMER.
- **Prioridad:** Alta (propuesta).
- **Justificación:** Permitir incorporarse sin tarjeta física.
- **Origen:** Solicitud inicial y M01–M02.
- **Dependencias:** Sin RF previos; RNF-002.
- **Estado de validación:** NOT_EXECUTED.

**Criterios de aceptación**

1. Con datos válidos y un identificador no utilizado se crea exactamente una cuenta CUSTOMER y su perfil.
2. Datos inválidos o identificador duplicado se rechazan sin crear registros parciales.

## RF-002 — Autenticación de usuarios

- **Descripción:** Permitir iniciar y cerrar sesión a usuarios habilitados mediante credenciales.
- **Actor:** CUSTOMER, EMPLOYEE, ADMIN.
- **Prioridad:** Alta (propuesta).
- **Justificación:** Identificar al operador antes de acceder a datos o registrar acciones.
- **Origen:** M01; exigencia técnica del encargo.
- **Dependencias:** RF-001 para clientes; RF-014 para empleados; cuenta ADMIN inicial pendiente de definir; RNF-002.
- **Estado de validación:** NOT_EXECUTED.

**Criterios de aceptación**

1. Credenciales válidas de una cuenta habilitada crean una sesión con expiración.
2. Credenciales inválidas o cuenta inactiva no generan sesión.
3. Cerrar sesión invalida la sesión en el servidor; una sesión vencida o revocada no accede a rutas protegidas.

## RF-003 — Autorización por roles

- **Descripción:** Aplicar por operación permisos y propiedad desde el servidor.
- **Actor:** CUSTOMER, EMPLOYEE, ADMIN.
- **Prioridad:** Alta (propuesta).
- **Justificación:** Impedir acceso a datos y operaciones ajenos.
- **Origen:** M01; límites de actores en el encargo.
- **Dependencias:** RF-002; RNF-003 y RNF-010.
- **Estado de validación:** NOT_EXECUTED.

**Criterios de aceptación**

1. El backend rechaza operaciones protegidas sin sesión o con un rol no permitido, sin cambios.
2. Un cliente no puede consultar el perfil, QR, saldo o historial de otro; un empleado accede solo a datos necesarios.
3. Operaciones de administración, incluida la anulación, se reservan al rol ADMIN.

## RF-004 — Generación de códigos QR

- **Descripción:** Generar y mostrar al cliente autenticado su identificador QR.
- **Actor:** CUSTOMER.
- **Prioridad:** Alta (propuesta).
- **Justificación:** Sustituir la tarjeta física sin exponer datos del perfil.
- **Origen:** Solicitud inicial y M03.
- **Dependencias:** RF-001, RF-002, RF-003; RNF-010.
- **Estado de validación:** NOT_EXECUTED.

**Criterios de aceptación**

1. El cliente autenticado puede visualizar su QR en su perfil.
2. Al decodificarlo contiene solo un identificador opaco sin datos personales ni credenciales.

## RF-005 — Identificación mediante QR

- **Descripción:** Leer y validar un QR para asociar a un cliente con la operación; admitir alternativa autorizada.
- **Actor:** EMPLOYEE.
- **Prioridad:** Alta (propuesta).
- **Justificación:** Facilitar la identificación cuando hay cámara y mantener continuidad si falla.
- **Origen:** M03 y límites de seguridad del encargo.
- **Dependencias:** RF-003, RF-004; mecanismo alternativo pendiente de validar.
- **Estado de validación:** NOT_EXECUTED.

**Criterios de aceptación**

1. Un QR reconocido permite al empleado autorizado identificar al cliente con información mínima.
2. Un código no reconocido se rechaza y no cambia saldo ni historial.
3. Si no hay cámara, el mecanismo alternativo identifica al cliente solo para un empleado autorizado.
4. El QR por sí solo no autoriza una compra, consulta protegida ni canje.

## RF-006 — Registro de compras

- **Descripción:** Registrar una compra pagada asociada a un cliente y al empleado autenticado, con referencia, importe, fecha y estado.
- **Actor:** EMPLOYEE.
- **Prioridad:** Alta (propuesta).
- **Justificación:** Relacionar el consumo externo con la operación de fidelización.
- **Origen:** Solicitud inicial, M04 y RN-002.
- **Dependencias:** RF-003, RF-005, RF-007; RN-002; RNF-007.
- **Estado de validación:** NOT_EXECUTED.

**Criterios de aceptación**

1. Con cliente identificado, importe válido y confirmación de pago externo se registra la referencia, cliente, empleado, fecha y estado.
2. Una compra no pagada, importe inválido o referencia duplicada se rechaza sin escrituras parciales ni puntos adicionales.

## RF-007 — Cálculo y acreditación de puntos

- **Descripción:** Calcular en el servidor y acreditar puntos conforme al importe elegible y la tasa aplicada.
- **Actor:** EMPLOYEE (dispara la operación).
- **Prioridad:** Alta (propuesta).
- **Justificación:** Acreditar puntos reproducibles y verificables.
- **Origen:** M05 y RN-001.
- **Dependencias:** RF-006 (evento de compra), RF-013 (configuración en uso); RN-001 y RN-002; RNF-007.
- **Estado de validación:** NOT_EXECUTED.

**Criterios de aceptación**

1. Con la propuesta de $10 MXN por punto, $150 y $159 acreditan 15 cada uno; $9 acredita cero.
2. La compra y su acreditación, si corresponde, se confirman juntas o se revierten juntas.
3. Tras cambiar la tasa, una compra anterior conserva importe elegible, tasa aplicada y puntos acreditados.

## RF-008 — Consulta de saldo

- **Descripción:** Mostrar el saldo del cliente autenticado o el necesario para la operación autorizada del empleado.
- **Actor:** CUSTOMER, EMPLOYEE.
- **Prioridad:** Alta (propuesta).
- **Justificación:** Permitir decidir si se puede canjear sin exponer información innecesaria.
- **Origen:** Solicitud inicial y M02–M05.
- **Dependencias:** RF-003, RF-007, RF-011; RN-003 a RN-005.
- **Estado de validación:** NOT_EXECUTED.

**Criterios de aceptación**

1. El cliente ve su saldo resultante de acreditaciones, deducciones y reversos.
2. Un empleado puede ver el saldo del cliente identificado solo dentro de la operación autorizada.

## RF-009 — Consulta de historial

- **Descripción:** Permitir que el cliente consulte sus compras y movimientos de puntos.
- **Actor:** CUSTOMER.
- **Prioridad:** Alta (propuesta).
- **Justificación:** Explicar cómo se obtuvo el saldo y conservar la trazabilidad.
- **Origen:** Solicitud inicial y M02–M05.
- **Dependencias:** RF-003, RF-006, RF-007, RF-011, RF-015; RN-004 y RN-005.
- **Estado de validación:** NOT_EXECUTED.

**Criterios de aceptación**

1. El historial de compras muestra las propias con fecha, referencia, importe y estado, incluidas las anuladas con su estado.
2. El historial de puntos distingue créditos, débitos y compensaciones sin exponer movimientos de otro cliente.

## RF-010 — Consulta de recompensas

- **Descripción:** Mostrar recompensas activas con costo y estado de disponibilidad.
- **Actor:** CUSTOMER, EMPLOYEE.
- **Prioridad:** Alta (propuesta).
- **Justificación:** Permitir seleccionar una recompensa antes de solicitar o procesar un canje.
- **Origen:** Solicitud inicial y M06.
- **Dependencias:** RF-003, RF-012; RN-003.
- **Estado de validación:** NOT_EXECUTED.

**Criterios de aceptación**

1. El catálogo presenta nombre, costo y disponibilidad de recompensas activas.
2. Una recompensa desactivada no se ofrece y una no disponible no se presenta como canjeable.

## RF-011 — Canje autónomo de recompensas

- **Descripción:** El sistema permite que un cliente con sesión válida canjee una recompensa disponible con sus propios puntos, registre la operación y obtenga un QR como comprobante, sin autorización de un empleado.
- **Actor principal:** CUSTOMER (cliente de demostración).
- **Precondiciones:** sesión válida, titularidad de la operación, recompensa existente y activa, y saldo suficiente.
- **Prioridad:** Alta.
- **Origen:** [CR-001](../management/CR-001.md), M07, RN-003 y RN-004.
- **Dependencias vigentes:** RF-003, RF-008, RF-010; RN-003, RN-004 y RNF-007. La relación conceptual con RF-005 no es una precondición de la demo.
- **Validación:** [evidencia ejecutada de CR-001](../quality/REDEMPTION_SIMPLIFICATION.md#verificación). Pendientes el dictamen docente y la aceptación de la cafetería.

**Criterios de aceptación**

1. El cliente con sesión puede seleccionar una recompensa disponible.
2. El sistema muestra el costo antes de confirmar el canje.
3. El backend comprueba el saldo y el estado de la recompensa al confirmar.
4. El cliente confirma y ejecuta su propio canje sin aprobación del empleado.
5. Se descuentan exactamente los puntos autorizados por PostgreSQL.
6. Canje y movimiento de puntos se registran en una sola transacción.
7. El sistema genera un QR únicamente para un canje persistido y permite recuperarlo desde el historial sin debitar otra vez.
8. No se permiten saldos negativos, incluso con operaciones concurrentes.
9. Repetir la misma operación no duplica el débito; una operación intencional nueva tiene otro identificador.
10. Si falla la transacción no quedan escrituras parciales.
11. El cliente solo utiliza sus propios puntos y consulta sus propios comprobantes.

**Antecedente:** el criterio RF-011.4 de la [versión anterior reproducida en CR-001](../management/CR-001.md#antecedente-rf-011-en-la-línea-base-896d7b3) requería confirmación del empleado. Su evidencia sigue en la [remediación académica](../quality/ACADEMIC_REMEDIATION.md); no verifica el nuevo flujo.

## RF-012 — Administración de recompensas

- **Descripción:** Crear o modificar recompensas y gestionar su activación, disponibilidad manual y costo en puntos.
- **Actor:** ADMIN.
- **Prioridad:** Alta (propuesta).
- **Justificación:** Permitir mantener un catálogo simple sin inventario.
- **Origen:** M06 y alcance administrativo.
- **Dependencias:** RF-003; RN-003.
- **Estado de validación:** NOT_EXECUTED.

**Criterios de aceptación**

1. El administrador crea una recompensa con datos válidos y costo positivo en puntos; puede modificarla.
2. Activación y desactivación controlan su aparición como vigente.
3. Cambiar la disponibilidad manual afecta canjes futuros, no modifica canjes previos.
4. Cambiar el costo no altera el costo aplicado en registros previos.

## RF-013 — Configuración de la tasa de acumulación

- **Descripción:** Consultar y actualizar el importe elegible por punto con vigencia para compras futuras.
- **Actor:** ADMIN.
- **Prioridad:** Alta (propuesta).
- **Justificación:** Permitir ajustar el programa sin reescribir historial.
- **Origen:** M08 y RN-001.
- **Dependencias:** RF-003; RN-001.
- **Estado de validación:** NOT_EXECUTED.

**Criterios de aceptación**

1. El administrador puede guardar una tasa decimal positiva; cero, negativos o datos inválidos se rechazan.
2. El cambio aplica a compras futuras; no altera tasa o puntos históricos.

## RF-014 — Gestión de empleados

- **Descripción:** Dar de alta, consultar, modificar y habilitar o deshabilitar cuentas EMPLOYEE.
- **Actor:** ADMIN.
- **Prioridad:** Alta (propuesta).
- **Justificación:** Limitar la gestión operativa a personal autorizado sin borrar auditoría.
- **Origen:** M08 y límites de actores.
- **Dependencias:** RF-003; RNF-003.
- **Estado de validación:** NOT_EXECUTED.

**Criterios de aceptación**

1. El administrador registra y consulta una cuenta EMPLOYEE diferenciada de clientes y administradores.
2. El administrador actualiza datos del empleado sin alterar responsables de operaciones previas.
3. Al deshabilitar una cuenta, se impiden nuevos inicios y se invalidan sus sesiones; reactivarla no restaura sesiones previas.

## RF-015 — Supervisión, reportes y anulación de compras

- **Descripción:** Consultar clientes, compras, canjes y estadísticas básicas; anular compras conforme a la regla de negocio.
- **Actor:** ADMIN.
- **Prioridad:** Alta (propuesta).
- **Justificación:** Supervisar el programa y corregir compras conservando auditoría.
- **Origen:** M08 y RN-005.
- **Dependencias:** RF-003, RF-006, RF-007, RF-011; RN-005; RNF-007.
- **Estado de validación:** NOT_EXECUTED.

**Criterios de aceptación**

1. El administrador puede consultar clientes con los datos necesarios para supervisión.
2. El administrador puede consultar registros de compras y canjes y distinguir estados.
3. Se muestran conteos básicos de compras y canjes por periodo con datos coherentes con los registros.
4. Si corresponde anular y el saldo lo permite, se conserva la compra marcada como anulada y se registra un movimiento compensatorio por los puntos originalmente acreditados, sin duplicar el efecto ante repetición.
5. Si el saldo no alcanza o actúa un rol distinto de ADMIN, se rechaza sin modificación de saldo ni estado; si la compra no acreditó puntos, una anulación válida conserva el movimiento compensatorio con efecto cero (RN-005).

## RF-016 — Validación y entrega de recompensas

- **Descripción:** Un empleado autenticado puede validar un comprobante QR de un canje existente y registrar la entrega de la recompensa una sola vez.
- **Actor principal:** EMPLOYEE. **Actor secundario:** CUSTOMER.
- **Prioridad:** Alta. **Origen:** [CR-002](../management/CR-002.md); ampliación [CR-003](../management/CR-003.md).
- **Justificación:** Completar el ciclo de fidelización y evitar entregar otra recompensa con el mismo comprobante.
- **Dependencias:** RF-002 (sesión de empleado), RF-003 (control de acceso), RF-011 (canje persistido); RN-006 y RNF-007. El QR de identidad de RF-005 no interviene.
- **Validación:** [CR-002: evidencia](../quality/REDEMPTION_VALIDATION.md) y [CP-047–066](../quality/QUALITY_PLAN.md#cr-002-validación-y-entrega-única); [CR-003: evidencia](../quality/QR_CAMERA_SCANNER.md) y [CP-067–086](../quality/QUALITY_PLAN.md#cr-003-lectura-de-comprobantes-con-cámara).

**Criterios de aceptación**

1. Un empleado autenticado puede acceder al módulo Recompensas.
2. El sistema acepta una referencia `CAFE-CANJE:<UUID>` válida.
3. La referencia identifica un canje existente y no ambiguo en PostgreSQL.
4. Se muestran la recompensa y el costo histórico persistido.
5. Se muestra su estado de entrega.
6. La consulta no modifica datos.
7. El empleado puede registrar como entregado un canje pendiente.
8. Se registran la fecha y el identificador del empleado de la sesión.
9. Un comprobante entregado no permite registrar otra entrega.
10. Un comprobante inválido o inexistente se rechaza.
11. Registrar la entrega no genera movimientos de puntos ni altera el saldo.
12. El cliente no puede realizar operaciones exclusivas del empleado.
13. El cliente consulta el estado y recupera su comprobante desde su historial.
14. La concurrencia no permite duplicar entregas.
15. Se preservan el historial y los débitos; los canjes sin evidencia de entrega anterior no se pueden confirmar.
16. El módulo ofrece «Escanear QR» y conserva la referencia manual. Sin contexto seguro, permiso o cámara utilizable, informa la causa y permite verificar manualmente.
17. Solicita solo video por interacción explícita, muestra una vista previa con marco adaptable, prefiere la cámara trasera cuando se pueda y permite seleccionar otra si está disponible.
18. El navegador decodifica localmente; solo admite `CAFE-CANJE:<UUID>` en forma preliminar. No almacena ni transmite fotogramas. Rechaza QR ajenos sin abandonar el escaneo ni interpretar el contenido como enlace o código.
19. Una detección válida detiene la cámara y envía una sola consulta al POST existente con CSRF; el servidor valida sesión, referencia, datos y estado. No entrega automáticamente ni muestra datos del titular antes de verificar.
20. Cancelar, abandonar la pantalla o sufrir un error irrecuperable libera la cámara. El empleado puede iniciar otra captura por interacción explícita.
21. Tras verificar, solo un comprobante pendiente permite confirmar entrega. Inexistentes, entregados e históricos sin verificar no ofrecen esa acción; el registro único conserva saldo y movimientos.
