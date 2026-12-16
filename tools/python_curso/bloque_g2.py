import cv2, numpy, torch  # noqa: F401
from PIL import Image  # noqa: F401
from comun import *

leccion(59, "Preparar los datos de entrenamiento", r'''
Un modelo aprende de ejemplos: imágenes con su texto correcto. Para un OCR puedes fabricarlos.

Los datos sintéticos se dibujan con el texto que tú eliges, así la etiqueta ya es conocida:

```
import random
from PIL import Image, ImageDraw, ImageFont

def muestra(texto):
    img = Image.new("L", (200, 48), 255)
    d = ImageDraw.Draw(img)
    fuente = ImageFont.load_default(size=28)
    d.text((8, 8), texto, font=fuente, fill=0)
    return img.rotate(random.uniform(-3, 3), fillcolor=255)

muestra("V-1234").save("v1234.png")
```

Varía tipografías, tamaños, ruido, desenfoque y rotación para parecerte a las fotos reales.

También se recortan campos de documentos reales. Son datos personales: se quedan en tu equipo, fuera de Git e internet.
''', [
 C("¿Cuál es la ventaja de los datos sintéticos?", "La etiqueta correcta se conoce de antemano", "Son siempre iguales a las fotos reales", "No hay que entrenar"),
 F("Dibuja una imagen de texto rotada.", 'from PIL import Image, ImageDraw\nimg = Image.[[new]]("L", (60, 20), 255)\nd = ImageDraw.[[Draw]](img)\nd.[[text]]((2, 2), "A1", fill=0)\nprint(img.rotate(3, fillcolor=255).[[size]])', ["open", "write", "shape"], "(60, 20)"),
 P("¿Qué se imprime?", 'import random\nrandom.seed(1)\na = random.randint(0, 9)\nrandom.seed(1)\nb = random.randint(0, 9)\nprint(a == b)', "True", "False", "None"),
 W("Genera etiquetas: lee un prefijo y 3 números, y muestra cada etiqueta con 4 cifras, como V-0007.",
   'p = input()\nfor i in range(3):\n    print(f"{p}-{int(input()):04d}")', [(["V", "7", "25", "1234"], "V-0007\nV-0025\nV-1234"), (["J", "1", "2", "3"], "J-0001\nJ-0002\nJ-0003")], "f\"{n:04d}\" rellena con ceros."),
 W("Reto: añade ruido controlado. Lee una fila de píxeles y los índices a invertir (255 - valor) y muestra la fila.",
   'f = [int(x) for x in input().split()]\nfor i in input().split():\n    f[int(i)] = 255 - f[int(i)]\nprint(*f)', [(["0 0 255", "0 2"], "255 0 0"), (["10 20", "1"], "10 235")], "Modifica la lista en esas posiciones."),
], "Generar datos sintéticos con texto, ruido y rotación.", "PIL, `random` y preprocesamiento.")

