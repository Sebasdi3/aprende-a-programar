"""Utilidades comunes para las lecciones 6 en adelante de "Lógica y estructuras de datos".

Traduce el pseudocódigo en español (estilo PSeInt) a Python y lo EJECUTA, para
comprobar cada ejercicio antes de publicarlo. Amplía el intérprete de
tools/logica_lessons.py (lecciones 1 a 5) con ciclos, listas, funciones,
diccionarios, conjuntos, nodos y recursión.

Convenciones del pseudocódigo (ver docs/BITACORA.md):
  Mientras cond Hacer ... FinMientras
  Para i <- a Hasta b [Con Paso k] Hacer ... FinPara        (b se incluye)
  Para cada x En coleccion Hacer ... FinPara
  Funcion nombre(a, b) ... Retornar valor ... FinFuncion
  Listas desde 0: lista[0]; Longitud(x); Agregar c, x; Borrar c, pos_o_clave
  Sacar(pila) quita y devuelve el último; SacarPrimero(cola) el primero
  Contiene(coleccion, x); Conjunto([..]); Union(a, b); Interseccion(a, b)
  Diccionarios {"a": 1}; Nodo(valor) con .valor .siguiente .izquierdo .derecho; Nulo
  Mayusculas(t), Minusculas(t)
"""
import contextlib, io, itertools, json, os, random, re, sys

_STR = re.compile(r'"[^"]*"')
LIMITE_VUELTAS = 20000


# ---------------------------------------------------------------- traducción
def _code_part(s):
    s = s.replace("<>", "!=")
    s = re.sub(r"(?<![<>=!])=(?!=)", "==", s)
    for pal, rep in (("MOD", "%"), ("DIV", "//"), ("Y", "and"), ("O", "or"),
                     ("NO", "not"), ("Verdadero", "True"), ("Falso", "False"),
                     ("Nulo", "None")):
        s = re.sub(r"\b%s\b" % pal, rep, s)
    return s


def expr(e):
    out, last = [], 0
    for m in _STR.finditer(e):
        out.append(_code_part(e[last:m.start()]))
        out.append(m.group(0))
        last = m.end()
    out.append(_code_part(e[last:]))
    return "".join(out)


def split_args(s):
    args, cur, inq, depth = [], "", False, 0
    for ch in s:
        if ch == '"':
            inq = not inq
        if not inq:
            if ch in "([{":
                depth += 1
            elif ch in ")]}":
                depth -= 1
        if ch == "," and not inq and depth == 0:
            args.append(cur.strip())
            cur = ""
        else:
            cur += ch
    args.append(cur.strip())
    return args


