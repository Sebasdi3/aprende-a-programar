"""Utilidades para las lecciones del curso de SQL (PostgreSQL y MySQL).

Todo lo que una lección muestra o pide se EJECUTA de verdad en los dos motores
reales (PostgreSQL 16 y MySQL 8.0):

  * Los ejemplos de la teoría (`ej`, `ej_error`) se ejecutan y su resultado es
    el que devolvió el motor.
  * Cada ejercicio de «predecir» se compara con lo que devuelve el motor.
  * Cada ejercicio de «completar» y cada solución de «escribir» se ejecutan:
    todas las soluciones de un ejercicio deben dar el MISMO resultado (o dejar
    las tablas en el mismo estado).
  * Los ejercicios de «ordenar» prueban todas las permutaciones: el orden
    correcto debe ser único.
  * Si un ejercicio dice que la sintaxis es igual en los dos motores
    (`ambos=True`, por defecto), la solución también se ejecuta en el otro.

Las lecciones alternan el motor de práctica: las impares usan PostgreSQL y las
pares MySQL (la teoría explica siempre los dos).

Se necesita un servidor de cada motor; `tools/sql_curso/verificar.sh` los
arranca en carpetas temporales y ejecuta los bloques. Uso:

    tools/sql_curso/verificar.sh            # genera y verifica todo
"""
import datetime, decimal, hashlib, itertools, json, os, random, re, sys

import psycopg2
import pymysql

OUT = sys.argv[1] if len(sys.argv) > 1 else None

PG_SOCK = os.environ.get("PG_SOCK", "/tmp")
PG_PORT = int(os.environ.get("PG_PORT", "54329"))
MY_SOCK = os.environ.get("MY_SOCK", "/tmp/mysql-curso.sock")

NOMBRE_MOTOR = {"pg": "PostgreSQL", "my": "MySQL"}
OTRO = {"pg": "my", "my": "pg"}

# ------------------------------------------------------------ base «tienda»
# Sintaxis común a los dos motores. Sin claves foráneas: se agregan en la
# lección 10 (ALTER TABLE ... ADD FOREIGN KEY).
BASE = """
CREATE TABLE clientes (
  id INT PRIMARY KEY,
  nombre VARCHAR(40) NOT NULL,
  ciudad VARCHAR(30) NOT NULL,
  correo VARCHAR(60),
  fecha_registro DATE NOT NULL
);
CREATE TABLE productos (
  id INT PRIMARY KEY,
  nombre VARCHAR(40) NOT NULL,
  categoria VARCHAR(30) NOT NULL,
  precio NUMERIC(10,2) NOT NULL,
  stock INT NOT NULL
);
CREATE TABLE pedidos (
  id INT PRIMARY KEY,
  cliente_id INT NOT NULL,
  fecha DATE NOT NULL,
  estado VARCHAR(20) NOT NULL
);
CREATE TABLE detalle_pedido (
  pedido_id INT NOT NULL,
  producto_id INT NOT NULL,
  cantidad INT NOT NULL,
  PRIMARY KEY (pedido_id, producto_id)
);
INSERT INTO clientes VALUES
 (1, 'Ana Gómez', 'Bogotá', 'ana@correo.com', '2025-01-15'),
 (2, 'Luis Pérez', 'Medellín', 'luis@correo.com', '2025-02-03'),
 (3, 'María Ruiz', 'Bogotá', NULL, '2025-03-10'),
 (4, 'Carlos Díaz', 'Cali', 'carlos@correo.com', '2025-03-22'),
 (5, 'Sofía Torres', 'Medellín', NULL, '2025-05-30'),
 (6, 'Pedro Nieto', 'Barranquilla', 'pedro@correo.com', '2026-01-08');
INSERT INTO productos VALUES
 (1, 'Teclado', 'Tecnología', 25.00, 40),
 (2, 'Mouse', 'Tecnología', 12.50, 85),
 (3, 'Monitor', 'Tecnología', 180.00, 12),
 (4, 'Cuaderno', 'Papelería', 3.20, 200),
 (5, 'Lápiz', 'Papelería', 0.80, 500),
 (6, 'Silla', 'Muebles', 95.00, 0),
 (7, 'Escritorio', 'Muebles', 140.00, 7),
 (8, 'Audífonos', 'Tecnología', 35.00, 25);
INSERT INTO pedidos VALUES
 (1, 1, '2026-01-10', 'entregado'),
 (2, 1, '2026-02-14', 'entregado'),
 (3, 2, '2026-02-20', 'enviado'),
 (4, 3, '2026-03-05', 'pendiente'),
 (5, 4, '2026-03-18', 'entregado'),
 (6, 2, '2026-04-02', 'pendiente'),
 (7, 5, '2026-04-15', 'cancelado');
INSERT INTO detalle_pedido VALUES
 (1, 1, 2), (1, 2, 1), (2, 3, 1), (3, 4, 10), (3, 5, 20), (4, 6, 1),
 (5, 1, 1), (5, 8, 2), (6, 7, 1), (6, 2, 3), (7, 3, 1);
"""

