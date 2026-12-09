## Proyecto de Ingeniería de Softwarw

Sistemas de puntos para cafetería
<!--# Café Rewards

Aplicación web de fidelización para una cafetería. En la demo local, un cliente ficticio entra con su correo, acredita compras con pago atestado, consulta su saldo y canjea recompensas y recupera su comprobante QR sin aprobación de empleado. El empleado valida el comprobante y registra una entrega única sin modificar el saldo. No procesa pagos ni gestiona pedidos.

**Flujo vigente:** [CR-002 y pruebas de entrega](docs/quality/REDEMPTION_VALIDATION.md). [CR-001](docs/quality/REDEMPTION_SIMPLIFICATION.md) conserva la evidencia histórica del canje autónomo. **[Corrección de observaciones histórica](docs/quality/ACADEMIC_REMEDIATION.md):** evidencia de pago y confirmación de canje en backend. **Ampliación histórica:** [TASK-009/010/011](docs/quality/TASK-009-011.md). **MVP anterior aceptado por el arquitecto:** [18 pruebas y recorrido de TASK-006](docs/quality/VALIDATION_REPORT.md). [TASK-008](docs/quality/TASK-008_UI_UX.md) rediseña exclusivamente la experiencia de la demo y queda en revisión visual. Consulta el [informe académico](docs/academic/FINAL_REPORT.md) y la [guía de exposición](docs/academic/PRESENTATION_GUIDE.md). El [dictamen docente y los demás pendientes académicos](docs/project/ACADEMIC_DELIVERABLES.md) siguen abiertos.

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

**No modifiques `cafe_rewards` sin autorización expresa.** Uvicorn no aplica migraciones. Verifica el destino de la conexión del paso 1. Si la demo ya tiene 001–003, aplica **solo 004**, en una transacción y sin resembrar:

```sh
PGOPTIONS='-c search_path=public' "$pg/psql" "$CAFE_DATABASE_URL" -X -w \
  -v ON_ERROR_STOP=1 --single-transaction -f sql/004_entrega_canjes.sql
```

004 conserva canjes y débitos, marca los preexistentes como históricos sin entrega verificable y establece `PENDIENTE` para canjes nuevos. Una referencia duplicada aborta la transacción; no alteres ni elijas filas para forzar el éxito. Si la base tiene 001–002 pero aún no tiene 003, aplica 003 y después 004 **en esa misma transacción**, sustituyendo la lista de archivos por `-f sql/003_remediacion_academica.sql -f sql/004_entrega_canjes.sql`.

Si la base solo tiene el esquema original, aplica todas las ampliaciones incrementales en una transacción:

```sh
PGOPTIONS='-c search_path=public' "$pg/psql" "$CAFE_DATABASE_URL" -X -w \
  -v ON_ERROR_STOP=1 --single-transaction \
  -f sql/001_perfiles_referencias.sql -f sql/perfiles_demo.sql \
  -f sql/002_recompensas_canjes.sql -f sql/recompensas_demo.sql \
  -f sql/003_remediacion_academica.sql -f sql/004_entrega_canjes.sql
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
2. Como cliente, elige un **Espresso (50 puntos)**, revisa el saldo y confirma sin aprobación del empleado. Si partes de la semilla, quedan **180 puntos**. El comprobante muestra el QR, la fecha, la referencia copiable y el estado **Pendiente de entrega**.
3. Como empleado, abre **Recompensas** (`/empleado/canjes`), pulsa **Escanear QR**, concede permiso y apunta al comprobante. Si no puedes usar la cámara, pega la referencia y pulsa **Verificar código**. Revisa la recompensa y confirma la entrega. Entrega físicamente solo si se registra el éxito.
4. Recarga el **Historial de canjes** del cliente: ahora figura **Entregado**, con fecha y **180 puntos**. El mismo QR queda consultable como histórico. Pulsa **Escanear otro QR** y presenta el mismo código: se muestra el aviso de reutilización, sin botón de entrega.
5. Para mostrar compras por separado, el empleado atesta el pago externo de `PENDIENTE-MARINA-01` en **Pagos** y el cliente acredita **$159 MXN → 15 puntos**. **Cambiar cuenta** a **ana@example.com** permite mostrar el aislamiento de perfiles.

Si el perfil ya se usó, parte del saldo y las referencias actuales; no borres el historial. La reserva histórica `DEMO-003` (Marina Flores) no se utiliza en este guion.

**Perfiles ficticios:** `ana@example.com`, `diego@example.com`, `marina@example.com`, `lucia@example.com`, `mateo@example.com`, `sofia@example.com`, `daniel@example.com`, `valeria@example.com`, `alex@example.com` y `camila@example.com`.

**Límites de acceso.** Conocer un correo precargado basta para entrar en ese perfil ficticio; no hay prueba de identidad. La cookie contiene solo un identificador opaco de sesión; la sesión reside en memoria y se pierde al reiniciar FastAPI. Usa un solo proceso, loopback y datos ficticios. El registro manual en `/empleado` exige sesión del operador y atestación explícita del pago externo. El operador no se puede crear desde la aplicación. Esta habilitación local no sustituye un sistema de identidades. El QR solo referencia un canje, no acredita quién lo porta. La cámara solo lee comprobantes de recompensa, no identifica personas. La demo no concilia entregas históricas, no controla todo el fraude y no implementa inventario, POS ni despliegue comercial.

## Probar la cámara

**Computadora:** inicia FastAPI como se indica arriba y abre `http://127.0.0.1:8000/empleado/acceso` (o `http://localhost:8000/empleado/acceso`, sin mezclar hosts durante una sesión). Entra como empleado, abre **Recompensas**, pulsa **Escanear QR** y concede acceso a la cámara. Presenta el comprobante en una segunda pantalla. Si se ofrecen varias cámaras, selecciona la que quieras usar. La consulta no entrega nada; confirma aparte.

