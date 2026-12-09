# Requisitos no funcionales — propuesta inicial

> **Referencia de Foundation.** Conserva propuestas previas. Para programar rige el [alcance vigente de la demo](../project/MVP_SCOPE.md).

Los objetivos cuantitativos y protocolos de Foundation se conservan sin aprobación ni ejecución completa. El [informe de validación](../quality/VALIDATION_REPORT.md) aporta evidencia limitada de la demo; no acredita todos los métodos ni umbrales de esta propuesta.

## Clasificación para el cierre académico

| Requisito | Ámbito | Evidencia o límite |
|---|---|---|
| RNF-001 | Ampliación futura | No se ejecutaron pruebas de carga ni se midió el percentil 95. |
| RNF-002 | Diseño conceptual | Existe autenticación de demostración del operador; Argon2id no se implementó ni se evaluó. |
| RNF-003 | Diseño conceptual | La demo protege las rutas por ámbito de sesión, propiedad y CSRF; no hay matriz productiva de roles. |
| RNF-004 | Tramo del MVP con evidencia limitada | El ensayo interactivo completó las tareas. No midió éxito con una muestra y no acredita el objetivo del 90 %. |
| RNF-005 | Tramo CR-003 con evidencia limitada | Captura y decodificación en Chrome con video simulado. Se requiere contexto seguro y permiso; no acredita cámara física ni matriz multinavegador. |
| RNF-006 | Tramo del MVP con evidencia limitada | Inspección visual a 1200 px y en una ventana de 390 × 844 px; no cubre todos los anchos previstos ni un teléfono físico. |
| RNF-007 | Tramo del MVP verificado | Integración real probó atomicidad de compra y acreditación, rechazo de duplicado y reversión ante fallo. CR-001 y CR-002 agregan canje y entrega única respectivamente; anulación no implementada. Consultar los informes de cada incremento. |
| RNF-008 | Ampliación futura | Persistencia tras recargar no prueba respaldo, restauración, RPO ni RTO. |
| RNF-009 | Tramo del MVP con evidencia limitada | Hay pruebas de compra, puntos, canje y entrega. No se midió cobertura porcentual. |
| RNF-010 | Diseño conceptual | La demo usa datos ficticios y escucha en la interfaz local. No acredita privacidad en operación, QR opaco, acceso por roles ni HTTPS. |

Para CR-003, comprobar el escáner a 320, 390, 768 y 1280 px (RNF-006), mantener una alternativa accesible ante restricciones de cámara (RNF-005) y procesar fotogramas solo en la memoria del navegador, sin almacenamiento ni transmisión (tramo local de RNF-010). Los [resultados del escáner](../quality/QR_CAMERA_SCANNER.md) delimitan navegadores, modalidades de prueba y pendientes; no validan producción.

Las ampliaciones futuras requerirían autorización y criterios de evaluación antes de ejecutarse. El [plan de calidad vigente](../quality/QUALITY_PLAN.md) delimita la verificación local.

## Objetivos y protocolos históricos de Foundation

| ID | Categoría y objetivo | Condiciones y método de verificación | Estado |
|---|---|---|---|
| RNF-001 | **Rendimiento:** P95 < 2 s en operaciones habituales con 10 usuarios concurrentes. | Medir consulta de saldo, registro de compras y canjes por separado mediante HTTP real contra Uvicorn y PostgreSQL aislado con datos ficticios; proponer 100 solicitudes medidas por operación, 10 clientes concurrentes, calentamiento excluido y referencias únicas. Registrar ambiente, P95 por operación y errores; un lote con errores inesperados no aprueba. | NOT_EXECUTED |
| RNF-002 | **Seguridad:** contraseñas almacenadas mediante Argon2id. | Revisar la configuración y los registros en una base de prueba, comprobar que solo se guarda un hash Argon2id salado y verificar casos correcto/incorrecto; no copiar hashes ni credenciales en evidencias. | NOT_EXECUTED |
| RNF-003 | **Autorización:** validar permisos en el backend en todas las operaciones protegidas. | Contrastar inventario de rutas con matriz de roles y propiedad. Enviar peticiones directas con/sin sesión y con rol o recurso indebido; comprobar rechazo y ausencia de efectos, incluidas solicitudes de mutación sin CSRF válido. | NOT_EXECUTED |
| RNF-004 | **Usabilidad:** al menos 90 % de éxito en tareas básicas de registro de compras. | Proponer 10 intentos con usuarios representativos, datos ficticios y mismo guion: identificar al cliente y registrar una compra correcta sin ayuda ni duplicación. Éxito = intentos completados según el criterio / intentos válidos; registrar n, errores y observaciones, sin datos personales. | NOT_EXECUTED |
| RNF-005 | **Compatibilidad:** funcionar en versiones modernas de Chrome, Firefox, Edge y Safari. | Proponer la versión estable disponible de cada navegador al ejecutar; registrar versión, dispositivo y sistema. Ejecutar acceso, saldo, compra y canje; probar cámara en contexto seguro compatible y alternativa sin cámara. No inferir compatibilidad a partir de un solo navegador. | NOT_EXECUTED |
| RNF-006 | **Diseño responsivo:** interfaces utilizables de 360 a 1920 píxeles CSS. | Revisar 360, 768, 1280 y 1920 px; navegación por teclado, controles etiquetados, contenido legible y sin desplazamiento horizontal global que impida operar; ejecutar formularios en extremos. | NOT_EXECUTED |
| RNF-007 | **Integridad:** procesar compras y canjes mediante transacciones atómicas. | Probar con PostgreSQL y conexiones independientes: fallo intermedio controlado, referencias repetidas y canjes concurrentes; contrastar HTTP, saldo y registros antes/después. Para anulación, verificar compensación única y rollback. | NOT_EXECUTED |
| RNF-008 | **Recuperabilidad:** respaldo con `pg_dump` y restauración verificable. | En la demostración, respaldar datos ficticios, restaurar en una BD distinta y verificar restricciones, conteos, saldos y consultas de control. Registrar comandos, entorno y tiempos. Para una eventual operación real se propone respaldo diario, RPO objetivo de 24 h y RTO de 2 h; medirlos en operación futura, no inferirlos de una demostración. Sin infraestructura de DR automatizada. | NOT_EXECUTED |
| RNF-009 | **Mantenibilidad:** modularidad y cobertura mínima propuesta de 80 % en lógica crítica de puntos y canjes. | Revisar separación presentación/servicios/acceso a datos; medir cobertura de líneas de módulos críticos mediante Pytest y, opcionalmente, pytest-cov. No medir infraestructura ni plantillas como parte del umbral. | NOT_EXECUTED |
| RNF-010 | **Privacidad:** acceso restringido a datos personales, HTTPS en producción y QR opacos. | Inspeccionar roles y campos retornados, decodificar QR ficticio para confirmar que no contiene datos personales ni credenciales, revisar ausencia de datos sensibles en registros. Verificar HTTPS y atributos seguros al existir un entorno candidato real; un entorno local no reemplaza esa verificación. | NOT_EXECUTED |
