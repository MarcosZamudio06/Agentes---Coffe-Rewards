# Arquitectura vigente de la demo

Café Rewards es un monolito local. Un navegador envía formularios HTML a un único servidor FastAPI; Jinja2 genera las vistas y Tailwind se compila antes del arranque. No hay ORM, contenedores, servicios de pago ni un frontend separado.

![Presentación, servicios y acceso a datos del monolito](../modeling/arquitectura.svg)

| Límite | Responsabilidad y archivos |
|---|---|
| Presentación HTTP | [principal.py](../../principal.py), [sitio_cliente.py](../../sitio_cliente.py), [sitio_empleado.py](../../sitio_empleado.py) y plantillas Jinja2: formularios, sesión, CSRF, autorización de rutas, vista y respuesta. [sesion_demo.py](../../sesion_demo.py) conserva sesiones opacas en memoria. |
| Aplicación y reglas | [fidelizacion.py](../../fidelizacion.py), [perfiles.py](../../perfiles.py) y [recompensas.py](../../recompensas.py): elegibilidad de pago, cálculo con Decimal, propiedad, transición de canje, saldo, precio e idempotencia. Coordinan cada transacción. |
| Persistencia | [persistencia.py](../../persistencia.py) abre la conexión local, consulta, bloquea y escribe mediante Psycopg 3 y SQL parametrizado; no decide cuántos puntos se acreditan ni si se autoriza el canje. [SQL](../../sql/) define claves, restricciones y migraciones. |

## Límites transaccionales

- **Compra manual:** empleado autorizado, atestación explícita y datos válidos. La compra con evidencia y su movimiento se guardan juntos. Una referencia repetida no añade otro crédito.
- **Referencia precargada:** la atestación del empleado queda registrada antes de acreditar; la acreditación bloquea el perfil y la referencia, exige evidencia existente y confirma compra, crédito y consumo de la referencia juntos. La atestación previa no se elimina si falla la acreditación.
- **Canje autónomo:** FastAPI exige sesión del cliente y CSRF. El servicio adquiere el bloqueo de la operación y del perfil; devuelve un canje propio ya persistido si la identidad y recompensa coinciden. Para una operación nueva, revalida precio, actividad y saldo y confirma canje y movimiento en una transacción. El GET posterior obtiene el comprobante propio y genera el QR; un fallo de presentación no repite el débito. Véase [CR-001](../management/CR-001.md).
- **Histórico:** el saldo se deriva de movimientos. La migración 003 conserva evidencia de pago y deja `solicitudes_canjes` como historial; el flujo nuevo no escribe allí ni convierte pendientes. Una referencia histórica pendiente se rechaza sin débito; un canje persistido sigue consultable.

La aplicación se ejecuta en loopback, con un único proceso y un operador ficticio preconfigurado. El acceso por correo del cliente identifica un perfil, no acredita su identidad para producción. Véanse la [secuencia de compra](../modeling/secuencia-compra.svg), el [modelo físico](../modeling/entidad-relacion.svg), el [arranque](../../README.md) y las [decisiones](ARCHITECTURE_DECISIONS.md).
