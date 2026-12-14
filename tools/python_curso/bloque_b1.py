from comun import *

leccion(17, "Manejo de errores", r'''
A veces un programa falla mientras corre: alguien escribe "hola" donde se esperaba un número. Eso es una excepción. Con `try` / `except` puedes atraparla y seguir.

```
try:
    n = int(input())
    print(10 / n)
except ValueError:
    print("Eso no es un número")
except ZeroDivisionError:
    print("No se puede dividir entre cero")
```

Si algo falla dentro de `try`, Python salta al `except` que corresponde.

`else` se ejecuta si no hubo error y `finally` se ejecuta siempre.

Errores frecuentes: `ValueError`, `ZeroDivisionError`, `KeyError`, `IndexError`, `TypeError`, `FileNotFoundError`.

Puedes lanzar uno tú con `raise ValueError("mensaje")` y ver el mensaje con `except ValueError as e:`.

Evita `except:` sin nombre: esconde errores que deberías ver.
''', [
 P("¿Qué se imprime?", 'try:\n    print("a")\n    x = int("b")\n    print("c")\nexcept ValueError:\n    print("d")\nfinally:\n    print("e")', "a, d, e", "a, c, e", "d, e", salida="a\nd\ne"),
 F("Atrapa el error de clave y muestra el mensaje.", 'precios = {"pan": 2}\n[[try]]:\n    print(precios["sal"])\n[[except]] [[KeyError]]:\n    print("No existe")', ["catch", "ValueError", "if"], "No existe"),
 O("Ordena para atrapar la división entre cero y mostrar el mensaje.", 'try:\n    x = 5\n    print(x / 0)\nexcept ZeroDivisionError as e:\n    print(x, e)', "5 division by zero"),
 W("Lee un texto. Si es un número entero muestra su doble; si no, muestra No es un número.",
   'try:\n    print(int(input()) * 2)\nexcept ValueError:\n    print("No es un número")', [(["8"], "16"), (["ocho"], "No es un número")], "int() lanza ValueError."),
 W("Escribe dividir(a, b) que lance ValueError(\"divisor cero\") si b es 0. Lee dos enteros y muestra el resultado o el mensaje del error.",
   'def dividir(a, b):\n    if b == 0:\n        raise ValueError("divisor cero")\n    return a / b\n\ntry:\n    print(dividir(int(input()), int(input())))\nexcept ValueError as e:\n    print(e)',
   [(["9", "3"], "3.0"), (["1", "0"], "divisor cero")], "raise dentro de la función, try al llamarla."),
], "`try`, `except`, `else`, `finally` y `raise`.", "Funciones (lección 13), diccionarios e `int(input())`.")