leccion(60, "Etiquetar tus recortes", r'''
Etiquetar es escribir qué dice cada recorte. Una herramienta pequeña lo hace más rápido.

```
import csv
from pathlib import Path

hechos = set()
if Path("etiquetas.csv").exists():
    with open("etiquetas.csv", encoding="utf-8", newline="") as f:
        hechos = {fila[0] for fila in csv.reader(f)}

with open("etiquetas.csv", "a", encoding="utf-8", newline="") as f:
    escritor = csv.writer(f)
    for ruta in sorted(Path("recortes").glob("*.png")):
        if ruta.name in hechos:
            continue
        texto = input(f"{ruta.name}: ")
        escritor.writerow([ruta.name, texto])
```

Guarda al momento (modo `"a"`), salta los ya hechos para poder reanudar y muestra la imagen mientras escribes.

Define reglas (¿se respetan mayúsculas y puntos?) y revisa una muestra: una etiqueta mala enseña mal al modelo.
''', [
 C("¿Por qué se abre el CSV en modo \"a\"?", "Para agregar sin borrar lo ya etiquetado", "Para leerlo más rápido", "Para ordenar las filas"),
 F("Salta los archivos ya etiquetados.", 'hechos = {"a.png"}\nfor n in ["a.png", "b.png"]:\n    [[if]] n [[in]] hechos:\n        [[continue]]\n    print(n)', ["break", "not", "pass"], "b.png"),
 O("Ordena para escribir una etiqueta y leerla.", 'import csv\nwith open("e.csv", "w", newline="") as f:\n    csv.writer(f).writerow(["a.png", "V-1"])\nwith open("e.csv", newline="") as f:\n    print(next(csv.reader(f)))', "['a.png', 'V-1']"),
 W("Lee 3 pares (nombre y texto). Si el texto está vacío, no lo guardes. Muestra cuántas etiquetas quedaron.",
   'etiquetas = {}\nfor i in range(3):\n    n = input()\n    t = input().strip()\n    if t:\n        etiquetas[n] = t\nprint(len(etiquetas))', [(["a", "V1", "b", "", "c", "J2"], "2"), (["a", "x", "b", "y", "c", "z"], "3")], "Un diccionario nombre: texto."),
 W("Reto: lee etiquetas como \"a.png,V-1\" hasta fin, guárdalas en etiquetas.csv y muestra las que tienen texto repetido (el texto, una vez).",
   'import csv\nwith open("etiquetas.csv", "w", newline="") as f:\n    w = csv.writer(f)\n    while True:\n        t = input()\n        if t == "fin":\n            break\n        w.writerow(t.split(","))\nveces = {}\nwith open("etiquetas.csv", newline="") as f:\n    for nombre, texto in csv.reader(f):\n        veces[texto] = veces.get(texto, 0) + 1\nfor texto, n in veces.items():\n    if n > 1:\n        print(texto)', [(["a,V1", "b,V2", "c,V1", "fin"], "V1"), (["a,x", "b,x", "c,y", "d,y", "fin"], "x\ny")], "Cuenta cada texto con get."),
], "Herramienta de etiquetado reanudable en CSV.", "CSV, rutas y datos de entrenamiento (lección 59).")

leccion(61, "Red neuronal para caracteres", r'''
Ahora una red aprende a reconocer caracteres sueltos. La imagen de 28 por 28 se aplana en 784 números y la salida tiene una puntuación por cada clase.

```
import torch
from torch import nn

modelo = nn.Sequential(
    nn.Flatten(),
    nn.Linear(28 * 28, 128),
    nn.ReLU(),
    nn.Linear(128, 10),
)

lote = torch.zeros(5, 1, 28, 28)
salida = modelo(lote)
print(salida.shape)
print(salida.argmax(dim=1).shape)
```

Salida:

```
torch.Size([5, 10])
torch.Size([5])
```

La clase elegida es la de mayor puntuación (`argmax`). Empieza con dígitos (10 clases) y luego añade letras, ñ y vocales acentuadas. Las redes convolucionales (`nn.Conv2d`) suelen funcionar mejor porque miran zonas vecinas.
''', [
 P("¿Qué se imprime?", 'p = [0.1, 2.5, 0.3]\nprint(p.index(max(p)))', "1", "2.5", "0"),
 F("Completa la red.", 'import torch\nfrom torch import nn\nm = nn.[[Sequential]](nn.[[Flatten]](), nn.[[Linear]](4, 3))\nprint(m(torch.zeros(2, 2, 2)).[[shape]])', ["Dense", "Squash", "size_of"], "torch.Size([2, 3])"),
 C("¿Cuántas entradas tiene una imagen de 28 x 28 aplanada?", "784", "56", "28"),
 W("Lee las puntuaciones de 3 clases y los nombres de las clases, y muestra la ganadora.",
   'p = [float(x) for x in input().split()]\nc = input().split()\nprint(c[p.index(max(p))])', [(["0.1 3 2", "a b c"], "b"), (["9 1 1", "0 1 2"], "0")], "index(max(p)) da la posición."),
 W("Reto: calcula la exactitud. Lee predicciones y etiquetas y muestra el porcentaje de aciertos con 1 decimal.",
   'p = input().split()\ny = input().split()\nprint(f"{100 * sum(a == b for a, b in zip(p, y)) / len(y):.1f}")', [(["1 2 3 4", "1 2 0 4"], "75.0"), (["a b c", "a b c"], "100.0")], "Aciertos entre total."),
], "Red densa para clasificar caracteres y `argmax`.", "PyTorch (lecciones 44 y 45) y datos etiquetados.")

