"""Utilidades para redactar y VERIFICAR las lecciones de PHP.

Cada bloque_*.py llama a leccion(); cada ejercicio se EJECUTA con PHP real (el binario `php`
del sistema, 8.x) y se escribe assets/content/php/leccion-NN.json.

  P  predecir la salida (opción múltiple)   C  pregunta de concepto
  F  completar: los huecos se marcan {{así}}   O  ordenar líneas
  W  escribir código                        X  corregir el error

Convenciones (documentadas en docs/FORMATO-LECCIONES.md):
- El código de los ejercicios es el CUERPO del programa: la etiqueta `<?php` se antepone sola
  (aquí y, en el futuro, en la app). Solo las lecciones sobre la etiqueta o sobre HTML usan
  etiqueta=False y escriben el archivo completo.
- La entrada es STDIN: cada línea de `entradas` termina con salto de línea, como al pulsar Enter.
- Cualquier Warning, Notice, Deprecated o error fatal en la salida hace fallar la verificación
  (salvo en mostrar(), que existe para enseñar el mensaje real de un error).
- Los huecos usan {{ }} y no [[ ]] porque los arreglos de PHP se escriben con [[1, 2], [3]].
"""
import itertools, json, os, random, re, subprocess, tempfile

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DESTINO = os.path.join(RAIZ, "assets", "content", "php")
NOTAS = os.path.join(RAIZ, "tools", "php_curso", "notas.json")

PHP = os.environ.get("PHP_BIN", "php")
OPCIONES = ["-d", "display_errors=1", "-d", "html_errors=0", "-d", "log_errors=0",
            "-d", "error_reporting=-1", "-d", "memory_limit=128M", "-d", "max_execution_time=2", "-d", "date.timezone=UTC"]
ERRORES = re.compile(r"(Warning|Notice|Deprecated|Fatal error|Parse error): ")
NOMBRE = "programa.php"


def _correr(codigo, entradas=(), etiqueta=True, archivos=None, permitir_errores=False,
            carpeta=None, argumentos=()):
    """Ejecuta como lo hará la app. Devuelve (ok, salida)."""
    texto = ("<?php\n" + codigo) if etiqueta else codigo
    with tempfile.TemporaryDirectory() as tmp:
        base = carpeta or tmp
        for nombre, contenido in (archivos or {}).items():
            ruta = os.path.join(base, nombre)
            os.makedirs(os.path.dirname(ruta), exist_ok=True)
            with open(ruta, "w", encoding="utf-8") as f:
                f.write(contenido)
        ruta = os.path.join(base, NOMBRE)
        with open(ruta, "w", encoding="utf-8") as f:
            f.write(texto)
        entrada = "".join(l + "\n" for l in entradas)
        try:
            r = subprocess.run([PHP, *OPCIONES, NOMBRE, *argumentos], cwd=base, input=entrada,
                               capture_output=True, text=True, timeout=10)
        except subprocess.TimeoutExpired:
            return False, "TIMEOUT"
        salida = r.stdout.replace(os.path.join(base, NOMBRE), "/ruta/" + NOMBRE)
        salida = salida.replace(base, "/ruta")
        if not permitir_errores and (r.returncode != 0 or ERRORES.search(salida)):
            return False, salida.strip()
        return True, _limpiar(salida)


def _limpiar(s):
    """Quita espacios al final de cada línea y líneas vacías en los extremos."""
    return "\n".join(l.rstrip() for l in s.strip("\n").split("\n")).strip()


def _exigir(codigo, salida, entradas=(), etiqueta=True, archivos=None):
    ok, got = _correr(codigo, entradas, etiqueta, archivos)
    assert ok and got == _limpiar(salida), \
        f"\n--- código:\n{codigo}\n--- esperado: {salida!r}\n--- obtenido: {got!r}"


def mostrar(codigo, entradas=(), etiqueta=True, archivos=None):
    """Salida REAL de un programa, aunque falle (para copiar mensajes de error a la teoría)."""
    return _correr(codigo, entradas, etiqueta, archivos, permitir_errores=True)[1]


