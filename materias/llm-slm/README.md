# Materia: LLM y SLM (modelos de lenguaje grandes y pequeños)

_Creada: 2026-10-30 · Slug: `llm-slm`_

## Por qué la estudio
Para entender los modelos de lenguaje por dentro y saber aplicarlos de principio a fin: adaptarlos a un dominio, construir aplicaciones con RAG y agentes, y desplegar SLM en dispositivos edge. Esto último conecta con mi trabajo de offloading y con la materia de software embebido.

## Alcance
- Incluye: PyTorch, tokenización, arquitectura transformer, GPT pequeño desde cero, preentrenamiento y leyes de escalado, ecosistema Hugging Face, fine-tuning (SFT, LoRA/QLoRA), alineamiento (RLHF, DPO), destilación, inferencia eficiente, cuantización y despliegue edge (GGUF, llama.cpp, Ollama, RPi), RAG, agentes y tool use, evaluación y seguridad.
- No incluye (por ahora): modelos multimodales, entrenamiento distribuido a gran escala ni MLOps de producción.

## Punto de partida y objetivo
- **Diagnóstico (2026-10-30): 5/12 (42 %), sin fallos.** Las 7 preguntas no acertadas fueron "No lo sé". Detalle en `06-autoevaluacion/00-diagnostico.md`.
- Nivel actual: **usuario/integrador con buena intuición de inferencia**. Domino el escalado de la atención, el muestreo, la KV cache, RAG y la destilación. Me faltan las bases de cómo se construyen, entrenan y adaptan los modelos: tokenización, máscara causal, LoRA, alineamiento y leyes de escalado. Tampoco sé hacer las cuentas de memoria y velocidad (cuantización, speculative decoding).
- Stack: Python y TensorFlow; **quiero aprender PyTorch** (M01).
- Nivel objetivo: implementar un GPT pequeño en PyTorch; adaptar un SLM a un dominio con QLoRA y DPO en el clúster; cuantizarlo y servirlo en edge; montar RAG y agentes, y evaluarlo todo con métricas.
- Dedicación: **2–3 h/semana** (≈ 2,5 h; en paralelo con software embebido, unas 5 h semanales en total) · Total ≈ 58 h · Inicio 2026-11-02 · **Fecha objetivo: 2027-04-30**.
- Cómputo: CPU + Ollama en local; **clúster GPU de Ikerlan** para el fine-tuning.

## Cómo está organizada esta carpeta
| Carpeta / archivo | Contenido |
|---|---|
| `01-plan-de-estudio.md` | 14 módulos en 3 niveles, ajustados al diagnóstico |
| `02-apuntes/` | Teoría resumida, un archivo por módulo |
| `03-recursos.md` | Cursos, libros, papers y documentación verificados |
| `04-herramientas/` | Entornos (CPU local y clúster GPU), Ollama, llama.cpp |
| `05-ejercicios/` | Ejercicios por módulo con código y tests; soluciones aparte |
| `06-autoevaluacion/` | Diagnóstico, tests por módulo y exámenes |
| `07-proyecto-final/` | Asistente técnico on-device con offloading edge-cloud |
| `progreso.md` | Sesiones, dominio por módulo y repasos |
