import cv2, numpy, pymupdf, docx, pytesseract  # noqa: F401
from PIL import Image  # noqa: F401
from comun import *

DIBUJO = 'from PIL import Image, ImageDraw, ImageFont\nim = Image.new("L", (300, 90), 255)\nd = ImageDraw.Draw(im)\nd.text((20, 20), "HOLA", font=ImageFont.load_default(size=40), fill=0)\n'

leccion(49, "Qué es el OCR", r'''
OCR significa reconocimiento óptico de caracteres: convertir la imagen de un texto en texto que se puede buscar y copiar.

Para la computadora una imagen es una cuadrícula de píxeles. En escala de grises cada píxel es un número de 0 (negro) a 255 (blanco).

```
imagen = [
    [255, 0, 255],
    [255, 0, 255],
    [255, 0, 255],
]
for fila in imagen:
    print("".join("#" if p < 128 else "." for p in fila))
```

Salida:

```
.#.
.#.
.#.
```

Un OCR sigue estos pasos: limpiar la imagen, encontrar dónde hay texto, separar líneas, reconocer los caracteres y corregir el resultado.

OCR no es lo mismo que un LLM: el OCR ve letras; el LLM entiende y responde sobre el texto ya extraído.
''', [
 C("¿Qué hace un OCR?", "Convierte una imagen de texto en texto editable", "Traduce entre idiomas", "Comprime imágenes"),
 P("¿Qué se imprime?", 'fila = [0, 200, 30]\nprint("".join("#" if p < 128 else "." for p in fila))', "#.#", ".#.", "###"),
 F("Cuenta los píxeles negros.", 'img = [ [0, 255], [0, 0] ]\nn = 0\nfor fila [[in]] img:\n    for p in [[fila]]:\n        if p [[==]] 0:\n            n += 1\nprint(n)', ["img", "=", "of"], "3"),
 W("Lee 3 filas de píxeles (enteros separados por espacio) y dibújalas: # si es menor que 128 y . si no.",
   'for i in range(3):\n    print("".join("#" if int(p) < 128 else "." for p in input().split()))', [(["255 0 255", "0 0 0", "255 0 255"], ".#.\n###\n.#."), (["0 255", "255 0", "0 0"], "#.\n.#\n##")], "Una línea por fila."),
 W("Reto: lee 2 filas de píxeles y muestra el porcentaje de píxeles oscuros (menores que 128) con 1 decimal.",
   'px = []\nfor i in range(2):\n    px += [int(x) for x in input().split()]\nprint(f"{100 * sum(p < 128 for p in px) / len(px):.1f}")', [(["0 255", "255 255"], "25.0"), (["0 0 0", "255 0 0"], "83.3")], "sum() de condiciones cuenta los True."),
], "Píxeles, escala de grises y las etapas de un OCR.", "Listas, ciclos y comprensiones.")

