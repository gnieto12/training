# Proyecto final: Asistente técnico on-device con offloading edge-cloud

## Enunciado
Construir un **asistente técnico para el nodo de monitorización de vibración** (el proyecto final de software embebido) que funcione **en el borde**:
1. **SLM adaptado al dominio**: un modelo pequeño (≈ 0,5–4B, a elegir en M05/M06) ajustado con **QLoRA en el clúster** sobre un dataset de preguntas y respuestas técnicas. El dataset se genera por **destilación** desde un modelo grande y se revisa a mano (≥ 300 ejemplos), a partir de mis apuntes y de documentación pública (datasheets, guías de mantenimiento). Opcional: una pasada de **DPO** con pares buena/mala respuesta.
2. **RAG** sobre esa documentación, con citas de la fuente.
3. **Agente con herramientas**: (a) leer el CSV de medidas del nodo y calcular estadísticas y tendencias; (b) consultar la documentación. Expuestas, idealmente, como servidor MCP.
4. **Despliegue edge**: el modelo cuantizado a **GGUF** se sirve con llama.cpp u Ollama en la **Raspberry Pi** (o en CPU). Medir RAM, tokens/s (prefill y decode) y latencia de extremo a extremo.
5. **Router de offloading**: decidir por consulta si responde el SLM local o se deriva a un LLM grande del clúster, según la complejidad o la confianza, la latencia y el coste. Conecta con mi línea de investigación.

## Qué demuestra
M01–M04 (bases, PyTorch) · M05–M06 (elección del modelo) · M07–M09 (QLoRA, DPO, destilación) · M10–M11 (inferencia, cuantización, edge) · M12–M13 (RAG, agentes, MCP) · M14 (evaluación).

## Entregables
- [ ] Repositorio con `datos/` (generación y limpieza), `entrenamiento/` (scripts del clúster), `edge/` (GGUF, configuración de llama.cpp/Ollama), `app/` (RAG + agente + router) y `eval/`
- [ ] Ficha del modelo: base, datos, hiperparámetros de LoRA, licencias
- [ ] **Evaluación** con 50 preguntas propias: base, base+RAG, FT, FT+RAG y LLM grande. Métricas: exactitud (juez LLM + revisión manual de una muestra), fidelidad a las fuentes, latencia, memoria y % de consultas derivadas
- [ ] Informe de 2–3 páginas: resultados, compromisos edge/cloud y limitaciones (alucinaciones, seguridad, datos)

## Rúbrica
| Criterio | Peso | Insuficiente | Bien | Excelente |
|---|---|---|---|---|
| Adaptación del modelo | 20 % | Sin fine-tuning o empeora | QLoRA mejora al base en el benchmark | + DPO o destilación con ablación |
| RAG y agente | 20 % | Recupera mal o sin citas | RAG con citas + 1 herramienta | Recuperador evaluado + herramientas por MCP |
| Edge y eficiencia | 20 % | No corre en edge | GGUF en RPi/CPU con métricas | Comparativa de cuantizaciones (calidad frente a velocidad) |
| Router de offloading | 15 % | Ausente | Regla fija razonada | Política aprendida o calibrada con datos |
| Evaluación | 15 % | Anecdótica | Benchmark propio con métricas | + análisis de errores y sesgos del juez |
| Documentación | 10 % | Ninguna | README y ficha del modelo | Decisiones registradas y reproducibilidad |

## Hitos
| Hito | Fecha | Estado |
|---|---|---|
| Dataset y benchmark de 50 preguntas listos | 2027-04-14 | pendiente |
| Modelo ajustado + GGUF en la RPi | 2027-04-22 | pendiente |
| RAG + agente + router + evaluación + informe | 2027-04-30 | pendiente |