# ------------------------------------------------------------ separar sentencias
def dividir(sql):
    """Separa un script en sentencias por ';' (respeta textos y comentarios)."""
    out, buf, i, n = [], [], 0, len(sql)
    while i < n:
        c = sql[i]
        if c == "'":
            j = i + 1
            while j < n:
                if sql[j] == "'" and j + 1 < n and sql[j + 1] == "'":
                    j += 2
                    continue
                if sql[j] == "'":
                    break
                j += 1
            buf.append(sql[i:j + 1]); i = j + 1
        elif sql.startswith("--", i):
            j = sql.find("\n", i)
            j = n if j < 0 else j
            i = j
        elif sql.startswith("/*", i):
            j = sql.find("*/", i)
            i = n if j < 0 else j + 2
        elif c == ";":
            s = "".join(buf).strip()
            if s:
                out.append(s)
            buf = []; i += 1
        else:
            buf.append(c); i += 1
    s = "".join(buf).strip()
    if s:
        out.append(s)
    return out

# ------------------------------------------------------------ conexiones
_conn = {}

def _admin_pg():
    c = psycopg2.connect(host=PG_SOCK, port=PG_PORT, user="postgres", dbname="postgres")
    c.autocommit = True
    return c

def _pg_conn(db):
    c = psycopg2.connect(host=PG_SOCK, port=PG_PORT, user="postgres", dbname=db)
    c.autocommit = True
    return c

def _my_conn(db=None):
    c = pymysql.connect(unix_socket=MY_SOCK, user="root", database=db, charset="utf8mb4", autocommit=True)
    return c

def _cargar_base_my():
    a = _my_conn()
    cur = a.cursor()
    cur.execute("DROP DATABASE IF EXISTS tienda")
    cur.execute("CREATE DATABASE tienda")
    cur.execute("USE tienda")
    for s in dividir(BASE):
        cur.execute(s)
    a.close()

def _preparar():
    # PostgreSQL: tienda_base (plantilla) y tienda (copia de trabajo)
    a = _admin_pg()
    cur = a.cursor()
    cur.execute("DROP DATABASE IF EXISTS tienda")
    cur.execute("DROP DATABASE IF EXISTS tienda_base")
    cur.execute("CREATE DATABASE tienda_base")
    b = _pg_conn("tienda_base")
    cb = b.cursor()
    for s in dividir(BASE):
        cb.execute(s)
    b.close()
    cur.execute("CREATE DATABASE tienda TEMPLATE tienda_base")
    a.close()
    _cargar_base_my()
    _conn["pg"] = _pg_conn("tienda")
    _conn["my"] = _my_conn("tienda")

def reiniciar(motor):
    if motor == "pg":
        _conn["pg"].close()
        a = _admin_pg(); cur = a.cursor()
        cur.execute("DROP DATABASE IF EXISTS tienda WITH (FORCE)")
        cur.execute("CREATE DATABASE tienda TEMPLATE tienda_base")
        a.close()
        _conn["pg"] = _pg_conn("tienda")
    else:
        _conn["my"].close()
        _cargar_base_my()
        _conn["my"] = _my_conn("tienda")