leccion(50, "Leer imágenes con Tesseract", r'''
Tesseract es un OCR gratuito que funciona sin internet. Se instala el programa (con el idioma español, `spa`) y luego `pip install pytesseract pillow`.

```
from PIL import Image
import pytesseract

imagen = Image.open("carta.png")
texto = pytesseract.image_to_string(imagen, lang="spa")
print(texto)
```

En Windows a veces hay que indicar dónde está el programa en `pytesseract.pytesseract.tesseract_cmd`.

`image_to_data` entrega además la posición y la confianza de cada palabra.

La opción `config="--psm 6"` le dice que la imagen es un bloque de texto; `--psm 7`, una sola línea.

La salida suele traer saltos y espacios de más: límpiala con `strip()`.
''', [
 C("¿Qué función de pytesseract devuelve el texto de una imagen?", "image_to_string", "read_text", "image_open"),
 F("Lee el texto de una imagen dibujada.", DIBUJO + 'import [[pytesseract]]\nt = pytesseract.[[image_to_string]](im, config="--psm 7")\nprint(t.[[strip]]())', ["image_to_data", "tesseract", "split"], "HOLA"),
 O("Ordena para abrir una imagen y leer su texto.", 'from PIL import Image\nimport pytesseract\nim = Image.open("carta.png")\nt = pytesseract.image_to_string(im, lang="spa")\nprint(t)', ejecuta=False),
 W("El OCR devolvió texto con espacios y líneas vacías. Lee 4 líneas y muestra solo las que tienen contenido, sin espacios en los extremos.",
   'for i in range(4):\n    t = input().strip()\n    if t:\n        print(t)', [(["  Hola  ", "", "mundo", "   "], "Hola\nmundo"), (["a", "b", "", "c "], "a\nb\nc")], "strip() y if t."),
 W("Reto: lee palabras con su confianza como \"Hola 96\" hasta fin, y muestra en una línea solo las que tienen 60 o más.",
   'buenas = []\nwhile True:\n    t = input()\n    if t == "fin":\n        break\n    p, c = t.split()\n    if int(c) >= 60:\n        buenas.append(p)\nprint(" ".join(buenas))', [(["Hola 96", "x# 12", "mundo 80", "fin"], "Hola mundo"), (["a 60", "b 59", "fin"], "a")], "Separa palabra y confianza con split()."),
], "`pytesseract`, idiomas, `--psm` y confianza.", "Qué es el OCR (lección 49) y cadenas.")

leccion(51, "PaddleOCR y comparar resultados", r'''
PaddleOCR es otro motor libre, basado en redes neuronales. Suele leer mejor fotos, texto inclinado o sobre fondos difíciles, a cambio de pesar más.

Se instala con `pip install paddlepaddle paddleocr`. Descarga sus modelos la primera vez; después funciona sin internet.

```
from paddleocr import PaddleOCR

ocr = PaddleOCR(lang="es")
for pagina in ocr.predict("foto.jpg"):
    for texto, confianza in zip(pagina["rec_texts"], pagina["rec_scores"]):
        print(texto, confianza)
```

La forma de llamarlo cambia entre versiones; revisa la documentación de la que instales.

Para comparar dos motores usa las mismas imágenes y un texto correcto escrito a mano. No te guíes por una sola foto: prueba cartas, cédulas y fotos torcidas.
''', [
 C("Para comparar dos motores de OCR con justicia se deben usar…", "Las mismas imágenes y un texto de referencia", "Imágenes distintas para cada uno", "Solo la imagen más fácil"),
 F("Completa la lectura con PaddleOCR (se ejecuta en una computadora).", 'from paddleocr import [[PaddleOCR]]\nocr = PaddleOCR([[lang]]="es")\nres = ocr.[[predict]]("foto.jpg")', ["Tesseract", "idioma", "read"], ejecuta=False),
 P("¿Qué se imprime?", 'textos = ["REPUBLICA", "xq"]\nnotas = [0.98, 0.31]\nprint([t for t, n in zip(textos, notas) if n > 0.5])', "['REPUBLICA']", "['xq']", "['REPUBLICA', 'xq']"),
 W("Lee el texto correcto, la salida del motor A y la del motor B. Muestra A, B o Empate según quién acertó exactamente.",
   'ref = input()\na = input() == ref\nb = input() == ref\nif a == b:\n    print("Empate")\nelif a:\n    print("A")\nelse:\n    print("B")', [(["hola", "hola", "ho1a"], "A"), (["sol", "s0l", "sol"], "B"), (["a", "a", "a"], "Empate")], "Compara cada salida con la referencia."),
 W("Reto: lee la referencia y dos salidas, y muestra cuántas palabras acertó cada motor en su posición, como: A=3 B=1",
   'ref = input().split()\na = input().split()\nb = input().split()\nprint(f"A={sum(x == y for x, y in zip(ref, a))} B={sum(x == y for x, y in zip(ref, b))}")', [(["el sol sale", "el sol sale", "e1 sol sa1e"], "A=3 B=1"), (["a b", "a c", "a b"], "A=1 B=2")], "zip() empareja las palabras."),
], "PaddleOCR y cómo comparar motores.", "Tesseract (lección 50) y `zip`.")

