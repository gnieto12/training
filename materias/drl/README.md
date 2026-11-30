# Materia: Deep Reinforcement Learning (DRL)

_Creada: 2026-10-30 · Slug: `drl`_

## Por qué la estudio
El DRL es mi herramienta de investigación (offloading). Quiero **rigor teórico**, **rigor experimental** y estar al día en las **fronteras** que afectan a mi línea: restricciones de latencia y energía, multiagente, model-based, offline/sim2real, despliegue en edge y RL para LLM.

## Alcance
- Incluye: teoría del gradiente de la política y de actor-crítico, value-based moderno, ingeniería y evaluación estadística, safe/constrained RL, MARL, model-based, offline RL y sim2real, RL para LLM (RLHF, DPO, GRPO), despliegue de políticas en edge o MCU.
- No incluye: introducción a RL (ya la domino), robótica específica ni teoría de juegos avanzada.

## Punto de partida y objetivo
- **Diagnóstico (2026-10-30): 11/12 (92 %), sin fallos.** Solo hubo un "No lo sé": por qué el baseline reduce la varianza sin sesgar (P6). Detalle en `06-autoevaluacion/00-diagnostico.md`.
- Nivel actual: **avanzado-práctico**. Domino Bellman, TD/MC, off-policy, DQN y sus variantes, PPO, SAC, GAE, offline RL y CTDE. Me falta la teoría fina del gradiente de la política.
- Stack actual: implementaciones propias en **TensorFlow**. Paso a **PyTorch** (sinergia con el M01 de LLM) usando CleanRL y Gymnasium.
- Nivel objetivo: derivar y justificar los algoritmos que uso, experimentar con rigor estadístico y aplicar safe RL, MARL y model-based a mi problema de offloading, con un resultado publicable de tamaño workshop.
- Dedicación: **1–2 h/semana** (≈ 1,5 h; tercera materia, unas 6,5 h semanales en total) · ≈ 35 h · Inicio 2026-11-02 · **Fecha objetivo: 2027-04-30**.

## Cómo está organizada esta carpeta
| Carpeta / archivo | Contenido |
|---|---|
| `01-plan-de-estudio.md` | 11 módulos avanzados en 3 niveles |
| `02-apuntes/` | Teoría con derivaciones, un archivo por módulo |
| `03-recursos.md` | Libros, cursos, papers y bibliotecas verificados |
| `04-herramientas/` | Entorno PyTorch + Gymnasium + CleanRL + rliable |
| `05-ejercicios/` | Laboratorios numéricos con tests; soluciones aparte |
| `06-autoevaluacion/` | Diagnóstico, tests por módulo y exámenes |
| `07-proyecto-final/` | Offloading con restricciones: mini-paper |
| `progreso.md` | Sesiones, dominio por módulo y repasos |
