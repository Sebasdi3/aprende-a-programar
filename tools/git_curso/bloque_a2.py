"""Git, GitHub y consola, lecciones 6 a 8 (Bloque A: consola Git Bash).
Uso: python3 bloque_a2.py ../../assets/content/git-github
"""
from comun import *

LESSONS = []
TAREAS = ("cd proyectos\necho \"comprar pan\" > tareas.txt\necho \"llamar a Luis\" >> tareas.txt\n"
          "echo \"comprar leche\" >> tareas.txt\necho \"estudiar Git\" >> tareas.txt")

# ---------------------------------------------------------------- 6
t6 = tr("cd proyectos", ["cat notas.txt", 'echo "comprar pan" >> notas.txt', "cat notas.txt",
                         'echo "lista nueva" > notas.txt', "cat notas.txt"])
LESSONS.append({"id": "git-github-06", "title": "Ver y escribir archivos: cat, less, echo y >",
"theory": f"""Hasta ahora creaste archivos vacíos con `touch`. Ahora vas a ver lo que tienen dentro y a escribirles texto.

`cat archivo` muestra todo el contenido de un archivo en la consola.
`less archivo` sirve para archivos largos: los muestra por páginas. Avanzas con la barra espaciadora y sales con la tecla `q`.

`echo` ya lo conoces: muestra un texto. Si le agregas una redirección, el texto se guarda en un archivo en lugar de mostrarse:

`echo "texto" > archivo.txt` crea el archivo, o lo reemplaza por completo si ya existía.
`echo "texto" >> archivo.txt` agrega el texto al final, sin borrar lo que ya había.

{t6}

Cuidado: `>` sobrescribe sin preguntar y sin papelera, igual que `rm`. Si quieres conservar lo que ya hay, usa `>>`.""",
"exercises": [
 mc("Estás en ~. ¿Qué muestra la consola al final?",
    ["uno y dos, cada uno en su línea", "Solo dos", "Solo uno"], 0,
    code="cd proyectos\necho \"uno\" > datos.txt\necho \"dos\" >> datos.txt\ncat datos.txt", out="uno\ndos"),
 mc("¿Qué diferencia hay entre > y >> al escribir en un archivo?",
    ["> reemplaza el contenido y >> agrega al final", ">> reemplaza el contenido y > agrega al final",
     "No hay ninguna diferencia"], 0),
 fill("Estás en ~. Guarda \"hola\" y luego agrega \"adiós\" sin borrar lo anterior.",
    "cd proyectos\necho \"hola\" ___ saludo.txt\necho \"adiós\" ___ saludo.txt\ncat saludo.txt",
    [">", ">>", "cat", "less"], [">", ">>"], out="hola\nadiós"),
 order("Estás en ~/proyectos. Ordena los pasos: mira qué hay en la carpeta, escribe \"hola\" en saludo.txt, agrega \"adiós\" y muestra el archivo.",
    ["ls", "echo \"hola\" > saludo.txt", "echo \"adiós\" >> saludo.txt", "cat saludo.txt"],
    out="notas.txt\nweb\nhola\nadiós", setup="cd proyectos"),
 write("Estás en ~/proyectos. notas.txt ya tiene una línea. Escribe el comando que agrega al final la línea: terminar tarea (sin borrar lo que ya había).",
    ["echo \"terminar tarea\" >> notas.txt", "echo 'terminar tarea' >> notas.txt", "echo terminar tarea >> notas.txt"],
    expect=lambda files, out: out == "ideas\nterminar tarea", setup="cd proyectos", probe="cat notas.txt",
    hint="Para agregar sin borrar se usan dos signos: >>"),
]})

# ---------------------------------------------------------------- 7
t7 = tr(TAREAS + "\ncd ~", ["cd proyectos", "grep comprar tareas.txt", "grep -c comprar tareas.txt",
                            "cat tareas.txt | wc -l", "grep comprar tareas.txt | wc -l"])
