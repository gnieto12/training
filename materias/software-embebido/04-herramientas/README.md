# Herramientas: Software embebido

## Hardware
| Elemento | Para qué | Coste aprox. | Estado |
|---|---|---|---|
| **NUCLEO-C031C6** (Cortex-M0+, depurador ST-LINK integrado) | Seguir el curso de Samek tal cual; módulos M01–M08 en bare-metal | ≈ 10 € | **Comprar** |
| **Raspberry Pi Pico 2** (RP2350, Cortex-M33) | FreeRTOS (M09) y proyecto final; tiene más RAM para tareas | ≈ 5 € | **Comprar** |
| Raspberry Pi (ya la tengo) | Linux embebido (M14) y gateway del proyecto final | — | ✔ |
| Sensor I2C/SPI (acelerómetro o temperatura en placa breakout) | M06 y proyecto final | 5–10 € | Comprar en el M06 |
| Analizador lógico USB barato (8 canales) | Ver tramas UART/SPI/I2C (M06) | 10–15 € | Opcional |

> Mientras llegan las placas: **Renode** y **Wokwi** permiten simular (ver más abajo).

## Software
| Herramienta | Para qué | Licencia | Dónde |
|---|---|---|---|
| VS Code (ya lo uso) | Editor; extensiones C/C++, Cortex-Debug y Wokwi | Gratis | — |
| Arm GNU Toolchain (`arm-none-eabi-gcc`) | Compilar para Cortex-M | GPL | [guía Arm](https://learn.arm.com/install-guides/gcc/arm-gnu) |
| STM32CubeIDE / STM32CubeProgrammer | IDE oficial de ST, flasheo y depuración ST-LINK | Gratis | Web de ST (desde la página de la NUCLEO-C031C6) |
| OpenOCD + `gdb-multiarch` | Depuración por SWD desde VS Code o la terminal | GPL | Paquetes de WSL/Ubuntu |
| Renode (Antmicro) | Simular placas STM32 completas, con scripting y tests | MIT | Web de Renode |
| Wokwi | Simulador web o desde VS Code (Pico, ESP32, STM32…) | Freemium | [docs.wokwi.com](https://docs.wokwi.com) |
| Pico SDK | Desarrollo C/C++ en la Pico 2 | BSD | [documentación](https://raspberrypi.com/documentation/microcontrollers/c_sdk.html) |
| gcc nativo (WSL) | Ejercicios de C y tests en el PC | GPL | `setup-wsl.sh` |
| Unity / CMock / Ceedling | Tests unitarios y mocks en el PC | MIT | [throwtheswitch.org](https://throwtheswitch.org/) |
| cppcheck (+ complemento MISRA) | Análisis estático | GPL | `setup-wsl.sh` |

## Instalación (Windows + WSL)
1. **WSL (Ubuntu)**: ejecutar `bash setup-wsl.sh` desde esta carpeta. Instala gcc, make, cmake, `arm-none-eabi-gcc`, gdb-multiarch, OpenOCD, cppcheck y Ceedling.
2. **Windows**: STM32CubeIDE (incluye drivers ST-LINK) y, si se quiere, STM32CubeProgrammer.
3. **VS Code**: extensiones *C/C++*, *Cortex-Debug*, *WSL* y *Wokwi Simulator*.
4. **USB en WSL** (para depurar desde WSL): `usbipd-win` permite pasar el ST-LINK a WSL. Alternativa más sencilla: depurar desde Windows con CubeIDE.

## Entorno de prácticas
- Ejercicios de C en el PC: `05-ejercicios/M01/` → `make test` en WSL.
- Proyectos de placa: una carpeta por ejercicio en `05-ejercicios/Mxx/`, con `Makefile` o `CMakeLists.txt`.
- Control de versiones: `git init` en `software-embebido/` (opcional, recomendado).

## Chuleta
```bash
arm-none-eabi-gcc -mcpu=cortex-m0plus -mthumb -O0 -g -c main.c   # compilar para M0+
arm-none-eabi-size firmware.elf                                     # tamaño de .text/.data/.bss
arm-none-eabi-objdump -d firmware.elf | less                        # ensamblador
arm-none-eabi-nm -S --size-sort firmware.elf                        # símbolos por tamaño
openocd -f interface/stlink.cfg -f target/stm32c0x.cfg              # servidor de depuración
gdb-multiarch firmware.elf -ex "target extended-remote :3333"       # conectar GDB
cppcheck --addon=misra --enable=all src/                            # análisis estático + MISRA
```
