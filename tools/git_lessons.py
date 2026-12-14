"""Genera y VERIFICA las lecciones de "Git, GitHub y consola"
(assets/content/git-github/*.json).

Cada comando de consola se EJECUTA en bash dentro de una carpeta temporal que
imita el ejemplo del curso (HOME = /c/Users/ana). Así se comprueba que las
salidas de los ejercicios de predecir son reales, que los ejercicios de
completar y ordenar funcionan y que todas las soluciones de "escribir" dejan el
mismo resultado.

Uso: python3 tools/git_lessons.py assets/content/git-github
"""
import itertools, json, os, shutil, subprocess, sys, tempfile

OUT = sys.argv[1]
HOME_SHOWN = "/c/Users/ana"

# ---------------------------------------------------------------- sandbox
def _sandbox():
    root = tempfile.mkdtemp()
    home = f"{root}/c/Users/ana"
    os.makedirs(f"{home}/Documentos")
    os.makedirs(f"{home}/proyectos/web")
    for rel, txt in (("proyectos/notas.txt", "ideas\n"),
                     ("proyectos/web/index.html", "<h1>Hola</h1>\n"),
                     ("proyectos/web/estilos.css", "h1 { color: red; }\n")):
        with open(f"{home}/{rel}", "w") as f: f.write(txt)
    return root, home

def sh(script, tail=""):
    """Ejecuta el script (con set -e) empezando en ~ y devuelve stdout+tail."""
    root, home = _sandbox()
    try:
        body = script.replace(HOME_SHOWN, home)
        full = "set -e\ncd ~\n" + body + "\n" + tail
        r = subprocess.run(["bash", "-c", full], cwd=home, capture_output=True, text=True, timeout=10,
                           env={"HOME": home, "PATH": os.environ["PATH"], "LC_ALL": "C"})
        assert r.returncode == 0, (script, r.stderr)
        return r.stdout.replace(home, HOME_SHOWN).strip()
    finally:
        shutil.rmtree(root, ignore_errors=True)

def state(script):
    """Directorio final y todos los archivos bajo ~ después de ejecutar."""
    t = "echo ---CWD; pwd; echo ---FILES; (cd ~ && find . | sort)"
    out = sh(script, t)
    cwd = out.split("---CWD\n")[1].split("\n---FILES")[0]
    files = out.split("---FILES\n")[1].split("\n")
    return cwd, files

# ---------------------------------------------------------------- ejercicios
def mc(q, options, answer, code=None, out=None, setup=""):
    if code is not None and out is not None:
        got = sh(setup + "\n" + code)
        assert got == out, (code, got, out)
    e = {"type": "multiple_choice", "question": q}
    if code: e["code"] = code
    e["options"] = options; e["answer"] = answer
    return e

def fill(q, template, tokens, answers, out=None, setup=""):
    parts = template.split("___")
    assert len(parts) - 1 == len(answers)
    if out is not None:
        code = parts[0] + "".join(a + p for a, p in zip(answers, parts[1:]))
        got = sh(setup + "\n" + code)
        assert got == out, (code, got, out)
    return {"type": "fill_blank", "question": q, "template": template, "tokens": tokens, "answers": answers}

def order(q, lines, out=None, setup=""):
    if out is not None:
        assert sh(setup + "\n" + "\n".join(lines)) == out
        good = set()
        for p in set(itertools.permutations(lines)):   # secuencias distintas
            try:
                if sh(setup + "\n" + "\n".join(p)) == out: good.add(p)
            except AssertionError:
                pass
        assert len(good) == 1, ("el orden no es único", lines, good)
    return {"type": "order_lines", "question": q, "lines": lines}