leccion(52, "Preprocesar imágenes", r'''
Una imagen limpia se lee mucho mejor. Con Pillow y OpenCV (`pip install pillow opencv-python`) puedes prepararla.

```
import cv2

img = cv2.imread("foto.jpg")
gris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
_, bn = cv2.threshold(gris, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
cv2.imwrite("limpia.png", bn)
```

Pasos habituales:
escala de grises: un solo número por píxel
contraste: separar mejor tinta y papel
binarización: dejar solo negro y blanco; el método de Otsu elige el umbral solo
rotación: enderezar texto torcido
escalar: agrandar si las letras son muy pequeñas

En Pillow: `img.convert("L")`, `img.rotate(grados, expand=True)` e `img.resize((ancho, alto))`.

Compara siempre el OCR antes y después: un filtro puede empeorar.
''', [
 P("¿Qué se imprime?", 'from PIL import Image\nim = Image.new("RGB", (4, 2), "white")\ng = im.convert("L")\nprint(g.mode, g.getpixel((0, 0)))', "L 255", "RGB 255", "L 0"),
 F("Convierte a gris y binariza.", 'import cv2\nimport numpy as np\nimg = np.array([ [10, 200] ], dtype=np.uint8)\n_, bn = cv2.[[threshold]](img, 128, [[255]], cv2.[[THRESH_BINARY]])\nprint(bn.[[tolist]]())', ["1", "BINARY", "cut"], "[[0, 255]]"),
 O("Ordena el preprocesamiento de una foto.", 'import cv2\nimg = cv2.imread("foto.jpg")\ngris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)\n_, bn = cv2.threshold(gris, 0, 255, cv2.THRESH_OTSU)\ncv2.imwrite("limpia.png", bn)', ejecuta=False),
 W("Binariza a mano: lee un umbral y una fila de píxeles. Los mayores que el umbral son 255 y los demás 0.",
   'u = int(input())\nprint(*[255 if int(p) > u else 0 for p in input().split()])', [(["128", "10 200 128"], "0 255 0"), (["5", "4 6"], "0 255")], "print(*lista) muestra separado por espacios."),
 W("Reto: convierte píxeles de color a gris con la fórmula (299*R + 587*G + 114*B) // 1000. Lee 2 píxeles \"R G B\" y muestra cada gris.",
   'for i in range(2):\n    r, g, b = [int(x) for x in input().split()]\n    print((299 * r + 587 * g + 114 * b) // 1000)', [(["255 255 255", "0 0 0"], "255\n0"), (["255 0 0", "0 255 0"], "76\n149")], "Aplica la fórmula con enteros."),
], "Grises, binarización, rotación y escala.", "Píxeles (lección 49) y NumPy (lección 40).")

