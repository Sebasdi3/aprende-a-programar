"""Lógica, lecciones 9 a 15 (Bloque B: estructuras de datos).
Uso: python3 bloque_b.py ../../assets/content/logica
"""
from comun import *

LESSONS = []

# ---------------------------------------------------------------- 9
L9_RECORRER = '''notas <- [12, 8, 15]
Para i <- 0 Hasta Longitud(notas) - 1 Hacer
  Escribir notas[i]
FinPara'''
L9_ALIAS = '''a <- [1, 2]
b <- a
Agregar b, 3
Escribir a'''

LESSONS.append({"id": "logica-09", "title": "Listas y arreglos",
"theory": T(
"Una lista guarda varios datos en una sola variable, en orden. Se escribe entre corchetes:",
ejemplo('notas <- [12, 8, 15]\nEscribir notas[0]\nEscribir Longitud(notas)'),
"Cada dato tiene una posición, y las posiciones empiezan en 0: `notas[0]` es el primero, `notas[1]` el segundo. `Longitud(notas)` dice cuántos datos hay, así que la última posición es `Longitud(notas) - 1`.",
"Puedes cambiar un dato con la flecha, `notas[1] <- 10`, y añadir uno al final con `Agregar notas, 20`.",
"Para pasar por todos los datos se usa un ciclo de la lección 6, con la posición:",
ejemplo(L9_RECORRER),
"O, más corto, `Para cada nota En notas Hacer`, que da cada dato sin usar posiciones.",
"Cuidado: con las listas, `b <- a` no hace una copia. Las dos variables apuntan a la misma lista, y un cambio hecho con una se ve en la otra (con números y textos sí se copia el valor, como en la lección 3):",
ejemplo(L9_ALIAS),
),
"exercises": [
 mc("¿Qué muestra este algoritmo?", ["12\n3", "12\n2", "8\n3"], 0,
    code="notas <- [12, 8, 15]\nEscribir notas[0]\nEscribir Longitud(notas)", out="12\n3", same=True),
 mc("¿Qué muestra este algoritmo? Recuerda que `b <- a` no copia una lista.",
    ["[5, 9, 7]", "[5, 6, 7]", "[9, 9, 9]"], 0,
    code="a <- [5, 6, 7]\nb <- a\nb[1] <- 9\nEscribir a", out="[5, 9, 7]", same=True),
 fill("Completa el ciclo que suma todas las notas.",
    "notas <- [4, 6, 10]\nsuma <- 0\n___ nota ___ notas Hacer\n  suma <- suma + nota\nFinPara\nEscribir suma",
    ["Para cada", "En", "Hasta", "Mientras"], ["Para cada", "En"], out="20"),
 order("Ordena las líneas para mostrar el mayor número de la lista (12).",
    ["numeros <- [3, 9, 12, 4]", "mayor <- numeros[0]", "Para cada n En numeros Hacer", "  Si n > mayor Entonces",
     "    mayor <- n", "  FinSi", "FinPara", "Escribir mayor"], out="12"),
 mc("¿Qué muestra este algoritmo? (cuenta cuántos datos superan el límite)", ["3", "2", "4"], 0,
    code='''Funcion contar_mayores(lista, limite)
  cont <- 0
  Para cada x En lista Hacer
    Si x > limite Entonces
      cont <- cont + 1
    FinSi
  FinPara
  Retornar cont
FinFuncion

Escribir contar_mayores([5, 12, 8, 20], 7)''', out="3", same=True),
]})

# ---------------------------------------------------------------- 10
INVERTIR = '''al_reves <- ""
Para cada letra En "sol" Hacer
  al_reves <- letra + al_reves
FinPara
Escribir al_reves'''
PALINDROMO = '''Funcion es_palindromo(t)
  al_reves <- ""
  Para cada letra En t Hacer
    al_reves <- letra + al_reves
  FinPara
  Retornar t = al_reves
FinFuncion
'''

