"""M01 · Modelo de datos SCADA: tags, escalado, calidad, Modbus y compresión — SOLUCIÓN.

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
    span_raw = raw_max - raw_min
    eu = eu_min + (raw - raw_min) * (eu_max - eu_min) / span_raw
    lo, hi = raw_min - margen * span_raw, raw_max + margen * span_raw
    if raw < lo or raw > hi:
        return eu, MALA
    if raw < raw_min or raw > raw_max:
        return min(max(eu, min(eu_min, eu_max)), max(eu_min, eu_max)), INCIERTA
    return eu, BUENA


# ---------- B2 · float32 en dos registros Modbus ----------
def float32_a_registros(valor: float, orden: str = "ABCD") -> tuple[int, int]:
    """float32 IEEE-754 → dos registros de 16 bits.

    ABCD: big-endian, palabra alta primero (lo "estándar").
    CDAB: palabra baja primero (word swap, muy habitual en equipos reales).
    """
    a, b, c, d = struct.pack(">f", valor)
    if orden == "ABCD":
        return (a << 8) | b, (c << 8) | d
    if orden == "CDAB":
        return (c << 8) | d, (a << 8) | b
    raise ValueError(orden)


def registros_a_float32(r0: int, r1: int, orden: str = "ABCD") -> float:
    if orden == "CDAB":
        r0, r1 = r1, r0
    elif orden != "ABCD":
        raise ValueError(orden)
    return struct.unpack(">f", bytes([r0 >> 8, r0 & 0xFF, r1 >> 8, r1 & 0xFF]))[0]


# ---------- B3 · direccionamiento Modbus "clásico" ----------
TABLAS = {0: "coil", 1: "discrete_input", 3: "input_register", 4: "holding_register"}


def direccion_modbus(ref: int) -> tuple[str, int]:
    """Referencia de 5 dígitos estilo Modicon (p. ej. 40001) → (tabla, offset base 0 en la trama).

    0xxxx coils · 1xxxx discrete inputs · 3xxxx input registers · 4xxxx holding registers.
    40001 → ("holding_register", 0): el famoso desfase de uno.
    """
    tipo, numero = divmod(ref, 10000)
    if tipo not in TABLAS or not 1 <= numero <= 9999:
        raise ValueError(f"referencia no válida: {ref}")
    return TABLAS[tipo], numero - 1


# ---------- A1 · report by exception con banda muerta ----------
def banda_muerta(muestras: list[tuple[float, float]], db: float) -> list[tuple[float, float]]:
    """Devuelve solo los eventos (t, v) que se notificarían: el primero y cada vez que
    |v − último_notificado| > db."""
    eventos: list[tuple[float, float]] = []
    for t, v in muestras:
        if not eventos or abs(v - eventos[-1][1]) > db:
            eventos.append((t, v))
    return eventos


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
        if not self.activa:
            if v > self.consigna:
                if self._desde is None:
                    self._desde = t
                if t - self._desde >= self.retardo_on:
                    self.activa = True
                    self.activaciones += 1
            else:
                self._desde = None
        elif v < self.consigna - self.histeresis:
            self.activa = False
            self._desde = None
        return self.activa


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
    if len(muestras) <= 2:
        return list(muestras)
    guardados = [muestras[0]]
    t0, v0 = muestras[0]
    sup, inf = float("inf"), float("-inf")
    t_prev = t0
    for t, v in muestras[1:]:
        dt = t - t0
        n_sup = min(sup, (v + E - v0) / dt)
        n_inf = max(inf, (v - E - v0) / dt)
        if n_inf > n_sup:                                  # las puertas se cruzan
            pendiente = (sup + inf) / 2
            t0, v0 = t_prev, v0 + pendiente * (t_prev - t0)
            guardados.append((t0, v0))
            dt = t - t0
            sup, inf = (v + E - v0) / dt, (v - E - v0) / dt
        else:
            sup, inf = n_sup, n_inf
        t_prev = t
    pendiente = (sup + inf) / 2
    guardados.append((t_prev, v0 + pendiente * (t_prev - t0)))
    return guardados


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
