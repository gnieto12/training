# Test diagnóstico: Deep Reinforcement Learning

_Realizado: 2026-10-30 · 12 preguntas en 3 rondas, con la opción "No lo sé"._

## Preguntas
**Ronda 1 · Fundamentos**
1. Ecuación de optimalidad de Bellman para Q*: a) Q(s,a) = E[r + γ·Q(s',a')], con a' de la política actual · b) Q*(s,a) = E[r + γ·max_a' Q*(s',a')] · c) Suma de recompensas sin descuento
2. Papel de γ: a) Tasa de aprendizaje · b) Pondera el futuro; con γ < 1 el retorno es finito y el horizonte efectivo ≈ 1/(1−γ) · c) Probabilidad de explorar
3. TD frente a MC: a) TD hace bootstrap (menos varianza, con sesgo, no espera al final); MC usa el retorno completo (sin sesgo, más varianza) · b) Al revés · c) TD solo sirve para acciones continuas
4. Off-policy: a) Necesita un modelo · b) Aprende sin entorno · c) Aprende sobre una política objetivo con datos de otra política de comportamiento

**Ronda 2 · Intermedio**
5. DQN usa replay y target network para: a) Romper la correlación y reutilizar datos; estabilizar el objetivo del bootstrap · b) Reducir el número de acciones · c) Sustituir la exploración
6. Restar un baseline b(s) en REINFORCE: a) Introduce sesgo pero acelera · b) Solo vale para acciones discretas · c) Reduce la varianza sin sesgar, porque E[∇log π · b] = 0
7. El clip de PPO: a) Limita el ratio π_nueva/π_vieja a [1−ε, 1+ε] · b) Recorta los gradientes · c) Recorta las recompensas
8. Double DQN corrige: a) El olvido catastrófico · b) La sobreestimación de Q (elige con la red online y evalúa con la target) · c) Un buffer demasiado pequeño

**Ronda 3 · Avanzado**
9. SAC: a) On-policy con clip · b) Actor-crítico off-policy que maximiza retorno + entropía (α ajustable) · c) Model-based
10. λ en GAE: a) Equilibra sesgo y varianza (λ→0 se parece a TD, λ→1 a MC) · b) Decaimiento del LR · c) Coeficiente de entropía
11. Problema principal del RL offline: a) Demasiados datos · b) No hay recompensas · c) Cambio de distribución: acciones fuera del dataset con Q sobreestimada (CQL/IQL)
12. CTDE en MARL: a) Una política central · b) Entrenamiento con información global y ejecución con observaciones locales · c) Agentes independientes

<details><summary>Respuestas correctas</summary>

1 b · 2 b · 3 a · 4 c · 5 a · 6 c · 7 a · 8 b · 9 b · 10 a · 11 c · 12 b

</details>

## Mis resultados
| # | Área | Mi respuesta | Resultado |
|---|---|---|---|
| 1 | Bellman | b | ✔ |
| 2 | Descuento | b | ✔ |
| 3 | TD frente a MC | a | ✔ |
| 4 | On/off-policy | c | ✔ |
| 5 | DQN | a | ✔ |
| 6 | Policy gradient: baseline | No lo sé | ✗ |
| 7 | PPO | a | ✔ |
| 8 | Double DQN | b | ✔ |
| 9 | SAC / entropía máxima | b | ✔ |
| 10 | GAE | a | ✔ |
| 11 | Offline RL | c | ✔ |
| 12 | MARL / CTDE | b | ✔ |

**Total: 11/12 (92 %) · 0 respuestas erróneas · 1 "No lo sé".**

## Lectura por áreas → decisión en el plan
| Área | Resultado | Decisión |
|---|---|---|
| Teoría del gradiente de la política | 0/1 | **M01 a fondo**: demostraciones + laboratorio numérico |
| Actor-crítico, PPO, GAE | 2/2 | M02: profundizar en la derivación (trust region) y los detalles de implementación |
| Value-based y entropía máxima | 3/3 | M03: repaso teórico (deadly triad, TD3/SAC) |
| Fundamentos (Bellman, TD, off-policy) | 4/4 | No se repasan |
| Offline RL, MARL | 2/2 | M07 y M09 aplicados a mi problema |

**Patrón:** soy un practicante avanzado que conoce bien los algoritmos y sus trucos. Lo que más rendimiento me va a dar es (1) el porqué teórico, (2) el rigor experimental y (3) llevar las fronteras a mi investigación. El curso va directo a eso, sin repasar lo básico.

_Diagnóstico final (abril 2027): 12 preguntas nuevas sobre los temas de los módulos M01–M11._
