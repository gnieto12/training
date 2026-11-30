# Plan de estudio: SCADA

_≈ 40 h (35 h de módulos + 5 h de proyecto) · 2,5 h/semana (prioridad) · 2026-11-16 → 2027-03-26_

## Mapa
```mermaid
flowchart LR
  ARQ[M01 Arquitectura y modelo de datos] --> MB[M02 Modbus] --> PLC[M03 PLC e IEC 61131-3] --> UA[M04 OPC UA]
  UA --> HMI[M05 HMI ISA-101] --> AL[M06 Alarmas ISA-18.2] --> HIS[M07 Historian] --> RED[M08 Redundancia]
  RED --> ELE[M09 IEC 104, DNP3, IEC 61850]
  UA --> IIOT[M10 IIoT: MQTT, Sparkplug, UNS]
  ELE & IIOT --> SEC[M11 Ciberseguridad OT: IEC 62443] --> LAB[M12 Seguridad práctica]
  LAB --> PF[Proyecto: mini-SCADA de microrred]
```

## Módulos

### Nivel 1 · Bases: del sensor al dato (≈ 12,5 h)
| # | Módulo | Objetivos ("al terminar sé…") | Horas | Recurso principal | Modo |
|---|---|---|---|---|---|
| M01 | Arquitectura y modelo de datos | situar cada componente en Purdue; definir un tag completo (dirección, tipo, escalado, unidades, calidad, marca de tiempo, alarmas, historización); escalado 4-20 mA y calidad; banda muerta | 2,5 | `02-apuntes/M01` + lab Modbus | Rápido + práctico |
| M02 | Modbus RTU/TCP | explicar las 4 tablas, códigos de función y excepciones, direccionamiento (desfase de uno), orden de palabras; leer tramas en Wireshark | 3 | Especificación Modbus + pymodbus | **A fondo** |
| M03 | PLC e IEC 61131-3 | explicar el ciclo de scan; programar en LD y ST (temporizadores, enclavamientos, máquina de estados) en OpenPLC; mapear E/S a Modbus | 4 | OpenPLC | **A fondo** |
| M04 | OPC UA | explicar el espacio de direcciones (nodos, referencias, tipos), browse, lectura y escritura, suscripciones (monitored items, sampling/publishing), seguridad (políticas, certificados), PubSub y companion specs | 3 | OPC UA Online Reference + asyncua | **A fondo** |

### Nivel 2 · Configurar un SCADA (≈ 10,5 h)
| # | Módulo | Objetivos | Horas | Recurso principal | Modo |
|---|---|---|---|---|---|
| M05 | HMI de alto rendimiento | aplicar ISA-101: jerarquía de pantallas (niveles 1–4), grises y color solo para anomalías, tendencias integradas, navegación; diseñar pantallas en FUXA | 3 | ISA-101 (resúmenes) + FUXA | **A fondo** |
| M06 | Gestión de alarmas | aplicar el ciclo de vida ISA-18.2 (filosofía, racionalización, prioridades), configurar banda muerta, retardos y supresión; KPIs (tasa, inundaciones, chattering) | 3 | ISA-18.2 (Control Engineering/Yokogawa) | **A fondo** |
| M07 | Historian y datos | modelar series temporales; aplicar compresión (banda muerta, swinging door), calidad y marcas de tiempo; usar InfluxDB/Grafana; exportar a ML | 3 | InfluxDB + `tags.py` del M01 | **A fondo** |
| M08 | Redundancia y disponibilidad | servidores en hot standby, redes redundantes, store & forward, sincronización horaria (NTP/PTP) | 1,5 | Apuntes | Conceptual |

### Nivel 3 · Sectores y seguridad (≈ 12 h)
| # | Módulo | Objetivos | Horas | Recurso principal | Modo |
|---|---|---|---|---|---|
| M09 | SCADA eléctrico | IEC 60870-5-104 (ASDU, IOA, tipos con marca de tiempo, interrogación general) y DNP3 (clases de eventos, SOE); IEC 61850 (modelo lógico, MMS, GOOSE, SV, SCL); simular con c104 y libiec61850 | 4 | c104 + libiec61850 | **A fondo** |
| M10 | Industria e IIoT | MQTT y Sparkplug B (birth/death, estado), Unified Namespace, gateways edge, Node-RED; puente seguro SCADA ↔ ML/DRL con consignas supervisadas | 3 | Especificación Sparkplug + Node-RED | Aplicado |
| M11 | Ciberseguridad OT | diferencias IT/OT; IEC 62443 (zonas, conductos, SL, roles, 3-3 y 4-2); DMZ industrial; casos reales; gestión de parches | 3 | ISAGCA Quick Start + CISA ICS | **A fondo** |
| M12 | Seguridad en la práctica | demostrar en un laboratorio aislado por qué Modbus sin autenticación es peligroso; OPC UA con firma y cifrado; reglas de firewall por conducto; monitorización pasiva (Zeek/Suricata) | 2 | CISA ICS VLP + laboratorio | Práctico |

### Proyecto final (≈ 5 h) · ver `07-proyecto-final/`

## Calendario (≈ 2,5 h/semana)
| Semanas | Fechas | Módulo | Hito |
|---|---|---|---|
| 1 | 16-nov → 22-nov | M01 | Tags + lab Modbus funcionando |
| 2 | 23-nov → 29-nov | M02 | Tramas Modbus leídas en Wireshark |
| 3–4 | 30-nov → 13-dic | M03 | Control de depósito en OpenPLC |
| 5 | 14-dic → 20-dic | M04 | Servidor y cliente OPC UA con suscripción |
| — | 21-dic → 06-ene | margen de Navidad | Repaso espaciado |
| 6 | 07-ene → 13-ene | M05 | Pantallas FUXA según ISA-101 |
| 7 | 14-ene → 20-ene | M06 | Racionalización de alarmas |
| 8 | 21-ene → 27-ene | M07 | Historian con InfluxDB/Grafana |
| 9 | 28-ene → 03-feb | M08 + inicio de M09 | **Diagnóstico intermedio** |
| 10 | 04-feb → 10-feb | M09 | IEC 104 + GOOSE simulados |
| 11 | 11-feb → 17-feb | M10 | Sparkplug B + puente a ML |
| 12 | 18-feb → 24-feb | M11 | Diagrama de zonas y conductos |
| 13 | 25-feb → 03-mar | M12 | Laboratorio de seguridad |
| 14–16 | 04-mar → 26-mar | Proyecto | **Demo + diagnóstico final** |