leccion(53, "Medir la calidad del OCR", r'''
Para saber si un cambio mejora, hay que medir. Se compara la salida con el texto correcto.

La distancia de edición cuenta cuántos cambios (insertar, borrar o sustituir una letra) convierten un texto en otro.

```
def distancia(a, b):
    previa = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        actual = [i]
        for j, y in enumerate(b, 1):
            actual.append(min(
                previa[j] + 1,
                actual[j - 1] + 1,
                previa[j - 1] + (x != y),
            ))
        previa = actual
    return previa[-1]

print(distancia("casa", "cosa"))
```

Muestra `1`.

CER (tasa de error de caracteres) es la distancia dividida entre las letras del texto correcto. WER es lo mismo contando palabras. Cuanto más bajo, mejor; 0 es perfecto.
''', [
 P("El texto correcto tiene 20 letras y hay 2 errores. ¿Qué se imprime?", 'print(2 / 20)', "0.1", "10", "0.9"),
 F("Calcula el CER de dos textos del mismo largo.", 'ref = "cedula"\nsal = "cedu1a"\nerr = [[sum]](a [[!=]] b for a, b in [[zip]](ref, sal))\nprint(round(err / len(ref), 2))', ["==", "map", "len"], "0.17"),
 C("¿Qué diferencia hay entre CER y WER?", "CER cuenta letras y WER palabras", "CER es para imágenes y WER para audio", "Ninguna, son lo mismo"),
 W("Lee la referencia y la salida (mismo número de palabras) y muestra el WER con 2 decimales.",
   'r = input().split()\ns = input().split()\nprint(f"{sum(a != b for a, b in zip(r, s)) / len(r):.2f}")', [(["el sol sale hoy", "el so1 sale hoy"], "0.25"), (["a b", "a b"], "0.00")], "Palabras distintas entre total."),
 W("Reto: implementa distancia(a, b) y muestra el CER con 2 decimales (referencia primero).",
   'def distancia(a, b):\n    previa = list(range(len(b) + 1))\n    for i, x in enumerate(a, 1):\n        actual = [i]\n        for j, y in enumerate(b, 1):\n            actual.append(min(previa[j] + 1, actual[j - 1] + 1, previa[j - 1] + (x != y)))\n        previa = actual\n    return previa[-1]\n\nr = input()\ns = input()\nprint(f"{distancia(r, s) / len(r):.2f}")', [(["casa", "cosa"], "0.25"), (["venezuela", "venezula"], "0.11")], "Usa la función de la teoría."),
], "Distancia de edición, CER y WER.", "Comparar motores (lección 51) y funciones.")

leccion(54, "Extraer texto de PDF y Word", r'''
No todo necesita OCR. Muchos PDF y documentos de Word ya traen el texto dentro.

Instala `pip install pymupdf python-docx`.

```
import pymupdf
import docx

with pymupdf.open("carta.pdf") as pdf:
    for pagina in pdf:
        print(pagina.get_text())

doc = docx.Document("informe.docx")
for p in doc.paragraphs:
    print(p.text)
```

Los `.txt` se leen con `open`.

Un PDF escaneado son fotos: `get_text()` sale vacío. En ese caso se convierte la página en imagen con `pagina.get_pixmap(dpi=300)` y se le aplica OCR.

La extensión del archivo, `Path(r).suffix.lower()`, decide qué lector usar.
''', [
 F("Crea un PDF de una página y lee su texto.", 'import pymupdf\npdf = pymupdf.open()\np = pdf.new_page()\np.insert_text((72, 72), "Hola PDF")\nprint(p.[[get_text]]().[[strip]]())\nprint([[len]](pdf))', ["read", "split", "size"], "Hola PDF\n1"),
 F("Crea un documento de Word y recorre sus párrafos.", 'import docx\nd = docx.[[Document]]()\nd.add_paragraph("Acta")\nfor p in d.[[paragraphs]]:\n    print(p.[[text]])', ["Word", "lines", "value"], "Acta"),
 C("Un PDF escaneado devuelve texto vacío. ¿Qué se hace?", "Convertir la página en imagen y aplicar OCR", "Abrirlo como archivo .txt", "Cambiarle la extensión a .docx"),
 W("Lee un nombre de archivo y muestra qué lector usar: pdf, word (.docx), texto (.txt), ocr (.png o .jpg) o no soportado. Sin importar mayúsculas.",
   'from pathlib import Path\ntipos = {".pdf": "pdf", ".docx": "word", ".txt": "texto", ".png": "ocr", ".jpg": "ocr"}\nprint(tipos.get(Path(input()).suffix.lower(), "no soportado"))', [(["Carta.PDF"], "pdf"), (["foto.jpg"], "ocr"), (["a.zip"], "no soportado")], "Un diccionario de extensión a lector."),
 W("Reto: lee el texto extraído de 3 páginas (una línea cada una). Muestra los números de las páginas vacías que necesitan OCR, o Ninguna.",
   'vacias = []\nfor n in range(1, 4):\n    if not input().strip():\n        vacias.append(str(n))\nprint(" ".join(vacias) if vacias else "Ninguna")', [(["hola", "", "  "], "2 3"), (["a", "b", "c"], "Ninguna")], "not texto.strip() detecta vacío."),
], "`pymupdf`, `python-docx` y cuándo hace falta OCR.", "Rutas (lección 19) y Tesseract.")

