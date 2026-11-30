#!/usr/bin/env bash
# Ejecuta los tests de las SOLUCIONES y comprueba que los ESQUELETOS se importan sin romperse.
# Uso (Linux/WSL):  bash scripts/probar_soluciones.sh [embebido|llm|drl|scada|todo]
set -euo pipefail
RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
QUE="${1:-todo}"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT

probar_py() {   # $1 = carpeta de la materia, $2 = nombre del test
  local m="$RAIZ/materias/$1/05-ejercicios"
  echo "== $1: soluciones"
  (cd "$m/soluciones/M01" && python -m pytest -q -p no:cacheprovider "$2")
  echo "== $1: esqueleto (debe saltar o pasar, nunca fallar)"
  (cd "$m/M01" && python -m pytest -q -p no:cacheprovider "$2")
}

if [[ "$QUE" == embebido || "$QUE" == todo ]]; then
  echo "== software-embebido: soluciones en C"
  m="$RAIZ/materias/software-embebido/05-ejercicios"
  cp "$m"/soluciones/M01/*.c "$m"/soluciones/M01/*.h "$TMP"/
  sed 's|/\* TODO A1.*|assert(field_write(0xFFFFFFFFU, 10, 2, 0x1U) == 0xFFFFF7FFU);|' \
      "$m/M01/test_bits.c" > "$TMP/test_bits.c"
  gcc -std=c11 -Wall -Wextra -Werror -Wconversion -O2 -o "$TMP/t" "$TMP/test_bits.c" "$TMP/bits.c"
  "$TMP/t"
  gcc -std=c11 -Wall -Wextra -Werror -c "$TMP/uart_fixed.c" -o "$TMP/uart.o"
  gcc -std=c11 -Wall -Wextra -c "$m/M01/bits.c" -o "$TMP/esqueleto.o"
  echo "OK"
fi
[[ "$QUE" == llm   || "$QUE" == todo ]] && probar_py llm-slm test_m01.py
[[ "$QUE" == drl   || "$QUE" == todo ]] && probar_py drl test_m01.py
if [[ "$QUE" == scada || "$QUE" == todo ]]; then
  probar_py scada test_tags.py
  echo "== scada: laboratorio Modbus (autoprueba)"
  (cd "$RAIZ/materias/scada/05-ejercicios/soluciones/M01" && timeout 60 python lab_modbus.py)
fi
echo "Todo correcto."