leccion(18, "Archivos: leer y escribir", r'''
Un archivo es como un cuaderno: lo abres, lees o escribes, y lo cierras. Así los datos siguen existiendo cuando el programa termina.

```
with open("nota.txt", "w") as f:
    f.write("Hola\n")
    f.write("Chao\n")

with open("nota.txt") as f:
    for linea in f:
        print(linea.strip())
```

Salida:

```
Hola
Chao
```

`with` cierra el archivo solo, incluso si hay un error.

Modos:
`"r"` leer (es el normal)
`"w"` escribir desde cero (borra lo que había)
`"a"` agregar al final

`f.read()` entrega todo el texto, `f.readlines()` una lista de líneas y `write()` no pone el salto de línea: lo pones tú con `\n`.

Traza del ejemplo:
Se crea `nota.txt` vacío
Se escriben dos líneas y se cierra
Se abre para leer; cada vuelta entrega una línea con su `\n`
`strip()` quita ese salto antes de mostrar

Errores comunes:
`FileNotFoundError`: intentaste leer un archivo que no existe.
Abrir con `"w"` un archivo importante lo vacía.
`TypeError: write() argument must be str`: convierte números con `str()` o una f-string.

Idea clave: `with open(...)`, elige bien el modo y lee lo que escribiste.
''', [
 P("¿Qué se imprime?", 'with open("a.txt", "w") as f:\n    f.write("uno")\nwith open("a.txt", "w") as f:\n    f.write("dos")\nwith open("a.txt") as f:\n    print(f.read())', "dos", "unodos", "uno"),
 F("Agrega una línea sin borrar lo anterior.", 'with open("a.txt", "w") as f:\n    f.write("pan\\n")\n[[with]] open("a.txt", [["a"]]) as f:\n    f.write("sal\\n")\nwith open("a.txt") as f:\n    print(f.[[read]]())', ['"w"', '"r"', "load"], "pan\nsal"),
 X("Quieres guardar el número y leerlo, pero falla. Corrígelo.",
   'n = int(input())\nwith open("n.txt", "w") as f:\n    f.write(n)\nwith open("n.txt") as f:\n    print(f.read())',
   'n = int(input())\nwith open("n.txt", "w") as f:\n    f.write(str(n))\nwith open("n.txt") as f:\n    print(f.read())',
   [(["5"], "5"), (["42"], "42")], "write() solo acepta texto."),
 W("Lee 3 productos, guárdalos en lista.txt (uno por línea) y luego lee el archivo mostrando cada uno numerado: 1. pan",
   'with open("lista.txt", "w") as f:\n    for i in range(3):\n        f.write(input() + "\\n")\n\nwith open("lista.txt") as f:\n    for n, linea in enumerate(f, 1):\n        print(f"{n}. {linea.strip()}")',
   [(["pan", "sal", "uva"], "1. pan\n2. sal\n3. uva"), (["a", "b", "c"], "1. a\n2. b\n3. c")], "Primero escribe todo, después lee con enumerate."),
 W("Reto: lee una línea de enteros, guárdalos en datos.txt uno por línea, léelos del archivo y muestra la suma.",
   'with open("datos.txt", "w") as f:\n    for x in input().split():\n        f.write(x + "\\n")\n\nwith open("datos.txt") as f:\n    print(sum(int(l) for l in f))',
   [(["1 2 3"], "6"), (["10 -4"], "6")], "Al leer, convierte cada línea con int()."),
], "`open`, `with`, modos `r` `w` `a`, `read` y `write`.", "Ciclos, cadenas y manejo de errores (lección 17).")

