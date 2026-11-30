# Plan de estudio: Deep Reinforcement Learning (avanzado)

_≈ 35 h (30 h de módulos + 5 h de proyecto) · ≈ 1,5 h/semana · 2026-11-02 → 2027-04-30_

Formato de cada módulo: **teoría con derivaciones → laboratorio pequeño y verificable → pregunta de investigación aplicada al offloading**.

## Mapa
```mermaid
flowchart LR
  PG[M01 Policy gradient y varianza] --> AC[M02 Actor-crítico, TRPO/PPO] --> VB[M03 Value-based y max-entropía]
  AC --> ENG[M04 Ingeniería en PyTorch] --> EV[M05 Evaluación estadística]
  EV --> SAFE[M06 Safe/constrained RL] & MARL[M07 MARL]
  EV --> MB[M08 Model-based] & OFF[M09 Offline y sim2real]
  AC --> LLM[M10 RL para LLM]
  ENG --> EDGE[M11 Políticas en edge/MCU]
  SAFE & MARL & EDGE --> PF[Proyecto: offloading con restricciones]
```

## Módulos

### Nivel 1 · Teoría sólida (≈ 9 h)
| # | Módulo | Objetivos ("al terminar sé…") | Horas | Recurso principal | Modo |
|---|---|---|---|---|---|
| M01 | Gradiente de la política, baselines y varianza | demostrar el teorema del gradiente de la política (log-derivative trick), la causalidad (reward-to-go), que cualquier baseline independiente de la acción es insesgado y cuál es el baseline óptimo; medirlo numéricamente | 3 | Sutton & Barto cap. 13 + CS285 (policy gradients) + `02-apuntes/M01` | **A fondo** |
| M02 | Actor-crítico, regiones de confianza y PPO | derivar el estimador GAE, el surrogate objective, la cota de TRPO y el gradiente natural; justificar los detalles de implementación de PPO | 3 | Paper GAE + CS285 + "37 Implementation Details of PPO" | Profundizar |
| M03 | Value-based moderno y máxima entropía | explicar la deadly triad, la sobreestimación (Double/TD3) y derivar el soft Bellman de SAC | 3 | Sutton & Barto cap. 11 + Spinning Up (TD3, SAC) | Repaso teórico |

### Nivel 2 · Ingeniería e investigación (≈ 11 h)
| # | Módulo | Objetivos | Horas | Recurso principal | Modo |
|---|---|---|---|---|---|
| M04 | Ingeniería DRL en PyTorch | portar una implementación propia de TF a PyTorch al estilo CleanRL; entornos Gymnasium propios, vectorizados, wrappers, logging; checklist de depuración | 3 | CleanRL + tutorial de entornos de Gymnasium | Práctico |
| M05 | Evaluación estadística rigurosa | elegir el número de semillas, usar IQM, intervalos bootstrap estratificados y performance profiles; informar como en un paper | 2 | Paper y biblioteca rliable | **Clave para publicar** |
| M06 | Safe / constrained RL | formular un CMDP, usar PPO-Lagrangiano y CPO, ajustar los multiplicadores; restricciones de latencia y energía | 3 | Safety-Gymnasium/OmniSafe + Ray et al. (OpenAI) | **Investigación** |
| M07 | RL multiagente | entender la no-estacionariedad, MAPPO, factorización de valor (QMIX) y comunicación; offloading con varios dispositivos | 3 | Paper MAPPO + CS285 | **Investigación** |

### Nivel 3 · Fronteras (≈ 10 h)
| # | Módulo | Objetivos | Horas | Recurso principal | Modo |
|---|---|---|---|---|---|
| M08 | Model-based RL | Dyna, world models, DreamerV3, planificación (MPC, MCTS/MuZero); cuándo compensan | 3 | Paper DreamerV3 + CS285 (model-based) | Frontera |
| M09 | Offline RL y sim2real | aplicar CQL e IQL, off-policy evaluation, domain randomization; aprender de logs reales | 2,5 | Papers CQL e IQL + Minari | Frontera |
| M10 | RL para LLM | RLHF con PPO, DPO como RL implícito, GRPO (sin crítico); por qué el RL vuelve a los LLM | 2 | Paper DeepSeekMath (GRPO) + M08 del curso de LLM | Puente |
| M11 | Políticas en edge/MCU | destilar y cuantizar una política, inferencia en RPi o Pico, latencia y energía de la propia decisión | 2 | Embebido M12 + LLM M11 | Puente |

### Proyecto final (≈ 5 h) · ver `07-proyecto-final/`

## Calendario orientativo (≈ 1,5 h/semana)
| Semanas | Fechas | Módulo | Hito |
|---|---|---|---|
| 1–2 | 02-nov → 15-nov | M01 | Demostraciones + laboratorio de varianza |
| 3–4 | 16-nov → 29-nov | M02 | Derivación de GAE y PPO |
| 5–6 | 30-nov → 13-dic | M03 | Soft Bellman derivado |
| 7 | 14-dic → 20-dic | M04 (1/2) | Primer entorno de offloading en Gymnasium |
| — | 21-dic → 06-ene | margen de Navidad | Repaso espaciado |
| 8 | 07-ene → 13-ene | M04 (2/2) | PPO portado a PyTorch (ya con M01 de LLM hecho) |
| 9 | 14-ene → 20-ene | M05 | Informe rliable de mis resultados actuales |
| 10–11 | 21-ene → 03-feb | M06 | PPO-Lagrangiano · **Diagnóstico intermedio** |
| 12–13 | 04-feb → 17-feb | M07 | MAPPO en el entorno de offloading |
| 14–15 | 18-feb → 03-mar | M08 | Model-based frente a model-free (lectura + mini-experimento) |
| 16–17 | 04-mar → 17-mar | M09 | IQL sobre logs |
| 18 | 18-mar → 24-mar | M10 | GRPO explicado y comparado con PPO |
| 19 | 25-mar → 31-mar | M11 | Política cuantizada en la RPi |
| 20–23 | 01-abr → 30-abr | Proyecto | **Mini-paper + diagnóstico final** |
