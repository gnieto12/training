---
name: nueva-materia
description: Da de alta una materia nueva en el proyecto de formación de Gorka (repositorio `formacion`): test diagnóstico interactivo primero y, a partir de sus resultados, carpeta completa con plan, apuntes, recursos verificados, herramientas, ejercicios con tests, autoevaluación, proyecto final y progreso.
---

# Nueva materia de formación

Úsala cuando Gorka diga cosas como "nueva materia: X", "quiero aprender o afianzar X", "añade X a mi formación", "un curso de X" o "hazme un test de X".

**Principio:** el nivel se mide, no se pregunta. Toda materia empieza con un test diagnóstico interactivo, y el plan se construye a partir de sus resultados por área.

## 0. Localizar el proyecto
- La raíz del proyecto es la carpeta que contiene `estado.md`, `decisiones.md`, `materias/` y `mi-metodo/` (en su ordenador: `C:\Users\gnieto\1-proyectos\formacion`; en Cowork con el ordenador vinculado: `$HOME/mnt/1-proyectos/formacion`; si no está conectada, pedir acceso a `~/1-proyectos`).
- Leer antes de nada: `CLAUDE.md`, `estado.md`, `mi-metodo/crear-materia.md`, `mi-metodo/como-estudio.md` y `sobre-el-proyecto/perfil.md`. Si `crear-materia.md` difiere de esta skill, manda `crear-materia.md`.
- Trabajar los archivos donde están (en Cowork, con el shell del ordenador y python read-modify-write). Solo se lleva algo a otro entorno para ejecutar o verificar código que allí no se puede.
- Ejemplos de referencia ya hechos: `materias/software-embebido/`, `materias/llm-slm/`, `materias/drl/`, `materias/scada/`.

## 1. Crear la carpeta
- Slug: minúsculas, guiones, sin tildes ni ñ (`aprendizaje-por-refuerzo`).
- Si `materias/<slug>/` ya existe: no sobrescribir; preguntar si se amplía o se crea otra.
- `cp -rn materias/_plantilla-materia materias/<slug>`.

## 2. Test diagnóstico (interactivo, ANTES de investigar o planificar)
- 12 preguntas tipo test que cubran todas las áreas de la materia, en **3 rondas de 4** con AskUserQuestion: fundamentos, intermedio y avanzado. Si por el perfil se intuye un nivel alto (p. ej. su línea de investigación), subir la dificultad.
- Cada pregunta: 3 opciones plausibles (una correcta, en posición variable, nunca marcada como recomendada) y una cuarta, **"No lo sé"**. Las descripciones no deben delatar la respuesta. Cabecera con el área ("P5 OPC UA").
- No corregir ni dar pistas entre rondas. Al final: nota, número de "No lo sé" frente a errores y patrón por áreas.
- Después, **una ronda de contexto** (máx. 4 preguntas, solo lo que no se sepa ya): objetivo o para qué, sector o aplicación, horas por semana (recordando la carga actual de `estado.md`), material o plataforma y preferencias (lenguaje, stack).
- Guardar `06-autoevaluacion/00-diagnostico.md`: preguntas, respuestas en `<details>`, tabla "Mis resultados" (pregunta, área, respuesta, ✔/✗), total y tabla "Lectura por áreas → decisión en el plan" (a fondo / repaso / práctico / rápido) con el patrón detectado.
- Si la sesión es desatendida: generar el diagnóstico sin resultados, dejar el plan como borrador y pedir que se haga el test en la siguiente sesión.

## 3. Investigar
- WebSearch: documentación oficial, especificaciones y normas, libros de referencia (edición vigente), cursos reconocidos (priorizar los gratuitos), herramientas actuales y sus versiones.
- **Solo se enlazan URLs que hayan aparecido en resultados de búsqueda o que se hayan abierto.** Lo que no se pueda verificar se cita sin enlace ("web oficial del fabricante"). Nada inventado.
- Priorizar: ⭐ imprescindible · ◆ recomendado · ○ opcional, con idioma, coste y duración. Favorecer recursos que encajen con su material (placas, clúster, plataforma open source).

