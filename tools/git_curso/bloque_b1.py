"""Git, GitHub y consola, lecciones 9 a 14 (Bloque B: Git local, primera parte).
Uso: python3 bloque_b1.py ../../assets/content/git-github
"""
from comun import *

LESSONS = []
WEB = "cd proyectos/web"

# ---------------------------------------------------------------- 9
LESSONS.append({"id": "git-github-09", "title": "Qué es el control de versiones",
"theory": """Seguro has visto archivos con nombres como `trabajo_final.docx`, `trabajo_final2.docx` y `trabajo_final_AHORA_SI.docx`. Es una forma manual de guardar versiones, y se vuelve un caos cuando el proyecto crece o trabajan varias personas.

Un sistema de control de versiones guarda la historia de un proyecto: qué cambió, cuándo y quién lo cambió. Con él puedes:

Volver a una versión anterior si algo se rompe.
Ver exactamente qué cambió entre una versión y otra.
Probar ideas nuevas sin arriesgar lo que ya funciona.
Trabajar en equipo sin pisarse los archivos.

Git es el sistema de control de versiones más usado del mundo. Es distribuido: cada persona tiene en su computador una copia completa del proyecto con todo su historial, y por eso puede trabajar sin internet.

Estas palabras te acompañarán todo el curso:

Repositorio: la carpeta del proyecto junto con todo su historial.
Commit: una versión guardada del proyecto, como una foto de ese momento. Lleva un mensaje que explica qué cambió.
Historial: la lista de todos los commits.
Rama: una línea de trabajo paralela (la veremos más adelante).
Remoto: una copia del repositorio en otro lugar, por ejemplo en GitHub.

Git y GitHub no son lo mismo. Git es el programa que usas en tu computador. GitHub es un sitio web donde puedes guardar repositorios de Git en internet y compartirlos.

El ciclo de trabajo siempre es el mismo: modificas archivos, eliges qué cambios quieres guardar y los guardas en un commit con un mensaje. Cuando quieras, puedes volver a cualquier commit.""",
"exercises": [
 mc("¿Qué problema resuelve el control de versiones?",
    ["Guardar la historia de los cambios para poder revisarlos y volver atrás", "Hacer que el programa se ejecute más rápido", "Conectar el computador a internet"], 0),
 mc("¿Qué es un commit?",
    ["Una versión guardada del proyecto, con un mensaje que explica el cambio", "Una carpeta oculta del sistema", "Un sitio web para compartir código"], 0),
 fill("Completa las definiciones.",
    "Un ___ es la carpeta del proyecto con todo su historial.\nCada versión guardada se llama ___.\nLa lista de todas las versiones es el ___.",
    ["repositorio", "commit", "historial", "archivo", "remoto"], ["repositorio", "commit", "historial"]),
 order("Ordena el ciclo de trabajo con Git.",
    ["Modificas los archivos del proyecto", "Eliges qué cambios quieres guardar", "Guardas una versión con un mensaje", "Puedes volver a esa versión cuando quieras"]),
 write("Escribe el comando que muestra qué versión de Git tienes instalada.",
    ["git --version", "git version"],
    expect=lambda files, out: out.startswith("git version "),
    hint="Es git seguido de --version."),
]})

# ---------------------------------------------------------------- 10
t10 = tr("", ['git config --global user.name "Ana Pérez"', 'git config --global user.email "ana@correo.com"',
              "git config --global init.defaultBranch main", "git config --global --list", "git config user.name"])
