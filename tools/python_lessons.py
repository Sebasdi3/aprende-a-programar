"""Genera y VERIFICA las lecciones de Python (assets/content/python/*.json).
Las claves que empiezan con "_" son solo para verificar y no se escriben."""
import json, subprocess, sys, os

OUT = sys.argv[1]

def run(code, stdin=""):
    r = subprocess.run([sys.executable, "-c", code], input=stdin, capture_output=True, text=True, timeout=10)
    assert r.returncode == 0, (code, r.stderr)
    return r.stdout.strip()

def mc(q, options, answer, code=None, out=None, stdin=""):
    e = {"type": "multiple_choice", "question": q}
    if code: e["code"] = code
    e["options"] = options; e["answer"] = answer
    if code is not None and out is not None:
        assert run(code, stdin) == out, (code, run(code, stdin), out)
    return e

def fill(q, template, tokens, answers, out, stdin=""):
    parts = template.split("___")
    assert len(parts) - 1 == len(answers)
    code = parts[0] + "".join(a + p for a, p in zip(answers, parts[1:]))
    assert run(code, stdin) == out, (code, run(code, stdin), out)
    return {"type": "fill_blank", "question": q, "template": template, "tokens": tokens, "answers": answers}

def order(q, lines, out, stdin=""):
    assert run("\n".join(lines), stdin) == out, (lines, run("\n".join(lines), stdin))
    # el orden debe ser único: ninguna otra permutación da la misma salida sin error
    import itertools
    good = 0
    for p in itertools.permutations(lines):
        try:
            if run("\n".join(p), stdin) == out: good += 1
        except AssertionError:
            pass
    assert good == 1, ("orden no único", lines, good)
    return {"type": "order_lines", "question": q, "lines": lines}

def write(q, solutions, tests, hint=None, starter=None):
    for s in solutions:
        for t in tests:
            got = run(s, "\n".join(t["input"]) + ("\n" if t["input"] else ""))
            assert got == t["output"], (s, got, t["output"])
    e = {"type": "write_code", "question": q, "language": "python"}
    if starter: e["starter"] = starter
    e["tests"] = tests; e["solutions"] = solutions
    if hint: e["hint"] = hint
    return e

T = lambda i, o: {"input": i, "output": o}

L = []

# ---------------------------------------------------------------- 1
L.append({"id": "python-01", "title": "Hola mundo",
"theory": """Python es un lenguaje de programación. Escribes instrucciones y el intérprete las ejecuta una por una, de arriba hacia abajo.

La instrucción más básica es `print()`, que muestra texto en pantalla:

```
print("Hola mundo")
```

Salida:

```
Hola mundo
```

El texto va entre comillas. Si olvidas las comillas, Python cree que es el nombre de algo y da error.

Cada `print()` escribe en una línea nueva.

Un comentario empieza con `#`: Python lo ignora, sirve para explicar el código.

```
# Esto no se ejecuta
print("Esto sí")
```""",
"exercises": [
 mc("¿Qué muestra este programa?",
    ["Hola en una línea y mundo en la siguiente", "Hola mundo en la misma línea", "Nada, da error"], 0,
    code='print("Hola")\nprint("mundo")', out="Hola\nmundo"),
 fill("Completa el programa: una instrucción que muestra texto y un comentario.",
    '___("¡Hola!")\n___ Esto es un comentario', ["print", "#", "input", "//"], ["print", "#"], "¡Hola!"),
 order("Ordena las líneas para hacer una cuenta regresiva.",
    ['print("3")', 'print("2")', 'print("1")', 'print("¡Despegue!")'], "3\n2\n1\n¡Despegue!"),
 write("Escribe un programa que muestre: Hola mundo",
    ['print("Hola mundo")'], [T([], "Hola mundo")], hint="Usa print() y pon el texto entre comillas."),
 write("Escribe un programa que muestre tres líneas: Python, es y genial (cada palabra en su línea).",
    ['print("Python")\nprint("es")\nprint("genial")'], [T([], "Python\nes\ngenial")],
    hint="Necesitas tres print(), uno por línea."),
]})