def ej(codigo, salida, entradas=(), etiqueta=True, archivos=None):
    """Comprueba un ejemplo de la teoría: debe imprimir exactamente `salida`."""
    _exigir(codigo.strip("\n"), salida, entradas, etiqueta, archivos)


def ej_error(codigo, fragmento, entradas=(), etiqueta=True):
    """Comprueba que el ejemplo da un error y que el mensaje REAL contiene `fragmento`."""
    out = mostrar(codigo.strip("\n"), entradas, etiqueta)
    assert ERRORES.search(out) and fragmento in out, (codigo, fragmento, out)


def P(pregunta, codigo, correcta, *otras, salida=None, entradas=(), etiqueta=True):
    codigo = codigo.strip("\n")
    _exigir(codigo, correcta if salida is None else salida, entradas, etiqueta)
    return {"type": "multiple_choice", "question": pregunta, "code": codigo,
            "_op": [correcta, *otras]}


def C(pregunta, correcta, *otras, codigo=None):
    e = {"type": "multiple_choice", "question": pregunta, "_op": [correcta, *otras]}
    if codigo:
        e["code"] = codigo
    return e


def F(pregunta, marcado, distractores, salida, entradas=(), etiqueta=True):
    marcado = marcado.strip("\n")
    respuestas = re.findall(r"\{\{(.*?)\}\}", marcado, flags=re.S)
    assert respuestas, marcado
    plantilla = re.sub(r"\{\{.*?\}\}", "___", marcado, flags=re.S)
    completo = re.sub(r"\{\{(.*?)\}\}", r"\1", marcado, flags=re.S)
    assert not set(distractores) & set(respuestas), (distractores, respuestas)
    _exigir(completo, salida, entradas, etiqueta)
    return {"type": "fill_blank", "question": pregunta, "template": plantilla,
            "tokens": respuestas + list(distractores), "answers": respuestas}


def O(pregunta, lineas, salida, entradas=(), etiqueta=True, mas=(), despues="", antes=""):
    """Ordenar líneas. `mas` = otros casos [(entradas, salida), ...]: el orden correcto debe ser
    el ÚNICO que pasa todos los casos (así se descubre si dos órdenes distintos serían válidos)."""
    lineas = lineas.strip("\n").split("\n") if isinstance(lineas, str) else lineas
    assert 2 <= len(lineas) <= 6 and all(l.strip() for l in lineas), lineas
    casos = [(entradas, salida), *mas]
    union = lambda ls: ((antes + "\n") if antes else "") + "\n".join(ls) + (("\n" + despues) if despues else "")
    for en, sa in casos:
        _exigir(union(lineas), sa, en, etiqueta)
    validos = set()
    for p in itertools.permutations(lineas):
        if all((lambda r: r[0] and r[1] == _limpiar(sa))(_correr(union(p), en, etiqueta))
               for en, sa in casos):
            validos.add(p)
    assert len(validos) == 1, ("orden no único", sorted(validos))
    return {"type": "order_lines", "question": pregunta, "lines": lineas}


def W(pregunta, soluciones, pruebas, pista=None, base=None, etiqueta=True):
    soluciones = [soluciones] if isinstance(soluciones, str) else soluciones
    soluciones = [s.strip("\n") for s in soluciones]
    tests = [{"input": list(i), "output": o} for i, o in pruebas]
    for s in soluciones:
        for t in tests:
            ok, got = _correr(s, t["input"], etiqueta)
            assert ok and got == _limpiar(t["output"]), (s, t, got)
    e = {"type": "write_code", "question": pregunta, "language": "php"}
    if base:
        e["starter"] = base
    e["tests"], e["solutions"] = tests, soluciones
    if pista:
        e["hint"] = pista
    return e


