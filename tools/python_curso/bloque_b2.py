from comun import *

leccion(23, "Entornos virtuales y pip", r'''
Cada proyecto puede necesitar versiones distintas de las mismas librerías. Un entorno virtual es una carpeta con su propio Python y sus propios paquetes.

Se usa desde la consola:

```
python -m venv .venv
source .venv/Scripts/activate
pip install requests
pip freeze > requirements.txt
deactivate
```

La segunda línea es para Git Bash en Windows. En Linux o Mac es `source .venv/bin/activate`.

`pip` instala paquetes. `pip freeze` lista lo instalado con su versión, por ejemplo `requests==2.32.3`. Quien descargue tu proyecto hace:

```
pip install -r requirements.txt
```

No subas `.venv` a Git: añádelo a `.gitignore`.

Estos comandos necesitan una computadora; dentro de la app practicarás las ideas y el manejo del texto de `requirements.txt`.
''', [
 C("¿Para qué sirve un entorno virtual?", "Aislar las librerías de cada proyecto", "Hacer que Python corra más rápido", "Guardar copias del código"),
 C("¿Qué comando instala todo lo que lista requirements.txt?", "pip install -r requirements.txt", "pip freeze requirements.txt", "python -m venv requirements.txt"),
 C("¿Qué se debe añadir a .gitignore?", "La carpeta .venv", "El archivo requirements.txt", "El archivo main.py"),
 W("Lee una línea de requirements como requests==2.32.3 y muestra el nombre y la versión en dos líneas.",
   'nombre, version = input().split("==")\nprint(nombre)\nprint(version)', [(["requests==2.32.3"], "requests\n2.32.3"), (["numpy==2.0"], "numpy\n2.0")], "split(\"==\")"),
 W("Reto: lee 3 líneas paquete==versión, guárdalas en requirements.txt, léelo y muestra solo los nombres en orden alfabético, separados por coma.",
   'with open("requirements.txt", "w") as f:\n    for i in range(3):\n        f.write(input() + "\\n")\nwith open("requirements.txt") as f:\n    nombres = [l.split("==")[0] for l in f]\nprint(",".join(sorted(nombres)))',
   [(["torch==2", "numpy==1", "pillow==9"], "numpy,pillow,torch"), (["c==1", "a==2", "b==3"], "a,b,c")], "Escribe, lee y usa sorted()."),
], "Entornos virtuales, `pip` y `requirements.txt`.", "Consola, módulos (lección 21) y archivos.")

leccion(24, "datetime, random y os", r'''
Python trae una biblioteca estándar muy completa.

`datetime` maneja fechas:

```
from datetime import date, timedelta

hoy = date(2026, 12, 14)
print(hoy + timedelta(days=20))
print(hoy.strftime("%d/%m/%Y"))
print((date(2026, 12, 31) - hoy).days)
```

Salida:

```
2027-01-03
14/12/2026
17
```

`date.today()` da la fecha actual.

`random` genera azar: `random.randint(1, 6)`, `random.choice(lista)`, `random.shuffle(lista)`. Con `random.seed(1)` la secuencia se repite, útil para probar.

`os` habla con el sistema: `os.getcwd()`, `os.listdir()`, `os.path.exists(r)`, `os.remove(r)`, `os.makedirs(r, exist_ok=True)`.
''', [
 P("¿Qué se imprime?", 'from datetime import date, timedelta\nd = date(2026, 1, 31)\nprint(d + timedelta(days=1))', "2026-02-01", "2026-01-32", "2026-02-31"),
 F("Lanza un dado y comprueba que está en rango.", 'import [[random]]\nn = random.[[randint]](1, 6)\nprint(1 <= n <= 6)\nprint(random.[[choice]](["sol"]))', ["randrange10", "pick", "math"], "True\nsol"),
 O("Ordena para crear un archivo, comprobarlo y borrarlo.", 'import os\nruta = os.path.basename("docs/a.txt")\nopen(ruta, "w").close()\nprint(os.path.exists(ruta))\nos.remove(ruta)', "True"),
 W("Lee año, mes y día (tres enteros) y muestra la fecha como dd/mm/aaaa.",
   'from datetime import date\nd = date(int(input()), int(input()), int(input()))\nprint(d.strftime("%d/%m/%Y"))', [(["2026", "3", "5"], "05/03/2026"), (["2000", "12", "31"], "31/12/2000")], "strftime(\"%d/%m/%Y\")"),
 W("Reto: lee una fecha como 2026-12-24 y muestra cuántos días faltan desde el 2026-12-14.",
   'from datetime import date\na, m, d = [int(x) for x in input().split("-")]\nprint((date(a, m, d) - date(2026, 12, 14)).days)', [(["2026-12-24"], "10"), (["2027-01-14"], "31")], "Restar dos date da un timedelta."),
], "`datetime`, `random` y `os`.", "Módulos (lección 21), archivos y `split`.")

