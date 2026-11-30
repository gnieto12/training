# M01 · Arquitectura SCADA y modelo de datos

## 1. Idea clave
Un SCADA no "controla": **supervisa**. El control rápido lo hacen los PLC, RTU e IED. El SCADA recoge datos, los presenta, avisa (alarmas), los guarda (historian) y permite al operador enviar órdenes y consignas. Su unidad básica es el **tag**: una variable con nombre, origen, tipo, escala, **calidad** y **marca de tiempo**. Si los tags están mal definidos, todo lo demás (pantallas, alarmas, ML) hereda el error.

## 2. Conceptos

### 2.1 Componentes y modelo Purdue (ya lo sabías: P1, P2)
| Nivel | Qué hay | Ejemplos |
|---|---|---|
| 0 | Proceso: sensores y actuadores | Transmisor de nivel, válvula, interruptor |
| 1 | Control básico | **PLC** (máquina, ciclo rápido), **RTU** (telemetría remota), **IED** (relé de protección en subestaciones) |
| 2 | Supervisión de área | **Servidor SCADA**, **HMI**, estaciones de ingeniería |
| 3 | Operaciones del sitio | **Historian**, MES, servidores de dominio OT |
| 3,5 | **DMZ industrial** | Réplica del historian, servidores de salto, parches |
| 4–5 | Empresa | ERP, IT corporativa, nube |

Comunicación: PLC/RTU ↔ SCADA con protocolos industriales (Modbus, OPC UA, IEC 104, DNP3, IEC 61850…); SCADA ↔ niveles superiores con OPC UA, MQTT, SQL o APIs. En la arquitectura IIoT moderna, MQTT/Sparkplug y el *Unified Namespace* "aplanan" la pirámide (M10).

### 2.2 Anatomía de un tag
| Atributo | Ejemplo `LT-101` (nivel del depósito) | Por qué importa |
|---|---|---|
| Nombre / ruta | `Planta1/Deposito/LT101/Nivel` | Convención (ISA-5.1: L = nivel, T = transmisor) |
| Origen / dirección | Modbus TCP, unidad 1, HR 40001-40002 | Dónde se lee |
| Tipo de dato | float32, orden de palabras CDAB | Si el orden está mal, sale basura |
| Escalado | raw 0..27648 → 0..100 % | Unidades de ingeniería (EU) |
| Unidades / rango | %, 0–100 | Pantallas y validación |
| **Calidad** | GOOD / UNCERTAIN / BAD | Un valor sin calidad no es fiable |
| **Marca de tiempo** | En origen (campo) o en el servidor | Orden de eventos, correlación |
| Banda muerta / RBE | 0,5 % | Ancho de banda y carga del historian |
| Alarmas | HI 85 %, HIHI 95 %, histéresis 5 %, retardo 1 s | Ver M06 |
| Historización | Swinging door, E = 0,2 % | Ver M07 |

### 2.3 Escalado y lazo 4-20 mA
La señal analógica industrial típica es **4-20 mA**. Con el **"cero vivo"** (4 mA = 0 %), una corriente de ~0 mA indica **rotura de hilo**, no "nivel 0". La recomendación NAMUR NE 43 reserva las corrientes por debajo de ~3,6 mA y por encima de ~21 mA para señalizar fallo. La tarjeta de entrada digitaliza (p. ej. 0..27648 en los rangos nominales de algunos PLC) y el SCADA escala:

$$EU = EU_{min} + (raw - raw_{min}) \cdot \frac{EU_{max} - EU_{min}}{raw_{max} - raw_{min}}$$

Si el valor está fuera de rango, la **calidad** debe reflejarlo (BAD o UNCERTAIN). Nunca se muestra un número "bonito" que en realidad es un fallo.

### 2.4 Calidad y tiempo
- **Calidad** (terminología OPC): GOOD, UNCERTAIN (dudoso: saturado, valor sustituido, último valor conocido) y BAD (sin comunicación, fallo de sensor, no configurado). Se propaga a las pantallas (p. ej. valor en gris o con marca), a las alarmas y al historian.
- **Marca de tiempo en origen o en el servidor**: si la RTU marca el evento (SOE, en M09) se conoce **cuándo ocurrió**; si lo marca el servidor, solo **cuándo llegó**. Para ML y para analizar incidentes esta diferencia es crítica. Exige **sincronización horaria** (NTP o PTP, en M08).

