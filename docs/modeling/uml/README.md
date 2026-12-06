# UML — sistema conceptual y tramo de demostración

Los tres actores y las clases representan el **sistema conceptual**, no cuentas, tablas ni módulos instalados. Solo los tramos de **CU-003** (compra y puntos) y **CU-004** (saldo e historial) se implementaron y verificaron. El expositor actúa como EMPLOYEE sin autenticación; el cliente es un registro ficticio y no inicia sesión.

## Casos de uso

![Límite del sistema, tres actores conceptuales y ocho casos CU-001 a CU-008](casos-de-uso.svg)

Las asociaciones remiten a las [ocho fichas](../../requirements/use-cases/README.md). El resaltado no incluye las partes de esos casos que dependen de QR, cuentas, perfil, autorización o modificaciones de saldo distintas de acreditación.

## Clases

![Diez clases conceptuales, con atributos, responsabilidades y multiplicidades](clases.svg)

- Usuario conserva la identidad conceptual de cada perfil. Los vínculos con Cliente, Empleado y Administrador no imponen herencia ni constituyen cuentas implementadas.
- Un Cliente puede registrar varias Compras y solicitar varios Canjes; cada uno corresponde a un cliente. Un código QR conceptual identifica a un cliente; el perfil puede no disponer de código. El MVP no usa ese concepto, sino un código manual.
- Compra puede originar movimientos conceptuales de acreditación o compensación; la compensación no existe en el MVP. Un Canje confirmado tendría un débito, ligado a una Recompensa; el Programa define la oferta. Un movimiento conceptual se atribuye a un origen, no a una compra y un canje simultáneos.
- El [esquema físico](../README.md#modelo-físico-de-postgresql) se verifica contra SQL y no se deduce del modelo conceptual.
