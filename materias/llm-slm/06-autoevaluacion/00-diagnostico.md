# Test diagnóstico: LLM y SLM

_Realizado: 2026-10-30 · 12 preguntas en 3 rondas (fundamentos → intermedio → avanzado), con la opción "No lo sé"._

## Preguntas
**Ronda 1 · Fundamentos**
1. ¿Qué hace un tokenizador BPE? a) Separa por espacios y asigna un id a cada palabra · b) Parte de caracteres o bytes y fusiona repetidamente los pares más frecuentes hasta formar un vocabulario de subpalabras · c) Convierte cada carácter en un embedding fijo sin vocabulario
2. En softmax(QKᵀ/√d_k)·V, ¿para qué se divide por √d_k? a) Para normalizar la longitud · b) Para simetrizar la matriz · c) Los productos escalares crecen con la dimensión y saturan el softmax, dejando gradientes muy pequeños
3. En un decoder-only, ¿qué impide la máscara causal? a) Que cada posición atienda a tokens futuros · b) Solo que se atienda al padding · c) Que se repitan tokens
4. ¿Qué pasa al bajar la temperatura hacia 0? a) Más diversidad · b) Solo cambia la longitud · c) La distribución se concentra y, en el límite, equivale a greedy

**Ronda 2 · Intermedio**
5. LoRA: a) Poda capas · b) Congela los pesos y entrena una actualización de bajo rango ΔW = B·A en algunas matrices · c) Solo reentrena los embeddings
6. KV cache: a) Guarda keys y values de tokens anteriores para no recalcularlas; crece con el contexto y el batch · b) Caché de respuestas completas · c) Almacén de gradientes
7. Memoria de los pesos de un modelo de 7B a 4 bits: a) ≈ 14 GB · b) ≈ 28 GB · c) ≈ 3,5–4 GB
8. RAG resuelve principalmente: a) La latencia · b) El tamaño del modelo · c) Añadir conocimiento externo, actualizado o privado en el contexto sin reentrenar, y poder citar fuentes

**Ronda 3 · Avanzado**
9. DPO frente a RLHF con PPO: a) DPO optimiza directamente sobre pares preferido/rechazado, sin reward model ni RL online · b) DPO usa dos reward models · c) DPO es cuantización
10. Leyes de escalado tipo Chinchilla: a) Maximizar parámetros · b) Los tokens no importan por encima de 1B · c) Con cómputo fijo, parámetros y tokens crecen juntos (≈ 20 tokens/parámetro); los SLM se entrenan muy por encima de esa proporción para abaratar la inferencia
11. Destilación para SLM: a) Cuantizar a 2 bits · b) El modelo pequeño imita las distribuciones de salida o las generaciones de un teacher grande · c) Podar heads al azar
12. Speculative decoding: a) Votación entre respuestas · b) Bajar la precisión numérica · c) Un modelo borrador propone varios tokens y el grande los verifica en paralelo; la distribución de salida es la misma

<details><summary>Respuestas correctas</summary>

1 b · 2 c · 3 a · 4 c · 5 b · 6 a · 7 c (7·10⁹ parámetros × 0,5 bytes ≈ 3,5 GB, más algo de overhead por escalas y capas sin cuantizar) · 8 c · 9 a · 10 c · 11 b · 12 c

</details>

## Mis resultados
| # | Área | Mi respuesta | Resultado |
|---|---|---|---|
| 1 | Tokenización | No lo sé | ✗ |
| 2 | Atención | c | ✔ |
| 3 | Arquitectura (máscara causal) | No lo sé | ✗ |
| 4 | Muestreo | c | ✔ |
| 5 | Fine-tuning PEFT (LoRA) | No lo sé | ✗ |
| 6 | Inferencia (KV cache) | a | ✔ |
| 7 | Cuantización y memoria | No lo sé | ✗ |
| 8 | RAG | c | ✔ |
| 9 | Alineamiento (DPO/RLHF) | No lo sé | ✗ |
| 10 | Leyes de escalado | No lo sé | ✗ |
| 11 | Destilación | b | ✔ |
| 12 | Speculative decoding | No lo sé | ✗ |

**Total: 5/12 (42 %) · 0 respuestas erróneas · 7 "No lo sé".**

## Lectura por áreas → decisión en el plan
| Área | Resultado | Decisión |
|---|---|---|
| PyTorch (contexto: vengo de TensorFlow) | — | **M01 a fondo**, puente desde TF/Keras |
| Tokenización | 0/1 | **M02 a fondo**, implementando BPE |
| Arquitectura transformer | 1/2 | **M03 a fondo**: máscara causal, bloques, posiciones |
| Leyes de escalado | 0/1 | **M05 a fondo** |
| Fine-tuning PEFT | 0/1 | **M07 a fondo**, con práctica en el clúster |
| Alineamiento | 0/1 | **M08 a fondo** |
| Cuantización y memoria | 0/1 | **M11 a fondo**, con cuentas y medidas reales |
| Speculative decoding | 0/1 | Parte a fondo dentro de M10 |
| Muestreo y KV cache | 2/2 | M10 rápido en esas partes |
| RAG | 1/1 | M12 práctico: construir y evaluar |
| Destilación | 1/1 | M09 práctico |

**Patrón:** tengo la visión del usuario e integrador (cómo se usa y se sirve un modelo), pero no la del constructor (cómo se tokeniza, entrena y adapta) ni las cuentas de recursos. El plan arranca construyendo un GPT desde cero en PyTorch.

_Repetir el diagnóstico (con preguntas nuevas equivalentes) al terminar el nivel 2 y al final._
