from comun import *

leccion(12, "Conjuntos", r'''
Un conjunto (`set`) guarda valores sin repetir y sin orden.

```
colores = {"rojo", "azul", "rojo"}
print(len(colores))
```

Salida:

```
2
```

Un conjunto vacío se crea con `set()`; `{}` es un diccionario vacío.

`add(x)` agrega y `discard(x)` quita. `x in conjunto` es muy rápido.

Para quitar repetidos de una lista: `set(lista)`. Como no tiene orden, si quieres mostrarlo ordenado usa `sorted()`.

Operaciones como en matemáticas:

```
a = {1, 2, 3}
b = {3, 4}
print(a | b)
print(a & b)
print(a - b)
```

Salida:

```
{1, 2, 3, 4}
{3}
{1, 2}
```

`|` unión (todos), `&` intersección (los comunes), `-` diferencia (los de a que no están en b).
''', [
 P("¿Qué se imprime?", 'x = set([1, 1, 2, 2, 2, 3])\nprint(len(x))', "3", "6", "2"),
 F("Muestra los alumnos que están en los dos cursos y los que solo están en el primero.", 'mat = {"Ana", "Luis"}\nfis = {"Luis", "Eva"}\nprint(mat [[&]] fis)\nprint(mat [[-]] fis)', ["|", "+"], "{'Luis'}\n{'Ana'}"),
 O("Ordena para mostrar los números sin repetir y ordenados.", 'datos = [3, 1, 3, 2]\nunicos = set(datos)\nordenados = sorted(unicos)\nprint(ordenados)', "[1, 2, 3]"),
 W("Lee una línea de palabras separadas por espacio y muestra cuántas palabras distintas hay (sin importar mayúsculas).",
   'print(len(set(input().lower().split())))', [(["Sol sol mar"], "2"), (["a b c a"], "3")], "lower(), split() y set()."),
 W("Lee dos líneas de nombres separados por espacio. Muestra, en orden alfabético y separados por espacio, los que aparecen en ambas. Si no hay, muestra Ninguno.",
   'a = set(input().split())\nb = set(input().split())\ncomunes = sorted(a & b)\nif comunes:\n    print(" ".join(comunes))\nelse:\n    print("Ninguno")',
   [(["Eva Ana Luis", "Luis Eva Pia"], "Eva Luis"), (["a b", "c d"], "Ninguno")], "Intersección, sorted() y join()."),
], "Conjuntos, `add`, unión, intersección y diferencia.", "Listas (lección 9) y diccionarios (lección 11).")

leccion(13, "Funciones: parámetros y retorno", r'''
Una función es como una receta: le das un nombre, recibe ingredientes y devuelve un plato. La escribes una vez y la usas cuantas veces quieras.

```
def saludar(nombre):
    return f"Hola {nombre}"

print(saludar("Ana"))
```

`def` la crea, `nombre` es el parámetro (el hueco) y `"Ana"` el argumento (lo que metes en el hueco). `return` devuelve el resultado.

Un valor por defecto se usa si no das ese argumento:

```
def precio_final(precio, iva=16):
    total = precio + precio * iva / 100
    return total

print(precio_final(100))
print(precio_final(100, iva=8))
```

Salida:

```
116.0
108.0
```

Paso a paso en `precio_final(100)`:
`precio` vale 100 e `iva` vale 16
`total` vale 100 + 16.0 = 116.0
`return` entrega 116.0 y `print` lo muestra

`print` muestra algo en pantalla; `return` entrega un valor para seguir usándolo. Una función sin `return` entrega `None`. Puedes devolver varios valores: `return a, b`.

Errores comunes:
`TypeError: ... missing 1 required positional argument`: te faltó un argumento.
Los parámetros con valor por defecto van al final.
No uses una lista como valor por defecto: se comparte entre llamadas. Usa `None` y créala dentro.

Idea clave: entra por los parámetros, sale por `return`.
''', [
 P("¿Qué se imprime?", 'def doble(x):\n    print(x * 2)\n\nr = doble(4)\nprint(r)', "8 y luego None", "8 y luego 8", "Solo 8", salida="8\nNone"),
 F("Completa la función con un valor por defecto.", '[[def]] potencia(base, exp[[=]]2):\n    [[return]] base ** exp\n\nprint(potencia(5))\nprint(potencia(2, 3))', ["print", ":", "func"], "25\n8"),
 X("La función debe devolver el área, pero el programa muestra None. Corrígelo.",
   'def area(base, altura):\n    print(base * altura)\n\ntotal = area(int(input()), int(input()))\nprint("Área:", total)',
   'def area(base, altura):\n    return base * altura\n\ntotal = area(int(input()), int(input()))\nprint("Área:", total)',
   [(["3", "4"], "Área: 12"), (["5", "5"], "Área: 25")], "Cambia print por return dentro de la función."),
 W("Escribe la función calcular(a, b, op=\"+\") que sume o reste según op. Lee dos enteros y muestra la suma y luego la resta.",
   'def calcular(a, b, op="+"):\n    if op == "+":\n        return a + b\n    return a - b\n\na = int(input())\nb = int(input())\nprint(calcular(a, b))\nprint(calcular(a, b, "-"))',
   [(["8", "3"], "11\n5"), (["1", "9"], "10\n-8")], "Un if según op, con return en cada caso."),
 W("Reto: escribe contar_vocales(texto) que devuelva cuántas vocales (sin tildes) tiene. Lee una frase y muestra el resultado.",
   'def contar_vocales(texto):\n    total = 0\n    for c in texto.lower():\n        if c in "aeiou":\n            total += 1\n    return total\n\nprint(contar_vocales(input()))',
   [(["Hola Mundo"], "4"), (["PYTHON"], "1"), (["xyz"], "0")], "Recorre texto.lower() y usa in \"aeiou\"."),
], "`def`, parámetros, argumentos, `return` y valores por defecto.", "Ciclos, condicionales y métodos de cadenas (lecciones 6 a 8).")

