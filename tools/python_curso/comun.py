"""Utilidades para redactar y VERIFICAR las lecciones de Python (6 en adelante).

Cada bloque_*.py llama a leccion(); se verifica cada ejercicio ejecutándolo y se
escribe assets/content/python/leccion-NN.json.
  P  predecir/seguir código (opción múltiple)   C  pregunta de concepto
  F  completar: los huecos se marcan [[así]]    O  ordenar líneas
  W  escribir código                            X  corregir el error
Con ejecuta=False (librerías que no están disponibles) solo se comprueba la sintaxis.
"""
import contextlib, io, itertools, json, os, random, re, signal, sys, tempfile

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DESTINO = os.path.join(RAIZ, "assets", "content", "python")
NOTAS = os.path.join(RAIZ, "tools", "python_curso", "notas.json")


class _Lento(BaseException):
    pass


def _alarma(*_):
    raise _Lento()


signal.signal(signal.SIGALRM, _alarma)


def _correr(codigo, entradas=(), carpeta=None, archivos=None):
    """Ejecuta como lo hace la app (worker.js). Devuelve (ok, salida)."""
    salida, cola = io.StringIO(), list(entradas)

    def _input(prompt=""):
        salida.write(str(prompt))
        if not cola:
            raise EOFError("faltan datos")
        return cola.pop(0)

    anterior = os.getcwd()
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(carpeta or tmp)
        propios = set(sys.modules)
        for nombre, texto in (archivos or {}).items():
            os.makedirs(os.path.dirname(nombre) or ".", exist_ok=True)
            with open(nombre, "w", encoding="utf-8") as f:
                f.write(texto)
        sys.path.insert(0, os.getcwd())
        sys.dont_write_bytecode = True
        signal.alarm(30)
        try:
            with contextlib.redirect_stdout(salida):
                exec(compile(codigo, "<programa>", "exec"), {"__name__": "__main__", "input": _input})
            return True, salida.getvalue().strip()
        except (Exception, SystemExit, _Lento) as e:
            return False, f"{type(e).__name__}: {e}"
        finally:
            signal.alarm(0)
            sys.path.remove(os.getcwd())
            if archivos:
                for m in set(sys.modules) - propios:
                    del sys.modules[m]
                sys.path_importer_cache.clear()
            os.chdir(anterior)


def _exigir(codigo, salida, entradas=(), archivos=None):
    ok, got = _correr(codigo, entradas, archivos=archivos)
    assert ok and got == salida.strip(), f"\n--- código:\n{codigo}\n--- esperado: {salida!r}\n--- obtenido: {got!r}"


def P(pregunta, codigo, correcta, *otras, salida=None, entradas=(), ejecuta=True, archivos=None):
    if ejecuta:
        _exigir(codigo, correcta if salida is None else salida, entradas, archivos)
    else:
        compile(codigo, "<p>", "exec")
    return {"type": "multiple_choice", "question": pregunta, "code": codigo, "_op": [correcta, *otras]}


def C(pregunta, correcta, *otras, codigo=None):
    e = {"type": "multiple_choice", "question": pregunta, "_op": [correcta, *otras]}
    if codigo:
        e["code"] = codigo
    return e


def F(pregunta, marcado, distractores, salida=None, entradas=(), ejecuta=True):
    respuestas = re.findall(r"\[\[(.*?)\]\]", marcado)
    assert respuestas, marcado
    plantilla = re.sub(r"\[\[.*?\]\]", "___", marcado)
    completo = re.sub(r"\[\[(.*?)\]\]", r"\1", marcado)
    assert not set(distractores) & set(respuestas), (distractores, respuestas)
    if ejecuta:
        assert salida is not None, marcado
        _exigir(completo, salida, entradas)
    else:
        compile(completo, "<f>", "exec")
    return {"type": "fill_blank", "question": pregunta, "template": plantilla,
            "tokens": respuestas + list(distractores), "answers": respuestas}


def O(pregunta, lineas, salida=None, entradas=(), ejecuta=True):
    lineas = lineas.strip("\n").split("\n") if isinstance(lineas, str) else lineas
    assert 2 <= len(lineas) <= 6 and all(l.strip() for l in lineas), lineas
    if ejecuta:
        assert salida is not None, lineas
        _exigir("\n".join(lineas), salida, entradas)
        validos = set()
        for p in itertools.permutations(lineas):
            ok, got = _correr("\n".join(p), entradas)
            if ok and got == salida.strip():
                validos.add(p)
        assert len(validos) == 1, ("orden no único", sorted(validos))
    else:
        compile("\n".join(lineas), "<o>", "exec")
    return {"type": "order_lines", "question": pregunta, "lines": lineas}


def W(pregunta, soluciones, pruebas, pista=None, base=None):
    soluciones = [soluciones] if isinstance(soluciones, str) else soluciones
    soluciones = [s.strip("\n") for s in soluciones]
    tests = [{"input": list(i), "output": o} for i, o in pruebas]
    for s in soluciones:
        for t in tests:
            with tempfile.TemporaryDirectory() as d:  # dos veces: en la app los archivos persisten
                for _ in range(2):
                    ok, got = _correr(s, t["input"], d)
                    assert ok and got == t["output"].strip(), (s, t, got)
    e = {"type": "write_code", "question": pregunta, "language": "python"}
    if base:
        e["starter"] = base
    e["tests"], e["solutions"] = tests, soluciones
    if pista:
        e["hint"] = pista
    return e


def X(pregunta, roto, arreglado, pruebas, pista=None):
    """Corregir el error: el código inicial debe fallar en algún ejemplo."""
    fallos = 0
    for i, o in pruebas:
        ok, got = _correr(roto.strip("\n"), i)
        fallos += not (ok and got == o.strip())
    assert fallos, ("el código roto ya funciona", roto)
    return W(pregunta, arreglado, pruebas, pista, base=roto.strip("\n"))


def leccion(n, titulo, teoria, ejercicios, ensena, retoma):
    assert len(ejercicios) == 5, (n, len(ejercicios))
    teoria = teoria.strip()
    assert teoria.count("```") % 2 == 0, n
    for i, parte in enumerate(teoria.split("```")):
        assert i % 2 or parte.count("`") % 2 == 0, (n, "acento grave suelto", parte)
    azar = random.Random(n)
    for k, e in enumerate(ejercicios):
        if "_op" in e:
            ops = e.pop("_op")
            assert len(set(ops)) == len(ops) >= 3, (n, ops)
            orden = ops[:]
            azar.shuffle(orden)
            e["options"], e["answer"] = orden, orden.index(ops[0])
        if "tokens" in e:
            azar.shuffle(e["tokens"])
    os.makedirs(DESTINO, exist_ok=True)
    datos = {"id": f"python-{n:02d}", "title": titulo, "theory": teoria, "exercises": ejercicios}
    with open(os.path.join(DESTINO, f"leccion-{n:02d}.json"), "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=2)
        f.write("\n")
    notas = json.load(open(NOTAS, encoding="utf-8")) if os.path.exists(NOTAS) else {}
    notas[datos["id"]] = [ensena, retoma]
    with open(NOTAS, "w", encoding="utf-8") as f:
        json.dump(dict(sorted(notas.items())), f, ensure_ascii=False, indent=1)
    print("ok", n, titulo)
