# Casos de uso de Café Rewards

Se documentan las ocho fichas de Foundation. Los actores CUSTOMER, EMPLOYEE y ADMIN son roles conceptuales; no hay cuentas ni autenticación en la demo. El expositor representa a EMPLOYEE y opera sobre clientes ficticios precargados. Solo se implementaron y verificaron tramos de CU-003 y CU-004, según el [alcance vigente](../../project/MVP_SCOPE.md) y el [informe de validación](../../quality/VALIDATION_REPORT.md). Las fichas no constituyen flujos aprobados por la cafetería.

## CU-001 — Registrar cliente

- **Actor:** CUSTOMER, persona interesada en incorporarse; no incluye altas de empleados.
- **Objetivo:** ingresar al programa con una cuenta de cliente.
- **Precondiciones:** el alta está habilitada y se dispone de los datos mínimos requeridos, pendientes de confirmación.
- **Flujo principal:** la persona solicita el alta, proporciona el identificador y la credencial propuestos, y el sistema valida los datos y crea la cuenta y el perfil.
- **Flujos alternativos:** ante datos inválidos o identificador duplicado, el sistema informa el problema y no hace escrituras parciales.
- **Postcondiciones:** existe una sola cuenta CUSTOMER con su perfil, o el sistema permanece sin cambios.
- **Requisitos relacionados:** RF-001, RNF-002.
- **Estado de implementación:** diseño conceptual; no implementado ni verificado. La precarga no es un alta pública.

## CU-002 — Iniciar sesión

- **Actores:** CUSTOMER, EMPLOYEE y ADMIN, con cuentas conceptuales habilitadas.
- **Objetivo:** iniciar una sesión y reconocer el ámbito de acceso del usuario.
- **Precondiciones:** existe una cuenta con credenciales y un rol asignado; el inicio de sesión está disponible.
- **Flujo principal:** el actor presenta las credenciales, el sistema comprueba que coinciden con una cuenta habilitada y abre una sesión con expiración.
- **Flujos alternativos:** credenciales inválidas o cuenta deshabilitada no generan sesión; cerrar sesión la invalida, y una sesión vencida o revocada no habilita operaciones protegidas.
- **Postcondiciones:** sesión válida con rol asociado, o ningún acceso concedido.
- **Requisitos relacionados:** RF-002, RF-003, RNF-002, RNF-003.
- **Estado de implementación:** diseño conceptual; no implementado ni verificado.

## CU-003 — Registrar compra y acumular puntos

- **Actor:** EMPLOYEE en Foundation; en la demo, la persona que expone representa al empleado. CUSTOMER corresponde al registro ficticio, sin interacción directa con la aplicación.
- **Objetivo:** conservar una compra ya pagada y acreditar sus puntos sin duplicarla.
- **Precondiciones:** la compra se pagó fuera del sistema, existe un cliente ficticio precargado y la aplicación local tiene acceso a PostgreSQL. Foundation preveía un empleado autenticado y un mecanismo autorizado de identificación.
- **Flujo principal:** 1) El expositor consulta al cliente por código. 2) Introduce referencia e importe. 3) El servidor valida los datos y calcula un punto por cada 10 MXN completos. 4) Registra compra y movimiento juntos en una transacción. 5) Muestra confirmación y permite consultar el saldo e historial actualizados.
- **Flujos alternativos:** cliente inexistente impide registrar; importe inválido o referencia vacía se rechazan; referencia repetida no suma puntos; si falla la acreditación, se revierte el registro de compra.
- **Postcondiciones:** quedan persistidos una compra y un movimiento asociado, incluso para cero puntos; si se rechaza la operación, no se registra la compra ni se acredita. No se ejecuta ni verifica un cobro.
- **Requisitos relacionados:** RF-006, RF-007, RN-001, RN-002 y tramo de RNF-007; RF-003 y RF-005 solo como dependencias históricas.
- **Estado de implementación:** tramo MVP implementado y verificado en TASK-006. Sin cuenta de empleado, QR, pago ni tasa configurable.

## CU-004 — Consultar saldo e historial

- **Actores:** CUSTOMER en la propuesta para consultar su propio perfil, QR, saldo e historial; EMPLOYEE para la consulta operativa. En la demo consulta el expositor.
- **Objetivo:** mostrar el saldo que corresponde al cliente y las compras que explican los puntos.
- **Precondiciones:** existe un cliente ficticio precargado y se conoce su código. Foundation planteaba comprobación de sesión y permisos.
- **Flujo principal:** 1) El expositor introduce el código. 2) El sistema identifica al cliente y consulta sus puntos y compras. 3) Presenta saldo e historial, con referencia, fecha, importe y puntos por compra. 4) Al consultar nuevamente se recuperan los datos persistidos.
- **Flujos alternativos:** un código desconocido muestra error; un cliente sin compras presenta saldo cero e historial vacío. Foundation contemplaba rechazo por falta de sesión o titularidad, que no forma parte de la demo.
- **Postcondiciones:** se muestran datos del cliente seleccionado sin modificarlos; una consulta rechazada no escribe.
- **Requisitos relacionados:** RF-008, RF-009, RN-004; RF-003 y RF-004 corresponden al diseño conceptual.
- **Estado de implementación:** tramo MVP implementado y verificado en TASK-006. Sin acceso del cliente autenticado, perfil, QR ni visualización de débitos o compensaciones.

