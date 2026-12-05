# Café Rewards

Proyecto académico de fidelización para una cafetería. La demostración local sigue un recorrido: identificar a un cliente ficticio, registrar una compra ya pagada y consultar los puntos y el historial resultantes. No procesa pagos ni está destinado a producción.

**Estado:** TASK-005 prepara la página de inicio. El registro de compras todavía no está implementado.

## Arranque local

Comprobado en macOS con Python 3.9.6, Node.js 24.14.1 y npm 11.16.0. Ejecuta los comandos desde la raíz del repositorio, en la misma terminal. No necesitas PostgreSQL ni servicios del sistema.

```sh
entorno=$(mktemp -d)
python3 -m venv "$entorno/venv"
"$entorno/venv/bin/python" -m pip install -r requirements-test.txt

# Compila en un directorio temporal para aislar node_modules.
mkdir -p "$entorno/css" estaticos
cp package.json package-lock.json "$entorno/css/"
cp -R estilos plantillas "$entorno/css/"
(cd "$entorno/css" && npm ci --ignore-scripts --no-audit --no-fund && npm --script-shell=/bin/sh run compilar:css)
cp "$entorno/css/estaticos/inicio.css" estaticos/inicio.css
```

Si el sandbox de macOS impide que Node lea su configuración de OpenSSL, antepón `OPENSSL_CONF=/dev/null` a los dos comandos de npm. No hace falta cambiar la configuración del sistema.

```sh
"$entorno/venv/bin/python" -B -m pytest -p no:cacheprovider -q tests/test_inicio.py
"$entorno/venv/bin/python" -B -m uvicorn principal:aplicacion --host 127.0.0.1 --port 8000
```

Abre [http://127.0.0.1:8000/](http://127.0.0.1:8000/). La página muestra «Café Rewards» y avisa que la compra aún no está implementada. FastAPI sirve el CSS en `/estaticos/inicio.css`, sin CDN ni otro servidor. Detén Uvicorn con Ctrl+C.

## Evidencia de TASK-005

| Paso | Resultado |
|---|---|
| Rojo, antes de crear la aplicación | Misma prueba: `1 failed` (salida 1), `ModuleNotFoundError: No module named 'principal'`. |
| Verde, con la página y el CSS compilado | `1 passed` (salida 0). |
| HTTP real en loopback | `GET /` → 200 `text/html`, título y aviso comprobados; `GET /estaticos/inicio.css` → 200 `text/css`, contenido idéntico al CSS compilado. |

Consulta el [alcance de la demostración](docs/project/MVP_SCOPE.md), la [guía de TASK-005](docs/project/INICIO_CODEX.md) y el [índice documental](docs/README.md).
