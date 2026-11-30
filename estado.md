# Estado: Formación continua

_Última actualización: 2026-11-30_

## En qué punto estamos
Cuatro materias (≈ 9 h/semana si se mantiene todo): **SCADA (prioridad, 2027-03-26)**, **software embebido** (2027-04-16), **LLM/SLM** (2027-04-30) y **DRL** (2027-04-30). Los proyectos finales están conectados: nodo de vibración (embebido) → asistente on-device (LLM) → offloading con restricciones (DRL).

## Índice de materias
| Materia | Carpeta | Nivel inicial → objetivo | Avance | Próximo hito | Último repaso |
|---|---|---|---|---|---|
| Software embebido | `materias/software-embebido/` | conceptual-intermedio / práctico-básico (diag. 58 %) → firmware bare-metal + FreeRTOS con MISRA | 0/14 | M01 (02-nov → 15-nov) | — |
| LLM y SLM | `materias/llm-slm/` | usuario-integrador (diag. 42 %) → construir, adaptar (QLoRA/DPO) y desplegar SLM en edge, RAG y agentes | 0/14 | M01 PyTorch (02-nov → 15-nov) | — |
| Deep RL | `materias/drl/` | avanzado-práctico (diag. 92 %) → teoría y rigor experimental + safe RL/MARL aplicados al offloading (mini-paper) | 0/11 | M01 Policy gradient (02-nov → 15-nov) | — |
| **SCADA (prioridad)** | `materias/scada/` | arquitectura sí, resto nuevo (diag. 25 %) → diseñar/configurar SCADA + IIoT + ciberseguridad OT (energía e industria) | 0/12 | M01 Modelo de datos (16-nov → 22-nov) | — |

## A medias
- [ ] Crear el repositorio privado en GitHub y hacer el primer push (instrucciones en `README.md`)
- [ ] Subir la skill a claude.ai (`bash scripts/empaquetar_skill.sh`)
- [ ] Rellenar `sobre-el-proyecto/perfil.md`
- [x] Dar de alta la primera materia (software embebido)
- [ ] Comprar NUCLEO-C031C6 + Raspberry Pi Pico 2
- [ ] Crear el entorno conda `formacion-llm` (`materias/llm-slm/04-herramientas/environment-cpu.yml`)
- [ ] Averiguar el acceso al clúster GPU de Ikerlan (colas, GPU, política de datos)
- [ ] Instalar el entorno WSL (`materias/software-embebido/04-herramientas/setup-wsl.sh`)

## Pendiente de decidir
- **Carga semanal ≈ 9 h con SCADA.** ¿Qué materia se ralentiza mientras SCADA es prioritaria (hasta finales de marzo)? Propuesta: pasar DRL a 1 h/semana o pausar sus módulos de frontera (M08–M11) hasta abril.
- ¿Hay acceso en Ikerlan a O'Reilly y a las normas IEC 61508 y MISRA C:2025?

## Próximos pasos
1. Semana del 16-nov: SCADA M01 (prioridad).
2. Semana del 02-nov: M01, apuntes y ejercicios B1–B3.
2. Semana del 02-nov: LLM M01, PyTorch (B1–B3).
3. Semana del 02-nov: DRL M01, demostraciones en papel (B1–B3).
4. Pedir las placas.

## Esperando a otros
-
