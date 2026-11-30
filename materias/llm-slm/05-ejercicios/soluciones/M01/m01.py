"""M01 · PyTorch para quien viene de TensorFlow — SOLUCIÓN."""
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
    t = torch.tensor(x, requires_grad=True)
    y = t**3 + 2 * t
    y.backward()
    return t.grad.item()


# ---------- B3 · de Keras a nn.Module ----------
class MiMLP(nn.Module):
    """Equivalente a keras.Sequential([Dense(16, 'relu', input_shape=(4,)), Dense(3)])."""

    def __init__(self) -> None:
        super().__init__()
        self.capa1 = nn.Linear(4, 16)
        self.capa2 = nn.Linear(16, 3)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.capa2(F.relu(self.capa1(x)))


# ---------- A1 · bucle de entrenamiento ----------
def entrenar_regresion(epochs: int = 100, semilla: int = 0) -> tuple[float, float]:
    """Ajusta y = w·x + b a datos sintéticos de y = 3x + 2 + ruido. Devuelve (w, b)."""
    g = torch.Generator().manual_seed(semilla)
    x = torch.rand(512, 1, generator=g) * 4 - 2
    y = 3 * x + 2 + 0.1 * torch.randn(512, 1, generator=g)
    loader = DataLoader(TensorDataset(x, y), batch_size=32, shuffle=True, generator=g)

    torch.manual_seed(semilla)
    modelo = nn.Linear(1, 1)
    opt = torch.optim.SGD(modelo.parameters(), lr=0.05)
    perdida_fn = nn.MSELoss()
    modelo.train()
    for _ in range(epochs):
        for xb, yb in loader:
            pred = modelo(xb)                # 1. salida
            perdida = perdida_fn(pred, yb)   # 2. pérdida
            opt.zero_grad()                  # 3. gradientes a cero
            perdida.backward()               # 4. backprop
            opt.step()                       # 5. actualizar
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
        logits = self.tabla(idx[:, -1])          # (B, V)
        perdida = None if objetivos is None else F.cross_entropy(logits, objetivos)
        return logits, perdida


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
    modelo.eval()
    g = torch.Generator().manual_seed(semilla)
    ids = inicio.clone()
    for _ in range(n):
        ventana = ids[-modelo.contexto :].unsqueeze(0)
        logits, _ = modelo(ventana)
        probs = F.softmax(logits[0] / temperatura, dim=-1)
        siguiente = torch.multinomial(probs, 1, generator=g)
        ids = torch.cat([ids, siguiente])
    return ids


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
        self.emb = nn.Embedding(vocab, d_emb)
        self.oculta = nn.Linear(self.contexto * d_emb, oculta)
        self.salida = nn.Linear(oculta, vocab)

    def forward(self, idx: torch.Tensor, objetivos: torch.Tensor | None = None):
        e = self.emb(idx[:, -self.contexto :]).flatten(1)   # (B, 3·d_emb)
        logits = self.salida(torch.tanh(self.oculta(e)))
        perdida = None if objetivos is None else F.cross_entropy(logits, objetivos)
        return logits, perdida


def entrenar_mlp_regularizado(datos_train: torch.Tensor, vocab: int) -> MLPContexto:
    """Reto: un MLP que generalice mejor que el bigrama con este corpus tan pequeño.

    Con 128 neuronas y 3000 pasos memoriza (train ~1.0, val ~3.1). Se reduce la
    capacidad, se acortan los pasos (early stopping) y se añade weight decay.
    """
    torch.manual_seed(0)
    modelo = MLPContexto(vocab, d_emb=8, oculta=32)
    entrenar_lm(modelo, datos_train, pasos=1000, lr=0.01, weight_decay=0.1)
    return modelo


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
