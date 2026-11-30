# Soluciones M01

> Ábrelas solo después de intentarlo. Código completo en `soluciones/M01/m01.py` (7/7 tests).

## B1
1. `(4, 3)`: broadcasting de `(3,)` sobre las filas.
2. `(8, 16, 10)`: matmul por lotes; la última dimensión de `c` (32) se contrae con la primera de `d`.
3. `(6, 4)`.
4. `(3, 2, 4)`.
5. **Error**: `RuntimeError: view size is not compatible with input tensor's size and stride`. Tras `transpose` la memoria no es contigua. → `e.transpose(0, 1).reshape(-1)` (forma `(24,)`).
6. `(5, 7)`: ambas dimensiones de 1 se estiran.

## B2
$f'(x) = 3x^2 + 2$ → $f'(2) = 14$.
```python
t = torch.tensor(x, requires_grad=True)
y = t**3 + 2 * t
y.backward()
return t.grad.item()
```

## B3
`Linear(4,16)`: 4·16 + 16 = 80 · `Linear(16,3)`: 16·3 + 3 = 51 · **Total 131**.
```python
self.capa1, self.capa2 = nn.Linear(4, 16), nn.Linear(16, 3)
def forward(self, x): return self.capa2(F.relu(self.capa1(x)))
```

## A1
```python
opt = torch.optim.SGD(modelo.parameters(), lr=0.05)
perdida_fn = nn.MSELoss()
for _ in range(epochs):
    for xb, yb in loader:
        perdida = perdida_fn(modelo(xb), yb)
        opt.zero_grad(); perdida.backward(); opt.step()
```

## A2
```python
def forward(self, idx, objetivos=None):
    logits = self.tabla(idx[:, -1])
    perdida = None if objetivos is None else F.cross_entropy(logits, objetivos)
    return logits, perdida
```
```python
g = torch.Generator().manual_seed(semilla)
ids = inicio.clone()
for _ in range(n):
    logits, _ = modelo(ids[-modelo.contexto:].unsqueeze(0))
    probs = F.softmax(logits[0] / temperatura, dim=-1)
    ids = torch.cat([ids, torch.multinomial(probs, 1, generator=g)])
return ids
```
Resultados de referencia (pueden variar unas centésimas): V = 47 → $\ln V$ = 3,85; bigrama train ≈ 2,17 y val ≈ 2,5–2,6. Con T = 0,5 salen palabras reales repetidas ("calcula", "modelo"); con T = 1,5, combinaciones raras. Es la P4 del diagnóstico, ahora vista en tu propio modelo.

## R
1. Ver `MLPContexto` en la solución (Embedding → flatten → Linear → tanh → Linear).
2. **Sobreajuste**: el MLP grande (≈ 13 000 parámetros, 3 600 caracteres de texto) llega a train ≈ 0,96 pero val ≈ 3,2–3,3, **peor que el bigrama**. Ha memorizado el texto de entrenamiento.
3. Con `d_emb=8`, `oculta=32`, 1000 pasos y `weight_decay=0.1` → train ≈ 1,72 y **val ≈ 2,30** (frente a ≈ 2,5–2,6 del bigrama).
4. Más parámetros no ayudan si faltan datos: hay que vigilar siempre la validación. En el fine-tuning (M07), con datasets pequeños de dominio, esto es justo lo que se controla con LoRA (pocos parámetros entrenables), pocas épocas y early stopping. Y es la intuición de las leyes de escalado (M05): parámetros y datos deben crecer juntos.
