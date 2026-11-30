# La domótica

Cada archivo `.md` de esta carpeta describe una rutina que Claude ejecuta cuando se lo pides ("ejecuta la rutina de revisión semanal").

Formato de cada rutina:

```
# Rutina: [nombre]
Cuándo: [p. ej., los lunes / antes de cada entrega]
Qué lee: [archivos o carpetas]
Qué hace: [pasos]
Qué entrega: [archivo de salida y dónde lo guarda]
```

Si una rutina se repite en varios proyectos, conviértela en una skill (`.claude/skills/`) o en un subagente (`.claude/agents/`) en la raíz.

Rutinas de este proyecto:
- `revision-semanal.md` — estado general y próximos pasos.
- `repaso-espaciado.md` — qué toca repasar hoy y mini-test.
- `examen-de-nivel.md` — examen de un módulo o de la materia completa.
