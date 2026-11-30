"""M01 · PyTorch para quien viene de TensorFlow — EJERCICIOS.

Completa las partes marcadas con TODO y ejecuta `pytest -q`.
Las funciones auxiliares sin TODO ya están hechas: léelas, también enseñan.
"""
from __future__ import annotations

import math
from pathlib import Path

import torch
import torch.nn as nn
import torch.nn.functional as F
from torch.utils.data import DataLoader, TensorDataset

CORPUS = Path(__file__).with_name("corpus.txt")


# ---------- B2 · autograd ----------
def grad_cubica(x: float) -> float:
    """Derivada de f(x) = x**3 + 2x en x, calculada con autograd."""
    # TODO B2: crea un tensor escalar con requires_grad=True, calcula y, llama a backward()
    raise NotImplementedError

# ---------- B3 · de Keras a nn.Module ----------
class MiMLP(nn.Module):
    """Equivalente a keras.Sequential([Dense(16, 'relu', input_shape=(4,)), Dense(3)])."""

    def __init__(self) -> None:
        super().__init__()
        # TODO B3: define las capas
        raise NotImplementedError

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # TODO B3
        raise NotImplementedError

# ---------- A1 · bucle de entrenamiento ----------
def entrenar_regresion(epochs: int = 100, semilla: int = 0) -> tuple[float, float]:
    """Ajusta y = w·x + b a datos sintéticos de y = 3x + 2 + ruido. Devuelve (w, b)."""
    g = torch.Generator().manual_seed(semilla)
    x = torch.rand(512, 1, generator=g) * 4 - 2
    y = 3 * x + 2 + 0.1 * torch.randn(512, 1, generator=g)
    loader = DataLoader(TensorDataset(x, y), batch_size=32, shuffle=True, generator=g)

    torch.manual_seed(semilla)
    modelo = nn.Linear(1, 1)
    # TODO A1: crea el optimizador (SGD, lr=0.05) y la pérdida (MSE), y escribe el bucle:
    #   por cada epoch, por cada batch: salida -> pérdida -> zero_grad -> backward -> step
    raise NotImplementedError
    return modelo.weight.item(), modelo.bias.item()

# ---------- A2 · modelo de lenguaje bigrama ----------
def construir_vocab(texto: str) -> tuple[dict[str, int], dict[int, str]]:
    chars = sorted(set(texto))
    stoi = {c: i for i, c in enumerate(chars)}
    itos = {i: c for c, i in stoi.items()}
    return stoi, itos


def codificar(texto: str, stoi: dict[str, int]) -> torch.Tensor:
    return torch.tensor([stoi[c] for c in texto], dtype=torch.long)


def decodificar(ids, itos: dict[int, str]) -> str:
    return "".join(itos[int(i)] for i in ids)


class Bigrama(nn.Module):
    """Tabla V×V: la fila del carácter actual son los logits del siguiente."""

    contexto = 1

    def __init__(self, vocab: int) -> None:
        super().__init__()
        self.tabla = nn.Embedding(vocab, vocab)

    def forward(self, idx: torch.Tensor, objetivos: torch.Tensor | None = None):
        # TODO A2: logits = fila de la tabla del ÚLTIMO id de cada ventana -> (B, V)
        #          pérdida = cross_entropy(logits, objetivos) si hay objetivos, si no None
        raise NotImplementedError

def ejemplos(datos: torch.Tensor, contexto: int) -> tuple[torch.Tensor, torch.Tensor]:
    """Pares (ventana de `contexto` ids, siguiente id)."""
    X = torch.stack([datos[i : i + contexto] for i in range(len(datos) - contexto)])
    Y = datos[contexto:]
    return X, Y


def dividir(datos: torch.Tensor, frac: float = 0.9):
    n = int(frac * len(datos))
    return datos[:n], datos[n:]


def entrenar_lm(modelo: nn.Module, datos: torch.Tensor, pasos: int = 2000,
                lr: float = 0.1, batch: int = 64, semilla: int = 0,
                weight_decay: float = 0.0) -> float:
    X, Y = ejemplos(datos, modelo.contexto)
    g = torch.Generator().manual_seed(semilla)
    opt = torch.optim.AdamW(modelo.parameters(), lr=lr, weight_decay=weight_decay)
    modelo.train()
    for _ in range(pasos):
        ix = torch.randint(0, len(X), (batch,), generator=g)
        _, perdida = modelo(X[ix], Y[ix])
        opt.zero_grad()
        perdida.backward()
        opt.step()
    return evaluar_lm(modelo, datos)