_TCL = re.compile(r"\b(commit|begin|start\s+transaction|savepoint|rollback|release)\b", re.I)
_DDL = re.compile(r"\b(create|alter|drop|rename|truncate)\b", re.I)

def _necesita_reinicio(motor, sql):
    if _TCL.search(sql):
        return True
    return motor == "my" and bool(_DDL.search(sql))

# ------------------------------------------------------------ resultados
class Res:
    def __init__(self):
        self.cols, self.filas, self.error, self.hubo_filas = [], [], None, False
        self.todos = []          # (cols, filas) de cada sentencia que devolvió filas
        self.afectadas = None

def _fila_pg(v):
    return v

def correr(motor, sql):
    """Ejecuta el script en un estado limpio de la base `tienda` y lo deshace."""
    if not _conn:
        _preparar()
    c = _conn[motor]
    cur = c.cursor()
    r = Res()
    reinicio = _necesita_reinicio(motor, sql)
    if not reinicio:
        cur.execute("BEGIN" if motor == "pg" else "START TRANSACTION")
    try:
        for s in dividir(sql):
            cur.execute(s)
            r.afectadas = cur.rowcount
            if cur.description:
                r.cols = [d[0] for d in cur.description]
                r.filas = [tuple(f) for f in cur.fetchall()]
                r.hubo_filas = True
                r.todos.append((r.cols, r.filas))
    except Exception as e:                       # el error es parte del resultado
        r.error = _texto_error(motor, e)
    finally:
        try:
            if not reinicio:
                cur.execute("ROLLBACK")
        except Exception:
            reinicio = True
        if reinicio:
            reiniciar(motor)
    return r

def _texto_error(motor, e):
    if motor == "pg":
        msg = (getattr(e, "pgerror", None) or str(e)).strip().split("\n")[0]
        msg = re.sub(r"^ERROR:\s*", "", msg)
        return "ERROR:  " + msg
    a = e.args
    if len(a) >= 2:
        return f"ERROR {a[0]}: {a[1]}"
    return "ERROR: " + str(e)

def canon(v):
    if v is None:
        return "NULL"
    if isinstance(v, bool):
        return str(int(v))
    if isinstance(v, decimal.Decimal):
        d = v.normalize()
        s = format(d, "f")
        return s
    if isinstance(v, float):
        return format(decimal.Decimal(repr(round(v, 6))).normalize(), "f")
    if isinstance(v, (datetime.datetime, datetime.date, datetime.time)):
        return v.isoformat(sep=" ") if isinstance(v, datetime.datetime) else v.isoformat()
    if isinstance(v, datetime.timedelta):
        return str(v)
    if isinstance(v, (bytes, bytearray, memoryview)):
        return bytes(v).decode("utf8", "replace")
    if isinstance(v, (list, dict)):
        return json.dumps(v, ensure_ascii=False, sort_keys=True)
    return str(v)

def mostrar(v):
    """Cómo se ve un valor en las tablas del curso."""
    if v is None:
        return "NULL"
    if isinstance(v, decimal.Decimal):
        return str(v)
    if isinstance(v, bool):
        return "t" if v else "f"
    if isinstance(v, float):
        return repr(v)
    return canon(v) if not isinstance(v, str) else v

def tabla(cols, filas, pie=True):
    cols = [str(c) for c in cols]
    cuerpo = [[mostrar(v) for v in f] for f in filas]
    anchos = [max([len(c)] + [len(f[i]) for f in cuerpo]) for i, c in enumerate(cols)]
    lin = lambda xs: " | ".join(x.ljust(w) for x, w in zip(xs, anchos)).rstrip()
    sep = "-+-".join("-" * w for w in anchos)
    out = [lin(cols), sep] + [lin(f) for f in cuerpo]
    if pie:
        out.append(f"({len(filas)} fila{'' if len(filas) == 1 else 's'})")
    return "\n".join(out)

