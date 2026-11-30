# Soluciones M01

> Código completo en `soluciones/M01/` (16/16 tests; laboratorio comprobado: con el control activo el nivel oscila entre ≈ 62 y 80 %).

## B1
13824 es la mitad del rango → **5,0 bar**, GOOD. −5000 está fuera de rango por más del 2 % → **BAD** (rotura de hilo o fallo). 28000 supera el máximo dentro del margen → **UNCERTAIN**, saturado a 10,0.
```python
span = raw_max - raw_min
eu = eu_min + (raw - raw_min) * (eu_max - eu_min) / span
if raw < raw_min - margen*span or raw > raw_max + margen*span: return eu, MALA
if raw < raw_min or raw > raw_max: return clamp(eu), INCIERTA
return eu, BUENA
```

## B2
```python
a, b, c, d = struct.pack(">f", valor)
ABCD → ((a<<8)|b, (c<<8)|d)      CDAB → ((c<<8)|d, (a<<8)|b)
```
1,0 = `0x3F800000` → ABCD (0x3F80, 0x0000), CDAB (0x0000, 0x3F80). Leer 25,0 (CDAB) como ABCD da **2,36e-41**, un número denormal absurdo. Ver valores de ese orden (o enormes) es la señal típica de un orden de palabras equivocado.

## B3
`tipo, n = divmod(ref, 10000)`; valida `tipo ∈ {0,1,3,4}` y `1 ≤ n ≤ 9999`; devuelve `(TABLAS[tipo], n - 1)`. 20001 no es válido porque **no existe la tabla 2**: las referencias clásicas son 0x, 1x, 3x y 4x.

## A1
```python
eventos = []
for t, v in muestras:
    if not eventos or abs(v - eventos[-1][1]) > db: eventos.append((t, v))
```
Señal de 3600 muestras: db = 0,5 → 1057 (≈ 3,4×); db = 1,0 → 344 (≈ 10×).

## A2
```python
if not self.activa:
    if v > self.consigna:
        if self._desde is None: self._desde = t
        if t - self._desde >= self.retardo_on: self.activa = True; self.activaciones += 1
    else: self._desde = None
elif v < self.consigna - self.histeresis:
    self.activa = False; self._desde = None
return self.activa
```
Resultado: **156 activaciones** de la alarma ingenua frente a **3** con histéresis 2 y retardo 5 s en 10 minutos. Con la primera, el operador recibe una alarma cada ~4 s, la ignora (fatiga) y se le escapa la alarma real. Es el problema que resuelve ISA-18.2 (M06).

## A3
1. Petición FC03: `[tid 2B][00 00][00 06][01] 03 00 00 00 03`. Respuesta: `[tid][00 00][00 09][01] 03 06 <6 bytes = 3 registros>`.
2. Con ABCD el nivel sale absurdo (palabras intercambiadas).
3. Sin control, el nivel sube hasta el 100 %. La alarma HI se activa 1 s después de pasar del 85 % (retardo) y no se desactiva hasta bajar del 80 % (histéresis 5).

## R
Variante con garantía: mantener las pendientes **sup = min((v+E−v0)/dt)** e **inf = max((v−E−v0)/dt)** desde el pivote. Cuando `inf > sup` (las puertas se cruzan), se guarda en el instante anterior el punto **sobre la recta de pendiente media de las puertas** (no el valor bruto) y ese punto pasa a ser el pivote. Como la pendiente estaba entre las dos puertas, todos los puntos intermedios quedan a ±E.

¿Por qué falla la clásica? La recta del pivote al **valor bruto** anterior no tiene por qué estar entre las puertas. En nuestra prueba, la clásica daba un error máximo de **1,67** con E = 1.

Resultado (señal de 3600 muestras, E = 1): **252 puntos, error máximo 1,000**, frente a 344 de la banda muerta con db = 1. Swinging door gana sobre todo en rampas, donde la banda muerta guarda un punto cada vez que el valor avanza *db*.
