# Casos de uso de Café Rewards

Se conservan nueve fichas y tres actores del diseño. Los tramos de la demo no convierten al rol ADMIN ni al QR de identidad en funciones implementadas. Las relaciones tipadas son una proyección de la [matriz canónica](../TRACEABILITY_MATRIX.md). Para saber qué se ejecutó, consulta el [plan de calidad](../../quality/QUALITY_PLAN.md) y el registro de evidencia correspondiente.

## CU-001 — Registrar cliente

- **Actor:** CUSTOMER, persona interesada en incorporarse; no incluye altas de empleados.
- **Objetivo:** ingresar al programa con una cuenta de cliente.
- **Precondiciones:** el alta está habilitada y se dispone de los datos mínimos requeridos, pendientes de confirmación.
- **Flujo principal:** la persona solicita el alta, proporciona el identificador y la credencial propuestos, y el sistema valida los datos y crea la cuenta y el perfil.
- **Flujos alternativos:** ante datos inválidos o identificador duplicado, el sistema informa el problema y no hace escrituras parciales.
- **Postcondiciones:** existe una sola cuenta CUSTOMER con su perfil, o el sistema permanece sin cambios.
- **Estado de implementación:** diseño conceptual; no implementado ni verificado. La precarga no es un alta pública.
- **Relaciones RF–CU:**
  - Realización: RF-001
  - Dependencia: —
  - Consulta: —
  - Transversal: —

## CU-002 — Iniciar sesión

- **Actores:** CUSTOMER y EMPLOYEE en la demo; ADMIN corresponde exclusivamente al diseño futuro.
- **Objetivo:** iniciar una sesión y reconocer qué operaciones puede realizar la persona.
- **Precondiciones:** cliente ficticio precargado o acceso de empleado autorizado por configuración local.
- **Flujo principal:** el cliente entra con su correo precargado para consultar su propio perfil. El empleado se identifica por el mecanismo independiente para las operaciones de empleado. La aplicación verifica el ámbito de sesión en cada acción protegida.
- **Flujos alternativos:** identificador no admitido o credencial de empleado incorrecta no conceden el acceso correspondiente. Una sesión de cliente no concede autorización de empleado.
- **Postcondiciones:** sesión local con el ámbito correcto, o ningún acceso concedido.
- **Estado de implementación:** tramo local. El correo precargado no comprueba su posesión y no existe un sistema administrativo de cuentas, revocación central ni autenticación de producción.
- **Relaciones RF–CU:**
  - Realización: RF-002
  - Dependencia: —
  - Consulta: —
  - Transversal: RF-003

## CU-003 — Registrar compra y acumular puntos

- **Actores:** EMPLOYEE registra la compra pagada o aporta su evidencia interna; CUSTOMER puede acreditar una referencia propia precargada cuando su pago ya está confirmado.
- **Objetivo:** conservar una compra pagada y acreditar sus puntos sin duplicarla.
- **Precondiciones:** el pago ocurre fuera del sistema; existe un cliente identificado y la aplicación local tiene acceso a PostgreSQL. La identificación por QR del diseño original es una dependencia conceptual, no un paso de la demo.
- **Flujo principal:** el sistema obtiene la identidad del cliente y verifica la evidencia de pago para la referencia. Valida el importe, calcula un punto por cada 10 MXN completos en el servidor y confirma compra y movimiento en una sola transacción. El cliente consulta saldo e historial después del éxito.
- **Flujos alternativos:** sin evidencia de pago, cliente inexistente, referencia ajena/repetida o importe inválido, no se registra una compra nueva ni se acreditan puntos. Un fallo de acreditación revierte toda la operación.
- **Postcondiciones:** compra identificable con su confirmación interna de pago y un único movimiento, incluso de cero puntos; un rechazo no altera el saldo. Confirmar evidencia interna no cobra ni verifica una liquidación bancaria.
- **Estado de implementación:** tramo local sin integración de pagos, escáner ni tasa configurable.
- **Relaciones RF–CU:**
  - Realización: RF-006, RF-007
  - Dependencia: RF-005
  - Consulta: —
  - Transversal: RF-003

## CU-004 — Consultar saldo e historial

