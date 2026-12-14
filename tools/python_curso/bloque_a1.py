from comun import *

leccion(6, "Métodos de cadenas a fondo", r'''
Imagina que tienes una hoja escrita a mano y una caja de herramientas: tijeras para cortar, pegamento para unir, corrector para cambiar palabras. Los métodos de cadenas son esas herramientas. Se usan con un punto: `texto.metodo()`.

```
s = "  Ana,Luis,Eva  "
limpio = s.strip()
nombres = limpio.split(",")
print(nombres)
print(" - ".join(nombres))
```

Salida:

```
['Ana', 'Luis', 'Eva']
Ana - Luis - Eva
```

Paso a paso:
`strip()` quita los espacios de las puntas: `"Ana,Luis,Eva"`
`split(",")` corta en cada coma y entrega una lista de trozos
`" - ".join(nombres)` une los trozos poniendo `" - "` entre ellos

Otras herramientas:
`lower()` y `upper()` cambian a minúsculas o mayúsculas
`replace("a", "o")` cambia todas las apariciones
`find("n")` da la posición donde empieza, o `-1` si no está
`count("a")` cuenta cuántas veces aparece
`title()` pone la primera letra de cada palabra en mayúscula
`"{} tiene {}".format("Ana", 20)` rellena los huecos en orden

Cortes: `s[inicio:fin]` toma desde `inicio` hasta antes de `fin`. Se cuenta desde 0.

```
p = "Python"
print(p[0], p[0:3], p[3:], p[-1], p[::-1])
```

Salida:

```
P Pyt hon n nohtyP
```

Errores comunes:
Las cadenas no se modifican. `s.upper()` crea otra; si no la guardas, `s` queda igual.
`p[10]` da `IndexError: string index out of range`.
`"a" + 5` da `TypeError`: convierte con `str(5)`.

Idea clave: un método devuelve un texto nuevo, así que guárdalo o muéstralo.
''', [
 P("¿Qué se imprime?", 's = "hola"\ns.upper()\nprint(s)', "hola", "HOLA", "Error"),
 F("Limpia los espacios y separa las palabras.", 'frase = "  uno dos tres  "\npartes = frase.[[strip]]().[[split]]()\nprint(partes)',
   ["join", "replace"], "['uno', 'dos', 'tres']"),
 X("Este programa debería mostrar el nombre con la primera letra en mayúscula, pero muestra el original. Arréglalo.",
   'nombre = input()\nnombre.title()\nprint(nombre)', 'nombre = input()\nnombre = nombre.title()\nprint(nombre)',
   [(["ana pérez"], "Ana Pérez"), (["LUIS GIL"], "Luis Gil")], "El método devuelve un texto nuevo: guárdalo."),
 W("Lee una frase con input() y muestra cuántas palabras tiene.", 'frase = input()\nprint(len(frase.split()))',
   [(["el sol sale"], "3"), (["  hola   mundo  "], "2")], "split() sin nada separa por espacios."),
 W("Reto: lee un nombre escrito con espacios de sobra y mayúsculas mezcladas (por ejemplo '  mARía  '). Muestra: Hola, María. Tiene 5 letras.",
   'n = input().strip().title()\nprint(f"Hola, {n}. Tiene {len(n)} letras.")',
   [(["  mARía  "], "Hola, María. Tiene 5 letras."), ([" PEDRO "], "Hola, Pedro. Tiene 5 letras."), (["eva"], "Hola, Eva. Tiene 3 letras.")],
   "Primero strip(), luego title(), y usa len()."),
], "`strip`, `split`, `join`, `replace`, `find`, `count`, `title`, `format` y cortes `[inicio:fin]`.", "Cadenas y f-strings (lección 5) e `input()` (lección 3).")

