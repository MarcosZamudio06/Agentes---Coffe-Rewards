# Validación del MVP — TASK-006

**Resultado: PASS para la demostración académica local.** La suite existente aprobó 18 de 18 pruebas y el recorrido manual completó el registro, la consulta y los rechazos previstos. No fue necesario cambiar el código ni agregar pruebas.

## Objetivo

Comprobar que se puede identificar a un cliente ficticio, registrar una compra ya pagada, consultar los puntos e historial persistidos y rechazar entradas inválidas sin registrar compras nuevas. El [README](../../README.md) contiene el guion para repetir la demostración.

## Entorno

| Componente | Configuración utilizada |
|---|---|
| Sistema y herramientas | macOS 27.0.1, Python 3.14.6 y Pytest 8.4.2. |
| Base de datos | PostgreSQL 17.12 (Homebrew), `127.0.0.1:5434`. Demo: `cafe_rewards`; pruebas: `cafe_rewards_test`, con esquemas aislados. No se usaron los puertos 5432 ni 5433. |
| Aplicación | FastAPI con Uvicorn en `127.0.0.1:8000`, HTML y Jinja2, Tailwind CSS 4.3.5 recompilado localmente. |
| Navegador | Chromium, recorrido interactivo. Escritorio de 1200 px de ancho y ventana de 390 × 844 px; no se usó un dispositivo móvil físico. |

## Casos ejecutados

### Suite existente

Una ejecución: `python -B -m pytest -p no:cacheprovider -vv -rs tests/`. **18 aprobadas, 0 fallidas, 0 omitidas en 0.36 s.** Se registró una advertencia de deprecación de Starlette/AnyIO que no afectó el resultado. Al finalizar no quedaron esquemas de prueba.

| Caso | Resultado esperado | Resultado obtenido | Estado |
|---|---|---|---|
| Suite funcional y de integración | Las 18 pruebas pasan, incluidas las cuatro integraciones contra PostgreSQL. | La suite completa pasó. Las integraciones cubrieron acreditación de 15 puntos para 159 MXN y de 0 para 9 MXN, persistencia, duplicado, rechazo de cliente inexistente y reversión al fallar la acreditación. | PASS |

### Recorrido manual e inspección visual

| Caso | Resultado esperado | Resultado obtenido | Estado |
|---|---|---|---|
| Abrir el inicio | Se muestra el título y el formulario; el CSS carga. | `GET /` y el CSS devolvieron 200. La página mostró «Café Rewards» y el formulario de identificación. | PASS |
| Identificar al cliente | Se muestra el nombre correspondiente al código ficticio. | `DEMO-002` mostró a Diego Robledo. | PASS |
| Consultar saldo inicial | El cliente sin compras muestra 0 puntos e historial vacío. | `DEMO-002` mostró 0 puntos y ningún registro. | PASS |
| Registrar 159 MXN | Una referencia nueva se acepta y se muestra la confirmación. | `ENSAYO-T006-20261205-R1`: `POST /compras` 303, seguido de `GET` 200 con mensaje de éxito. | PASS |
| Acreditar puntos | La compra suma 15 puntos. | El saldo pasó de 0 a 15 puntos. | PASS |
| Actualizar el historial | Se muestra fecha, referencia, importe y puntos de la compra. | El historial mostró la referencia nueva, 159.00 MXN y 15 puntos. | PASS |
| Volver a consultar | Saldo e historial se conservan en una nueva petición. | Una navegación nueva sin el parámetro de confirmación devolvió 200, 15 puntos y la misma compra. | PASS |
| Reenviar la referencia | El duplicado se rechaza sin efectos adicionales. | `POST /compras` 409 y mensaje de rechazo. Al consultar de nuevo, el saldo seguía en 15. PostgreSQL confirmó una sola compra y un solo movimiento. | PASS |
| Registrar un importe inválido | El importe 0 se rechaza sin escritura. | `POST /compras` 422 y mensaje de importe mayor que cero. La referencia `ENSAYO-T006-20261205-INVALIDO` no existe en PostgreSQL. | PASS |
| Consultar cliente inexistente | El código desconocido no muestra formulario de compra. | La consulta para `DEMO-999` devolvió 404 y mostró el error, sin formulario de compra. El rechazo del POST directo se probó en Pytest, no manualmente. | PASS |
| Inspeccionar la interfaz | Títulos, formularios, saldo, historial y avisos legibles en ambos anchos. | En escritorio, tarjeta de saldo y formulario en columnas; a 390 px, apilados, sin recorte horizontal observado. Campos y botones activos de 44 px de alto. Éxito y errores distinguibles por el texto. | PASS |
| Validar en un teléfono físico | Verificar la interacción táctil y la ergonomía en el dispositivo. | Solo se inspeccionó una ventana estrecha de Chromium. | NOT_EXECUTED |

No se observaron defectos relevantes para la exposición. Como detalles menores, tras un 409 o 422 se debe volver a consultar el código ya cargado para continuar, y la petición del navegador al favicon devolvió 404. Ninguno impidió completar el recorrido; no se hizo una corrección visual ni funcional.

## Evidencias disponibles

- [Compra aceptada en escritorio: confirmación, saldo de 15 puntos e historial](task-006-compra.png).
- [Vista a 390 px: saldo, formulario e historial apilados después de recargar](task-006-pantalla-estrecha.png).
- [Aviso de referencia duplicada: no se sumaron puntos](task-006-referencia-duplicada.png).
- La consulta independiente a PostgreSQL registró `DEMO-002 | ENSAYO-T006-20261205-R1 | 159.00 MXN | 15 puntos`. Al finalizar, el cliente tenía exactamente una compra y 15 puntos. No se eliminó información.
- La salida de Pytest, los accesos HTTP y las consultas SQL quedaron en el directorio temporal `/private/tmp/cafe-task006.gMekPX` de la máquina del ensayo; no forman parte del repositorio.

## Requisitos funcionales validados

Solo los tramos definidos en el [alcance vigente](../project/MVP_SCOPE.md), con detalle en la [matriz de trazabilidad](../requirements/TRACEABILITY_MATRIX.md):

| Requisito | Tramo validado |
|---|---|
| RF-006 | Registro de compra ya pagada para un cliente identificado; rechazo de referencia duplicada, importe inválido y cliente inexistente. |
| RF-007 | Cálculo y acreditación en el servidor a razón de un punto por cada 10 MXN completos, con reversión conjunta ante un fallo de acreditación. |
| RF-008 | Consulta del saldo de un cliente de demostración. |
| RF-009 | Consulta del historial de compras y puntos acreditados, persistente al volver a consultar. |

## Limitaciones

Aplicación local para una sucursal y clientes ficticios, sin cuentas, autenticación, QR, procesamiento de pagos, canjes, anulaciones ni panel administrativo. La identificación manual no valida RF-005. No se ejecutaron evaluaciones de carga, certificación de accesibilidad, validación en dispositivo físico ni una evaluación de producción.

## Conclusión

El recorrido académico está listo para la exposición. Se reservó a **Marina Flores (`DEMO-003`)**, con **0 compras y 0 puntos** comprobados tanto en la interfaz como en PostgreSQL, sin modificar sus datos. Para presentar, sigue el guion del README y usa una referencia nueva; no es necesario reiniciar los saldos ni el historial.
