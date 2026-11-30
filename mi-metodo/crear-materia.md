# Procedimiento: crear una materia nueva

1. **Test diagnóstico primero** (interactivo, en el chat): 12 preguntas tipo test que recorren toda la materia en 3 rondas de dificultad creciente (fundamentos → intermedio → avanzado). Cada pregunta incluye la opción "No lo sé" para que no haya que adivinar. Después, una ronda corta de contexto: objetivo, horas por semana, fecha y herramientas o hardware que ya uso. El resultado por áreas decide el nivel de partida y qué módulos se refuerzan, se resumen o se saltan.
2. **Slug**: nombre en minúsculas con guiones, sin tildes (`materias/aprendizaje-por-refuerzo/`).
3. **Copiar** `materias/_plantilla-materia/` → `materias/<slug>/` (sin sobrescribir nada existente).
4. **Investigar** antes de escribir: documentación oficial, libros y cursos de referencia, herramientas actuales. Verificar cada enlace. Nada inventado.
5. **Rellenar** en este orden:
   - `06-autoevaluacion/00-diagnostico.md` (preguntas, respuestas plegadas y **mis resultados por área**) → `README.md` (ficha con el nivel deducido del test) → `01-plan-de-estudio.md` (módulos por nivel, con horas) → `03-recursos.md` → `04-herramientas/README.md` (instalación y setup) → `02-apuntes/` (primer módulo completo + índice del resto) → `05-ejercicios/` (ejercicios del módulo 1 + soluciones aparte) → `06-autoevaluacion/M01-test.md` → `07-proyecto-final/README.md` → `progreso.md`.
6. **Verificar**: ejecutar las soluciones (todos los tests pasan) y los esqueletos (los tests se saltan), comprobar con código cada cifra citada, añadir la materia a `scripts/probar_soluciones.sh` y al workflow, y pasar `python scripts/validar_materias.py`.
7. **Registrar**: fila nueva en el índice de `estado.md`, en la tabla del `README.md` raíz y entrada en `decisiones.md`.
8. **Cerrar** con un resumen corto y la primera sesión propuesta.

Criterios de calidad:
- Plan realista para las horas disponibles.
- Cada módulo con objetivos verificables ("al terminar sé…").
- Ejercicios graduados (básico → aplicado → reto) y conectados con el contexto profesional del perfil.
- Recursos priorizados (imprescindible / recomendado / opcional), con idioma, coste y duración.
