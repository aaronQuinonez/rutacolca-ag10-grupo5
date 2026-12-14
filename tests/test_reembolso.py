"""Pruebas de HU-RC-21, escritas desde la especificación ANTES del código.
La variable de entorno MODULO elige la versión: MODULO=borrador_ia.reembolso_v0 pytest tests"""
import importlib, os
from decimal import Decimal
import pytest

calc = importlib.import_module(os.environ.get("MODULO", "rutacolca.reembolso")).calcular_reembolso


@pytest.mark.parametrize("horas, pct", [(100, 100), (72, 100), (71.9, 50), (24, 50), (23.9, 0), (0, 0)])
def test_porcentaje_por_anticipacion_del_cliente(horas, pct):
    assert calc("100.00", horas, "cliente")["porcentaje"] == pct


@pytest.mark.parametrize("motivo", ["clima", "operador"])
def test_clima_y_operador_devuelven_todo(motivo):
    assert calc("80.00", 2, motivo)["monto"] == Decimal("80.00")


def test_redondeo_mitad_hacia_arriba():
    assert calc("120.25", 30, "cliente")["monto"] == Decimal("60.13")


def test_deriva_a_supervisor_segun_la_politica():
    en_el_limite = calc("300.00", 5, "clima")
    assert en_el_limite["requiere_supervisor"] is False
    assert en_el_limite["monto"] == Decimal("300.00")
    assert en_el_limite["porcentaje"] == 100

    sobre_el_limite = calc("300.01", 5, "clima")
    assert sobre_el_limite["requiere_supervisor"] is True
    assert sobre_el_limite["monto"] == Decimal("300.01")
    assert sobre_el_limite["porcentaje"] == 100

    assert calc("400.00", 80, "cliente")["requiere_supervisor"] is True
    assert calc("520.00", 5, "clima")["requiere_supervisor"] is True


@pytest.mark.parametrize("monto, horas, motivo", [("0", 10, "cliente"), ("-5", 10, "cliente"),
                                                  ("20000", 10, "cliente"), ("100", -1, "cliente"),
                                                  ("100", 10, "lluvia")])
def test_rechaza_entradas_invalidas(monto, horas, motivo):
    with pytest.raises(ValueError):
        calc(monto, horas, motivo)
