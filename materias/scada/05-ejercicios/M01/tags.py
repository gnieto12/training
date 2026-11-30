"""M01 · Modelo de datos SCADA: tags, escalado, calidad, Modbus y compresión — EJERCICIOS (completa los TODO y ejecuta `pytest -q`).

Python puro (sin dependencias). Lo que hace por dentro cualquier SCADA o historian.
"""
from __future__ import annotations

import struct
from dataclasses import dataclass

BUENA, MALA, INCIERTA = "GOOD", "BAD", "UNCERTAIN"


# ---------- B1 · escalado a unidades de ingeniería ----------
def escalar(raw: float, raw_min: float, raw_max: float, eu_min: float, eu_max: float,
            margen: float = 0.02) -> tuple[float, str]:
    """Escalado lineal raw → unidades de ingeniería (EU) con calidad.

    Fuera de rango con un margen del 2 % del span → MALA (rotura de hilo,
    cortocircuito, saturación). Dentro del margen → INCIERTA y se satura.
    """
    # TODO B1
    raise NotImplementedError

# ---------- B2 · float32 en dos registros Modbus ----------
def float32_a_registros(valor: float, orden: str = "ABCD") -> tuple[int, int]:
    """float32 IEEE-754 → dos registros de 16 bits.

    ABCD: big-endian, palabra alta primero (lo "estándar").
    CDAB: palabra baja primero (word swap, muy habitual en equipos reales).
    """
    # TODO B2: usa struct.pack(">f", valor) para obtener los 4 bytes A B C D
    raise NotImplementedError


def registros_a_float32(r0: int, r1: int, orden: str = "ABCD") -> float:
    # TODO B2: la operación inversa (struct.unpack(">f", bytes([...])))
    raise NotImplementedError

# ---------- B3 · direccionamiento Modbus "clásico" ----------
TABLAS = {0: "coil", 1: "discrete_input", 3: "input_register", 4: "holding_register"}


def direccion_modbus(ref: int) -> tuple[str, int]:
    """Referencia de 5 dígitos estilo Modicon (p. ej. 40001) → (tabla, offset base 0 en la trama).

    0xxxx coils · 1xxxx discrete inputs · 3xxxx input registers · 4xxxx holding registers.
    40001 → ("holding_register", 0): el famoso desfase de uno.
    """
    # TODO B3: divmod(ref, 10000) te da (tipo, número); valida y resta 1. Usa TABLAS.
    raise NotImplementedError

# ---------- A1 · report by exception con banda muerta ----------
def banda_muerta(muestras: list[tuple[float, float]], db: float) -> list[tuple[float, float]]:
    """Devuelve solo los eventos (t, v) que se notificarían: el primero y cada vez que
    |v − último_notificado| > db."""
    # TODO A1
    raise NotImplementedError

# ---------- A2 · alarma de alto con histéresis y retardo ----------
@dataclass
class AlarmaAlta:
    """Alarma HI según buenas prácticas (ISA-18.2): banda muerta de desactivación y
    retardo de activación para evitar chattering."""

    consigna: float
    histeresis: float = 0.0
    retardo_on: float = 0.0          # s por encima de la consigna antes de activar
    activa: bool = False
    _desde: float | None = None
    activaciones: int = 0

    def actualizar(self, t: float, v: float) -> bool:
        # TODO A2: si no está activa, activa tras `retardo_on` s seguidos por encima de la consigna
        #          (usa self._desde) y cuenta la activación; si está activa, se desactiva
        #          solo al bajar de consigna − histeresis. Devuelve self.activa.
        raise NotImplementedError

# ---------- R · compresión swinging door ----------
def swinging_door(muestras: list[tuple[float, float]], E: float) -> list[tuple[float, float]]:
    """Compresión 'swinging door' (típica de historians).

    Desde el último punto guardado (pivote) se mantienen dos "puertas": la pendiente
    máxima y la mínima de las rectas que pasan a ±E de todos los puntos vistos. Cuando
    se cruzan, ya no hay ninguna recta válida → se guarda un punto en el instante
    anterior. Se guarda el punto SOBRE la recta media de las puertas (no el valor
    bruto), lo que garantiza que la interpolación lineal tiene error ≤ E. La variante
    clásica guarda el valor bruto y puede superar E.
    """
    # TODO R: implementa el algoritmo. Pista: guarda t0, v0 (pivote), las pendientes
    #         sup/inf de las puertas y el instante anterior. Ver apuntes, sección 2.6.
    raise NotImplementedError


def interpolar(guardados: list[tuple[float, float]], t: float) -> float:
    for (ta, va), (tb, vb) in zip(guardados, guardados[1:]):
        if ta <= t <= tb:
            return va if tb == ta else va + (vb - va) * (t - ta) / (tb - ta)
    raise ValueError(t)


if __name__ == "__main__":
    import math
    import random

    random.seed(0)
    senal = [(t * 1.0, 50 + 10 * math.sin(t / 60) + random.gauss(0, 0.3)) for t in range(3600)]
    for db in (0.5, 1.0):
        print(f"banda muerta {db}: {len(banda_muerta(senal, db))} de {len(senal)} muestras")
    sd = swinging_door(senal, 1.0)
    err = max(abs(v - interpolar(sd, t)) for t, v in senal)
    print(f"swinging door E=1.0: {len(sd)} puntos, error máx {err:.3f}")

    ruido = [(t * 1.0, 80 + random.gauss(0, 0.8)) for t in range(600)]   # justo en la consigna
    ingenua, buena = AlarmaAlta(80), AlarmaAlta(80, histeresis=2, retardo_on=5)
    for t, v in ruido:
        ingenua.actualizar(t, v)
        buena.actualizar(t, v)
    print(f"activaciones: ingenua={ingenua.activaciones}  con histéresis+retardo={buena.activaciones}")
