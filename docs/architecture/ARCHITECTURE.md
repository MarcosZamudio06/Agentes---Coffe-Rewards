# Arquitectura vigente de la demo

El navegador envía formularios HTML a un único servidor FastAPI. Jinja2 renderiza páginas y FastAPI sirve el CSS compilado de Tailwind. PostgreSQL local almacena clientes ficticios, compras y movimientos de puntos. Psycopg 3 ejecuta SQL parametrizado, sin ORM.

- Comenzar con una aplicación pequeña y agrupar funciones por responsabilidad solo cuando hagan falta. No crear capas vacías.
- Conservar importes como `Decimal` en Python y `NUMERIC` en PostgreSQL; puntos enteros. Almacenar el importe y los puntos efectivos en el historial.
- Poner la unicidad en PostgreSQL y usar una misma transacción para compra y movimiento. No depender solo de una búsqueda previa para detectar duplicados.
- Servir exclusivamente en loopback; usar datos ficticios, configuración local no versionada para la conexión y permisos limitados en PostgreSQL antes de escribir datos.
- Cuando corresponda, documentar un script SQL de esquema y otro de datos ficticios. No se necesitan contenedores, un servicio de frontend ni infraestructura de despliegue.

La [primera tarea](../project/INICIO_CODEX.md) no crea la base de datos. Agregar el esquema con el recorrido de compra y documentar el arranque una vez verificado.