LESSONS.append({"id": "logica-10", "title": "Cadenas de texto",
"theory": T(
"Un texto es como una lista de caracteres: cada letra, número, espacio o signo ocupa una posición, empezando en 0. Por eso se usan las mismas herramientas que con las listas:",
ejemplo('palabra <- "hola"\nEscribir palabra[1]\nEscribir Longitud(palabra)'),
"El `+` une textos: `\"Hola, \" + nombre`. `Mayusculas(t)` y `Minusculas(t)` cambian las letras, y `Contiene(texto, \"a\")` dice si el texto incluye ese trozo:",
ejemplo('nombre <- "luis"\nEscribir "Hola, " + Mayusculas(nombre) + "!"\nEscribir Contiene(nombre, "u")'),
"Con `Para cada` se recorre letra por letra. Este algoritmo invierte un texto: cada letra nueva se pone delante de las anteriores.",
ejemplo(INVERTIR),
"Un palíndromo es un texto que se lee igual al derecho y al revés (como `reconocer`). Para comprobarlo basta invertirlo y comparar con `=`.",
),
"exercises": [
 mc("¿Qué muestra este algoritmo? Recuerda que las posiciones empiezan en 0.", ["o\n4", "h\n4", "o\n3", "l\n4"], 0,
    code='palabra <- "hola"\nEscribir palabra[1]\nEscribir Longitud(palabra)', out="o\n4", same=True),
 mc("¿Qué muestra este algoritmo?", ["Hola, LUIS!", "Hola, luis!", "HOLA, LUIS!"], 0,
    code='nombre <- "luis"\nEscribir "Hola, " + Mayusculas(nombre) + "!"', out="Hola, LUIS!", same=True),
 fill("Completa el algoritmo que cuenta las vocales de una frase.",
    'frase <- "casa"\ncont <- 0\nPara cada letra En frase Hacer\n  Si ___("aeiou", letra) Entonces\n    cont <- cont + 1\n  ___\nFinPara\nEscribir cont',
    ["Contiene", "FinSi", "Longitud", "Agregar"], ["Contiene", "FinSi"], out="2"),
 order("Ordena las líneas para invertir el texto sol y mostrar los.",
    ['al_reves <- ""', 'Para cada letra En "sol" Hacer', "  al_reves <- letra + al_reves", "FinPara", "Escribir al_reves"],
    out="los"),
 mc("¿Qué muestra este algoritmo? (¿son palíndromos?)", ["Verdadero\nFalso", "Falso\nVerdadero", "Verdadero\nVerdadero"], 0,
    code=PALINDROMO + '\nEscribir es_palindromo("reconocer")\nEscribir es_palindromo("casa")', out="Verdadero\nFalso", same=True),
]})

# ---------------------------------------------------------------- 11
FRECUENCIA = '''conteo <- {}
Para cada letra En "banana" Hacer
  Si Contiene(conteo, letra) Entonces
    conteo[letra] <- conteo[letra] + 1
  Sino
    conteo[letra] <- 1
  FinSi
FinPara
Escribir conteo'''
REPETIDOS = '''Funcion repetidos(lista)
  vistos <- Conjunto([])
  cont <- 0
  Para cada x En lista Hacer
    Si Contiene(vistos, x) Entonces
      cont <- cont + 1
    Sino
      Agregar vistos, x
    FinSi
  FinPara
  Retornar cont
FinFuncion
'''