LESSONS.append({"id": "git-github-07", "title": "Tuberías y búsqueda básica: | y grep",
"theory": f"""La tubería `|` toma lo que muestra un comando y se lo entrega como entrada al siguiente. Así combinas comandos pequeños para resolver problemas más grandes.

`grep palabra archivo` muestra solo las líneas del archivo que contienen esa palabra.
`grep -i` ignora mayúsculas y minúsculas.
`grep -n` muestra además el número de cada línea.
`grep -c` cuenta las líneas que coinciden en lugar de mostrarlas.
`grep -r palabra carpeta` busca en todos los archivos de una carpeta.
`wc -l` cuenta cuántas líneas recibe.

Supón que `tareas.txt` tiene cuatro líneas: comprar pan, llamar a Luis, comprar leche y estudiar Git.

{t7}

La última orden une dos comandos: `grep` filtra las líneas con "comprar" y `wc -l` cuenta cuántas quedaron. También sirve con `ls`: `ls | wc -l` cuenta cuántos archivos hay en la carpeta.""",
"exercises": [
 mc("tareas.txt tiene 4 líneas: comprar pan, llamar a Luis, comprar leche y estudiar Git. ¿Qué muestra este comando?",
    ["Las dos líneas que contienen \"comprar\"", "Solo la primera línea del archivo", "Las cuatro líneas"], 0,
    code="grep comprar tareas.txt", out="comprar pan\ncomprar leche", setup=TAREAS),
 mc("Con ese mismo archivo, ¿qué muestra este comando?",
    ["4", "1", "tareas.txt"], 0,
    code="cat tareas.txt | wc -l", out="4", setup=TAREAS),
 fill("Cuenta cuántas líneas de tareas.txt contienen \"comprar\".",
    "grep ___ tareas.txt ___ wc -l", ["comprar", "|", ">", "estudiar"], ["comprar", "|"],
    out="2", setup=TAREAS),
 order("Estás en ~/proyectos. Ordena los pasos: escribe uno en nums.txt, agrega dos, cuenta cuántas líneas tiene el archivo y comprueba con ls que existe (filtrando por nums).",
    ["echo \"uno\" > nums.txt", "echo \"dos\" >> nums.txt", "cat nums.txt | wc -l", "ls | grep nums"],
    out="2\nnums.txt", setup="cd proyectos"),
 write("Estás en ~/proyectos, donde está tareas.txt (4 líneas, 2 con \"comprar\"). Escribe el comando que muestra cuántas líneas de tareas.txt contienen la palabra comprar.",
    ["grep comprar tareas.txt | wc -l", "cat tareas.txt | grep comprar | wc -l", "grep \"comprar\" tareas.txt | wc -l",
     "grep 'comprar' tareas.txt | wc -l", "cat tareas.txt | grep \"comprar\" | wc -l",
     "cat tareas.txt | grep 'comprar' | wc -l", "grep -c comprar tareas.txt", "grep -c \"comprar\" tareas.txt",
     "grep -c 'comprar' tareas.txt"],
    expect=lambda files, out: out == "2", setup=TAREAS, tests=[T("2")],
    hint="Une grep y wc -l con una tubería, o usa la opción -c de grep."),
]})

# ---------------------------------------------------------------- 8
t8 = tr("", ["ls --help | head -n 1", "cd proyectos", "ls | grep w"])
LESSONS.append({"id": "git-github-08", "title": "Atajos y trucos de la consola",
"theory": f"""Con unos pocos atajos escribes mucho menos y cometes menos errores.

Tab: autocompleta el nombre de un archivo o carpeta. Escribe `cd proy`, pulsa Tab y la consola completa `cd proyectos/`. Si hay varias opciones, pulsa Tab dos veces para verlas.
Flecha arriba y flecha abajo: recorren los comandos que ya escribiste. Así repites uno sin volver a teclearlo.
`history`: muestra la lista de comandos anteriores, numerados.
Ctrl+R: busca en el historial mientras escribes una parte del comando.
Ctrl+C: cancela el comando que se está ejecutando o la línea que escribes. Úsalo cuando algo se quede "colgado".
`clear` o Ctrl+L: limpia la pantalla (no borra nada, solo la deja en blanco).
Ctrl+A y Ctrl+E: llevan el cursor al principio y al final de la línea.
Pegar en Git Bash: Shift+Insert, o clic derecho (el Ctrl+V de siempre no funciona ahí).

Cuando no recuerdes cómo se usa un comando, pídele ayuda con `--help`. Combinado con una tubería puedes ver solo el principio:

{t8}

`head -n 1` muestra solo la primera línea de lo que recibe. En la segunda parte, `ls | grep w` muestra únicamente los nombres que contienen la letra w.""",
"exercises": [
 mc("Escribes `cd proy` y pulsas Tab. ¿Qué pasa?",
    ["La consola completa el nombre, por ejemplo cd proyectos/", "Se borra la línea", "Se ejecuta el comando cd sin carpeta"], 0),
 mc("Un comando se quedó ejecutando sin terminar. ¿Qué atajo lo cancela?",
    ["Ctrl+C", "Ctrl+L", "Tab"], 0),
 fill("Une cada atajo con lo que hace.",
    "___ completa el nombre de un archivo o carpeta\n___ trae el comando anterior\n___ cancela un comando que se está ejecutando",
    ["Tab", "Flecha arriba", "Ctrl+C", "Ctrl+L"], ["Tab", "Flecha arriba", "Ctrl+C"]),
 mc("¿Qué muestra este comando?",
    ["La primera línea de la ayuda del comando ls", "Los archivos de una carpeta llamada ayuda", "Un error, porque --help no existe"], 0,
    code="ls --help | head -n 1", out="Usage: ls [OPTION]... [FILE]..."),
 write("Estás en ~/proyectos. Escribe el comando que muestra solo los nombres de esta carpeta que contienen la letra w (usa una tubería).",
    ["ls | grep w", "ls | grep \"w\"", "ls | grep 'w'", "ls -1 | grep w", "ls -1 | grep \"w\"", "ls -1 | grep 'w'"],
    expect=lambda files, out: out == "web", setup="cd proyectos", tests=[T("web")],
    hint="Combina ls y grep con una tubería."),
]})

guardar(LESSONS, 6)
