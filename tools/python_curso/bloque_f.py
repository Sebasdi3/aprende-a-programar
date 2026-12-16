# Verificar con un Python que tenga numpy y torch.
import numpy, torch  # noqa: F401  (cargarlos antes del límite de tiempo)
from comun import *

leccion(40, "NumPy básico", r'''
NumPy trabaja con arreglos de números y es la base de la inteligencia artificial en Python. Se instala con `pip install numpy`.

```
import numpy as np

a = np.array([1, 2, 3])
print(a * 2)
print(a.sum(), a.mean())
```

Salida:

```
[2 4 6]
6 2.0
```

Las operaciones se aplican a todos los elementos sin escribir ciclos.

Una matriz tiene forma (`shape`):

```
m = np.array([[1, 2], [3, 4]])
print(m.shape)
print(m @ m)
```

`*` multiplica elemento por elemento; `@` hace el producto de matrices. `np.zeros((2, 3))` crea ceros y `reshape` cambia la forma.

La app no trae NumPy: los ejercicios de escribir usan Python puro para que entiendas lo que NumPy hace por dentro.
''', [
 P("¿Qué se imprime?", 'import numpy as np\nprint(np.array([1, 2]) * 3)\nprint([1, 2] * 3)', "[3 6] y luego [1, 2, 1, 2, 1, 2]", "[3 6] y luego [3, 6]", "Error", salida="[3 6]\n[1, 2, 1, 2, 1, 2]"),
 F("Crea un arreglo y muestra su forma y promedio.", 'import numpy [[as]] np\na = np.[[array]]([ [1, 2], [3, 4] ])\nprint(a.[[shape]])\nprint(a.[[mean]]())', ["list", "size", "from"], "(2, 2)\n2.5"),
 O("Ordena para crear ceros y cambiar un valor.", 'import numpy as np\nz = np.zeros(3, dtype=int)\nz[1] = 5\nprint(z)', "[0 5 0]"),
 W("En Python puro, escribe punto(a, b): la suma de los productos posición por posición. Lee dos líneas de enteros.",
   'def punto(a, b):\n    return sum(x * y for x, y in zip(a, b))\n\na = [int(x) for x in input().split()]\nb = [int(x) for x in input().split()]\nprint(punto(a, b))', [(["1 2 3", "4 5 6"], "32"), (["2 2", "3 3"], "12")], "zip() empareja las dos listas."),
 W("Reto: multiplica una matriz 2x2 por sí misma en Python puro. Lee dos filas (\"1 2\") y muestra cada fila del resultado.",
   'm = [[int(x) for x in input().split()] for i in range(2)]\nfor i in range(2):\n    fila = [sum(m[i][k] * m[k][j] for k in range(2)) for j in range(2)]\n    print(fila[0], fila[1])', [(["1 2", "3 4"], "7 10\n15 22"), (["1 0", "0 1"], "1 0\n0 1")], "El elemento i, j es la fila i por la columna j."),
], "Arreglos de NumPy, `shape`, operaciones y `@`.", "Listas, comprensiones y funciones.")