leccion(14, "Funciones avanzadas", r'''
Piensa en una bolsa de mercado: metes los productos que quieras. `*args` junta todos los argumentos sueltos en una tupla, y `**kwargs` junta los que tienen nombre en un diccionario.

```
def sumar(*args):
    return sum(args)

def ficha(**datos):
    for k, v in datos.items():
        print(k, v)

print(sumar(1, 2, 3))
ficha(nombre="Ana", edad=20)
```

`lambda` es una función corta de una sola expresión. Se usa mucho para decir por qué ordenar:

```
personas = [("Ana", 30), ("Luis", 18)]
print(sorted(personas, key=lambda p: p[1]))
```

Las funciones son valores: puedes guardarlas, pasarlas a otra función o meterlas en un diccionario.

```
def aplicar(f, x):
    return f(x)

print(aplicar(lambda n: n * n, 4))
```

Recursión: una función que se llama a sí misma con un problema más pequeño. Necesita un caso base para detenerse.

```
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)
```

Traza de `factorial(3)`:
`3 * factorial(2)`
`factorial(2)` es `2 * factorial(1)`
`factorial(1)` es 1, el caso base
Se regresa: 2 * 1 = 2, y 3 * 2 = 6

Errores comunes:
Sin caso base aparece `RecursionError: maximum recursion depth exceeded`.
Escribir `f` entrega la función; `f()` la ejecuta.

Idea clave: una función puede recibir cualquier cantidad de datos, incluso otras funciones.
''', [
 P("¿Qué se imprime?", 'def f(*args):\n    return len(args), args[-1]\n\nprint(f(4, 5, 6))', "(3, 6)", "(1, 6)", "15"),
 F("Ordena por longitud y suma cualquier cantidad de números.", 'def total([[*]]nums):\n    return sum(nums)\n\np = ["mango", "uva", "pera"]\nprint(sorted(p, [[key]]=[[lambda]] x: len(x)))\nprint(total(1, 2, 3, 4))', ["**", "def", "order"], "['uva', 'pera', 'mango']\n10"),
 X("Esta función recursiva nunca se detiene. Añade el caso base: la suma desde 0 es 0.",
   'def suma(n):\n    return n + suma(n - 1)\n\nprint(suma(int(input())))',
   'def suma(n):\n    if n <= 0:\n        return 0\n    return n + suma(n - 1)\n\nprint(suma(int(input())))',
   [(["3"], "6"), (["10"], "55")], "Si n es 0 o menos, devuelve 0."),
 W("Escribe mayor(*nums) que devuelva el mayor. Lee una línea de enteros y muéstralo usando mayor(*lista).",
   'def mayor(*nums):\n    return max(nums)\n\nlista = [int(x) for x in input().split()]\nprint(mayor(*lista))',
   [(["3 9 2"], "9"), (["-5 -1"], "-1")], "El * también sirve para repartir una lista al llamar."),
 W("Reto: crea un diccionario de operaciones con lambdas para + y *. Lee dos enteros y el símbolo, y muestra el resultado.",
   'ops = {"+": lambda a, b: a + b, "*": lambda a, b: a * b}\na = int(input())\nb = int(input())\ns = input()\nprint(ops[s](a, b))',
   [(["3", "4", "+"], "7"), (["3", "4", "*"], "12")], "ops[s](a, b) llama a la función guardada."),
], "`*args`, `**kwargs`, `lambda`, recursión y funciones como valores.", "Funciones (lección 13), tuplas y diccionarios (lecciones 10 y 11).")

