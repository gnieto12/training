# Test M01 · Policy gradient, baselines y varianza

8 preguntas · superado con ≥ 7/8.

1. El log-derivative trick permite estimar $\nabla J$ sin: a) Recompensas b) Conocer la dinámica $P(s'|s,a)$ c) Muestrear trayectorias
2. ¿Por qué un baseline $b(s)$ no introduce sesgo? a) Porque es pequeño b) Porque $\mathbb{E}_{a\sim\pi}[\nabla \log \pi(a|s)] = 0$ c) Porque se aprende por separado
3. Si el baseline depende de la acción, $b(s,a)$: a) Sigue siendo insesgado b) Puede sesgar el gradiente salvo que se corrija c) Reduce siempre más la varianza
4. Reward-to-go frente al retorno total: a) Elimina términos de media cero y reduce la varianza b) Introduce sesgo c) Solo vale con γ = 1
5. Baseline óptimo por componente: a) $\mathbb{E}[R]$ b) $\mathbb{E}[s_k^2 R]/\mathbb{E}[s_k^2]$ c) $\max R$
6. Con $b = V(s)$, el término $(G_t - V(s_t))$ estima: a) La ventaja $A(s_t, a_t)$ b) $Q(s_t,a_t)$ c) El error TD exacto
7. Recompensas de coste siempre negativas (≈ −50 ± 2) sin baseline: a) Ningún problema b) La varianza es enorme y el aprendizaje, lento o inestable c) El gradiente cambia de signo y aprende a empeorar
8. Para $\pi = \mathrm{softmax}(\theta)$, $\nabla_\theta \log \pi(a)$ es: a) $\pi$ b) $e_a - \pi$ c) $e_a \odot \pi$

<details><summary>Respuestas</summary>

1 b · 2 b · 3 b · 4 a · 5 b · 6 a · 7 b (en esperanza sigue siendo correcto, pero la varianza lo hace inútil con pocas muestras) · 8 b

</details>