LESSONS.append({"id": "logica-11", "title": "Diccionarios y conjuntos",
"theory": T(
"Un diccionario guarda parejas de clave y valor. Para buscar un dato no usas su posición sino su clave, como en una agenda o un diccionario de palabras:",
ejemplo('edades <- {"Ana": 20, "Luis": 17}\nEscribir edades["Ana"]\nedades["Eva"] <- 30\nEscribir edades'),
"`edades[\"Eva\"] <- 30` agrega la clave si no existe, o cambia su valor si ya existe. `Contiene(edades, \"Luis\")` dice si la clave está, y `Borrar edades, \"Luis\"` quita la pareja. Con `Para cada nombre En edades` se recorren las claves.",
"Un uso muy común es contar cuántas veces aparece cada cosa:",
ejemplo(FRECUENCIA),
"Un conjunto guarda datos sin repetir y sin posición. Sirve para saber rápido si algo ya está o para quitar repetidos:",
ejemplo('letras <- Conjunto(["a", "b", "a", "c", "b"])\nEscribir letras\nAgregar letras, "d"\nEscribir Contiene(letras, "d")'),
"Elige la estructura según lo que necesites: lista si importa el orden, diccionario si buscas por clave, conjunto si no quieres repetidos.",
),
"exercises": [
 mc("¿Qué muestra este algoritmo?", ["9", "8", "7"], 0,
    code='precios <- {"pan": 3, "leche": 5}\nprecios["pan"] <- 4\nEscribir precios["pan"] + precios["leche"]', out="9", same=True),
 mc("¿Qué muestra este algoritmo? Un conjunto no guarda repetidos.", ["{4, 7}", "{4, 4, 7, 4, 7}", "{4, 4, 7}"], 0,
    code="Escribir Conjunto([4, 4, 7, 4, 7])", out="{4, 7}", same=True),
 fill("Completa el algoritmo que cuenta cuántas veces aparece cada palabra.",
    'veces <- {}\nPara cada p En ["si", "no", "si"] Hacer\n  Si ___(veces, p) Entonces\n    veces[p] <- veces[p] + 1\n  Sino\n    veces[p] <- ___\n  FinSi\nFinPara\nEscribir veces',
    ["Contiene", "1", "0", "Agregar"], ["Contiene", "1"], out='{"si": 2, "no": 1}'),
 order("Ordena las líneas para que se muestre 10.",
    ['puntos <- {"Ana": 0}', 'puntos["Ana"] <- puntos["Ana"] + 5', 'puntos["Ana"] <- puntos["Ana"] * 2', 'Escribir puntos["Ana"]'],
    out="10"),
 mc("¿Qué muestra este algoritmo? (cuenta los datos que ya habían aparecido)", ["3", "2", "6"], 0,
    code=REPETIDOS + "\nEscribir repetidos([3, 5, 3, 8, 5, 3])", out="3", same=True),
]})

# ---------------------------------------------------------------- 12
PILA = '''pila <- []
Agregar pila, "A"
Agregar pila, "B"
Agregar pila, "C"
Escribir Sacar(pila)
Escribir pila'''
COLA = '''cola <- ["Ana", "Luis", "Eva"]
Escribir SacarPrimero(cola)
Escribir cola'''
BALANCEADO = '''Funcion balanceado(texto)
  pila <- []
  Para cada c En texto Hacer
    Si c = "(" Entonces
      Agregar pila, c
    Sino
      Si c = ")" Entonces
        Si Longitud(pila) = 0 Entonces
          Retornar Falso
        FinSi
        Sacar(pila)
      FinSi
    FinSi
  FinPara
  Retornar Longitud(pila) = 0
FinFuncion
'''

LESSONS.append({"id": "logica-12", "title": "Pilas y colas",
"theory": T(
"Una pila y una cola son listas con una regla de entrada y salida.",
"En una pila el último que entra es el primero que sale, como una pila de platos: pones uno encima y quitas el de arriba. Con `Agregar` se apila y con `Sacar` se quita el último y se obtiene su valor:",
ejemplo(PILA),
"En una cola el primero que entra es el primero que sale, como la fila de una caja de supermercado. Se agrega al final con `Agregar` y se atiende al primero con `SacarPrimero`:",
ejemplo(COLA),
"Las pilas sirven para deshacer acciones (Ctrl+Z), para el botón «atrás» de un navegador o para comprobar paréntesis. Las colas sirven para turnos, impresiones pendientes y mensajes en espera.",
"Con un ciclo `Mientras Longitud(pila) > 0` se vacía una pila, y lo mismo con una cola.",
),
"exercises": [
 mc("¿Qué muestra este algoritmo? Recuerda que una pila saca primero el último que entró.", ["[1]", "[3]", "[1, 2]"], 0,
    code="pila <- []\nAgregar pila, 1\nAgregar pila, 2\nAgregar pila, 3\nSacar(pila)\nSacar(pila)\nEscribir pila", out="[1]", same=True),
 mc("¿Qué muestra este algoritmo? Una cola atiende primero al primero que llegó.",
    ['["b", "c", "a"]', '["a", "b", "c"]', '["c", "b", "a"]'], 0,
    code='cola <- ["a", "b", "c"]\nx <- SacarPrimero(cola)\nAgregar cola, x\nEscribir cola', out='["b", "c", "a"]', same=True),
 fill("Completa el algoritmo que invierte un texto usando una pila.",
    'pila <- []\nPara cada letra En "abc" Hacer\n  ___ pila, letra\nFinPara\nresultado <- ""\nMientras Longitud(pila) > 0 Hacer\n  resultado <- resultado + ___(pila)\nFinMientras\nEscribir resultado',
    ["Agregar", "Sacar", "SacarPrimero", "Borrar"], ["Agregar", "Sacar"], out="cba"),
 order("Ordena las líneas: atiende a los clientes de la cola, uno por uno, y al final avisa.",
    ['cola <- ["Ana", "Luis", "Eva"]', "Mientras Longitud(cola) > 0 Hacer", '  Escribir "Atiendo a ", SacarPrimero(cola)',
     "FinMientras", 'Escribir "Fin"'], out="Atiendo a Ana\nAtiendo a Luis\nAtiendo a Eva\nFin"),
 mc("¿Qué muestra este algoritmo? (¿están bien cerrados los paréntesis?)", ["Verdadero\nFalso", "Verdadero\nVerdadero", "Falso\nFalso"], 0,
    code=BALANCEADO + '\nEscribir balanceado("(a(b))")\nEscribir balanceado("(a))(")', out="Verdadero\nFalso", same=True),
]})

