"""Tests de M01 (SCADA). Ejecutar con:  pytest -q"""
import math
import random

import pytest

import tags


def _impl(fn, *a, **k):
    try:
        return fn(*a, **k)
    except NotImplementedError:
        pytest.skip("todavía sin implementar")


# B1
def test_escalado_4_20mA():
    # transmisor 4-20 mA → ADC 0..27648 (rango típico de una entrada analógica S7) → 0..10 bar
    eu, q = _impl(tags.escalar, 13824, 0, 27648, 0.0, 10.0)
    assert eu == pytest.approx(5.0) and q == tags.BUENA


def test_escalado_calidad():
    _, q_mala = _impl(tags.escalar, -5000, 0, 27648, 0.0, 10.0)      # rotura de hilo
    eu, q_inc = tags.escalar(28000, 0, 27648, 0.0, 10.0)            # ligera saturación
    assert q_mala == tags.MALA
    assert q_inc == tags.INCIERTA and eu == pytest.approx(10.0)


# B2
@pytest.mark.parametrize("orden", ["ABCD", "CDAB"])
def test_float32_ida_y_vuelta(orden):
    r = _impl(tags.float32_a_registros, 123.456, orden)
    assert all(0 <= x <= 0xFFFF for x in r)
    assert tags.registros_a_float32(*r, orden) == pytest.approx(123.456, rel=1e-6)


def test_float32_valor_conocido():
    # 1.0f = 0x3F800000
    assert _impl(tags.float32_a_registros, 1.0, "ABCD") == (0x3F80, 0x0000)
    assert tags.float32_a_registros(1.0, "CDAB") == (0x0000, 0x3F80)


def test_float32_orden_equivocado_da_basura():
    r = _impl(tags.float32_a_registros, 25.0, "CDAB")
    assert tags.registros_a_float32(*r, "ABCD") != pytest.approx(25.0)


# B3
@pytest.mark.parametrize("ref,esperado", [
    (40001, ("holding_register", 0)), (40100, ("holding_register", 99)),
    (30010, ("input_register", 9)), (1, ("coil", 0)), (10001, ("discrete_input", 0)),
])
def test_direcciones(ref, esperado):
    assert _impl(tags.direccion_modbus, ref) == esperado


def test_direccion_invalida():
    with pytest.raises(ValueError):
        _impl(tags.direccion_modbus, 20001)       # no existe la tabla 2


# A1
def test_banda_muerta():
    m = [(0, 10.0), (1, 10.2), (2, 10.6), (3, 10.7), (4, 9.9), (5, 9.5)]
    ev = _impl(tags.banda_muerta, m, 0.5)
    assert ev == [(0, 10.0), (2, 10.6), (4, 9.9)]


# A2
def test_alarma_histeresis_y_retardo_reducen_chattering():
    random.seed(1)
    senal = [(float(t), 80 + random.gauss(0, 0.8)) for t in range(600)]
    ingenua = _impl(tags.AlarmaAlta, 80)
    buena = tags.AlarmaAlta(80, histeresis=2, retardo_on=5)
    for t, v in senal:
        _impl(ingenua.actualizar, t, v)
        buena.actualizar(t, v)
    assert ingenua.activaciones > 50
    assert buena.activaciones <= ingenua.activaciones / 10


def test_alarma_detecta_exceso_real():
    a = _impl(tags.AlarmaAlta, 80, histeresis=2, retardo_on=5)
    estados = [_impl(a.actualizar, float(t), 90.0) for t in range(10)]
    assert estados[4] is False and estados[5] is True and a.activaciones == 1


# R
def test_swinging_door_error_acotado_y_comprime():
    random.seed(0)
    senal = [(float(t), 50 + 10 * math.sin(t / 60) + random.gauss(0, 0.3)) for t in range(3600)]
    E = 1.0
    sd = _impl(tags.swinging_door, senal, E)
    assert sd[0] == senal[0] and sd[-1][0] == senal[-1][0]   # cubre todo el intervalo
    assert max(abs(v - tags.interpolar(sd, t)) for t, v in senal) <= E + 1e-9
    assert len(sd) < len(senal) / 10