leccion(55, "Guardar el resultado", r'''
Extraer texto sirve de poco si se pierde. Guarda también de dónde salió: nombre del archivo original, fecha y página.

```
import json, sqlite3

registro = {"archivo": "carta.pdf", "pagina": 1,
            "fecha": "2026-12-14", "texto": "Estimados..."}

with open("salida.json", "w", encoding="utf-8") as f:
    json.dump(registro, f, ensure_ascii=False)

con = sqlite3.connect("docs.db")
con.execute("CREATE TABLE IF NOT EXISTS docs "
            "(archivo TEXT, pagina INTEGER, fecha TEXT, texto TEXT)")
con.execute("INSERT INTO docs VALUES (:archivo, :pagina, :fecha, :texto)",
            registro)
con.commit()
```

`ensure_ascii=False` deja las tildes legibles. `.txt` es para leer, JSON para intercambiar y SQLite para buscar entre muchos.

Si son documentos de personas reales, la base de datos se queda en tu equipo: no la subas a internet ni a Git.
''', [
 P("¿Qué se imprime?", 'import json\nprint(json.dumps({"n": "ñ"}, ensure_ascii=False))', '{"n": "ñ"}', '{"n": "\\u00f1"}', "{'n': 'ñ'}"),
 F("Inserta el registro con nombres.", 'import sqlite3\nc = sqlite3.connect(":memory:")\nc.execute("CREATE TABLE d (archivo TEXT, pagina INTEGER)")\nr = {"archivo": "a.pdf", "pagina": 2}\nc.[[execute]]("INSERT INTO d VALUES ([[:archivo]], :pagina)", [[r]])\nprint(c.execute("SELECT * FROM d").fetchone())', ["archivo", "add", "c"], "('a.pdf', 2)"),
 C("¿Qué datos conviene guardar junto al texto extraído?", "Archivo original, fecha y página", "Solo el texto", "El color de la imagen"),
 W("Lee archivo y página y muestra el registro como JSON, con las claves archivo y pagina (número).",
   'import json\nprint(json.dumps({"archivo": input(), "pagina": int(input())}))', [(["carta.pdf", "1"], '{"archivo": "carta.pdf", "pagina": 1}'), (["rif.png", "3"], '{"archivo": "rif.png", "pagina": 3}')], "json.dumps de un diccionario."),
 W("Reto: lee 2 registros (archivo y texto en líneas seguidas), guárdalos en SQLite y muestra los archivos cuyo texto contiene \"rif\" (en minúsculas).",
   'import sqlite3\nc = sqlite3.connect(":memory:")\nc.execute("CREATE TABLE d (a TEXT, t TEXT)")\nfor i in range(2):\n    c.execute("INSERT INTO d VALUES (?, ?)", (input(), input()))\nfor (a,) in c.execute("SELECT a FROM d WHERE t LIKE ?", ("%rif%",)):\n    print(a)', [(["a.png", "numero de rif", "b.pdf", "carta"], "a.png"), (["x", "rif uno", "y", "otro rif"], "x\ny")], "LIKE con %rif% busca dentro del texto."),
], "Guardar en TXT, JSON y SQLite con su origen.", "SQLite (lección 33) y JSON (lección 20).")