LESSONS.append({"id": "git-github-10", "title": "Instalar y configurar Git",
"theory": f"""Para instalar Git en Windows, descarga el instalador desde git-scm.com y ábrelo. Puedes aceptar casi todas las opciones que propone; el instalador incluye Git Bash, la consola que usas en este curso. En Mac y Linux, Git suele estar instalado o se instala con el gestor de paquetes.

Para comprobar que quedó bien, abre Git Bash y escribe:

```
$ git --version
git version 2.43.0
```

El número puede ser otro. Lo importante es que muestre una versión y no un error.

Antes del primer commit, Git necesita saber quién eres: tu nombre y tu correo se guardan en cada commit que hagas. Se configuran una sola vez con `git config --global`. La opción `--global` hace que valga para todos tus repositorios.

{t10}

`git config --global --list` muestra todo lo que configuraste. `git config clave` muestra el valor de una sola clave.

`init.defaultBranch main` hace que los repositorios nuevos empiecen con la rama principal llamada `main`. Si te equivocas en un dato, repite el comando con el valor correcto: reemplaza el anterior.

Usa el mismo correo que usarás en GitHub; así tus commits quedan asociados a tu cuenta.""",
"exercises": [
 mc("¿Para qué se configuran user.name y user.email?",
    ["Para que cada commit quede firmado con tu nombre y tu correo", "Para iniciar sesión en GitHub", "Para que Git se conecte a internet"], 0),
 mc("¿Qué muestra la consola al final?",
    ["Ana Pérez", "user.name", "Nada: el comando solo guarda un dato"], 0,
    code="git config --global user.name \"Ana Pérez\"\ngit config --global user.name", out="Ana Pérez"),
 fill("Configura tu nombre y tu correo y muestra todo lo configurado.",
    "git ___ --global user.name \"Ana\"\ngit config --global ___.email \"ana@correo.com\"\ngit config --global --___",
    ["config", "user", "list", "commit", "init"], ["config", "user", "list"],
    out="user.name=Ana\nuser.email=ana@correo.com"),
 order("Ordena los comandos: configura el nombre, configura el correo y muestra la configuración.",
    ["git config --global user.name \"Ana\"", "git config --global user.email \"ana@correo.com\"", "git config --global --list"],
    out="user.name=Ana\nuser.email=ana@correo.com"),
 write("Escribe el comando que configura tu correo como ana@correo.com para todos tus repositorios.",
    ["git config --global user.email \"ana@correo.com\"", "git config --global user.email ana@correo.com"],
    expect=lambda files, out: out == "ana@correo.com", probe="git config --global user.email",
    hint="git config --global, la clave user.email y el valor."),
]})

# ---------------------------------------------------------------- 11
t11 = tr(WEB, ["git init", "git status", "ls -a"])
t11b = tr(WEB + "\ngit init -q", ["git status -s"])
LESSONS.append({"id": "git-github-11", "title": "Tu primer repositorio: git init y git status",
"theory": f"""Un repositorio es una carpeta común en la que Git guarda el historial. Para convertir una carpeta en repositorio, entra en ella y escribe `git init`.

{t11}

`git init` crea dentro de la carpeta una subcarpeta oculta llamada `.git`. Ahí vive todo el historial del proyecto. No la toques a mano; si la borras, pierdes el historial (los archivos del proyecto quedan, pero sin su historia). Solo se hace `git init` una vez por proyecto.

`git status` es el comando que más vas a usar: te dice en qué estado está tu trabajo. Aquí aparecen dos archivos como "Untracked files": son archivos nuevos que Git todavía no sigue. Mientras no los agregues, no entran en ningún commit.

Para una versión más corta usa `git status -s` (de short):

{t11b}

El `??` significa "sin seguimiento". Más adelante verás otros símbolos, como `A` (agregado) y `M` (modificado). Acostúmbrate a escribir `git status` antes y después de cada paso: te ahorra muchos errores.""",
"exercises": [
 mc("¿Qué crea el comando git init?",
    ["Una carpeta oculta .git donde Git guarda el historial", "Una copia del proyecto en GitHub", "Un archivo con tu nombre y tu correo"], 0),
 mc("Estás en ~. ¿Qué muestra la consola?",
    ["Un mensaje de que se creó el repositorio y luego los dos archivos marcados con ??", "Un error, porque todavía no hay commits", "Nada: git init no muestra nada"], 0,
    code=WEB + "\ngit init\ngit status -s",
    out="Initialized empty Git repository in /c/Users/ana/proyectos/web/.git/\n?? estilos.css\n?? index.html"),
 fill("Estás en ~. Crea el repositorio (sin mensajes) y muestra el estado corto.",
    WEB + "\ngit ___ -q\ngit ___ -s", ["init", "status", "add", "commit"], ["init", "status"],
    out="?? estilos.css\n?? index.html"),
 order("Estás en ~. Ordena los pasos: entra a la carpeta web, crea el repositorio sin mensajes y mira el estado corto.",
    [WEB, "git init -q", "git status -s"], out="?? estilos.css\n?? index.html"),
 write("Estás en ~/proyectos/web, que todavía no es un repositorio. Escribe el comando que la convierte en repositorio de Git.",
    ["git init", "git init ."],
    expect=lambda files, out: out == "repo", setup=WEB, probe="test -d .git && echo repo",
    hint="Solo son dos palabras."),
]})

# ---------------------------------------------------------------- 12
t12 = tr(WEB + "\ngit init -q", ["git status -s", "git add index.html", "git status -s",
          'git commit -m "Agrega la página inicial"', "git add .", "git status -s",
          'git commit -m "Agrega los estilos"', "git status"])