# ---------------------------------------------------------------- 2
L.append({"id": "python-02", "title": "Variables y tipos",
"theory": """Una variable es un nombre que guarda un valor. Se crea con `=`:

```
edad = 15
nombre = "Ana"
print(nombre, edad)
```

Salida:

```
Ana 15
```

Lo que está a la derecha del `=` se guarda en el nombre de la izquierda. Puedes cambiar el valor cuando quieras: la variable guarda siempre el último.

Cada valor tiene un tipo:

`int` es un número entero: `7`
`float` es un número con decimales: `9.5`
`str` es texto, siempre entre comillas: `"7"`
`bool` es verdadero o falso: `True`, `False`

Ojo: `7` es un número y `"7"` es texto. Con `type()` ves el tipo:

```
print(type(7))
print(type("7"))
```

Salida:

```
<class 'int'>
<class 'str'>
```

Los nombres de variables no llevan espacios ni empiezan con número, y Python distingue mayúsculas de minúsculas.""",
"exercises": [
 mc("¿Qué se imprime?",
    ["15", "16", "edad"], 1,
    code='edad = 15\nedad = 16\nprint(edad)', out="16"),
 fill("Guarda el precio 9.5 (un número) y el nombre \"Pan\" (un texto), y muéstralos.",
    'precio = ___\nnombre = ___\nprint(nombre, precio)', ['9.5', '"Pan"', 'Pan', '"9.5"'], ['9.5', '"Pan"'], "Pan 9.5"),
 order("Ordena las líneas para que se imprima 15.",
    ['puntos = 10', 'puntos = puntos + 5', 'print(puntos)'], "15"),
 write("Guarda tu nombre en una variable llamada nombre con el valor \"Ana\" y muéstrala.",
    ['nombre = "Ana"\nprint(nombre)'], [T([], "Ana")],
    hint="nombre = \"Ana\" y luego print(nombre)."),
 write("Crea la variable ciudad con \"Caracas\" y la variable habitantes con 2. Muestra las dos en una sola línea con un solo print().",
    ['ciudad = "Caracas"\nhabitantes = 2\nprint(ciudad, habitantes)'], [T([], "Caracas 2")],
    hint="print() acepta varios valores separados por coma."),
]})

# ---------------------------------------------------------------- 3
L.append({"id": "python-03", "title": "Entrada y salida",
"theory": """`input()` pregunta algo y espera la respuesta. Lo que escriba la persona se guarda en una variable, como en la lección anterior:

```
nombre = input("¿Tu nombre? ")
print("Hola", nombre)
```

Si la persona escribe Ana, el programa muestra:

```
¿Tu nombre? Ana
Hola Ana
```

El texto dentro de `input()` es opcional: es el mensaje que se muestra antes de esperar.

Ojo: `input()` siempre entrega texto (`str`), aunque la persona escriba un número. Si necesitas un número, conviértelo con `int()`:

```
edad = int(input())
```

`print()` puede mostrar varios valores separados por coma; los une con un espacio.""",
"exercises": [
 mc("Si la persona escribe Luis, ¿qué se imprime?",
    ["Hola nombre", "Hola Luis", "\"Hola\" Luis"], 1,
    code='nombre = input()\nprint("Hola", nombre)', out="Hola Luis", stdin="Luis\n"),
 fill("Pide una ciudad y muéstrala.",
    'ciudad = ___("¿Ciudad? ")\n___(ciudad)', ['input', 'print', 'ciudad', '"ciudad"'], ['input', 'print'], "¿Ciudad? Caracas", stdin="Caracas\n") if False else
 fill("Pide una ciudad y muéstrala.",
    'ciudad = ___()\n___(ciudad)', ['input', 'print', 'ciudad', '"ciudad"'], ['input', 'print'], "Caracas", stdin="Caracas\n"),
 order("Ordena las líneas para que muestre primero la edad y luego Gracias.",
    ['edad = input()', 'print("Tienes", edad)', 'print("Gracias")'], "Tienes 20\nGracias", stdin="20\n"),
 write("Pide la edad con input() (sin texto dentro) y muestra: Tienes 20 años, si la persona escribe 20. Usa la variable edad.",
    ['edad = input()\nprint("Tienes", edad, "años")'], [T(["20"], "Tienes 20 años"), T(["7"], "Tienes 7 años")],
    hint="print(\"Tienes\", edad, \"años\")"),
 write("Pide el nombre y luego la ciudad (cada uno con input() sin texto, usando las variables nombre y ciudad). Muestra: Ana vive en Caracas, si se escribe Ana y Caracas.",
    ['nombre = input()\nciudad = input()\nprint(nombre, "vive en", ciudad)'],
    [T(["Ana", "Caracas"], "Ana vive en Caracas"), T(["Luis", "Valencia"], "Luis vive en Valencia")],
    hint="Dos input() seguidos y un solo print() con tres valores."),
]})