## 4. Rellenar (en este orden)
1. `README.md`: ficha con por qué, alcance, **nivel deducido del diagnóstico** → objetivo, dedicación, fechas y material.
2. `01-plan-de-estudio.md`: módulos M01…Mnn en 3 niveles, cada uno con objetivos verificables ("al terminar sé…"), horas, recurso principal y **modo** según el diagnóstico. Mapa Mermaid y calendario realista con fechas (margen en vacaciones; diagnóstico intermedio y final).
3. `03-recursos.md`: tablas verificadas con la fecha de verificación.
4. `04-herramientas/README.md` (+ `requirements.txt`, script de instalación o `environment.yml` si procede): hardware y software, qué comprar y precio aproximado, instalación en Windows + WSL, chuleta. **Fijar versiones** de las librerías cuya API esté cambiando.
5. `02-apuntes/`: `M01-<tema>.md` completo (idea clave, conceptos o derivación, ejemplo resuelto, errores típicos, conexión con sus otras materias y su trabajo, para profundizar) e índice con el resto como pendientes.
6. `05-ejercicios/M01.md` (3 básicos, 2 aplicados, 1 reto, con tiempos). Si la materia es técnica: código de esqueleto con `TODO` + tests en `05-ejercicios/M01/` (los tests se **saltan** con NotImplementedError; nunca fallan en el esqueleto) y solución completa en `05-ejercicios/soluciones/M01/` + `soluciones/M01-sol.md` razonada con los resultados numéricos reales.
7. `06-autoevaluacion/M01-test.md` (8 preguntas, respuestas en `<details>`).
8. `07-proyecto-final/README.md`: enunciado realista ligado a Ikerlan y, si es posible, conectado con los proyectos de las otras materias; entregables, rúbrica e hitos con fechas.
9. `progreso.md`: resultado del diagnóstico, todos los módulos en "pendiente", diario con la sesión del diagnóstico y la próxima sesión concreta.

Normas: castellano; términos técnicos en inglés si es lo habitual; LaTeX para fórmulas; código con el lenguaje indicado. Sustituir todos los marcadores `[NOMBRE]`, `[slug]` y `AAAA-MM-DD`.

## 5. Verificar (obligatorio antes de cerrar)
- **Ejecutar** las soluciones y comprobar que pasan todos los tests; comprobar que el esqueleto se importa o compila y que sus tests se saltan. Si el ordenador no tiene las dependencias, verificarlo en otro entorno.
- **Comprobar con código cada cifra** que aparezca en apuntes, soluciones o tests (resultados, valores de ejemplo, afirmaciones del tipo "≈ 100× menos varianza"). Si un resultado sorprende (sobreajuste, un algoritmo clásico que no cumple lo que promete), convertirlo en parte del ejercicio en lugar de esconderlo.
- Añadir la materia a `scripts/probar_soluciones.sh` y a la matriz de `.github/workflows/tests.yml` si tiene código.
- `python scripts/validar_materias.py` debe terminar con 0 errores.

## 6. Registrar y cerrar
- `estado.md`: fila nueva en el "Índice de materias", carga semanal total actualizada, "A medias" (compras, instalaciones, accesos) y "Próximos pasos". Si la carga sube mucho, anotar en "Pendiente de decidir" qué se podría ralentizar.
- `decisiones.md`: añadir al final `## AAAA-MM-DD · Alta de materia: <nombre>` (decisión, por qué basado en el diagnóstico, alternativas descartadas, implicaciones, incluidos los hallazgos de la verificación). Nunca editar entradas anteriores.
- `sobre-el-proyecto/perfil.md`: datos nuevos (horas, herramientas, preferencias).
- Tabla "Materias" del `README.md` raíz.
- Si hay un proyecto de claude.ai vinculado, actualizar su índice del programa.
- Respuesta final breve: nota y patrón del diagnóstico, número de módulos, horas y fechas, qué se ha verificado (y qué se encontró), compras o accesos necesarios y primera sesión concreta.

## Mejoras del método
Si Gorka cambia el procedimiento, actualizar a la vez `materias/_plantilla-materia/`, `mi-metodo/crear-materia.md` y esta skill (`.claude/skills/nueva-materia/SKILL.md`), y registrarlo en `decisiones.md`.