LESSONS.append({"id": "git-github-12", "title": "Guardar cambios: git add y git commit",
"theory": f"""Guardar en Git son dos pasos. Primero eliges qué cambios van en la próxima versión (`git add`). Después los guardas con un mensaje (`git commit`). Hay una zona intermedia, llamada área de preparación (staging), donde esperan los cambios que ya elegiste.

`git add archivo` prepara ese archivo.
`git add .` prepara todo lo que cambió en la carpeta (el punto significa "la carpeta actual").
`git commit -m "mensaje"` guarda un commit con lo que está preparado.

{t12}

Lee el estado corto: `A ` significa "agregado, listo para el commit" y `??` significa "sin seguimiento". Después del commit, `git status` dice "working tree clean": no queda nada pendiente.

Por qué dos pasos: puedes cambiar cinco archivos y guardar en un commit solo los dos que tratan de lo mismo. Cada commit debería contar una sola cosa.

El mensaje se escribe en presente y explica qué hace el cambio: "Agrega los estilos", "Corrige el título". Evita mensajes como "cambios" o "asdf": dentro de un mes no sabrás qué contienen.

Un atajo: `git commit -am "mensaje"` prepara y guarda de una vez los archivos que Git ya seguía y que modificaste. No incluye archivos nuevos.""",
"exercises": [
 mc("¿Qué hace git add?",
    ["Prepara los cambios elegidos para el próximo commit", "Guarda el commit en GitHub", "Crea el repositorio"], 0),
 mc("Estás en ~. ¿Qué muestra este código al final?",
    ["index.html está preparado para el commit y estilos.css sigue sin seguimiento", "Los dos archivos ya están guardados en el historial", "index.html está guardado y estilos.css está preparado"], 0,
    code=WEB + "\ngit init -q\ngit add index.html\ngit status -s", out="A  index.html\n?? estilos.css"),
 fill("Estás en ~. Crea el repositorio, prepara todo, guarda el primer commit y cuenta los commits del historial.",
    WEB + "\ngit init -q\ngit ___ .\ngit ___ -q -m \"Primer commit\"\ngit log --oneline | wc -l",
    ["add", "commit", "init", "status"], ["add", "commit"], out="1"),
 order("Estás en ~/proyectos/web. Ordena los pasos: crea el repositorio, prepara todo, guarda el commit y cuenta los commits del historial.",
    ["git init -q", "git add .", "git commit -q -m \"Primer commit\"", "git log --oneline | wc -l"], out="1", setup=WEB),
 write("Estás en ~/proyectos/web, un repositorio recién creado con dos archivos sin seguimiento. Escribe los dos comandos que guardan todo en un commit con el mensaje: Primer commit",
    ["git add .\ngit commit -m \"Primer commit\"", "git add -A\ngit commit -m \"Primer commit\"",
     "git add --all\ngit commit -m \"Primer commit\"", "git add *\ngit commit -m \"Primer commit\"",
     "git add index.html estilos.css\ngit commit -m \"Primer commit\"",
     "git add estilos.css index.html\ngit commit -m \"Primer commit\""],
    expect=lambda files, out: out == "Primer commit", setup=WEB + "\ngit init -q",
    probe="git log --format=%s; git status -s",
    hint="Primero git add, después git commit con -m y el mensaje entre comillas."),
]})

# ---------------------------------------------------------------- 13
MOD = "\necho \"h1 { color: blue; }\" > estilos.css"
t13 = tr(REPO2 + MOD + "\ncd ~/proyectos/web", ["git log", "git log --oneline", "git diff", "git add estilos.css", "git diff --staged"])
LESSONS.append({"id": "git-github-13", "title": "Ver el historial y los cambios: git log y git diff",
"theory": f"""`git log` muestra el historial: los commits del más reciente al más antiguo, con su autor, su fecha y su mensaje. `git diff` muestra qué cambió exactamente en los archivos.

`git log` muestra el historial completo.
`git log --oneline` muestra un commit por línea, ideal para una vista rápida.
`git diff` muestra los cambios que todavía no preparaste con `git add`.
`git diff --staged` muestra los cambios ya preparados (los del próximo commit).
`git diff --stat` muestra solo un resumen: qué archivos cambiaron y cuántas líneas.

{t13}

Cada commit tiene un identificador único, el hash (aquí `3f2a9c1`; los tuyos serán otros). Con las primeras 7 letras basta para nombrarlo.

Cómo leer `git diff`: las líneas que empiezan con `-` son las que se quitaron y las que empiezan con `+` son las que se agregaron. Cambiar una línea aparece como una resta y una suma. Las líneas con `@@` indican en qué parte del archivo ocurrió el cambio.

Si la salida es larga, Git la muestra por páginas, igual que `less`: avanza con la barra espaciadora y sal con `q`.""",
"exercises": [
 mc("¿Qué muestra git log --oneline?",
    ["El historial de commits, uno por línea", "Los cambios sin preparar de los archivos", "Solo el último commit"], 0),
 mc("Estás en ~/proyectos/web, un repositorio con dos commits. ¿Qué muestra este comando?",
    ["2", "1", "0"], 0, code="git log --oneline | wc -l", out="2", setup=REPO2),
 mc("En un git diff aparece una línea que empieza con - y otra con +. ¿Qué significan?",
    ["Lo que se quitó y lo que se agregó", "Lo que se guardó y lo que falta guardar", "El archivo viejo y el archivo nuevo completos"], 0),
 fill("Estás en ~/proyectos/web (dos commits y estilos.css modificado). Cuenta los commits y resume los cambios sin preparar.",
    "git ___ --oneline | wc -l\ngit ___ --stat", ["log", "diff", "status", "add"], ["log", "diff"],
    out="2\n estilos.css | 2 +-\n 1 file changed, 1 insertion(+), 1 deletion(-)", setup=REPO2 + MOD),
 write("Estás en ~/proyectos/web. Acabas de preparar un cambio con git add. Escribe el comando que muestra solo los cambios ya preparados (los que irán en el próximo commit).",
    ["git diff --staged", "git diff --cached"],
    expect=lambda files, out: "+h1 { color: blue; }" in out and "-h1 { color: red; }" in out,
    setup=REPO2 + MOD + "\ngit add estilos.css",
    hint="Es git diff con una opción que empieza con --s."),
]})

