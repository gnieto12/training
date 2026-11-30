# Recursos: SCADA

_Enlaces verificados el 2026-11-12._ Prioridad: ⭐ imprescindible · ◆ recomendado · ○ opcional

## Formación gratuita
| Prioridad | Recurso | Para qué | Módulos |
|---|---|---|---|
| ⭐ | [CISA: ICS Virtual Learning Portal](https://www.cisa.gov/resources-tools/training/ics-virtual-learning-portal) · [oferta formativa ICS de CISA](https://www.cisa.gov/ics-training-available-through-cisa) | Cursos online gratuitos de ciberseguridad industrial (desde la introducción hasta niveles intermedios) | M01, M11, M12 |
| ◆ | [Inductive University (Ignition)](https://inductiveuniversity.com) | Vídeos gratuitos de un SCADA comercial moderno: tags, Perspective, alarmas, historian | M05–M07 (contraste) |

## Especificaciones y normas
| Prioridad | Recurso | Módulos |
|---|---|---|
| ⭐ | [Modbus: especificaciones (Modbus Organization)](https://modbus.org/modbus-specifications), Application Protocol V1.1b3 y Messaging on TCP/IP | M02 |
| ⭐ | [OPC UA Online Reference](https://reference.opcfoundation.org/) · [Parte 1: Overview and Concepts](https://reference.opcfoundation.org/specs/OPC-10000-1/2.1.1) | M04 |
| ⭐ | [ISA/IEC 62443: Quick Start Guide (ISAGCA)](https://gca.isa.org/hubfs/ISAGCA%20Quick%20Start%20Guide%20FINAL.pdf) · [contexto IEC (SyC SE)](https://syc-se.iec.ch/deliveries/cybersecurity-guidelines/security-standards-and-best-practices/iec-62443/) · [62443-3-3 explicado (Cisco)](https://cisco.com/c/en/us/products/collateral/security/isaiec-62443-3-3-wp.html) | M11 |
| ⭐ | [Implementar la gestión de alarmas según ANSI/ISA-18.2 (Control Engineering, Yokogawa)](https://yokogawa.com/library/resources/media-publications/implementing-alarm-management-per-the-ansi-isa-182-standard-control-engineering) | M06 |
| ◆ | [Especificación Sparkplug (Eclipse Tahu)](https://www.eclipse.org/tahu/spec/sparkplug_spec.pdf) · [novedades de Sparkplug 3.0 (HiveMQ)](https://www.hivemq.com/blog/whats-new-eclipse-sparkplug-30-specification-iiot-industry-40) | M10 |
| ○ | ISA-101 (HMI) y EEMUA 191 (alarmas): normas de pago. Preguntar en Ikerlan si hay acceso | M05, M06 |

## Libros
| Prioridad | Título | Módulos |
|---|---|---|
| ◆ | [Industrial Network Security, 2ª ed. — Knapp & Langill (Elsevier)](https://shop.elsevier.com/books/industrial-network-security/knapp/978-0-12-420114-9) ([en O'Reilly](https://www.oreilly.com/library/view/-/9780124201149/)) | M01, M02, M09, M11 |

## Software del laboratorio (open source)
| Herramienta | Para qué | Módulos |
|---|---|---|
| [pymodbus](https://pymodbus.readthedocs.io/) | Cliente y servidor Modbus en Python | M01, M02 |
| [OpenPLC Runtime](https://openplcproject.github.io/runtime) ([repositorio](https://github.com/Autonomy-Logic/openplc-runtime)) | PLC software IEC 61131-3 (también en Raspberry Pi) | M03 |
| [opcua-asyncio (asyncua)](https://opcua-asyncio.readthedocs.io/en/latest/) | Servidor y cliente OPC UA en Python | M04 |
| [FUXA](https://www.Github.com/frangoteam/FUXA) ([wiki](https://www.github.com/frangoteam/FUXA/wiki)) | SCADA/HMI web open source (Modbus, OPC UA, MQTT…) | M05, M06, proyecto |
| [c104](https://pypi.org/project/c104) | IEC 60870-5-104 en Python | M09 |
| [libiec61850](https://github.com/mz-automation/libiec61850) | MMS, GOOSE y SV de IEC 61850 | M09 |
| [Node-RED + Sparkplug B (guía FlowFuse)](https://flowfuse.com/blog/2024/08/using-mqtt-sparkplugb-with-node-red/) | Integración IIoT | M10 |
| [Ignition Maker Edition](https://docs.inductiveautomation.com/docs/8.3/other-editions/ignition-maker-edition) | SCADA comercial gratis para uso **personal y no comercial**. En Ikerlan, revisar las condiciones o usar la versión de prueba | Opcional |