- **Actores:** CUSTOMER consulta su propio perfil; EMPLOYEE consulta el saldo necesario en el recorrido de una operación.
- **Objetivo:** mostrar el saldo y el historial que explican los puntos del cliente.
- **Precondiciones:** cliente identificado y consulta habilitada dentro del ámbito de sesión correspondiente.
- **Flujo principal:** el cliente abre su perfil y consulta su saldo e historial de compras; la aplicación lee datos persistidos. En el diseño conceptual, el propio cliente también abre desde el perfil su QR de identidad (RF-004). Ese ramal no existe en la demo.
- **Flujos alternativos:** una sesión no autorizada no recibe datos protegidos. Un cliente sin compras presenta un saldo derivado de sus movimientos disponibles y un historial de compras vacío.
- **Postcondiciones:** se muestran datos propios o de la operación permitida sin modificar el saldo.
- **Estado de implementación:** tramo local de saldo e historial sin QR de identidad ni compensaciones por anulación.
- **Relaciones RF–CU:**
  - Realización: RF-004, RF-008, RF-009
  - Dependencia: —
  - Consulta: —
  - Transversal: RF-003

## CU-005 — Consultar y canjear recompensa

- **Actor principal:** CUSTOMER. EMPLOYEE conserva sus responsabilidades de compra en CU-003, no participa en este caso.
- **Objetivo:** canjear con puntos propios y obtener un comprobante después de confirmar.
- **Precondiciones:** sesión del titular, recompensa existente y activa, saldo suficiente.
- **Flujo principal:** 1) El cliente abre el catálogo y revisa costo, saldo actual y saldo previsto. 2) Confirma el canje. 3) El servidor valida sesión, precio, disponibilidad, saldo y operación. 4) Confirma canje y débito juntos. 5) Presenta el QR, fecha y saldo actualizado; el cliente puede volver a abrir el comprobante desde su historial.
- **Flujos alternativos:** falta de sesión, cuenta ajena, recompensa inactiva, costo cambiado o saldo insuficiente no generan un canje. Fallo transaccional revierte todo. Repetición devuelve el canje propio ya registrado; un fallo de presentación permite volver a cargar el QR por GET.
- **Postcondiciones:** canje y débito únicos, historial accesible al titular, sin aprobación humana; CU-009 registra por separado la entrega de un canje confirmado.
- **Estado de implementación:** tramo local autorizado por [CR-001](../../management/CR-001.md).
- **Relaciones RF–CU:**
  - Realización: RF-010, RF-011
  - Dependencia: RF-005, RF-008
  - Consulta: —
  - Transversal: RF-003

## CU-006 — Administrar programa de recompensas

- **Actor:** ADMIN en el diseño conceptual.
- **Objetivo:** mantener el catálogo de recompensas y la tasa de acumulación para operaciones futuras, sin gestionar inventario.
- **Precondiciones:** hay un administrador autenticado y autorizado, y se dispone de los valores propuestos para la actualización.
- **Flujo principal:** el administrador consulta la configuración, elige una recompensa o la tasa, introduce los valores y confirma; el sistema valida y conserva la configuración vigente para operaciones posteriores.
- **Flujos alternativos:** costo o tasa no positivos, configuración inválida o acceso no autorizado impiden guardar; la desactivación de una recompensa incide en su disponibilidad futura, no en los canjes previos.
- **Postcondiciones:** se actualiza la configuración futura sin reescribir el historial, o no hay cambios.
- **Estado de implementación:** escenario conceptual de ampliación; no implementado ni verificado. La tasa fija del MVP no es un panel de configuración.
- **Relaciones RF–CU:**
  - Realización: RF-012, RF-013
  - Dependencia: —
  - Consulta: —
  - Transversal: RF-003

## CU-007 — Administrar empleados

- **Actor:** ADMIN en el diseño conceptual; EMPLOYEE es la cuenta administrada.
- **Objetivo:** mantener las cuentas del personal que operaría el programa.
- **Precondiciones:** existe un administrador autenticado y autorizado; para modificar o deshabilitar una cuenta, esta debe existir.
- **Flujo principal:** el administrador solicita registrar o consultar una cuenta EMPLOYEE, actualiza sus datos o ajusta si está habilitada; el sistema valida y confirma los cambios.
- **Flujos alternativos:** identificador duplicado, datos inválidos o acceso no autorizado no producen cambios. Si se deshabilita una cuenta, se invalidan sus sesiones; al reactivarla no se recuperan.
- **Postcondiciones:** la cuenta refleja los datos y estado autorizados y conserva su referencia en operaciones previas; ante un rechazo no hay cambios.
- **Estado de implementación:** escenario conceptual de ampliación; no implementado ni verificado.
- **Relaciones RF–CU:**
  - Realización: RF-014
  - Dependencia: RF-002
  - Consulta: —
  - Transversal: RF-003

