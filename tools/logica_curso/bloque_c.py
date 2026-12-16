"""Lógica, lecciones 16 a 21 (Bloque C: algoritmos, y los dos mini-proyectos).
Uso: python3 bloque_c.py ../../assets/content/logica
"""
import math
from comun import *

LESSONS = []

# ---------------------------------------------------------------- 16
LINEAL = '''Funcion buscar(lista, x)
  Para i <- 0 Hasta Longitud(lista) - 1 Hacer
    Si lista[i] = x Entonces
      Retornar i
    FinSi
  FinPara
  Retornar -1
FinFuncion
'''
BINARIA = '''Funcion buscar_binaria(lista, x)
  bajo <- 0
  alto <- Longitud(lista) - 1
  Mientras bajo <= alto Hacer
    medio <- (bajo + alto) DIV 2
    Si lista[medio] = x Entonces
      Retornar medio
    FinSi
    Si lista[medio] < x Entonces
      bajo <- medio + 1
    Sino
      alto <- medio - 1
    FinSi
  FinMientras
  Retornar -1
FinFuncion
'''

LESSONS.append({"id": "logica-16", "title": "Búsqueda lineal y binaria",
"theory": T(
"Buscar un dato en una lista es una de las tareas más comunes. Hay dos métodos básicos.",
"La búsqueda lineal revisa los datos uno por uno, desde el primero, hasta encontrar el que se busca. Devuelve su posición, o -1 si no está. `Retornar` dentro del ciclo termina la función en cuanto lo encuentra:",
ejemplo(LINEAL + '\nEscribir buscar([7, 3, 9, 3], 9)\nEscribir buscar([7, 3, 9, 3], 5)'),
"Funciona con cualquier lista, pero si el dato no está hay que revisarlos todos.",
"La búsqueda binaria es mucho más rápida, pero exige que la lista esté ordenada. Se mira el dato del medio: si es el buscado, listo; si es menor que el buscado, se descarta la mitad izquierda; si es mayor, la derecha. Y se repite con la mitad que queda:",
ejemplo(BINARIA + '\nEscribir buscar_binaria([2, 4, 6, 8, 10, 12], 10)\nEscribir buscar_binaria([2, 4, 6, 8, 10, 12], 5)'),
"`DIV` de la lección 4 saca la posición del medio. Con 1.000 datos, la búsqueda lineal puede hacer 1.000 pasos y la binaria unos 10, porque cada paso descarta la mitad.",
),
"exercises": [
 mc("¿Qué muestra este algoritmo? (la posición del 9)", ["2", "3", "-1"], 0,
    code=LINEAL + "\nEscribir buscar([7, 3, 9, 3], 9)", out="2", same=True),
 mc("¿Qué necesita la lista para poder usar búsqueda binaria?",
    ["Estar ordenada", "Tener solo números pares", "Ser corta"], 0),
 fill("Completa la búsqueda binaria: decide qué mitad descartar.",
    "Funcion buscar_binaria(lista, x)\n  bajo <- 0\n  alto <- Longitud(lista) - 1\n  Mientras bajo <= alto Hacer\n    medio <- (bajo + alto) DIV 2\n    Si lista[medio] = x Entonces\n      Retornar medio\n    FinSi\n    Si lista[medio] < x Entonces\n      bajo <- ___\n    Sino\n      alto <- ___\n    FinSi\n  FinMientras\n  Retornar -1\nFinFuncion\n\nEscribir buscar_binaria([2, 4, 6, 8, 10], 8)",
    ["medio + 1", "medio - 1", "medio", "bajo + 1"], ["medio + 1", "medio - 1"], out="3"),
 order("Ordena las líneas de la función que busca x en una lista: devuelve su posición, o -1 si no está.",
    ["Funcion buscar(lista, x)", "  Para i <- 0 Hasta Longitud(lista) - 1 Hacer", "    Si lista[i] = x Entonces",
     "      Retornar i", "    FinSi", "  FinPara", "  Retornar -1", "FinFuncion"], out="2\n-1",
    suffix="Escribir buscar([5, 8, 6], 6)\nEscribir buscar([5, 8, 6], 1)"),
 mc("¿Qué muestra este algoritmo? (la lista ya está ordenada)", ["5\n-1", "4\n-1", "5\n0"], 0,
    code=BINARIA + "\nlista <- [3, 8, 12, 20, 25, 31, 40]\nEscribir buscar_binaria(lista, 31)\nEscribir buscar_binaria(lista, 10)",
    out="5\n-1", same=True),
]})

