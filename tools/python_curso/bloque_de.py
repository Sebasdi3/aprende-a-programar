from comun import *

leccion(32, "Interfaces gráficas con Tkinter", r'''
Tkinter viene con Python en la computadora y sirve para crear ventanas con botones y cajas de texto.

```
import tkinter as tk

def saludar():
    etiqueta.config(text=f"Hola {caja.get()}")

ventana = tk.Tk()
ventana.title("Saludo")
caja = tk.Entry(ventana)
caja.pack()
tk.Button(ventana, text="Saludar", command=saludar).pack()
etiqueta = tk.Label(ventana, text="")
etiqueta.pack()
ventana.mainloop()
```

`Label` muestra texto, `Entry` pide una línea y `Button` ejecuta una función. `pack()` coloca cada elemento; también existe `grid(row=0, column=0)`.

`command=saludar` va sin paréntesis: se entrega la función para que se llame al pulsar. `mainloop()` mantiene la ventana abierta esperando eventos.

La app no puede abrir ventanas: copia estos ejemplos en una computadora. Aquí practicarás la lógica que va detrás de los botones.
''', [
 C("¿Qué widget sirve para que la persona escriba una línea?", "Entry", "Label", "Button"),
 F("Completa la ventana (se ejecuta en una computadora).", 'import tkinter as tk\nv = tk.[[Tk]]()\ntk.[[Label]](v, text="Hola").[[pack]]()\nv.mainloop()', ["Window", "Text", "show"], ejecuta=False),
 C("¿Por qué se escribe command=sumar y no command=sumar()?", "Para pasar la función y llamarla al pulsar", "Porque sumar no tiene parámetros nunca", "Porque así se llama dos veces"),
 W("Lógica de un botón Saludar: escribe saludar(nombre) que devuelva Hola, nombre; si está vacío devuelve Escribe tu nombre. Lee el nombre y muéstralo.",
   'def saludar(nombre):\n    if not nombre.strip():\n        return "Escribe tu nombre"\n    return f"Hola, {nombre}"\n\nprint(saludar(input()))', [(["Ana"], "Hola, Ana"), ([""], "Escribe tu nombre")], "Comprueba nombre.strip()."),
 W("Reto: simula un contador con botones. Lee 3 pulsaciones (mas, menos o cero) y muestra el valor después de cada una.",
   'valor = 0\nfor i in range(3):\n    b = input()\n    if b == "mas":\n        valor += 1\n    elif b == "menos":\n        valor -= 1\n    else:\n        valor = 0\n    print(valor)', [(["mas", "mas", "menos"], "1\n2\n1"), (["menos", "cero", "mas"], "-1\n0\n1")], "Un ciclo y un if por botón."),
], "Ventanas, `Label`, `Entry`, `Button`, `pack` y eventos.", "Funciones y clases.")

