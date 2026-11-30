"""Tests de M01 (DRL). Ejecutar con:  pytest -q"""
import numpy as np
import pytest

import m01

THETA = np.array([0.5, 0.0, -0.5])


def _implementado(fn, *args, **kw):
    try:
        return fn(*args, **kw)
    except NotImplementedError:
        pytest.skip("todavía sin implementar")


def test_b1_score_coincide_con_diferencias_finitas():
    for a in range(3):
        g = _implementado(m01.grad_log_pi, THETA, a)
        num = np.zeros(3)
        for k in range(3):
            d = np.zeros(3); d[k] = 1e-6
            num[k] = (np.log(m01.softmax(THETA + d)[a]) - np.log(m01.softmax(THETA - d)[a])) / 2e-6
        assert np.allclose(g, num, atol=1e-5)
        assert abs(g.sum()) < 1e-12           # el score de una softmax suma 0


def test_b2_gradiente_exacto_por_diferencias_finitas():
    g = _implementado(m01.gradiente_exacto, THETA)
    J = lambda th: m01.softmax(th) @ m01.R_MEDIAS
    num = np.array([(J(THETA + d) - J(THETA - d)) / 2e-6 for d in np.eye(3) * 1e-6])
    assert np.allclose(g, num, atol=1e-6)


@pytest.mark.parametrize("b", [0.0, 5.0, "V"])
def test_a1_insesgado_con_cualquier_baseline_constante(b):
    rng = np.random.default_rng(1)
    b = m01.valor(THETA) if b == "V" else b
    m = _implementado(m01.muestras_gradiente, THETA, 400_000, b, rng)
    assert np.allclose(m.mean(0), m01.gradiente_exacto(THETA), atol=0.02)


def test_a1_baseline_reduce_varianza():
    rng = np.random.default_rng(2)
    v0 = m01.varianza_total(_implementado(m01.muestras_gradiente, THETA, 100_000, 0.0, rng))
    vV = m01.varianza_total(m01.muestras_gradiente(THETA, 100_000, m01.valor(THETA), rng))
    assert vV < v0 / 20                      # con el offset +10, la reducción es enorme


def test_r_baseline_optimo_no_peor_que_V():
    rng = np.random.default_rng(3)
    bstar = _implementado(m01.baseline_optimo, THETA)
    m_opt = m01.muestras_gradiente(THETA, 400_000, bstar, rng)
    m_V = m01.muestras_gradiente(THETA, 400_000, m01.valor(THETA), rng)
    assert np.allclose(m_opt.mean(0), m01.gradiente_exacto(THETA), atol=0.02)   # sigue insesgado
    assert m01.varianza_total(m_opt) <= m01.varianza_total(m_V) * 1.01


def test_a2_reinforce_con_baseline_aprende_mejor():
    sin = np.array([_implementado(m01.reinforce_bandit, 2000, 0.01, False, s)[-1] for s in range(20)])
    con = np.array([m01.reinforce_bandit(2000, 0.01, True, s)[-1] for s in range(20)])
    assert con.mean() > sin.mean()
    assert con.mean() > 10.8                 # casi siempre elige el mejor brazo (11.0)
