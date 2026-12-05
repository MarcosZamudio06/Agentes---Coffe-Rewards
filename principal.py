from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates


DIRECTORIO_PROYECTO = Path(__file__).resolve().parent

aplicacion = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
aplicacion.mount(
    "/estaticos",
    StaticFiles(directory=DIRECTORIO_PROYECTO / "estaticos"),
    name="estaticos",
)
plantillas = Jinja2Templates(directory=DIRECTORIO_PROYECTO / "plantillas")


@aplicacion.get("/", response_class=HTMLResponse)
def inicio(solicitud: Request):
    return plantillas.TemplateResponse(request=solicitud, name="inicio.html")
