# Proyecto final: Offloading edge-cloud con restricciones (mini-paper)

## Enunciado
Formular y resolver un problema de **offloading de tareas con restricciones de latencia y energía** con un estándar de rigor publicable:
1. **Entorno Gymnasium propio** (o tu entorno actual portado en M04): N dispositivos con colas de tareas, canal inalámbrico variable, servidor edge y nube. Acción: ejecutar en local, en el edge o en la nube (y, opcionalmente, la frecuencia de CPU). Coste: energía. **Restricción:** latencia p95 ≤ L_max (formulada como un CMDP).
2. **Comparar** (≥ 10 semillas por método):
   - PPO con penalización fija en la recompensa (línea base habitual)
   - **PPO-Lagrangiano** (M06)
   - **MAPPO** con un agente por dispositivo (M07)
   - Opcional: IQL entrenado con logs de una heurística (M09)
3. **Evaluación rliable** (M05): IQM con IC 95 % bootstrap, performance profiles, tasa de violación de la restricción y curva de compromiso entre energía y violaciones.
4. **Despliegue** (M11): la mejor política, destilada o cuantizada, ejecutándose en la Raspberry Pi o en la Pico 2. Se mide la latencia y la energía **de la propia decisión**, que suele ignorarse en los papers.

## Entregables
- [ ] Repositorio reproducible (configuraciones, semillas, script único de figuras)
- [ ] Mini-paper de 4 páginas, formato de workshop: introducción, formulación CMDP, métodos, resultados con rliable, discusión y limitaciones
- [ ] Figuras: curvas de aprendizaje (IQM ± IC), frente de Pareto energía/violaciones, latencia de inferencia en el dispositivo
- [ ] Apéndice con el análisis de varianza del gradiente (pregunta de M01)

## Rúbrica
| Criterio | Peso | Insuficiente | Bien | Excelente |
|---|---|---|---|---|
| Formulación | 15 % | Restricción mezclada en la recompensa sin justificar | CMDP bien planteado | Supuestos y alcance discutidos |
| Métodos | 25 % | Una sola variante | PPO-Lag + MAPPO funcionando | + offline o model-based con ablaciones |
| Rigor experimental | 25 % | < 5 semillas, solo medias | rliable con 10 semillas | + análisis de sensibilidad a hiperparámetros |
| Despliegue | 15 % | Ausente | Política en RPi/Pico con medidas | Comparación de cuantizaciones |
| Escritura | 20 % | Informe técnico | Mini-paper claro | Listo para enviar a un workshop |

## Hitos
| Hito | Fecha | Estado |
|---|---|---|
| Entorno y métodos ejecutándose con 10 semillas | 2027-04-12 | pendiente |
| Resultados rliable + despliegue | 2027-04-22 | pendiente |
| Mini-paper | 2027-04-30 | pendiente |