leccion(19, "Rutas, codificación y archivos binarios", r'''
Una ruta es la dirección de un archivo, como la dirección de una casa. El módulo `pathlib` las maneja igual en Windows, Linux y Android.

```
from pathlib import Path

carpeta = Path("datos")
carpeta.mkdir(exist_ok=True)
archivo = carpeta / "nota.txt"
archivo.write_text("año", encoding="utf-8")
print(archivo.name, archivo.suffix)
print(archivo.read_text(encoding="utf-8"))
```

Salida:

```
nota.txt .txt
año
```

`/` une partes de una ruta. `exists()` pregunta si está, `stem` es el nombre sin extensión y `glob("*.txt")` busca archivos.

La codificación dice cómo se convierten las letras en bytes. Usa siempre `encoding="utf-8"` para que tildes y ñ no se dañen.

Un archivo de texto entrega `str`. Uno binario (imágenes, PDF) entrega `bytes` y se abre con `"rb"` o `"wb"`, sin codificación.

```
b = "ñ".encode("utf-8")
print(len("ñ"), len(b))
```

Muestra `1 2`: una letra, dos bytes.

Traza del primer ejemplo:
`mkdir` crea la carpeta si no existe
`carpeta / "nota.txt"` arma la ruta, todavía no crea nada
`write_text` crea el archivo y lo llena

Errores comunes:
`FileNotFoundError` al escribir: la carpeta no existe.
`UnicodeDecodeError`: leíste con otra codificación o era un binario.

Idea clave: arma rutas con `Path`, di siempre la codificación y distingue texto de bytes.
''', [
 P("¿Qué se imprime?", 'from pathlib import Path\np = Path("fotos") / "playa.final.jpg"\nprint(p.stem, p.suffix)', "playa.final .jpg", "playa .final.jpg", "fotos .jpg"),
 F("Crea la carpeta y el archivo, y comprueba que existe.", 'from pathlib import Path\nd = Path("docs")\nd.[[mkdir]](exist_ok=True)\nr = d [[/]] "a.txt"\nr.write_text("hola", encoding=[["utf-8"]])\nprint(r.[[exists]]())', ["+", "create", "open"], "True"),
 X("El archivo es binario (bytes), pero se abre en modo texto. Corrígelo.",
   'datos = input().encode("utf-8")\nwith open("x.bin", "w") as f:\n    f.write(datos)\nwith open("x.bin") as f:\n    print(len(f.read()))',
   'datos = input().encode("utf-8")\nwith open("x.bin", "wb") as f:\n    f.write(datos)\nwith open("x.bin", "rb") as f:\n    print(len(f.read()))',
   [(["ñu"], "3"), (["sol"], "3"), (["año"], "4")], "Usa los modos wb y rb."),
 W("Lee un nombre de archivo (por ejemplo informe.pdf) y muestra su nombre sin extensión y su extensión, en dos líneas.",
   'from pathlib import Path\np = Path(input())\nprint(p.stem)\nprint(p.suffix)', [(["informe.pdf"], "informe\n.pdf"), (["a.txt"], "a\n.txt")], "Path(texto).stem y .suffix"),
 W("Reto: lee una frase, guárdala en datos/frase.txt con UTF-8, léela y muestra cuántos caracteres y cuántos bytes tiene, en una línea.",
   'from pathlib import Path\nd = Path("datos")\nd.mkdir(exist_ok=True)\nr = d / "frase.txt"\nr.write_text(input(), encoding="utf-8")\nt = r.read_text(encoding="utf-8")\nprint(len(t), len(r.read_bytes()))',
   [(["año"], "3 4"), (["hola"], "4 4")], "read_bytes() entrega los bytes."),
], "`pathlib`, `encoding`, texto frente a binario.", "Archivos (lección 18).")

leccion(20, "Serialización: JSON, CSV y pickle", r'''
Serializar es empacar datos para guardarlos o enviarlos, como desarmar un mueble para mudarlo y luego armarlo.

JSON sirve para listas y diccionarios, y lo entienden todos los lenguajes:

```
import json

agenda = [{"nombre": "Ana", "edad": 20}]
with open("agenda.json", "w", encoding="utf-8") as f:
    json.dump(agenda, f)

with open("agenda.json", encoding="utf-8") as f:
    print(json.load(f))
```

`dump` y `load` trabajan con archivos; `dumps` y `loads` con textos.

CSV es una tabla en texto, una fila por línea:

```
import csv

with open("v.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["producto", "total"])
    w.writerow(["pan", 5])

with open("v.csv", newline="") as f:
    for fila in csv.DictReader(f):
        print(fila["producto"], int(fila["total"]))
```

`pickle` guarda casi cualquier objeto de Python en bytes (`"wb"` y `"rb"`). Nunca abras un pickle de origen desconocido: puede ejecutar código.

Traza: `dump` convierte la lista en texto y lo escribe; `load` lee el texto y reconstruye la lista.

Errores comunes:
`json.JSONDecodeError`: el texto no es JSON válido (por ejemplo, comillas simples).
En CSV todo se lee como texto: convierte con `int()`.
JSON convierte las tuplas en listas y las claves numéricas en texto.

Idea clave: JSON para datos generales, CSV para tablas, pickle solo para tus propios archivos.
''', [
 P("¿Qué se imprime?", 'import json\nd = json.loads(json.dumps({1: (2, 3)}))\nprint(d)', "{'1': [2, 3]}", "{1: (2, 3)}", "{'1': (2, 3)}"),
 F("Guarda y recupera una lista con JSON.", 'import json\nwith open("a.json", "w") as f:\n    json.[[dump]]([1, 2], f)\nwith open("a.json") as f:\n    print(json.[[load]](f))', ["dumps", "loads", "read"], "[1, 2]"),
 X("Las ventas del CSV se concatenan en vez de sumarse. Arréglalo.",
   'import csv\nwith open("v.csv", "w", newline="") as f:\n    csv.writer(f).writerow(input().split())\nwith open("v.csv", newline="") as f:\n    for fila in csv.reader(f):\n        print(fila[0] + fila[1])',
   'import csv\nwith open("v.csv", "w", newline="") as f:\n    csv.writer(f).writerow(input().split())\nwith open("v.csv", newline="") as f:\n    for fila in csv.reader(f):\n        print(int(fila[0]) + int(fila[1]))',
   [(["2 3"], "5"), (["10 20"], "30")], "Lo que lee csv es texto."),
 W("Lee nombre y edad, crea un diccionario, conviértelo a texto JSON y muéstralo. Luego recupéralo y muestra la edad más 1.",
   'import json\nd = {"nombre": input(), "edad": int(input())}\ns = json.dumps(d)\nprint(s)\nprint(json.loads(s)["edad"] + 1)',
   [(["Ana", "20"], '{"nombre": "Ana", "edad": 20}\n21'), (["Leo", "7"], '{"nombre": "Leo", "edad": 7}\n8')], "json.dumps y json.loads."),
 W("Reto: lee 2 ventas como producto y monto (\"pan 5\"), guárdalas en ventas.csv, léelas y muestra el total.",
   'import csv\nwith open("ventas.csv", "w", newline="") as f:\n    w = csv.writer(f)\n    for i in range(2):\n        w.writerow(input().split())\n\ntotal = 0\nwith open("ventas.csv", newline="") as f:\n    for producto, monto in csv.reader(f):\n        total += int(monto)\nprint(total)',
   [(["pan 5", "sal 3"], "8"), (["a 100", "b 1"], "101")], "writerow con la lista de split()."),
], "`json`, `csv` y `pickle`, con sus precauciones.", "Archivos y rutas (lecciones 18 y 19), diccionarios y listas.")

