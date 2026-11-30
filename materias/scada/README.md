# Materia: SCADA

_Creada: 2026-11-12 · Slug: `scada`_

## Por qué la estudio
**Prioridad alta.** Necesito saber diseñar y configurar un SCADA (tags, HMI, alarmas, historian, redundancia), integrarlo con IIoT, edge y ML (OPC UA, MQTT/Sparkplug) y protegerlo (ciberseguridad OT, IEC 62443), en dos sectores: **energía y redes eléctricas** (IEC 60870-5-104, DNP3, IEC 61850) e **industria manufacturera**.

## Alcance
- Incluye: arquitectura y modelo Purdue, modelo de datos (tags, calidad, tiempo), Modbus, PLC e IEC 61131-3, OPC UA, HMI (ISA-101), alarmas (ISA-18.2), historian, redundancia, protocolos eléctricos (IEC 104, DNP3, IEC 61850), IIoT (MQTT, Sparkplug B, UNS), ciberseguridad OT (IEC 62443).
- No incluye: un producto comercial concreto en profundidad, ni DCS de proceso continuo ni SIS (seguridad funcional, ya tocada en embebido M11).
- Plataforma: **open source y gratuita** (Python, OpenPLC, FUXA, Node-RED, Mosquitto, InfluxDB/Grafana, Wireshark). Ignition como referencia comercial opcional.

## Punto de partida y objetivo
- **Diagnóstico (2026-11-12): 3/12 (25 %), sin fallos.** Las 9 no acertadas fueron "No lo sé". Detalle en `06-autoevaluacion/00-diagnostico.md`.
- Nivel actual: **conozco la arquitectura a alto nivel** (niveles Purdue, RTU frente a PLC, polling frente a RBE), seguramente por mi trabajo en IoT y offloading. Son nuevos para mí los protocolos industriales, PLC, OPC UA, HMI, alarmas, historian, protocolos eléctricos y ciberseguridad OT.
- Nivel objetivo: montar de extremo a extremo un SCADA de laboratorio (planta → PLC → protocolos → SCADA/HMI → alarmas → historian → IIoT) con diseño defendible según ISA-101/18.2 y una arquitectura segmentada según IEC 62443.
- Dedicación: **2,5 h/semana (prioridad)** · ≈ 40 h · Inicio 2026-11-16 · **Fecha objetivo: 2027-03-26**.

## Cómo está organizada esta carpeta
| Carpeta / archivo | Contenido |
|---|---|
| `01-plan-de-estudio.md` | 12 módulos en 3 niveles |
| `02-apuntes/` | Teoría, un archivo por módulo |
| `03-recursos.md` | Especificaciones, cursos gratuitos, libros y software verificados |
| `04-herramientas/` | Laboratorio open source (Python + Docker) |
| `05-ejercicios/` | Ejercicios con tests + laboratorios en vivo |
| `06-autoevaluacion/` | Diagnóstico, tests por módulo y exámenes |
| `07-proyecto-final/` | Mini-SCADA de laboratorio para una microrred |
| `progreso.md` | Sesiones, dominio por módulo y repasos |