@torch.no_grad()
def evaluar_lm(modelo: nn.Module, datos: torch.Tensor) -> float:
    modelo.eval()
    X, Y = ejemplos(datos, modelo.contexto)
    _, perdida = modelo(X, Y)
    return perdida.item()


@torch.no_grad()
def muestrear(modelo: nn.Module, inicio: torch.Tensor, n: int, temperatura: float = 1.0,
              semilla: int = 0) -> torch.Tensor:
    """Genera n ids nuevos a partir de `inicio` (1D, longitud >= contexto)."""
    # TODO A2: en bucle, toma las últimas `modelo.contexto` posiciones, calcula logits,
    #          divídelos por la temperatura, softmax, torch.multinomial(probs, 1, generator=g)
    #          y concaténalo a ids. Usa g = torch.Generator().manual_seed(semilla).
    raise NotImplementedError

def entropia_media(modelo: nn.Module, datos: torch.Tensor, temperatura: float) -> float:
    """Entropía media (nats) de la distribución del siguiente carácter."""
    with torch.no_grad():
        X, _ = ejemplos(datos, modelo.contexto)
        logits, _ = modelo(X)
        p = F.softmax(logits / temperatura, dim=-1)
        return float(-(p * torch.log(p + 1e-12)).sum(-1).mean())


# ---------- R · MLP con contexto de 3 caracteres ----------
class MLPContexto(nn.Module):
    contexto = 3

    def __init__(self, vocab: int, d_emb: int = 16, oculta: int = 128) -> None:
        super().__init__()
        # TODO R: Embedding(vocab, d_emb) -> Linear(3*d_emb, oculta) -> tanh -> Linear(oculta, vocab)
        raise NotImplementedError

    def forward(self, idx: torch.Tensor, objetivos: torch.Tensor | None = None):
        # TODO R: embebe las 3 últimas posiciones, aplánalas (flatten(1)) y pásalas por la red
        raise NotImplementedError

def entrenar_mlp_regularizado(datos_train: torch.Tensor, vocab: int) -> MLPContexto:
    """Reto: un MLP que generalice mejor que el bigrama con este corpus tan pequeño.

    Con 128 neuronas y 3000 pasos memoriza (train ~1.0, val ~3.1). Se reduce la
    capacidad, se acortan los pasos (early stopping) y se añade weight decay.
    """
    # TODO R: primero entrena MLPContexto(vocab) tal cual (pasos=3000, lr=0.01) y compara
    #         train frente a val. Después ajusta capacidad, pasos y weight_decay
    #         hasta superar al bigrama en validación por al menos 0.1.
    raise NotImplementedError

if __name__ == "__main__":
    texto = CORPUS.read_text(encoding="utf-8")
    stoi, itos = construir_vocab(texto)
    datos = codificar(texto, stoi)
    tr, va = dividir(datos)
    V = len(stoi)
    print(f"vocabulario={V}  pérdida uniforme=ln(V)={math.log(V):.3f}")

    torch.manual_seed(0)
    bi = Bigrama(V)
    entrenar_lm(bi, tr)
    print(f"bigrama  train={evaluar_lm(bi, tr):.3f}  val={evaluar_lm(bi, va):.3f}")

    torch.manual_seed(0)
    grande = MLPContexto(V)
    entrenar_lm(grande, tr, pasos=3000, lr=0.01)
    print(f"mlp grande       train={evaluar_lm(grande, tr):.3f}  val={evaluar_lm(grande, va):.3f}  <- sobreajuste")

    mlp = entrenar_mlp_regularizado(tr, V)
    print(f"mlp regularizado train={evaluar_lm(mlp, tr):.3f}  val={evaluar_lm(mlp, va):.3f}")

    for T in (0.5, 1.0, 1.5):
        ids = muestrear(mlp, codificar("El ", stoi), 120, temperatura=T)
        print(f"\nT={T}: {decodificar(ids, itos)}")