def firma(r, ordenado, con_nombres=False):
    if r.error:
        return ("ERROR", r.error)
    filas = [tuple(canon(v) for v in f) for f in r.filas]
    if not ordenado:
        filas = sorted(filas)
    return ((tuple(c.lower() for c in r.cols) if con_nombres else None), tuple(filas))

def _ordenado(sql):
    return bool(re.search(r"\border\s+by\b", sql, re.I))

# ------------------------------------------------------------ normalizador (igual al de lib/data/code_matcher.dart)
_TOK = re.compile(r"'(?:[^']|'')*'|\"[^\"]*\"|`[^`]*`|--[^\n]*|/\*[\s\S]*?\*/")

def norm_sql(code):
    lits = []
    def sub(m):
        t = m.group(0)
        if t.startswith("--") or t.startswith("/*"):
            return " "
        lits.append(t)
        return f"\ue000{len(lits) - 1}\ue001"
    s = _TOK.sub(sub, code.replace("\r", ""))
    s = s.lower()
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"\s*([=<>!,()+\-*/%;.|])\s*", r"\1", s)
    s = s.replace("!=", "<>").strip()
    s = re.sub(r";+$", "", s).strip()
    return re.sub("\ue000(\\d+)\ue001", lambda m: lits[int(m.group(1))], s)

# ------------------------------------------------------------ teoría
def P(*partes):
    """Une párrafos y bloques con una línea en blanco."""
    return "\n\n".join(p.strip("\n") for p in partes)

def codigo(sql):
    return "```\n" + sql.strip("\n") + "\n```"

def ej(sql, motor="pg", resultado=True, titulo="Resultado:", pie=True, etiq=False):
    """Bloque de código SQL con el resultado REAL del motor. `etiq=True` antepone
    «En PostgreSQL:» / «En MySQL:» (para comparar los dos motores)."""
    r = correr(motor, sql)
    assert not r.error, f"ej() falló en {motor}: {r.error}\n{sql}"
    out = (f"En {NOMBRE_MOTOR[motor]}:\n\n" if etiq else "") + codigo(sql)
    if resultado and r.hubo_filas:
        out += "\n\n" + titulo + "\n\n" + codigo(tabla(r.cols, r.filas, pie))
    return out

def ej_error(sql, motor="pg", titulo="Error:", etiq=False, ver=None):
    r = correr(motor, sql)
    assert r.error, f"se esperaba un error en {motor}:\n{sql}"
    return (f"En {NOMBRE_MOTOR[motor]}:\n\n" if etiq else "") + codigo(ver or sql) + "\n\n" + titulo + "\n\n" + codigo(r.error)

def ok(sql, motor="pg", previo="", etiq=False):
    """Muestra `sql` (sin resultado) después de comprobar que funciona en `motor`."""
    r = correr(motor, (previo.rstrip().rstrip(";") + ";\n" if previo else "") + sql)
    assert not r.error, f"ok() falló en {motor}: {r.error}\n{sql}"
    return (f"En {NOMBRE_MOTOR[motor]}:\n\n" if etiq else "") + codigo(sql)

def ej_sonda(sql, sonda, motor="pg", titulo="Después, la tabla queda así:"):
    """Ejecuta `sql` y muestra el resultado de `sonda` ejecutada al final."""
    r = correr(motor, sql + ";\n" + sonda)
    assert not r.error, f"ej_sonda falló en {motor}: {r.error}\n{sql}"
    return codigo(sql) + "\n\n" + titulo + "\n\n" + codigo(tabla(r.cols, r.filas))