def write(q, solutions, expect, setup="", tests=None, hint=None):
    """expect(cwd, files, stdout) -> bool; todas las soluciones deben dar el mismo estado."""
    ref = None
    for s in solutions:
        st = state(setup + "\n" + s)
        out = sh(setup + "\n" + s)
        assert expect(st[0], st[1], out), (s, st)
        if ref is None: ref = st
        assert st == ref, ("soluciones con distinto resultado", s, st, ref)
    for t in tests or []:
        assert sh(solutions[0]) == t["output"], (solutions[0], t)
    e = {"type": "write_code", "question": q, "language": "shell", "tests": tests or [], "solutions": solutions}
    if hint: e["hint"] = hint
    return e

T = lambda o: {"input": [], "output": o}
LESSONS = []

# Ejemplos de la teoría que también se comprueban.
assert sh("cd proyectos\npwd") == "/c/Users/ana/proyectos"
assert sh("cd proyectos\nls") == "notas.txt\nweb"
assert sh("cd proyectos\nmkdir juegos\ntouch juegos/mapa.txt\ncp notas.txt juegos\nmv notas.txt ideas.txt\nls") == "ideas.txt\njuegos\nweb"
assert sh("cd proyectos\nrm notas.txt\nls") == "web"
assert sh("cd proyectos/web\ncd /c/Users/ana/Documentos\npwd") == sh("cd proyectos/web\ncd ~/Documentos\npwd") == sh("cd proyectos/web\ncd ../../Documentos\npwd") == "/c/Users/ana/Documentos"

TREE = """```
~
|-- Documentos
`-- proyectos
    |-- notas.txt
    `-- web
        |-- estilos.css
        `-- index.html
```"""

# ---------------------------------------------------------------- 1
LESSONS.append({"id": "git-github-01", "title": "Qué es una consola y cómo abrir Git Bash",
"theory": """Una consola (o terminal) es una ventana donde le das órdenes al computador escribiéndolas, en lugar de hacer clic. Cada orden se llama comando. Los programadores la usan porque es rápida y porque muchas herramientas, como Git, se manejan desde ahí.

Git Bash es la consola que se instala junto con Git en Windows. Para abrirla:

Busca "Git Bash" en el menú Inicio y ábrela.
O abre una carpeta en el Explorador, haz clic derecho en un espacio vacío y elige "Git Bash Here" (en Windows 11, primero "Mostrar más opciones").

En Mac y Linux la consola se llama Terminal y los comandos de este curso son casi los mismos.

Al abrirla ves algo así:

```
ana@PC MINGW64 ~
$
```

Significa: usuario `ana`, equipo `PC`, y estás en `~`, tu carpeta personal. El `$` indica que la consola espera un comando. Se escribe, se pulsa Enter y se lee el resultado:

```
$ echo Hola mundo
Hola mundo
```

`echo` muestra un texto. Un comando suele tener tres partes: su nombre, opciones que empiezan con `-` (cambian cómo trabaja) y argumentos (sobre qué trabaja):

```
ls -l proyectos
```

Aquí `ls` es el nombre, `-l` la opción y `proyectos` el argumento. Con `clear` limpias la pantalla.""",
"exercises": [
 mc("¿Qué es Git Bash?",
    ["Una consola para escribir comandos, que se instala con Git en Windows",
     "Un editor para diseñar imágenes", "Un sitio web para guardar código"], 0),
 mc("Escribes este comando y pulsas Enter. ¿Qué muestra la consola?",
    ["Hola mundo", "echo Hola mundo", "Un error"], 0,
    code="echo Hola mundo", out="Hola mundo"),
 fill("Completa las partes del comando.",
    "ls -l proyectos\n|  |  |\n|  |  +-- el ___\n|  +----- la ___\n+-------- el ___ del comando",
    ["nombre", "opción", "argumento", "carpeta"], ["argumento", "opción", "nombre"]),
 order("Ordena los pasos para usar un comando.",
    ["Abrir Git Bash", "Escribir el comando", "Pulsar Enter", "Leer el resultado"]),
 write("Escribe el comando que muestra en la consola el texto: Hola Git",
    ["echo Hola Git", 'echo "Hola Git"', "echo 'Hola Git'"],
    expect=lambda cwd, files, out: out == "Hola Git", tests=[T("Hola Git")],
    hint="Usa echo seguido del texto."),
]})

