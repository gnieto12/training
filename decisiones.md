# Registro de decisiones: Formación continua

> Este archivo solo crece. Las entradas nuevas van al final. No se borra ni se edita nada anterior.

## 2026-10-30 · Creación del proyecto y estructura por materia
- **Decisión:** Un proyecto único `formacion/` con una carpeta por materia en `materias/`, todas generadas desde `_plantilla-materia/` mediante una skill reutilizable (`nueva-materia`).
- **Por qué:** Repetir el mismo proceso para cada materia nueva, con calidad homogénea y seguimiento centralizado en `estado.md`.
- **Alternativas descartadas:** Un proyecto independiente por materia (dispersa el seguimiento); plantilla copiada a mano (más lenta e irregular).
- **Implicaciones:** Cualquier mejora del método se aplica a `_plantilla-materia/`, a `mi-metodo/crear-materia.md` y a la skill a la vez.

## 2026-10-30 · El test diagnóstico va primero en cada materia
- **Decisión:** Toda materia nueva empieza con un test diagnóstico interactivo de 12 preguntas en 3 niveles, con la opción "No lo sé". El plan se construye después, a partir de los resultados por área.
- **Por qué:** Así el nivel de partida se mide y no depende de mi propia estimación. Además, el plan se centra en las lagunas reales.
- **Alternativas descartadas:** Preguntarme el nivel directamente (es subjetivo); generar el test al final, junto con el resto del material (llega tarde para orientar el plan).
- **Implicaciones:** Actualizados `mi-metodo/crear-materia.md`, `_plantilla-materia/06-autoevaluacion/README.md` y la skill `nueva-materia`.

## 2026-10-30 · Alta de materia: Software embebido
- **Decisión:** Plan de 14 módulos en 3 niveles (≈ 52 h, 2,5 h/semana, 2026-11-02 → 2027-04-16) centrado en C y periféricos bare-metal sobre Cortex-M, con FreeRTOS, testing, MISRA y seguridad funcional. Placas: NUCLEO-C031C6 (curso Samek) y Raspberry Pi Pico 2 (FreeRTOS y proyecto); la RPi hace de gateway.
- **Por qué:** El diagnóstico (7/12, sin errores) muestra buen dominio conceptual de concurrencia, RTOS, DMA y testing, y lagunas en C de bajo nivel, timers, buses y normativa. Se refuerza lo débil y se pasa a la práctica lo conceptual.
- **Alternativas descartadas:** Solo simulación (se pierde el oficio de depurar hardware real); Arduino o ESP32 con frameworks (esconden los registros, que es justo la laguna); Rust como segundo lenguaje (preferencia por C++).
- **Implicaciones:** Comprar las placas antes de la semana 4. Repetir el diagnóstico al final del nivel 2 y de la materia.

## 2026-10-30 · Alta de materia: LLM y SLM
- **Decisión:** 14 módulos en 3 niveles (construir → entrenar y adaptar → desplegar y aplicar), ≈ 58 h a 2,5 h/semana (2026-11-02 → 2027-04-30), en paralelo con software embebido. Empieza con PyTorch (vengo de TensorFlow) y un GPT desde cero. Fine-tuning en el clúster GPU de Ikerlan; inferencia en CPU, Ollama y Raspberry Pi. Proyecto final: asistente técnico on-device con router de offloading, que reutiliza los datos del proyecto de embebido.
- **Por qué:** El diagnóstico (5/12, sin errores) muestra buena intuición de inferencia (atención, muestreo, KV cache, RAG, destilación) y lagunas en cómo se construyen, entrenan y adaptan los modelos y en las cuentas de recursos. Los cuatro objetivos (edge, fine-tuning, RAG y agentes, entender por dentro) se cubren con un único hilo conductor.
- **Alternativas descartadas:** Empezar por aplicaciones (RAG y agentes) sin bases (dejaría las lagunas detectadas); seguir en TensorFlow (todo el ecosistema LLM es PyTorch); un solo curso externo (ninguno cubre a la vez el edge y el fine-tuning).
- **Implicaciones:** Carga total ≈ 5 h/semana. Hay que resolver el acceso al clúster antes de la semana 10. El reto del M01 mostró sobreajuste con corpus pequeños: lo retomaremos en M05 y M07.