leccion(33, "Bases de datos con SQLite", r'''
SQLite es una base de datos que vive en un solo archivo, y Python ya la trae.

```
import sqlite3

con = sqlite3.connect("tienda.db")
cur = con.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS p (nombre TEXT, precio INTEGER)")
cur.execute("INSERT INTO p VALUES (?, ?)", ("pan", 3))
con.commit()

for fila in cur.execute("SELECT nombre, precio FROM p"):
    print(fila)
con.close()
```

Cada fila llega como una tupla: `('pan', 3)`.

`commit()` guarda los cambios. `fetchone()` entrega una fila y `fetchall()` todas.

Usa siempre `?` para meter datos. Armar la consulta con f-strings permite inyección SQL: alguien podría escribir órdenes dentro de un campo.

`sqlite3.connect(":memory:")` crea una base temporal, ideal para practicar.
''', [
 P("¿Qué se imprime?", 'import sqlite3\nc = sqlite3.connect(":memory:")\nc.execute("CREATE TABLE t (n INTEGER)")\nc.execute("INSERT INTO t VALUES (4)")\nc.execute("INSERT INTO t VALUES (6)")\nprint(c.execute("SELECT SUM(n) FROM t").fetchone())', "(10,)", "10", "[(4,), (6,)]"),
 F("Inserta de forma segura y lee todo.", 'import sqlite3\nc = sqlite3.connect(":memory:")\nc.execute("CREATE TABLE a (nom TEXT)")\nc.[[execute]]("INSERT INTO a VALUES ([[?]])", ("Ana",))\nc.[[commit]]()\nprint(c.execute("SELECT * FROM a").[[fetchall]]())', ["{}", "save", "read"], "[('Ana',)]"),
 O("Ordena para crear la tabla, insertar y consultar.", 'import sqlite3\nc = sqlite3.connect(":memory:")\nc.execute("CREATE TABLE t (x INTEGER)")\nc.execute("INSERT INTO t VALUES (1)")\nprint(c.execute("SELECT x FROM t").fetchall())', "[(1,)]"),
 W("Lee 3 nombres, insértalos en una tabla en memoria y muéstralos ordenados con ORDER BY, uno por línea.",
   'import sqlite3\nc = sqlite3.connect(":memory:")\nc.execute("CREATE TABLE a (nom TEXT)")\nfor i in range(3):\n    c.execute("INSERT INTO a VALUES (?)", (input(),))\nfor (nom,) in c.execute("SELECT nom FROM a ORDER BY nom"):\n    print(nom)', [(["Luis", "Ana", "Eva"], "Ana\nEva\nLuis"), (["c", "a", "b"], "a\nb\nc")], "Usa ? y una tupla de un elemento (x,)."),
 W("Reto: lee 3 ventas como \"pan 5\", guárdalas y muestra el total vendido de pan (0 si no hay).",
   'import sqlite3\nc = sqlite3.connect(":memory:")\nc.execute("CREATE TABLE v (p TEXT, m INTEGER)")\nfor i in range(3):\n    p, m = input().split()\n    c.execute("INSERT INTO v VALUES (?, ?)", (p, int(m)))\ntotal = c.execute("SELECT SUM(m) FROM v WHERE p = ?", ("pan",)).fetchone()[0]\nprint(total or 0)', [(["pan 5", "sal 2", "pan 3"], "8"), (["a 1", "b 2", "c 3"], "0")], "SELECT SUM(m) ... WHERE p = ?"),
], "`sqlite3`, `execute`, `?`, `commit` y consultas.", "Tuplas, ciclos y archivos.")

leccion(34, "Consumir APIs con requests", r'''
Una API es un mostrador de atención: tu programa pide algo a otro por internet y recibe una respuesta, casi siempre en JSON. `requests` se instala con `pip install requests`.

```
import requests

r = requests.get(
    "https://api.ejemplo.com/clima",
    params={"ciudad": "Caracas"},
    timeout=10,
)
if r.status_code == 200:
    datos = r.json()
    print(datos["temperatura"])
```

Códigos de estado: `200` bien, `404` no existe, `401` falta permiso, `500` falló el servidor.

`params` se añade a la dirección, `post(url, json=...)` envía datos y `raise_for_status()` lanza error si algo salió mal. Pon siempre `timeout`.

No escribas claves secretas en el código. La app funciona sin internet, así que aquí practicarás cómo tratar la respuesta.
''', [
 C("¿Qué significa el código 404?", "El recurso no existe", "Todo salió bien", "El servidor se apagó"),
 F("Completa la petición (necesita internet).", 'import requests\nr = requests.[[get]]("https://api.ejemplo.com", timeout=[[10]])\nif r.[[status_code]] == 200:\n    print(r.[[json]]())', ["send", "code", "text"], ejecuta=False),
 P("La API respondió este texto. ¿Qué se imprime?", 'import json\ntexto = \'{"items": [{"n": "a"}, {"n": "b"}]}\'\nd = json.loads(texto)\nprint(d["items"][1]["n"])', "b", "a", "items"),
 W("Escribe explicar(codigo): 200 es OK, 404 No existe, cualquier 500 o más Error del servidor, otro Desconocido. Lee el código.",
   'def explicar(c):\n    if c == 200:\n        return "OK"\n    if c == 404:\n        return "No existe"\n    if c >= 500:\n        return "Error del servidor"\n    return "Desconocido"\n\nprint(explicar(int(input())))', [(["200"], "OK"), (["503"], "Error del servidor"), (["404"], "No existe"), (["302"], "Desconocido")], "Varios if con return."),
 W("Reto: lee una respuesta JSON como {\"ciudad\": \"Lara\", \"temp\": 27} y muestra: Lara: 27 grados. Si el texto no es JSON, muestra Respuesta inválida.",
   'import json\ntry:\n    d = json.loads(input())\n    print(f"{d[\'ciudad\']}: {d[\'temp\']} grados")\nexcept json.JSONDecodeError:\n    print("Respuesta inválida")', [(['{"ciudad": "Lara", "temp": 27}'], "Lara: 27 grados"), (["<html>"], "Respuesta inválida")], "json.loads dentro de try."),
], "`requests`, códigos de estado, `params`, `timeout` y JSON.", "JSON (lección 20) y excepciones.")