# ---------------------------------------------------------------- 2
LESSONS.append({"id": "git-github-02", "title": "Moverse: pwd, ls y cd",
"theory": """Cuando abres Git Bash estás dentro de una carpeta, igual que en el Explorador de archivos. Para ubicarte y moverte usas tres comandos. En las próximas lecciones usamos esta estructura de carpetas (`~` es tu carpeta personal):

""" + TREE + """

`pwd` muestra en qué carpeta estás.
`ls` lista lo que hay en la carpeta. Con `ls -a` también ves los archivos ocultos (los que empiezan con punto).
`cd` cambia de carpeta.

```
$ pwd
/c/Users/ana
$ cd proyectos
$ pwd
/c/Users/ana/proyectos
$ ls
notas.txt  web
```

Atajos de `cd`:

`cd ..` sube a la carpeta de arriba.
`cd` solo (o `cd ~`) te lleva a tu carpeta personal.
`cd proyectos/web` baja varias carpetas de una vez.

Los nombres distinguen mayúsculas y minúsculas: `Documentos` no es lo mismo que `documentos`. Si el nombre tiene espacios, ponlo entre comillas: `cd "Mis fotos"`.

Si te equivocas en un nombre aparece `No such file or directory`: casi siempre es una letra mal escrita o estar en otra carpeta. Revisa con `pwd` y `ls`.""",
"exercises": [
 mc("Estás en ~. ¿Qué muestra el último comando?",
    ["/c/Users/ana", "/c/Users/ana/proyectos", "/c/Users/ana/Documentos"], 1,
    code="cd proyectos\npwd", out="/c/Users/ana/proyectos"),
 mc("Estás en ~. ¿Qué muestra este comando?",
    ["Los archivos estilos.css e index.html", "Los elementos notas.txt y web", "Nada: la carpeta está vacía"], 0,
    code="cd proyectos/web\nls", out="estilos.css\nindex.html"),
 fill("Estás en ~/proyectos/web. Con un solo comando vuelve a tu carpeta personal y comprueba dónde estás.",
    "___\npwd", ["cd", "cd ..", "ls", "cd web"], ["cd"], out="/c/Users/ana", setup="cd proyectos/web"),
 order("Estás en ~. Ordena los comandos para ver los archivos de la carpeta web.",
    ["cd proyectos", "cd web", "ls"], out="estilos.css\nindex.html"),
 write("Estás en ~. Escribe un solo comando que te lleve a la carpeta web, que está dentro de proyectos.",
    ["cd proyectos/web", "cd proyectos/web/", "cd ./proyectos/web", "cd ~/proyectos/web"],
    expect=lambda cwd, files, out: cwd == "/c/Users/ana/proyectos/web",
    hint="Puedes escribir varias carpetas seguidas, separadas por /."),
]})