### 2.5 Anticipo de Modbus (tu P3)
Modbus tiene **4 tablas**:

| Tabla | Tipo | Acceso | Referencia clásica | Lectura / escritura |
|---|---|---|---|---|
| Coils | bit | L/E | 0xxxx (00001…) | FC01 / FC05, FC15 |
| Discrete Inputs | bit | L | 1xxxx (10001…) | FC02 |
| Input Registers | 16 bits | L | 3xxxx (30001…) | FC04 |
| **Holding Registers** | 16 bits | **L/E** | 4xxxx (40001…) | FC03 / FC06, FC16 |

- **Desfase de uno**: "40001" es el **offset 0** en la trama. Es la fuente de errores número 1 al integrar.
- Un float32 ocupa **2 registros**, y cada fabricante elige el orden de palabras (**ABCD** o **CDAB**). Se ve en el laboratorio.
- **No tiene autenticación ni cifrado**: quien llega al puerto 502 puede escribir (M11, M12).

### 2.6 Banda muerta y swinging door
- **Banda muerta (RBE)**: solo se transmite o guarda un valor si cambia más de *db* respecto al último notificado. Simple y eficaz con señales con ruido.
- **Swinging door** (historians): guarda un punto solo cuando la interpolación lineal desde el último punto guardado dejaría de estar a ±E de los datos. Mantiene la forma de las rampas con muchos menos puntos. Detalle en el reto del M01 y en el M07.

## 3. Ejemplo resuelto: el laboratorio `lab_modbus.py`
Una **planta** (un depósito que se llena con caudal variable y una bomba de vaciado) actúa como mini-PLC Modbus TCP escrito a mano: así ves la cabecera MBAP y las funciones 03/05/06. Un **mini-SCADA** con pymodbus:
1. Sondea HR 0–2 cada 0,5 s (**polling**).
2. Decodifica el nivel (float32 **CDAB**) y escala el caudal (raw → m³/h) con **calidad**.
3. Aplica una **banda muerta** de 1 % al mostrar.
4. Evalúa una **alarma HI** con histéresis y retardo.
5. Escribe la **coil** de la bomba (on/off entre 30 y 80 %). En la vida real esa lógica la haría el PLC: es el tema del M03.

## 4. Errores típicos
| Error | Síntoma | Solución |
|---|---|---|
| Desfase de uno (40001 frente a offset 0) | Lees el registro vecino | Documentar siempre la convención del equipo |
| Orden de palabras incorrecto | Valores absurdos (p. ej. 2,4e-41 en lugar de 25,0) | Probar ABCD/CDAB con un valor conocido |
| Escalar sin calidad | Con un hilo roto aparece "0 %" como si fuera real | Calidad BAD fuera de rango |
| Marca de tiempo del servidor tomada como la del evento | Secuencias de eventos imposibles | Marca en origen + sincronización horaria |
| Banda muerta demasiado grande | Se pierden transitorios | Ajustarla al ruido del sensor y al uso del dato |
| Alarma sin histéresis ni retardo | **Chattering**: cientos de activaciones | M06 (lo verás en A2) |

## 5. Conexión
- **Embebido:** los registros de 16 bits, las máscaras y el float32 en bytes son exactamente el M01 de embebido. El nodo de vibración podría ser un esclavo Modbus.
- **LLM y DRL:** la calidad y la marca de tiempo son la diferencia entre un dataset útil y uno engañoso. Un agente DRL que propone consignas tendría que entrar por el SCADA con supervisión (M10).

## 6. Para profundizar
- CISA ICS Virtual Learning Portal: curso introductorio de ICS.
- Knapp & Langill, capítulos de arquitectura y protocolos.
- Especificación Modbus Application Protocol V1.1b3 (secciones 4 y 6).