# ---------------------------------------------------------------- 13
L13_ARMAR = '''c <- Nodo(30)
b <- Nodo(20)
b.siguiente <- c
a <- Nodo(10)
a.siguiente <- b'''
L13_RECORRER = L13_ARMAR + '''
actual <- a
Mientras actual <> Nulo Hacer
  Escribir actual.valor
  actual <- actual.siguiente
FinMientras'''
SUMAR = '''Funcion sumar(inicio)
  total <- 0
  actual <- inicio
  Mientras actual <> Nulo Hacer
    total <- total + actual.valor
    actual <- actual.siguiente
  FinMientras
  Retornar total
FinFuncion
'''

LESSONS.append({"id": "logica-13", "title": "Listas enlazadas",
"theory": T(
"Una lista enlazada es una cadena de nodos. Cada nodo guarda un valor y una flecha al nodo siguiente. El último nodo no apunta a ninguno: su `siguiente` es `Nulo`.",
"Con `Nodo(10)` se crea un nodo; `.valor` es el dato y `.siguiente` el enlace. Esta cadena es 10 → 20 → 30:",
"```\n" + L13_ARMAR + "\n```",
"La variable `a` es la cabeza: desde ella se llega a todos los demás. Para recorrerla hace falta un ciclo que avance de nodo en nodo hasta encontrar `Nulo`:",
ejemplo(L13_RECORRER),
"A diferencia de una lista normal, no hay posiciones: para llegar al tercer nodo hay que pasar por el primero y el segundo. A cambio, insertar al principio es muy barato, porque no se mueve ningún otro dato:",
ejemplo(L13_ARMAR + '\nnuevo <- Nodo(5)\nnuevo.siguiente <- a\na <- nuevo\nEscribir a.valor\nEscribir a.siguiente.valor'),
"Se crea el nodo, se enlaza con la cabeza vieja y la cabeza pasa a ser el nodo nuevo.",
),
"exercises": [
 mc("¿Qué muestra este algoritmo?", ["20\n30", "10\n20", "30\n20"], 0,
    code=L13_ARMAR + "\nEscribir a.siguiente.valor\nEscribir a.siguiente.siguiente.valor", out="20\n30", same=True),
 mc("¿Qué valor tiene `siguiente` en el último nodo de una lista enlazada?",
    ["Nulo", "Verdadero", "El valor del primer nodo"], 0,
    code=L13_ARMAR + "\nEscribir c.siguiente", out="Nulo"),
 fill("Completa el algoritmo que cuenta cuántos nodos tiene la lista.",
    "primero <- Nodo(7)\nprimero.siguiente <- Nodo(8)\nactual <- primero\ncont <- 0\nMientras actual ___ Nulo Hacer\n  cont <- cont + 1\n  actual <- actual.___\nFinMientras\nEscribir cont",
    ["<>", "=", "siguiente", "valor"], ["<>", "siguiente"], out="2"),
 order("Ordena las líneas: pon un nodo nuevo al principio de la lista y muestra los dos primeros valores (1 y 2).",
    ["a <- Nodo(2)", "nuevo <- Nodo(a.valor - 1)", "nuevo.siguiente <- a", "a <- nuevo", "Escribir a.valor",
     "Escribir a.siguiente.valor"], out="1\n2"),
 mc("¿Qué muestra este algoritmo? (suma los valores de todos los nodos)", ["10", "8", "5"], 0,
    code=SUMAR + "\nc <- Nodo(5)\nb <- Nodo(3)\nb.siguiente <- c\na <- Nodo(2)\na.siguiente <- b\nEscribir sumar(a)", out="10", same=True),
]})