## 2026-10-30 · Alta de materia: Deep RL
- **Decisión:** Curso avanzado y corto (11 módulos, ≈ 35 h a 1,5 h/semana, 2026-11-02 → 2027-04-30) con formato teoría → laboratorio → pregunta de investigación. Sin repasar lo básico. Migración de TensorFlow a PyTorch (CleanRL) a partir de M04, después del M01 de LLM. Proyecto: mini-paper sobre offloading con restricciones (CMDP, PPO-Lagrangiano, MAPPO, rliable, despliegue en RPi o Pico).
- **Por qué:** El diagnóstico (11/12, sin errores) muestra dominio práctico avanzado; la única laguna es la teoría del baseline. Lo que más rinde es el rigor (teórico y estadístico) y llevar las fronteras (safe RL, MARL, model-based, offline, RL para LLM, edge) a mi línea de investigación.
- **Alternativas descartadas:** Un curso generalista de DRL (repetiría lo que ya domino); empezar directamente por las fronteras (sin la base teórica de M01–M03, los papers se leen peor); seguir con TensorFlow (aislado del ecosistema actual).
- **Implicaciones:** La carga total sube a ≈ 6,5 h/semana: vigilarla en la revisión semanal. M01–M03 son NumPy y papel, y no dependen de PyTorch. Conectar mi código previo antes de M04.

## 2026-11-12 · Alta de materia: SCADA (prioritaria)
- **Decisión:** 12 módulos en 3 niveles (bases del sensor al dato → configurar un SCADA → sectores y seguridad), ≈ 40 h a 2,5 h/semana (2026-11-16 → 2027-03-26), con un laboratorio 100 % open source (Python, OpenPLC, FUXA, InfluxDB/Grafana, Mosquitto, Node-RED, Wireshark, Zeek). Proyecto: mini-SCADA de una microrred que cubre energía (IEC 104, GOOSE) e industria (PLC, Sparkplug) y aplica ISA-101, ISA-18.2 e IEC 62443.
- **Por qué:** El diagnóstico (3/12, sin errores) muestra que conozco la arquitectura pero no los protocolos, PLC, OPC UA, HMI, alarmas, historian, protocolos eléctricos ni la ciberseguridad OT. Los tres objetivos (diseñar y configurar, integrar IIoT/ML, ciberseguridad) y los dos sectores se cubren con un único laboratorio que crece módulo a módulo.
- **Alternativas descartadas:** Un SCADA comercial (Ignition Maker es solo para uso personal no comercial; WinCC y AVEVA requieren licencia); un curso solo de ciberseguridad (no cubre el diseño); servidor pymodbus 3.16 (API en transición a la v4 y poco estable → planta Modbus escrita a mano, más didáctica).
- **Implicaciones:** La carga semanal sube a ≈ 9 h: queda pendiente decidir qué materia se ralentiza (ver `estado.md`). En las pruebas, la swinging door clásica (guardar el valor bruto) **no** garantiza el error ≤ E; se adopta la variante que guarda el punto sobre la recta.

## 2026-11-30 · El proyecto pasa a ser un repositorio git (GitHub, privado)
- **Decisión:** Versionar `formacion/` en GitHub (privado, sin licencia) con un README de portada, la skill `nueva-materia` dentro del repositorio (`.claude/skills/`), scripts de validación (`validar_materias.py`) y de pruebas (`probar_soluciones.sh`), y GitHub Actions para estructura, C, LLM, DRL y SCADA.
- **Por qué:** Historial de avance por sesión, copia de seguridad, y que la skill y las pruebas viajen con el contenido. La CI evita que una materia nueva rompa la estructura o deje soluciones sin verificar.
- **Alternativas descartadas:** Repositorio aparte solo para la skill (se desincronizaría del método); GitLab (se eligió GitHub); licencia abierta (contenido personal con referencias a Ikerlan).
- **Implicaciones:** La skill incorpora lo aprendido: fijar versiones de APIs inestables, enlazar solo URLs verificadas, comprobar con código cada cifra y añadir cada materia a la CI. `.gitignore` excluye modelos, capturas de red y datos privados.
