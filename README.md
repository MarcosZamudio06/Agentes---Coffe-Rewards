# Café Rewards

Aplicación web de fidelización para una cafetería. En la demo local, un cliente ficticio entra con su correo, acredita compras ya pagadas, consulta su saldo y canjea recompensas. No procesa pagos, pedidos ni entregas.

**Ampliación en revisión:** [TASK-009/010/011](docs/quality/TASK-009-011.md). **MVP anterior aceptado por el arquitecto:** [18 pruebas y recorrido de TASK-006](docs/quality/VALIDATION_REPORT.md). [TASK-008](docs/quality/TASK-008_UI_UX.md) rediseña exclusivamente la experiencia de la demo y queda en revisión visual. Consulta el [informe académico](docs/academic/FINAL_REPORT.md) y la [guía de exposición](docs/academic/PRESENTATION_GUIDE.md). El [dictamen docente y los demás pendientes académicos](docs/project/ACADEMIC_DELIVERABLES.md) siguen abiertos.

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
```

Si falta alguna base, sigue la [preparación de un entorno nuevo](#preparación-de-un-entorno-nuevo) y vuelve a comprobar las conexiones. Si PostgreSQL pide autenticación, configura el mecanismo local fuera del repositorio; no añadas la contraseña a los comandos ni a los archivos versionados.

#### Aplica la ampliación de datos

Si la base de demostración ya tiene el esquema original, aplica únicamente las ampliaciones incrementales en una transacción:

```sh
PGOPTIONS='-c search_path=public' "$pg/psql" "$CAFE_DATABASE_URL" -X -w \
  -v ON_ERROR_STOP=1 --single-transaction \
  -f sql/001_perfiles_referencias.sql -f sql/perfiles_demo.sql \
  -f sql/002_recompensas_canjes.sql -f sql/recompensas_demo.sql
```

Para una base vacía, aplica antes el [esquema base](#preparación-de-un-entorno-nuevo). Los scripts de demostración no duplican filas ni reponen referencias ya utilizadas. Si un código o referencia de semilla está ocupado por un registro anterior, la carga se detiene y revierte; no borres ni renombres registros para forzarla.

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

Abre [http://127.0.0.1:8000/](http://127.0.0.1:8000/). Si el puerto ya está ocupado, usa `--port 8019` y abre esa dirección local; no es necesario detener otro proceso. Usa Ctrl+C para terminar tu ejecución.

## Guion de exposición

1. Entra con **marina@example.com**. En una semilla sin operaciones posteriores, Marina Solís parte con **230 puntos**, diez compras históricas y diez referencias disponibles.
2. En **Compras → Pendientes**, acredita `PENDIENTE-MARINA-01`: **$159 MXN → 15 puntos**. Verifica que aparece en el historial y ya no en Pendientes.
3. En **Recompensas**, confirma un **Espresso (50 puntos)**. Se abre el comprobante con su QR de referencia. Si partiste del saldo de semilla, el saldo queda en **195 puntos**. Cierra el comprobante y consulta el canje reciente.
4. Pulsa **Cambiar cuenta** y entra con **ana@example.com**. Verás solo las compras y el saldo de Ana.

Si el perfil ya se usó, parte del saldo y las referencias actuales; no borres el historial. La reserva histórica `DEMO-003` (Marina Flores) no se utiliza en este guion.

**Perfiles ficticios:** `ana@example.com`, `diego@example.com`, `marina@example.com`, `lucia@example.com`, `mateo@example.com`, `sofia@example.com`, `daniel@example.com`, `valeria@example.com`, `alex@example.com` y `camila@example.com`.

**Límites de acceso.** Conocer un correo precargado basta para entrar en ese perfil ficticio; no hay prueba de identidad. La cookie contiene solo un identificador opaco de sesión; la sesión reside en memoria y se pierde al reiniciar FastAPI. Usa un solo proceso, loopback y datos ficticios. El registro manual histórico está separado y desactivado por defecto. Para mostrarlo deliberadamente, inicia FastAPI con `CAFE_DEMO_EMPLEADO=1` y abre `/empleado` en la misma dirección local.

## Pruebas

```sh
"$entorno/venv/bin/python" -B -m pytest -p no:cacheprovider -q -rs tests/
```

Consulta el [resultado ejecutado](docs/quality/TASK-009-011.md#verificación). Sin `CAFE_TEST_DATABASE_URL` no se ejecutan los casos que requieren PostgreSQL. No inicialices esa base manualmente: cada integración crea y elimina su propio esquema en `cafe_rewards_test`.

## Preparación de un entorno nuevo

En un PostgreSQL 17 **propio y autorizado** que ya esté en el puerto 5434, el rol debe existir y poder crear las bases, o su administrador debe crearlas. Con `pg` y `rol_pg` definidos en el paso 1, ejecuta solo la línea de la base que no exista:

```sh
"$pg/createdb" -h 127.0.0.1 -p 5434 -U "$rol_pg" -w cafe_rewards
"$pg/createdb" -h 127.0.0.1 -p 5434 -U "$rol_pg" -w cafe_rewards_test
```

**No reapliques el esquema original sobre la demo ya inicializada.** Solo para una base de demostración vacía y autorizada, usa la conexión `CAFE_DATABASE_URL` del paso 1 y aplica ambos scripts en una sola transacción. Después, vuelve a [aplicar la ampliación](#aplica-la-ampliación-de-datos). No ejecutes estos scripts en la base de pruebas: Pytest prepara sus propios esquemas.

```sh
PGOPTIONS='-c search_path=public' "$pg/psql" "$CAFE_DATABASE_URL" -X -w \
  -v ON_ERROR_STOP=1 --single-transaction -f sql/esquema.sql -f sql/clientes_demo.sql
```

## Recursos locales

[Instrument Serif](https://github.com/google/fonts/tree/main/ofl/instrumentserif) se usa en títulos editoriales y [Manrope](https://github.com/google/fonts/tree/main/ofl/manrope) en navegación, formularios y cifras. Las dos familias incluyen sus avisos SIL OFL 1.1 en [`estaticos/fuentes/`](estaticos/fuentes/). Las fotografías ilustrativas se generaron para este proyecto y se sirven localmente desde [`estaticos/productos/`](estaticos/productos/); no corresponden al menú de una cafetería real.

## Evidencia previa

| Hito | Resultado |
|---|---|
| TASK-005 | Rojo: la prueba falló porque aún no existía `principal`. Verde: 1 prueba aprobada y HTTP 200 para la página y el CSS local. |
| HU-002 / TASK-004 | Rojo: 13 fallos esperados. Sin base: 14 aprobadas, 4 omitidas. Cierre con PostgreSQL 17: 18 aprobadas y tres clientes precargados. La compra `CIERRE-HU002-751d49d6d6e2` dejó una compra de 159 MXN y un movimiento de 15 puntos; recarga 200, duplicado 409 sin cambio de saldo. |

Consulta el [alcance de la demostración](docs/project/MVP_SCOPE.md), la [guía de TASK-005](docs/project/INICIO_CODEX.md) y el [índice documental](docs/README.md).