leccion(7, "Condicionales", r'''
Un programa puede decidir qué hacer. `if` significa "si", `elif` "si no, pero si…" y `else` "en cualquier otro caso".

```
nota = int(input())
if nota >= 18:
    print("Excelente")
elif nota >= 10:
    print("Aprobado")
else:
    print("Reprobado")
```

Python revisa de arriba hacia abajo y ejecuta solo el primer bloque cuya condición sea verdadera.

La línea de la condición termina en `:` y el bloque va con sangría (4 espacios). La sangría es obligatoria.

Comparaciones: `==` igual, `!=` distinto, `<`, `>`, `<=`, `>=`.

Para combinar condiciones: `and` (las dos), `or` (al menos una), `not` (lo contrario).

```
if edad >= 18 and tiene_cedula:
    print("Puede votar")
```

Ojo: `=` guarda un valor y `==` compara.
''', [
 P("¿Qué se imprime?", 'x = 12\nif x > 10:\n    print("A")\nelif x > 5:\n    print("B")\nelse:\n    print("C")', "A", "A y B", "B", salida="A"),
 F("Completa para saber si un número es par.", 'n = 8\n[[if]] n % 2 [[==]] 0:\n    print("par")\n[[else]]:\n    print("impar")',
   ["=", "while"], "par"),
 O("Ordena: según la temperatura 35 debe mostrar calor.", 't = 35\nif t > 30:\n    print("calor")\nelse:\n    print("agradable")', "calor"),
 W("Lee un número entero y muestra positivo, negativo o cero.",
   'n = int(input())\nif n > 0:\n    print("positivo")\nelif n < 0:\n    print("negativo")\nelse:\n    print("cero")',
   [(["5"], "positivo"), (["-3"], "negativo"), (["0"], "cero")], "Usa if, elif y else."),
 W("Lee un usuario y una clave (dos input()). Si el usuario es admin (sin importar mayúsculas) y la clave es 1234, muestra Acceso concedido; si no, Acceso denegado.",
   'u = input().lower()\nc = input()\nif u == "admin" and c == "1234":\n    print("Acceso concedido")\nelse:\n    print("Acceso denegado")',
   [(["ADMIN", "1234"], "Acceso concedido"), (["admin", "0000"], "Acceso denegado"), (["ana", "1234"], "Acceso denegado")],
   "Usa lower() y une las dos condiciones con and."),
], "`if`, `elif`, `else`, comparaciones y `and` / `or` / `not`.", "`int(input())` (lección 4) y métodos de cadenas (lección 6).")

leccion(8, "Ciclos: while, for y range", r'''
Un ciclo repite instrucciones.

`for` repite una vez por cada elemento. `range(n)` entrega los números de 0 hasta n-1:

```
for i in range(3):
    print(i)
```

Salida:

```
0
1
2
```

`range(1, 6)` va de 1 a 5. `range(0, 10, 2)` avanza de 2 en 2.

`while` repite mientras la condición sea verdadera:

```
n = 3
while n > 0:
    print(n)
    n -= 1
```

`n -= 1` es lo mismo que `n = n - 1`. Si la variable nunca cambia, el ciclo no termina.

Un acumulador guarda un total que crece en cada vuelta:

```
total = 0
for i in range(1, 4):
    total += i
print(total)
```

`break` sale del ciclo y `continue` salta a la siguiente vuelta. También puedes recorrer un texto letra por letra con `for letra in "hola":`.
''', [
 P("¿Qué se imprime?", 'for i in range(2, 5):\n    print(i, end=" ")', "2 3 4", "2 3 4 5", "0 1 2"),
 F("Suma los números del 1 al 10.", 'total = 0\nfor n in [[range]](1, [[11]]):\n    total [[+=]] n\nprint(total)', ["10", "=", "while"], "55"),
 O("Ordena la cuenta regresiva con while: 3, 2, 1.", 'n = 3\nwhile n > 0:\n    print(n)\n    n -= 1\nprint("fin")', "3\n2\n1\nfin"),
 W("Lee un número n y muestra su tabla de multiplicar del 1 al 5, una línea por resultado, como: 3 x 1 = 3",
   'n = int(input())\nfor i in range(1, 6):\n    print(f"{n} x {i} = {n * i}")',
   [(["3"], "3 x 1 = 3\n3 x 2 = 6\n3 x 3 = 9\n3 x 4 = 12\n3 x 5 = 15"), (["7"], "7 x 1 = 7\n7 x 2 = 14\n7 x 3 = 21\n7 x 4 = 28\n7 x 5 = 35")],
   "for i in range(1, 6) y una f-string."),
 W("Lee números enteros hasta que se escriba 0. Luego muestra la suma de los que eran pares.",
   'total = 0\nwhile True:\n    n = int(input())\n    if n == 0:\n        break\n    if n % 2 == 0:\n        total += n\nprint(total)',
   [(["2", "3", "4", "0"], "6"), (["1", "5", "0"], "0"), (["10", "0"], "10")], "while True, break cuando sea 0 y un acumulador."),
], "`for`, `range`, `while`, acumuladores, `break` y `continue`.", "Condicionales (lección 7).")

