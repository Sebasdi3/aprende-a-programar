#!/usr/bin/env python3
"""Sube los cursos y lecciones de assets/content/ a Supabase.

Uso (desde la raíz del repositorio):

    export SUPABASE_URL="https://xxxx.supabase.co"
    export SUPABASE_SERVICE_ROLE_KEY="..."        # NUNCA en el repo ni en la app
    python3 tools/subir_lecciones.py --dry-run    # solo valida y muestra qué subiría
    python3 tools/subir_lecciones.py              # sube

También lee esas dos variables de un archivo `.env` en la raíz (ya está en
.gitignore) si existe.

Es seguro repetirlo: sube todo con "upsert" y el servidor solo sube la
`version` de las lecciones cuyo contenido cambió de verdad.

Opciones:
    --raiz RUTA                 carpeta de contenido (por defecto assets/content)
    --dry-run                   no toca el servidor
    --despublicar-faltantes     las lecciones que están en el servidor pero ya
                                no en el repo se marcan como no publicadas
                                (nunca se borran, para no perder progreso)

Solo usa la biblioteca estándar de Python.
"""
import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

LOTE = 40  # lecciones por petición


# ---------------------------------------------------------------- lectura
def construir_filas(raiz):
    """Lee index.json + las lecciones y devuelve (cursos, bloques, lecciones)
    como listas de diccionarios listos para las tablas del servidor.
    Lanza ValueError con la lista de problemas si algo no cuadra."""
    problemas = []
    ruta_index = os.path.join(raiz, "index.json")
    with open(ruta_index, encoding="utf-8") as f:
        index = json.load(f)

    cursos, bloques, lecciones = [], [], []
    ids_vistos = set()
    ids_curso = set()

    for pos_curso, c in enumerate(index["courses"], start=1):
        cid = c["id"]
        if not re.fullmatch(r"[a-z0-9-]+", cid):
            problemas.append(f"curso '{cid}': id no válido (solo a-z, 0-9 y guion)")
        if cid in ids_curso:
            problemas.append(f"curso '{cid}' repetido en index.json")
        ids_curso.add(cid)
        cursos.append({"id": cid, "name": c["name"], "position": pos_curso, "published": True})

        for s in c.get("sections", []):
            bloques.append({"course_id": cid, "from_position": s["from"], "title": s["title"]})

        for pos, rel in enumerate(c.get("lessons", []), start=1):
            ruta = os.path.join(raiz, rel)
            try:
                with open(ruta, encoding="utf-8") as f:
                    data = json.load(f)
            except (OSError, json.JSONDecodeError) as e:
                problemas.append(f"{rel}: no se pudo leer ({e})")
                continue

            lid = data.get("id", "")
            if not re.fullmatch(r"[a-z0-9-]+", lid or ""):
                problemas.append(f"{rel}: id '{lid}' no válido")
            if lid in ids_vistos:
                problemas.append(f"{rel}: id '{lid}' repetido")
            ids_vistos.add(lid)
            if not lid.startswith(cid + "-"):
                problemas.append(f"{rel}: el id '{lid}' debería empezar por '{cid}-'")
            m = re.search(r"leccion-(\d+)\.json$", rel)
            if m and int(m.group(1)) != pos:
                problemas.append(f"{rel}: es la lección nº {pos} de index.json pero el archivo dice {m.group(1)}")
            if not data.get("title"):
                problemas.append(f"{rel}: falta title")
            if not data.get("theory"):
                problemas.append(f"{rel}: falta theory")
            ejercicios = data.get("exercises")
            if not isinstance(ejercicios, list) or not ejercicios:
                problemas.append(f"{rel}: exercises vacío o ausente")

            lecciones.append({
                "id": lid, "course_id": cid, "position": pos,
                "title": data.get("title", ""), "content": data, "published": True,
            })

    # Nota: los bloques (sections) describen el temario completo, así que pueden
    # empezar más allá de la última lección que existe hoy: es normal.

    if problemas:
        raise ValueError("\n".join(problemas))
    return cursos, bloques, lecciones