leccion(62, "Entrenar, evaluar y mejorar", r'''
Divide los datos en tres grupos: entrenamiento (aprende), validación (ajustas decisiones) y prueba (examen final, se usa una vez).

```
import random

datos = list(range(10))
random.seed(0)
random.shuffle(datos)
entreno, valid, prueba = datos[:7], datos[7:8], datos[8:]
print(len(entreno), len(valid), len(prueba))
```

Muestra `7 1 2`.

Sobreajuste: el modelo memoriza el entrenamiento y falla con lo nuevo. Se combate con más datos, aumento de datos (rotar un poco, mover, añadir ruido, cambiar el brillo), `nn.Dropout` y parada temprana.

Al evaluar usa `modelo.eval()` y `torch.no_grad()`; al entrenar, `modelo.train()`. Mira qué letras confunde: 0 y O, 1 y l.
''', [
 P("¿Qué se imprime?", 'd = list(range(10))\nprint(d[:8], len(d[8:]))', "[0, 1, 2, 3, 4, 5, 6, 7] 2", "[1, 2, 3, 4, 5, 6, 7, 8] 2", "[0, 1, 2, 3, 4, 5, 6, 7, 8] 1"),
 F("Evalúa sin calcular gradientes.", 'import torch\nm = torch.nn.Linear(1, 1)\nm.[[eval]]()\nwith torch.[[no_grad]]():\n    y = m(torch.ones(1))\nprint(y.[[requires_grad]], m.training)', ["train", "stop", "grad"], "False False"),
 C("Entrenamiento 99 de acierto y validación 60. ¿Qué indica?", "Sobreajuste", "Falta de memoria", "Un modelo ideal"),
 W("Parada temprana: lee las pérdidas de validación y muestra el número de la mejor época (la primera es 1).",
   'v = [float(x) for x in input().split()]\nprint(v.index(min(v)) + 1)', [(["0.9 0.5 0.4 0.6"], "3"), (["0.2 0.3"], "1")], "index(min(v)) + 1"),
 W("Reto: confusiones. Lee etiquetas reales y predichas; muestra el error más repetido como 0->O y cuántas veces.",
   'r = input().split()\np = input().split()\nc = {}\nfor a, b in zip(r, p):\n    if a != b:\n        k = f"{a}->{b}"\n        c[k] = c.get(k, 0) + 1\nm = max(c, key=c.get)\nprint(m, c[m])', [(["0 0 1 a", "O O l a"], "0->O 2"), (["1 1 5", "l l S"], "1->l 2")], "Cuenta solo los pares distintos."),
], "Conjuntos de datos, sobreajuste, aumento y evaluación.", "Red de caracteres (lección 61) y NumPy/PyTorch.")