# ---------------------------------------------------------------- 3
LESSONS.append({"id": "git-github-03", "title": "Rutas absolutas y relativas",
"theory": """Una ruta es la dirección de un archivo o carpeta. Hay dos clases.

La ruta absoluta empieza en la raíz con `/` y funciona siempre, sin importar dónde estés. En Git Bash la unidad C: se escribe `/c`:

```
/c/Users/ana/proyectos/web
```

La ruta relativa parte de la carpeta donde estás ahora. No empieza con `/`:

```
proyectos/web
```

Tres símbolos ayudan:

`.` es la carpeta actual
`..` es la carpeta de arriba
`~` es tu carpeta personal (aquí, `/c/Users/ana`)

Con la estructura de la lección anterior, estando en `~/proyectos/web`, estas tres órdenes llegan al mismo sitio, `~/Documentos`:

```
cd /c/Users/ana/Documentos
cd ~/Documentos
cd ../../Documentos
```

Las dos primeras son absolutas (`~` equivale a `/c/Users/ana`). La tercera es relativa: sube dos veces (`../..`) y baja a Documentos.

Usa una ruta relativa cuando el destino está cerca; usa una absoluta cuando quieras llegar sin depender de dónde estés.""",
"exercises": [
 mc("Estás en ~. ¿Qué muestra el último comando?",
    ["/c/Users/ana", "/c/Users/ana/proyectos", "/c/Users/ana/proyectos/web"], 0,
    code="cd proyectos/web\ncd ../..\npwd", out="/c/Users/ana"),
 mc("¿Cuál de estas es una ruta absoluta?",
    ["/c/Users/ana/proyectos", "proyectos/web", "../Documentos"], 0),
 fill("Estás en ~/proyectos/web. Ve a Documentos con una ruta relativa y comprueba dónde quedaste.",
    "cd ___/___/Documentos\npwd", ["..", "..", "proyectos", "~"], ["..", ".."],
    out="/c/Users/ana/Documentos", setup="cd proyectos/web"),
 order("Estás en ~. Ordena los comandos: entra a web, pasa a Documentos con una ruta relativa y muestra dónde quedaste.",
    ["cd proyectos/web", "cd ../../Documentos", "pwd"], out="/c/Users/ana/Documentos"),
 write("Estás en ~/proyectos/web. Escribe un comando que te lleve a Documentos usando la ruta absoluta /c/Users/ana/Documentos",
    ["cd /c/Users/ana/Documentos", "cd /c/Users/ana/Documentos/", "cd ~/Documentos"],
    expect=lambda cwd, files, out: cwd == "/c/Users/ana/Documentos", setup="cd proyectos/web",
    hint="Una ruta absoluta empieza con /."),
]})

# ---------------------------------------------------------------- 4
LESSONS.append({"id": "git-github-04", "title": "Crear y organizar: mkdir, touch, cp y mv",
"theory": """Con estos comandos creas y organizas archivos sin abrir el Explorador. Seguimos con la misma estructura de carpetas:

""" + TREE + """

`mkdir nombre` crea una carpeta. Con `mkdir -p a/b/c` crea también las carpetas intermedias.
`touch nombre.txt` crea un archivo vacío.
`cp origen destino` copia un archivo. Para copiar una carpeta con todo lo que tiene: `cp -r carpeta copia`.
`mv origen destino` mueve un archivo o carpeta. Si el destino es un nombre nuevo en la misma carpeta, lo renombra.

```
$ cd proyectos
$ mkdir juegos
$ touch juegos/mapa.txt
$ cp notas.txt juegos
$ mv notas.txt ideas.txt
$ ls
ideas.txt  juegos  web
```

Fíjate: `cp` deja el original; `mv` lo quita del sitio de origen. Los dos reciben primero el origen y después el destino. Si el destino ya existe y es un archivo, se reemplaza sin avisar. Después de crear o mover cosas, usa `ls` para comprobar.""",
"exercises": [
 mc("Estás en ~. ¿Qué muestra este comando?",
    ["juegos, notas.txt y web", "Solo notas.txt y web", "Un error: juegos no existe"], 0,
    code="cd proyectos\nmkdir juegos\nls", out="juegos\nnotas.txt\nweb"),
 mc("Estás en ~. ¿Qué muestra este comando?",
    ["ideas.txt y web", "notas.txt, ideas.txt y web", "Solo web"], 0,
    code="cd proyectos\nmv notas.txt ideas.txt\nls", out="ideas.txt\nweb"),
 fill("Estás en ~. En proyectos, haz una copia de notas.txt llamada copia.txt y crea la carpeta archivo.",
    "cd proyectos\n___ notas.txt copia.txt\n___ archivo\nls", ["cp", "mv", "mkdir", "touch"], ["cp", "mkdir"],
    out="archivo\ncopia.txt\nnotas.txt\nweb"),
 order("Estás en ~. Ordena: entra a proyectos, crea la carpeta juegos, entra en ella, crea el archivo mapa.txt y lista su contenido.",
    ["cd proyectos", "mkdir juegos", "cd juegos", "touch mapa.txt", "ls"], out="mapa.txt"),
 write("Estás en ~. Escribe dos comandos: crea la carpeta respaldo y copia dentro el archivo notas.txt, que está en proyectos.",
    ["mkdir respaldo\ncp proyectos/notas.txt respaldo", "mkdir respaldo\ncp proyectos/notas.txt respaldo/",
     "mkdir respaldo\ncp proyectos/notas.txt respaldo/notas.txt", "mkdir respaldo\ncp ./proyectos/notas.txt respaldo"],
    expect=lambda cwd, files, out: "./respaldo/notas.txt" in files and "./proyectos/notas.txt" in files and cwd == "/c/Users/ana",
    hint="Primero crea la carpeta; después copia con cp origen destino."),
]})

