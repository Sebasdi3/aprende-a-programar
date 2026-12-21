"""Registra las lecciones de PHP que existen: index.json (lecciones y bloques), marcas ✅ del
temario y los contadores del README y de FORMATO-LECCIONES. Se puede ejecutar las veces que haga falta.
Uso: python3 tools/php_curso/registrar.py"""
import glob, json, os, re

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TOTAL = 67
BLOQUES = [(1, "Primeros pasos"), (6, "Control del flujo"), (11, "Arreglos"), (17, "Funciones"),
           (24, "Texto, fechas y formato"), (28, "Archivos y JSON"), (31, "La web"),
           (39, "Programación orientada a objetos"), (49, "Organización del código"),
           (52, "Base de datos con PDO"), (58, "Seguridad"), (61, "APIs"), (64, "Proyectos")]

archivos = sorted(glob.glob(os.path.join(RAIZ, "assets/content/php/leccion-*.json")))
hechas = [int(re.search(r"leccion-(\d+)", a).group(1)) for a in archivos]
n = len(hechas)
assert hechas == list(range(1, n + 1)), f"faltan lecciones intermedias: {hechas}"

p = os.path.join(RAIZ, "assets/content/index.json")
d = json.load(open(p, encoding="utf-8"))
php = [c for c in d["courses"] if c["id"] == "php"][0]
php["lessons"] = ["php/" + os.path.basename(a) for a in archivos]
php["sections"] = [{"from": f, "title": t} for f, t in BLOQUES if f <= n]
with open(p, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")

p = os.path.join(RAIZ, "docs/TEMARIO.md")
t = open(p, encoding="utf-8").read()
a, b = t.index("## 4. PHP"), t.index("## 5. SQL")
sec = t[a:b]
salida = []
for linea in sec.split("\n"):
    m = re.match(r"^(\d+)\. (.*)$", linea)
    if m and int(m.group(1)) in hechas and "✅" not in linea:
        linea += " ✅"
    salida.append(linea)
sec = "\n".join(salida)
t = t[:a] + sec + t[b:]
t = re.sub(r"PHP lleva \d+ de \d+ lecciones", f"PHP lleva {n} de {TOTAL} lecciones", t)
open(p, "w", encoding="utf-8").write(t)

for ruta, patron, nuevo in [
    ("README.md", r"PHP va en \d+ de \d+ lecciones", f"PHP va en {n} de {TOTAL} lecciones"),
    ("docs/FORMATO-LECCIONES.md", r"\d+ lecciones; hoy 1 a \d+", f"{TOTAL} lecciones; hoy 1 a {n}"),
]:
    s = open(os.path.join(RAIZ, ruta), encoding="utf-8").read()
    s2 = re.sub(patron, nuevo, s)
    open(os.path.join(RAIZ, ruta), "w", encoding="utf-8").write(s2)
print(f"registradas {n} lecciones de PHP")