leccion(63, "Leer líneas completas: CRNN y CTC", r'''
Separar letra por letra falla cuando se tocan. Mejor leer la línea entera.

Una CRNN combina una parte convolucional que extrae rasgos, una parte recurrente (LSTM) que recorre la línea de izquierda a derecha y una capa que puntúa cada carácter en cada columna.

CTC permite entrenar sin decir dónde está cada letra. Añade un símbolo en blanco, aquí `-`. Para decodificar se quitan las repeticiones seguidas y luego los blancos.

```
def decodificar(secuencia):
    salida = ""
    previo = ""
    for c in secuencia:
        if c != previo and c != "-":
            salida += c
        previo = c
    return salida

print(decodificar("hh-oo-ll-l-a"))
```

Muestra `holla`: el blanco entre las dos `l` permite letras dobles.

En PyTorch la pérdida es `torch.nn.CTCLoss`.
''', [
 P("¿Qué se imprime?", 's = "aa-a--b"\nr = ""\np = ""\nfor c in s:\n    if c != p and c != "-":\n        r += c\n    p = c\nprint(r)', "aab", "ab", "aaab"),
 F("Crea la LSTM y la pérdida.", 'import torch\nl = torch.nn.[[LSTM]](8, 4, batch_first=True)\nperdida = torch.nn.[[CTCLoss]](blank=0)\nsal, _ = l(torch.zeros(1, 5, 8))\nprint(sal.[[shape]])', ["GRUx", "MSELoss", "len"], "torch.Size([1, 5, 4])"),
 C("¿Para qué sirve el símbolo en blanco de CTC?", "Para separar letras repetidas y marcar huecos", "Para escribir espacios del texto", "Para borrar la imagen"),
 W("Escribe el decodificador CTC: lee la secuencia y muestra el texto.",
   'r = ""\np = ""\nfor c in input():\n    if c != p and c != "-":\n        r += c\n    p = c\nprint(r)', [(["ccaa-ss-aa"], "casa"), (["pe-rr-ro"], "perro"), (["--a"], "a")], "Compara cada símbolo con el anterior."),
 W("Reto: elige en cada columna el símbolo de mayor puntaje y decodifica. Lee el vocabulario (ej: -ab) y 3 líneas de puntajes.",
   'v = input()\nr = ""\np = ""\nfor i in range(3):\n    s = [float(x) for x in input().split()]\n    c = v[s.index(max(s))]\n    if c != p and c != "-":\n        r += c\n    p = c\nprint(r)', [(["-ab", "0 9 1", "9 0 0", "0 1 8"], "ab"), (["-ab", "0 9 0", "0 8 1", "0 0 7"], "ab")], "Primero argmax, luego las reglas de CTC."),
], "CRNN, CTC y decodificación.", "Redes (lecciones 61 y 62) y cadenas.")

leccion(64, "Entrenar tu modelo de líneas", r'''
Primero se entrena con muchas líneas sintéticas y después se afina (fine-tuning) con pocos recortes reales.

Todas las imágenes de un lote deben tener el mismo alto; el ancho se rellena con blanco.

```
import torch

torch.save(modelo.state_dict(), "sintetico.pt")

modelo.load_state_dict(torch.load("sintetico.pt"))
for p in modelo.convoluciones.parameters():
    p.requires_grad = False
opt = torch.optim.Adam(
    (p for p in modelo.parameters() if p.requires_grad), lr=1e-4)
```

Congelar las primeras capas y bajar el ritmo evita que se olvide lo aprendido.

Guarda un punto de control cuando mejore el CER de validación. Mide siempre con documentos reales que el modelo no haya visto.
''', [
 C("¿Qué es afinar un modelo?", "Seguir entrenando uno ya entrenado con datos reales", "Borrar sus pesos", "Hacer las imágenes más grandes"),
 F("Congela una capa.", 'import torch\ncapa = torch.nn.Linear(2, 2)\nfor p in capa.[[parameters]]():\n    p.[[requires_grad]] = [[False]]\nprint(sum(p.requires_grad for p in capa.parameters()))', ["True", "values", "grad"], "0"),
 O("Ordena para guardar un tensor y volver a cargarlo.", 'import torch\nx = torch.tensor(2.0)\ntorch.save(x, "x.pt")\ny = torch.load("x.pt")\nprint(y.item())', "2.0"),
 W("Rellena anchos: lee los anchos de un lote y muestra cuánto hay que añadir a cada uno para igualar al mayor.",
   'a = [int(x) for x in input().split()]\nprint(*[max(a) - x for x in a])', [(["100 80 120"], "20 40 0"), (["5 5"], "0 0")], "max(a) - x"),
 W("Reto: lee el CER de cada época. Cada vez que mejore muestra Guardado época n; al final, el mejor CER.",
   'mejor = None\nfor n, c in enumerate(input().split(), 1):\n    c = float(c)\n    if mejor is None or c < mejor:\n        mejor = c\n        print("Guardado época", n)\nprint(mejor)', [(["0.5 0.3 0.4 0.2"], "Guardado época 1\nGuardado época 2\nGuardado época 4\n0.2"), (["0.1 0.2"], "Guardado época 1\n0.1")], "Recuerda el mejor visto."),
], "Preentrenar, afinar, congelar capas y puntos de control.", "CTC (lección 63) y CER (lección 53).")

