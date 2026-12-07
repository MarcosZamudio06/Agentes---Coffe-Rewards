# Modelado académico de Café Rewards

Ocho diagramas para la revisión académica. El proceso real de la cafetería no se levantó: el **AS-IS es hipotético**. El **TO-BE** modela el recorrido propuesto para el MVP; su comportamiento técnico está respaldado por [TASK-006](../quality/VALIDATION_REPORT.md). El sistema conceptual de Foundation incluye ampliaciones que no existen en la aplicación congelada.

| Figura | Nivel representado | Evidencia o fuente |
|---|---|---|
| 1. [Procesos AS-IS y TO-BE](processes/README.md) | Hipótesis y objetivo académico | [Alcance](../project/MVP_SCOPE.md) y [ENT-001 pendiente](../requirements/elicitation/INTERVIEW.md). |
| 2. [BPMN-001](bpmn/README.md) | TO-BE de compra y acreditación | CU-003 y CU-004; fuente editable no ejecutable. |
| 3. [Casos de uso UML](uml/README.md#casos-de-uso) | Sistema conceptual | Tres actores y ocho fichas; CU-003 y CU-004 tienen un tramo verificado. |
| 4. [Modelo de dominio](dominio.svg) | Sistema conceptual | Conceptos y relaciones de negocio, sin tecnología. |
| 5. [Clases UML](uml/README.md#clases) | Sistema conceptual | Diez clases con responsabilidades y multiplicidades; no son clases Python. |
| 6. [Entidad–relación](entidad-relacion.svg) | PostgreSQL físico histórico | Tres tablas del esquema original. Véase el [modelo físico ampliado](#modelo-físico-ampliado-task-010011). |
| 7. [Arquitectura](arquitectura.svg) | MVP implementado | Aplicación monolítica local y ruta a PostgreSQL. |
| 8. [Secuencia de registro](secuencia-compra.svg) | MVP implementado | Validación, transacción y consulta posterior; no incluye cobro. |

## Clases conceptuales propuestas

| N.º | Concepto | Propósito en el dominio |
|---:|---|---|
| 1 | Usuario | Persona con identidad para autenticación y acceso. |
| 2 | Cliente | Participante con puntos, historial y derecho a solicitar recompensas. |
| 3 | Empleado | Operador que identifica clientes y registra compras y canjes. |
| 4 | Administrador | Responsable de configuración, supervisión y anulaciones autorizadas. |
| 5 | Compra | Registro de consumo ya pagado con referencia y estado conceptual. |
| 6 | MovimientoPuntos | Efecto histórico y auditable de una operación sobre el saldo. |
| 7 | Recompensa | Beneficio con costo en puntos, vigencia y disponibilidad manual. |
| 8 | Canje | Registro de una entrega autorizada y del costo aplicado. |
| 9 | CodigoQR | Identificador opaco empleado para reconocer al cliente. |
| 10 | ProgramaFidelizacion | Configuración y políticas de acumulación y canje. |

Estas diez clases conceptuales **no implican diez tablas ni diez clases Python**. El modelo de dominio expresa conceptos y vínculos; las clases UML añaden atributos, responsabilidades y multiplicidades, sin imponer estructura de implementación.

## Modelo físico ampliado (TASK-010/011)

```mermaid
erDiagram
  CLIENTES ||--o{ COMPRAS : realiza
  CLIENTES ||--o{ REFERENCIAS_PENDIENTES : posee
  COMPRAS |o--o| REFERENCIAS_PENDIENTES : consume
  CLIENTES ||--o{ CANJES : confirma
  RECOMPENSAS ||--o{ CANJES : identifica
  COMPRAS |o--o| MOVIMIENTOS_PUNTOS : acredita
  CANJES |o--o| MOVIMIENTOS_PUNTOS : descuenta
```

El [DDL original](../../sql/esquema.sql) se conserva. La [migración de perfiles](../../sql/001_perfiles_referencias.sql) agrega correo canónico único (nulo para registros históricos sin cuenta) y referencias con importe, fecha y cliente. Una referencia consumida apunta a su compra; la clave foránea compuesta exige que coincidan cliente y referencia.

La [migración de canjes](../../sql/002_recompensas_canjes.sql) agrega catálogo y canjes, y amplía los orígenes posibles del movimiento. Cada movimiento apunta a **una compra o un canje, nunca ambos**. El saldo no se almacena: suma movimientos del cliente. Cada canje guarda su costo histórico; la aplicación crea un único débito dentro de la misma transacción y serializa decisiones de saldo por cliente.

## Modelo físico de PostgreSQL (TASK-006, histórico)

![Tres tablas PostgreSQL con tipos, unicidad y restricciones](entidad-relacion.svg)

La fuente es [esquema.sql](../../sql/esquema.sql). Las tres claves primarias son `INTEGER GENERATED ALWAYS AS IDENTITY`. Todo campo no clave de las tres tablas es `NOT NULL` y las claves foráneas no declaran borrado en cascada. El DDL exige un cliente por compra y permite de cero a varias compras por cliente; cada movimiento apunta a exactamente una compra y solo se admite cero o un movimiento por compra a nivel físico. En el camino de éxito, la aplicación confirma **una compra y un movimiento**, incluso si la acreditación es cero, en la misma transacción. No existe columna de saldo: la consulta lo deriva de los movimientos persistidos.

**Estado documental:** figuras elaboradas para revisión; pendientes de contraste del AS-IS con la cafetería, rúbrica oficial y aprobación académica. Ninguno de esos pendientes convierte un modelo conceptual en funcionalidad entregada.