def X(pregunta, roto, arreglado, pruebas, pista=None, etiqueta=True):
    """Corregir el error: el código inicial debe fallar en algún ejemplo."""
    fallos = 0
    for i, o in pruebas:
        ok, got = _correr(roto.strip("\n"), i, etiqueta)
        fallos += not (ok and got == _limpiar(o))
    assert fallos, ("el código roto ya funciona", roto)
    return W(pregunta, arreglado, pruebas, pista, base=roto.strip("\n"), etiqueta=etiqueta)


def leccion(n, titulo, teoria, ejercicios, ensena, retoma):
    assert len(ejercicios) == 5, (n, len(ejercicios))
    teoria = teoria.strip()
    assert teoria.count("```") % 2 == 0, n
    for i, parte in enumerate(teoria.split("```")):
        assert i % 2 or parte.count("`") % 2 == 0, (n, "acento grave suelto", parte)
    azar = random.Random(n)
    for e in ejercicios:
        if "_op" in e:
            ops = e.pop("_op")
            assert len(set(ops)) == len(ops) >= 3, (n, ops)
            orden = ops[:]
            azar.shuffle(orden)
            e["options"], e["answer"] = orden, orden.index(ops[0])
        if "tokens" in e:
            azar.shuffle(e["tokens"])
    os.makedirs(DESTINO, exist_ok=True)
    datos = {"id": f"php-{n:02d}", "title": titulo, "theory": teoria, "exercises": ejercicios}
    with open(os.path.join(DESTINO, f"leccion-{n:02d}.json"), "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=2)
        f.write("\n")
    notas = json.load(open(NOTAS, encoding="utf-8")) if os.path.exists(NOTAS) else {}
    notas[datos["id"]] = [ensena, retoma]
    with open(NOTAS, "w", encoding="utf-8") as f:
        json.dump(dict(sorted(notas.items())), f, ensure_ascii=False, indent=1)
    print("ok", n, titulo)


# ----------------------------------------------------------------------------- web
import http.client, socket, time, shutil


class Resp:
    def __init__(self, estado, cabeceras, cuerpo):
        self.estado, self.cabeceras, self.cuerpo = estado, cabeceras, cuerpo

    def __repr__(self):
        return f"Resp({self.estado}, {self.cabeceras}, {self.cuerpo!r})"


def web(archivos, peticiones, cookies=True, router=None, docroot=None):
    """Levanta `php -S` con `archivos` {ruta: contenido}, hace las `peticiones` en orden y
    devuelve una lista de Resp. Cada petición: (metodo, ruta) o (metodo, ruta, datos_dict).
    No sigue redirecciones (para poder verlas) y guarda las cookies entre peticiones."""
    import urllib.parse
    with tempfile.TemporaryDirectory() as tmp:
        for nombre, contenido in archivos.items():
            ruta = os.path.join(tmp, nombre)
            os.makedirs(os.path.dirname(ruta), exist_ok=True)
            with open(ruta, "w", encoding="utf-8") as f:
                f.write(contenido)
        with socket.socket() as sk:
            sk.bind(("127.0.0.1", 0))
            puerto = sk.getsockname()[1]
        proc = subprocess.Popen([PHP, *OPCIONES, "-d", "output_buffering=0", "-S", f"127.0.0.1:{puerto}", "-t", os.path.join(tmp, docroot) if docroot else tmp,
                                *([router] if router else [])],
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, cwd=tmp)
        try:
            for _ in range(100):
                try:
                    socket.create_connection(("127.0.0.1", puerto), 0.2).close()
                    break
                except OSError:
                    time.sleep(0.05)
            jar, salida = {}, []
            for p in peticiones:
                metodo, ruta = p[0], p[1]
                datos = p[2] if len(p) > 2 else None
                if callable(datos):
                    datos = datos(salida)
                cab = (p[3](salida) if callable(p[3]) else dict(p[3])) if len(p) > 3 else {}
                if cookies and jar:
                    cab["Cookie"] = "; ".join(f"{k}={v}" for k, v in jar.items())
                cuerpo = None
                if isinstance(datos, (str, bytes)):
                    cuerpo = datos.encode("utf-8") if isinstance(datos, str) else datos
                elif datos is not None:
                    cuerpo = urllib.parse.urlencode(datos)
                    cab.setdefault("Content-Type", "application/x-www-form-urlencoded")
                con = http.client.HTTPConnection("127.0.0.1", puerto, timeout=10)
                con.request(metodo, ruta, body=cuerpo, headers=cab)
                r = con.getresponse()
                texto = r.read().decode("utf-8", "replace")
                cabeceras = {}
                for k, v in r.getheaders():
                    cabeceras.setdefault(k.lower(), []).append(v)
                    if k.lower() == "set-cookie":
                        nombre, _, resto = v.partition("=")
                        valor = resto.split(";")[0]
                        if "max-age=0" in v.lower() or "expires=thu, 01 jan 1970" in v.lower():
                            jar.pop(nombre, None)
                        else:
                            jar[nombre] = valor
                con.close()
                salida.append(Resp(r.status, cabeceras, texto))
            return salida
        finally:
            proc.kill()
            proc.wait()


def ej_web(archivos, peticiones, esperado, cookies=True, router=None, docroot=None):
    """`esperado`: lista con, por petición, el cuerpo exacto (str) o una función(Resp)->bool."""
    rs = web(archivos, peticiones, cookies, router, docroot)
    assert len(rs) == len(esperado)
    for r, e in zip(rs, esperado):
        if callable(e):
            assert e(r), r
        else:
            assert r.cuerpo.strip() == e.strip(), (r.cuerpo, e)


def cmd(archivos, comandos, env=None, carpeta_fija="/proyecto"):
    """Ejecuta comandos de consola (bash) en una carpeta temporal con `archivos`.
    Devuelve [(codigo_de_salida, salida_combinada), ...]. La ruta temporal se muestra como /proyecto."""
    ent = dict(os.environ, COMPOSER_ALLOW_SUPERUSER="1", COMPOSER_NO_INTERACTION="1", COMPOSER_HOME="/tmp/composer-home")
    ent.update(env or {})
    with tempfile.TemporaryDirectory() as tmp:
        for nombre, contenido in archivos.items():
            ruta = os.path.join(tmp, nombre)
            os.makedirs(os.path.dirname(ruta), exist_ok=True)
            with open(ruta, "w", encoding="utf-8") as f:
                f.write(contenido)
        resultados = []
        for c in comandos:
            r = subprocess.run(["bash", "-c", c], cwd=tmp, capture_output=True, text=True, timeout=120, env=ent)
            resultados.append((r.returncode, (r.stdout + r.stderr).replace(tmp, carpeta_fija).strip()))
        return resultados


def ej_cliente(archivos, codigo, salida, entradas=()):
    """Levanta `php -S` con `archivos` y ejecuta un programa cliente (cuerpo PHP) en el que
    {URL} se reemplaza por la dirección del servidor. Compara la salida."""
    with tempfile.TemporaryDirectory() as tmp:
        for nombre, contenido in archivos.items():
            ruta = os.path.join(tmp, nombre)
            os.makedirs(os.path.dirname(ruta), exist_ok=True)
            with open(ruta, "w", encoding="utf-8") as f:
                f.write(contenido)
        with socket.socket() as sk:
            sk.bind(("127.0.0.1", 0))
            puerto = sk.getsockname()[1]
        proc = subprocess.Popen([PHP, *OPCIONES, "-d", "output_buffering=0", "-S", f"127.0.0.1:{puerto}", "-t", tmp],
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, cwd=tmp)
        try:
            for _ in range(100):
                try:
                    socket.create_connection(("127.0.0.1", puerto), 0.2).close()
                    break
                except OSError:
                    time.sleep(0.05)
            codigo = codigo.replace("{URL}", f"http://127.0.0.1:{puerto}")
            ok, got = _correr(codigo.strip("\n"), entradas)
            assert ok and got == _limpiar(salida), (codigo, salida, got)
        finally:
            proc.kill()
            proc.wait()