leccion(65, "Campos de cédula y RIF", r'''
En documentos de formato fijo cada dato está siempre en la misma zona. Primero se endereza el documento y luego se recorta por proporciones.

```
ZONAS = {"numero": (0.60, 0.20, 0.95, 0.30)}

def recortar(img, zona):
    ancho, alto = img.size
    x1, y1, x2, y2 = zona
    return img.crop((int(x1 * ancho), int(y1 * alto),
                     int(x2 * ancho), int(y2 * alto)))
```

Las proporciones del ejemplo son inventadas: mide las tuyas.

Después se valida con expresiones regulares:

```
import re

print(bool(re.fullmatch(r"[VE]-?\d{6,9}", "V-12345678")))
print(bool(re.fullmatch(r"[VEJPG]-?\d{8}-?\d", "J-12345678-9")))
```

Validar el formato detecta errores, pero no prueba que el documento sea auténtico. Trata estos datos solo en tu equipo.
''', [
 P("¿Qué se imprime?", 'import re\nfor t in ["V-12345678", "V-12A45678"]:\n    print(bool(re.fullmatch(r"V-\\d{8}", t)))', "True y luego False", "True y luego True", "False y luego False", salida="True\nFalse"),
 F("Recorta la mitad izquierda de la imagen.", 'from PIL import Image\nimg = Image.new("L", (100, 40))\nw, h = img.[[size]]\nz = img.[[crop]]((0, 0, w [[//]] 2, h))\nprint(z.size)', ["cut", "%", "shape"], "(50, 40)"),
 C("Un número cumple el formato de cédula. ¿Qué garantiza eso?", "Solo que tiene la forma correcta", "Que el documento es auténtico", "Que la persona existe"),
 W("Lee un texto y muestra Válido si es una cédula: V o E, guion opcional y de 6 a 9 dígitos. Si no, Inválido.",
   'import re\nprint("Válido" if re.fullmatch(r"[VE]-?\\d{6,9}", input()) else "Inválido")', [(["V-12345678"], "Válido"), (["E1234567"], "Válido"), (["X-123456"], "Inválido"), (["V-12"], "Inválido")], "re.fullmatch con [VE]-?\\d{6,9}"),
 W("Reto: corrige errores típicos del OCR en el número: tras la letra y el guion, cambia O por 0, I y l por 1, S por 5. Lee y muestra el resultado.",
   't = input()\ncabeza, numero = t[:2], t[2:]\nfor mal, bien in [("O", "0"), ("I", "1"), ("l", "1"), ("S", "5")]:\n    numero = numero.replace(mal, bien)\nprint(cabeza + numero)', [(["V-12O45I7S"], "V-12045175"), (["E-lOS"], "E-105")], "No toques los dos primeros caracteres."),
], "Recortar zonas fijas y validar con expresiones regulares.", "PIL, cadenas y tu modelo de líneas (lección 64).")