# ---------------------------------------------------------------- 5
LESSONS.append({"id": "git-github-05", "title": "Borrar con cuidado: rm",
"theory": """`rm` borra archivos. Cuidado: en la consola no hay papelera. Lo que borras con `rm` no se puede recuperar.

`rm notas.txt` borra un archivo.
`rm -i notas.txt` pide confirmación antes de borrar.
`rmdir carpeta` borra una carpeta solo si está vacía.
`rm -r carpeta` borra una carpeta y todo lo que contiene.
`rm *.txt` borra todos los archivos que terminan en .txt de la carpeta actual (el `*` significa "cualquier cosa").

```
$ cd proyectos
$ ls
notas.txt  web
$ rm notas.txt
$ ls
web
```

Antes de borrar, crea el hábito de revisar:

1. `pwd` para saber dónde estás.
2. `ls` para ver qué hay y escribir bien el nombre.
3. Borrar.
4. `ls` otra vez para comprobar.

Nunca escribas `rm -rf` seguido de `/`, `~` o `*` sin estar totalmente seguro: puede borrar todos tus archivos. Si dudas, usa `rm -i`.""",
"exercises": [
 mc("Estás en ~. ¿Qué muestra este comando?",
    ["web", "notas.txt y web", "Un error: hay que usar la papelera"], 0,
    code="cd proyectos\nrm notas.txt\nls", out="web"),
 mc("Estás en ~/proyectos. ¿Qué hace rm -r web?",
    ["Borra la carpeta web y todo lo que contiene, sin papelera",
     "Mueve la carpeta web a la papelera",
     "Borra los archivos de web pero deja la carpeta vacía"], 0),
 fill("Estás en ~. Borra todos los archivos .txt de proyectos con un comodín y comprueba el resultado.",
    "cd proyectos\n___ *.___\nls", ["rm", "mv", "txt", "html"], ["rm", "txt"], out="web"),
 order("Estás en ~. Ordena el hábito seguro: entra a proyectos, mira dónde estás, mira qué hay, borra notas.txt y vuelve a mirar qué hay.",
    ["cd proyectos", "pwd", "ls", "rm notas.txt", "ls"], out="/c/Users/ana/proyectos\nnotas.txt\nweb\nweb"),
 write("Estás en ~/proyectos. Escribe el comando que borra la carpeta web con todo su contenido.",
    ["rm -r web", "rm -r web/", "rm -R web", "rm -rf web", "rm -fr web", "rm -rf web/", "rm -r -f web"],
    expect=lambda cwd, files, out: "./proyectos/web" not in files and "./proyectos/notas.txt" in files,
    setup="cd proyectos", hint="Una carpeta con contenido necesita la opción -r."),
]})

for i, lesson in enumerate(LESSONS, 1):
    assert 3 <= len(lesson["exercises"]) <= 5
    path = os.path.join(OUT, f"leccion-{i:02d}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(lesson, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("ok", path)
