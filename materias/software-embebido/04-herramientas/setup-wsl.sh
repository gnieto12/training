#!/usr/bin/env bash
# Instala el entorno de prácticas de software embebido en WSL (Ubuntu/Debian).
set -euo pipefail
sudo apt-get update
sudo apt-get install -y build-essential cmake git \
  gcc-arm-none-eabi libnewlib-arm-none-eabi gdb-multiarch openocd \
  cppcheck ruby
# Ceedling (Unity + CMock)
sudo gem install ceedling
echo "--- Versiones ---"
gcc --version | head -1
arm-none-eabi-gcc --version | head -1
cppcheck --version
ceedling version || true