**Teléfono (ensayo opcional y no validado en hardware):** la IP privada por HTTP no habilita la cámara. Usa una red privada, datos ficticios y una base desechable preparada según esta guía; no reutilices el servidor ni la base demo. La demo normal se mantiene en loopback. Solo para un ensayo autorizado, usa un proceso temporal HTTPS vinculado a la IP privada exacta de la computadora, no a `0.0.0.0`. PostgreSQL sigue en loopback.

1. Con [mkcert](https://github.com/FiloSottile/mkcert#mobile-devices) ya disponible, genera un certificado para la IP exacta desde la raíz del repositorio. Ejemplo para Bash/Zsh (sustituye la IP; selecciona antes el DSN aislado y configura el empleado ficticio):

   ```sh
   ip_lan=192.168.1.20
   tls=$(mktemp -d)
   CAROOT="$tls" mkcert -cert-file "$tls/servidor.pem" -key-file "$tls/servidor-clave.pem" "$ip_lan"
   "$entorno/venv/bin/python" -B -m uvicorn principal:aplicacion \
     --host "$ip_lan" --port 8443 --ssl-certfile "$tls/servidor.pem" --ssl-keyfile "$tls/servidor-clave.pem"
   ```

2. Transfiere **solo** el certificado público `rootCA.pem` desde ese directorio, por un canal confiable, a los dispositivos de ensayo. Instálalo como CA confiable solo durante el ensayo. En iOS hay que instalar el perfil y habilitar confianza total; en Android la ubicación y el reconocimiento de una CA de usuario dependen de versión, navegador y política. Si el navegador no confía en el certificado, usa el método manual; no omitas la advertencia ni desactives protecciones.
3. En el teléfono, abre `https://IP-DE-LA-COMPUTADORA:8443/empleado/acceso` y sigue el flujo de escritorio. Usa otro perfil/navegador en una segunda pantalla para mostrar el QR del cliente desde la misma instancia. Al terminar, detén el proceso, retira la CA instalada y elimina los archivos temporales de ese ensayo. No compartas ni guardes en Git `rootCA-key.pem`, la clave del servidor ni los certificados.

**Reproducir el recurso local:** `npm ci --ignore-scripts` y `npm run preparar:qr` restauran el JavaScript de jsQR 1.4.0 y su licencia Apache-2.0 desde el lockfile. El navegador carga la copia versionada; npm no es necesario al ejecutar FastAPI con los recursos preparados. No se transmiten fotogramas.

## Pruebas

```sh
"$entorno/venv/bin/python" -B -m pytest -p no:cacheprovider -q -rs tests/
```

Para verificar el escáner por separado desde la raíz:

```sh
npm run prueba:qr
# Integración opcional: requiere Google Chrome instalado y CAFE_TEST_DATABASE_URL.
"$entorno/venv/bin/python" -m pip install playwright==1.65.3
CAFE_TEST_BROWSER=1 "$entorno/venv/bin/python" -B -m pytest -p no:cacheprovider -q -rs -s tests/test_escaner_navegador.py
```

Playwright es solo una herramienta de pruebas. El recorrido usa video Y4M simulado generado a partir de un canje real en PostgreSQL aislado. Consulta el [informe de CR-003](docs/quality/QR_CAMERA_SCANNER.md) para la matriz, capturas y límites.

Consulta el [resultado de CR-002](docs/quality/REDEMPTION_VALIDATION.md#verificación). Sin `CAFE_TEST_DATABASE_URL` no se ejecutan los casos que requieren PostgreSQL. No inicialices esa base manualmente: cada integración crea y elimina su propio esquema en `cafe_rewards_test`.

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
-->