# ---------------------------------------------------------------- 4
L.append({"id": "python-04", "title": "Operadores",
"theory": """Los operadores hacen cuentas con los valores:

`+` suma, `-` resta, `*` multiplica
`/` divide y siempre da decimales: `7 / 2` es `3.5`
`//` división entera: `7 // 2` es `3`
`%` resto de la división: `7 % 2` es `1`
`**` potencia: `2 ** 3` es `8`

```
a = 7
print(a + 2)
print(a // 2)
print(a % 2)
```

Salida:

```
9
3
1
```

Python hace primero `**`, luego `*` `/` `//` `%`, y al final `+` `-`. Los paréntesis cambian el orden: `(2 + 3) * 4` es `20`.

Para pedir un número y hacer cuentas, convierte lo que entrega `input()`:

```
n = int(input())
print(n * 2)
```""",
"exercises": [
 mc("¿Qué se imprime?",
    ["3 y luego 1", "3.5 y luego 1", "4 y luego 0"], 0,
    code='print(7 // 2)\nprint(7 % 2)', out="3\n1"),
 fill("Muestra el resto de dividir a entre b, y luego a elevado a la b.",
    'a = 6\nb = 4\nprint(a ___ b)\nprint(a ___ b)', ['%', '**', '//', '/'], ['%', '**'], "2\n1296"),
 order("Ordena las líneas para que se imprima el área de un cuadrado de lado 4.",
    ['lado = 4', 'area = lado * lado', 'print(area)'], "16"),
 write("Pide un número entero con input() (sin texto) en la variable n y muestra su doble.",
    ['n = int(input())\nprint(n * 2)', 'n = int(input())\nprint(2 * n)', 'n = int(input())\nprint(n + n)'],
    [T(["21"], "42"), T(["5"], "10")], hint="Convierte con int() y multiplica por 2."),
 write("Pide dos números enteros a y b (cada uno con input() sin texto). Muestra su suma en la primera línea y su producto en la segunda.",
    ['a = int(input())\nb = int(input())\nprint(a + b)\nprint(a * b)',
     'a = int(input())\nb = int(input())\nprint(b + a)\nprint(a * b)',
     'a = int(input())\nb = int(input())\nprint(a + b)\nprint(b * a)',
     'a = int(input())\nb = int(input())\nprint(b + a)\nprint(b * a)'],
    [T(["3", "4"], "7\n12"), T(["10", "2"], "12\n20")],
    hint="Dos print(): el primero con +, el segundo con *."),
]})

# ---------------------------------------------------------------- 5
L.append({"id": "python-05", "title": "Cadenas y f-strings",
"theory": """Una cadena (`str`) es texto. Con ella puedes hacer varias cosas:

`+` une dos textos: `"Py" + "thon"` es `"Python"`
`*` repite un texto: `"ja" * 3` es `"jajaja"`
`len()` cuenta los caracteres: `len("Python")` es `6`

Las f-strings meten variables dentro de un texto. Se escribe una `f` antes de las comillas y las variables van entre llaves:

```
nombre = "Ana"
edad = 20
print(f"Hola {nombre}, tienes {edad}")
```

Salida:

```
Hola Ana, tienes 20
```

Es más cómodo que juntar con `+`, y no hace falta convertir los números con `str()`.

Ojo: no puedes sumar texto y número directamente. `"Edad: " + 20` da error; usa una f-string.""",
"exercises": [
 mc("¿Qué se imprime?",
    ["6", "8", "Error"], 0,
    code='s = "Py" + "thon"\nprint(len(s))', out="6"),
 fill("Completa: una f-string para saludar y la función que cuenta las letras del nombre.",
    'nombre = "Ana"\nedad = 20\nprint(___"Hola {nombre}, tienes {edad}")\nprint(___(nombre))',
    ['f', 'r', 'len', 'int'], ['f', 'len'], "Hola Ana, tienes 20\n3"),
 order("Ordena las líneas: pide una palabra y muestra cuántas letras tiene.",
    ['palabra = input()', 'largo = len(palabra)', 'print(f"{palabra} tiene {largo} letras")'],
    "hola tiene 4 letras", stdin="hola\n"),
 write("Pide el nombre con input() (sin texto, variable nombre) y muestra: Hola, Luis! si se escribe Luis. Usa una f-string.",
    ['nombre = input()\nprint(f"Hola, {nombre}!")', 'nombre = input()\nprint("Hola, " + nombre + "!")'],
    [T(["Luis"], "Hola, Luis!"), T(["Ana"], "Hola, Ana!")], hint="print(f\"Hola, {nombre}!\")"),
 write("Pide una palabra con input() (sin texto, variable palabra). Muestra la palabra repetida 3 veces seguidas en una línea y, en la siguiente, su cantidad de letras.",
    ['palabra = input()\nprint(palabra * 3)\nprint(len(palabra))', 'palabra = input()\nprint(3 * palabra)\nprint(len(palabra))'],
    [T(["ja"], "jajaja\n2"), T(["hola"], "holaholahola\n4")],
    hint="Usa * para repetir y len() para contar."),
]})

for i, lesson in enumerate(L, 1):
    assert 3 <= len(lesson["exercises"]) <= 5
    path = os.path.join(OUT, f"leccion-{i:02d}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(lesson, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("ok", path)
