# Recursos: Software embebido

_Enlaces verificados el 2026-10-30._ Prioridad: ⭐ imprescindible · ◆ recomendado · ○ opcional

## Curso principal
| Prioridad | Recurso | Tipo | Idioma | Coste | Módulos |
|---|---|---|---|---|---|
| ⭐ | [Modern Embedded Systems Programming (Miro Samek, Quantum Leaps)](https://www.state-machine.com/video-course) · [repositorio con proyectos](https://github.com/QuantumLeaps/modern-embedded-programming-course) | Curso en vídeo (YouTube), 58 lecciones: C, bits, arranque, interrupciones, condiciones de carrera, RTOS, OOP, máquinas de estado, testing | EN | Gratis | M01–M04, M07, M09, M10, M13 |

> El curso usa la TivaC LaunchPad o la **NUCLEO-C031C6**, y cada proyecto exige su placa exacta. Por eso recomiendo comprar la NUCLEO-C031C6.

## Libros
| Prioridad | Título | Para qué | Módulos |
|---|---|---|---|
| ⭐ | [Making Embedded Systems, 2ª ed. — Elecia White (O'Reilly, 2024)](https://www.oreilly.com/library/view/-/9781098151539) · [ejemplos](https://github.com/eleciawhite/making-embedded-systems) | Visión de conjunto, periféricos, arquitectura, bajo consumo y patrones de diseño | M05, M06, M10, M12 |
| ⭐ | [Mastering the FreeRTOS Real Time Kernel (FreeRTOS Kernel Book)](https://www.github.com/FreeRTOS/FreeRTOS-Kernel-Book) | Libro oficial y gratuito de FreeRTOS | M09 |
| ◆ | [Test Driven Development for Embedded C — James Grenning](https://www.oreilly.com/library/view/test-driven-development/9781941222997) | Tests en el PC, mocks, diseño testeable | M10 |
| ○ | [The Definitive Guide to Arm Cortex-M23 and Cortex-M33 Processors — Joseph Yiu](https://www.oreilly.com/library/view/definitive-guide-to/9780128207369/B9780128207352000032.xhtml) | Referencia de arquitectura (el núcleo M33 es el de la Pico 2) | M02, M07 |

> Con la cuenta de O'Reilly (si Ikerlan te da acceso) puedes leer los tres libros de esa editorial.

## Documentación oficial
| Prioridad | Recurso | Módulos |
|---|---|---|
| ⭐ | [NUCLEO-C031C6 (ST)](https://www.st.com/en/product/nucleo-c031c6): manual de usuario, esquemáticos y, enlazado desde la página del MCU, el reference manual | M04–M08 |
| ◆ | [Raspberry Pi Pico C/C++ SDK](https://raspberrypi.com/documentation/microcontrollers/c_sdk.html) | M09, proyecto |
| ◆ | [Arm GNU Toolchain: guía de instalación](https://learn.arm.com/install-guides/gcc/arm-gnu) | M03 |
| ◆ | [Wokwi: documentación](https://docs.wokwi.com) (simulador; integración con VS Code) | M03–M06 |

## Seguridad funcional y estándares
| Prioridad | Recurso | Módulos |
|---|---|---|
| ⭐ | [IEC 61508: resumen (TÜV NORD)](https://www.tuv-nord.com/us/en/services/functional-safety/iec-61508-functional-safety/) · [IEC TR 61508-0 (visión general, IEC webstore)](https://webstore.iec.ch/publication/5514) | M11 |
| ⭐ | [MISRA C:2025: qué cambia (Qt)](https://www.qt.io/quality-assurance/blog/misra-c-2025) · [MISRA C:2025: novedades (LDRA)](https://ldra.com/ldra-blog/misra-c-2025-the-whys-and-wherefores-of-whats-new/) | M11 |
| ○ | [Lista de reglas MISRA C:2025 (MathWorks)](https://www.mathworks.com/help/bugfinder/misra-c-2025-reference.html) | M11 |

> Pregunta en Ikerlan si hay acceso interno a las normas IEC 61508 y MISRA C:2025, que son de pago.

## Blogs y referencia continua
| Prioridad | Recurso | Por qué |
|---|---|---|
| ◆ | [Interrupt (Memfault)](https://interrupt.memfault.com/) | Artículos muy prácticos: depuración, linker scripts, fallos, OTA, bajo consumo |
| ◆ | [Embedded Artistry: guía para empezar](https://embeddedartistry.com/beginners/) · [recursos](https://embeddedartistry.com/resources/) | Mapa de lecturas y plantillas |

## Herramientas de testing y análisis
| Recurso | Módulos |
|---|---|
| [ThrowTheSwitch: Unity, CMock y Ceedling](https://throwtheswitch.org/) | M10, proyecto |
| [cppcheck con complemento MISRA (doc. PlatformIO)](https://docs.platformio.org/en/stable/advanced/static-code-analysis/tools/cppcheck.html) | M11 |
