"""Comprueba que todo lo que lista assets/content/index.json esté DECLARADO en pubspec.yaml.
Si una carpeta de lecciones no está en `assets:`, la app no la empaqueta y, al arrancar,
falla la carga de TODOS los cursos (el índice se lee entero al iniciar).
Uso:  python3 tools/revisar_assets.py        (sale con error si algo falta)"""
import json, os, re, sys

raiz = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
pubspec = open(os.path.join(raiz, "pubspec.yaml"), encoding="utf-8").read()
declarados = re.findall(r"^\s*-\s*(assets/\S+)\s*$", pubspec, re.M)

def declarado(ruta):
    return any(ruta == d or (d.endswith("/") and ruta.startswith(d)) for d in declarados)

indice = json.load(open(os.path.join(raiz, "assets/content/index.json"), encoding="utf-8"))
errores = []
for curso in indice["courses"]:
    for l in curso["lessons"]:
        ruta = "assets/content/" + l
        if not os.path.exists(os.path.join(raiz, ruta)):
            errores.append(f"{curso['id']}: no existe {ruta}")
        elif not declarado(ruta):
            errores.append(f"{curso['id']}: {ruta} no está declarado en pubspec.yaml (assets:)")
if errores:
    print("\n".join(sorted(set(errores))[:15]))
    sys.exit(1)
print(f"OK: {sum(len(c['lessons']) for c in indice['courses'])} lecciones de {len(indice['courses'])} cursos, todas declaradas en pubspec.yaml")
