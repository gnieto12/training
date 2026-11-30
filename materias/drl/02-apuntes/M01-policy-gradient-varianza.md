# M01 · Gradiente de la política, baselines y varianza

## 1. Idea clave
El gradiente de la política se puede estimar **sin conocer la dinámica del entorno** gracias al *log-derivative trick*. El estimador básico es insesgado pero tiene una **varianza enorme**, y casi todo lo que se ha inventado después (reward-to-go, baselines, críticos, GAE, PPO) es, en el fondo, **reducción de varianza** pagando a veces un poco de sesgo. Un baseline que no depende de la acción reduce varianza **gratis**: no añade ningún sesgo.

## 2. Derivación

### 2.1 Log-derivative trick y teorema del gradiente de la política
Objetivo: $J(\theta) = \mathbb{E}_{\tau \sim p_\theta}[R(\tau)]$, con $p_\theta(\tau) = \rho(s_0) \prod_t \pi_\theta(a_t|s_t)\, P(s_{t+1}|s_t,a_t)$.

$$\nabla_\theta J = \int \nabla_\theta p_\theta(\tau)\, R(\tau)\, d\tau = \int p_\theta(\tau)\, \nabla_\theta \log p_\theta(\tau)\, R(\tau)\, d\tau = \mathbb{E}_\tau\big[\nabla_\theta \log p_\theta(\tau)\, R(\tau)\big]$$

usando $\nabla p = p\,\nabla \log p$. Como $\rho$ y $P$ no dependen de $\theta$:

$$\nabla_\theta \log p_\theta(\tau) = \sum_t \nabla_\theta \log \pi_\theta(a_t|s_t) \quad\Rightarrow\quad \nabla_\theta J = \mathbb{E}_\tau\Big[\sum_t \nabla_\theta \log \pi_\theta(a_t|s_t)\, R(\tau)\Big]$$

**La dinámica desaparece.** Por eso funciona sin modelo.

### 2.2 Causalidad: reward-to-go
Una acción en $t$ no puede afectar a recompensas anteriores. Se demuestra que $\mathbb{E}[\nabla \log \pi(a_t|s_t)\, r_{t'}] = 0$ para $t' < t$ (es el mismo argumento que el del baseline, ver 2.3, condicionando en $s_t$). Así que:

$$\nabla_\theta J = \mathbb{E}\Big[\sum_t \nabla_\theta \log \pi_\theta(a_t|s_t)\, \hat G_t\Big], \qquad \hat G_t = \sum_{t' \ge t} \gamma^{t'-t} r_{t'}$$

Se quitan términos de media cero y, con ellos, varianza.

### 2.3 Baseline: por qué no sesga (tu P6)
Para cualquier $b(s_t)$ que **no dependa de $a_t$**:

$$\mathbb{E}_{a \sim \pi(\cdot|s)}\big[\nabla_\theta \log \pi_\theta(a|s)\, b(s)\big] = b(s) \sum_a \pi_\theta(a|s) \frac{\nabla_\theta \pi_\theta(a|s)}{\pi_\theta(a|s)} = b(s)\, \nabla_\theta \underbrace{\sum_a \pi_\theta(a|s)}_{=1} = 0$$

Es decir, **el score tiene media cero**: $\mathbb{E}[\nabla \log \pi] = 0$. Restar $b$ no cambia la media del estimador, pero sí su varianza:

$$\mathrm{Var}[s\,(R-b)] = \mathbb{E}[s^2 (R-b)^2] - (\mathbb{E}[sR])^2$$

El segundo término no depende de $b$, así que basta con minimizar el primero.

> Si $b$ dependiera de $a$, aparecería sesgo. Ese es el motivo de que existan los *control variates* dependientes de la acción (Q-Prop, Stein), que corrigen ese sesgo explícitamente.

### 2.4 Baseline óptimo
Por componente $k$ del gradiente, con $s_k = \partial_{\theta_k} \log \pi$:

$$\frac{d}{db_k}\mathbb{E}[s_k^2 (R-b_k)^2] = -2\,\mathbb{E}[s_k^2 (R - b_k)] = 0 \;\Rightarrow\; b_k^* = \frac{\mathbb{E}[s_k^2\, R]}{\mathbb{E}[s_k^2]}$$

Es una media de $R$ **ponderada por la magnitud del score**. En la práctica se usa $b = V(s)$: es casi óptimo, comparte la misma red para todas las componentes y convierte $R - b$ en una estimación de la **ventaja** $A(s,a) = Q(s,a) - V(s)$.

### 2.5 De aquí a actor-crítico (puente a M02)
$$\nabla_\theta J = \mathbb{E}\Big[\sum_t \nabla \log \pi(a_t|s_t)\, \Psi_t\Big], \quad \Psi_t \in \{R(\tau),\ \hat G_t,\ \hat G_t - V(s_t),\ Q(s_t,a_t),\ A(s_t,a_t),\ \delta_t = r_t + \gamma V(s_{t+1}) - V(s_t)\}$$

De izquierda a derecha, la varianza baja y el sesgo sube si $V$ es imperfecta. **GAE** interpola entre $\delta_t$ y $\hat G_t - V$ con $\lambda$ (tu P10).

## 3. Laboratorio (ver `05-ejercicios/M01`)
Bandit de 3 brazos con medias $(10;\ 10{,}5;\ 11)$ y política softmax. El desplazamiento +10 no cambia qué brazo es el mejor, pero:

| Estimador | Media (≈ gradiente exacto) | Varianza total |
|---|---|---|
| Sin baseline | ✔ insesgado | ≈ 68 |
| $b = V$ | ✔ insesgado | ≈ 0,68 (**≈ 100× menos**) |
| $b^*$ óptimo | ✔ insesgado | ≈ 0,63 |

En REINFORCE (20 semillas, 2000 pasos): sin baseline $J \approx 10{,}74$; con un baseline aprendido $J \approx 10{,}95$ (el óptimo es 11).

## 4. Errores típicos
| Error | Consecuencia |
|---|---|
| Baseline que depende de la acción (p. ej. usar $Q(s,a)$ como "baseline") | Gradiente sesgado |
| Calcular $V$ con el mismo minibatch y gradiente sin `detach` | Se filtra el gradiente del crítico a la política |
| No normalizar ventajas por batch (práctica habitual) | Escala del paso inestable entre tareas |
| Recompensas con un desplazamiento grande y sin baseline | La varianza explota y no aprende (es el laboratorio) |
| Confundir "insesgado" con "útil" | Un estimador insesgado y con varianza enorme no sirve con pocas muestras |

## 5. Conexión con el offloading
- Las recompensas de offloading suelen ser **costes negativos con desplazamiento** (latencia + energía ≈ siempre $< 0$). Sin un baseline o crítico bien escalado, el gradiente es casi todo ruido: es exactamente el laboratorio.
- **Pregunta de investigación del módulo:** en tu entorno, ¿qué varianza tiene el estimador de tu algoritmo actual? Medirlo (varianza empírica del gradiente entre minibatches) da un diagnóstico objetivo para elegir $\lambda$, el tamaño de batch o la normalización de la recompensa.

## 6. Para profundizar
- Sutton & Barto, cap. 13 (13.2–13.4: teorema, REINFORCE, baseline).
- CS285, clases de policy gradients (Levine): incluye la derivación del baseline óptimo.
- Spinning Up, "Intro to Policy Optimization" (EGLP lemma = 2.3).
