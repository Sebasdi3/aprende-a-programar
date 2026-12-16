#!/usr/bin/env bash
# Descarga Pyodide (Python en WebAssembly) desde npm a assets/pyodide/.
# Estos archivos pesan ~14 MB y NO se suben al repo (ver .gitignore).
# Se ejecuta en CI antes de compilar y a mano al desarrollar.
set -euo pipefail
VERSION="314.0.8"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
DEST="$(cd "$(dirname "$0")/.." && pwd)/assets/pyodide"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

if [ ! -f "$DEST/pyodide.asm.wasm" ] || ! grep -q "\"$VERSION\"" "$DEST/pyodide.mjs" 2>/dev/null; then
  cd "$TMP"
  npm pack "pyodide@$VERSION" --silent >/dev/null
  tar xzf "pyodide-$VERSION.tgz"
  for f in pyodide.mjs pyodide.asm.mjs pyodide.asm.wasm python_stdlib.zip pyodide-lock.json; do
    cp "package/$f" "$DEST/$f"
  done
fi

# Paquetes que la app puede usar sin internet (se descargan de la CDN oficial
# de Pyodide y se comprueba su sha256 con el de pyodide-lock.json).
python3 "$SCRIPT_DIR/descargar_paquetes_pyodide.py" "$VERSION" "$DEST" numpy pillow
echo "Pyodide $VERSION copiado a $DEST"
ls -la "$DEST"