# ---------------------------------------------------------------- 14
IGN = REPO + "\necho \"x\" > debug.log\necho \"x\" > secretos.env"
t14 = tr(IGN + "\ncd ~/proyectos/web", ["git status -s", 'echo "*.log" > .gitignore', "git status -s",
                                         'echo "*.env" >> .gitignore', "git status -s", "cat .gitignore"])
LESSONS.append({"id": "git-github-14", "title": "Ignorar archivos: .gitignore",
"theory": f"""No todo lo que hay en una carpeta debe entrar al historial. Hay archivos que no conviene guardar:

Contraseñas, claves y datos privados (por ejemplo un archivo `.env`). Si los subes a internet, cualquiera los puede ver.
Archivos temporales y registros (`*.log`).
Carpetas enormes que se pueden volver a generar (`node_modules`, `build`).
Archivos de tu editor o de tu sistema (`.DS_Store`, `Thumbs.db`).

El archivo `.gitignore` es una lista de lo que Git debe ignorar. Se crea en la carpeta principal del repositorio, con un patrón por línea:

`*.log` ignora todos los archivos que terminan en .log.
`secretos.env` ignora ese archivo.
`carpeta/` ignora una carpeta completa.
`# texto` es un comentario.
`!importante.log` es una excepción: ese sí se guarda.

{t14}

Fíjate: los archivos ignorados desaparecen de `git status`. Y el propio `.gitignore` sí aparece, porque conviene guardarlo en el repositorio para que todo el equipo ignore lo mismo.

Importante: `.gitignore` solo afecta a archivos que Git todavía no sigue. Si un archivo ya estaba en un commit, ignorarlo después no lo quita del historial. Por eso conviene crear el `.gitignore` al empezar el proyecto, antes del primer commit.""",
"exercises": [
 mc("¿Cuál de estos archivos NO deberías guardar en un repositorio que vas a subir a internet?",
    ["Un archivo con tus contraseñas", "La página index.html", "El archivo README con la descripción"], 0),
 mc("Estás en ~/proyectos/web (con un commit y los archivos sueltos debug.log y secretos.env). ¿Qué muestra este código?",
    ["Solo .gitignore: debug.log queda ignorado, pero secretos.env sigue visible", "Nada: todo queda ignorado", "debug.log y secretos.env, pero no .gitignore"], 0,
    code="echo \"*.log\" > .gitignore\ngit status -s", out="?? .gitignore\n?? secretos.env", setup=IGN),
 fill("Ignora todos los archivos .env y comprueba el estado.",
    "echo \"___\" > .gitignore\ngit status -s", ["*.env", "*.log", "env", "*.css"], ["*.env"],
    out="?? .gitignore\n?? debug.log", setup=IGN),
 order("Estás en ~/proyectos/web. Ordena los pasos: crea el .gitignore, prepáralo, guarda el commit y cuenta los commits.",
    ["echo \"*.log\" > .gitignore", "git add .gitignore", "git commit -q -m \"Ignora los logs\"", "git log --oneline | wc -l"],
    out="2", setup=IGN),
 write("Estás en ~/proyectos/web. Hay un archivo secretos.env que no debe subirse nunca, ni este ni otros .env. Escribe el comando que crea .gitignore ignorando todos los archivos que terminan en .env",
    ["echo \"*.env\" > .gitignore", "echo \"*.env\" >> .gitignore"],
    expect=lambda files, out: "?? secretos.env" not in out and "?? .gitignore" in out,
    setup=IGN, probe="git status -s",
    hint="El patrón empieza con un asterisco; ponlo entre comillas."),
]})

guardar(LESSONS, 9)