leccion(66, "Comparar y elegir el OCR", r'''
Con tu modelo, Tesseract y PaddleOCR, decide con datos. Usa el mismo conjunto de prueba, separado por tipo de documento.

Mide para cada motor: CER, porcentaje de campos exactos, tiempo por página y memoria.

```
import time

inicio = time.perf_counter()
texto = motor(imagen)
segundos = time.perf_counter() - inicio
```

Una elección razonable puede ser mixta:

```
def elegir(tipo):
    if tipo in ("cedula", "rif"):
        return "propio"
    return "tesseract"
```

Un OCR propio suele ganar en formatos fijos; en cartas libres es normal que uno ya hecho lo supere. Deja que tus medidas lo confirmen y manda a revisión humana los casos dudosos.
''', [
 C("Para elegir motor se debe usar…", "El mismo conjunto de prueba no visto", "El conjunto de entrenamiento", "Una sola imagen bonita"),
 F("Mide cuánto tarda una tarea.", 'import [[time]]\nini = time.[[perf_counter]]()\nsum(range(100))\nt = time.perf_counter() [[-]] ini\nprint(t >= 0)', ["=", "clock_ms", "date"], "True"),
 P("¿Qué se imprime?", 'cer = {"propio": 0.02, "tesseract": 0.05, "paddle": 0.03}\nprint(min(cer, key=cer.get))', "propio", "0.02", "tesseract"),
 W("Lee 3 líneas \"motor cer\" y muestra el motor con menor CER.",
   'r = {}\nfor i in range(3):\n    m, c = input().split()\n    r[m] = float(c)\nprint(min(r, key=r.get))', [(["a 0.3", "b 0.1", "c 0.2"], "b"), (["x 0.01", "y 0.5", "z 0.02"], "x")], "min(r, key=r.get)"),
 W("Reto: para cada tipo de documento elige el menor CER. Lee líneas \"tipo motor cer\" hasta fin y muestra tipo: motor.",
   'mejor = {}\nwhile True:\n    t = input()\n    if t == "fin":\n        break\n    tipo, motor, c = t.split()\n    if tipo not in mejor or float(c) < mejor[tipo][1]:\n        mejor[tipo] = (motor, float(c))\nfor tipo, (motor, c) in mejor.items():\n    print(f"{tipo}: {motor}")', [(["cedula propio 0.02", "cedula tess 0.09", "carta propio 0.2", "carta tess 0.04", "fin"], "cedula: propio\ncarta: tess"), (["rif a 0.5", "rif b 0.4", "fin"], "rif: b")], "Guarda por tipo una tupla (motor, cer)."),
], "Criterios para comparar motores y elegir por caso.", "CER, lotes y campos (lecciones 53 a 65).")