MOD = {"saludos.py": 'def hola(n):\n    return "Hola " + n\n\nif __name__ == "__main__":\n    print("directo")\n'}

leccion(21, "Modularización: módulos e import", r'''
Un módulo es un archivo `.py`. Es como tener las herramientas en cajones: cada cajón guarda cosas de un tema y las sacas cuando las necesitas.

Archivo `calculos.py`:

```
def doble(x):
    return x * 2
```

Archivo `main.py`, en la misma carpeta:

```
import calculos
from calculos import doble

print(calculos.doble(4))
print(doble(5))
```

Salida:

```
8
10
```

Formas de importar:
`import math` y usas `math.sqrt(9)`
`from math import sqrt` y usas `sqrt(9)`
`import math as m` le pone un apodo

Python trae muchos módulos listos, como `math` y `random`.

Traza: al importar, Python busca el archivo, ejecuta su contenido una sola vez y te deja usar sus nombres.

Errores comunes:
`ModuleNotFoundError`: el nombre está mal o el archivo no está donde Python busca.
`ImportError: cannot import name`: ese nombre no existe en el módulo.
No llames a tu archivo `random.py` o `math.py`: tapa al módulo de verdad.

Idea clave: separa por temas y usa `import` en lugar de copiar y pegar.
''', [
 P("Con saludos.py definiendo hola(n), ¿qué se imprime?", 'from saludos import hola\nprint(hola("Eva"))', "Hola Eva", "directo y luego Hola Eva", "Error", salida="Hola Eva", archivos=MOD),
 F("Usa el módulo math de dos formas.", '[[import]] math\n[[from]] math [[import]] floor\nprint(math.sqrt(16))\nprint(floor(3.9))', ["include", "using", "as"], "4.0\n3"),
 X("El módulo se importó con un apodo, pero se usa su nombre original. Corrígelo.",
   'import math as m\nprint(math.factorial(int(input())))', 'import math as m\nprint(m.factorial(int(input())))',
   [(["4"], "24"), (["5"], "120")], "Si usas as, el nombre nuevo es el que vale."),
 W("Usando math, lee el radio de un círculo y muestra su área con 2 decimales.",
   'import math\nr = float(input())\nprint(f"{math.pi * r ** 2:.2f}")', [(["1"], "3.14"), (["2"], "12.57")], "math.pi y f\"{x:.2f}\""),
 W("Reto: lee dos enteros y muestra su máximo común divisor y su mínimo común múltiplo (math.gcd y math.lcm), en una línea.",
   'from math import gcd, lcm\na = int(input())\nb = int(input())\nprint(gcd(a, b), lcm(a, b))', [(["12", "18"], "6 36"), (["5", "7"], "1 35")], "from math import gcd, lcm"),
], "Módulos propios y de la biblioteca, `import`, `from` y `as`.", "Funciones (lecciones 13 y 14) y archivos.")