leccion(56, "Procesar carpetas por lotes", r'''
Para miles de archivos, el programa debe recorrer carpetas, avisar el avance y no detenerse porque uno falle.

```
from pathlib import Path

archivos = sorted(Path("entrada").rglob("*.pdf"))
fallidos = []

for i, ruta in enumerate(archivos, 1):
    try:
        procesar(ruta)
    except Exception as e:
        fallidos.append((ruta.name, str(e)))
    print(f"{i}/{len(archivos)}")

print("Fallaron:", len(fallidos))
```

`rglob` busca también en subcarpetas; `glob` solo en la primera. La librería `tqdm` dibuja una barra de progreso.

Anota lo ya procesado para poder reanudar, y no modifiques los originales: escribe los resultados aparte.
''', [
 P("¿Qué se imprime?", 'ok = 0\nfor x in ["1", "a", "3"]:\n    try:\n        int(x)\n        ok += 1\n    except ValueError:\n        pass\nprint(ok)', "2", "1", "3"),
 F("Busca los .txt en todas las subcarpetas.", 'from pathlib import Path\nPath("e/sub").mkdir(parents=True, exist_ok=True)\nPath("e/sub/nota.txt").write_text("x")\nfor r in Path("e").[[rglob]]("[[*]].txt"):\n    print(r.[[name]])', ["glob", "?", "path"], "nota.txt"),
 O("Ordena para mostrar el avance de dos archivos.", 'archivos = ["a", "b"]\ntotal = len(archivos)\nfor i, a in enumerate(archivos, 1):\n    print(f"{i}/{total} {a}")\nprint("fin")', "1/2 a\n2/2 b\nfin"),
 W("Lee nombres hasta fin. Cuenta cuántos son imágenes (.png o .jpg, sin importar mayúsculas) y muestra el total.",
   'n = 0\nwhile True:\n    t = input()\n    if t == "fin":\n        break\n    if t.lower().endswith((".png", ".jpg")):\n        n += 1\nprint(n)', [(["a.PNG", "b.pdf", "c.jpg", "fin"], "2"), (["fin"], "0")], "endswith acepta una tupla."),
 W("Reto: procesa 3 entradas, cada una un número que simula un archivo. Si no es número, anota el fallo. Muestra el avance i/3 tras cada una y al final Fallaron: n.",
   'fallos = 0\nfor i in range(1, 4):\n    try:\n        int(input())\n    except ValueError:\n        fallos += 1\n    print(f"{i}/3")\nprint("Fallaron:", fallos)', [(["1", "x", "3"], "1/3\n2/3\n3/3\nFallaron: 1"), (["a", "b", "c"], "1/3\n2/3\n3/3\nFallaron: 3")], "El try va dentro del ciclo."),
], "Recorrer carpetas, progreso y errores por archivo.", "Rutas, excepciones y guardado de resultados.")