# ---------------------------------------------------------------- 17
def _pasadas(lst):
    lst = list(lst)
    estados = [list(lst)]
    for i in range(len(lst) - 1):
        for j in range(len(lst) - 1 - i):
            if lst[j] > lst[j + 1]:
                lst[j], lst[j + 1] = lst[j + 1], lst[j]
        estados.append(list(lst))
    return estados

BURBUJA = '''Funcion burbuja(lista)
  n <- Longitud(lista)
  Para i <- 0 Hasta n - 2 Hacer
    Para j <- 0 Hasta n - 2 - i Hacer
      Si lista[j] > lista[j + 1] Entonces
        temp <- lista[j]
        lista[j] <- lista[j + 1]
        lista[j + 1] <- temp
      FinSi
    FinPara
  FinPara
  Retornar lista
FinFuncion
'''
EST = _pasadas([5, 2, 9, 1])
assert EST[-1] == [1, 2, 5, 9] and run(BURBUJA + "\nEscribir burbuja([5, 2, 9, 1])") == "[1, 2, 5, 9]"
TABLA_BURBUJA = "Inicio:    " + " ".join(map(str, EST[0])) + "".join(
    "\nPasada %d:  %s" % (i, " ".join(map(str, e))) for i, e in enumerate(EST[1:], 1))
INSERCION = '''Funcion insercion(lista)
  Para i <- 1 Hasta Longitud(lista) - 1 Hacer
    valor <- lista[i]
    j <- i - 1
    Mientras j >= 0 Y lista[j] > valor Hacer
      lista[j + 1] <- lista[j]
      j <- j - 1
    FinMientras
    lista[j + 1] <- valor
  FinPara
  Retornar lista
FinFuncion
'''
PASADA1 = '''lista <- [5, 2, 9, 1]
Para j <- 0 Hasta 2 Hacer
  Si lista[j] > lista[j + 1] Entonces
    temp <- lista[j]
    lista[j] <- lista[j + 1]
    lista[j + 1] <- temp
  FinSi
FinPara
Escribir lista'''

LESSONS.append({"id": "logica-17", "title": "Ordenamiento",
"theory": T(
"Ordenar una lista es poner sus datos de menor a mayor. Hay muchos métodos; estos son los clásicos.",
"Intercambiar dos datos necesita una variable auxiliar, porque si no se pierde uno (lección 3: una variable solo guarda el último valor):",
"```\ntemp <- lista[0]\nlista[0] <- lista[1]\nlista[1] <- temp\n```",
"Burbuja: compara cada dato con el siguiente y los intercambia si están al revés. En cada pasada, el mayor «sube» al final como una burbuja. Así cambia la lista [5, 2, 9, 1]:",
"```\n" + TABLA_BURBUJA + "\n```",
"```\n" + BURBUJA + "```",
"Selección: busca el menor de los datos que faltan por ordenar y lo pone en su lugar, uno por uno.",
"Inserción: toma cada dato y lo mete en el sitio correcto entre los anteriores, que ya están ordenados, como al ordenar cartas en la mano:",
ejemplo(INSERCION + "\nEscribir insercion([4, 2, 7, 1])"),
"Estos tres métodos son sencillos pero lentos con listas grandes. El ordenamiento rápido divide la lista en dos y ordena cada mitad; para programarlo hace falta recursión, que veremos en la siguiente lección.",
),
"exercises": [
 mc("¿En qué posición está el menor dato? (así empieza el ordenamiento por selección)", ["1", "3", "0"], 0,
    code="lista <- [6, 3, 8, 3, 9]\npos <- 0\nPara i <- 1 Hasta Longitud(lista) - 1 Hacer\n  Si lista[i] < lista[pos] Entonces\n    pos <- i\n  FinSi\nFinPara\nEscribir pos", out="1", same=True),
 mc("Esta es una sola pasada del método burbuja. ¿Cómo queda la lista?", ["[2, 5, 1, 9]", "[1, 2, 5, 9]", "[2, 5, 9, 1]"], 0,
    code=PASADA1, out="[2, 5, 1, 9]", same=True),
 fill("Completa la burbuja para ordenar de menor a mayor.",
    "lista <- [3, 1, 2]\nPara i <- 0 Hasta 1 Hacer\n  Para j <- 0 Hasta 1 Hacer\n    Si lista[j] ___ lista[j + 1] Entonces\n      temp <- lista[j]\n      lista[j] <- lista[___]\n      lista[j + 1] <- ___\n    FinSi\n  FinPara\nFinPara\nEscribir lista",
    [">", "<", "j + 1", "j", "temp", "lista[j]"], [">", "j + 1", "temp"], out="[1, 2, 3]"),
 order("Ordena las líneas para intercambiar los dos primeros datos y mostrar la lista.",
    ["lista <- [9, 4, 6]", "temp <- lista[0]", "lista[0] <- lista[1]", "lista[1] <- temp", "Escribir lista"], out="[4, 9, 6]"),
 mc("¿Qué muestra este algoritmo? (ordenamiento por inserción)", ["[1, 2, 4, 7]", "[4, 2, 7, 1]", "[7, 4, 2, 1]"], 0,
    code=INSERCION + "\nEscribir insercion([4, 2, 7, 1])", out="[1, 2, 4, 7]", same=True),
]})

