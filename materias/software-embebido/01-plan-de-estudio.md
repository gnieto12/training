# Plan de estudio: Software embebido

_Horas totales estimadas: ≈ 52 h (46 h de módulos + 6 h de proyecto) · Dedicación: ≈ 2,5 h/semana · Duración: ≈ 21 semanas + 2 de margen · 2026-11-02 → 2027-04-16_

Ajustado al diagnóstico del 2026-10-30. **A fondo** = laguna detectada; **práctico** = ya domino el concepto y solo hay que implementarlo.

## Mapa de la materia
```mermaid
flowchart LR
  C[M01 C embebido] --> ARQ[M02 Cortex-M y arranque] --> TOOL[M03 Toolchain y depuración] --> GPIO[M04 GPIO bare-metal]
  GPIO --> TIM[M05 Timers/PWM] & BUS[M06 UART/SPI/I2C] & IRQ[M07 Interrupciones]
  IRQ --> DMA[M08 DMA] --> RTOS[M09 FreeRTOS]
  BUS --> RTOS
  RTOS --> ARQF[M10 Arquitectura y testing] --> SAFE[M11 Seguridad funcional y MISRA]
  RTOS --> LP[M12 Bajo consumo, watchdog, bootloader]
  ARQF --> CPP[M13 C++ embebido]
  BUS --> LNX[M14 Linux embebido en RPi]
  SAFE & LP & CPP & LNX --> PF[Proyecto final]
```

## Módulos

### Nivel 1 · Fundamentos (≈ 13 h)
| # | Módulo | Objetivos ("al terminar sé…") | Horas | Recurso principal | Modo |
|---|---|---|---|---|---|
| M01 | C para embebido | usar tipos `stdint`, `volatile`, `const`; poner a 1, a 0, conmutar y leer bits y campos de bits; acceder a registros mapeados en memoria; evitar los errores típicos (promoción entera, `1<<31`, RMW) | 4 | Curso Samek (lecciones de C y operadores de bits) + `02-apuntes/M01` | **A fondo** |
| M02 | Arquitectura Cortex-M, memoria y arranque | explicar el mapa de memoria, la tabla de vectores, el reset handler, .data/.bss/.text y leer un linker script | 3 | Samek (startup, vector table) + Yiu | Repaso práctico |
| M03 | Toolchain y depuración | compilar con `arm-none-eabi-gcc`, entender el .map, flashear y depurar con SWD/GDB y simular en Renode o Wokwi | 3 | Arm GNU Toolchain + Samek (build process) | Práctico |
| M04 | GPIO bare-metal | configurar reloj y pines (MODER, ODR, BSRR, IDR) sin HAL; blinky y botón con antirrebote | 3 | Reference manual de la placa + Samek | Práctico |

### Nivel 2 · Periféricos y concurrencia (≈ 16 h)
| # | Módulo | Objetivos | Horas | Recurso principal | Modo |
|---|---|---|---|---|---|
| M05 | Timers y PWM | calcular PSC/ARR, generar bases de tiempo, PWM y medir pulsos (input capture) | 3 | Reference manual + Making Embedded Systems | **A fondo** |
| M06 | Comunicaciones serie: UART, SPI, I2C | explicar las señales y tramas de cada bus, escribir drivers de UART con buffer circular y leer un sensor I2C y otro SPI; interpretar una captura de analizador lógico | 5 | Making Embedded Systems + datasheet del sensor | **A fondo** |
| M07 | Interrupciones, NVIC y concurrencia | configurar prioridades NVIC, escribir ISR mínimas y proteger datos compartidos | 2 | Samek (interrupciones, race conditions) | Rápido |
| M08 | DMA | configurar transferencias periférico↔memoria, doble buffer, y conocer los temas de coherencia | 2 | Interrupt (Memfault) + reference manual | Práctico |
| M09 | FreeRTOS | crear tareas, colas, semáforos, mutex y timers software; dimensionar stacks y detectar overflow | 4 | FreeRTOS Kernel Book | Práctico |

### Nivel 3 · Avanzado / aplicado (≈ 17 h)
| # | Módulo | Objetivos | Horas | Recurso principal | Modo |
|---|---|---|---|---|---|
| M10 | Arquitectura de firmware y testing | separar capas (HAL/driver/aplicación), usar máquinas de estado, tests unitarios con Unity/CMock en el PC, CI básica | 4 | Grenning (TDD for Embedded C) + Samek (state machines) | Aplicado |
| M11 | Seguridad funcional y MISRA C | explicar IEC 61508 (ciclo de vida, SIL), técnicas de software recomendadas y MISRA C:2025, y pasar análisis estático | 3 | Resúmenes de IEC 61508 y MISRA C:2025 + cppcheck | **A fondo** |
| M12 | Bajo consumo, watchdog y bootloader | usar modos sleep/stop, IWDG/WWDG, y diseñar un bootloader con actualización segura (A/B) | 3 | Interrupt (Memfault) + Making Embedded Systems | Aplicado |
| M13 | C++ embebido | usar un subconjunto seguro (sin heap ni excepciones), RAII, `constexpr`, templates para registros | 4 | Samek (OOP en C y C++) + guías de C++ embebido | Aplicado |
| M14 | Linux embebido en Raspberry Pi | contrastar MCU y Linux; usar GPIO, I2C y SPI desde espacio de usuario; nociones de device tree; la RPi como gateway del proyecto | 3 | Documentación de Raspberry Pi | Aplicado |

### Proyecto final (≈ 6 h) · ver `07-proyecto-final/`

## Calendario orientativo (≈ 2,5 h/semana)
| Semanas | Fechas | Módulos | Hito |
|---|---|---|---|
| 1–2 | 02-nov → 15-nov | M01 | Test M01 ≥ 80 % |
| 3 | 16-nov → 22-nov | M02 | Explicar el arranque en 3 frases |
| 4 | 23-nov → 29-nov | M03 | Primer binario simulado en Renode o Wokwi |
| 5 | 30-nov → 06-dic | M04 | Blinky bare-metal (placa o simulador) |
| 6–7 | 07-dic → 20-dic | M05 | PWM funcionando |
| — | 21-dic → 06-ene | margen de Navidad | Repaso espaciado |
| 8–9 | 07-ene → 20-ene | M06 (1/2) | UART con buffer circular |
| 10 | 21-ene → 27-ene | M06 (2/2) | Sensor I2C leído |
| 11 | 28-ene → 03-feb | M07 + M08 | Fin del nivel 2 técnico |
| 12–13 | 04-feb → 17-feb | M09 | App FreeRTOS con 3 tareas · **Diagnóstico intermedio** |
| 14–15 | 18-feb → 03-mar | M10 | Tests en el PC con Ceedling |
| 16 | 04-mar → 10-mar | M11 | Informe cppcheck + MISRA |
| 17 | 11-mar → 17-mar | M12 | Watchdog + modo de bajo consumo |
| 18–19 | 18-mar → 31-mar | M13 + M14 | Driver en C++ · RPi como gateway |
| 20–21 | 01-abr → 16-abr | Proyecto final | **Entrega + diagnóstico final** |
