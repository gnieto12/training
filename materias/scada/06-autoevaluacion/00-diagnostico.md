# Test diagnóstico: SCADA

_Realizado: 2026-11-12 · 12 preguntas en 3 rondas, con la opción "No lo sé"._

## Preguntas
**Ronda 1 · Fundamentos**
1. ¿En qué nivel Purdue están SCADA y el HMI? a) 4 · b) 2 (por encima de PLC/RTU en el nivel 1 y de sensores en el 0; por debajo de MES en el 3) · c) 0
2. RTU frente a PLC: a) Son lo mismo · b) La RTU solo es analógica · c) La RTU está pensada para telemetría remota (DNP3/IEC 104, marcas de tiempo, buffer); el PLC, para control local con ciclo de scan
3. Holding register en Modbus: a) Registro de 16 bits de lectura y escritura (FC03; FC06/16) · b) Bit de solo lectura · c) Registro de diagnóstico de 32 bits
4. Polling frente a RBE: a) RBE solo informa errores · b) En polling el campo empuja · c) En polling el maestro pregunta; en RBE el campo envía los cambios que superan una banda muerta

**Ronda 2 · Intermedio**
5. OPC UA frente a OPC Classic: a) Solo para historian · b) Multiplataforma, sin DCOM, modelo de información, seguridad integrada y PubSub · c) Un bus de campo
6. Ciclo de scan de un PLC: a) Leer entradas → ejecutar el programa → escribir salidas, de forma cíclica · b) El refresco del HMI · c) El descubrimiento de red
7. Gestión de alarmas (ISA-18.2/EEMUA 191): a) Cuantas más, mejor · b) Cada alarma exige una acción del operador; tasas manejables; sin inundaciones, chattering ni alarmas obsoletas · c) Sustituyen al SIS
8. Historian: a) La BD de configuración · b) Una caché del HMI · c) BD de series temporales con compresión (banda muerta, swinging door), marca de tiempo y calidad

**Ronda 3 · Avanzado**
9. Zonas y conductos (IEC 62443): a) Segmentación por requisitos de seguridad (SL objetivo) con comunicaciones controladas · b) Niveles SIL · c) Un protocolo cifrado
10. Marca de tiempo en origen (SOE) en DNP3/IEC 104: a) Comprimir · b) Reconstruir el orden real de los eventos con precisión de ms · c) Autenticar
11. GOOSE (IEC 61850): a) Informes cliente-servidor · b) Ficheros de configuración · c) Mensajes multicast de capa 2, de alta prioridad y con retransmisión, entre IEDs
12. ¿Por qué no se parchea OT como IT? a) En OT la disponibilidad y la seguridad física van primero; los cambios necesitan validación y paradas; hay sistemas heredados; se compensa con segmentación y monitorización · b) No tienen vulnerabilidades · c) Lo prohíbe la licencia

<details><summary>Respuestas correctas</summary>

1 b · 2 c · 3 a · 4 c · 5 b · 6 a · 7 b · 8 c · 9 a · 10 b · 11 c · 12 a

</details>

## Mis resultados
| # | Área | Mi respuesta | Resultado |
|---|---|---|---|
| 1 | Arquitectura / Purdue | b | ✔ |
| 2 | RTU frente a PLC | c | ✔ |
| 3 | Modbus | No lo sé | ✗ |
| 4 | Comunicaciones (polling/RBE) | c | ✔ |
| 5 | OPC UA | No lo sé | ✗ |
| 6 | PLC | No lo sé | ✗ |
| 7 | Alarmas | No lo sé | ✗ |
| 8 | Historian | No lo sé | ✗ |
| 9 | IEC 62443 | No lo sé | ✗ |
| 10 | Protocolos eléctricos (SOE) | No lo sé | ✗ |
| 11 | IEC 61850 | No lo sé | ✗ |
| 12 | Ciberseguridad OT | No lo sé | ✗ |

**Total: 3/12 (25 %) · 0 respuestas erróneas · 9 "No lo sé".**

## Lectura por áreas → decisión en el plan
| Área | Resultado | Decisión |
|---|---|---|
| Arquitectura y comunicaciones | 3/3 | M01 rápido, centrado en el modelo de datos (tags, calidad, tiempo) |
| Modbus | 0/1 | **M02 a fondo**, con tramas reales |
| PLC | 0/1 | **M03 a fondo**, con OpenPLC |
| OPC UA | 0/1 | **M04 a fondo**: es el puente con IIoT y ML |
| HMI, alarmas, historian | 0/2 | **M05–M07 a fondo** (núcleo del objetivo "diseñar y configurar") |
| Protocolos eléctricos | 0/2 | **M09 a fondo** (sector energía) |
| Ciberseguridad OT | 0/2 | **M11–M12 a fondo** |

**Patrón:** tengo la visión de sistemas distribuidos (de dónde salen y adónde van los datos), pero no el vocabulario ni las prácticas del mundo OT. Las bases de C y bits de embebido ayudan con Modbus, y las de offloading con IIoT y edge.

_Diagnóstico intermedio tras M08 y final al terminar._