PAQ = {"tienda/__init__.py": "", "tienda/precios.py": "IVA = 16\n\ndef con_iva(p):\n    return p + p * IVA // 100\n"}

leccion(22, "Paquetes y __name__", r'''
Si un módulo es un cajón, un paquete es el mueble que agrupa varios cajones: una carpeta con módulos y un archivo `__init__.py`.

```
tienda/
    __init__.py
    precios.py
main.py
```

En `main.py`:

```
from tienda import precios
from tienda.precios import con_iva
```

`__init__.py` puede estar vacío; marca la carpeta como paquete y puede preparar cosas al importarlo.

Cada módulo tiene una variable `__name__`. Si ejecutas el archivo directamente vale `"__main__"`; si lo importas, vale el nombre del módulo.

```
def principal():
    print("Programa iniciado")

if __name__ == "__main__":
    principal()
```

Así el archivo se puede importar sin que arranque solo.

Traza de `import utilidades`:
Python ejecuta el archivo
`__name__` vale `"utilidades"`
La condición es falsa y no se llama `principal()`

Errores comunes:
Olvidar las comillas o los guiones bajos dobles de `"__main__"`.
Importaciones circulares: `a` importa `b` y `b` importa `a`.
Ejecutar desde otra carpeta y que no encuentre el paquete.

Idea clave: paquetes para ordenar proyectos; el `if __name__` para lo que solo debe correr al ejecutar.
''', [
 P("Con saludos.py (tiene un if __name__ que imprime \"directo\"), ¿qué se imprime?", 'import saludos\nprint(saludos.__name__)', "saludos", "directo y luego __main__", "__main__", archivos=MOD),
 P("En tienda/precios.py, IVA es 16 y con_iva(p) devuelve p + p * IVA // 100. ¿Qué se imprime?", 'from tienda.precios import con_iva\nprint(con_iva(100))', "116", "100", "16", archivos=PAQ),
 F("Haz que principal() solo se llame al ejecutar el archivo.", 'def principal():\n    print("inicio")\n\n[[if]] [[__name__]] == [["__main__"]]:\n    principal()', ["__init__", '"main"', "while"], "inicio"),
 X("La condición está mal y el programa no muestra nada. Corrígela.",
   'def principal():\n    print(input())\n\nif __name__ == "main":\n    principal()', 'def principal():\n    print(input())\n\nif __name__ == "__main__":\n    principal()',
   [(["listo"], "listo"), (["ok"], "ok")], "El valor lleva dos guiones bajos a cada lado."),
 W("Escribe las funciones subtotal(precio, cantidad) y principal(), que lee ambos enteros y muestra el subtotal. Llama a principal() con el if de __name__.",
   'def subtotal(precio, cantidad):\n    return precio * cantidad\n\ndef principal():\n    p = int(input())\n    c = int(input())\n    print(subtotal(p, c))\n\nif __name__ == "__main__":\n    principal()',
   [(["5", "3"], "15"), (["20", "4"], "80")], "Define las dos funciones y termina con el if."),
], "Paquetes, `__init__.py` y `if __name__ == \"__main__\"`.", "Módulos e `import` (lección 21).")