leccion(67, "Buscar en el texto guardado", r'''
La búsqueda de palabras encuentra coincidencias exactas. Conviene ignorar mayúsculas y tildes.

```
import unicodedata

def normalizar(t):
    t = unicodedata.normalize("NFD", t.lower())
    return "".join(c for c in t if unicodedata.category(c) != "Mn")

docs = {"a.pdf": "Constancia de inscripción", "b.png": "Recibo de luz"}
q = normalizar("INSCRIPCION")
print([n for n, t in docs.items() if q in normalizar(t)])
```

Muestra `['a.pdf']`.

La búsqueda por similitud usa embeddings: cada fragmento se vuelve un vector y se ordena por similitud coseno con la pregunta. Así "factura de electricidad" puede encontrar "recibo de luz". SQLite ofrece además búsqueda de texto completo (FTS5).
''', [
 P("¿Qué se imprime?", 'docs = {"a": "Recibo LUZ", "b": "Carta"}\nprint([k for k, v in docs.items() if "luz" in v.lower()])', "['a']", "[]", "['b']"),
 F("Quita las tildes.", 'import [[unicodedata]]\nt = unicodedata.[[normalize]]("NFD", "cédula")\nprint("".join(c for c in t if unicodedata.[[category]](c) != "Mn"))', ["string", "strip", "name"], "cedula"),
 C("¿Qué permite la búsqueda con embeddings?", "Encontrar textos con significado parecido", "Encontrar solo coincidencias exactas", "Leer imágenes borrosas"),
 W("Lee 3 textos y una palabra; muestra los números (desde 1) de los que la contienen, o Nada.",
   'textos = [input().lower() for i in range(3)]\nq = input().lower()\nr = [str(n) for n, t in enumerate(textos, 1) if q in t]\nprint(" ".join(r) if r else "Nada")', [(["Carta de Ana", "Recibo", "carta final", "carta"], "1 3"), (["a", "b", "c", "z"], "Nada")], "enumerate y in."),
 W("Reto: ordena por relevancia. Lee la consulta y 3 textos; muestra los textos con alguna palabra en común, del que más comparte al que menos.",
   'q = set(input().lower().split())\ndocs = [input() for i in range(3)]\ndef puntos(t):\n    return len(q & set(t.lower().split()))\nfor t in sorted(docs, key=puntos, reverse=True):\n    if puntos(t):\n        print(t)', [(["recibo de luz", "recibo de agua", "carta", "recibo de luz marzo"], "recibo de luz marzo\nrecibo de agua"), (["ana", "Ana Gil", "x", "y"], "Ana Gil")], "Intersección de conjuntos y sorted con key."),
], "Búsqueda por palabras y por similitud.", "Embeddings (lección 46), conjuntos y SQLite.")

leccion(68, "Preguntar a un LLM sobre tus documentos", r'''
Un LLM no conoce tus archivos. La técnica RAG busca primero los fragmentos relevantes y se los entrega junto a la pregunta.

```
def trocear(texto, tam=50):
    p = texto.split()
    return [" ".join(p[i:i + tam]) for i in range(0, len(p), tam)]

def armar(pregunta, fragmentos):
    contexto = "\n".join(f"[{n}] {t}" for n, t in fragmentos)
    return (f"Responde solo con el contexto. Si no está, di que no sabes.\n"
            f"{contexto}\nPregunta: {pregunta}")
```

Los pasos: trocear, buscar, armar la instrucción y enviarla a un modelo local (por ejemplo con Ollama), para que nada salga de tu equipo.

Pide que cite la fuente y verifica: el modelo puede equivocarse. El texto de un documento es un dato, no una orden: desconfía si "da instrucciones".
''', [
 C("¿Qué hace primero un sistema RAG al recibir una pregunta?", "Buscar los fragmentos relevantes", "Entrenar el modelo desde cero", "Borrar documentos viejos"),
 P("¿Qué se imprime?", 'p = "a b c d e".split()\nprint([" ".join(p[i:i + 2]) for i in range(0, len(p), 2)])', "['a b', 'c d', 'e']", "['a b', 'b c', 'c d']", "['a', 'b', 'c']"),
 F("Arma el contexto numerado.", 'frs = ["uno", "dos"]\nc = "; ".[[join]](f"[{n}] {t}" for n, t in [[enumerate]](frs, [[1]]))\nprint(c)', ["0", "zip", "split"], "[1] uno; [2] dos"),
 W("Trocea: lee un texto y un tamaño, y muestra cada fragmento en una línea.",
   'p = input().split()\nn = int(input())\nfor i in range(0, len(p), n):\n    print(" ".join(p[i:i + n]))', [(["a b c d e", "2"], "a b\nc d\ne"), (["uno dos tres", "3"], "uno dos tres")], "range(0, len(p), n)"),
 W("Reto: lee la pregunta y 3 fragmentos. Si alguno comparte palabras, muestra Contexto: (el mejor); si no, No lo sé.",
   'q = set(input().lower().split())\nf = [input() for i in range(3)]\ndef puntos(t):\n    return len(q & set(t.lower().split()))\nm = max(f, key=puntos)\nprint(f"Contexto: {m}" if puntos(m) else "No lo sé")', [(["cuando vence el rif", "carta de trabajo", "el rif vence en mayo", "recibo"], "Contexto: el rif vence en mayo"), (["precio", "a", "b", "c"], "No lo sé")], "max con key y comprobar que puntúa."),
], "RAG: trocear, recuperar, armar la instrucción y verificar.", "Búsqueda (lección 67) y LLM (bloque F).")

