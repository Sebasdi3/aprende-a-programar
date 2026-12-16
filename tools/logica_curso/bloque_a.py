"""Lógica, lecciones 6 a 8 (Bloque A: pensar como programador).
Uso: python3 bloque_a.py ../../assets/content/logica
"""
from comun import *

LESSONS = []

# ---------------------------------------------------------------- 6
EJ_MIENTRAS = '''n <- 1
Mientras n <= 3 Hacer
  Escribir n
  n <- n + 1
FinMientras'''
EJ_PARA = '''Para i <- 1 Hasta 3 Hacer
  Escribir i
FinPara'''
EJ_PASO = '''Para i <- 2 Hasta 10 Con Paso 2 Hacer
  Escribir i
FinPara'''
EJ_ACUM = '''suma <- 0
Para i <- 1 Hasta 4 Hacer
  suma <- suma + i
FinPara
Escribir suma'''
EJ_PARES = '''cont <- 0
Para i <- 1 Hasta 6 Hacer
  Si i MOD 2 = 0 Entonces
    cont <- cont + 1
  FinSi
FinPara
Escribir cont'''

LESSONS.append({"id": "logica-06", "title": "Ciclos: mientras y para",
"theory": T(
"A veces hay que repetir pasos: mostrar los números del 1 al 100 no se hace escribiendo cien veces `Escribir`. Para eso están los ciclos, que repiten un bloque de instrucciones.",
"`Mientras` repite mientras la condición sea Verdadera. La condición se revisa antes de cada vuelta:",
ejemplo(EJ_MIENTRAS),
"Dentro del ciclo hay que cambiar algo (aquí `n`) para que algún día la condición sea Falsa. Si no cambia, el ciclo no termina nunca: es un ciclo infinito, y el algoritmo incumple una de las tres cualidades de la lección 1 (terminar).",
"`Para` se usa cuando sabes cuántas vueltas dar. La variable cuenta sola, de uno en uno, desde el primer valor hasta el último (el último también se hace):",
ejemplo(EJ_PARA),
"Con `Con Paso` cambias de cuánto en cuánto sube la variable:",
ejemplo(EJ_PASO),
"Un acumulador es una variable que va juntando un resultado vuelta a vuelta. Empieza en 0 antes del ciclo:",
ejemplo(EJ_ACUM),
"Dentro de un ciclo puedes usar condicionales y operadores, como `Si i MOD 2 = 0 Entonces` para actuar solo con los números pares.",
),
"exercises": [
 mc("¿Qué muestra este algoritmo?", ["1\n2\n3", "1\n2\n3\n4", "0\n1\n2"], 0,
    code=EJ_MIENTRAS, out="1\n2\n3", same=True),
 (lambda c: (falla(c, RuntimeError), mc("¿Qué pasa con este algoritmo?",
    ["Muestra 1, 2 y 3", "Muestra 1 sin parar, porque n nunca cambia", "No muestra nada"], 1, code=c))[1])(
    "n <- 1\nMientras n <= 3 Hacer\n  Escribir n\nFinMientras"),
 fill("Completa el ciclo que suma los números del 1 al 4.",
    "suma <- 0\n___ i <- 1 ___ 4 Hacer\n  suma <- suma + i\n___\nEscribir suma",
    ["Para", "Hasta", "FinPara", "Mientras", "FinMientras"], ["Para", "Hasta", "FinPara"], out="10"),
 order("Ordena las líneas para una cuenta regresiva: 3, 2, 1 y luego ¡Despegue!",
    ["n <- 3", "Mientras n > 0 Hacer", "  Escribir n", "  n <- n - 1", "FinMientras", 'Escribir "¡Despegue!"'],
    out="3\n2\n1\n¡Despegue!"),
 mc("¿Qué muestra este algoritmo? (cuenta algo con un ciclo y un condicional)", ["3", "6", "2"], 0,
    code=EJ_PARES, out="3", same=True),
]})

# ---------------------------------------------------------------- 7
SEG = '''suma <- 0
n <- 1
Mientras n <= 4 Hacer
  suma <- suma + n
  n <- n + 1
FinMientras
Escribir suma'''
FILAS_SEG = trace_rows(SEG, ["n", "suma"])
assert [r[1] for r in FILAS_SEG] == [0, 1, 3, 6, 10] and run(SEG) == "10"

TABLA_X = trace_rows("x <- 20\nv <- 0\nMientras x > 5 Hacer\n  x <- x - 4\n  v <- v + 1\nFinMientras", ["x"])
assert [r[0] for r in TABLA_X] == [20, 16, 12, 8, 4]

SEG3 = '''suma <- 0
n <- 1
Mientras n <= 3 Hacer
  suma <- suma + n
  n <- n + 1
FinMientras'''
F3 = trace_rows(SEG3, ["n", "suma"])
assert [r[1] for r in F3] == [0, 1, 3, 6] and [r[0] for r in F3] == [1, 2, 3, 4]
TPL3 = SEG3 + "\n\n" + tabla(["n", "suma"], F3, huecos={(1, 1), (2, 1), (3, 1)})
ANS3 = [V(F3[i][1]) for i in (1, 2, 3)]

