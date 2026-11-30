# Test diagnóstico: Software embebido

_Realizado: 2026-10-30 · Formato: 12 preguntas en 3 rondas (fundamentos → intermedio → avanzado), con la opción "No lo sé"._

## Preguntas

**Ronda 1 · Fundamentos**
1. ¿Por qué se declara `volatile` una variable global que modifica una ISR y lee el bucle principal?
   a) Para que el compilador no la cachee en un registro y la relea de memoria en cada acceso · b) Para que el acceso sea atómico · c) Para ubicarla en RAM
2. ¿Qué instrucción pone a 1 el bit 5 de `REG` sin tocar los demás? a) `REG = (1U << 5);` · b) `REG |= (1U << 5);` · c) `REG &= ~(1U << 5);`
3. ¿Qué afirmación sobre I2C y SPI es correcta? a) SPI es half-duplex y necesita pull-ups · b) I2C es full-duplex con chip select · c) I2C usa 2 líneas open-drain con pull-ups y direccionamiento; SPI es full-duplex y usa un chip select por esclavo
4. Al arrancar un MCU, ¿qué ocurre con la global `int x = 5;`? a) Está en flash y es de solo lectura · b) Su valor inicial está en flash (.data) y el código de arranque lo copia a RAM antes de `main()` · c) Está en .bss a 0 y luego vale 5

**Ronda 2 · Intermedio**
5. ¿Qué es una buena práctica en una ISR? a) Procesarlo todo dentro · b) Tomar un mutex · c) ISR corta: limpiar el flag, guardar el dato en un buffer y avisar a una tarea
6. ¿Qué es la inversión de prioridad? a) Orden inverso tras el overflow del tick · b) Una tarea baja retiene un recurso que necesita una alta, y una media le quita la CPU a la baja; se mitiga con herencia de prioridad · c) Round-robin entre tareas de igual prioridad
7. ¿Mutex o semáforo binario? a) Son lo mismo · b) El mutex tiene propietario y herencia de prioridad; el semáforo sirve para señalizar (ISR→tarea) · c) Solo cambia que el semáforo puede usarse en una ISR
8. Timer de STM32 a 72 MHz (PSC y ARR se cargan con N−1). Se quiere un contador a 1 MHz y una PWM de 1 kHz. a) PSC=71, ARR=999 · b) PSC=72, ARR=1000 · c) PSC=71, ARR=99

**Ronda 3 · Avanzado**
9. Una ISR actualiza una estructura de dos campos y una tarea la lee. ¿Cómo se garantiza una lectura consistente? a) Con `volatile` basta · b) Sección crítica, doble buffer o contador de secuencia · c) Con `static`
10. Cortex-M7 con D-cache: el DMA escribe en un buffer y la CPU lee datos viejos. a) Falta `volatile` · b) Prioridad DMA baja · c) Coherencia de caché: invalidar la D-cache del buffer o usar una región no cacheable (MPU)
11. ¿Qué relación hay entre IEC 61508 y MISRA C? a) MISRA certifica productos · b) IEC 61508 es la norma de seguridad funcional (SIL) para sistemas E/E/PE; MISRA C son reglas de codificación que ayudan a cumplir sus requisitos de software · c) Las dos son normas de ciberseguridad IoT
12. ¿Cómo se hacen tests unitarios de un driver sin hardware? a) Solo en placa · b) Aislar la HAL detrás de una interfaz y usar mocks o fakes en el PC (Unity/CMock, GoogleTest); el HIL queda para integración · c) printf por UART

<details><summary>Respuestas correctas</summary>

1 a · 2 b · 3 c · 4 b · 5 c · 6 b · 7 b · 8 a (72 MHz/72 = 1 MHz; 1 MHz/1000 = 1 kHz) · 9 b · 10 c · 11 b · 12 b

</details>

## Mis resultados
| # | Área | Mi respuesta | Resultado |
|---|---|---|---|
| 1 | C embebido (`volatile`) | No lo sé | ✗ |
| 2 | C embebido (bits) | No lo sé | ✗ |
| 3 | Buses serie | No lo sé | ✗ |
| 4 | Memoria y arranque | b | ✔ |
| 5 | Interrupciones | c | ✔ |
| 6 | RTOS | b | ✔ |
| 7 | RTOS / sincronización | b | ✔ |
| 8 | Timers / PWM | No lo sé | ✗ |
| 9 | Concurrencia | b | ✔ |
| 10 | DMA / caché | c | ✔ |
| 11 | Seguridad funcional | No lo sé | ✗ |
| 12 | Testing | b | ✔ |

**Total: 7/12 (58 %) · 0 respuestas erróneas · 5 "No lo sé".**

## Lectura por áreas → decisión en el plan
| Área | Resultado | Decisión |
|---|---|---|
| C a nivel de bits y registros | 0/2 | **M01 a fondo**: es la base de todo lo demás |
| Periféricos (timers, buses) | 0/2 | **M05 y M06 a fondo**, con práctica en placa |
| Seguridad funcional | 0/1 | **M11 a fondo** |
| Memoria y arranque | 1/1 | M02 en modo repaso, centrado en la práctica (linker script, startup) |
| Interrupciones y concurrencia | 2/2 | M07 rápido: verificación práctica |
| RTOS | 2/2 | M09 práctico: implementar, no teoría |
| DMA y caché | 1/1 | M08 práctico |
| Testing | 1/1 | M10 aplicado al proyecto |

**Patrón:** sé razonar la arquitectura y la concurrencia como un ingeniero de software de sistemas, pero me falta el oficio de bajo nivel: escribir directamente sobre registros y periféricos. El plan prioriza la práctica bare-metal desde la primera semana.

_Repetir este diagnóstico (con preguntas nuevas equivalentes) al terminar el nivel 2 y al final de la materia._
