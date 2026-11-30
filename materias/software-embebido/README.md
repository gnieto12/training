# Materia: Software embebido

_Creada: 2026-10-30 · Slug: `software-embebido`_

## Por qué la estudio
Para tener una base general sólida de software embebido, de los registros del microcontrolador a la arquitectura de firmware, y poder aplicarla en proyectos de Ikerlan.

## Alcance
- Incluye: C para embebido, arquitectura Cortex-M y arranque, toolchain y depuración, periféricos (GPIO, timers, UART/SPI/I2C), interrupciones y concurrencia, DMA, FreeRTOS, arquitectura y testing de firmware, seguridad funcional (IEC 61508, MISRA C), bajo consumo y bootloaders, C++ embebido y una introducción a Linux embebido en Raspberry Pi.
- No incluye (por ahora): diseño de hardware y PCB, FPGA, Zephyr en profundidad ni certificación formal.

## Punto de partida y objetivo
- **Diagnóstico (2026-10-30): 7/12 (58 %), sin fallos.** Las 5 preguntas no acertadas fueron "No lo sé". Detalle en `06-autoevaluacion/00-diagnostico.md`.
- Nivel actual: **conceptual-intermedio, práctico-básico**. Domino la concurrencia, el diseño de ISR, los RTOS, la coherencia de caché con DMA y el testing con mocks. Me faltan las bases de bajo nivel: `volatile`, manipulación de bits, buses I2C/SPI y configuración de timers. Tampoco conozco la normativa de seguridad funcional.
- Nivel objetivo: escribir y depurar firmware bare-metal y sobre FreeRTOS para un Cortex-M (drivers de periféricos incluidos), con tests en el PC, análisis estático MISRA y criterios básicos de seguridad funcional.
- Dedicación: **2–3 h/semana** (≈ 2,5 h) · Total ≈ 52 h · Inicio 2026-11-02 · **Fecha objetivo: 2027-04-16** (con margen de dos semanas en Navidad).
- Lenguaje: C; C++ embebido en el nivel 3.
- Hardware: Raspberry Pi (ya la tengo) y simulación (Renode, Wokwi). Compra recomendada en `04-herramientas/README.md`: **NUCLEO-C031C6** (≈ 10 €) y **Raspberry Pi Pico 2** (≈ 5 €).

## Cómo está organizada esta carpeta
| Carpeta / archivo | Contenido |
|---|---|
| `01-plan-de-estudio.md` | Ruta en 14 módulos y 3 niveles, ajustada al diagnóstico |
| `02-apuntes/` | Teoría resumida, un archivo por módulo |
| `03-recursos.md` | Curso, libros, documentación y blogs verificados |
| `04-herramientas/` | Placas, toolchain, simuladores, testing y script de instalación |
| `05-ejercicios/` | Ejercicios por módulo; soluciones en `soluciones/` |
| `06-autoevaluacion/` | Diagnóstico, tests por módulo y exámenes |
| `07-proyecto-final/` | Nodo de monitorización de condición con FreeRTOS |
| `progreso.md` | Sesiones, dominio por módulo y repasos |