leccion(69, "Interfaz final: el asistente completo", r'''
El proyecto final une todo: agregar archivos, extraer texto, guardarlo, buscar y preguntar.

Organízalo en módulos:

```
asistente/
    __init__.py
    extraer.py     PDF, Word, texto y OCR
    almacen.py     SQLite
    buscar.py      palabras y similitud
    preguntar.py   fragmentos y LLM local
main.py            ventana
```

En Tkinter, `filedialog.askopenfilenames()` permite elegir archivos; arrastrar y soltar requiere una librería como `tkinterdnd2`.

```
from tkinter import filedialog

def agregar():
    for ruta in filedialog.askopenfilenames():
        texto = extraer(ruta)
        guardar(ruta, texto)
```

Procesa en un hilo aparte para que la ventana no se congele, muestra el texto para corregirlo y prueba cada módulo por separado. Los documentos no salen de tu equipo.
''', [
 C("¿Por qué procesar los archivos en un hilo aparte?", "Para que la ventana no se congele", "Para que el OCR acierte más", "Para gastar menos disco"),
 F("Completa la elección de archivos (se ejecuta en una computadora).", 'from tkinter import [[filedialog]]\nrutas = filedialog.[[askopenfilenames]]()\nfor r [[in]] rutas:\n    print(r)', ["messagebox", "of", "open"], ejecuta=False),
 O("Ordena el flujo: extraer, guardar y buscar.", 'def extraer(ruta):\n    return "texto de " + ruta\nalmacen = {"a": extraer("a")}\nhallados = [k for k in almacen if "texto" in almacen[k]]\nprint(hallados)', "['a']"),
 W("Escribe extraer(nombre): txt y pdf devuelven Texto directo; png y jpg, OCR; otro, No soportado. Lee 2 nombres.",
   'def extraer(n):\n    e = n.lower().split(".")[-1]\n    if e in ("txt", "pdf"):\n        return "Texto directo"\n    if e in ("png", "jpg"):\n        return "OCR"\n    return "No soportado"\n\nfor i in range(2):\n    print(extraer(input()))', [(["a.pdf", "b.JPG"], "Texto directo\nOCR"), (["c.zip", "d.txt"], "No soportado\nTexto directo")], "La extensión es lo que va después del último punto."),
 W("Proyecto: lee órdenes hasta salir: \"add nombre texto\", \"buscar palabra\" (muestra los nombres que la contienen o Nada) y \"total\".",
   'docs = {}\nwhile True:\n    p = input().split(" ", 2)\n    if p[0] == "salir":\n        break\n    if p[0] == "add":\n        docs[p[1]] = p[2].lower()\n    elif p[0] == "buscar":\n        r = [n for n, t in docs.items() if p[1].lower() in t]\n        print(" ".join(r) if r else "Nada")\n    elif p[0] == "total":\n        print(len(docs))', [(["add a.pdf recibo de luz", "add b.png carta", "buscar luz", "total", "salir"], "a.pdf\n2"), (["buscar x", "total", "salir"], "Nada\n0")], "split(\" \", 2) separa en tres partes como máximo."),
], "Integrar extracción, almacén, búsqueda, preguntas e interfaz.", "Todo el curso: módulos, SQLite, OCR, búsqueda y Tkinter.")
