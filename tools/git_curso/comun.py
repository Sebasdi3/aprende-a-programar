"""Utilidades para las lecciones 6 a 39 de "Git, GitHub y consola".

Todo comando de una lección se EJECUTA de verdad (bash + git) dentro de una
carpeta temporal que imita el ejemplo del curso (HOME = /c/Users/ana):

    ~/Documentos/
    ~/proyectos/notas.txt        (ideas)
    ~/proyectos/web/index.html   (<h1>Hola</h1>)
    ~/proyectos/web/estilos.css  (h1 { color: red; })

Así se comprueba que las salidas de los ejercicios de predecir son reales, que
los de completar y ordenar funcionan, que el orden es único y que todas las
soluciones de "escribir" dejan el mismo resultado.

Uso desde cada bloque:  python3 bloque_a2.py ../../assets/content/git-github
"""
import hashlib, itertools, json, os, random, re, shlex, shutil, subprocess, sys, tempfile

OUT = sys.argv[1] if len(sys.argv) > 1 else None
HOME_SHOWN = "/c/Users/ana"

# Autor, fecha y rama inicial fijos: así los resultados (incluidos los hashes)
# son los mismos en cada ejecución. No tocan ~/.gitconfig de la persona.
GIT_ENV = {
    "GIT_AUTHOR_NAME": "Ana Pérez", "GIT_AUTHOR_EMAIL": "ana@correo.com",
    "GIT_COMMITTER_NAME": "Ana Pérez", "GIT_COMMITTER_EMAIL": "ana@correo.com",
    "GIT_AUTHOR_DATE": "2026-12-14T10:00:00-0500",
    "GIT_COMMITTER_DATE": "2026-12-14T10:00:00-0500",
    "GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": "init.defaultBranch",
    "GIT_CONFIG_VALUE_0": "main", "GIT_CONFIG_NOSYSTEM": "1",
    "GIT_EDITOR": "true", "GIT_PAGER": "cat", "PAGER": "cat",
    "LC_ALL": "C", "TZ": "UTC",
}

# ---------------------------------------------------------------- sandbox
def _sandbox():
    root = tempfile.mkdtemp()
    home = f"{root}/c/Users/ana"
    os.makedirs(f"{home}/Documentos")
    os.makedirs(f"{home}/proyectos/web")
    for rel, txt in (("proyectos/notas.txt", "ideas\n"),
                     ("proyectos/web/index.html", "<h1>Hola</h1>\n"),
                     ("proyectos/web/estilos.css", "h1 { color: red; }\n")):
        with open(f"{home}/{rel}", "w") as f:
            f.write(txt)
    return root, home

def sh(script, tail=""):
    """Ejecuta el script (con set -e) empezando en ~ y devuelve stdout+stderr
    (lo mismo que se vería en la consola) más la salida de `tail`."""
    root, home = _sandbox()
    try:
        body = script.replace(HOME_SHOWN, home)
        full = "exec 2>&1\nset -e\ncd ~\n" + body + "\n" + tail
        env = dict(GIT_ENV, HOME=home, PATH=os.environ["PATH"])
        r = subprocess.run(["bash", "-c", full], cwd=home, capture_output=True,
                           text=True, timeout=30, env=env)
        assert r.returncode == 0, (script, r.stdout)
        return r.stdout.replace(home, HOME_SHOWN).strip()
    finally:
        shutil.rmtree(root, ignore_errors=True)

FILES = "echo ---FILES; (cd ~ && find . -name .git -prune -o -print | sort)"

def observe(script, probe=None):
    """Estado final: archivos bajo ~ (sin .git) y la salida de `probe`."""
    out = sh(script, FILES + ("\necho ---PROBE\n" + probe if probe else ""))
    files = out.split("---FILES\n")[1].split("\n---PROBE")[0].split("\n")
    pr = out.split("---PROBE\n")[1] if probe and "---PROBE\n" in out else ""
    return files, pr.strip()

# Hashes de ejemplo para mostrar en la teoría (los reales cambian en cada commit).
_FAKE = ["3f2a9c1", "b81d4e7", "7c05fa2", "e4916b8", "19ad3c6", "a05b7d3", "c62e18f"]