leccion(25, "Pruebas automáticas", r'''
Una prueba es código que comprueba que tu código hace lo que debe. Si algo se rompe, te avisa enseguida.

La forma más simple es `assert`: si la condición es falsa, da `AssertionError`.

```
def doble(x):
    return x * 2

assert doble(2) == 4
assert doble(0) == 0
print("Todo bien")
```

`unittest` viene con Python:

```
import unittest

class PruebaDoble(unittest.TestCase):
    def test_positivo(self):
        self.assertEqual(doble(3), 6)

unittest.main()
```

`pytest` se instala con `pip` y es más corto: funciones que empiezan con `test_` y usan `assert`. Se corre con `pytest` en la consola.

Prueba casos normales y casos límite: cero, negativos, lista vacía.
''', [
 P("¿Qué se imprime?", 'try:\n    assert 2 + 2 == 5\n    print("pasa")\nexcept AssertionError:\n    print("falla")', "falla", "pasa", "Nada"),
 C("¿Cómo debe empezar el nombre de una función para que pytest la encuentre?", "test_", "prueba_", "check"),
 F("Completa las pruebas.", 'def es_par(n):\n    return n % 2 == 0\n\n[[assert]] es_par(4) == [[True]]\nassert es_par(3) == [[False]]\nprint("ok")', ["test", "None"], "ok"),
 X("Las pruebas fallan porque la función no trata bien la lista vacía. Arréglala para que devuelva 0.",
   'def promedio(l):\n    return sum(l) / len(l)\n\nnums = [int(x) for x in input().split()]\nprint(promedio(nums))',
   'def promedio(l):\n    if not l:\n        return 0\n    return sum(l) / len(l)\n\nnums = [int(x) for x in input().split()]\nprint(promedio(nums))',
   [(["2 4"], "3.0"), ([""], "0")], "if not l: return 0"),
 W("Escribe es_bisiesto(a): divisible entre 4 y no entre 100, o divisible entre 400. Lee un año y muestra True o False.",
   'def es_bisiesto(a):\n    return (a % 4 == 0 and a % 100 != 0) or a % 400 == 0\n\nprint(es_bisiesto(int(input())))', [(["2028"], "True"), (["1900"], "False"), (["2000"], "True"), (["2027"], "False")], "Combina and, or y %."),
], "`assert`, `unittest`, `pytest` y casos límite.", "Funciones, módulos y excepciones (lecciones 13 a 22).")

leccion(26, "Clases y objetos", r'''
Una clase es un molde y un objeto es lo que sale del molde. La clase `Perro` describe qué datos tiene un perro y qué sabe hacer.

```
class Perro:
    def __init__(self, nombre):
        self.nombre = nombre

    def ladrar(self):
        return f"{self.nombre}: guau"

p = Perro("Toby")
print(p.ladrar())
```

`__init__` se ejecuta al crear el objeto y guarda sus datos. `self` es el propio objeto.

Los datos se llaman atributos (`p.nombre`) y las funciones de la clase, métodos (`p.ladrar()`). Cada objeto tiene sus propios atributos.

Un atributo definido dentro de la clase, fuera de los métodos, lo comparten todos los objetos.
''', [
 P("¿Qué se imprime?", 'class C:\n    def __init__(self):\n        self.n = 0\n    def sube(self):\n        self.n += 1\n\na = C()\nb = C()\na.sube()\na.sube()\nprint(a.n, b.n)', "2 0", "2 2", "0 0"),
 F("Completa la clase.", '[[class]] Libro:\n    def [[__init__]](self, titulo):\n        [[self]].titulo = titulo\n\nl = Libro("Python")\nprint(l.titulo)', ["def", "__main__", "this"], "Python"),
 O("Ordena la clase y su uso.", 'class Gato:\n    def maullar(self):\n        return "miau"\ng = Gato()\nprint(g.maullar())', "miau"),
 W("Crea la clase Rectangulo(base, altura) con el método area(). Lee los dos enteros y muestra el área.",
   'class Rectangulo:\n    def __init__(self, base, altura):\n        self.base = base\n        self.altura = altura\n\n    def area(self):\n        return self.base * self.altura\n\nr = Rectangulo(int(input()), int(input()))\nprint(r.area())', [(["3", "4"], "12"), (["10", "2"], "20")], "Guarda base y altura en self."),
 W("Reto: crea Cuenta con saldo 0, depositar(m) y retirar(m), que no permite dejar saldo negativo. Lee depósito y retiro y muestra el saldo.",
   'class Cuenta:\n    def __init__(self):\n        self.saldo = 0\n\n    def depositar(self, m):\n        self.saldo += m\n\n    def retirar(self, m):\n        if m <= self.saldo:\n            self.saldo -= m\n\nc = Cuenta()\nc.depositar(int(input()))\nc.retirar(int(input()))\nprint(c.saldo)', [(["100", "30"], "70"), (["50", "80"], "50")], "Retira solo si m <= saldo."),
], "`class`, `__init__`, `self`, atributos y métodos.", "Funciones (lección 13) y diccionarios.")
