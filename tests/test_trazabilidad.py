"""Comprueba las dos proyecciones del informe contra la fuente RF–CU."""

from pathlib import Path
import re
from xml.etree import ElementTree


RAIZ = Path(__file__).resolve().parents[1]
DOCS = RAIZ / "docs"
TIPOS = ("Realización", "Dependencia", "Consulta", "Transversal")
CASOS = re.compile(r"^## (CU-\d{3}) — .*", re.M)


def leer(ruta):
    return (DOCS / ruta).read_text(encoding="utf-8")


def filas(texto, marcador):
    inicio = f"<!-- {marcador}:inicio -->"
    fin = f"<!-- {marcador}:fin -->"
    assert texto.count(inicio) == texto.count(fin) == 1, marcador
    tabla = texto.split(inicio)[1].split(fin)[0]
    return [tuple(x.strip() for x in linea.strip("|").split("|"))
            for linea in tabla.splitlines() if linea.startswith("|")][2:]


def ids_unicos(texto, patron, cantidad):
    expresion = patron if isinstance(patron, re.Pattern) else re.compile(patron, re.M)
    ids = expresion.findall(texto)
    assert len(ids) == len(set(ids)) == cantidad
    return set(ids)


def invertir(filas_tabla, por_caso=False):
    patron = r"RF-\d{3}" if por_caso else r"CU-\d{3}"
    assert all(len(fila) == 5 for fila in filas_tabla)
    assert len({fila[0] for fila in filas_tabla}) == len(filas_tabla)
    relaciones = []
    for clave, *celdas in filas_tabla:
        for tipo, celda in zip(TIPOS, celdas):
            referencias = re.findall(patron, celda)
            assert celda == (", ".join(referencias) if referencias else "—")
            for ref in referencias:
                rf, cu = (ref, clave) if por_caso else (clave, ref)
                relaciones.append((rf, cu, tipo))
    assert len(relaciones) == len(set(relaciones))
    return set(relaciones)