LESSONS.append({"id": "logica-07", "title": "Seguir un programa con tablas de seguimiento",
"theory": T(
"Para entender qué hace un algoritmo con ciclos puedes seguirlo a mano con una tabla de seguimiento: una columna por cada variable y una fila por cada vuelta. Así ves cómo cambian los valores, igual que lo haría la computadora.",
"Este es el algoritmo:",
"```\n" + SEG + "\n```",
"Y esta es su tabla (los valores al terminar cada vuelta):",
"```\n" + tabla(["n", "suma"], FILAS_SEG) + "\n```",
"Cómo se hace: 1) escribe una columna por variable. 2) Anota los valores iniciales en la primera fila. 3) En cada vuelta revisa la condición; si es Verdadera, ejecuta las líneas en orden y anota los valores nuevos en otra fila. 4) Cuando la condición es Falsa el ciclo termina y se sigue con lo que viene después (aquí `Escribir suma`, que muestra 10).",
"La tabla también sirve para encontrar errores. Si el resultado no es el que esperabas, mira en qué fila empezó a salir mal: te dice qué línea revisar. Un error muy común es dar una vuelta de más o de menos, por ejemplo escribir `n < 4` en lugar de `n <= 4`.",
),
"exercises": [
 mc("Sigue el algoritmo con una tabla de seguimiento. ¿Qué muestra?", ["8", "16", "32"], 1,
    code="a <- 1\nb <- 1\nMientras b < 5 Hacer\n  a <- a * 2\n  b <- b + 1\nFinMientras\nEscribir a", out="16"),
 mc("Esta tabla muestra los valores de x al terminar cada vuelta de un ciclo. ¿Cuánto valía x al empezar la vuelta 3?",
    ["12", "8", "16"], 0, code=tabla(["x"], TABLA_X)),
 fill("Completa la tabla de seguimiento de este algoritmo.", TPL3,
    ["1", "3", "6", "2", "4", "10"], ANS3),
 order("Ordena las líneas para mostrar los pares hasta 6: 2, 4 y 6.",
    ["n <- 2", "Mientras n <= 6 Hacer", "  Escribir n", "  n <- n + 2", "FinMientras"], out="2\n4\n6"),
 mc("Este algoritmo debía sumar 1 + 2 + 3, pero tiene un error. Sigue su tabla: ¿qué muestra de verdad?", ["6", "3", "1"], 1,
    code="suma <- 0\nn <- 1\nMientras n < 3 Hacer\n  suma <- suma + n\n  n <- n + 1\nFinMientras\nEscribir suma", out="3"),
]})

# ---------------------------------------------------------------- 8
EJ_DOBLE = '''Funcion doble(n)
  Retornar n * 2
FinFuncion

Escribir doble(4)'''
ES_PAR = '''Funcion es_par(n)
  Retornar n MOD 2 = 0
FinFuncion
'''
EJ_PARES_FN = ES_PAR + '''
Para i <- 1 Hasta 4 Hacer
  Si es_par(i) Entonces
    Escribir i, " es par"
  FinSi
FinPara'''

LESSONS.append({"id": "logica-08", "title": "Funciones: dividir un problema en partes",
"theory": T(
"Una función es un bloque de pasos con nombre. La defines una vez y la usas cuantas veces quieras. Se empieza con `Funcion`, se termina con `FinFuncion`, y entre paréntesis van los datos que recibe, llamados parámetros:",
ejemplo(EJ_DOBLE),
"`Retornar` entrega un valor al lugar desde donde se llamó la función y termina la función. Las variables creadas dentro de una función solo existen dentro de ella.",
"Las funciones sirven para dividir un problema grande en partes pequeñas, cada una con un nombre que dice qué hace. Aquí `es_par` usa el operador `MOD` de la lección 4, y el ciclo y el condicional de las lecciones 5 y 6 la aprovechan:",
ejemplo(EJ_PARES_FN),
"Una buena función hace una sola cosa y su nombre la describe. Primero se define la función y después se usa.",
),
"exercises": [
 mc("¿Qué muestra este algoritmo?", ["13", "25", "5"], 0,
    code="Funcion cuadrado(n)\n  Retornar n * n\nFinFuncion\n\nEscribir cuadrado(3) + cuadrado(2)", out="13", same=True),
 mc("¿Qué hace `Retornar` dentro de una función?",
    ["Entrega un valor al lugar donde se llamó la función", "Muestra el valor en pantalla", "Repite la función desde el principio"], 0),
 fill("Completa la función que calcula el promedio de dos números.",
    "___ promedio(a, b)\n  ___ (a + b) / 2\n___\n\nEscribir promedio(4, 8)",
    ["Funcion", "Retornar", "FinFuncion", "Escribir", "FinSi"], ["Funcion", "Retornar", "FinFuncion"], out="6"),
 order("Ordena las líneas: define la función triple y muestra el triple de 5.",
    ["Funcion triple(n)", "  Retornar n * 3", "FinFuncion", "x <- triple(5)", "Escribir x"], out="15"),
 mc("¿Qué muestra este algoritmo? (suma solo los pares)", ["6", "15", "9"], 0,
    code=ES_PAR + "\ntotal <- 0\nPara i <- 1 Hasta 5 Hacer\n  Si es_par(i) Entonces\n    total <- total + i\n  FinSi\nFinPara\nEscribir total", out="6", same=True),
]})

guardar(LESSONS, 6)