# ---------------------------------------------------------------- 18
FACTORIAL = '''Funcion factorial(n)
  Si n <= 1 Entonces
    Retornar 1
  FinSi
  Retornar n * factorial(n - 1)
FinFuncion
'''
RAPIDO = '''Funcion rapido(lista)
  Si Longitud(lista) <= 1 Entonces
    Retornar lista
  FinSi
  pivote <- lista[0]
  menores <- []
  mayores <- []
  Para i <- 1 Hasta Longitud(lista) - 1 Hacer
    Si lista[i] < pivote Entonces
      Agregar menores, lista[i]
    Sino
      Agregar mayores, lista[i]
    FinSi
  FinPara
  Retornar rapido(menores) + [pivote] + rapido(mayores)
FinFuncion
'''
EN_ORDEN = '''Funcion en_orden(nodo)
  Si nodo = Nulo Entonces
    Retornar []
  FinSi
  Retornar en_orden(nodo.izquierdo) + [nodo.valor] + en_orden(nodo.derecho)
FinFuncion
'''
ARBOL = '''raiz <- Nodo(8)
raiz.izquierdo <- Nodo(3)
raiz.derecho <- Nodo(10)
raiz.izquierdo.izquierdo <- Nodo(1)
raiz.izquierdo.derecho <- Nodo(6)
raiz.derecho.derecho <- Nodo(14)'''
SIN_BASE = "Funcion contar(n)\n  Escribir n\n  contar(n - 1)\nFinFuncion\n\ncontar(3)"

LESSONS.append({"id": "logica-18", "title": "Recursión",
"theory": T(
"Una función recursiva es una función que se llama a sí misma. Resuelve un problema reduciéndolo a uno más pequeño del mismo tipo. Siempre necesita dos partes: un caso base, que se resuelve sin llamarse y detiene todo, y un caso recursivo, que se llama con un problema más pequeño.",
"El factorial de n es n × (n-1) × … × 1. Es n por el factorial de n-1:",
ejemplo(FACTORIAL + "\nEscribir factorial(4)"),
"La computadora calcula `factorial(4)` = 4 × `factorial(3)` = 4 × 3 × `factorial(2)` = 4 × 3 × 2 × `factorial(1)`. Ahí está el caso base (`n <= 1`), que devuelve 1, y las multiplicaciones se resuelven de vuelta.",
"Sin caso base la función se llamaría para siempre y el algoritmo incumpliría la cualidad de terminar (lección 1).",
"La recursión es natural con los árboles de la lección 14: el recorrido «en orden» visita el hijo izquierdo, luego el nodo, luego el hijo derecho. En un árbol de búsqueda da los valores ordenados:",
ejemplo(EN_ORDEN + "\n" + ARBOL + "\nEscribir en_orden(raiz)"),
"También permite programar el ordenamiento rápido que quedó pendiente: se elige un pivote, se separan los menores y los mayores, y se ordena cada grupo con la misma función:",
ejemplo(RAPIDO + "\nEscribir rapido([5, 2, 9, 1, 7])"),
),
"exercises": [
 mc("¿Qué muestra este algoritmo?", ["24", "10", "16"], 0,
    code=FACTORIAL + "\nEscribir factorial(4)", out="24", same=True),
 (falla(SIN_BASE, RecursionError), mc("¿Qué le falta a esta función para que termine?",
    ["Un caso base que detenga las llamadas", "Un `Retornar` con un valor", "Un ciclo `Para`"], 0, code=SIN_BASE))[1],
 fill("Completa la función recursiva que suma los números de 1 a n.",
    "Funcion sumar(n)\n  Si n = 0 Entonces\n    Retornar ___\n  FinSi\n  Retornar n + sumar(n ___ 1)\nFinFuncion\n\nEscribir sumar(4)",
    ["0", "1", "-", "+", "*"], ["0", "-"], out="10"),
 order("Ordena las líneas de la función recursiva que cuenta hacia atrás (cuenta(3) muestra 3, 2 y 1).",
    ["Funcion cuenta(n)", "  Si n > 0 Entonces", "    Escribir n", "    cuenta(n - 1)", "  FinSi", "FinFuncion"],
    out="3\n2\n1", suffix="cuenta(3)"),
 mc("¿Qué muestra este algoritmo? (recorre el árbol de la lección 14)",
    ["[1, 3, 6, 8, 10, 14]", "[8, 3, 10, 1, 6, 14]", "[14, 10, 8, 6, 3, 1]"], 0,
    code=EN_ORDEN + "\n" + ARBOL + "\nEscribir en_orden(raiz)", out="[1, 3, 6, 8, 10, 14]", same=True),
]})