leccion(41, "Probabilidad y n-gramas", r'''
Un modelo de lenguaje adivina qué palabra viene después. El más simple cuenta: después de "buenos", ¿qué palabra apareció más veces?

Un bigrama es un par de palabras seguidas.

```
texto = "el sol sale y el sol brilla y el mar canta".split()
pares = {}
for a, b in zip(texto, texto[1:]):
    pares.setdefault(a, {})
    pares[a][b] = pares[a].get(b, 0) + 1

print(pares["el"])
```

Salida:

```
{'sol': 2, 'mar': 1}
```

La probabilidad es las veces del caso dividido entre el total: después de "el", "sol" tiene 2 de 3.

Para generar texto se elige la siguiente palabra y se repite, por ejemplo con `random.choices(palabras, weights=conteos)`.

Un n-grama mira las n-1 palabras anteriores: a mayor n, más contexto y más datos necesarios.
''', [
 P("¿Qué se imprime?", 'p = "a b a b".split()\nprint(list(zip(p, p[1:])))', "[('a', 'b'), ('b', 'a'), ('a', 'b')]", "[('a', 'b'), ('a', 'b')]", "['ab', 'ba', 'ab']"),
 F("Cuenta los pares.", 'p = "si no si no".split()\nc = {}\nfor par in [[zip]](p, p[ [[1:]] ]):\n    c[par] = c.[[get]](par, 0) + 1\nprint(c[("si", "no")])', [":1", "map", "add"], "2"),
 P("Después de \"el\" aparece sol 3 veces y mar 1. ¿Qué se imprime?", 'd = {"sol": 3, "mar": 1}\nprint(d["sol"] / sum(d.values()))', "0.75", "3", "0.3"),
 W("Lee un texto y una palabra. Muestra la palabra que más veces la sigue, o Ninguna.",
   'p = input().split()\nw = input()\nc = {}\nfor a, b in zip(p, p[1:]):\n    if a == w:\n        c[b] = c.get(b, 0) + 1\nprint(max(c, key=c.get) if c else "Ninguna")', [(["el sol y el sol y el mar", "el"], "sol"), (["hola", "hola"], "Ninguna")], "max(c, key=c.get)"),
 W("Reto: lee un texto y una palabra inicial. Genera 4 palabras (contando la inicial) eligiendo siempre la siguiente más frecuente y muéstralas en una línea.",
   'p = input().split()\nactual = input()\nsalida = [actual]\nfor i in range(3):\n    c = {}\n    for a, b in zip(p, p[1:]):\n        if a == actual:\n            c[b] = c.get(b, 0) + 1\n    actual = max(c, key=c.get)\n    salida.append(actual)\nprint(" ".join(salida))', [(["yo como pan y yo como arepa y yo como pan", "yo"], "yo como pan y"), (["a b c a b c", "b"], "b c a b")], "Repite 3 veces lo del ejercicio anterior."),
], "Bigramas, probabilidades y generación simple.", "Diccionarios, `zip`, comprensiones y NumPy.")

leccion(42, "Tokenización", r'''
Un modelo no lee letras: lee números. Tokenizar es cortar el texto en piezas (tokens) y dar a cada una un número.

La forma más simple es por caracteres:

```
texto = "hola"
vocab = sorted(set(texto))
a_num = {c: i for i, c in enumerate(vocab)}
a_letra = {i: c for c, i in a_num.items()}

codigos = [a_num[c] for c in texto]
print(codigos)
print("".join(a_letra[i] for i in codigos))
```

Salida:

```
[1, 3, 2, 0]
hola
```

Por palabras el vocabulario crece mucho y aparecen palabras desconocidas. Los modelos reales usan subpalabras (BPE): unen repetidamente el par de piezas más frecuente, así "cantando" puede ser "cant" + "ando".

Se reserva un token como `<unk>` para lo desconocido.
''', [
 P("¿Qué se imprime?", 'v = sorted(set("banana"))\nprint(v)', "['a', 'b', 'n']", "['b', 'a', 'n']", "['a', 'a', 'a', 'b', 'n', 'n']"),
 F("Convierte texto a números.", 'v = {c: i for i, c in [[enumerate]]("abc")}\ncod = [v[c] [[for]] c [[in]] "cab"]\nprint(cod)', ["range", "if", "of"], "[2, 0, 1]"),
 O("Ordena el codificador y decodificador.", 'vocab = ["o", "s"]\nn = {c: i for i, c in enumerate(vocab)}\nids = [n[c] for c in "oso"]\nprint("".join(vocab[i] for i in ids), ids)', "oso [0, 1, 0]"),
 W("Vocabulario por palabras: lee una frase de entrenamiento y otra nueva. Numera las palabras en orden de aparición desde 1 y codifica la nueva; desconocidas son 0.",
   'v = {}\nfor p in input().split():\n    if p not in v:\n        v[p] = len(v) + 1\nprint([v.get(p, 0) for p in input().split()])', [(["el sol el mar", "el mar azul"], "[1, 3, 0]"), (["a b", "c b a"], "[0, 2, 1]")], "len(v) + 1 da el siguiente número."),
 W("Reto (un paso de BPE): lee una palabra, halla el par de letras seguidas más repetido (el primero si empatan) y muestra el par y cuántas veces sale.",
   'w = input()\nc = {}\nfor i in range(len(w) - 1):\n    par = w[i:i + 2]\n    c[par] = c.get(par, 0) + 1\nm = max(c, key=c.get)\nprint(m, c[m])', [(["banana"], "an 2"), (["cocoa"], "co 2")], "Los cortes w[i:i+2] dan cada par."),
], "Vocabulario, codificar, decodificar y la idea de BPE.", "Diccionarios, conjuntos y n-gramas.")