def test_trazabilidad_sin_huerfanos_y_proyecciones_coherentes():
    requisitos = leer("requirements/FUNCTIONAL_REQUIREMENTS.md")
    fichas = leer("requirements/use-cases/README.md")
    rf = ids_unicos(requisitos, r"^## (RF-\d{3}) —", 15)
    cu = ids_unicos(fichas, CASOS, 8)
    rnf = ids_unicos(leer("requirements/NON_FUNCTIONAL_REQUIREMENTS.md"),
                      r"^\| (RNF-\d{3}) \| \*\*", 10)
    rn = ids_unicos(leer("requirements/BUSINESS_RULES.md"), r"^## (RN-\d{3}) —", 5)
    matriz = leer("requirements/TRACEABILITY_MATRIX.md")
    enlaces = filas(matriz, "relaciones-rf-cu")
    criterios = {
        bloque[0:6]: set(re.findall(r"^(\d+)\. ", bloque, re.M))
        for bloque in re.split(r"^## (?=RF-\d{3} —)", requisitos, flags=re.M)[1:]
    }
    cp_previstos = set(re.findall(r"(?:^\| |\*\*)(CP-\d{3})(?: \||\*\*| —)", leer("quality/QUALITY_FOUNDATION.md"), re.M))
    for rf_id, _, _, nums, reglas, cp, *_ in enlaces:
        limite = [int(n) for n in re.findall(r"\d+", nums)]
        ref_criterios = (range(limite[0], limite[-1] + 1) if "–" in nums else limite)
        assert ref_criterios and {str(n) for n in ref_criterios} <= criterios[rf_id]
        assert set(re.findall(r"RN-\d{3}", reglas)) <= rn
        assert set(re.findall(r"CP-\d{3}", cp)) <= cp_previstos
    assert {fila[0] for fila in enlaces} == rf
    assert {fila[1] for fila in enlaces} == cu
    canon = {tuple(fila[:3]) for fila in enlaces}
    assert len({(r, c) for r, c, _ in canon}) == len(canon) == len(enlaces)
    assert {tipo for _, _, tipo in canon} <= set(TIPOS)
    filas_rnf = filas(matriz, "metodos-rnf")
    filas_rn = filas(matriz, "reglas-rn")
    assert {fila[0] for fila in filas_rnf} == rnf and len(filas_rnf) == len(rnf)
    assert {fila[0] for fila in filas_rn} == rn and len(filas_rn) == len(rn)
    assert all(set(re.findall(r"CP-\d{3}", fila[2])) <= cp_previstos for fila in filas_rnf)
    for _, requisitos_rn, casos_rn, _ in filas_rn:
        assert set(re.findall(r"RF-\d{3}", requisitos_rn)) <= rf
        assert set(re.findall(r"CU-\d{3}", casos_rn)) <= cu
    assert {n for n in re.findall(r"^\| RF-006\.(\d+) ", matriz, re.M)} == criterios["RF-006"]
    assert {n for n in re.findall(r"^\| RF-011\.(\d+) ", matriz, re.M)} == criterios["RF-011"]
    assert {
        ("RF-004", "CU-004", "Realización"),
        ("RF-005", "CU-003", "Dependencia"),
        ("RF-006", "CU-008", "Consulta"),
        ("RF-007", "CU-008", "Consulta"),
        ("RF-011", "CU-008", "Consulta"),
    } <= canon

    informe = leer("academic/FINAL_REPORT.md")
    por_cu = filas(informe, "tabla-16")
    por_rf = filas(informe, "tabla-17")
    assert {fila[0] for fila in por_cu} == cu
    assert {fila[0] for fila in por_rf} == rf
    assert invertir(por_cu, por_caso=True) == canon == invertir(por_rf)
    fichas_desglosadas = CASOS.split(fichas)
    por_ficha = []
    for caso, ficha in zip(fichas_desglosadas[1::2], fichas_desglosadas[2::2]):
        celdas = [
            re.findall(rf"^  - {tipo}: (.+)$", ficha, re.M)
            for tipo in TIPOS
        ]
        assert all(len(celda) == 1 for celda in celdas), caso
        por_ficha.append((caso, *(celda[0] for celda in celdas)))
    assert invertir(por_ficha, por_caso=True) == canon


def test_modelos_conservan_actores_casos_y_referencias_bpmn():
    modelado = DOCS / "modeling"
    casos = ElementTree.parse(modelado / "uml/casos-de-uso.svg")
    textos = {n.text for n in casos.iterfind(".//{http://www.w3.org/2000/svg}text")}
    fichas = leer("requirements/use-cases/README.md")
    assert set(CASOS.findall(fichas)) == {x for x in textos if re.fullmatch(r"CU-\d{3}", x)}
    assert {"CUSTOMER", "EMPLOYEE", "ADMIN"} <= textos

    for archivo in ("BPMN-001.bpmn", "BPMN-002.bpmn"):
        bpmn = ElementTree.parse(modelado / "bpmn" / archivo)
        elementos = list(bpmn.iter())
        ids = [n.attrib["id"] for n in elementos if "id" in n.attrib]
        assert len(ids) == len(set(ids))
        for nodo in elementos:
            for clave in ("sourceRef", "targetRef", "processRef", "bpmnElement"):
                if clave in nodo.attrib:
                    assert nodo.attrib[clave] in ids
            if nodo.tag.rsplit("}", 1)[-1] in {"incoming", "outgoing", "flowNodeRef"}:
                assert nodo.text in ids
        if archivo == "BPMN-002.bpmn":
            modelo = "{http://www.omg.org/spec/BPMN/20100524/MODEL}"
            carriles = {n.attrib["name"]: n for n in bpmn.iter(modelo + "lane")}
            assert set(carriles) == {"Cliente", "Aplicación local"}
            tareas_humanas = [n.attrib["id"] for n in bpmn.iter(modelo + "userTask")]
            assert tareas_humanas == ["Confirmar"]
            assert tareas_humanas[0] in {n.text for n in carriles["Cliente"]}