# ---------------------------------------------------------------- 19
def _fila(n):
    return (str(n), str(math.ceil(math.log2(n))), str(n), str(n * n))
FIL = [_fila(n) for n in (10, 100, 1000)]
assert FIL[2] == ("1000", "10", "1000", "1000000")
TABLA_O = "n      log n   n      n²\n" + "\n".join(
    "%s %s %s %s" % (a.ljust(6), b.ljust(7), c.ljust(6), d) for a, b, c, d in FIL)
CONTAR_ANIDADO = '''pasos <- 0
Para i <- 1 Hasta 4 Hacer
  Para j <- 1 Hasta 3 Hacer
    pasos <- pasos + 1
  FinPara
FinPara
Escribir pasos'''

LESSONS.append({"id": "logica-19", "title": "Complejidad: notación Big O",
"theory": T(
"Dos algoritmos pueden resolver el mismo problema y uno ser muchísimo más rápido. Para compararlos no se mide el tiempo, que depende de la computadora, sino cuántos pasos hacen según el tamaño n de los datos. A eso se le llama complejidad, y se escribe con la notación Big O.",
"Contar pasos es poner un acumulador (lección 6):",
ejemplo("pasos <- 0\nPara i <- 1 Hasta 10 Hacer\n  pasos <- pasos + 1\nFinPara\nEscribir pasos"),
"Los casos más comunes:",
"O(1), constante: siempre los mismos pasos, como leer `lista[0]`.\nO(log n), logarítmica: cada paso descarta la mitad, como la búsqueda binaria.\nO(n), lineal: un ciclo que recorre todo, como la búsqueda lineal.\nO(n log n): como el ordenamiento rápido en promedio.\nO(n²), cuadrática: un ciclo dentro de otro, como burbuja, selección e inserción.",
"Así crecen los pasos al aumentar n (log n son las veces que se puede partir n por la mitad):",
"```\n" + TABLA_O + "\n```",
"Con 1.000 datos, un algoritmo O(n²) hace un millón de pasos y uno O(log n) solo diez. Por eso con muchos datos importa elegir bien. Big O no cuenta los pasos exactos: ignora los números pequeños y se fija en cómo crece.",
),
"exercises": [
 mc("¿Qué muestra este algoritmo? (cuenta los pasos de dos ciclos, uno dentro del otro)", ["12", "7", "3"], 0,
    code=CONTAR_ANIDADO, out="12", same=True),
 mc("Este algoritmo recorre una lista con un solo ciclo. ¿Qué complejidad tiene?", ["O(n)", "O(1)", "O(n²)"], 0,
    code="suma <- 0\nPara cada x En lista Hacer\n  suma <- suma + x\nFinPara"),
 fill("Completa el algoritmo que cuenta cuántas veces se puede partir 16 por la mitad hasta llegar a 1.",
    "n <- 16\npasos <- 0\nMientras n > 1 Hacer\n  n <- n ___ 2\n  pasos <- pasos + ___\nFinMientras\nEscribir pasos",
    ["DIV", "MOD", "1", "0"], ["DIV", "1"], out="4"),
 order("Ordena las líneas para mostrar cómo se reduce n a la mitad en cada vuelta: 8, 4, 2 y 1.",
    ["n <- 16", "Mientras n > 1 Hacer", "  n <- n DIV 2", "  Escribir n", "FinMientras"], out="8\n4\n2\n1"),
 mc("Tienes una lista ORDENADA de 1.000.000 de datos. ¿Cuál método de búsqueda es más rápido?",
    ["Búsqueda binaria, O(log n): unos 20 pasos", "Búsqueda lineal, O(n): hasta 1.000.000 de pasos",
     "Las dos hacen los mismos pasos"], 0),
]})