leccion(43, "Una red neuronal desde cero", r'''
Una neurona multiplica cada entrada por un peso, suma un sesgo y aplica una función. Aprender es ajustar pesos y sesgo para equivocarse menos.

```
x, objetivo = 2.0, 10.0
peso = 0.0
ritmo = 0.1

for paso in range(20):
    pred = peso * x
    error = pred - objetivo
    gradiente = 2 * error * x
    peso -= ritmo * gradiente

print(round(peso, 2))
```

Muestra `5.0`, porque 5 por 2 es 10.

Las piezas: predicción, pérdida (el error al cuadrado), gradiente (hacia dónde crece la pérdida) y paso en sentido contrario. El ritmo de aprendizaje controla el tamaño del paso: muy grande se dispara, muy pequeño tarda.

Las redes reales usan muchas neuronas en capas y funciones como ReLU (`max(0, x)`) o sigmoide entre ellas.
''', [
 P("¿Qué se imprime?", 'pesos = [2, -1]\nx = [3, 4]\nsesgo = 1\ns = sum(p * v for p, v in zip(pesos, x)) + sesgo\nprint(max(0, s))', "3", "11", "0"),
 F("Completa el paso de entrenamiento.", 'peso = 1.0\nx, y = 1.0, 3.0\npred = peso [[*]] x\ngrad = 2 * (pred - y) * [[x]]\npeso [[-=]] 0.5 * grad\nprint(peso)', ["+=", "y", "+"], "3.0"),
 O("Ordena un paso: predecir, medir, ajustar.", 'w = 0\npred = w * 2\nerror = pred - 6\nw = w - error\nprint(w)', "6"),
 W("Escribe neurona(x1, x2) con pesos 1 y 1 y sesgo -1 que devuelva 1 si la suma es mayor que 0 y 0 si no. Lee x1 y x2 (0 o 1).",
   'def neurona(x1, x2):\n    return 1 if x1 + x2 - 1 > 0 else 0\n\nprint(neurona(int(input()), int(input())))', [(["1", "1"], "1"), (["1", "0"], "0"), (["0", "0"], "0")], "Es la compuerta AND."),
 W("Reto: entrena un peso para que peso * 1 se acerque al número leído: empieza en 0, ritmo 0.25, 10 pasos. Muestra el peso con 2 decimales.",
   'objetivo = float(input())\nw = 0.0\nfor i in range(10):\n    grad = 2 * (w - objetivo)\n    w -= 0.25 * grad\nprint(f"{w:.2f}")', [(["4"], "4.00"), (["100"], "99.90")], "grad = 2 * (w - objetivo)"),
], "Neurona, pérdida, gradiente y ritmo de aprendizaje.", "NumPy (lección 40), ciclos y funciones.")

leccion(44, "Introducción a PyTorch", r'''
PyTorch hace las cuentas de una red neuronal y calcula los gradientes solo. Sus datos se llaman tensores, parecidos a los arreglos de NumPy.

```
import torch

w = torch.tensor(0.0, requires_grad=True)
x, y = torch.tensor(2.0), torch.tensor(10.0)
opt = torch.optim.SGD([w], lr=0.1)

for paso in range(20):
    perdida = (w * x - y) ** 2
    opt.zero_grad()
    perdida.backward()
    opt.step()

print(round(w.item(), 2))
```

Muestra `5.0`.

El ciclo de entrenamiento siempre es: calcular la pérdida, `zero_grad()` para borrar gradientes viejos, `backward()` para calcularlos y `step()` para ajustar.

`requires_grad=True` pide seguir el rastro de un tensor y `item()` saca el número.
''', [
 P("¿Qué se imprime?", 'import torch\na = torch.tensor(3.0, requires_grad=True)\nb = a * a\nb.backward()\nprint(a.grad.item())', "6.0", "9.0", "3.0"),
 F("Completa el ciclo de entrenamiento.", 'import torch\nw = torch.tensor(0.0, requires_grad=True)\nopt = torch.optim.SGD([w], lr=0.5)\nperdida = (w - 4) ** 2\nopt.[[zero_grad]]()\nperdida.[[backward]]()\nopt.[[step]]()\nprint(w.[[item]]())', ["forward", "run", "value"], "4.0"),
 C("¿Para qué sirve zero_grad()?", "Borrar los gradientes del paso anterior", "Poner los pesos en cero", "Detener el entrenamiento"),
 W("En Python puro: lee x y muestra el gradiente de x al cuadrado (2 por x) y el nuevo x tras un paso con ritmo 0.1, con un decimal, en dos líneas.",
   'x = float(input())\ng = 2 * x\nprint(f"{g:.1f}")\nprint(f"{x - 0.1 * g:.1f}")', [(["5"], "10.0\n4.0"), (["10"], "20.0\n8.0")], "nuevo = x - ritmo * gradiente"),
 W("Reto: baja por la función (x - 3) al cuadrado desde el x leído: 20 pasos con ritmo 0.25. Muestra x con 2 decimales.",
   'x = float(input())\nfor i in range(20):\n    x -= 0.25 * 2 * (x - 3)\nprint(f"{x:.2f}")', [(["0"], "3.00"), (["100"], "3.00")], "El gradiente es 2 * (x - 3)."),
], "Tensores, gradientes automáticos y ciclo de entrenamiento.", "La red desde cero (lección 43).")