## CU-005 — Consultar y canjear recompensa

- **Actores:** CUSTOMER solicita el canje presencialmente; EMPLOYEE lo procesa y confirma en el diseño conceptual.
- **Objetivo:** entregar una recompensa a cambio de los puntos aplicados en el momento del canje.
- **Precondiciones:** cliente identificado, empleado autorizado, recompensa activa y disponible, y saldo suficiente.
- **Flujo principal:** el cliente consulta las recompensas disponibles y solicita una; el empleado identifica al cliente, selecciona la recompensa y confirma; el sistema vuelve a verificar el saldo y guarda el canje y su deducción juntos.
- **Flujos alternativos:** ante saldo insuficiente, recompensa inactiva o no disponible, o actor no autorizado, la solicitud se rechaza sin cambios. La solicitud de un cliente no confirma un canje por sí sola.
- **Postcondiciones:** se conserva el canje con el costo aplicado y su deducción, o no se modifica el saldo.
- **Requisitos relacionados:** RF-003, RF-005, RF-008, RF-010, RF-011, RN-003, RN-004.
- **Estado de implementación:** escenario conceptual de ampliación; no implementado ni verificado.

## CU-006 — Administrar programa de recompensas

- **Actor:** ADMIN en el diseño conceptual.
- **Objetivo:** mantener el catálogo de recompensas y la tasa de acumulación para operaciones futuras, sin gestionar inventario.
- **Precondiciones:** hay un administrador autenticado y autorizado, y se dispone de los valores propuestos para la actualización.
- **Flujo principal:** el administrador consulta la configuración, elige una recompensa o la tasa, introduce los valores y confirma; el sistema valida y conserva la configuración vigente para operaciones posteriores.
- **Flujos alternativos:** costo o tasa no positivos, configuración inválida o acceso no autorizado impiden guardar; la desactivación de una recompensa incide en su disponibilidad futura, no en los canjes previos.
- **Postcondiciones:** se actualiza la configuración futura sin reescribir el historial, o no hay cambios.
- **Requisitos relacionados:** RF-003, RF-012, RF-013, RN-001, RN-003.
- **Estado de implementación:** escenario conceptual de ampliación; no implementado ni verificado. La tasa fija del MVP no es un panel de configuración.

## CU-007 — Administrar empleados

- **Actor:** ADMIN en el diseño conceptual; EMPLOYEE es la cuenta administrada.
- **Objetivo:** mantener las cuentas del personal que operaría el programa.
- **Precondiciones:** existe un administrador autenticado y autorizado; para modificar o deshabilitar una cuenta, esta debe existir.
- **Flujo principal:** el administrador solicita registrar o consultar una cuenta EMPLOYEE, actualiza sus datos o ajusta si está habilitada; el sistema valida y confirma los cambios.
- **Flujos alternativos:** identificador duplicado, datos inválidos o acceso no autorizado no producen cambios. Si se deshabilita una cuenta, se invalidan sus sesiones; al reactivarla no se recuperan.
- **Postcondiciones:** la cuenta refleja los datos y estado autorizados y conserva su referencia en operaciones previas; ante un rechazo no hay cambios.
- **Requisitos relacionados:** RF-002, RF-003, RF-014, RNF-003.
- **Estado de implementación:** escenario conceptual de ampliación; no implementado ni verificado.

## CU-008 — Supervisar operaciones y anular compras

- **Actor:** ADMIN en el diseño conceptual.
- **Objetivo:** consultar operaciones y estadísticas básicas, y corregir un registro con trazabilidad cuando corresponda.
- **Precondiciones:** administrador autenticado y autorizado; para anular, existe una compra todavía no anulada y el saldo permite compensar sus puntos.
- **Flujo principal:** el administrador consulta clientes, compras, canjes y conteos del período; si procede, selecciona una compra y confirma su anulación. El sistema marca la compra y guarda el movimiento compensatorio por los puntos originales, incluso si son cero.
- **Flujos alternativos:** una consulta no modifica datos; una anulación sin permiso o con saldo insuficiente no cambia la compra ni los puntos; repetir una anulación no genera otro movimiento.
- **Postcondiciones:** el historial se conserva; si hubo anulación válida queda una sola compensación, y si fue rechazada no cambia el estado.
- **Requisitos relacionados:** RF-003, RF-006, RF-007, RF-011, RF-015, RN-005.
- **Estado de implementación:** escenario conceptual de ampliación; no implementado ni verificado. El rollback de una compra no confirmada no es una anulación.

La [matriz de trazabilidad](../TRACEABILITY_MATRIX.md) diferencia los enlaces propuestos de Foundation y los tramos verificados. Si se aplican los instrumentos de levantamiento, los hallazgos deben revisarse explícitamente antes de modificar o aprobar estas fichas.
