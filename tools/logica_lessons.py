"""Genera y VERIFICA las lecciones de "Lógica y estructuras de datos"
(assets/content/logica/*.json).

El curso usa pseudocódigo en español (estilo PSeInt). Para comprobar que los
ejercicios son correctos, este script traduce el pseudocódigo a Python y lo
ejecuta. Las claves que empiezan con "_" no se escriben.

Uso: python3 tools/logica_lessons.py assets/content/logica
"""
import contextlib, io, itertools, json, os, re, sys

OUT = sys.argv[1]

# ---------------------------------------------------------------- intérprete
_STR = re.compile(r'"[^"]*"')

def _code_part(s):
    s = s.replace("<>", "!=")
    s = re.sub(r"(?<![<>=!])=(?!=)", "==", s)
    s = re.sub(r"\bMOD\b", "%", s)
    s = re.sub(r"\bDIV\b", "//", s)
    s = re.sub(r"\bY\b", "and", s)
    s = re.sub(r"\bO\b", "or", s)
    s = re.sub(r"\bNO\b", "not", s)
    s = re.sub(r"\bVerdadero\b", "True", s)
    s = re.sub(r"\bFalso\b", "False", s)
    return s

def expr(e):
    out, last = [], 0
    for m in _STR.finditer(e):
        out.append(_code_part(e[last:m.start()])); out.append(m.group(0)); last = m.end()
    out.append(_code_part(e[last:]))
    return "".join(out)

def split_args(s):
    args, cur, inq = [], "", False
    for ch in s:
        if ch == '"': inq = not inq
        if ch == "," and not inq: args.append(cur.strip()); cur = ""
        else: cur += ch
    args.append(cur.strip())
    return args

def V(x):
    return "Verdadero" if x is True else "Falso" if x is False else str(x)

def L(s):
    try: return int(s)
    except ValueError:
        try: return float(s)
        except ValueError: return s

def to_py(src):
    out, depth = [], 0
    stmts = [l.strip() for l in src.split("\n") if l.strip()]
    # Inicio, si está, va primero; Fin, si está, va al final.
    assert "Inicio" not in stmts or stmts[0] == "Inicio", "Inicio debe ir primero"
    assert "Fin" not in stmts or stmts[-1] == "Fin", "Fin debe ir al final"
    for raw in src.split("\n"):
        line = raw.strip()
        if not line or line in ("Inicio", "Fin"): continue
        pad = "    " * depth
        if line == "FinSi":
            depth -= 1; assert depth >= 0, "FinSi sin Si"; continue
        if line == "Sino":
            depth -= 1; assert depth >= 0, "Sino sin Si"
            out.append("    " * depth + "else:"); depth += 1; continue
        if line.startswith("Si ") and line.endswith(" Entonces"):
            out.append(pad + "if " + expr(line[3:-9]) + ":"); depth += 1; continue
        if line.startswith("Escribir "):
            items = ", ".join("V(%s)" % expr(a) for a in split_args(line[9:]))
            out.append(pad + "print(" + items + ", sep='')"); continue
        m = re.match(r"^Leer (\w+)$", line)
        if m:
            out.append(pad + "%s = L(input())" % m.group(1)); continue
        m = re.match(r"^(\w+) <- (.+)$", line)
        if m:
            out.append(pad + "%s = %s" % (m.group(1), expr(m.group(2)))); continue
        raise AssertionError("línea no válida: " + raw)
    assert depth == 0, "bloque Si sin cerrar"
    return "\n".join(out)

def run(src, stdin=""):
    lines = iter(stdin.split("\n") if stdin else [])
    buf = io.StringIO()
    env = {"V": V, "L": L, "input": lambda: next(lines)}
    with contextlib.redirect_stdout(buf):
        exec(compile(to_py(src), "<pseudo>", "exec"), env)
    return buf.getvalue().strip()

# ---------------------------------------------------------------- ejercicios
def mc(q, options, answer, code=None, out=None, stdin=""):
    if code is not None and out is not None:
        got = run(code, stdin)
        assert got == out, (code, got, out)
    e = {"type": "multiple_choice", "question": q}
    if code: e["code"] = code
    e["options"] = options; e["answer"] = answer
    return e