## CU-008 — Supervisar operaciones y anular compras

- **Actor:** ADMIN en el diseño conceptual.
- **Objetivo:** consultar operaciones y estadísticas y, cuando corresponda, anular con trazabilidad.
- **Precondiciones:** ADMIN autenticado y autorizado; para anular, compra todavía no anulada y saldo suficiente para compensar.
- **Flujo principal:** el administrador consulta clientes, compras previamente registradas (RF-006), sus puntos históricos (RF-007), canjes ya registrados (RF-011) y conteos. Si procede, confirma la anulación por RF-015; se conserva el registro de compra y se agrega un movimiento de compensación por los puntos originales, incluso si son cero.
- **Flujos alternativos:** consultar no registra compras, no acredita puntos y no confirma canjes. La anulación sin permiso o saldo suficiente no modifica datos; repetirla no produce otra compensación.
- **Postcondiciones:** el historial se conserva; si hubo anulación válida queda una sola compensación.
- **Estado de implementación:** fuera de alcance; no implementado ni verificado. Ni el rollback de una transacción ni la confirmación del canje por el cliente constituyen supervisión o anulación administrativa.
- **Relaciones RF–CU:**
  - Realización: RF-015
  - Dependencia: —
  - Consulta: RF-006, RF-007, RF-011
  - Transversal: RF-003

## CU-009 — Validar y entregar recompensa

- **Actor principal:** EMPLOYEE. **Actor secundario:** CUSTOMER, que presenta su comprobante y consulta su estado.
- **Objetivo:** validar el comprobante y registrar una sola entrega sin modificar el canje ni el saldo.
- **Precondiciones y disparador:** empleado con sesión válida, cliente con un canje confirmado que presenta el QR para recibir su recompensa.
- **Flujo principal:**
  1. El empleado abre Recompensas, pulsa **Escanear QR**, concede el permiso y coloca el comprobante en el recuadro.
  2. El navegador decodifica y comprueba el formato de la referencia, cierra la cámara y envía la consulta con el formulario existente.
  3. El servidor comprueba sesión, CSRF y referencia; si procede, presenta la imagen y el nombre de la recompensa, titular, costo histórico, fecha, estado y referencia sin escribir.
  4. Si está pendiente, el empleado pulsa **Confirmar entrega**. El servidor comprueba sesión, CSRF y el estado actual; registra fecha y empleado de forma atómica.
  5. Tras el aviso de registro, el empleado entrega la recompensa y puede escanear otro QR. El titular recarga el historial o reabre el comprobante para leer el nuevo estado.
- **Flujo alternativo:** el empleado introduce manualmente la referencia y pulsa **Verificar código**; el flujo continúa en el paso 3.
- **Excepciones de captura:** falta de permiso, cámara no disponible u ocupada, contexto inseguro o navegador incompatible: informar y conservar el método manual. QR ajeno: avisar y seguir escaneando. Cancelación: cerrar la cámara sin consultar.
- **Excepciones de verificación y entrega:** código inválido, inexistente o ambiguo: informar y permitir consultar otro. Comprobante entregado: avisar de la reutilización, sin acción adicional. Histórico: indicar que no se puede verificar su entrega. Sesión ausente o incorrecta y CSRF inválido: negar la operación. Fallo de persistencia: no anunciar éxito; si el resultado se desconoce, verificar el código antes de entregar. Si se repite la confirmación o pierde una carrera, no mostrar otra entrega.
- **Postcondiciones:** el canje queda entregado una vez, con registro auditable local; no hay otro movimiento de puntos ni cambia el saldo.
- **Estado de implementación:** [CR-002: validación y entrega](../../quality/REDEMPTION_VALIDATION.md); [CR-003: captura con cámara y estado de verificación](../../quality/QR_CAMERA_SCANNER.md).
- **Relaciones RF–CU:**
  - Realización: RF-016
  - Dependencia: RF-011
  - Consulta: —
  - Transversal: RF-003
