#!/usr/bin/env bash
# Descarga PGlite (PostgreSQL real en WebAssembly) desde npm a assets/pglite/.
# Esos archivos pesan ~17 MB y NO se suben al repo (ver .gitignore).
# Se ejecuta en CI antes de compilar y a mano al desarrollar.
# Versión 0.4.6 = PostgreSQL 17.5 (las 0.5.x ya incluyen PostgreSQL 18 y las 0.6.x, 19).
set -euo pipefail
VERSION="0.4.6"
DEST="$(cd "$(dirname "$0")/.." && pwd)/assets/pglite"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

if [ ! -f "$DEST/pglite.wasm" ] || [ ! -f "$DEST/.version" ] || [ "$(cat "$DEST/.version")" != "$VERSION" ]; then
  cd "$TMP"
  npm pack "@electric-sql/pglite@$VERSION" --silent >/dev/null
  tar xzf electric-sql-pglite-*.tgz
  for f in package/dist/index.js package/dist/chunk-*.js package/dist/pglite.js package/dist/pglite.wasm \
           package/dist/pglite.data package/dist/initdb.js package/dist/initdb.wasm package/dist/templating.js; do
    [ -f "$f" ] && cp "$f" "$DEST/$(basename "$f")"
  done
  echo "$VERSION" > "$DEST/.version"
fi
echo "PGlite $VERSION copiado a $DEST"
ls -la "$DEST"