# ------------------------------------------------------------------- HTTP
class Servidor:
    def __init__(self, url, clave):
        self.base = url.rstrip("/") + "/rest/v1"
        self.cab = {"apikey": clave, "Authorization": f"Bearer {clave}",
                    "Content-Type": "application/json"}

    def _pedir(self, metodo, ruta, cuerpo=None, extra=None):
        cab = dict(self.cab, **(extra or {}))
        datos = json.dumps(cuerpo).encode("utf-8") if cuerpo is not None else None
        req = urllib.request.Request(self.base + ruta, data=datos, headers=cab, method=metodo)
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                texto = r.read().decode("utf-8")
                return json.loads(texto) if texto else None
        except urllib.error.HTTPError as e:
            detalle = e.read().decode("utf-8", "replace")[:600]
            raise SystemExit(f"Error {e.code} en {metodo} {ruta}:\n{detalle}")
        except urllib.error.URLError as e:
            raise SystemExit(f"No se pudo conectar con el servidor: {e.reason}")

    def leer(self, ruta):
        return self._pedir("GET", ruta)

    def upsert(self, tabla, filas, conflicto):
        for i in range(0, len(filas), LOTE):
            self._pedir("POST", f"/{tabla}?on_conflict={conflicto}", filas[i:i + LOTE],
                        {"Prefer": "resolution=merge-duplicates,return=minimal"})

    def borrar(self, ruta):
        self._pedir("DELETE", ruta, extra={"Prefer": "return=minimal"})

    def parchear(self, ruta, cuerpo):
        self._pedir("PATCH", ruta, cuerpo, {"Prefer": "return=minimal"})


def cargar_env(ruta=".env"):
    if not os.path.exists(ruta):
        return
    for linea in open(ruta, encoding="utf-8"):
        linea = linea.strip()
        if linea and not linea.startswith("#") and "=" in linea:
            k, v = linea.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def versiones(srv):
    filas = srv.leer("/lessons?select=id,version,published&limit=10000")
    return {f["id"]: (f["version"], f["published"]) for f in filas}


# ------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raiz", default="assets/content")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--despublicar-faltantes", action="store_true")
    args = ap.parse_args()

    try:
        cursos, bloques, lecciones = construir_filas(args.raiz)
    except ValueError as e:
        print("Hay problemas en el contenido; no se sube nada:\n" + str(e), file=sys.stderr)
        return 1
    peso = sum(len(json.dumps(l["content"], ensure_ascii=False)) for l in lecciones) / 1024
    print(f"Contenido válido: {len(cursos)} cursos, {len(bloques)} bloques, "
          f"{len(lecciones)} lecciones ({peso:.0f} KB).")
    if args.dry_run:
        print("--dry-run: no se tocó el servidor.")
        return 0

    cargar_env()
    url, clave = os.environ.get("SUPABASE_URL"), os.environ.get("SUPABASE_SERVICE_ROLE_KEY")
    if not url or not clave:
        print("Faltan SUPABASE_URL y/o SUPABASE_SERVICE_ROLE_KEY (variables de entorno o .env).", file=sys.stderr)
        return 1
    if not url.startswith("https://"):
        print("SUPABASE_URL debe empezar por https://", file=sys.stderr)
        return 1

    srv = Servidor(url, clave)
    antes = versiones(srv)

    srv.upsert("courses", cursos, "id")
    ids_cursos = ",".join(c["id"] for c in cursos)
    srv.borrar(f"/course_sections?course_id=in.({urllib.parse.quote(ids_cursos)})")
    if bloques:
        srv.upsert("course_sections", bloques, "course_id,from_position")
    srv.upsert("lessons", lecciones, "id")

    despues = versiones(srv)
    nuevas = [i for i in despues if i not in antes]
    cambiadas = [i for i in despues if i in antes and despues[i][0] != antes[i][0]]
    print(f"Subida terminada: {len(nuevas)} nuevas, {len(cambiadas)} con cambios, "
          f"{len(lecciones) - len(nuevas) - len(cambiadas)} sin cambios.")
    for i in cambiadas:
        print(f"  {i}: versión {antes[i][0]} -> {despues[i][0]}")

    locales = {l["id"] for l in lecciones}
    sobrantes = sorted(i for i, (_, pub) in despues.items() if i not in locales and pub)
    if sobrantes:
        if args.despublicar_faltantes:
            lista = urllib.parse.quote(",".join(sobrantes))
            srv.parchear(f"/lessons?id=in.({lista})", {"published": False})
            print(f"Despublicadas {len(sobrantes)} lecciones que ya no están en el repo: {', '.join(sobrantes)}")
        else:
            print(f"Aviso: {len(sobrantes)} lecciones publicadas en el servidor ya no están en el repo "
                  f"({', '.join(sobrantes)}). Usa --despublicar-faltantes para retirarlas.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