def fill(q, template, tokens, answers, out=None, stdin=""):
    parts = template.split("___")
    assert len(parts) - 1 == len(answers)
    if out is not None:
        code = parts[0] + "".join(a + p for a, p in zip(answers, parts[1:]))
        got = run(code, stdin)
        assert got == out, (code, got, out)
    return {"type": "fill_blank", "question": q, "template": template, "tokens": tokens, "answers": answers}

def order(q, lines, out=None, stdin=""):
    if out is not None:
        assert run("\n".join(lines), stdin) == out
        good = 0
        for p in itertools.permutations(lines):
            try:
                if run("\n".join(p), stdin) == out: good += 1
            except Exception:
                pass
        assert good == 1, ("el orden no es único", lines, good)
    return {"type": "order_lines", "question": q, "lines": lines}

LESSONS = []

# ---------------------------------------------------------------- 1
LESSONS.append({"id": "logica-01", "title": "Qué es un algoritmo",
"theory": """Un algoritmo es una lista de pasos ordenados para resolver un problema. Por ejemplo, para preparar café:

```
1. Hervir el agua
2. Poner el café en la taza
3. Verter el agua caliente
4. Esperar un minuto
5. Beber
```

Un buen algoritmo cumple tres cosas:

Es claro: cada paso se entiende sin dudas.
Tiene orden: cambiar el orden cambia el resultado (no puedes beber antes de verter el agua).
Termina: llega a un final, no se repite para siempre.

Un programa de computadora es un algoritmo escrito en un lenguaje que la computadora entiende. Antes de programar, conviene pensar el algoritmo.""",
"exercises": [
 mc("¿Qué es un algoritmo?",
    ["Un lenguaje de programación", "Una lista ordenada de pasos para resolver un problema", "Un tipo de computadora"], 1),
 mc("Este algoritmo para hervir agua tiene un defecto. ¿Cuál?",
    ["No tiene orden", "No termina nunca", "Los pasos no son claros"], 1,
    code="1. Poner agua en la olla\n2. Calentar la olla\n3. Volver al paso 2"),
 fill("Completa los pasos del café.",
    "1. Hervir el ___\n2. Poner el café en la ___\n3. Verter el agua caliente\n4. ___ un minuto",
    ["agua", "taza", "Esperar", "Beber", "olla"], ["agua", "taza", "Esperar"]),
 order("Ordena los pasos para sacar dinero de un cajero.",
    ["Insertar la tarjeta", "Escribir el PIN", "Elegir el monto", "Tomar el dinero"]),
 mc("¿Cuál de estos es un buen algoritmo para cruzar la calle?",
    ["1. Mirar a los lados\n2. Cruzar cuando no vengan carros\n3. Llegar a la otra acera",
     "1. Cruzar\n2. Mirar a los lados\n3. Esperar",
     "1. Mirar a los lados\n2. Esperar siempre"], 0),
]})

# ---------------------------------------------------------------- 2
LESSONS.append({"id": "logica-02", "title": "Pseudocódigo y diagramas de flujo",
"theory": """El pseudocódigo es una forma de escribir un algoritmo con palabras, casi como lo dirías, pero con reglas. No es un lenguaje real: sirve para pensar antes de programar.

En este curso usamos estas palabras:

`Inicio` y `Fin` marcan dónde empieza y termina el algoritmo.
`Escribir` muestra un mensaje en pantalla.
`Leer` pide un dato a la persona.

```
Inicio
  Escribir "Hola"
  Escribir "Adiós"
Fin
```

Muestra:

```
Hola
Adiós
```

Las instrucciones se ejecutan una por una, de arriba hacia abajo. Los textos van entre comillas.

Un diagrama de flujo dibuja el algoritmo con figuras unidas por flechas:

El óvalo marca el inicio y el fin.
El rectángulo es un proceso (una cuenta o una asignación).
El paralelogramo es una entrada o salida (Leer o Escribir).
El rombo es una decisión con respuesta sí o no.""",
"exercises": [
 mc("¿Qué muestra este algoritmo?",
    ["Hola y luego Adiós, cada uno en su línea", "Adiós y luego Hola", "Nada, porque falta algo"], 0,
    code='Inicio\n  Escribir "Hola"\n  Escribir "Adiós"\nFin', out="Hola\nAdiós"),
 mc("¿Qué figura del diagrama de flujo se usa para una decisión de sí o no?",
    ["El rombo", "El óvalo", "El rectángulo"], 0),
 fill("Completa las palabras que abren y cierran el algoritmo.",
    '___\n  Escribir "Bienvenido"\n  Escribir "Gracias"\n___',
    ["Inicio", "Fin", "Si", "Leer"], ["Inicio", "Fin"], out="Bienvenido\nGracias"),
 order("Ordena las líneas: debe saludar, presentarse y despedirse, en ese orden.",
    ["Inicio", '  Escribir "Hola"', '  Escribir "Soy ProgramApp"', '  Escribir "Chao"', "Fin"],
    out="Hola\nSoy ProgramApp\nChao"),
 mc("¿Cuál es un algoritmo completo y bien escrito? (recuerda las tres cualidades de un buen algoritmo)",
    ['Inicio\n  Escribir "Hola"\n  Escribir "Chao"\nFin',
     'Inicio\n  Escribir "Hola"\n  Escribir "Chao"',
     'Escribir "Hola"\n  Escribir "Chao"\nFin'], 0),
]})