leccion(35, "Proyecto: calculadora con interfaz", r'''
Un proyecto grande se arma por partes: primero la lógica, que se puede probar sola, y después la ventana.

```
def calcular(a, op, b):
    if op == "+":
        return a + b
    if op == "/":
        if b == 0:
            return "Error"
        return a / b
```

La ventana solo recoge datos y llama a la lógica:

```
import tkinter as tk

def al_pulsar():
    a = float(campo_a.get())
    b = float(campo_b.get())
    resultado.config(text=calcular(a, "+", b))

v = tk.Tk()
campo_a = tk.Entry(v)
campo_b = tk.Entry(v)
resultado = tk.Label(v)
for w in (campo_a, campo_b, resultado):
    w.pack()
tk.Button(v, text="+", command=al_pulsar).pack()
v.mainloop()
```

Separar lógica e interfaz permite cambiar una sin romper la otra. Nunca uses `eval` con texto escrito por otra persona: ejecuta cualquier código.
''', [
 C("¿Por qué separar la lógica de la ventana?", "Para probarla y cambiarla por separado", "Porque Tkinter no permite funciones", "Para usar menos memoria"),
 F("Completa la división segura.", 'def dividir(a, b):\n    [[if]] b == 0:\n        [[return]] "Error"\n    return a [[/]] b\n\nprint(dividir(8, 2))\nprint(dividir(1, 0))', ["//", "for", "print"], "4.0\nError"),
 X("La calculadora junta los textos en vez de sumarlos. Corrígelo.", 'a = input()\nb = input()\nprint(a + b)', 'a = int(input())\nb = int(input())\nprint(a + b)', [(["2", "3"], "5"), (["10", "10"], "20")], "Convierte a número."),
 W("Lee un número, un operador (+ - * /) y otro número (enteros). Muestra el resultado, o Error si se divide entre cero o el operador no existe.",
   'ops = {"+": lambda a, b: a + b, "-": lambda a, b: a - b, "*": lambda a, b: a * b, "/": lambda a, b: a / b}\na = int(input())\ns = input()\nb = int(input())\ntry:\n    print(ops[s](a, b))\nexcept (KeyError, ZeroDivisionError):\n    print("Error")', [(["6", "*", "7"], "42"), (["6", "/", "0"], "Error"), (["6", "?", "1"], "Error"), (["9", "/", "2"], "4.5")], "Un diccionario de operaciones y try."),
 W("Reto: agrega historial. Lee sumas como \"2 3\" hasta la palabra fin; muestra cada resultado y al final cuántas operaciones hubo.",
   'historial = []\nwhile True:\n    t = input()\n    if t == "fin":\n        break\n    a, b = t.split()\n    historial.append(int(a) + int(b))\n    print(historial[-1])\nprint("Operaciones:", len(historial))', [(["2 3", "1 1", "fin"], "5\n2\nOperaciones: 2"), (["fin"], "Operaciones: 0")], "while True con break."),
], "Separar lógica e interfaz y manejar errores de una calculadora.", "Tkinter (lección 32), funciones, diccionarios y excepciones.")

