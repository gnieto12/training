#!/usr/bin/env bash
# Crea dist/nueva-materia.zip para subir la skill a claude.ai / Cowork.
set -euo pipefail
RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$RAIZ/dist"
(cd "$RAIZ/.claude/skills" && zip -r -q "$RAIZ/dist/nueva-materia.zip" nueva-materia)
echo "Creado dist/nueva-materia.zip"
