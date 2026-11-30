"""Tests de M01. Ejecutar con:  pytest -q"""
import math

import pytest
import torch

import m01

TEXTO = m01.CORPUS.read_text(encoding="utf-8")


def _implementado(fn, *args, **kw):
    try:
        return fn(*args, **kw)
    except NotImplementedError:
        pytest.skip("todavía sin implementar")


def test_b2_grad_cubica():
    assert _implementado(m01.grad_cubica, 2.0) == pytest.approx(14.0)


def test_b3_mimlp_forma_y_parametros():
    modelo = _implementado(m01.MiMLP)
    assert modelo(torch.randn(8, 4)).shape == (8, 3)
    assert sum(p.numel() for p in modelo.parameters()) == 131


def test_a1_regresion():
    w, b = _implementado(m01.entrenar_regresion)
    assert w == pytest.approx(3.0, abs=0.1)
    assert b == pytest.approx(2.0, abs=0.1)


def test_a2_vocab_ida_y_vuelta():
    stoi, itos = _implementado(m01.construir_vocab, TEXTO)
    frase = "El modelo predice."
    assert m01.decodificar(m01.codificar(frase, stoi), itos) == frase


def test_a2_bigrama_aprende():
    stoi, _ = _implementado(m01.construir_vocab, TEXTO)
    datos = m01.codificar(TEXTO, stoi)
    torch.manual_seed(0)
    modelo = m01.Bigrama(len(stoi))
    perdida = _implementado(m01.entrenar_lm, modelo, datos)
    assert perdida < math.log(len(stoi)) - 1.0      # mucho mejor que el azar


def test_a2_temperatura_baja_concentra():
    stoi, _ = _implementado(m01.construir_vocab, TEXTO)
    datos = m01.codificar(TEXTO, stoi)
    torch.manual_seed(0)
    modelo = m01.Bigrama(len(stoi))
    _implementado(m01.entrenar_lm, modelo, datos)
    h_baja = m01.entropia_media(modelo, datos, 0.5)
    h_alta = m01.entropia_media(modelo, datos, 1.5)
    assert h_baja < h_alta


def test_reto_mlp_supera_al_bigrama_en_validacion():
    stoi, _ = _implementado(m01.construir_vocab, TEXTO)
    tr, va = m01.dividir(m01.codificar(TEXTO, stoi))
    torch.manual_seed(0)
    bi = m01.Bigrama(len(stoi))
    _implementado(m01.entrenar_lm, bi, tr)
    mlp = _implementado(m01.entrenar_mlp_regularizado, tr, len(stoi))
    assert m01.evaluar_lm(mlp, va) < m01.evaluar_lm(bi, va) - 0.1
