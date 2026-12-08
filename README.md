# Café Rewards

Aplicación web de fidelización para una cafetería. En la demo local, un cliente ficticio entra con su correo, acredita compras con pago atestado, consulta su saldo y canjea recompensas y recupera su comprobante QR sin aprobación de empleado. No procesa pagos, pedidos ni entregas.

**Flujo vigente:** [CR-001 y pruebas](docs/quality/REDEMPTION_SIMPLIFICATION.md). **[Corrección de observaciones histórica](docs/quality/ACADEMIC_REMEDIATION.md):** evidencia de pago y confirmación de canje en backend. **Ampliación histórica:** [TASK-009/010/011](docs/quality/TASK-009-011.md). **MVP anterior aceptado por el arquitecto:** [18 pruebas y recorrido de TASK-006](docs/quality/VALIDATION_REPORT.md). [TASK-008](docs/quality/TASK-008_UI_UX.md) rediseña exclusivamente la experiencia de la demo y queda en revisión visual. Consulta el [informe académico](docs/academic/FINAL_REPORT.md) y la [guía de exposición](docs/academic/PRESENTATION_GUIDE.md). El [dictamen docente y los demás pendientes académicos](docs/project/ACADEMIC_DELIVERABLES.md) siguen abiertos.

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

**Si abren Inicio y el catálogo, pero fallan Compras → Pendientes y Confirmar canje**, comprueba que la migración 003 esté aplicada. Uvicorn no ejecuta migraciones al arrancar. Esos dos fallos por esquema incompleto aparecen en los logs como `SQLSTATE 42703` y `42P01`, respectivamente; recargar la página no los resuelve.

Para una demo que ya contiene 001 y 002, no hace falta una 004 ni resembrar. Con autorización para modificar `cafe_rewards` y tras verificar la conexión local del paso anterior, aplica **solo** 003 en una transacción:

```sh
PGOPTIONS='-c search_path=public' "$pg/psql" "$CAFE_DATABASE_URL" -X -w \
  -v ON_ERROR_STOP=1 --single-transaction -f sql/003_remediacion_academica.sql
```

La migración no vuelve a acreditar puntos ni atribuye pagos o autorizaciones retroactivas. Si la base solo tiene el esquema original, aplica todas las ampliaciones incrementales en una transacción:

```sh
PGOPTIONS='-c search_path=public' "$pg/psql" "$CAFE_DATABASE_URL" -X -w \
  -v ON_ERROR_STOP=1 --single-transaction \
  -f sql/001_perfiles_referencias.sql -f sql/perfiles_demo.sql \
  -f sql/002_recompensas_canjes.sql -f sql/recompensas_demo.sql \
  -f sql/003_remediacion_academica.sql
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

Para el recorrido de empleado, configura deliberadamente un solo operador de demostración antes de iniciar el servidor (sin añadir su clave a Git ni a la URL). El identificador admite de 1 a 40 letras ASCII, dígitos, guiones o guiones bajos. Si falta la configuración o el formato no es válido, las rutas de empleado no se habilitan. Ejemplo para Bash o Zsh:

```sh
export CAFE_DEMO_EMPLEADO=1 CAFE_EMPLEADO_ID=empleado-demo
printf 'Clave local de demostración (12–128 caracteres): '
read -rs CAFE_EMPLEADO_CLAVE
printf '\n'
export CAFE_EMPLEADO_CLAVE
```

```sh
"$entorno/venv/bin/python" -B -m uvicorn principal:aplicacion --host 127.0.0.1 --port 8000
```

Abre [http://127.0.0.1:8000/](http://127.0.0.1:8000/). Si el puerto ya está ocupado, usa `--port 8019` y abre esa dirección local; no es necesario detener otro proceso. Usa Ctrl+C para terminar tu ejecución.

Mantén `--host 127.0.0.1`: `--host 0.0.0.0` expone la demo por las interfaces de red, aunque PostgreSQL esté en loopback. El acceso por correo solo identifica perfiles ficticios y no autentica su titularidad.

## Guion de exposición

1. En un navegador, entra con **marina@example.com**. En una semilla sin operaciones posteriores, Marina Solís parte con **230 puntos**. En un perfil de navegador separado, inicia sesión como empleado en **/empleado/acceso**.
2. En **Compras → Pendientes**, comprueba que `PENDIENTE-MARINA-01` no puede acreditarse sin evidencia. Como empleado, desde **/empleado/pagos**, registra la atestación de pago externo para esa referencia. Como cliente, acredita **$159 MXN → 15 puntos** y comprueba el historial.
3. Como cliente, elige un **Espresso (50 puntos)**, revisa los saldos y confirma el canje. No se requiere sesión de empleado para este paso. Comprueba el QR, la fecha y los **195 puntos** restantes en el ejemplo.
4. Cierra y vuelve a abrir el comprobante en **Historial de canjes**. El mismo QR se recupera sin otro débito.
5. Pulsa **Cambiar cuenta** y entra con **ana@example.com**. Comprueba que solo muestra sus propios datos.

Si el perfil ya se usó, parte del saldo y las referencias actuales; no borres el historial. La reserva histórica `DEMO-003` (Marina Flores) no se utiliza en este guion.

**Perfiles ficticios:** `ana@example.com`, `diego@example.com`, `marina@example.com`, `lucia@example.com`, `mateo@example.com`, `sofia@example.com`, `daniel@example.com`, `valeria@example.com`, `alex@example.com` y `camila@example.com`.

**Límites de acceso.** Conocer un correo precargado basta para entrar en ese perfil ficticio; no hay prueba de identidad. La cookie contiene solo un identificador opaco de sesión; la sesión reside en memoria y se pierde al reiniciar FastAPI. Usa un solo proceso, loopback y datos ficticios. El registro manual en `/empleado` exige sesión del operador y atestación explícita del pago externo. El operador no se puede crear desde la aplicación. Esta habilitación local no sustituye un sistema de identidades.

## Pruebas

```sh
"$entorno/venv/bin/python" -B -m pytest -p no:cacheprovider -q -rs tests/
```

Consulta el [resultado ejecutado](docs/quality/ACADEMIC_REMEDIATION.md#evidencia-de-ejecución). Sin `CAFE_TEST_DATABASE_URL` no se ejecutan los casos que requieren PostgreSQL. No inicialices esa base manualmente: cada integración crea y elimina su propio esquema en `cafe_rewards_test`.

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