leccion(57, "Un OCR a mano: separar líneas y letras", r'''
Antes de usar redes neuronales, entiende el problema: hay que separar el texto en líneas y cada línea en caracteres.

Con la imagen binarizada (1 es tinta, 0 es papel) se usa la proyección: sumar la tinta de cada fila. Las filas con suma 0 separan líneas.

```
img = [
    [0, 0, 0],
    [1, 1, 0],
    [0, 0, 0],
    [0, 1, 1],
]
print([sum(fila) for fila in img])
```

Muestra `[0, 2, 0, 2]`: hay dos líneas.

Para separar letras se hace lo mismo con las columnas. `zip(*img)` entrega las columnas.

Esto falla si las letras se tocan o la foto está torcida: por eso se preprocesa primero.
''', [
 P("¿Qué se imprime?", 'img = [ [1, 0], [1, 1] ]\nprint([sum(c) for c in zip(*img)])', "[2, 1]", "[1, 2]", "[1, 1, 1]"),
 F("Calcula la proyección de filas y columnas.", 'img = [ [0, 1], [0, 1] ]\nfilas = [[[sum]](f) for f in img]\ncols = [sum(c) for c in [[zip]]([[*]]img)]\nprint(filas, cols)', ["len", "map", "&"], "[1, 1] [0, 2]"),
 C("¿Qué indica una columna con suma 0 dentro de una línea?", "Un espacio que separa caracteres", "Una letra muy negra", "El final de la imagen"),
 W("Lee una proyección de filas (enteros) y muestra cuántas líneas de texto hay: cada grupo seguido de valores mayores que 0 es una.",
   'lineas = 0\ndentro = False\nfor v in input().split():\n    if int(v) > 0 and not dentro:\n        lineas += 1\n    dentro = int(v) > 0\nprint(lineas)', [(["0 2 3 0 0 1 0"], "2"), (["1 1 1"], "1"), (["0 0"], "0")], "Cuenta cuando pasas de 0 a tinta."),
 W("Reto: lee la proyección de columnas y muestra cada carácter como inicio-fin (posiciones, incluidas).",
   'v = [int(x) for x in input().split()] + [0]\nini = None\nfor i, x in enumerate(v):\n    if x and ini is None:\n        ini = i\n    elif not x and ini is not None:\n        print(f"{ini}-{i - 1}")\n        ini = None', [(["0 3 2 0 4"], "1-2\n4-4"), (["5 0 5"], "0-0\n2-2")], "Agrega un 0 al final para cerrar el último grupo."),
], "Proyecciones para separar líneas y caracteres.", "Píxeles, binarización, `zip` y ciclos.")

leccion(58, "Reconocer con plantillas", r'''
Una vez separada una letra, se compara con modelos guardados (plantillas) y se elige la más parecida.

```
plantillas = {
    "I": "010010010",
    "L": "100100111",
    "T": "111010010",
}

def parecido(a, b):
    return sum(x == y for x, y in zip(a, b))

letra = "111010011"
mejor = max(plantillas, key=lambda k: parecido(plantillas[k], letra))
print(mejor)
```

Muestra `T`, aunque tiene un píxel de más.

Antes de comparar, recorta y escala cada letra al mismo tamaño.

OpenCV ofrece `cv2.matchTemplate`. El método funciona con una sola tipografía limpia; con letras variadas hace falta aprender de ejemplos.
''', [
 P("¿Qué se imprime?", 'a = "1100"\nb = "1010"\nprint(sum(x == y for x, y in zip(a, b)))', "2", "4", "1"),
 F("Elige la plantilla más parecida.", 'p = {"A": "11", "B": "00"}\nx = "110"[:2]\ndef puntos(k):\n    return sum(a == b for a, b in [[zip]](p[k], x))\nprint([[max]](p, [[key]]=puntos))', ["min", "order", "map"], "A"),
 C("¿Cuándo falla la comparación con plantillas?", "Cuando cambian la tipografía o el tamaño", "Cuando la imagen es en blanco y negro", "Cuando hay pocas letras distintas"),
 W("Lee dos cadenas de píxeles del mismo largo y muestra el porcentaje de coincidencia, sin decimales.",
   'a = input()\nb = input()\nprint(f"{100 * sum(x == y for x, y in zip(a, b)) / len(a):.0f}")', [(["1111", "1101"], "75"), (["0101", "0101"], "100")], "Coincidencias entre largo, por 100."),
 W("Reto: reconoce 2 letras con las plantillas dadas y muestra la palabra.",
   'p = {"I": "010010010", "L": "100100111", "T": "111010010"}\nsalida = ""\nfor i in range(2):\n    x = input()\n    salida += max(p, key=lambda k: sum(a == b for a, b in zip(p[k], x)))\nprint(salida)', [(["111010010", "010010010"], "TI"), (["100100111", "010010011"], "LI")], "Repite la búsqueda por cada letra.", base='p = {"I": "010010010", "L": "100100111", "T": "111010010"}\n'),
], "Comparar letras con plantillas y elegir la mejor.", "Segmentación (lección 57), `max` con `key`.")