leccion(15, "Alcance de variables", r'''
El alcance es desde dónde se puede ver una variable.

Una variable creada dentro de una función es local: solo existe allí. Una creada fuera es global: se puede leer desde cualquier parte.

```
x = 10

def cambiar():
    x = 99
    print("dentro", x)

cambiar()
print("fuera", x)
```

Salida:

```
dentro 99
fuera 10
```

Asignar dentro de la función crea otra `x`, local. Si de verdad quieres cambiar la global, se declara con `global x`, pero casi siempre es mejor recibir el dato y devolver el resultado:

```
def sumar_uno(n):
    return n + 1

x = sumar_uno(x)
```

Si usas una variable local antes de darle valor aparece `UnboundLocalError`.

Con listas hay una diferencia: modificar la lista (`append`) sí afecta a la de fuera, porque es el mismo objeto.
''', [
 P("¿Qué se imprime?", 'n = 1\ndef f():\n    n = 2\nf()\nprint(n)', "1", "2", "Error"),
 F("Haz que la función cambie el contador global.", 'contador = 0\n\ndef sumar():\n    [[global]] contador\n    contador [[+=]] 1\n\nsumar()\nsumar()\nprint(contador)', ["local", "=", "return"], "2"),
 P("¿Qué se imprime?", 'datos = []\ndef agregar():\n    datos.append(1)\nagregar()\nagregar()\nprint(len(datos))', "2", "0", "Error"),
 X("Falla con UnboundLocalError. Arréglalo sin usar global: que la función reciba el total y devuelva el nuevo.",
   'total = 0\ndef agregar(x):\n    total = total + x\n\nagregar(int(input()))\nagregar(int(input()))\nprint(total)',
   'total = 0\ndef agregar(total, x):\n    return total + x\n\ntotal = agregar(total, int(input()))\ntotal = agregar(total, int(input()))\nprint(total)',
   [(["2", "3"], "5"), (["10", "1"], "11")], "def agregar(total, x): return total + x"),
 O("Ordena las líneas para que muestre 16.", 'def cuadrado(n):\n    return n * n\nbase = cuadrado(2)\nresultado = cuadrado(base)\nprint(resultado)', "16"),
], "Variables locales y globales, `global` y por qué preferir `return`.", "Funciones (lecciones 13 y 14) y listas (lección 9).")

leccion(16, "Comprensiones de listas", r'''
Una comprensión crea una lista en una sola línea. En vez de:

```
cuadrados = []
for n in range(5):
    cuadrados.append(n * n)
```

se escribe:

```
cuadrados = [n * n for n in range(5)]
```

Se lee: "n por n, para cada n en el rango". Puedes filtrar con `if` al final:

```
pares = [n for n in range(10) if n % 2 == 0]
print(pares)
```

Salida:

```
[0, 2, 4, 6, 8]
```

También hay para diccionarios y conjuntos:

```
largos = {p: len(p) for p in ["sol", "luna"]}
iniciales = {p[0] for p in ["ana", "alex"]}
```

Y sirven para leer números de una línea: `[int(x) for x in input().split()]`. Si se vuelve difícil de leer, usa un `for` normal.
''', [
 P("¿Qué se imprime?", 'print([x * 2 for x in range(4) if x > 1])', "[4, 6]", "[2, 4, 6]", "[0, 2, 4, 6]"),
 F("Convierte a mayúsculas solo los nombres cortos.", 'n = ["ana", "roberto", "eva"]\nc = [x.upper() [[for]] x [[in]] n [[if]] len(x) == 3]\nprint(c)', ["while", "of"], "['ANA', 'EVA']"),
 O("Ordena para mostrar los cuadrados de los números leídos.", 'linea = input()\nnums = [int(x) for x in linea.split()]\ncuad = [n * n for n in nums]\nprint(cuad)', "[4, 9]", entradas=["2 3"]),
 W("Lee una línea de enteros y muestra la lista de los que son mayores que 10.",
   'nums = [int(x) for x in input().split()]\nprint([n for n in nums if n > 10])',
   [(["5 12 30 7"], "[12, 30]"), (["1 2"], "[]")], "Dos comprensiones: convertir y filtrar."),
 W("Reto: escribe precios_con_iva(precios) que devuelva un diccionario con cada precio aumentado en un 10 por ciento (precio + precio // 10). Muestra el resultado para {\"pan\": 20, \"leche\": 30}.",
   'def precios_con_iva(precios):\n    return {k: v + v // 10 for k, v in precios.items()}\n\nprint(precios_con_iva({"pan": 20, "leche": 30}))',
   [([], "{'pan': 22, 'leche': 33}")], "{k: ... for k, v in precios.items()}"),
], "Comprensiones de listas, diccionarios y conjuntos con filtro.", "Ciclos, listas, diccionarios y funciones (lecciones 8 a 14).")