# ---------------------------------------------------------------- 20
ADIVINA = '''secreto <- 42
intentos <- 0
adivinado <- Falso
Mientras NO adivinado Hacer
  Leer numero
  intentos <- intentos + 1
  Si numero = secreto Entonces
    Escribir "¡Correcto en ", intentos, " intentos!"
    adivinado <- Verdadero
  Sino
    Si numero < secreto Entonces
      Escribir "Más alto"
    Sino
      Escribir "Más bajo"
    FinSi
  FinSi
FinMientras'''
PISTA = '''Funcion pista(numero, secreto)
  Si numero = secreto Entonces
    Retornar "Correcto"
  FinSi
  Si numero < secreto Entonces
    Retornar "Más alto"
  FinSi
  Retornar "Más bajo"
FinFuncion
'''
LIMITE = '''secreto <- 42
intentos <- 0
adivinado <- Falso
Mientras NO adivinado Y intentos < 3 Hacer
  Leer numero
  intentos <- intentos + 1
  Si numero = secreto Entonces
    adivinado <- Verdadero
  FinSi
FinMientras
Si adivinado Entonces
  Escribir "Ganaste"
Sino
  Escribir "Perdiste"
FinSi'''

LESSONS.append({"id": "logica-20", "title": "Mini-proyecto: adivina el número",
"theory": T(
"Es hora de juntar lo aprendido en un programa completo: un juego donde la persona adivina un número secreto y el programa le da pistas.",
"El plan, en palabras: guardar el número secreto, pedir un número, comparar, decir «Más alto» o «Más bajo», contar los intentos y repetir hasta que acierte. Eso usa variables, `Leer`, un ciclo `Mientras` y condicionales. La variable `adivinado` es lógica: vale Falso hasta que la persona acierta.",
"```\n" + ADIVINA + "\n```",
"Si la persona escribe 50, 30 y 42, el programa muestra:",
"```\n" + run(ADIVINA, "50\n30\n42") + "\n```",
"El programa puede ordenarse mejor con una función, que hace una sola cosa (lección 8). Aquí `pista` decide qué responder:",
ejemplo(PISTA + "\nEscribir pista(10, 42)\nEscribir pista(80, 42)"),
"Un truco: la mejor estrategia es la búsqueda binaria (lección 16). Probar siempre el número del medio del rango que queda permite acertar un número del 1 al 100 en 7 intentos como máximo.",
),
"exercises": [
 mc("Si la persona escribe 50, 30 y 42, ¿qué muestra el programa?",
    ["Más bajo\nMás alto\n¡Correcto en 3 intentos!", "Más alto\nMás bajo\n¡Correcto en 3 intentos!", "Más bajo\nMás alto\n¡Correcto en 2 intentos!"], 0,
    code=ADIVINA, out="Más bajo\nMás alto\n¡Correcto en 3 intentos!", stdin="50\n30\n42", same=True),
 mc("¿Por qué `adivinado` empieza en Falso?",
    ["Para que el ciclo `Mientras NO adivinado` se ejecute al menos una vez", "Para que el programa termine de inmediato", "Porque las variables lógicas siempre empiezan en Falso"], 0),
 fill("Completa la función que da la pista.", PISTA.replace("numero < secreto", "numero ___ secreto").replace('Retornar "Más bajo"', "Retornar ___") +
    "\nEscribir pista(10, 42)\nEscribir pista(80, 42)",
    ["<", ">", '"Más bajo"', '"Más alto"'], ["<", '"Más bajo"'], out="Más alto\nMás bajo"),
 order("Ordena las líneas: el juego da 3 intentos y avisa cuando se acaban.",
    ["intentos <- 0", "Mientras intentos < 3 Hacer", "  intentos <- intentos + 1", '  Escribir "Intento ", intentos',
     "FinMientras", 'Escribir "Sin más intentos"'], out="Intento 1\nIntento 2\nIntento 3\nSin más intentos"),
 mc("Esta versión solo da 3 intentos. Si la persona escribe 10, 20, 30 y 42, ¿qué muestra?", ["Perdiste", "Ganaste", "Nada"], 0,
    code=LIMITE, out="Perdiste", stdin="10\n20\n30\n42", same=True),
]})

