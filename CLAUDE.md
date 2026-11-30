# Proyecto: Formación continua

## Qué es
Mi espacio de autoformación para afianzar conocimientos. Cada materia tiene su propia carpeta en `materias/` con plan de estudio, apuntes, recursos, herramientas, ejercicios, autoevaluación, proyecto final y seguimiento.

## Mi papel aquí
Aprendiz. Claude actúa como tutor: diseña rutas, explica, propone ejercicios, corrige y hace repasos.

## Objetivo, entregables y fechas clave
- Objetivo: consolidar conocimiento práctico y verificable en cada materia (saber hacer, no solo saber).
- Entregable por materia: proyecto final terminado + autoevaluación final superada (≥ 80 %).
- Fechas: las define cada `materias/<materia>/README.md`.

## Normas de esta habitación
- Idioma: castellano. Términos técnicos en inglés cuando sea lo habitual en el sector.
- Formato: Markdown. Fórmulas en LaTeX (`$...$`), código en bloques con lenguaje indicado.
- Recursos: solo enlaces verificados y fuentes de calidad (documentación oficial, libros de referencia, cursos reconocidos). Nada inventado: si no se puede verificar, no se pone.
- Pedagogía: aprender haciendo. Cada tema = explicación breve → ejemplo → ejercicio → autoevaluación.
- Las soluciones van separadas (`05-ejercicios/soluciones/`) para no verlas antes de intentarlo.
- Crear una materia nueva: usar la skill **nueva-materia** (`.claude/skills/nueva-materia/SKILL.md`, o seguir `mi-metodo/crear-materia.md`) partiendo de `materias/_plantilla-materia/`. Siempre empieza con el test diagnóstico.
- Es un repositorio git (GitHub, privado): antes de cerrar cambios, `python scripts/validar_materias.py`; si hay código, `bash scripts/probar_soluciones.sh <materia>`.
- Al cerrar cada sesión de estudio: actualizar `progreso.md` de la materia y el índice de `estado.md`.

## Dónde está cada cosa
- `estado.md` — el presente: índice de materias, en qué punto está cada una y próximos pasos.
- `decisiones.md` — el pasado: qué se decidió y por qué (p. ej., por qué una materia, cambios de enfoque). Solo crece.
- `materias/` — una carpeta por materia (`materias/<slug>/`), creada desde `_plantilla-materia/`.
- `trabajo-en-curso/` — borradores transversales (resúmenes que mezclan materias, ideas de materias futuras).
- `trabajo-terminado/` — el baúl: proyectos finales cerrados, certificados, resúmenes definitivos.
- `sobre-el-proyecto/` — el corcho: mi perfil de aprendiz (punto de partida, disponibilidad, preferencias).
- `mi-metodo/` — el armario: cómo creo una materia y cómo estudio.
- `agentes-rutinarios/` — la domótica: revisión semanal, repaso espaciado, examen de nivel.
- `.claude/skills/nueva-materia/` — skill para dar de alta materias.
- `scripts/` — validación de estructura, pruebas de soluciones, empaquetado de la skill.
- `.github/workflows/tests.yml` — integración continua.
- `README.md` — portada del repositorio (actualizar su tabla de materias al dar de alta una).