leccion(36, "Proyecto: lista de tareas", r'''
Una lista de tareas necesita cuatro acciones: agregar, marcar como hecha, borrar y ver. Además debe recordar las tareas al cerrar.

Cada tarea puede ser un diccionario:

```
tareas = [{"texto": "Estudiar", "hecha": False}]
```

Guardar y cargar con JSON:

```
import json
from pathlib import Path

RUTA = Path("tareas.json")

def guardar(tareas):
    RUTA.write_text(json.dumps(tareas), encoding="utf-8")

def cargar():
    if RUTA.exists():
        return json.loads(RUTA.read_text(encoding="utf-8"))
    return []
```

El menú es un ciclo que lee una orden y llama a la función que toca. Construye y prueba una acción a la vez.
''', [
 P("¿Qué se imprime?", 't = [{"x": "a", "hecha": False}, {"x": "b", "hecha": True}]\nprint(len([i for i in t if not i["hecha"]]))', "1", "2", "0"),
 F("Marca la primera tarea como hecha.", 't = [{"texto": "a", "hecha": False}]\nt[0]["hecha"] = [[True]]\nfor i in t:\n    m = "x" [[if]] i["hecha"] else " "\n    print(f"[{m}] {i[\'texto\']}")', ["true", "False", "while"], "[x] a"),
 O("Ordena: convierte a JSON, recupera la lista y agrégale una tarea.", 'import json\ntexto = json.dumps(["leer"])\ncopia = json.loads(texto)\ncopia.append("correr")\nprint(copia)', "['leer', 'correr']"),
 W("Lee órdenes: \"add texto\", \"ver\" y \"fin\". Con ver, muestra las tareas numeradas.",
   'tareas = []\nwhile True:\n    o = input()\n    if o == "fin":\n        break\n    if o.startswith("add "):\n        tareas.append(o[4:])\n    elif o == "ver":\n        for n, t in enumerate(tareas, 1):\n            print(f"{n}. {t}")', [(["add leer", "add correr", "ver", "fin"], "1. leer\n2. correr"), (["add a", "ver", "fin"], "1. a")], "o[4:] quita la palabra add."),
 W("Reto: lee 3 tareas y el número de la que se completó. Guarda en tareas.json, vuelve a cargar y muestra solo las pendientes.",
   'import json\ntareas = [{"texto": input(), "hecha": False} for i in range(3)]\ntareas[int(input()) - 1]["hecha"] = True\nwith open("tareas.json", "w") as f:\n    json.dump(tareas, f)\nwith open("tareas.json") as f:\n    for t in json.load(f):\n        if not t["hecha"]:\n            print(t["texto"])', [(["a", "b", "c", "2"], "a\nc"), (["x", "y", "z", "1"], "y\nz")], "La tarea n está en la posición n - 1."),
], "Un programa completo: datos, menú y guardado en JSON.", "Listas, diccionarios, JSON y ciclos.")