def to_py(src, trace=False):
    out, stack = [], []
    raw_lines = src.split("\n")
    stmts = [l.strip() for l in raw_lines if l.strip()]
    assert "Inicio" not in stmts or stmts[0] == "Inicio", "Inicio debe ir primero"
    assert "Fin" not in stmts or stmts[-1] == "Fin", "Fin debe ir al final"
    for raw in raw_lines:
        line = raw.strip()
        if not line or line in ("Inicio", "Fin"):
            continue
        pad = "    " * len(stack)
        if line == "FinSi":
            assert stack and stack[-1] == "si", "FinSi sin Si"
            stack.pop()
            continue
        if line in ("FinMientras", "FinPara"):
            assert stack and stack[-1] == ("mientras" if line == "FinMientras" else "para"), line + " sin abrir"
            if trace:
                out.append(pad + "_t()")
            stack.pop()
            continue
        if line == "FinFuncion":
            assert stack and stack[-1] == "funcion", "FinFuncion sin Funcion"
            stack.pop()
            continue
        if line == "Sino":
            assert stack and stack[-1] == "si", "Sino sin Si"
            out.append("    " * (len(stack) - 1) + "else:")
            continue
        if line.startswith("Si ") and line.endswith(" Entonces"):
            out.append(pad + "if " + expr(line[3:-9]) + ":")
            stack.append("si")
            continue
        m = re.match(r"^Mientras (.+) Hacer$", line)
        if m:
            if trace:
                out.append(pad + "_t()")
            out.append(pad + "while " + expr(m.group(1)) + ":")
            out.append(pad + "    _g()")
            stack.append("mientras")
            continue
        m = re.match(r"^Para cada (\w+) En (.+) Hacer$", line)
        if m:
            if trace:
                out.append(pad + "_t()")
            out.append(pad + "for %s in _iter(%s):" % (m.group(1), expr(m.group(2))))
            stack.append("para")
            continue
        m = re.match(r"^Para (\w+) <- (.+?) Hasta (.+?)(?: Con Paso (.+?))? Hacer$", line)
        if m:
            if trace:
                out.append(pad + "_t()")
            paso = expr(m.group(4)) if m.group(4) else "1"
            out.append(pad + "for %s in _rng(%s, %s, %s):" % (m.group(1), expr(m.group(2)), expr(m.group(3)), paso))
            stack.append("para")
            continue
        m = re.match(r"^Funcion (\w+)\((.*)\)$", line)
        if m:
            out.append(pad + "def %s(%s):" % (m.group(1), m.group(2)))
            stack.append("funcion")
            continue
        if line.startswith("Retornar "):
            out.append(pad + "return " + expr(line[9:]))
            continue
        if line.startswith("Escribir "):
            items = ", ".join("V(%s)" % expr(a) for a in split_args(line[9:]))
            out.append(pad + "print(" + items + ", sep='')")
            continue
        m = re.match(r"^Leer (\w+)$", line)
        if m:
            out.append(pad + "%s = L(input())" % m.group(1))
            continue
        m = re.match(r"^(Agregar|Borrar) (.+)$", line)
        if m:
            a = split_args(m.group(2))
            assert len(a) == 2, line
            fn = "_agregar" if m.group(1) == "Agregar" else "_borrar"
            out.append(pad + "%s(%s, %s)" % (fn, expr(a[0]), expr(a[1])))
            continue
        if " <- " in line:
            target, value = line.split(" <- ", 1)
            out.append(pad + "%s = %s" % (expr(target.strip()), expr(value)))
            continue
        if re.match(r"^\w+\(.*\)$", line):
            out.append(pad + expr(line))
            continue
        raise AssertionError("línea no válida: " + raw)
    assert not stack, "bloque sin cerrar: %s" % stack
    return "\n".join(out)


# ---------------------------------------------------------------- ejecución
def V(x, top=True):
    if x is True:
        return "Verdadero"
    if x is False:
        return "Falso"
    if x is None:
        return "Nulo"
    if isinstance(x, float):
        return str(int(x)) if x == int(x) else repr(x)
    if isinstance(x, str):
        return x if top else '"%s"' % x
    if isinstance(x, list):
        return "[" + ", ".join(V(i, False) for i in x) + "]"
    if isinstance(x, (set, frozenset)):
        return "{" + ", ".join(V(i, False) for i in sorted(x)) + "}"
    if isinstance(x, dict):
        return "{" + ", ".join("%s: %s" % (V(k, False), V(v, False)) for k, v in x.items()) + "}"
    return str(x)


def L(s):
    try:
        return int(s)
    except ValueError:
        try:
            return float(s)
        except ValueError:
            return s


class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.siguiente = None
        self.izquierdo = None
        self.derecho = None


def _rng(a, b, k=1):
    assert k != 0
    return range(a, b + (1 if k > 0 else -1), k)


def _iter(c):
    return sorted(c) if isinstance(c, (set, frozenset)) else c


def _agregar(c, x):
    if isinstance(c, set):
        c.add(x)
    else:
        c.append(x)


def _borrar(c, k):
    if isinstance(c, set):
        c.discard(k)
    else:
        del c[k]


def _env(stdin):
    inp = iter(stdin.split("\n") if stdin else [])
    count = [0]

    def g():
        count[0] += 1
        if count[0] > LIMITE_VUELTAS:
            raise RuntimeError("bucle infinito")

    return {
        "V": V, "L": L, "input": lambda: next(inp), "_g": g, "_rng": _rng,
        "_iter": _iter, "_agregar": _agregar, "_borrar": _borrar, "Nodo": Nodo,
        "Longitud": len, "Sacar": lambda l: l.pop(), "SacarPrimero": lambda l: l.pop(0),
        "Contiene": lambda c, x: x in c, "Conjunto": set,
        "Union": lambda a, b: a | b, "Interseccion": lambda a, b: a & b,
        "Mayusculas": str.upper, "Minusculas": str.lower,
    }


def run(src, stdin=""):
    code = compile(to_py(src), "<pseudo>", "exec")
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(code, _env(stdin))
    return buf.getvalue().strip()