# ---------------------------------------------------------------- 14
ARBOL = '''raiz <- Nodo(8)
raiz.izquierdo <- Nodo(3)
raiz.derecho <- Nodo(10)
raiz.izquierdo.izquierdo <- Nodo(1)
raiz.izquierdo.derecho <- Nodo(6)
raiz.derecho.derecho <- Nodo(14)'''
BUSCAR_ARBOL = '''Funcion buscar(raiz, x)
  actual <- raiz
  Mientras actual <> Nulo Hacer
    Si x = actual.valor Entonces
      Retornar Verdadero
    FinSi
    Si x < actual.valor Entonces
      actual <- actual.izquierdo
    Sino
      actual <- actual.derecho
    FinSi
  FinMientras
  Retornar Falso
FinFuncion
'''
DIBUJO = '''      8
     / \\
    3   10
   / \\    \\
  1   6    14'''

LESSONS.append({"id": "logica-14", "title": "Árboles",
"theory": T(
"Un árbol es una estructura de nodos conectados hacia abajo, como un árbol genealógico. El primer nodo es la raíz, los nodos que cuelgan de otro son sus hijos, y los que no tienen hijos son las hojas.",
"En un árbol binario cada nodo tiene como máximo dos hijos: `izquierdo` y `derecho` (o `Nulo` si no hay). Es la idea de la lista enlazada de la lección 13, pero con dos enlaces. Este es el árbol:",
"```\n" + DIBUJO + "\n```",
"Y así se arma:",
"```\n" + ARBOL + "\n```",
"Para llegar a un nodo se baja desde la raíz: `raiz.izquierdo.derecho.valor` es 6.",
"En un árbol binario de búsqueda los valores menores van a la izquierda y los mayores a la derecha. Así, buscar un número es como jugar a adivinar: en cada nodo se descarta una rama entera.",
ejemplo(BUSCAR_ARBOL + "\n" + ARBOL + '\nEscribir buscar(raiz, 6)\nEscribir buscar(raiz, 7)'),
"Recorrer todo el árbol se hace mejor con recursión, que veremos en la lección 18.",
),
"exercises": [
 mc("¿Qué muestra este algoritmo? Usa el árbol de la teoría.", ["6", "3", "10"], 0,
    code=ARBOL + "\nEscribir raiz.izquierdo.derecho.valor", out="6", same=True),
 (lambda: (run(ARBOL + "\nEscribir (raiz.izquierdo.derecho.izquierdo = Nulo) Y (raiz.izquierdo.derecho.derecho = Nulo)") == "Verdadero" and
           run(ARBOL + "\nEscribir (raiz.izquierdo.izquierdo = Nulo) Y (raiz.izquierdo.derecho = Nulo)") == "Falso") and
  mc("En este árbol, ¿cuál de estos nodos es una hoja (no tiene hijos)?", ["6", "3", "10"], 0, code=ARBOL))(),
 fill("Completa la búsqueda del 6: baja por el árbol comparando con cada nodo.",
    ARBOL + "\nactual <- raiz\nMientras actual <> Nulo Y actual.valor <> 6 Hacer\n  Si 6 < actual.valor Entonces\n    actual <- actual.___\n  Sino\n    actual <- actual.___\n  FinSi\nFinMientras\nEscribir actual.valor",
    ["izquierdo", "derecho", "valor", "siguiente"], ["izquierdo", "derecho"], out="6"),
 order("Con el árbol de la teoría, ordena las líneas para mostrar el camino 8, 3 y 6.",
    ["actual <- raiz", "Escribir actual.valor", "actual <- actual.izquierdo", "Escribir actual.valor",
     "actual <- actual.derecho", "Escribir actual.valor"], out="8\n3\n6", prefix=ARBOL),
 mc("¿Qué muestra este algoritmo? (busca dos números en el árbol)", ["Verdadero\nFalso", "Verdadero\nVerdadero", "Falso\nFalso"], 0,
    code=BUSCAR_ARBOL + "\n" + ARBOL + "\nEscribir buscar(raiz, 6)\nEscribir buscar(raiz, 7)", out="Verdadero\nFalso", same=True),
]})

