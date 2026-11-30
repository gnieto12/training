"""M01 · Gradiente de la política, baselines y varianza — SOLUCIÓN.

Laboratorio con un bandit de K brazos y política softmax, donde todo se puede
calcular exactamente: así se comprueba numéricamente lo que se demuestra en los apuntes.
Solo necesita NumPy.
"""
from __future__ import annotations

import numpy as np

# Bandit de referencia: recompensas medias con un desplazamiento grande (+10).
# El desplazamiento no cambia qué brazo es mejor, pero dispara la varianza sin baseline.
R_MEDIAS = np.array([10.0, 10.5, 11.0])
RUIDO = 1.0


def softmax(theta: np.ndarray) -> np.ndarray:
    z = theta - theta.max()
    e = np.exp(z)
    return e / e.sum()


# ---------- B1 · score function ----------
def grad_log_pi(theta: np.ndarray, a: int) -> np.ndarray:
    """∇_θ log π_θ(a) para π = softmax(θ):  e_a − π."""
    g = -softmax(theta)
    g[a] += 1.0
    return g


# ---------- B2 · gradiente exacto ----------
def gradiente_exacto(theta: np.ndarray, r_medias: np.ndarray = R_MEDIAS) -> np.ndarray:
    """∇J(θ) = Σ_a π(a) r̄(a) ∇log π(a) = π ⊙ (r̄ − J),  con J = Σ_a π(a) r̄(a)."""
    pi = softmax(theta)
    J = pi @ r_medias
    return pi * (r_medias - J)


# ---------- A1 · estimador Monte Carlo con baseline ----------
def muestras_gradiente(theta: np.ndarray, n: int, baseline, rng: np.random.Generator,
                       r_medias: np.ndarray = R_MEDIAS, ruido: float = RUIDO) -> np.ndarray:
    """Devuelve n estimaciones de una muestra g = ∇log π(a) · (R − b), forma (n, K).

    `baseline` puede ser un escalar o un vector de forma (K,) (baseline por componente).
    """
    pi = softmax(theta)
    K = len(pi)
    acciones = rng.choice(K, size=n, p=pi)
    R = r_medias[acciones] + ruido * rng.standard_normal(n)
    scores = np.eye(K)[acciones] - pi                 # (n, K): ∇log π(a_i)
    b = np.broadcast_to(np.asarray(baseline, dtype=float), (K,))
    return scores * (R[:, None] - b[None, :])


def varianza_total(muestras: np.ndarray) -> float:
    """Traza de la covarianza: suma de las varianzas de cada componente."""
    return float(muestras.var(axis=0, ddof=1).sum())


def valor(theta: np.ndarray, r_medias: np.ndarray = R_MEDIAS) -> float:
    """V = J(θ) = E_π[R]: el baseline 'natural'."""
    return float(softmax(theta) @ r_medias)


# ---------- R · baseline óptimo ----------
def baseline_optimo(theta: np.ndarray, r_medias: np.ndarray = R_MEDIAS,
                    ruido: float = RUIDO) -> np.ndarray:
    """Baseline que minimiza la varianza, por componente k:

        b*_k = E[ s_k² · R ] / E[ s_k² ],   s = ∇log π(a)

    Exacto para el bandit (R independiente de s dado a; E[R | a] = r̄(a)).
    """
    pi = softmax(theta)
    K = len(pi)
    s = np.eye(K) - pi                       # fila a: score de la acción a
    s2 = s**2                                # (a, k)
    num = (pi[:, None] * s2 * r_medias[:, None]).sum(axis=0)
    den = (pi[:, None] * s2).sum(axis=0)
    return num / den


# ---------- A2 · REINFORCE con y sin baseline aprendido ----------
def reinforce_bandit(pasos: int, lr: float, usar_baseline: bool, semilla: int,
                     r_medias: np.ndarray = R_MEDIAS, ruido: float = RUIDO,
                     beta: float = 0.05) -> np.ndarray:
    """REINFORCE de una muestra por paso. Devuelve la recompensa esperada J(θ_t) por paso.

    Baseline aprendido: media móvil exponencial de R (tasa beta).
    """
    rng = np.random.default_rng(semilla)
    K = len(r_medias)
    theta = np.zeros(K)
    b = 0.0
    curva = np.empty(pasos)
    for t in range(pasos):
        pi = softmax(theta)
        a = rng.choice(K, p=pi)
        R = r_medias[a] + ruido * rng.standard_normal()
        ventaja = R - b if usar_baseline else R
        theta += lr * ventaja * grad_log_pi(theta, a)
        if usar_baseline:
            b += beta * (R - b)
        curva[t] = softmax(theta) @ r_medias
    return curva


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    theta = np.array([0.5, 0.0, -0.5])
    exacto = gradiente_exacto(theta)
    print("gradiente exacto      ", np.round(exacto, 4))
    for nombre, b in [("sin baseline", 0.0), ("b = V", valor(theta)),
                      ("b óptimo", baseline_optimo(theta))]:
        m = muestras_gradiente(theta, 200_000, b, rng)
        print(f"{nombre:13s} media={np.round(m.mean(0), 4)}  var_total={varianza_total(m):9.4f}")

    finales = {}
    for usar in (False, True):
        curvas = np.array([reinforce_bandit(2000, 0.01, usar, s) for s in range(20)])
        finales[usar] = curvas[:, -1]
        print(f"REINFORCE baseline={usar!s:5}  J final media={curvas[:, -1].mean():.3f} "
              f"(óptimo {R_MEDIAS.max():.1f})")