# ---------------------------------------------------------------- 21
AGENDA_FN = '''Funcion agregar(agenda, nombre, telefono)
  agenda[nombre] <- telefono
FinFuncion

Funcion buscar(agenda, nombre)
  Si Contiene(agenda, nombre) Entonces
    Retornar agenda[nombre]
  FinSi
  Retornar "No existe"
FinFuncion

Funcion borrar(agenda, nombre)
  Si Contiene(agenda, nombre) Entonces
    Borrar agenda, nombre
    Retornar Verdadero
  FinSi
  Retornar Falso
FinFuncion
'''
AGENDA_MENU = '''agenda <- {}
opcion <- ""
Mientras opcion <> "salir" Hacer
  Leer opcion
  Si opcion = "nuevo" Entonces
    Leer nombre
    Leer telefono
    agregar(agenda, nombre, telefono)
  FinSi
  Si opcion = "ver" Entonces
    Leer nombre
    Escribir buscar(agenda, nombre)
  FinSi
FinMientras'''
STDIN_AG = "nuevo\nAna\n555-1111\nver\nAna\nver\nLuis\nsalir"

LESSONS.append({"id": "logica-21", "title": "Mini-proyecto: agenda de contactos",
"theory": T(
"Segundo proyecto: una agenda de contactos. Guarda nombres con sus teléfonos y permite agregar, buscar, borrar y listar.",
"La estructura de datos natural es un diccionario (lección 11): la clave es el nombre y el valor es el teléfono. Cada operación será una función (lección 8):",
"```\n" + AGENDA_FN + "```",
"Las funciones reciben la agenda y la modifican directamente: con diccionarios y listas, un parámetro no es una copia sino la misma estructura (lección 9).",
"El programa principal es un menú: un ciclo que lee una opción y llama a la función que corresponde, hasta que la persona escribe `salir`:",
"```\n" + AGENDA_MENU + "\n```",
"Si la persona escribe:",
"```\n" + STDIN_AG + "\n```",
"el programa muestra:",
"```\n" + run(AGENDA_FN + "\n" + AGENDA_MENU, STDIN_AG) + "\n```",
"Fíjate cómo se combinan variables, condicionales, ciclos, funciones y un diccionario. Con ellas se puede construir casi cualquier programa. Con esto terminas el curso de lógica.",
),
"exercises": [
 mc("¿Qué muestra este algoritmo?", ["0412-222\nNo existe", "No existe\n0412-222", "0414-111\nNo existe"], 0,
    code=AGENDA_FN + '\nagenda <- {}\nagregar(agenda, "Ana", "0414-111")\nagregar(agenda, "Luis", "0412-222")\nEscribir buscar(agenda, "Luis")\nEscribir buscar(agenda, "Eva")',
    out="0412-222\nNo existe", same=True),
 mc("¿Qué muestra este algoritmo? (borra dos veces el mismo contacto)", ["Verdadero\nFalso\n0", "Verdadero\nVerdadero\n0", "Verdadero\nFalso\n1"], 0,
    code=AGENDA_FN + '\nagenda <- {"Ana": "555-1111"}\nEscribir borrar(agenda, "Ana")\nEscribir borrar(agenda, "Ana")\nEscribir Longitud(agenda)',
    out="Verdadero\nFalso\n0", same=True),
 fill("Completa la función que muestra todos los contactos.",
    'Funcion listar(agenda)\n  Para cada nombre En ___ Hacer\n    Escribir nombre, ": ", agenda[___]\n  FinPara\nFinFuncion\n\nagenda <- {"Ana": "111", "Luis": "222"}\nlistar(agenda)',
    ["agenda", "nombre", "Longitud", "telefono"], ["agenda", "nombre"], out="Ana: 111\nLuis: 222"),
 order("Ordena las líneas: lee un nombre y un teléfono, crea la agenda con ese contacto y muéstrala.",
    ["Leer nombre", "Leer telefono", "agenda <- {nombre: telefono}", "Escribir agenda"], out='{"Ana": "555-1111"}', stdin="Ana\n555-1111"),
 mc("Si la persona escribe nuevo, Ana, 555-1111, ver, Ana, ver, Luis y salir, ¿qué muestra el programa?",
    ["555-1111\nNo existe", "No existe\n555-1111", "555-1111\n555-1111"], 0,
    code=AGENDA_FN + "\n" + AGENDA_MENU, out="555-1111\nNo existe", stdin=STDIN_AG, same=True),
]})

guardar(LESSONS, 16)
