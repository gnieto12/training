# Proyecto final: Mini-SCADA de laboratorio para una microrred

## Enunciado
Montar de extremo a extremo, con software open source, el SCADA de una **microrred industrial**: fotovoltaica + batería + cargas de una línea de fabricación + conexión a red. Así se cubren los dos sectores (energía e industria):
1. **Planta simulada** en Python: generación FV, estado de carga de la batería, consumo de la línea, interruptor de acometida.
2. **Nivel 1:**
   - **OpenPLC** controla la línea (arranque y parada, enclavamientos) y expone Modbus TCP.
   - Una **RTU/IED simulada** expone la acometida por **IEC 60870-5-104** (medidas con marca de tiempo y orden del interruptor).
   - Opcional: un **GOOSE** de disparo con libiec61850.
3. **Nivel 2:** **FUXA** con pantallas ISA-101 (visión general, área y detalle), **alarmas racionalizadas** según ISA-18.2 (documento de filosofía + tabla de racionalización) y tendencias.
4. **Nivel 3:** **historian** InfluxDB + Grafana con compresión configurada y calidad.
5. **IIoT:** publicación **Sparkplug B** de la microrred hacia un Unified Namespace. Un servicio de **optimización (ML/DRL)** propone consignas de la batería, que el SCADA aplica **solo con la aprobación del operador** (y con límites en el PLC).
6. **Seguridad:** diagrama de **zonas y conductos** IEC 62443 con niveles SL objetivo; reglas de firewall por conducto; OPC UA o MQTT con TLS; monitorización pasiva (Zeek) que detecta una escritura Modbus no autorizada simulada en el laboratorio.

## Entregables
- [ ] `docker-compose.yml` reproducible del laboratorio completo
- [ ] Lista de tags (nombre, origen, tipo, escala, calidad, alarmas, historización)
- [ ] Filosofía de alarmas + racionalización (≥ 15 alarmas) + KPIs medidos en una prueba de 1 h
- [ ] Capturas de las pantallas y justificación ISA-101
- [ ] Diagrama de zonas y conductos + reglas de firewall + resultado de la detección
- [ ] Informe de 4–6 páginas con las decisiones de diseño y lo que haría distinto en un sistema real

## Rúbrica
| Criterio | Peso | Insuficiente | Bien | Excelente |
|---|---|---|---|---|
| Integración de protocolos | 20 % | Un solo protocolo | Modbus + IEC 104 + OPC UA/MQTT | + GOOSE o Sparkplug con estado |
| HMI | 15 % | Pantallas "de colores" | Jerarquía ISA-101 | + tendencias integradas y navegación probada con un usuario |
| Alarmas | 20 % | Alarmas sin criterio | Racionalizadas con prioridades | + KPIs ISA-18.2/EEMUA dentro de objetivo |
| Historian y datos | 15 % | Sin calidad ni compresión | Compresión + calidad | + exportación a dataset ML documentada |
| Seguridad | 20 % | Red plana | Zonas y conductos + firewall | + detección del ataque simulado |
| Documentación | 10 % | Ninguna | Lista de tags e informe | Decisiones registradas y reproducible |

## Hitos
| Hito | Fecha | Estado |
|---|---|---|
| Planta + PLC + IEC 104 + FUXA básico | 2027-03-12 | pendiente |
| Alarmas, historian, Sparkplug | 2027-03-19 | pendiente |
| Seguridad + informe + demo | 2027-03-26 | pendiente |
