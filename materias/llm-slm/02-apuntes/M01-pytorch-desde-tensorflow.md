# M01 · PyTorch para quien viene de TensorFlow

## 1. Idea clave
PyTorch es "NumPy con gradientes": tensores que recuerdan cómo se calcularon y pueden derivarse hacia atrás. No hay `compile` ni `fit`: el bucle de entrenamiento se escribe a mano. Es más código, pero se ve todo, y todo el ecosistema LLM (Hugging Face, TRL, PEFT, nanoGPT…) está escrito así.

## 2. Conceptos

### 2.1 Equivalencias TensorFlow/Keras → PyTorch
| TensorFlow / Keras | PyTorch | Nota |
|---|---|---|
| `tf.Tensor`, `tf.Variable` | `torch.Tensor` (los parámetros son `nn.Parameter`) | Mutables; `requires_grad=True` para derivar |
| `tf.GradientTape` | autograd implícito: `loss.backward()` | Los gradientes se **acumulan** en `.grad` → hay que ponerlos a cero |
| `keras.layers.Layer` / `keras.Model` | `nn.Module` (`__init__` + `forward`) | `model(x)` llama a `forward` |
| `Dense(n)` | `nn.Linear(entrada, n)` | En PyTorch se indica **la dimensión de entrada** |
| `Embedding(V, d)` | `nn.Embedding(V, d)` | Igual |
| `model.compile(opt, loss)` | `opt = torch.optim.AdamW(model.parameters())`, `loss_fn = nn.CrossEntropyLoss()` | Objetos sueltos |
| `model.fit(...)` | bucle propio (2.3) | |
| `tf.data.Dataset` | `Dataset` + `DataLoader` | `DataLoader` hace batch y shuffle |
| colocación automática en GPU | `.to(device)` explícito | Modelo **y** datos al mismo dispositivo |
| `training=True/False` | `model.train()` / `model.eval()` | Afecta a dropout y batchnorm |
| `@tf.function` | `torch.compile(model)` | Opcional; todo es eager por defecto |
| `model.save()` | `torch.save(model.state_dict(), "m.pt")` | Se guardan los pesos; la clase está en el código |
| `SparseCategoricalCrossentropy(from_logits=True)` | `F.cross_entropy(logits, objetivos)` | Recibe **logits** e índices de clase |

### 2.2 Tensores: formas y broadcasting
- `x.shape`, `x.dtype`, `x.device`. Los LLM trabajan casi siempre con `(B, T, C)`: batch, posición (tiempo) y canales (dimensión del embedding).
- **Broadcasting**: las dimensiones se alinean por la derecha; una dimensión de 1 se estira. `(4,3) + (3,)` → `(4,3)`; `(5,1) * (1,7)` → `(5,7)`.
- `@` es el producto matricial por lotes: `(B,T,C) @ (C,V)` → `(B,T,V)`. Así se calculan los logits de un LLM.
- `view` exige memoria contigua; `reshape` copia si hace falta. Después de `transpose` usa `reshape` o `.contiguous().view(...)`.

### 2.3 El bucle de entrenamiento (siempre el mismo)
```python
model.train()
for epoch in range(epochs):
    for xb, yb in loader:
        xb, yb = xb.to(device), yb.to(device)
        logits = model(xb)              # 1. salida (forward)
        loss = loss_fn(logits, yb)      # 2. pérdida
        opt.zero_grad()                 # 3. gradientes a cero (¡se acumulan!)
        loss.backward()                 # 4. backprop: rellena p.grad
        opt.step()                      # 5. actualiza los parámetros
```
Para evaluar: `model.eval()` y `with torch.no_grad():` (no guarda el grafo, así que gasta menos memoria).

### 2.4 Un modelo de lenguaje es un clasificador repetido
Para predecir el siguiente carácter de entre V posibles se hace una clasificación en V clases. La pérdida es la **entropía cruzada**: $\mathcal{L} = -\log p_\theta(x_{t+1} \mid x_{\le t})$.
- Un modelo que no sabe nada (uniforme) tiene $\mathcal{L} = \ln V$. Con V = 47 caracteres, 3,85 nats. Es la **referencia** que hay que batir.
- **Bigrama**: una tabla $V \times V$ cuya fila $i$ son los logits del carácter siguiente a $i$. En PyTorch es literalmente `nn.Embedding(V, V)`.
- **Muestreo con temperatura**: $p_i = \mathrm{softmax}(z_i / T)$. Con T < 1 la distribución es más puntiaguda y con T > 1 más plana. Esto ya lo sabías (diagnóstico P4); aquí lo implementas.

## 3. Ejemplo resuelto: Keras → PyTorch
```python
# Keras
model = keras.Sequential([layers.Dense(16, activation="relu", input_shape=(4,)), layers.Dense(3)])
model.compile(optimizer="adam", loss=keras.losses.SparseCategoricalCrossentropy(from_logits=True))
model.fit(x, y, epochs=10, batch_size=32)
```
```python
# PyTorch
class Net(nn.Module):
    def __init__(self):
        super().__init__()
        self.l1, self.l2 = nn.Linear(4, 16), nn.Linear(16, 3)
    def forward(self, x):
        return self.l2(F.relu(self.l1(x)))      # devuelve logits

model = Net().to(device)
opt = torch.optim.Adam(model.parameters(), lr=1e-3)
loader = DataLoader(TensorDataset(x, y), batch_size=32, shuffle=True)
for epoch in range(10):
    for xb, yb in loader:
        loss = F.cross_entropy(model(xb), yb)
        opt.zero_grad(); loss.backward(); opt.step()
```

## 4. Errores típicos
| Error | Síntoma | Solución |
|---|---|---|
| Olvidar `opt.zero_grad()` | La pérdida oscila o diverge (los gradientes se suman entre pasos) | Ponerlo en cada iteración |
| Aplicar `softmax` antes de `cross_entropy` | Entrena peor (softmax doble) | `cross_entropy` recibe logits |
| Modelo en GPU y datos en CPU | `RuntimeError: Expected all tensors to be on the same device` | `.to(device)` en los dos |
| `view` después de `transpose` | `RuntimeError: view size is not compatible…` | `reshape` |
| Evaluar sin `model.eval()` / `no_grad()` | Dropout activo, memoria disparada | `model.eval()` + `torch.no_grad()` |
| `loss` en lugar de `loss.item()` al guardar historiales | Fuga de memoria (guardas el grafo) | `.item()` |
| Mirar solo la pérdida de entrenamiento | Sobreajuste sin detectar (lo verás en el reto) | Separar train y val siempre |

## 5. Conexión
- M02: el vocabulario de caracteres de hoy se convierte en un vocabulario BPE de subpalabras.
- M03–M04: el bigrama mira 1 carácter y el MLP del reto mira 3. Un transformer mira toda la ventana y **decide a qué atender**. El bucle de entrenamiento no cambia.
- M07: con LoRA el bucle es el mismo, pero solo se entrenan unos pocos parámetros (`requires_grad=False` en el resto).
- Mi trabajo (DRL): el patrón `zero_grad → backward → step` es idéntico al de entrenar una política.

## 6. Para profundizar
- Tutoriales oficiales "Learn the Basics" y apéndice A del libro de Raschka.
- Karpathy, "Zero to Hero": vídeos de micrograd y makemore (bigrama y MLP, que es exactamente este módulo).