leccion(37, "Proyecto: sistema de contaduría", r'''
La contabilidad básica registra ingresos y egresos, y calcula el saldo.

Cada movimiento tiene fecha, concepto, tipo y monto:

```
movimientos = [
    ("2026-12-01", "venta", "ingreso", 100),
    ("2026-12-02", "luz", "egreso", 30),
]

saldo = 0
for fecha, concepto, tipo, monto in movimientos:
    saldo += monto if tipo == "ingreso" else -monto
print(saldo)
```

Muestra `70`.

Para dinero no uses `float`: `0.1 + 0.2` da `0.30000000000000004`. Usa `Decimal` o guarda céntimos como enteros.

```
from decimal import Decimal
print(Decimal("0.10") + Decimal("0.20"))
```

Muestra `0.30`. Guarda los movimientos en CSV o SQLite para no perderlos.
''', [
 P("¿Qué se imprime?", 'from decimal import Decimal\nprint(0.1 + 0.2 == 0.3, Decimal("0.1") + Decimal("0.2") == Decimal("0.3"))', "False True", "True True", "False False"),
 F("Calcula los ingresos totales.", 'mov = [("ingreso", 50), ("egreso", 20), ("ingreso", 5)]\ntotal = [[sum]](m for t, m [[in]] mov [[if]] t == "ingreso")\nprint(total)', ["len", "for", "while"], "55"),
 X("Los montos decimales dan un total raro. Usa Decimal.", 'a = float(input())\nb = float(input())\nprint(a + b)', 'from decimal import Decimal\na = Decimal(input())\nb = Decimal(input())\nprint(a + b)', [(["0.10", "0.20"], "0.30"), (["1.15", "2.25"], "3.40")], "Decimal recibe el texto tal cual."),
 W("Lee movimientos como \"ingreso 100\" o \"egreso 30\" hasta fin, y muestra el saldo.",
   'saldo = 0\nwhile True:\n    t = input()\n    if t == "fin":\n        break\n    tipo, monto = t.split()\n    if tipo == "ingreso":\n        saldo += int(monto)\n    else:\n        saldo -= int(monto)\nprint(saldo)', [(["ingreso 100", "egreso 30", "fin"], "70"), (["egreso 5", "fin"], "-5")], "Acumulador con signo según el tipo."),
 W("Reto: lee 3 movimientos como \"concepto monto\" (negativo si es gasto). Guárdalos en libro.csv, léelo y muestra ingresos, egresos y saldo en tres líneas.",
   'import csv\nwith open("libro.csv", "w", newline="") as f:\n    w = csv.writer(f)\n    for i in range(3):\n        w.writerow(input().split())\nin_ = eg = 0\nwith open("libro.csv", newline="") as f:\n    for concepto, monto in csv.reader(f):\n        m = int(monto)\n        if m > 0:\n            in_ += m\n        else:\n            eg -= m\nprint(in_)\nprint(eg)\nprint(in_ - eg)', [(["venta 100", "luz -30", "venta 50"], "150\n30\n120"), (["a -1", "b -2", "c 10"], "10\n3\n7")], "Separa positivos y negativos."),
], "Saldo, ingresos, egresos y `Decimal` para dinero.", "CSV (lección 20), comprensiones y ciclos.")

leccion(38, "Proyecto: caja registradora", r'''
Una caja registradora busca productos, suma la compra, aplica impuesto, cobra y da el vuelto.

El catálogo es un diccionario de código a (nombre, precio):

```
catalogo = {"1": ("pan", 20), "2": ("leche", 35)}
carrito = []
carrito.append((catalogo["1"], 2))

total = 0
for (nombre, precio), cantidad in carrito:
    total += precio * cantidad
print(total)
```

Muestra `40`.

El IVA del 16 con enteros: `total * 16 // 100` (redondea hacia abajo; en un sistema real hay que seguir la regla de redondeo que exija la ley).

Valida todo: que el código exista, que la cantidad sea positiva y que el pago alcance.
''', [
 P("¿Qué se imprime?", 'precios = {"a": 10, "b": 5}\ncarrito = ["a", "b", "a"]\nprint(sum(precios[c] for c in carrito))', "25", "15", "30"),
 F("Calcula el IVA y el total.", 'sub = 200\niva = sub * [[16]] // [[100]]\nprint(f"IVA: {[[iva]]}, total: {sub + iva}")', ["10", "sub", "1000"], "IVA: 32, total: 232"),
 X("Si el código no existe, el programa se cae. Haz que muestre No existe.", 'precios = {"1": 20}\nprint(precios[input()])', 'precios = {"1": 20}\nprint(precios.get(input(), "No existe"))', [(["1"], "20"), (["9"], "No existe")], "Usa get."),
 W("Lee el total y el pago. Muestra el vuelto, o Falta dinero.",
   't = int(input())\np = int(input())\nif p >= t:\n    print("Vuelto:", p - t)\nelse:\n    print("Falta dinero")', [(["40", "50"], "Vuelto: 10"), (["40", "30"], "Falta dinero"), (["7", "7"], "Vuelto: 0")], "Compara antes de restar."),
 W("Reto: con el catálogo dado, lee \"codigo cantidad\" hasta fin, ignora códigos inexistentes mostrando No existe, y al final muestra el total.",
   'catalogo = {"1": ("pan", 20), "2": ("leche", 35)}\ntotal = 0\nwhile True:\n    t = input()\n    if t == "fin":\n        break\n    c, n = t.split()\n    if c in catalogo:\n        total += catalogo[c][1] * int(n)\n    else:\n        print("No existe")\nprint("Total:", total)', [(["1 2", "2 1", "fin"], "Total: 75"), (["9 1", "1 1", "fin"], "No existe\nTotal: 20")], "catalogo[c][1] es el precio.", base='catalogo = {"1": ("pan", 20), "2": ("leche", 35)}\n'),
], "Catálogo, carrito, impuesto, vuelto y validaciones.", "Diccionarios, tuplas, ciclos y `get`.")