# ---------------------------------------------------------------- 3
LESSONS.append({"id": "logica-03", "title": "Variables y tipos de datos",
"theory": """Una variable es una caja con nombre donde guardas un dato. Se le da valor con la flecha `<-`:

```
edad <- 15
nombre <- "Ana"
Escribir nombre, " tiene ", edad
```

Muestra:

```
Ana tiene 15
```

El valor que está a la derecha de la flecha se guarda en el nombre de la izquierda. Si le das otro valor, el anterior se pierde: la variable guarda siempre el último.

Cada dato tiene un tipo:

Entero: un número sin decimales, como `7`
Real: un número con decimales, como `9.5`
Texto: letras entre comillas, como `"Ana"` (ojo: `"7"` es texto, no número)
Lógico: `Verdadero` o `Falso`

Una variable puede copiar el valor de otra. Es una copia: si después cambia la original, la copia no cambia.

El nombre de una variable no lleva espacios y debe decir qué guarda: `edad` es mejor que `x`.""",
"exercises": [
 mc("¿Qué muestra este algoritmo?", ["15", "16", "edad"], 1,
    code="edad <- 15\nedad <- 16\nEscribir edad", out="16"),
 mc("¿De qué tipo es el dato 9.5?", ["Entero", "Real", "Texto", "Lógico"], 1),
 fill("Guarda el nombre \"Ana\" (texto) y la edad 20 (número), y muéstralos.",
    'nombre <- ___\nedad <- ___\nEscribir nombre, " tiene ", edad',
    ['"Ana"', "20", "Ana", '"20"'], ['"Ana"', "20"], out="Ana tiene 20"),
 order("Ordena las líneas para que se muestre 15.",
    ["puntos <- 10", "puntos <- puntos + 5", "Escribir puntos"], out="15"),
 mc("¿Qué muestra este algoritmo? Recuerda que una variable copia el valor, no queda unida a la otra.",
    ["3", "8", "11"], 0,
    code="a <- 3\nb <- a\na <- 8\nEscribir b", out="3"),
]})