leccion(9, "Listas", r'''
Una lista guarda varios valores en orden, entre corchetes:

```
frutas = ["pera", "mango"]
frutas.append("uva")
print(frutas[0])
print(len(frutas))
```

Salida:

```
pera
3
```

Las posiciones empiezan en 0 y `-1` es la última. A diferencia de los textos, las listas sí se modifican: `frutas[1] = "piña"`.

`append(x)` agrega al final
`insert(i, x)` agrega en una posición
`remove(x)` quita la primera aparición
`pop()` saca el último y lo entrega
`sort()` ordena la lista; `sorted(l)` entrega una copia ordenada
`x in lista` pregunta si está

Recorrer una lista:

```
for f in frutas:
    print(f)
```

Con números puedes usar `sum()`, `max()` y `min()`. Ojo: `b = a` no copia la lista; las dos variables son la misma. Para copiar usa `a.copy()`.
''', [
 P("¿Qué se imprime?", 'a = [1, 2]\nb = a\nb.append(3)\nprint(a)', "[1, 2, 3]", "[1, 2]", "[3]"),
 F("Agrega un elemento, ordena y muestra el mayor.", 'nums = [5, 2, 9]\nnums.[[append]](1)\nnums.[[sort]]()\nprint(nums)\nprint([[max]](nums))',
   ["add", "len"], "[1, 2, 5, 9]\n9"),
 O("Ordena para que copie la lista y le agregue un 4.", 'nums = [1, 2, 3]\ndobles = nums.copy()\ndobles.append(4)\nprint(dobles)', "[1, 2, 3, 4]"),
 W("Lee 3 nombres, guárdalos en una lista y muéstralos en orden alfabético separados por coma y espacio.",
   'nombres = []\nfor i in range(3):\n    nombres.append(input())\nprint(", ".join(sorted(nombres)))',
   [(["Luis", "Ana", "Eva"], "Ana, Eva, Luis"), (["c", "b", "a"], "a, b, c")], "Un for con append y luego join."),
 W("Lee en una sola línea varias notas separadas por espacio. Muestra la mayor y el promedio con 1 decimal, en dos líneas.",
   'notas = []\nfor x in input().split():\n    notas.append(int(x))\nprint(max(notas))\nprint(f"{sum(notas) / len(notas):.1f}")',
   [(["10 15 20"], "20\n15.0"), (["12 13"], "13\n12.5")], "split(), int() y f\"{x:.1f}\"."),
], "Listas, índices, `append`, `remove`, `pop`, `sort`, `sum`, `max` y copias.", "Ciclos `for` (lección 8) y `split`/`join` (lección 6).")