leccion(45, "La misma red: NumPy frente a PyTorch", r'''
Rehacer algo con otra herramienta ayuda a entender qué hace por ti.

Con NumPy tú calculas el gradiente:

```
import numpy as np

x = np.array([1.0, 2.0, 3.0])
y = 2 * x
w = 0.0
for paso in range(50):
    grad = np.mean(2 * (w * x - y) * x)
    w -= 0.05 * grad
print(round(w, 2))
```

Con PyTorch lo calcula él:

```
import torch

x = torch.tensor([1.0, 2.0, 3.0])
y = 2 * x
capa = torch.nn.Linear(1, 1, bias=False)
opt = torch.optim.SGD(capa.parameters(), lr=0.05)
for paso in range(50):
    pred = capa(x.view(-1, 1))
    perdida = ((pred - y.view(-1, 1)) ** 2).mean()
    opt.zero_grad()
    perdida.backward()
    opt.step()
print(round(capa.weight.item(), 2))
```

Las dos muestran `2.0`. El ciclo es idéntico; cambia quién deriva. Comparar ambos resultados es una buena forma de encontrar errores.
''', [
 C("¿Qué hace PyTorch por ti que en NumPy haces a mano?", "Calcular los gradientes", "Leer los datos", "Elegir el ritmo de aprendizaje"),
 F("Completa la capa y su entrenamiento.", 'import torch\ncapa = torch.nn.[[Linear]](1, 1, bias=False)\nopt = torch.optim.SGD(capa.[[parameters]](), lr=0.1)\nprint(capa.[[weight]].numel())', ["weights", "Layer", "bias"], "1"),
 P("¿Qué se imprime?", 'import numpy as np\nx = np.array([1.0, 3.0])\nprint(np.mean(x ** 2))', "5.0", "4.0", "10.0"),
 W("En Python puro: lee una línea x y calcula el gradiente medio de la pérdida para w = 0 con y = 2x, es decir el promedio de 2*(0 - y)*x. Muéstralo con 1 decimal.",
   'xs = [float(v) for v in input().split()]\nprint(f"{sum(2 * (0 - 2 * x) * x for x in xs) / len(xs):.1f}")', [(["1 2 3"], "-18.7"), (["1"], "-4.0")], "Promedio = suma / cantidad."),
 W("Reto: entrena w en Python puro con x leídas e y = 3x (50 pasos, ritmo 0.05, empezando en 0). Muestra w con 2 decimales.",
   'xs = [float(v) for v in input().split()]\nw = 0.0\nfor paso in range(50):\n    g = sum(2 * (w * x - 3 * x) * x for x in xs) / len(xs)\n    w -= 0.05 * g\nprint(f"{w:.2f}")', [(["1 2 3"], "3.00"), (["2"], "3.00")], "Es el ciclo de NumPy con listas."),
], "Comparar gradiente manual y automático.", "NumPy, la red desde cero y PyTorch.")

