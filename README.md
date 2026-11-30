# Formación continua

Programa personal de formación técnica de Gorka Nieto (Ikerlan). Cada **materia** es una carpeta con la misma estructura: test diagnóstico, plan de estudio, apuntes, recursos verificados, herramientas, ejercicios con tests, autoevaluación, proyecto final y seguimiento. Las materias nuevas se generan con la skill **`nueva-materia`** incluida en el repositorio.

> Repositorio **privado**. Todos los derechos reservados. No subir datos de Ikerlan ni de clientes, normas de pago ni capturas de red reales (ver [Normas](#normas)).

![tests](../../actions/workflows/tests.yml/badge.svg)

## Materias

| Materia | Diagnóstico inicial | Punto de partida → objetivo | h/semana | Fechas | Proyecto final |
|---|---|---|---|---|---|
| [**SCADA**](materias/scada/) (prioridad) | 3/12 (25 %) | Arquitectura sí; protocolos, PLC, OPC UA, HMI, alarmas, historian y seguridad OT nuevos → diseñar y configurar un SCADA + IIoT + IEC 62443 | 2,5 | 2026-11-16 → 2027-03-26 | Mini-SCADA de una microrred |
| [**Software embebido**](materias/software-embebido/) | 7/12 (58 %) | Conceptos de sistemas sólidos; C de bajo nivel y periféricos flojos → firmware bare-metal + FreeRTOS con MISRA | 2–3 | 2026-11-02 → 2027-04-16 | Nodo de vibración (Pico 2 + FreeRTOS) |
| [**LLM y SLM**](materias/llm-slm/) | 5/12 (42 %) | Usuario e integrador → construir (PyTorch, GPT desde cero), adaptar (QLoRA, DPO) y desplegar en edge | 2–3 | 2026-11-02 → 2027-04-30 | Asistente on-device con router de offloading |
| [**Deep RL**](materias/drl/) | 11/12 (92 %) | Avanzado práctico → rigor teórico y estadístico + safe RL, MARL y fronteras | 1–2 | 2026-11-02 → 2027-04-30 | Mini-paper: offloading con restricciones |

Los proyectos finales están conectados: el nodo de vibración (embebido) alimenta al SCADA y al asistente LLM, y el escenario de offloading (DRL) usa esa misma arquitectura edge-cloud.

## Estructura del repositorio

```
formacion/
├── README.md                  ← este archivo
├── CLAUDE.md                  ← instrucciones del proyecto para Claude
├── estado.md                  ← el presente: índice de materias, a medias, próximos pasos
├── decisiones.md              ← el pasado: decisiones y por qué (solo crece)
├── materias/
│   ├── _plantilla-materia/    ← molde de cada materia
│   ├── scada/
│   ├── software-embebido/
│   ├── llm-slm/
│   └── drl/
├── mi-metodo/                 ← cómo se crea una materia y cómo se estudia
├── agentes-rutinarios/        ← rutinas: revisión semanal, repaso espaciado, examen de nivel
├── sobre-el-proyecto/         ← perfil de aprendiz
├── trabajo-en-curso/          ← borradores transversales
├── trabajo-terminado/         ← proyectos finales cerrados, certificados
├── .claude/skills/nueva-materia/SKILL.md   ← skill para crear materias
├── scripts/                   ← validación, pruebas y empaquetado de la skill
└── .github/workflows/tests.yml
```

Cada materia:

```
materias/<slug>/
├── README.md                  ficha: por qué, alcance, nivel (según diagnóstico) → objetivo, fechas
├── 01-plan-de-estudio.md      módulos M01…Mnn en 3 niveles, mapa y calendario
├── 02-apuntes/                un archivo por módulo
├── 03-recursos.md             cursos, libros, normas y software (enlaces verificados)
├── 04-herramientas/           instalación, requirements, chuletas
├── 05-ejercicios/
│   ├── M01.md                 enunciados (básicos, aplicados, reto)
│   ├── M01/                   esqueleto con TODO + tests
│   └── soluciones/            soluciones razonadas y código completo
├── 06-autoevaluacion/         diagnóstico, test por módulo, exámenes
├── 07-proyecto-final/         enunciado, entregables, rúbrica, hitos
└── progreso.md                dominio por módulo, repaso espaciado, diario
```

## El método

1. **Diagnóstico primero.** 12 preguntas en 3 rondas (fundamentos → intermedio → avanzado) con la opción "No lo sé", más una ronda de contexto. El resultado por áreas decide qué módulos van **a fondo**, en **repaso**, en modo **práctico** o **rápido**.
2. **Ciclo de sesión** (45–60 min): recuperar (3 preguntas del tema anterior) → aprender → practicar → registrar en `progreso.md`.
3. **Dominio de un módulo:** test ≥ 80 %, reto resuelto sin mirar la solución y explicación en 3 frases (Feynman).
4. **Repaso espaciado** a los 2, 7, 21 y 60 días.
5. **Diagnósticos intermedio y final** con preguntas nuevas.

Detalle: [`mi-metodo/crear-materia.md`](mi-metodo/crear-materia.md) y [`mi-metodo/como-estudio.md`](mi-metodo/como-estudio.md).

## Crear una materia nueva (skill `nueva-materia`)

La skill está en [`.claude/skills/nueva-materia/SKILL.md`](.claude/skills/nueva-materia/SKILL.md).

- **Claude Code:** al abrir el repositorio, la skill se carga sola desde `.claude/skills/`. Basta con pedir *"nueva materia: Kubernetes"*.
- **Claude (Cowork / claude.ai):** empaquétala y súbela como skill personal desde la sección de skills de los ajustes:
  ```bash
  bash scripts/empaquetar_skill.sh      # → dist/nueva-materia.zip
  ```
  Después, con la carpeta `1-proyectos` conectada, pide *"nueva materia: …"*.

Si cambias el método, actualiza a la vez la plantilla, `mi-metodo/crear-materia.md` y la skill, y regístralo en `decisiones.md`.

## Ejecutar ejercicios y tests

Cada materia indica su entorno en `04-herramientas/`. Resumen:

| Materia | Entorno | Ejercicios del M01 |
|---|---|---|
| SCADA | `pip install -r materias/scada/04-herramientas/requirements.txt` | `cd materias/scada/05-ejercicios/M01 && pytest -q`; laboratorio: `python lab_modbus.py planta` / `scada` |
| Software embebido | WSL: `bash materias/software-embebido/04-herramientas/setup-wsl.sh` | `cd materias/software-embebido/05-ejercicios/M01 && make test` |
| LLM y SLM | `conda env create -f materias/llm-slm/04-herramientas/environment-cpu.yml` | `cd materias/llm-slm/05-ejercicios/M01 && pytest -q` |
| Deep RL | NumPy + pytest (mismo entorno que LLM) | `cd materias/drl/05-ejercicios/M01 && pytest -q` |

Los tests del **esqueleto** se saltan (`skipped`) hasta que completes cada `TODO`. Cuando todos pasan, el ejercicio está bien.

### Comprobaciones del repositorio

```bash
python scripts/validar_materias.py             # estructura y marcadores de todas las materias
bash scripts/probar_soluciones.sh [materia]    # soluciones + esqueletos (Linux/WSL)
```

GitHub Actions ejecuta ambas en cada push ([`tests.yml`](.github/workflows/tests.yml)): estructura, C (gcc `-Werror`), LLM (PyTorch CPU), DRL (NumPy) y SCADA (incluida la autoprueba del laboratorio Modbus).

## Flujo de trabajo con git

- Un commit por sesión de estudio: `scada M01: ejercicios B1-B3 + progreso`.
- Los ejercicios se resuelven **sobre el esqueleto** (`05-ejercicios/M0x/`), nunca sobre `soluciones/`.
- `estado.md` y `progreso.md` se actualizan al final de cada sesión; `decisiones.md` solo crece.
- Antes de hacer push: `python scripts/validar_materias.py`.

## Normas

- **Confidencialidad:** nada de datos, código, documentos ni capturas de red de Ikerlan o de clientes. Para eso existen `datos-privados/` y la extensión `.pcap`, que están en `.gitignore`.
- **Normas de pago** (IEC, ISA, MISRA, EEMUA): se citan, no se suben.
- **Modelos y checkpoints** (`*.pt`, `*.gguf`, `*.safetensors`): no se versionan.
- **Laboratorios de seguridad** (SCADA M11–M12): solo contra el laboratorio propio, en localhost o en una red aislada.