# ---------------------------------------------------------------- 15
AMIGOS = '''amigos <- {"Ana": ["Luis", "Eva"], "Luis": ["Ana"], "Eva": ["Ana", "Rosa"], "Rosa": ["Eva"]}'''
ALCANZABLES = '''Funcion alcanzables(grafo, inicio)
  visitados <- [inicio]
  cola <- [inicio]
  Mientras Longitud(cola) > 0 Hacer
    actual <- SacarPrimero(cola)
    Para cada vecino En grafo[actual] Hacer
      Si NO Contiene(visitados, vecino) Entonces
        Agregar visitados, vecino
        Agregar cola, vecino
      FinSi
    FinPara
  FinMientras
  Retornar visitados
FinFuncion
'''

LESSONS.append({"id": "logica-15", "title": "Grafos (introducción)",
"theory": T(
"Un grafo es un conjunto de nodos conectados por líneas. Representa redes: personas que son amigas, ciudades unidas por carreteras, páginas web con enlaces. A diferencia de un árbol, los nodos pueden conectarse de cualquier forma, incluso formar círculos.",
"Una forma sencilla de guardarlo es con un diccionario (lección 11): cada clave es un nodo y su valor es la lista de sus vecinos, los nodos con los que se conecta.",
"```\n" + AMIGOS + "\n```",
ejemplo(AMIGOS + '\nEscribir amigos["Eva"]\nEscribir Longitud(amigos["Ana"])'),
"Una pregunta típica es: ¿a qué nodos se puede llegar desde uno dado? Se resuelve con una cola (lección 12): se visita un nodo, se ponen sus vecinos en la cola y se sigue con el primero de la cola, sin repetir los ya visitados:",
ejemplo(ALCANZABLES + "\n" + AMIGOS + '\nEscribir alcanzables(amigos, "Ana")'),
"Este recorrido primero visita a los vecinos cercanos y luego a los lejanos, por eso se llama recorrido en anchura.",
),
"exercises": [
 mc("¿Qué muestra este algoritmo?", ['["Ana", "Rosa"]', '["Luis", "Eva"]', '["Eva"]'], 0,
    code=AMIGOS + '\nEscribir amigos["Eva"]', out='["Ana", "Rosa"]', same=True),
 mc("¿Con cuántos nodos está conectada Ana? (la longitud de su lista de vecinos)", ["2", "4", "1"], 0,
    code=AMIGOS + '\nEscribir Longitud(amigos["Ana"])', out="2", same=True),
 fill("Completa el algoritmo que dice si Ana y Rosa están conectadas directamente.",
    AMIGOS + '\nSi ___(amigos["Ana"], "Rosa") Entonces\n  Escribir "conectados"\nSino\n  Escribir ___\nFinSi',
    ["Contiene", '"no conectados"', '"conectados"', "Longitud"], ["Contiene", '"no conectados"'], out="no conectados"),
 order("Ordena las líneas para mostrar los vecinos de A (B y C), uno por línea.",
    ['grafo <- {"A": ["B", "C"], "B": [], "C": []}', 'Para cada v En grafo["A"] Hacer', "  Escribir v", "FinPara"], out="B\nC"),
 mc("¿Qué muestra este algoritmo? (D no está conectado con los demás)", ['["A", "B", "C"]', '["A", "B", "C", "D"]', '["A", "B"]'], 0,
    code=ALCANZABLES + '\nred <- {"A": ["B"], "B": ["A", "C"], "C": ["B"], "D": []}\nEscribir alcanzables(red, "A")',
    out='["A", "B", "C"]', same=True),
]})

guardar(LESSONS, 9)