leccion(46, "Embeddings", r'''
Un embedding es una lista de números que representa el significado de una palabra. Palabras parecidas quedan cerca, como ciudades vecinas en un mapa.

```
from math import sqrt

def coseno(a, b):
    p = sum(x * y for x, y in zip(a, b))
    na = sqrt(sum(x * x for x in a))
    nb = sqrt(sum(y * y for y in b))
    return p / (na * nb)

gato = [0.9, 0.8]
perro = [0.8, 0.9]
carro = [0.9, -0.7]
print(round(coseno(gato, perro), 2))
print(round(coseno(gato, carro), 2))
```

Salida:

```
0.99
0.18
```

La similitud coseno va de -1 a 1: cerca de 1 apuntan igual.

En PyTorch, `torch.nn.Embedding(tamaño_vocabulario, dimensión)` es una tabla que se aprende al entrenar: cada token tiene su fila.
''', [
 P("¿Qué se imprime?", 'a = [1, 0]\nb = [0, 1]\nprint(sum(x * y for x, y in zip(a, b)))', "0", "1", "2"),
 F("Crea la tabla y pide los vectores de dos tokens.", 'import torch\ne = torch.nn.[[Embedding]](10, 4)\nids = torch.[[tensor]]([1, 2])\nprint(e(ids).[[shape]])', ["Linear", "size_of", "array"], "torch.Size([2, 4])"),
 C("¿Qué indica una similitud coseno cercana a 1?", "Que los vectores apuntan casi igual", "Que no tienen relación", "Que las palabras tienen igual longitud"),
 W("Lee dos vectores (líneas de enteros) y muestra su similitud coseno con 2 decimales.",
   'from math import sqrt\na = [int(x) for x in input().split()]\nb = [int(x) for x in input().split()]\np = sum(x * y for x, y in zip(a, b))\nprint(f"{p / (sqrt(sum(x*x for x in a)) * sqrt(sum(y*y for y in b))):.2f}")', [(["1 0", "1 0"], "1.00"), (["1 1", "1 0"], "0.71")], "Producto punto entre el producto de las normas."),
 W("Reto: con los vectores dados, lee una palabra y muestra la más parecida (mayor producto punto) distinta de ella.",
   'v = {"gato": [9, 8], "perro": [8, 9], "carro": [9, -7], "bus": [8, -8]}\nw = input()\notras = [k for k in v if k != w]\nprint(max(otras, key=lambda k: sum(a * b for a, b in zip(v[w], v[k]))))', [(["gato"], "perro"), (["bus"], "carro")], "max con key=lambda.", base='v = {"gato": [9, 8], "perro": [8, 9], "carro": [9, -7], "bus": [8, -8]}\n'),
], "Vectores de significado, similitud coseno y `nn.Embedding`.", "Listas, `zip`, tokenización y PyTorch.")

leccion(47, "Atención y mini Transformer", r'''
Al leer "el perro no cruzó la calle porque estaba cansado", para entender "cansado" miras más a "perro" que a "calle". La atención calcula cuánto mirar a cada palabra.

Cada token produce tres vectores: consulta (q), clave (k) y valor (v). El puntaje es q por k; `softmax` convierte los puntajes en pesos que suman 1; el resultado es la mezcla de los valores.

```
from math import exp

def softmax(xs):
    total = sum(exp(x) for x in xs)
    return [exp(x) / total for x in xs]

pesos = softmax([2, 0])
print([round(p, 2) for p in pesos])
```

Muestra `[0.88, 0.12]`.

En un modelo que genera texto, cada token solo puede mirar a los anteriores (máscara causal).

Un Transformer repite bloques de atención seguidos de una red pequeña, con conexiones residuales y normalización. PyTorch trae `torch.nn.MultiheadAttention`.
''', [
 P("¿Qué se imprime?", 'from math import exp\nxs = [1, 1]\nt = sum(exp(x) for x in xs)\nprint([exp(x) / t for x in xs])', "[0.5, 0.5]", "[1, 1]", "[2.71, 2.71]"),
 F("Calcula pesos con PyTorch.", 'import torch\np = torch.[[softmax]](torch.tensor([0.0, 0.0]), [[dim]]=0)\nprint(p.[[tolist]]())', ["size", "max", "list"], "[0.5, 0.5]"),
 C("¿Qué impide la máscara causal?", "Que un token mire palabras futuras", "Que el modelo aprenda pesos", "Que haya más de una capa"),
 W("Escribe la mezcla: lee 2 pesos (decimales) y 2 valores, y muestra la suma ponderada con 2 decimales.",
   'p = [float(x) for x in input().split()]\nv = [float(x) for x in input().split()]\nprint(f"{sum(a * b for a, b in zip(p, v)):.2f}")', [(["0.5 0.5", "10 20"], "15.00"), (["0.9 0.1", "1 11"], "2.00")], "zip() y sum()."),
 W("Reto: implementa softmax. Lee puntajes y muestra cada peso con 2 decimales, separados por espacio.",
   'from math import exp\nxs = [float(x) for x in input().split()]\nt = sum(exp(x) for x in xs)\nprint(" ".join(f"{exp(x) / t:.2f}" for x in xs))', [(["2 0"], "0.88 0.12"), (["1 1 1"], "0.33 0.33 0.33")], "exp(x) / suma de todos los exp."),
], "Consultas, claves, valores, `softmax` y máscara causal.", "Embeddings (lección 46) y producto punto.")

