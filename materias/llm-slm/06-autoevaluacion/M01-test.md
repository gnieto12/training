# Test M01 · PyTorch desde TensorFlow

8 preguntas · superado con ≥ 7/8. Anota la nota en `progreso.md`.

1. ¿Qué pasa si olvidas `opt.zero_grad()` en el bucle? a) Nada, PyTorch los borra solo b) Los gradientes se acumulan entre pasos y el entrenamiento se descontrola c) Da un error
2. El equivalente de `Dense(64)` aplicado a una entrada de 128 es: a) `nn.Linear(64)` b) `nn.Linear(128, 64)` c) `nn.Linear(64, 128)`
3. ¿Qué recibe `F.cross_entropy` como primer argumento? a) Probabilidades tras softmax b) Logits c) Log-probabilidades
4. Forma de `torch.randn(2, 5, 8) @ torch.randn(8, 100)`: a) `(2, 5, 100)` b) `(2, 8, 100)` c) error
5. Un modelo de caracteres con V = 65 que no ha aprendido nada tiene una pérdida aproximada de: a) 0 b) 1 c) ln 65 ≈ 4,17
6. ¿Para qué sirve `with torch.no_grad():` al evaluar? a) No construye el grafo de gradientes: ahorra memoria y tiempo b) Desactiva el dropout c) Congela los pesos para siempre
7. Train baja hasta 0,9 y val sube de 2,5 a 3,2. Diagnóstico: a) Falta entrenar más b) Sobreajuste: reducir la capacidad, parar antes o regularizar c) Learning rate demasiado bajo
8. ¿Cómo se implementa una tabla de bigramas entrenable en PyTorch? a) `nn.Linear(V, 1)` b) `nn.Embedding(V, V)` c) `nn.Embedding(1, V)`

<details><summary>Respuestas</summary>

1 b · 2 b · 3 b · 4 a · 5 c · 6 a (el dropout lo desactiva `model.eval()`) · 7 b · 8 b

</details>