def falla(src, tipo, stdin=""):
    """Comprueba que el algoritmo NO termina bien (bucle o recursión infinita)."""
    try:
        run(src, stdin)
    except tipo:
        return True
    raise AssertionError("se esperaba un error %s en: %s" % (tipo.__name__, src))


def trace_rows(src, names, stdin=""):
    """Valores de las variables `names` antes del ciclo y al terminar cada vuelta."""
    rows = []
    env = _env(stdin)
    env["_t"] = lambda: rows.append([env.get(n, "-") for n in names])
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(to_py(src, trace=True), "<pseudo>", "exec"), env)
    return rows


def tabla(names, rows, huecos=(), etiqueta="Vuelta"):
    """Tabla de seguimiento como texto. `huecos` = pares (fila, columna) que salen como ___."""
    header = [etiqueta] + list(names)
    body = []
    for i, r in enumerate(rows):
        fila = ["Inicio" if i == 0 else str(i)]
        for c, v in enumerate(r):
            fila.append("___" if (i, c) in huecos else V(v))
        body.append(fila)
    todo = [header] + body
    w = [max(len(f[c]) for f in todo) for c in range(len(header))]
    lines = [" | ".join(x.ljust(n) for x, n in zip(f, w)).rstrip() for f in todo]
    lines.insert(1, "-+-".join("-" * n for n in w))
    return "\n".join(lines)


# ---------------------------------------------------------------- ejercicios
def _barajar(items, answer, seed):
    rng = random.Random(seed)
    idx = list(range(len(items)))
    rng.shuffle(idx)
    return [items[i] for i in idx], idx.index(answer)


def mc(q, options, answer, code=None, out=None, stdin="", same=False):
    assert 2 <= len(options) <= 4 and len(set(options)) == len(options), options
    assert 0 <= answer < len(options)
    if code is not None and out is not None:
        got = run(code, stdin)
        assert got == out, (code, got, out)
        if same:
            assert options[answer] == out, (options[answer], out)
    opts, ans = _barajar(options, answer, q + (code or "") + "".join(options))
    e = {"type": "multiple_choice", "question": q}
    if code:
        e["code"] = code
    e["options"] = opts
    e["answer"] = ans
    return e


def fill(q, template, tokens, answers, out=None, stdin=""):
    parts = template.split("___")
    assert len(parts) - 1 == len(answers), (len(parts) - 1, answers)
    assert len(set(tokens)) == len(tokens) and all(a in tokens for a in answers), tokens
    assert len(set(answers)) == len(answers), "respuestas repetidas"
    if out is not None:
        code = parts[0] + "".join(a + p for a, p in zip(answers, parts[1:]))
        got = run(code, stdin)
        assert got == out, (code, got, out)
    toks, _ = _barajar(tokens, 0, q + "".join(tokens))
    return {"type": "fill_blank", "question": q, "template": template, "tokens": toks, "answers": answers}


def order(q, lines, out, stdin="", prefix="", suffix=""):
    """`prefix`/`suffix` solo se usan para comprobar (no se muestran como líneas)."""
    def build(ls):
        return "\n".join(([prefix] if prefix else []) + list(ls) + ([suffix] if suffix else []))
    assert run(build(lines), stdin) == out, (run(build(lines), stdin), out)
    assert len(lines) <= 8, "demasiadas permutaciones"
    good = 0
    for p in set(itertools.permutations(lines)):
        try:
            if run(build(p), stdin) == out:
                good += 1
        except Exception:
            pass
    assert good == 1, ("el orden no es único", lines, good)
    return {"type": "order_lines", "question": q, "lines": lines}


def ejemplo(code, stdin="", antes="Muestra:"):
    out = run(code, stdin)
    return "```\n%s\n```\n\n%s\n\n```\n%s\n```" % (code, antes, out)


def T(*parts):
    return "\n\n".join(parts)


def guardar(lessons, first):
    out = sys.argv[1]
    for i, les in enumerate(lessons, first):
        assert les["id"] == "logica-%02d" % i, les["id"]
        assert 3 <= len(les["exercises"]) <= 5
        path = os.path.join(out, "leccion-%02d.json" % i)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(les, f, ensure_ascii=False, indent=2)
            f.write("\n")
        print("ok", path)