def correr_cont(motor, sql):
    """Como `correr`, pero NO se detiene ante un error: devuelve una lista de
    (sentencia, error, columnas, filas) para ver cómo reacciona cada motor."""
    if not _conn:
        _preparar()
    cur = _conn[motor].cursor()
    reinicio = _necesita_reinicio(motor, sql)
    if not reinicio:
        cur.execute("BEGIN" if motor == "pg" else "START TRANSACTION")
    out = []
    for s in dividir(sql):
        try:
            cur.execute(s)
            if cur.description:
                out.append((s, None, [d[0] for d in cur.description], [tuple(f) for f in cur.fetchall()]))
            else:
                out.append((s, None, None, None))
        except Exception as e:
            out.append((s, _texto_error(motor, e), None, None))
    try:
        if not reinicio:
            cur.execute("ROLLBACK")
    except Exception:
        reinicio = True
    if reinicio:
        reiniciar(motor)
    return out

def ej_cont(sql, motor="pg", etiq=False, titulo="Qué respondió el motor en cada paso:", previo=""):
    """Ejecuta el script sentencia por sentencia SIN detenerse en los errores y muestra
    la respuesta de cada una."""
    pre = (previo.rstrip().rstrip(";") + ";\n") if previo else ""
    pasos = correr_cont(motor, pre + sql)
    npre = len(dividir(pre))
    assert all(p[1] is None for p in pasos[:npre]), "falló el preparativo de ej_cont"
    pasos = pasos[npre:]
    lineas = []
    for i, (s, err, cols, filas) in enumerate(pasos, 1):
        etiqueta = re.sub(r"\s+", " ", s)[:46] + ("…" if len(re.sub(r"\s+", " ", s)) > 46 else "")
        if err:
            lineas.append(f"{i}. {etiqueta}\n   {err}")
        elif cols is not None:
            lineas.append(f"{i}. {etiqueta}\n" + "\n".join("   " + l for l in tabla(cols, filas).split("\n")))
        else:
            lineas.append(f"{i}. {etiqueta}\n   ok")
    return (f"En {NOMBRE_MOTOR[motor]}:\n\n" if etiq else "") + codigo(sql) + "\n\n" + titulo + "\n\n" + codigo("\n".join(lineas))

def ej_oculto(oculto, visible, motor="pg", titulo="Resultado:", crudo=False, etiq=False):
    """Prepara el terreno con `oculto` (no se muestra), ejecuta `visible` y muestra
    esa sentencia con su resultado real."""
    r = correr(motor, oculto.rstrip().rstrip(";") + ";\n" + visible)
    assert not r.error, f"ej_oculto falló en {motor}: {r.error}\n{visible}"
    cuerpo = "\n".join(str(f[0]) for f in r.filas) if crudo else tabla(r.cols, r.filas)
    return (f"En {NOMBRE_MOTOR[motor]}:\n\n" if etiq else "") + codigo(visible) + "\n\n" + titulo + "\n\n" + codigo(cuerpo)

# ------------------------------------------------------------ lecciones
BARAJA_SEMILLA = "sql"

def _baraja(items, clave):
    rng = random.Random(hashlib.sha256((BARAJA_SEMILLA + clave).encode()).hexdigest())
    xs = list(items)
    rng.shuffle(xs)
    return xs

# funciones de ayuda para calcular lo que devuelve una consulta
def col0(r):      return ", ".join(canon(f[0]) for f in r.filas)
def unico(r):     assert len(r.filas) == 1 and len(r.cols) == 1, r.filas; return canon(r.filas[0][0])
def nfilas(r):    return str(len(r.filas))
def fila(i=0):    return lambda r: ", ".join(canon(v) for v in r.filas[i])
def todo(r):      return " | ".join(", ".join(canon(v) for v in f) for f in r.filas)

