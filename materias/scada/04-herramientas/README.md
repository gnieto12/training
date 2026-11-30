# Herramientas: laboratorio SCADA open source

## Python (M01–M04, M09, M10)
Reutiliza el entorno `formacion-llm` o crea uno nuevo:
```bash
pip install -r requirements.txt
```
`pymodbus` está **fijado a 3.16.2**: la API de servidor está cambiando hacia la v4. Por eso la planta del laboratorio es un servidor Modbus escrito a mano, y pymodbus solo se usa como cliente.

## Docker (M03, M05–M07, M10, M12)
Con Docker Desktop (o en WSL) se levanta todo el laboratorio en contenedores aislados:
| Servicio | Para qué | Módulo |
|---|---|---|
| OpenPLC Runtime | PLC software (editor web, Modbus esclavo) | M03 |
| FUXA | SCADA/HMI web | M05, M06 |
| InfluxDB + Grafana | Historian y tendencias | M07 |
| Mosquitto | Broker MQTT para Sparkplug | M10 |
| Node-RED | Integración y puentes | M10 |
| Zeek / Suricata | Monitorización pasiva de la red OT | M12 |

El `docker-compose.yml` del laboratorio se irá construyendo módulo a módulo en `05-ejercicios/lab/`.

## Wireshark
Imprescindible desde el M02. Trae disectores para **Modbus/TCP**, **IEC 60870-5-104**, **DNP3**, **OPC UA**, **MQTT** y **GOOSE/MMS**. Filtros útiles: `mbtcp`, `iec60870_104`, `opcua`, `mqtt`, `goose`. Para el laboratorio local, captura en la interfaz loopback.

## Normas de seguridad del laboratorio
- Todo en **localhost o en una red aislada**. Nunca se apunta a equipos o redes reales de Ikerlan ni de clientes.
- Los ejercicios de M12 (escritura Modbus no autorizada, etc.) solo se hacen contra el laboratorio propio.

## Chuleta
```bash
python lab_modbus.py planta      # mini-PLC Modbus TCP en 127.0.0.1:5020
python lab_modbus.py scada       # mini-SCADA que la sondea
```
| Función Modbus | Código | Tabla |
|---|---|---|
| Read Coils / Discrete Inputs | 01 / 02 | 0x / 1x (bits) |
| Read Holding / Input Registers | 03 / 04 | 4x / 3x (16 bits) |
| Write Single Coil / Register | 05 / 06 | 0x / 4x |
| Write Multiple Coils / Registers | 15 / 16 | 0x / 4x |
| Excepciones | código + 0x80 | 01 función, 02 dirección, 03 valor, 04 fallo del dispositivo |
