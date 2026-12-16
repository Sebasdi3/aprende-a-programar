"""Genera el detalle de las lecciones redactadas dentro de docs/TEMARIO.md.

Lee assets/content/index.json y cada lección, y escribe (entre las marcas
<!-- DETALLE-LECCIONES:INICIO --> y <!-- DETALLE-LECCIONES:FIN -->) la lista de
lecciones con sus ejercicios. Las notas "qué enseña" y "retoma" de cada lección
se escriben a mano en NOTAS (abajo): al redactar una lección nueva, añade su nota.

Uso (desde la raíz del repo): python3 tools/resumen_lecciones.py
"""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
INI, FIN = "<!-- DETALLE-LECCIONES:INICIO -->", "<!-- DETALLE-LECCIONES:FIN -->"

# id de lección -> (qué enseña, qué retoma de las lecciones anteriores)
NOTAS = {
 "logica-01": ("Qué es un algoritmo; sus tres cualidades (claro, con orden, que termina); un programa es un algoritmo escrito para la computadora.", "Es la primera lección."),
 "logica-02": ("Pseudocódigo (`Inicio`, `Fin`, `Escribir`, `Leer`), ejecución de arriba hacia abajo y figuras del diagrama de flujo (óvalo, rectángulo, paralelogramo, rombo).", "El orden y el final de un algoritmo (lección 1)."),
 "logica-03": ("Variables y asignación con `<-`; tipos entero, real, texto y lógico; una variable copia el valor de otra; buenos nombres.", "`Escribir` y la ejecución en orden (lección 2)."),
 "logica-04": ("Operadores aritméticos (`+ - * /`, `DIV`, `MOD`), de comparación (`= <> < > <= >=`) y lógicos (`Y`, `O`, `NO`); precedencia; saber si un número es par.", "Variables y asignación (lección 3)."),
 "logica-05": ("Condicionales `Si … Entonces … Sino … FinSi`, condiciones compuestas con `Y`/`O`/`NO`, sangría y el rombo del diagrama de flujo.", "Comparaciones y operadores lógicos (lección 4) y variables (lección 3)."),
 'logica-06': ('Ciclos `Mientras` y `Para` (con `Con Paso` y `Para cada`), ciclo infinito, acumuladores y condicionales dentro de un ciclo.', 'Condicionales y operadores (lecciones 4 y 5), variables (lección 3) y las tres cualidades de un algoritmo (lección 1).'),
 'logica-07': ('Tablas de seguimiento: una columna por variable y una fila por vuelta; usarlas para predecir resultados y encontrar errores de una vuelta de más o de menos.', 'Los ciclos `Mientras` y los acumuladores (lección 6).'),
 'logica-08': ('Funciones: `Funcion`, parámetros, `Retornar`, variables locales y dividir un problema en partes con nombre.', 'Operadores `MOD` (lección 4), condicionales (lección 5) y ciclos (lección 6).'),
 'logica-09': ('Listas: posiciones desde 0, `Longitud`, cambiar datos, `Agregar`, recorrer con `Para` y `Para cada`; `b <- a` no copia una lista.', 'Ciclos (lección 6), funciones (lección 8) y la copia de variables simples (lección 3).'),
 'logica-10': ('Cadenas de texto: posiciones, `+`, `Mayusculas`, `Minusculas`, `Contiene`, recorrer letra por letra, invertir y palíndromos.', 'Listas y posiciones (lección 9), ciclos `Para cada` (lección 6) y funciones (lección 8).'),
 'logica-11': ('Diccionarios (clave y valor, `Contiene`, `Borrar`), conjuntos (sin repetidos, `Conjunto`) y contar frecuencias.', 'Listas (lección 9), cadenas (lección 10), condicionales y funciones.'),
 'logica-12': ('Pilas (último en entrar, primero en salir, `Sacar`) y colas (primero en entrar, primero en salir, `SacarPrimero`); comprobar paréntesis.', 'Listas y `Agregar` (lección 9), ciclos `Mientras` (lección 6) y cadenas (lección 10).'),
 'logica-13': ('Listas enlazadas: nodos con `valor` y `siguiente`, `Nulo`, recorrer, insertar al principio.', 'Variables que apuntan a lo mismo (lección 9), ciclos `Mientras` y funciones.'),
 'logica-14': ('Árboles binarios: raíz, hijos, hojas, `izquierdo` y `derecho`; árbol de búsqueda y búsqueda bajando por las ramas.', 'Nodos y enlaces de la lista enlazada (lección 13), ciclos y condicionales.'),
 'logica-15': ('Grafos: nodos y conexiones, representarlos con un diccionario de listas de vecinos, y recorrido en anchura con una cola.', 'Diccionarios (lección 11), colas (lección 12) y funciones.'),
 'logica-16': ('Búsqueda lineal y binaria; la binaria exige una lista ordenada y descarta la mitad en cada paso.', 'Listas (lección 9), ciclos, funciones y `DIV` (lección 4).'),
 'logica-17': ('Ordenamiento: intercambio con variable auxiliar, burbuja, selección e inserción; idea del ordenamiento rápido.', 'Listas (lección 9), ciclos anidados (lección 6), funciones y el valor de una variable (lección 3).'),
 'logica-18': ('Recursión: caso base y caso recursivo, factorial, suma, recorrido de un árbol en orden y ordenamiento rápido.', 'Funciones (lección 8), árboles (lección 14) y ordenamiento (lección 17).'),
 'logica-19': ('Complejidad y notación Big O: contar pasos, O(1), O(log n), O(n), O(n log n) y O(n²), comparadas con los algoritmos del curso.', 'Búsqueda y ordenamiento (lecciones 16 y 17), ciclos anidados y acumuladores.'),
 'logica-20': ('Mini-proyecto: juego de adivinar el número, con variable lógica, `Leer`, ciclo, condicionales anidados, función `pista` y límite de intentos.', 'Todo el bloque A y la búsqueda binaria (lección 16).'),
 'logica-21': ('Mini-proyecto: agenda de contactos con un diccionario, funciones para agregar, buscar, borrar y listar, y un menú con ciclo.', 'Diccionarios (lección 11), funciones (lección 8), ciclos y condicionales.'),
 "git-github-01": ("Qué es una consola, cómo abrir Git Bash, el prompt `$`, las partes de un comando (nombre, opción, argumento), `echo` y `clear`.", "Es la primera lección."),
 "git-github-02": ("`pwd`, `ls`, `ls -a`, `cd`, `cd ..`, `cd` solo para ir a `~`; mayúsculas y minúsculas; el error `No such file or directory`. Presenta la estructura de carpetas del curso.", "Escribir comandos y leer su resultado (lección 1)."),
 "git-github-03": ("Rutas absolutas (`/c/Users/ana/...`) y relativas; los símbolos `.`, `..` y `~`; cuándo usar cada clase.", "`pwd`, `ls` y `cd` (lección 2)."),
 "git-github-04": ("`mkdir` (y `-p`), `touch`, `cp` (y `-r`), `mv` para mover y renombrar; `cp` deja el original y `mv` no; los reemplazos son silenciosos.", "Moverse y usar rutas relativas (lecciones 2 y 3)."),
 "git-github-05": ("`rm`, `rm -i`, `rmdir`, `rm -r`, el comodín `*`; no hay papelera; hábito seguro (`pwd`, `ls`, borrar, `ls`); peligro de `rm -rf`.", "Crear y mover archivos (lección 4) para tener algo que borrar; rutas y `ls` (lecciones 2 y 3)."),
 "git-github-06": ('`cat`, `less`, `echo` con redirección `>` (crea o reemplaza) y `>>` (agrega al final); `>` sobrescribe sin avisar.', '`echo`, `touch` y las rutas relativas (lecciones 1 a 4).'),
 "git-github-07": ('Tubería `|`, `grep` (con `-i`, `-n`, `-c`, `-r`) y `wc -l`; combinar comandos.', '`cat`, `echo` y la redirección (lección 6).'),
 "git-github-08": ('Tabulador, flechas, `history`, Ctrl+R, Ctrl+C, `clear`/Ctrl+L, pegar en Git Bash y `--help` con `head`.', 'Tuberías y `grep` (lección 7), `ls` (lección 2).'),
 "git-github-09": ('Qué es el control de versiones y por qué existe; repositorio, commit, historial, rama y remoto; Git no es GitHub; el ciclo de trabajo.', 'Es el inicio del bloque de Git; solo usa `git --version` en la consola.'),
 "git-github-10": ('Instalar Git, `git --version` y configurar `user.name`, `user.email` e `init.defaultBranch` con `git config --global`.', 'Qué es un commit y quién lo firma (lección 9).'),
 "git-github-11": ('`git init` (carpeta oculta `.git`), `git status` y `git status -s` (`??`).', 'Configuración (lección 10) y `ls -a` (lección 2).'),
 "git-github-12": ('Área de preparación; `git add` (archivo o `.`), `git commit -m`, buenos mensajes y `git commit -am`.', '`git init` y `git status -s` (lección 11); tuberías con `wc -l` (lección 7).'),
 "git-github-13": ('`git log` y `git log --oneline`; `git diff`, `--staged` y `--stat`; cómo leer líneas con `+` y `-`.', 'Commits y `git status` (lecciones 11 y 12); `wc -l` (lección 7).'),
 "git-github-14": ('`.gitignore`: qué no guardar, patrones (`*.log`, `carpeta/`, `#`, `!`) y por qué crearlo antes del primer commit.', '`echo` con `>`/`>>` (lección 6), `git add` y `git commit` (lección 12).'),
 "git-github-15": ('`git restore` (descartar y `--staged`), `git reset --soft/--hard HEAD~1` y `git revert --no-edit`; cuál es seguro al compartir.', '`git status`, `git diff` y los commits (lecciones 11 a 13).'),
 "git-github-16": ('Ramas: `git branch`, `git switch` y `-c`, `branch -d`, `--show-current`; cada rama tiene sus archivos.', 'Commits y el historial (lecciones 12 y 13).'),
 "git-github-17": ('`git merge`: estar en la rama que recibe, fast-forward, commit de merge y `--graph`.', 'Ramas (lección 16).'),
 "git-github-18": ('Conflictos: marcas `<<<<<<<`, `=======`, `>>>>>>>`, estado `UU`, resolver con `git add` y `git commit`, y `git merge --abort`.', '`merge` y ramas (lecciones 16 y 17), `git add`/`commit` (lección 12).'),
 "git-github-19": ('`git stash push -m`, `list`, `pop`, `apply`, `drop` y `-u`; guardar trabajo a medias antes de cambiar de rama.', 'Ramas (lección 16) y `git status` (lección 11).'),
 "git-github-20": ('Etiquetas simples y anotadas (`git tag`, `-a`, `-m`, `-n`, `-d`) y versiones `vMAYOR.MENOR.PARCHE`.', 'Commits y el historial (lecciones 12 y 13).'),
 "python-01": ("`print()`, el intérprete ejecuta de arriba hacia abajo, texto entre comillas, comentarios con `#`.", "Es la primera lección."),
 "python-02": ("Variables y asignación con `=`; tipos `int`, `float`, `str`, `bool`; `type()`; `7` no es `\"7\"`; el último valor es el que queda.", "`print()` (lección 1)."),
 "python-03": ("`input()` y su mensaje opcional; `input()` siempre entrega texto; `int()`; `print()` con varios valores.", "Variables y `print()` (lecciones 1 y 2)."),
 "python-04": ("Operadores `+ - * / // % **`, precedencia y paréntesis; combinar `int(input())` con cuentas.", "`input()`, `int()` y variables (lecciones 2 y 3)."),
 "python-05": ("Cadenas: `+`, `*`, `len()`, f-strings con `{}`; no se suman texto y número.", "Operadores (lección 4), `input()` (lección 3) y variables (lección 2)."),
}