leccion(10, "Tuplas", r'''
Una tupla es como una lista que no se puede cambiar. Se escribe con paréntesis:

```
punto = (4, 7)
print(punto[0])
```

Sirve para datos que van juntos y no deben modificarse: coordenadas, una fecha, un registro.

Si intentas `punto[0] = 5` obtienes `TypeError`.

Desempaquetar reparte los valores en variables:

```
x, y = punto
a, b = 1, 2
a, b = b, a
print(a, b)
```

Salida:

```
2 1
```

Una tupla de un solo elemento lleva coma: `(5,)`. Puedes tener listas de tuplas y recorrerlas:

```
productos = [("pan", 2), ("leche", 3)]
for nombre, precio in productos:
    print(nombre, precio)
```

`enumerate(lista)` entrega tuplas `(posición, valor)`.
''', [
 P("¿Qué se imprime?", 'a, b = 3, 8\na, b = b, a + b\nprint(a, b)', "8 11", "8 16", "3 8"),
 F("Desempaqueta la tupla y muestra los datos.", 'persona = [[(]]"Ana", 20[[)]]\nnombre, [[edad]] = persona\nprint(persona)\nprint(nombre, edad)', ["[", "]", "años"], "('Ana', 20)\nAna 20"),
 O("Ordena para mostrar los productos numerados desde 1.", 'menu = ("arepa", "jugo")\nfor i, plato in enumerate(menu, 1):\n    print(i, plato)\nprint("listo")', "1 arepa\n2 jugo\nlisto"),
 W("Lee dos números y guárdalos en una tupla. Intercámbialos y muestra los dos en una línea.",
   'a = input()\nb = input()\na, b = b, a\nprint(a, b)', [(["1", "2"], "2 1"), (["x", "y"], "y x")], "a, b = b, a"),
 W("La lista notas ya está escrita. Muestra el nombre y la nota del mejor estudiante, como: Luis 19",
   'notas = [("Ana", 15), ("Luis", 19), ("Eva", 17)]\nmejor = notas[0]\nfor nombre, nota in notas:\n    if nota > mejor[1]:\n        mejor = (nombre, nota)\nprint(mejor[0], mejor[1])',
   [([], "Luis 19")], "Recorre la lista y recuerda la mejor tupla.", base='notas = [("Ana", 15), ("Luis", 19), ("Eva", 17)]\n'),
], "Tuplas, inmutabilidad, desempaquetado y `enumerate`.", "Listas (lección 9).")

leccion(11, "Diccionarios", r'''
Un diccionario guarda pares clave: valor. Buscas por la clave, no por la posición.

```
edades = {"Ana": 20, "Luis": 22}
print(edades["Ana"])
edades["Eva"] = 19
```

`edades["Pedro"]` da `KeyError` porque no existe. Para evitarlo:

`"Pedro" in edades` pregunta si la clave está
`edades.get("Pedro", 0)` entrega 0 si no está
`del edades["Ana"]` borra un par

Recorrerlo:

```
for nombre, edad in edades.items():
    print(nombre, edad)
```

`keys()` son las claves y `values()` los valores.

Un uso muy común es contar:

```
veces = {}
for letra in "banana":
    veces[letra] = veces.get(letra, 0) + 1
print(veces)
```

Salida:

```
{'b': 1, 'a': 3, 'n': 2}
```
''', [
 P("¿Qué se imprime?", 'd = {"a": 1}\nd["a"] = d["a"] + 5\nd["b"] = 2\nprint(len(d), d["a"])', "2 6", "3 6", "2 1"),
 F("Busca sin provocar error.", 'stock = {"pan": 4}\nprint(stock.[[get]]("pan", 0))\nprint(stock.get("leche", [[0]]))\nfor k, v in stock.[[items]]():\n    print(k, v)',
   ["keys", "find"], "4\n0\npan 4"),
 O("Ordena para contar las palabras repetidas.", 'veces = {}\nfor p in ["sol", "mar", "sol"]:\n    veces[p] = veces.get(p, 0) + 1\nprint(veces)', "{'sol': 2, 'mar': 1}"),
 W("El diccionario precios ya está escrito. Lee un producto y muestra su precio, o No disponible.",
   'precios = {"pan": 2, "leche": 3, "queso": 8}\np = input()\nprint(precios.get(p, "No disponible"))',
   [(["queso"], "8"), (["arroz"], "No disponible")], "Usa get con un valor por defecto.", base='precios = {"pan": 2, "leche": 3, "queso": 8}\n'),
 W("Lee una palabra y muestra cuántas veces sale cada letra, en el orden en que aparecen, así: a=3 (una por línea).",
   'veces = {}\nfor c in input():\n    veces[c] = veces.get(c, 0) + 1\nfor c, n in veces.items():\n    print(f"{c}={n}")',
   [(["banana"], "b=1\na=3\nn=2"), (["oso"], "o=2\ns=1")], "Cuenta con get y luego recorre items()."),
], "Diccionarios, `get`, `in`, `items` y conteo.", "Ciclos (lección 8) y tuplas (lección 10).")