class Leccion:
    def __init__(self, num, titulo, motor, teoria):
        self.num, self.titulo, self.motor, self.teoria = num, titulo, motor, teoria
        self.ejercicios = []
        self.id = f"sql-{num:02d}"

    def _chk(self, cond, msg):
        if not cond:
            raise AssertionError(f"[{self.id}] {msg}")

    # --- opción múltiple ------------------------------------------------
    def mc(self, pregunta, correcta, malas, codigo=None, calc=None, motor=None, previo=None):
        """`correcta` va primero; la app barajará (aquí se baraja con semilla fija).
        Si hay `codigo` y `calc`, se ejecuta y se comprueba que `calc(resultado)` == correcta."""
        motor = motor or self.motor
        if codigo is not None and calc is not None:
            pre0 = (previo.rstrip().rstrip(";") + ";\n") if previo else ""
            r = correr(motor, pre0 + codigo)
            self._chk(not r.error, f"mc: error en {motor}: {r.error}\n{codigo}")
            self._chk(calc(r) == correcta, f"mc: el motor dio {calc(r)!r}, no {correcta!r}\n{codigo}")
        opts = [correcta] + list(malas)
        self._chk(len(set(opts)) == len(opts), f"mc: opciones repetidas {opts}")
        opts = _baraja(opts, pregunta)
        e = {"type": "multiple_choice", "question": pregunta}
        if codigo:
            e["code"] = codigo.strip("\n")
        e["options"] = opts
        e["answer"] = opts.index(correcta)
        self.ejercicios.append(e)

    def mc_error(self, pregunta, correcta, malas, codigo, motor=None):
        """Predecir si da error: se ejecuta y debe fallar (o no) como dice `correcta` ('error'...)."""
        motor = motor or self.motor
        r = correr(motor, codigo)
        self._chk(bool(r.error) == correcta.lower().startswith("da error"), f"mc_error: {r.error}\n{codigo}")
        self.mc(pregunta, correcta, malas, codigo=codigo)

    # --- completar --------------------------------------------------------
    def fill(self, pregunta, plantilla, respuestas, extras, ref=None, cols=False, motor=None, ambos=True, sonda=None, previo=None):
        motor = motor or self.motor
        pre0 = (previo.rstrip().rstrip(";") + ";\n") if previo else ""
        self._chk(plantilla.count("___") == len(respuestas), "fill: huecos != respuestas")
        lleno = plantilla
        for a in respuestas:
            lleno = lleno.replace("___", a, 1)
        suf = (";\n" + sonda) if sonda else ""
        r = correr(motor, pre0 + lleno + suf)
        self._chk(not r.error, f"fill: error en {motor}: {r.error}\n{lleno}")
        if ref is not None:
            ro = _ordenado(sonda or ref)
            rr = correr(motor, pre0 + ref + suf)
            self._chk(firma(r, ro, cols) == firma(rr, ro, cols), f"fill: no coincide con ref\n{lleno}\n{ref}")
        if ambos:
            r2 = correr(OTRO[motor], pre0 + lleno + suf)
            self._chk(not r2.error, f"fill: no corre en {OTRO[motor]}: {r2.error}\n{lleno}")
        fichas = _baraja(list(dict.fromkeys(list(respuestas) + list(extras))), pregunta)
        self.ejercicios.append({"type": "fill_blank", "question": pregunta, "template": plantilla,
                                "tokens": fichas, "answers": list(respuestas)})

    # --- ordenar ----------------------------------------------------------
    def orden(self, pregunta, lineas, sonda=None, motor=None, cols=False, previo=None):
        motor = motor or self.motor
        pre = (previo.rstrip().rstrip(";") + ";\n") if previo else ""
        texto = "\n".join(lineas)
        base = correr(motor, pre + texto)
        self._chk(not base.error, f"orden: error en {motor}: {base.error}\n{texto}")
        self._chk(len(lineas) <= 7, "orden: más de 7 líneas")
        def sig(t):
            r = correr(motor, pre + t + (";\n" + sonda if sonda else ""))
            return firma(r, _ordenado(sonda or t), cols)
        ref = sig(texto)
        self._chk(ref[0] != "ERROR", f"orden: la solución falla: {ref}")
        for perm in set(itertools.permutations(lineas)):
            if list(perm) == list(lineas):
                continue
            s = sig("\n".join(perm))
            self._chk(s != ref, f"orden: hay otro orden válido:\n" + "\n".join(perm))
        self.ejercicios.append({"type": "order_lines", "question": pregunta, "lines": list(lineas)})

    # --- escribir -----------------------------------------------------------
    def codigo(self, pregunta, sols, sonda=None, previo=None, inicio=None, pista=None,
               cols=False, ambos=True, motor=None, salida=None):
        """Escribir SQL. `sols[0]` es la solución principal; todas deben dar el mismo
        resultado. Con `sonda` (un SELECT) se compara el ESTADO de las tablas después.
        `previo` son sentencias que se ejecutan antes (preparan el terreno)."""
        motor = motor or self.motor
        pre = (previo.rstrip().rstrip(";") + ";\n") if previo else ""
        def run(m, s):
            return correr(m, pre + s.rstrip().rstrip(";") + (";\n" + sonda if sonda else ""))
        ordenado = _ordenado(sonda or sols[0])
        refs = run(motor, sols[0])
        self._chk(not refs.error, f"codigo: la solución falla en {motor}: {refs.error}\n{sols[0]}")
        f0 = firma(refs, ordenado, cols)
        for s in sols[1:]:
            r = run(motor, s)
            self._chk(firma(r, ordenado, cols) == f0, f"codigo: solución distinta:\n{s}\n{r.error or r.filas}")
        if ambos:
            r2 = run(OTRO[motor], sols[0])
            self._chk(not r2.error and firma(r2, ordenado, cols) == f0,
                      f"codigo: en {OTRO[motor]} no da lo mismo (usa ambos=False):\n{sols[0]}\n{r2.error or r2.filas}")
        if inicio is not None:
            ri = run(motor, inicio)
            self._chk(firma(ri, ordenado, cols) != f0, f"codigo: el código inicial no falla\n{inicio}")
        vistos = {}
        for s in sols:
            vistos.setdefault(norm_sql(s), s)
        sols = list(vistos.values())
        if sonda:
            cab = salida if salida else "Después de ejecutarla, esta consulta debe mostrar:\n" + sonda.strip()
            texto = cab + "\n\n" + tabla(refs.cols, refs.filas)
        else:
            texto = tabla(refs.cols, refs.filas)
        e = {"type": "write_code", "question": pregunta, "language": "sql",
             "tests": [{"input": [], "output": texto}], "solutions": sols}
        # ¿Se puede ejecutar en la app (PGlite = PostgreSQL real en WebAssembly)?
        # Sí cuando la lección practica con PostgreSQL, o cuando la solución principal
        # también funciona igual en MySQL (ambos=True). No si usa transacciones
        # (BEGIN/COMMIT) ni si no devuelve filas que comparar.
        todo_el_sql = "\n".join(sols) + (sonda or "") + (previo or "")
        if (motor == "pg" or ambos) and refs.hubo_filas and not _TCL.search(todo_el_sql):
            e["exec"] = {"engine": motor, "setup": (previo or "").strip(),
                         "probe": (sonda or "").strip(), "ordered": ordenado, "columns": bool(cols)}
        if inicio is not None:
            e["starter"] = inicio
        if pista:
            e["hint"] = pista
        self.ejercicios.append(e)

    # --- guardar -------------------------------------------------------------
    def guardar(self):
        self._chk(len(self.ejercicios) == 5, f"debe tener 5 ejercicios, tiene {len(self.ejercicios)}")
        tipos = [e["type"] for e in self.ejercicios]
        self._chk("write_code" in tipos, "falta un ejercicio de escribir")
        d = {"id": self.id, "title": self.titulo, "theory": self.teoria, "exercises": self.ejercicios}
        if OUT:
            os.makedirs(OUT, exist_ok=True)
            with open(os.path.join(OUT, f"leccion-{self.num:02d}.json"), "w", encoding="utf-8") as f:
                json.dump(d, f, ensure_ascii=False, indent=2)
                f.write("\n")
        print(f"OK {self.id}  {self.titulo}  ({NOMBRE_MOTOR[self.motor]}, {''.join(t[0] for t in tipos)})")