def limpia(texto):
    """Sustituye los hashes reales por hashes de ejemplo estables."""
    mapa = {}
    def cambia(m):
        h = m.group(0)
        if not re.search(r"\d", h):
            return h
        corto = h[:7]
        if corto not in mapa:
            mapa[corto] = _FAKE[len(mapa) % len(_FAKE)]
        if len(h) == 7:
            return mapa[corto]
        return mapa[corto] + hashlib.sha1(mapa[corto].encode()).hexdigest()[:33]
    return re.sub(r"\b[0-9a-f]{7}(?:[0-9a-f]{33})?\b", cambia, texto)

def tr(setup, cmds, indent=""):
    """Transcripción de consola para la teoría: cada comando va con su `$` y
    su salida REAL. `setup` se ejecuta antes sin mostrarse."""
    script = setup + "\n"
    for c in cmds:
        script += f"printf '%s\\n' {shlex.quote('$ ' + c)}\n{c} || true\n"
    return "```\n" + limpia(sh(script)) + "\n```"

# ---------------------------------------------------------------- ejercicios
def _check_out(got, out, has):
    if out is not None:
        assert got == out, ("salida distinta", got, out)
    for h in has or []:
        assert h in got, ("falta en la salida", h, got)

def mc(q, options, answer, code=None, out=None, has=None, setup=""):
    if code is not None and (out is not None or has):
        _check_out(sh(setup + "\n" + code), out, has)
    # Baraja las opciones de forma estable (según el enunciado) para que la
    # respuesta correcta no quede siempre en la misma posición.
    correcta = options[answer]
    opts = list(options)
    random.Random(q + str(code)).shuffle(opts)
    e = {"type": "multiple_choice", "question": q}
    if code: e["code"] = code
    e["options"] = opts; e["answer"] = opts.index(correcta)
    return e

def fill(q, template, tokens, answers, out=None, has=None, setup=""):
    parts = template.split("___")
    assert len(parts) - 1 == len(answers), (template, answers)
    assert all(a in tokens for a in answers)
    if out is not None or has:
        code = parts[0] + "".join(a + p for a, p in zip(answers, parts[1:]))
        _check_out(sh(setup + "\n" + code), out, has)
    return {"type": "fill_blank", "question": q, "template": template,
            "tokens": tokens, "answers": answers}

def order(q, lines, out=None, setup=""):
    if out is not None:
        assert sh(setup + "\n" + "\n".join(lines)) == out, "el orden dado no da la salida"
        good = set()
        for p in set(itertools.permutations(lines)):
            try:
                if sh(setup + "\n" + "\n".join(p)) == out:
                    good.add(p)
            except AssertionError:
                pass
        assert len(good) == 1, ("el orden no es único", lines, good)
    return {"type": "order_lines", "question": q, "lines": lines}

def write(q, solutions, expect, setup="", probe=None, tests=None, hint=None):
    """expect(files, salida) -> bool. Con `probe`, la salida es la de ese
    comando después de la solución; sin él, la de la propia solución.
    Todas las soluciones deben dejar exactamente el mismo estado."""
    ref = None
    for s in solutions:
        files, pr = observe(setup + "\n" + s, probe)
        salida = pr if probe else sh(setup + "\n" + s)
        assert expect(files, salida), ("la solución no cumple", s, files, salida)
        st = (files, pr if probe else salida)
        if ref is None: ref = st
        assert st == ref, ("soluciones con distinto resultado", s, st, ref)
    for t in tests or []:
        assert sh(setup + "\n" + solutions[0]) == t["output"], (solutions[0], t)
    e = {"type": "write_code", "question": q, "language": "shell",
         "tests": tests or [], "solutions": solutions}
    if hint: e["hint"] = hint
    return e

T = lambda o: {"input": [], "output": o}

# ---------------------------------------------------------------- escenarios
# Repositorio de ~/proyectos/web con un commit, y con dos.
REPO = "cd proyectos/web\ngit init -q\ngit add .\ngit commit -q -m \"Primer commit\""
REPO2 = REPO + "\necho \"<h1>Hola Git</h1>\" > index.html\ngit commit -q -am \"Cambia el título\""

# ---------------------------------------------------------------- guardado
def guardar(lessons, primera):
    """Escribe leccion-NN.json empezando en la lección número `primera`."""
    assert OUT, "Falta la carpeta de salida: python3 bloqueX.py ../../assets/content/git-github"
    for i, lesson in enumerate(lessons, primera):
        assert lesson["id"] == f"git-github-{i:02d}", (lesson["id"], i)
        assert 3 <= len(lesson["exercises"]) <= 5, lesson["id"]
        path = os.path.join(OUT, f"leccion-{i:02d}.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(lesson, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print("ok", path)
