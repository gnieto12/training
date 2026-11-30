# Plan de estudio: LLM y SLM

_≈ 58 h (50 h de módulos + 8 h de proyecto) · ≈ 2,5 h/semana · ≈ 23 semanas + 2 de margen · 2026-11-02 → 2027-04-30_

Ajustado al diagnóstico del 2026-10-30. **A fondo** = laguna; **práctico** = ya entiendo el concepto y toca implementarlo.

## Mapa de la materia
```mermaid
flowchart LR
  PT[M01 PyTorch] --> TOK[M02 Tokenización] --> TR[M03 Transformer] --> GPT[M04 GPT desde cero]
  GPT --> SC[M05 Preentrenamiento y escalado] --> HF[M06 Hugging Face]
  HF --> FT[M07 SFT + LoRA/QLoRA] --> AL[M08 Alineamiento DPO] --> DI[M09 Destilación y SLM]
  HF --> INF[M10 Inferencia eficiente] --> Q[M11 Cuantización y edge]
  HF --> RAG[M12 RAG] --> AG[M13 Agentes y tool use]
  DI & Q & AG --> EV[M14 Evaluación y seguridad] --> PF[Proyecto final]
```

## Módulos

### Nivel 1 · Fundamentos: construir (≈ 17 h)
| # | Módulo | Objetivos ("al terminar sé…") | Horas | Recurso principal | Modo |
|---|---|---|---|---|---|
| M01 | PyTorch para quien viene de TensorFlow | usar tensores, broadcasting y autograd, escribir `nn.Module`, hacer el bucle de entrenamiento a mano, usar `DataLoader` y la GPU; entrenar un modelo de lenguaje bigrama de caracteres | 4 | Tutoriales oficiales de PyTorch + Raschka (apéndice A) + `02-apuntes/M01` | **A fondo** |
| M02 | Tokenización | explicar e implementar BPE, comparar tokenizadores (tiktoken, SentencePiece), ver cómo afectan al coste, al idioma y al código | 3 | Karpathy (vídeo del tokenizador) + Raschka cap. 2 | **A fondo** |
| M03 | El transformer por dentro | implementar self-attention y multi-head con máscara causal, posiciones (RoPE), MLP, LayerNorm/RMSNorm y conexiones residuales; contar parámetros | 5 | Raschka cap. 3–4 + Karpathy "Let's build GPT" | **A fondo** |
| M04 | GPT pequeño desde cero | preentrenar un mini-GPT en CPU o GPU, generar texto, leer curvas de pérdida | 5 | Raschka cap. 5 + Karpathy build-nanogpt | Práctico |

### Nivel 2 · Entrenar y adaptar (≈ 16 h)
| # | Módulo | Objetivos | Horas | Recurso principal | Modo |
|---|---|---|---|---|---|
| M05 | Preentrenamiento, datos y leyes de escalado | explicar Chinchilla, el presupuesto de cómputo (≈ 6·N·D FLOPs), la calidad de datos y por qué los SLM se "sobreentrenan"; conocer las familias SLM actuales | 3 | Paper Chinchilla + Stanford CS336 | **A fondo** |
| M06 | Ecosistema Hugging Face | cargar modelos y tokenizadores, chat templates, `generate`, datasets; correr un SLM en local | 3 | HF LLM Course | Práctico |
| M07 | Fine-tuning: SFT, LoRA y QLoRA | preparar un dataset de instrucciones, entrenar LoRA/QLoRA con TRL+PEFT o Unsloth en el clúster, elegir rango, alpha y módulos objetivo, fusionar adaptadores | 5 | Papers LoRA/QLoRA + docs TRL/PEFT + Raschka cap. 7 | **A fondo** |
| M08 | Alineamiento: RLHF, DPO y variantes | explicar el pipeline RLHF (reward model + PPO), deducir la intuición de DPO y entrenar DPO con TRL | 3 | Paper DPO + material extra de Raschka | **A fondo** |
| M09 | Destilación y SLM | generar datos sintéticos con un teacher, destilar por logits o por respuestas, conocer la poda y su compromiso con la calidad | 2 | HF LLM Course + Hands-On LLMs | Práctico |

### Nivel 3 · Desplegar y aplicar (≈ 17 h)
| # | Módulo | Objetivos | Horas | Recurso principal | Modo |
|---|---|---|---|---|---|
| M10 | Inferencia eficiente | dimensionar la KV cache, distinguir prefill y decode, batching, speculative decoding, servidores (vLLM, llama-server) | 3 | Paper de speculative decoding + CS336 (inferencia) | Mixto |
| M11 | Cuantización y despliegue edge | calcular memoria (pesos + KV), cuantizar INT8/INT4, usar GGUF y llama.cpp, Ollama en CPU y Raspberry Pi; medir tokens/s y consumo | 4 | llama.cpp + papers QLoRA/GPTQ/AWQ | **A fondo** |
| M12 | RAG | elegir embeddings, chunking, base vectorial, reranking; evaluar el recuperador y la respuesta | 4 | Hands-On LLMs + AI Engineering (Huyen) | Práctico |
| M13 | Agentes y tool use | usar function calling, ReAct y MCP, y diseñar herramientas seguras; agente con un SLM local | 3 | AI Engineering + especificación MCP | Práctico |
| M14 | Evaluación y seguridad | construir benchmarks propios, LLM-as-judge y sus sesgos, medir alucinaciones, prompt injection; nociones del AI Act | 3 | AI Engineering (Huyen) | Aplicado |

### Proyecto final (≈ 8 h) · ver `07-proyecto-final/`

## Calendario orientativo (≈ 2,5 h/semana)
| Semanas | Fechas | Módulos | Hito |
|---|---|---|---|
| 1–2 | 02-nov → 15-nov | M01 | Modelo bigrama entrenado en PyTorch |
| 3 | 16-nov → 22-nov | M02 | BPE propio funcionando |
| 4–5 | 23-nov → 06-dic | M03 | Bloque transformer con tests de forma y máscara |
| 6–7 | 07-dic → 20-dic | M04 | Mini-GPT generando texto |
| — | 21-dic → 06-ene | margen de Navidad | Repaso espaciado |
| 8 | 07-ene → 13-ene | M05 | Explicar Chinchilla con números |
| 9 | 14-ene → 20-ene | M06 | SLM corriendo en local con HF y Ollama |
| 10–11 | 21-ene → 03-feb | M07 | Primer QLoRA en el clúster |
| 12 | 04-feb → 10-feb | M08 | DPO entrenado · **Diagnóstico intermedio** |
| 13 | 11-feb → 17-feb | M09 | Dataset sintético destilado |
| 14 | 18-feb → 24-feb | M10 | Medida de prefill y decode, speculative decoding probado |
| 15–16 | 25-feb → 10-mar | M11 | SLM GGUF en la Raspberry Pi con métricas |
| 17–18 | 11-mar → 24-mar | M12 | RAG evaluado |
| 19 | 25-mar → 31-mar | M13 | Agente con herramientas |
| 20 | 01-abr → 07-abr | M14 | Benchmark propio |
| 21–23 | 08-abr → 30-abr | Proyecto final | **Entrega + diagnóstico final** |