# Python 6 en adelante: las notas salen de los scripts de tools/python_curso/
with open(os.path.join(ROOT, "tools/python_curso/notas.json"), encoding="utf-8") as f:
    NOTAS.update(json.load(f))

TIPOS = {"multiple_choice": "Opción múltiple", "fill_blank": "Completar",
         "order_lines": "Ordenar líneas", "write_code": "Escribir código"}

def describe(ex):
    t = ex.get("type", "multiple_choice")
    nombre = TIPOS[t]
    if t == "multiple_choice":
        if ex.get("code"):
            nombre += " (predecir la salida / seguir el programa)"
        extra = f"{len(ex['options'])} opciones"
    elif t == "fill_blank":
        extra = f"{len(ex['answers'])} huecos, {len(ex['tokens'])} fichas"
    elif t == "order_lines":
        extra = f"{len(ex['lines'])} líneas"
    else:
        extra = f"{len(ex['solutions'])} soluciones aceptadas, {len(ex.get('tests', []))} ejemplos"
    pregunta = " ".join(ex["question"].split())
    return f"**{nombre}** ({extra}): {pregunta}"

def build():
    index = json.load(open(os.path.join(ROOT, "assets/content/index.json"), encoding="utf-8"))
    out = ["", "Generado con `python3 tools/resumen_lecciones.py` a partir de los JSON de `assets/content/`. Las líneas «Qué enseña» y «Retoma» salen de las notas escritas a mano en ese script.", ""]
    total = 0
    resumen = []
    for curso in index["courses"]:
        lecciones = curso.get("lessons", [])
        if not lecciones:
            continue
        resumen.append((curso["name"], len(lecciones)))
        out.append(f"### {curso['name']}")
        out.append("")
        for n, rel in enumerate(lecciones, 1):
            total += 1
            les = json.load(open(os.path.join(ROOT, "assets/content", rel), encoding="utf-8"))
            ens, ret = NOTAS.get(les["id"], ("(sin nota)", "(sin nota)"))
            out.append(f"#### {curso['name']} · lección {n}: {les['title']}")
            out.append("")
            out.append(f"- Identificador y archivo: `{les['id']}` · `assets/content/{rel}`")
            out.append(f"- Qué enseña: {ens}")
            out.append(f"- Retoma de antes: {ret}")
            out.append(f"- Teoría: {len(les['theory'].split())} palabras, con ejemplos en bloques de código.")
            out.append(f"- Ejercicios ({len(les['exercises'])}), de menor a mayor dificultad:")
            for i, ex in enumerate(les["exercises"], 1):
                out.append(f"  {i}. {describe(ex)}")
            out.append("")
    cab = ["**Resumen:** " + ", ".join(f"{n}: {k} lecciones" for n, k in resumen) + f" (total {total}).", ""]
    return "\n".join(cab + out)

def main():
    path = os.path.join(ROOT, "docs/TEMARIO.md")
    texto = open(path, encoding="utf-8").read()
    bloque = f"{INI}\n{build()}\n{FIN}"
    if INI in texto:
        a = texto.index(INI); b = texto.index(FIN) + len(FIN)
        texto = texto[:a] + bloque + texto[b:]
    else:
        seccion = ("## Lecciones ya redactadas (detalle)\n\n"
                   "Estructura de cada lección redactada: teoría corta con ejemplos y 5 ejercicios. En los cursos de lenguajes "
                   "el orden habitual es: 1) predecir la salida (opción múltiple), 2) completar con fichas, 3) ordenar líneas, "
                   "4) escribir código sencillo, 5) escribir código que mezcla lo anterior. El curso de Lógica usa opción múltiple, "
                   "completar y ordenar (sin escribir código, porque el pseudocódigo no se puede comprobar). El detalle de cada "
                   "tipo está en `docs/FORMATO-LECCIONES.md`.\n\n" + bloque + "\n\n---\n\n")
        marca = "## Notas para decidir después"
        texto = texto.replace(marca, seccion + marca)
    open(path, "w", encoding="utf-8").write(texto)
    print("ok")

main()
