# Café Rewards

Proyecto académico de fidelización para una cafetería. La demostración local sigue un recorrido: identificar a un cliente ficticio, registrar una compra ya pagada y consultar los puntos y el historial resultantes. No procesa pagos ni está destinado a producción.

**Demo aceptada por el arquitecto:** 18 pruebas aprobadas y recorrido manual comprobado. Consulta la [validación con capturas](docs/quality/VALIDATION_REPORT.md), el [informe académico](docs/academic/FINAL_REPORT.md) y la [guía de exposición](docs/academic/PRESENTATION_GUIDE.md). El desarrollo está cerrado; el [dictamen docente y los demás pendientes académicos](docs/project/ACADEMIC_DELIVERABLES.md) siguen abiertos.

## Arranque local

Ejecuta los comandos desde la raíz del proyecto, en la misma terminal. Entorno comprobado: macOS, Python 3.14.6, Node.js 24.14.1 y npm 11.16.0.

### 1. Comprueba PostgreSQL y configura la conexión

Usa el clúster local PostgreSQL 17 de Homebrew en **`127.0.0.1:5434`**. No uses los puertos 5432 ni 5433. En el entorno validado ya existen `cafe_rewards` (demo) y `cafe_rewards_test` (pruebas). Una copia del repositorio no incluye esas bases.

```sh
pg=/opt/homebrew/opt/postgresql@17/bin
"$pg/pg_isready" -h 127.0.0.1 -p 5434
```

Si el clúster configurado está detenido, inícialo con el comando siguiente y vuelve a comprobar el puerto. No reinicies un clúster activo. Durante el ensayo ya estaba activo, por lo que no se ejecutó este arranque condicional.

```sh
datos_pg=/opt/homebrew/var/postgresql@17
"$pg/pg_ctl" -D "$datos_pg" -l "$datos_pg/cafe-rewards-5434.log" \
  -o '-h 127.0.0.1 -p 5434' -w start
```

```sh
rol_pg=marcoszamudio # Sustituye por el rol PostgreSQL autorizado de tu equipo.
export CAFE_DATABASE_URL="host=127.0.0.1 hostaddr=127.0.0.1 port=5434 user=$rol_pg dbname=cafe_rewards connect_timeout=3"
export CAFE_TEST_DATABASE_URL="host=127.0.0.1 hostaddr=127.0.0.1 port=5434 user=$rol_pg dbname=cafe_rewards_test connect_timeout=3"
"$pg/psql" "$CAFE_DATABASE_URL" -X -w -c 'SELECT current_database(), inet_server_port();'
"$pg/psql" "$CAFE_TEST_DATABASE_URL" -X -w -c 'SELECT current_database(), inet_server_port();'
"$pg/psql" "$CAFE_DATABASE_URL" -X -w -c 'SELECT codigo, nombre FROM public.clientes ORDER BY codigo;'
```

Si falta alguna base, sigue la [preparación de un entorno nuevo](#preparación-de-un-entorno-nuevo) y vuelve a comprobar las conexiones. Si PostgreSQL pide autenticación, configura el mecanismo local fuera del repositorio; no añadas la contraseña a los comandos ni a los archivos versionados.

### 2. Instala las dependencias y compila Tailwind

```sh
entorno=$(mktemp -d)
python3.14 -m venv "$entorno/venv"
"$entorno/venv/bin/python" -m pip install -r requirements-test.txt

# Compila en un directorio temporal para aislar node_modules.
mkdir -p "$entorno/css" estaticos
cp package.json package-lock.json "$entorno/css/"
cp -R estilos plantillas "$entorno/css/"
(cd "$entorno/css" && npm ci --ignore-scripts --no-audit --no-fund && npm --script-shell=/bin/sh run compilar:css)
cp "$entorno/css/estaticos/inicio.css" estaticos/inicio.css
```

Si el sandbox de macOS impide que Node lea su configuración de OpenSSL, antepón `OPENSSL_CONF=/dev/null` a los dos comandos de npm. No hace falta cambiar la configuración del sistema.

### 3. Arranca FastAPI y abre la aplicación

```sh
"$entorno/venv/bin/python" -B -m uvicorn principal:aplicacion --host 127.0.0.1 --port 8000
```

Abre [http://127.0.0.1:8000/](http://127.0.0.1:8000/). Usa Ctrl+C para detener FastAPI cuando termine la exposición.

## Guion de exposición

1. Comprueba PostgreSQL, exporta las conexiones, compila Tailwind y arranca FastAPI con los pasos de arriba.
2. Abre la aplicación y consulta `DEMO-003` (Marina Flores). Antes de exponer, anota el saldo visible: quedó en **0 puntos** después del ensayo. Si ya se usó en otra presentación, toma el saldo actual como base; no borres el historial.
3. Registra **159 MXN** con una referencia ficticia nueva, por ejemplo `EXPO-AAAAMMDD-HHMM` con la fecha y hora actuales. Muestra la confirmación, los **15 puntos adicionales** y la compra en el historial. Recarga la página para mostrar que se conservan.
4. Intenta registrar otra compra con la **misma referencia**. Muestra el mensaje de rechazo y vuelve a pulsar **Consultar cliente** para comprobar que el saldo y el historial no cambiaron.

## Pruebas

```sh
"$entorno/venv/bin/python" -B -m pytest -p no:cacheprovider -q -rs tests/
```

El resultado esperado es **18 aprobadas y ninguna omitida**. Si falta `CAFE_TEST_DATABASE_URL`, se omiten cuatro casos. No inicialices la base de pruebas manualmente: cada integración crea un esquema aislado en `cafe_rewards_test` y elimina solo ese esquema.

## Preparación de un entorno nuevo

En un PostgreSQL 17 **propio y autorizado** que ya esté en el puerto 5434, el rol debe existir y poder crear las bases, o su administrador debe crearlas. Con `pg` y `rol_pg` definidos en el paso 1, ejecuta solo la línea de la base que no exista:

```sh
"$pg/createdb" -h 127.0.0.1 -p 5434 -U "$rol_pg" -w cafe_rewards
"$pg/createdb" -h 127.0.0.1 -p 5434 -U "$rol_pg" -w cafe_rewards_test
```

**No reapliques los scripts sobre la demo ya inicializada.** Solo para una base de demostración vacía y autorizada, usa la conexión `CAFE_DATABASE_URL` del paso 1 y aplica ambos scripts en una sola transacción. No ejecutes estos scripts en la base de pruebas: Pytest prepara sus propios esquemas.

```sh
PGOPTIONS='-c search_path=public' "$pg/psql" "$CAFE_DATABASE_URL" -X -w \
  -v ON_ERROR_STOP=1 --single-transaction -f sql/esquema.sql -f sql/clientes_demo.sql
```

## Evidencia previa

| Hito | Resultado |
|---|---|
| TASK-005 | Rojo: la prueba falló porque aún no existía `principal`. Verde: 1 prueba aprobada y HTTP 200 para la página y el CSS local. |
| HU-002 / TASK-004 | Rojo: 13 fallos esperados. Sin base: 14 aprobadas, 4 omitidas. Cierre con PostgreSQL 17: 18 aprobadas y tres clientes precargados. La compra `CIERRE-HU002-751d49d6d6e2` dejó una compra de 159 MXN y un movimiento de 15 puntos; recarga 200, duplicado 409 sin cambio de saldo. |

Consulta el [alcance de la demostración](docs/project/MVP_SCOPE.md), la [guía de TASK-005](docs/project/INICIO_CODEX.md) y el [índice documental](docs/README.md).
