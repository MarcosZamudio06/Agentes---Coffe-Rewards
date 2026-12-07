from decimal import Decimal

import pytest
from fastapi.testclient import TestClient

from empleado_pruebas import configurar_empleado, entrar_empleado


@pytest.mark.parametrize(("texto", "esperado"), [("150", 15), ("159", 15), ("9", 0), ("19.99", 1)])
def test_calcula_puntos_por_cada_diez_pesos_completos(texto, esperado):
    from fidelizacion import calcular_puntos, interpretar_importe

    importe = interpretar_importe(texto)
    assert isinstance(importe, Decimal)
    assert importe == Decimal(texto)
    assert calcular_puntos(importe) == esperado


@pytest.mark.parametrize("texto", ["", "café", "0", "-1", "NaN", "Infinity", "0.001"])
def test_rechaza_importes_invalidos(texto):
    from fidelizacion import interpretar_importe

    with pytest.raises(ValueError):
        interpretar_importe(texto)


@pytest.mark.parametrize(
    ("referencia", "importe"), [("   ", "159"), ("DEMO-VENTA", "0"), ("DEMO-VENTA", "café")]
)
def test_rechaza_formulario_invalido_sin_necesitar_base(monkeypatch, referencia, importe):
    from principal import aplicacion

    configurar_empleado(monkeypatch)
    monkeypatch.delenv("CAFE_DATABASE_URL", raising=False)
    with TestClient(aplicacion) as cliente:
        respuesta = cliente.post(
            "/empleado/compras",
            data={"codigo": "DEMO-001", "referencia": referencia, "importe": importe, "csrf": entrar_empleado(cliente)},
        )

    assert respuesta.status_code == 422
