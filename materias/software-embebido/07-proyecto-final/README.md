# Proyecto final: Nodo de monitorización de condición con FreeRTOS

## Enunciado
Diseñar el firmware de un **nodo sensor de vibración y temperatura**, como los que se usan en el mantenimiento predictivo de máquinas industriales:
- **Raspberry Pi Pico 2 + FreeRTOS**: muestrea un acelerómetro (I2C o SPI) a frecuencia fija con un timer, calcula RMS y pico cada segundo y lee la temperatura.
- Envía tramas binarias con **CRC-16** por UART a una **Raspberry Pi** (gateway), que las valida, las guarda en CSV y muestra un gráfico (Python).
- Tiene **watchdog**, un modo de **bajo consumo** entre ráfagas de medida y un **estado de fallo seguro** (por ejemplo, sensor desconectado → trama de diagnóstico y LED de error).

## Qué demuestra
M01 (bits, registros) · M04–M06 (GPIO, timers, buses) · M07–M08 (ISR, DMA opcional) · M09 (tareas, colas, mutex) · M10 (capas, máquina de estados, tests) · M11 (MISRA, análisis de fallos) · M12 (watchdog, bajo consumo) · M13 (driver del sensor en C++, opcional) · M14 (gateway en la RPi).

## Entregables
- [ ] Repositorio con `firmware/` (Pico 2), `gateway/` (RPi, Python) y `docs/`
- [ ] Diagrama de arquitectura (tareas, colas, prioridades) y de la máquina de estados
- [ ] Tests unitarios en el PC (Ceedling) del protocolo de tramas, el CRC y el cálculo de RMS, con cobertura ≥ 70 % en la lógica
- [ ] Informe de cppcheck + MISRA con las desviaciones justificadas
- [ ] Mini análisis de fallos (tabla tipo FMEA: 6–10 modos de fallo, efecto, detección, reacción)
- [ ] Demo: captura del CSV + gráfico y prueba de recuperación del watchdog

## Rúbrica
| Criterio | Peso | Insuficiente | Bien | Excelente |
|---|---|---|---|---|
| Funcionalidad | 30 % | Datos incorrectos o se cuelga | Muestreo y envío estables | Además: recuperación ante fallos demostrada |
| Arquitectura y concurrencia | 20 % | Todo en un bucle o en ISR | Tareas y colas razonadas | Prioridades y stacks justificados con medidas |
| Calidad y testing | 20 % | Sin tests | Tests de la lógica en el PC | Tests + CI + mocks de la HAL |
| Robustez y seguridad funcional | 20 % | Sin watchdog ni análisis | Watchdog + MISRA sin errores graves | FMEA ligado a mecanismos implementados |
| Documentación | 10 % | Ninguna | README y diagramas | Además: decisiones registradas |

## Hitos
| Hito | Fecha | Estado |
|---|---|---|
| Diseño (diagramas, protocolo de trama) | 2027-04-03 | pendiente |
| Firmware + gateway funcionando | 2027-04-10 | pendiente |
| Tests, MISRA, FMEA y demo | 2027-04-16 | pendiente |
