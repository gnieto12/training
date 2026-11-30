# Soluciones M01

> Código completo en `soluciones/M01/m01.py` (8/8 tests).

## B1
$\log \pi(a) = \theta_a - \log \sum_j e^{\theta_j}$ → $\partial_{\theta_k} \log \pi(a) = \mathbb{1}[k=a] - \pi_k$ → $e_a - \pi$. Suma: $1 - \sum_k \pi_k = 0$. Es el caso determinista de 2.3: no solo la esperanza del score es 0, sino que aquí cada score suma 0 entre componentes, porque la softmax es invariante a sumar una constante a θ.

## B2
$\partial_k J = \sum_a \bar r_a\, \partial_k \pi_a = \sum_a \bar r_a\, \pi_a(\mathbb{1}[a=k] - \pi_k) = \pi_k \bar r_k - \pi_k J = \pi_k(\bar r_k - J)$. Son positivas las de los brazos **mejores que la media actual**: el gradiente sube su probabilidad. Con θ = (0,5; 0; −0,5): ≈ (−0,172; 0,049; 0,123).

## B3
Discreto: $\sum_a \pi \nabla \log \pi = \sum_a \nabla \pi = \nabla 1 = 0$. Gaussiana: $\partial_\mu \log \pi = (a-\mu)/\sigma^2$, y $\mathbb{E}[a - \mu] = 0$. El caso continuo es la misma idea con una integral: $\int \nabla \pi = \nabla \int \pi = 0$.

## A1
```python
pi = softmax(theta); K = len(pi)
acciones = rng.choice(K, size=n, p=pi)
R = r_medias[acciones] + ruido * rng.standard_normal(n)
scores = np.eye(K)[acciones] - pi
b = np.broadcast_to(np.asarray(baseline, float), (K,))
return scores * (R[:, None] - b[None, :])
```
Resultados (200 000 muestras): varianza total ≈ 68 sin baseline frente a ≈ 0,68 con $b = V$. Sin baseline, $R \approx 10$ multiplica a un score de magnitud ~0,5 con signo aleatorio según la acción. La señal útil (las diferencias de 0,5 entre brazos) queda enterrada bajo un término ~20 veces mayor, y la varianza escala con $\mathbb{E}[R^2]$.

## A2
```python
theta = np.zeros(K); b = 0.0
for t in range(pasos):
    pi = softmax(theta); a = rng.choice(K, p=pi)
    R = r_medias[a] + ruido * rng.standard_normal()
    ventaja = R - b if usar_baseline else R
    theta += lr * ventaja * grad_log_pi(theta, a)
    if usar_baseline: b += beta * (R - b)
    curva[t] = softmax(theta) @ r_medias
```
$J$ final (20 semillas): sin baseline ≈ 10,74; con baseline ≈ 10,95. Sin baseline, algunas semillas se quedan en un brazo subóptimo: los pasos grandes y ruidosos colapsan la softmax pronto. Cifras: sin baseline, desviación típica = 0,235, mediana 10,85, IQR [10,54; 10,94] y 13/20 semillas por debajo de 10,9. Con baseline, desviación típica = 0,007, IQR [10,946; 10,952] y 0/20 por debajo. La media sola esconde que **el problema real es la fiabilidad entre semillas**, y eso es lo que mide rliable en M05.

## R
Fórmula exacta: $\mathbb{E}[s_k^2 R] = \sum_a \pi_a (e_a - \pi)_k^2\, \bar r_a$ y $\mathbb{E}[s_k^2] = \sum_a \pi_a (e_a-\pi)_k^2$ (el ruido tiene media 0 e es independiente de $s$).
Varianza: ≈ 0,63 con $b^*$ frente a ≈ 0,68 con $V$ (−7 %). La ganancia es pequeña porque $b^*_k$ solo difiere de $V$ cuando la ponderación $s_k^2$ cambia mucho entre acciones y las acciones con score grande tienen recompensas muy distintas de la media. Crece con políticas muy picudas (una acción con π ≈ 1 y el resto con scores grandes) y con recompensas muy heterogéneas.
**Investigación (ejemplo):** calcular el gradiente de la política en M minibatches independientes del mismo rollout, estimar la traza de la covarianza y la relación señal/ruido $\|\bar g\|^2 / \mathrm{tr}\,\Sigma$. Si es baja: subir el tamaño de batch o el número de entornos, bajar λ, normalizar recompensas o mejorar el crítico (valor explicado). Es una figura muy útil para un paper.
