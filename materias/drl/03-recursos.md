# Recursos: Deep Reinforcement Learning (avanzado)

_Enlaces verificados el 2026-10-30._ Prioridad: ⭐ imprescindible · ◆ recomendado · ○ opcional

## Teoría
| Prioridad | Recurso | Para qué | Módulos |
|---|---|---|---|
| ⭐ | Reinforcement Learning: An Introduction, 2ª ed. — Sutton & Barto (MIT Press; PDF gratuito en la web de los autores, incompleteideas.net; [notas por capítulos](https://chizkidd.github.io/RL-Sutton-Barto-notes/)) | Cap. 13 (policy gradient), cap. 11 (deadly triad) | M01, M03 |
| ⭐ | [CS285 Deep RL — Sergey Levine (UC Berkeley)](https://rail.eecs.berkeley.edu/deeprlcourse) | Clases en vídeo y diapositivas: policy gradients, actor-crítico, model-based, offline | M01, M02, M07, M08, M09 |
| ◆ | [Spinning Up in Deep RL (OpenAI)](https://spinningup.openai.com/en/latest/) | Derivaciones concisas de VPG, TRPO, PPO, TD3, SAC | M01–M03 |

## Ingeniería y evaluación
| Prioridad | Recurso | Módulos |
|---|---|---|
| ⭐ | [The 37 Implementation Details of PPO (ICLR Blog Track)](https://iclr-blog-track.github.io/2022/03/25/ppo-implementation-details) | M02, M04 |
| ⭐ | CleanRL: implementaciones de un solo archivo en PyTorch ([wiki](https://github.com/vwxyzjn/cleanrl/wiki), [PyPI](https://pypi.org/project/cleanrl/)) | M04 |
| ⭐ | [Deep RL at the Edge of the Statistical Precipice (Agarwal et al., NeurIPS 2021)](https://arxiv.org/abs/2108.13264v4) + biblioteca [rliable](https://pypi.python.org/project/rliable/1.0.0/) | M05, proyecto |
| ◆ | [Gymnasium: crear un entorno propio](https://gymnasium.farama.org/tutorials/gymnasium_basics/environment_creation/) | M04 |

## Fronteras
| Prioridad | Recurso | Módulos |
|---|---|---|
| ⭐ | [Safety-Gymnasium](https://github.com/OmniSafeAI/safety-gymnasium) · [OmniSafe (paper)](https://arxiv.deeppaper.ai/papers/2305.09304v1) · [Benchmarking Safe Exploration (OpenAI, PPO-Lagrangiano)](https://cdn.openai.com/safexp-short.pdf) | M06 |
| ⭐ | [MAPPO: The Surprising Effectiveness of PPO in Cooperative Multi-Agent Games](https://arxiv.org/pdf/2103.01955) · [post de BAIR](https://bair.berkeley.edu/blog/2021/07/14/mappo) | M07 |
| ◆ | [DreamerV3: Mastering Diverse Domains through World Models](https://arxiv.org/abs/2301.04104) | M08 |
| ◆ | [CQL](https://arxiv.org/abs/2006.04779) · [IQL](https://arxiv.org/pdf/2110.06169.pdf) · [Minari (datasets offline)](https://minari.farama.org/content/dataset_standards/) | M09 |
| ◆ | [GRPO en DeepSeekMath](https://arxiv.org/abs/2402.03300) | M10 |
| ◆ | [GAE: High-Dimensional Continuous Control Using GAE](https://arxiv.org/abs/1506.02438) | M02 |

## Sinergias con otras materias
- `materias/llm-slm/`: M01 (PyTorch) antes de M04 de aquí; M08 (DPO) ↔ M10 de aquí; M11 (cuantización) ↔ M11 de aquí.
- `materias/software-embebido/`: M12 (bajo consumo) y el proyecto (nodo con Pico 2) ↔ M11 de aquí.
