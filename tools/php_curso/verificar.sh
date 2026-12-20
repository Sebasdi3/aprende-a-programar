#!/usr/bin/env bash
# Genera y VERIFICA las lecciones de PHP ejecutándolas con PHP real (8.x; se probó con 8.3).
# Necesita el comando `php` con las extensiones mbstring y pdo_sqlite:
#   sudo apt-get install -y php-cli php-mbstring php-sqlite3
# Uso (desde cualquier carpeta):
#   tools/php_curso/verificar.sh              # todos los bloques
#   tools/php_curso/verificar.sh bloque_b.py  # solo uno
# Tarda unos minutos: los ejercicios de ordenar prueban TODAS las permutaciones.
set -euo pipefail
cd "$(dirname "$0")"
command -v "${PHP_BIN:-php}" >/dev/null || { echo "No encuentro php. Instálalo (ver arriba)."; exit 1; }
"${PHP_BIN:-php}" -v | head -1
bloques=("$@")
[ ${#bloques[@]} -eq 0 ] && bloques=(bloque_*.py)
for b in "${bloques[@]}"; do
  echo "== $b"
  python3 "$b"
done