# ---------------------------------------------------------------- 4
LESSONS.append({"id": "logica-04", "title": "Operadores",
"theory": """Los operadores combinan datos para obtener otro dato.

Aritméticos (dan un número):

`+` suma, `-` resta, `*` multiplica, `/` divide
`DIV` es la división entera: `7 DIV 2` da `3`
`MOD` es el resto de la división: `7 MOD 2` da `1`

De comparación (dan Verdadero o Falso):

`=` igual, `<>` distinto, `<` menor, `>` mayor, `<=` menor o igual, `>=` mayor o igual

Ojo: `=` compara; para guardar un valor se usa `<-`.

Lógicos (unen condiciones):

`Y` es Verdadero solo si las dos condiciones son verdaderas.
`O` es Verdadero si al menos una lo es.
`NO` invierte el valor.

```
x <- 5
Escribir x > 3 Y x < 10
Escribir x MOD 2 = 0
```

Muestra:

```
Verdadero
Falso
```

Se hace primero lo de los paréntesis, luego `*` `/` `DIV` `MOD`, luego `+` `-`, luego las comparaciones y al final `Y` `O`. Un número es par cuando `n MOD 2 = 0`.""",
"exercises": [
 mc("¿Qué muestra este algoritmo?", ["3 y luego 1", "3.5 y luego 1", "4 y luego 0"], 0,
    code="Escribir 7 DIV 2\nEscribir 7 MOD 2", out="3\n1"),
 mc("Si x vale 5, ¿qué valor tiene x > 3 Y x < 10?", ["Verdadero", "Falso"], 0,
    code="x <- 5\nEscribir x > 3 Y x < 10", out="Verdadero"),
 fill("Muestra el resto y luego el cociente entero de dividir a entre b.",
    "a <- 6\nb <- 4\nEscribir a ___ b\nEscribir a ___ b",
    ["MOD", "DIV", "<>", "Y"], ["MOD", "DIV"], out="2\n1"),
 order("Ordena las líneas para mostrar el área de un cuadrado de lado 4.",
    ["lado <- 4", "area <- lado * lado", "Escribir area"], out="16"),
 mc("¿Qué muestra este algoritmo? (¿n es par?)", ["Verdadero", "Falso", "7"], 0,
    code="n <- 14\nEscribir n MOD 2 = 0", out="Verdadero"),
]})

# ---------------------------------------------------------------- 5
LESSONS.append({"id": "logica-05", "title": "Condicionales",
"theory": """Un condicional hace que el algoritmo elija qué hacer según una condición (algo que es Verdadero o Falso, como las comparaciones de la lección anterior):

```
nota <- 12
Si nota >= 10 Entonces
  Escribir "Aprobado"
Sino
  Escribir "Reprobado"
FinSi
```

Muestra:

```
Aprobado
```

Si la condición es Verdadera se hace lo que está bajo `Entonces`; si es Falsa, lo que está bajo `Sino`. `FinSi` cierra el condicional. El `Sino` es opcional: sin él, si la condición es Falsa no se hace nada.

Las condiciones pueden unirse con `Y`, `O` y `NO`:

```
Si edad >= 18 Y tiene_carnet Entonces
```

Las líneas dentro del condicional van con sangría (un poco metidas hacia la derecha) para ver qué parte pertenece a cada rama. En el diagrama de flujo, el condicional es el rombo con dos salidas: sí y no.""",
"exercises": [
 mc("¿Qué muestra este algoritmo?", ["Aprobado", "Reprobado", "Aprobado y Reprobado"], 0,
    code='nota <- 12\nSi nota >= 10 Entonces\n  Escribir "Aprobado"\nSino\n  Escribir "Reprobado"\nFinSi', out="Aprobado"),
 mc("¿Qué muestra este algoritmo?", ["Puede manejar", "No puede manejar", "Nada"], 1,
    code='edad <- 20\ntiene_carnet <- Falso\nSi edad >= 18 Y tiene_carnet Entonces\n  Escribir "Puede manejar"\nSino\n  Escribir "No puede manejar"\nFinSi',
    out="No puede manejar"),
 fill("Completa las palabras del condicional para saber si n es par o impar.",
    'n <- 7\n___ n MOD 2 = 0 ___\n  Escribir "par"\n___\n  Escribir "impar"\n___',
    ["Si", "Entonces", "Sino", "FinSi", "Leer"], ["Si", "Entonces", "Sino", "FinSi"], out="impar"),
 order("Ordena las líneas: lee un número y muestra si es positivo o no.",
    ["Leer n", "Si n > 0 Entonces", '  Escribir "positivo"', "Sino", '  Escribir "no positivo"', "FinSi"],
    out="positivo", stdin="5"),
 mc("¿Qué valor tiene x al final? Sigue el algoritmo paso a paso.", ["2", "4", "12"], 0,
    code="x <- 4\nSi x MOD 2 = 0 Entonces\n  x <- x DIV 2\nSino\n  x <- x * 3\nFinSi\nEscribir x", out="2"),
]})

for i, lesson in enumerate(LESSONS, 1):
    assert 3 <= len(lesson["exercises"]) <= 5
    path = os.path.join(OUT, f"leccion-{i:02d}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(lesson, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("ok", path)