leccion(39, "Proyecto: inventario de almacén", r'''
Un almacén mayorista controla existencias: entradas, salidas, stock mínimo y valor del inventario.

Una clase por producto junta datos y reglas:

```
class Producto:
    def __init__(self, nombre, precio, stock=0):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def entrada(self, n):
        self.stock += n

    def salida(self, n):
        if n > self.stock:
            raise ValueError("stock insuficiente")
        self.stock -= n

    def valor(self):
        return self.precio * self.stock
```

El inventario es un diccionario de código a producto. Para guardarlo usa SQLite; para informes, CSV.

Organiza el proyecto en módulos: `modelos.py` (clases), `datos.py` (guardar y cargar) y `main.py` (menú).
''', [
 P("¿Qué se imprime?", 'stock = {"a": 3, "b": 20, "c": 1}\nbajos = sorted(k for k, v in stock.items() if v < 5)\nprint(bajos)', "['a', 'c']", "['b']", "['c', 'a']"),
 F("Impide sacar más de lo que hay.", 'stock = 5\npedido = 8\n[[try]]:\n    if pedido > stock:\n        [[raise]] ValueError("sin stock")\n[[except]] ValueError as e:\n    print(e)', ["catch", "throw", "if"], "sin stock"),
 O("Ordena la entrada y salida de mercancía.", 'stock = 0\nstock += 10\nstock *= 2\nstock -= 5\nprint(stock)', "15"),
 W("Lee movimientos \"entra n\" o \"sale n\" hasta fin. Si una salida supera el stock, muestra Insuficiente y no la apliques. Al final muestra el stock.",
   'stock = 0\nwhile True:\n    t = input()\n    if t == "fin":\n        break\n    tipo, n = t.split()\n    n = int(n)\n    if tipo == "entra":\n        stock += n\n    elif n <= stock:\n        stock -= n\n    else:\n        print("Insuficiente")\nprint(stock)', [(["entra 10", "sale 3", "fin"], "7"), (["entra 2", "sale 5", "fin"], "Insuficiente\n2")], "Valida antes de restar."),
 W("Reto: crea la clase Producto con un método valor() (precio por stock). Lee 2 productos como \"nombre precio stock\" y muestra el de mayor valor de inventario y el valor total.",
   'class Producto:\n    def __init__(self, nombre, precio, stock):\n        self.nombre = nombre\n        self.precio = precio\n        self.stock = stock\n\n    def valor(self):\n        return self.precio * self.stock\n\nlista = []\nfor i in range(2):\n    n, p, s = input().split()\n    lista.append(Producto(n, int(p), int(s)))\nprint(max(lista, key=lambda x: x.valor()).nombre)\nprint(sum(x.valor() for x in lista))', [(["arroz 2 100", "cafe 9 10"], "arroz\n290"), (["a 1 1", "b 5 5"], "b\n26")], "max con key=lambda x: x.valor()."),
], "Un sistema con clases, validaciones y reportes.", "Clases, excepciones, comprensiones y SQLite.")
