#!/usr/bin/env python3
"""Comprueba que cada materia de `materias/` cumple la estructura del método.

Uso:  python scripts/validar_materias.py      (sale con código 1 si hay errores)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
MATERIAS = RAIZ / "materias"
PLANTILLA = "_plantilla-materia"

OBLIGATORIOS = [
    "README.md",
    "01-plan-de-estudio.md",
    "02-apuntes/00-indice.md",
    "03-recursos.md",
    "04-herramientas/README.md",
    "05-ejercicios/README.md",
    "05-ejercicios/soluciones/README.md",
    "06-autoevaluacion/README.md",
    "06-autoevaluacion/00-diagnostico.md",
    "06-autoevaluacion/M01-test.md",
    "07-proyecto-final/README.md",
    "progreso.md",
]
MARCADORES = re.compile(r"\[NOMBRE\]|\[slug\]|\[TÍTULO\]|AAAA-MM-DD(?!_examen)")


def validar(materia: Path, estado: str) -> list[str]:
    errores = []
    slug = materia.name
    for rel in OBLIGATORIOS:
        if not (materia / rel).is_file():
            errores.append(f"{slug}: falta {rel}")
    if not list((materia / "02-apuntes").glob("M01-*.md")):
        errores.append(f"{slug}: faltan los apuntes del M01 (02-apuntes/M01-*.md)")
    if not (materia / "05-ejercicios/M01.md").is_file():
        errores.append(f"{slug}: falta 05-ejercicios/M01.md")
    diag = materia / "06-autoevaluacion/00-diagnostico.md"
    if diag.is_file() and "Mis resultados" not in diag.read_text(encoding="utf-8"):
        errores.append(f"{slug}: el diagnóstico no tiene la sección 'Mis resultados'")
    for md in materia.rglob("*.md"):
        for n, linea in enumerate(md.read_text(encoding="utf-8").splitlines(), 1):
            if MARCADORES.search(linea):
                errores.append(f"{md.relative_to(RAIZ)}:{n}: marcador sin rellenar")
    if f"materias/{slug}/" not in estado:
        errores.append(f"{slug}: no aparece en el índice de estado.md")
    return errores


def main() -> int:
    estado = (RAIZ / "estado.md").read_text(encoding="utf-8")
    materias = sorted(p for p in MATERIAS.iterdir() if p.is_dir() and p.name != PLANTILLA)
    errores = [e for m in materias for e in validar(m, estado)]
    for e in errores:
        print(f"✗ {e}")
    print(f"{len(materias)} materias revisadas · {len(errores)} errores")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
