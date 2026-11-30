# Recursos: LLM y SLM

_Enlaces verificados el 2026-10-30 (aparecen en resultados de búsqueda o se han abierto)._ Prioridad: ⭐ imprescindible · ◆ recomendado · ○ opcional

## Columna vertebral: construir desde cero
| Prioridad | Recurso | Tipo | Coste | Módulos |
|---|---|---|---|---|
| ⭐ | [Build a Large Language Model (From Scratch) — Sebastian Raschka (Manning, 2024)](https://Www.github.com/rasbt/LLMs-from-scratch) (repositorio con todo el código) | Libro + notebooks PyTorch; funciona en un portátil. Apéndice A: introducción a PyTorch; apéndice E: LoRA; extras: DPO, Llama 3.2 y Qwen3 desde cero | Libro de pago, código gratis | M01–M04, M07, M08 |
| ⭐ | [Neural Networks: Zero to Hero — Andrej Karpathy](https://karpathy.ai/zero-to-hero.html) | Vídeos con código: micrograd, makemore, "Let's build GPT", el tokenizador, reproducir GPT-2 | Gratis | M01–M04 |
| ◆ | nanochat (Karpathy, repositorio `karpathy/nanochat` en GitHub; [reseña](https://aiengineerguide.com/til/nanochat-by-andrej-karpathy/)) | Pipeline completo y mínimo de un chat: tokenizador, preentrenamiento, SFT, RL | Gratis (necesita GPU) | M04, M05, M07 (en el clúster) |
| ◆ | [Stanford CS336 — Language Modeling from Scratch](https://stanford-cs336.github.io/spring2025/) | Curso universitario completo (vídeos públicos): tokenización, arquitectura, escalado, inferencia, datos, alineamiento | Gratis | M05, M10 (profundizar) |

## Aplicar y desplegar
| Prioridad | Recurso | Tipo | Módulos |
|---|---|---|---|
| ⭐ | [Hugging Face LLM Course](https://huggingface.co/learn/llm-course/chapter1/1) | Curso oficial gratuito: transformers, datasets, fine-tuning, razonamiento | M06, M07, M09 |
| ⭐ | [Hands-On Large Language Models — Jay Alammar y Maarten Grootendorst (O'Reilly)](https://github.com/handsonllm) | Libro muy visual con notebooks: embeddings, RAG, fine-tuning | M06, M09, M12 |
| ◆ | AI Engineering — Chip Huyen (O'Reilly, 2025) ([ficha](https://www.goodreads.com/book/show/216848047)) | Ingeniería de aplicaciones: evaluación, RAG, agentes, optimización de inferencia | M12–M14 |
| ◆ | [Tutoriales de PyTorch: Learn the Basics](https://docs.pytorch.org/tutorials/beginner/basics/) | Documentación oficial | M01 |

## Papers clave (leer resumen + figuras; secciones indicadas en los apuntes)
| Paper | Módulo |
|---|---|
| [Chinchilla: Training Compute-Optimal LLMs (Hoffmann et al., 2022)](https://arxiv.org/pdf/2203.15556) | M05 |
| [LoRA (Hu et al., 2021)](https://arxiv.org/abs/2106.09685) | M07 |
| [QLoRA (Dettmers et al., 2023)](https://arxiv.org/abs/2305.14314) | M07, M11 |
| [DPO (Rafailov et al., 2023)](https://arxiv.org/pdf/2305.18290.pdf) | M08 |
| [Speculative Decoding (Leviathan et al., 2023)](https://arxiv.org/pdf/2211.17192) | M10 |

## Herramientas (documentación)
| Herramienta | Para qué | Módulos |
|---|---|---|
| [TRL (Hugging Face): integración con PEFT](https://huggingface.co/docs/trl/main/en/peft_integration) · [quickstart](https://huggingface.co/docs/trl/v1.9.0/quickstart) | SFT, DPO y GRPO con LoRA | M07, M08 |
| [Unsloth + TRL](https://huggingface.co/docs/trl/en/unsloth_integration) | Fine-tuning QLoRA rápido y con poca VRAM | M07 |
| llama.cpp (repositorio `ggml-org/llama.cpp`; [guía de creación de GGUF](https://app.readytensor.ai/publications/llamacpp-guide-for-creating-ggufs-hcDn2L4uNtfz)) | Inferencia en CPU/edge, cuantización GGUF | M10, M11 |
| Ollama (ya instalado) | Servir SLM en local con API | M06, M11–M13 |
| Model Context Protocol ([especificación](https://modelcontextprotocol.info/specification/)) | Estándar para conectar herramientas a LLM | M13 |

> Si Ikerlan te da acceso a O'Reilly, ahí están Hands-On LLMs y AI Engineering.