leccion(48, "Entrenar un modelo pequeño y generar", r'''
Ya tienes las piezas: tokenizar, convertir a vectores, predecir el siguiente token y ajustar pesos.

Este modelo aprende qué letra sigue a cada letra:

```
import torch
from torch import nn

texto = "hola " * 50
vocab = sorted(set(texto))
n = {c: i for i, c in enumerate(vocab)}
ids = torch.tensor([n[c] for c in texto])

torch.manual_seed(0)
modelo = nn.Embedding(len(vocab), len(vocab))
opt = torch.optim.Adam(modelo.parameters(), lr=0.1)

for paso in range(100):
    perdida = nn.functional.cross_entropy(modelo(ids[:-1]), ids[1:])
    opt.zero_grad()
    perdida.backward()
    opt.step()

letra, salida = n["h"], "h"
for i in range(8):
    letra = modelo.weight[letra].argmax().item()
    salida += vocab[letra]
print(salida)
```

Muestra `hola hol`.

`cross_entropy` mide qué tan poca probabilidad se dio a la letra correcta. Si la pérdida de entrenamiento baja pero en texto nuevo sube, hay sobreajuste. Con `torch.save(modelo.state_dict(), "modelo.pt")` guardas lo aprendido.
''', [
 P("¿Qué se imprime?", 'sigue = {"h": "o", "o": "l", "l": "a", "a": "h"}\nc, s = "h", "h"\nfor i in range(4):\n    c = sigue[c]\n    s += c\nprint(s)', "holah", "hola", "hhhhh"),
 F("Guarda y vuelve a cargar los pesos.", 'import torch\nm = torch.nn.Linear(1, 1)\ntorch.[[save]](m.[[state_dict]](), "m.pt")\nm.[[load_state_dict]](torch.load("m.pt"))\nprint("ok")', ["dump", "weights", "load_dict"], "ok"),
 C("La pérdida de entrenamiento baja, pero la de texto nuevo sube. ¿Qué pasa?", "Sobreajuste", "El vocabulario está vacío", "El modelo aprende de maravilla"),
 W("Entrena por conteo: lee un texto y genera 6 caracteres empezando por su primera letra, eligiendo siempre el siguiente más frecuente.",
   't = input()\nc = {}\nfor a, b in zip(t, t[1:]):\n    c.setdefault(a, {})\n    c[a][b] = c[a].get(b, 0) + 1\nx = s = t[0]\nfor i in range(5):\n    x = max(c[x], key=c[x].get)\n    s += x\nprint(s)', [(["abababab"], "ababab"), (["solsolsol"], "solsol")], "Es el bigrama de la lección 41, con letras."),
 W("Reto: calcula la pérdida de una predicción: lee la probabilidad dada a la respuesta correcta y muestra -log(p) con 2 decimales y si es Buena (menor que 0.5) o Mala.",
   'from math import log\np = float(input())\nl = -log(p)\nprint(f"{l:.2f}")\nprint("Buena" if l < 0.5 else "Mala")', [(["0.9"], "0.11\nBuena"), (["0.1"], "2.30\nMala")], "math.log es el logaritmo natural."),
], "Entrenar, medir la pérdida, generar y guardar un modelo.", "Tokenización, embeddings, PyTorch y n-gramas.")
