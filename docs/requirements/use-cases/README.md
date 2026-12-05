# Catálogo inicial de casos de uso

Foundation solo identifica propósito y límites. Las fichas detalladas se elaborarán tras validar requisitos y analizar los procesos. No hay flujos aprobados.

| ID y nombre | Propósito | Alcance inicial |
|---|---|---|
| CU-001 — Registrar cliente | Incorporar a una persona al programa. | Alta pública como CUSTOMER; excluye alta de empleados. |
| CU-002 — Iniciar sesión | Identificar a un usuario habilitado. | Autenticación para los tres roles y manejo inicial de sesión; sin proveedores externos. |
| CU-003 — Registrar compra y acumular puntos | Reconocer una compra elegible ya pagada. | Identificación del cliente por empleado, referencia única y acreditación atómica; excluye pago. |
| CU-004 — Consultar saldo e historial | Entender el saldo y su procedencia. | CUSTOMER consulta su perfil, QR, saldo, compras y movimientos propios; EMPLOYEE consulta solo el saldo operacional. |
| CU-005 — Consultar y canjear recompensa | Entregar una recompensa por puntos. | CUSTOMER consulta y solicita presencialmente; EMPLOYEE identifica y confirma; no existe autoservicio de canje. |
| CU-006 — Administrar programa de recompensas | Mantener catálogo y pauta de acumulación. | ADMIN gestiona recompensas, disponibilidad manual y tasa futura; excluye inventario. |
| CU-007 — Administrar empleados | Controlar el personal que opera el programa. | ADMIN registra, consulta, modifica y habilita o deshabilita cuentas EMPLOYEE. |
| CU-008 — Supervisar operaciones y anular compras | Revisar resultados y corregir registros sin borrar historial. | ADMIN consulta clientes, compras, canjes y estadísticas y anula bajo condiciones. |

**Insumos:** [MVP](../../project/MVP_SCOPE.md), [requisitos](../FUNCTIONAL_REQUIREMENTS.md), [reglas](../BUSINESS_RULES.md) y resultados futuros de elicitud. **Estado:** ocho identificaciones propuestas, cero fichas completas. **Criterio de finalización:** ficha con identificador, nombre, descripción, actor principal, actores secundarios, precondiciones, disparador, flujo principal, alternativas, excepciones, postcondiciones, requisitos y reglas relacionadas; revisar contra la [matriz](../TRACEABILITY_MATRIX.md).
