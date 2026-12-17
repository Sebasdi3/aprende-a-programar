"""Git, GitHub y consola, lecciones 32 a 40 (Bloque D: GitHub Desktop y mini-proyecto).
Uso: python3 bloque_d.py ../../assets/content/git-github

GitHub Desktop es una interfaz gráfica: no se puede ejecutar. Lo que se verifica
con Git de verdad es el equivalente en consola de cada acción. Los nombres de
menús y botones salen de la documentación oficial de GitHub Desktop.
"""
from comun import *

LESSONS = []
WEB = "cd proyectos/web"
IR = "\ncd ~/proyectos/web"
AVISO = "Las pantallas de GitHub Desktop cambian con las versiones: los nombres exactos pueden variar un poco, pero las ideas son las mismas."

# ---------------------------------------------------------------- 32
LESSONS.append({"id": "git-github-32", "title": "GitHub Desktop: instalar e iniciar sesión",
"theory": f"""GitHub Desktop es un programa gratuito de GitHub que te deja usar Git con ventanas y botones, sin escribir comandos. Está disponible para Windows y para macOS. Hace lo mismo que hiciste en la consola (commits, ramas, push, pull), pero de forma visual. Desde esta lección y hasta la 39 lo conocerás, y al final sabrás cuándo conviene cada herramienta.

Instalarlo:

1. Entra a desktop.github.com y descarga el instalador para tu sistema.
2. Ábrelo y espera a que termine. Se instala solo y se abre.

GitHub Desktop trae su propia copia de Git, así que funciona aunque no tengas Git instalado. Tú ya tienes Git Bash, y eso no estorba: los dos programas pueden trabajar sobre las mismas carpetas y repositorios. Lo que hagas en uno lo ves en el otro.

Al abrirlo por primera vez:

1. Elige Sign in to GitHub.com. Se abre el navegador, donde inicias sesión (con tu verificación en dos pasos) y pulsas el botón para autorizar a GitHub Desktop. No necesitas crear tokens ni llaves: la autorización se guarda sola.
2. En la pantalla Configure Git revisa tu nombre y tu correo. Son los que aparecerán en tus commits, igual que con `git config --global user.name` y `user.email`. Si usas tu cuenta de GitHub, se completan solos.
3. Pulsa Finish. Verás la lista de tus repositorios de GitHub, que puedes clonar con un clic.

Después, las opciones están en el menú File, Options (en Windows) o GitHub Desktop, Settings (en Mac). Ahí puedes:

Cambiar tu nombre y correo de Git y la rama inicial por defecto.
Elegir tu editor de código (por ejemplo Visual Studio Code) y tu consola (por ejemplo Git Bash), para abrirlos con un clic desde cualquier repositorio.
Ver las cuentas conectadas, o cerrar sesión.

{AVISO}""",
"exercises": [
 mc("¿Necesitas tener Git instalado por separado para usar GitHub Desktop?",
    ["No, GitHub Desktop trae su propia copia de Git", "Sí, no abre sin Git Bash", "Solo si usas un repositorio privado"], 0),
 mc("Al elegir Sign in to GitHub.com, ¿dónde inicias sesión?",
    ["En el navegador, donde autorizas a GitHub Desktop", "Escribiendo tu contraseña en la consola", "Pegando una llave SSH en el programa"], 0),
 fill("Completa la frase sobre la pantalla Configure Git.",
    "Tus commits se firman con el ___ y el ___ que configuras ahí.",
    ["nombre", "correo", "token", "contraseña"], ["nombre", "correo"]),
 order("Ordena los pasos para empezar con GitHub Desktop.",
    ["Descargar GitHub Desktop desde desktop.github.com e instalarlo", "Abrirlo y elegir Sign in to GitHub.com",
     "Autorizar el acceso en el navegador", "Revisar el nombre y el correo en Configure Git"]),
 write("GitHub Desktop usa el mismo nombre de Git que la consola. Escribe el comando que muestra el nombre configurado en Git para todos tus repositorios.",
    ["git config --global user.name"],
    expect=lambda files, out: out == "Ana Pérez", setup="git config --global user.name \"Ana Pérez\"",
    hint="Lo configuraste en la lección 10 con git config --global."),
]})

# ---------------------------------------------------------------- 33
PLANO = gh_repo("ana", "web", con_commit=False) + "\ncd ~"
t33 = tr(gh_repo("ana", "tienda") + "\ncd ~/proyectos", ["git clone https://github.com/ana/tienda.git"])
LESSONS.append({"id": "git-github-33", "title": "GitHub Desktop: clonar y crear repositorios",
"theory": f"""Con GitHub Desktop todo parte del menú File. Estas son las tres acciones principales, junto a lo que harías en la consola.

Clonar un repositorio de GitHub: File, Clone repository. En la ventana hay pestañas: GitHub.com (muestra tus repositorios para elegir uno), GitHub Enterprise y URL (para pegar una dirección). Elige el repositorio, revisa la carpeta de destino en Local path y pulsa Clone. Es lo mismo que `git clone URL`:

{t33}

Crear un repositorio nuevo: File, New repository. Escribes el nombre (Name), una descripción, la carpeta donde se creará (Local path) y opciones como Initialize this repository with a README, un `.gitignore` (Git ignore) y una licencia (License). Al pulsar Create repository se hace el equivalente a crear la carpeta y escribir `git init`, y los archivos que elegiste.

Subirlo a GitHub: un repositorio nuevo solo existe en tu computador. Pulsa el botón Publish repository de la parte superior; se abre una ventana con el nombre, la descripción y una casilla Keep this code private. Al confirmar, Desktop crea el repositorio vacío en GitHub y sube tus commits. Es lo mismo que los pasos de la lección 22: `git remote add origin URL` y `git push -u origin main`.

Usar una carpeta que ya tienes: File, Add local repository. Eliges la carpeta y Desktop la agrega a su lista. Si la carpeta todavía no es un repositorio, te avisa y te ofrece crear uno ahí mismo (como `git init`).

Cambiar de repositorio es rápido: el botón Current Repository, arriba a la izquierda, lista todos los que tienes.

{AVISO}""",
"exercises": [
 mc("¿Qué opción de GitHub Desktop descarga a tu computador un repositorio que está en GitHub?",
    ["File, Clone repository", "File, New repository", "Branch, New branch"], 0),
 mc("Tienes la carpeta ~/proyectos/web con archivos, pero sin Git. ¿Qué haces en GitHub Desktop?",
    ["File, Add local repository, y aceptas que Desktop cree el repositorio ahí", "Hay que borrar la carpeta y empezar de nuevo", "No se puede: Desktop solo trabaja con repositorios clonados"], 0),
 fill("Relaciona cada acción de Desktop con su comando de consola.",
    "Clone repository equivale a git ___.\nPublish repository equivale a git remote add origin y git ___ -u.",
    ["clone", "push", "init", "pull"], ["clone", "push"]),
 order("Ordena los pasos en GitHub Desktop para crear un proyecto nuevo y subirlo a GitHub.",
    ["File, New repository", "Escribir el nombre, elegir la carpeta y pulsar Create repository",
     "Hacer el primer commit en la pestaña Changes", "Pulsar Publish repository"]),
 write("Estás en ~/proyectos. Escribe el comando equivalente a File, Clone repository para el repositorio https://github.com/ana/tienda.git",
    ["git clone https://github.com/ana/tienda.git"],
    expect=lambda files, out: out == "clonado", setup=gh_repo("ana", "tienda") + "\ncd ~/proyectos",
    probe="test -d tienda/.git && echo clonado", hint="git clone y la dirección."),
]})

# ---------------------------------------------------------------- 34
CAMB = REPO + "\necho \"<h1>Hola Git</h1>\" > index.html\necho \"h1 { color: blue; }\" > estilos.css"
LESSONS.append({"id": "git-github-34", "title": "GitHub Desktop: hacer commits desde la interfaz",
"theory": f"""Cuando modificas archivos del repositorio abierto, GitHub Desktop los muestra en la pestaña Changes, en la barra de la izquierda. Es el `git status` y el `git diff` en una sola pantalla.

La lista de archivos cambiados tiene un icono de color por cada uno: amarillo para modificado, verde para agregado y rojo para eliminado. Al lado hay una casilla: los archivos marcados entrarán en el próximo commit. Es el equivalente a `git add`: marcas lo que quieres guardar y desmarcas lo que no. La casilla de arriba marca o desmarca todos (como `git add .`).

Al hacer clic en un archivo, el panel derecho muestra sus diferencias: las líneas en verde son las agregadas y las rojas las quitadas, igual que `+` y `-` en `git diff`.

Para guardar el commit, abajo a la izquierda:

1. Escribe el mensaje en el campo Summary (es obligatorio). Aplican las mismas reglas de siempre: corto, en presente, claro.
2. Opcionalmente, agrega más detalle en Description.
3. Pulsa el botón azul Commit to main (el nombre de la rama aparece en el botón). Es `git commit -m "mensaje"`.

Para que llegue a GitHub todavía falta subirlo con Push origin (lección 36).

Dos funciones que en la consola son más trabajosas:

Commit parcial: si en un archivo hay varios cambios y solo quieres guardar algunos, haz clic en las líneas del panel de diferencias para desmarcarlas. Las que quedan resaltadas en azul entran en el commit; el resto se queda en Changes para otro commit. En la consola se hace con `git add -p`.

Descartar cambios: clic derecho sobre un archivo, Discard Changes. Es como `git restore archivo`, pero con una red de seguridad: Desktop te pide confirmación y manda lo descartado a la papelera, de donde se puede recuperar mientras no la vacíes.

Si trabajas con commits que mencionan issues, escribe `closes #3` en el Summary o en la Description, igual que en la lección 26.

{AVISO}""",
"exercises": [
 mc("En la pestaña Changes de GitHub Desktop, ¿qué campo es obligatorio para poder hacer el commit?",
    ["Summary, el mensaje del commit", "Description", "Ninguno: se puede hacer el commit sin mensaje"], 0),
 mc("Hay dos archivos cambiados (index.html y estilos.css) y dejas marcado solo estilos.css. Esto es lo que harías en consola. ¿Qué muestra al final?",
    ["index.html sigue con cambios sin guardar, y estilos.css ya quedó guardado", "Los dos archivos quedaron guardados", "Un error: no se puede guardar un solo archivo"], 0,
    code="git add estilos.css\ngit commit -q -m \"Cambia el color\"\ngit status -s", out="M index.html", setup=CAMB + IR),
 mc("Un archivo tiene tres cambios, pero solo quieres guardar uno en este commit. ¿Cómo lo haces en GitHub Desktop?",
    ["Haces clic en las líneas del panel de diferencias para desmarcar las que no quieres", "Es imposible: se guarda todo el archivo", "Borras los otros dos cambios a mano"], 0),
 fill("Completa cómo se relaciona Desktop con la consola.",
    "El campo ___ es el mensaje del commit.\nMarcar la casilla de un archivo equivale a git ___ de ese archivo.",
    ["Summary", "add", "push", "Description"], ["Summary", "add"]),
 write("Estás en ~/proyectos/web con dos archivos modificados. Escribe los dos comandos equivalentes a dejar marcados todos los archivos, escribir en Summary: Agrega estilos y pulsar Commit to main.",
    ["git add .\ngit commit -m \"Agrega estilos\"", "git add -A\ngit commit -m \"Agrega estilos\"", "git add --all\ngit commit -m \"Agrega estilos\"",
     "git add index.html estilos.css\ngit commit -m \"Agrega estilos\"", "git add estilos.css index.html\ngit commit -m \"Agrega estilos\""],
    expect=lambda files, out: out == "Agrega estilos", setup=CAMB + IR, probe="git log --format=%s -1; git status -s",
    hint="git add y después git commit con -m."),
]})

# ---------------------------------------------------------------- 35
t35 = tr(TIENDA, ["git switch -c login", 'git commit -q --allow-empty -m "Empieza el login"', "git push -u origin login", "git status -sb"])
LESSONS.append({"id": "git-github-35", "title": "GitHub Desktop: ramas y Pull Requests",
"theory": f"""Las ramas y los Pull Requests (lecciones 16, 17 y 27) también se manejan con botones.

Ver y cambiar de rama: el botón Current Branch, en la barra de arriba, muestra en qué rama estás y, al pulsarlo, la lista de todas. Hacer clic en una rama te cambia a ella, como `git switch`. Los archivos de la carpeta cambian solos, igual que en la consola.

Crear una rama: Current Branch, New Branch. Escribes el nombre (sin espacios), Desktop te pregunta de cuál partir (normalmente `main`) y pulsas Create Branch. Es `git switch -c nombre`. Desde ese momento todos los commits se guardan en la rama nueva.

Subir la rama: una rama nueva solo existe en tu computador. Aparece un botón Publish branch, que la sube a GitHub por primera vez. Equivale a `git push -u origin rama`:

{t35}

(El commit vacío del ejemplo solo sirve para tener algo que mostrar; en tu trabajo real harías cambios en los archivos.) Cuando ya está publicada, el mismo botón pasa a llamarse Push origin.

Abrir el Pull Request: con la rama publicada, abre el menú Branch y elige Create Pull Request. Desktop abre GitHub en tu navegador con el formulario ya apuntando a tu rama; ahí escribes el título y la descripción, y el resto es como en la lección 27 (la revisión y el Merge pull request se hacen en GitHub, no en Desktop).

Unir ramas en tu computador: pasa a la rama que va a recibir los cambios (por ejemplo `main`), pulsa Current Branch, luego Choose a branch to merge into main, elige la rama y pulsa Merge ... into main. Es `git merge`. Si hay conflictos, Desktop te avisa antes de unir (lección 38).

Cuando la rama ya se unió, la puedes borrar: clic derecho sobre ella en la lista, Delete.

{AVISO}""",
"exercises": [
 mc("¿Dónde creas una rama nueva en GitHub Desktop?",
    ["Current Branch, New Branch", "File, New repository", "History, Create branch"], 0),
 mc("¿Qué hace el botón Publish branch?",
    ["Sube la rama a GitHub por primera vez, igual que git push -u origin rama", "Une la rama con main", "Borra la rama de tu computador"], 0),
 mc("Estás en ~/proyectos/tienda. Estos dos comandos equivalen a New Branch y Publish branch. ¿Qué muestra la última línea?",
    ["La rama login enlazada con origin/login", "La rama main sin cambios", "Un error, porque falta el Pull Request"], 0,
    code="git switch -c login\ngit push -u origin login\ngit status -sb", has=["## login...origin/login"], setup=TIENDA),
 fill("Completa cómo unir ramas, en Desktop y en la consola.",
    "En Desktop eliges Choose a branch to ___ into main.\nEn la consola, para estar en main primero escribes git ___ main.",
    ["merge", "switch", "push", "branch"], ["merge", "switch"]),
 write("Estás en ~/proyectos/tienda. Escribe los dos comandos equivalentes a crear la rama login con New Branch y subirla con Publish branch.",
    ["git switch -c login\ngit push -u origin login", "git switch --create login\ngit push -u origin login",
     "git checkout -b login\ngit push -u origin login", "git switch -c login\ngit push --set-upstream origin login"],
    expect=lambda files, out: out == "## login...origin/login", setup=TIENDA, probe="git status -sb",
    hint="Crear y cambiar de rama, y luego subirla con seguimiento."),
]})

# ---------------------------------------------------------------- 36
LESSONS.append({"id": "git-github-36", "title": "GitHub Desktop: push, pull y sincronizar",
"theory": f"""Sincronizar es mantener tu copia y la de GitHub al día. En GitHub Desktop se hace con un único botón grande, en el centro de la barra de arriba, que cambia de nombre según la situación. Léelo siempre: te dice lo que va a pasar.

Fetch origin: no hay nada nuevo que hacer, o aún no sabe si hay novedades. Al pulsarlo, Desktop pregunta a GitHub si hay commits nuevos, sin tocar tus archivos. Es `git fetch`. Desktop también lo revisa por su cuenta cada cierto tiempo.
Pull origin: en GitHub hay commits que tú no tienes. Al pulsarlo se descargan y se unen con tu rama. Es `git pull`. Hay una variante, Pull origin with rebase, para quien prefiera ese método.
Push origin: tienes commits locales que GitHub no tiene. Al pulsarlo se suben. Es `git push`. Si hay una flecha con un número, es la cantidad de commits pendientes de subir.
Publish repository o Publish branch: el repositorio o la rama todavía no existe en GitHub. Es el primer `git push -u origin ...`.
Force push origin: aparece tras cambiar la historia que ya estaba en GitHub (por ejemplo con rebase). Es un push forzado que sobrescribe lo remoto: úsalo solo si sabes bien por qué.

Un ritmo sano de trabajo:

1. Al empezar: pulsa Fetch origin y, si el botón cambia a Pull origin, púlsalo.
2. Trabaja y haz commits (lección 34).
3. Al terminar: pulsa Push origin.

Esto es lo mismo que el hábito de la lección 23: `git pull` antes de trabajar y `git push` al terminar. Si Desktop avisa de conflictos al hacer pull, se resuelven como en la lección 38.

Un detalle: pull baja las novedades a tu computador, pero no sube nada. Para actualizar GitHub con tus commits hay que pulsar Push origin.

{AVISO}""",
"exercises": [
 mc("En la barra de GitHub Desktop aparece el botón Pull origin. ¿Qué significa?",
    ["Que en GitHub hay commits nuevos que todavía no tienes", "Que tienes commits sin subir", "Que el repositorio es nuevo"], 0),
 mc("¿Cuándo aparece el botón Push origin?",
    ["Cuando tienes commits locales que GitHub todavía no tiene", "Cuando alguien más subió cambios", "Cuando no hay conexión a internet"], 0),
 mc("Estás en ~/proyectos/tienda y alguien subió un commit a GitHub. Haces lo equivalente a Pull origin. ¿Cuál es el último mensaje de tu historial?",
    ["Agrega contacto, el commit que llegó de GitHub", "Primer commit", "Ninguno: pull no cambia el historial"], 0,
    code="git pull -q\ngit log --format=%s -1", out="Agrega contacto",
    setup=TIENDA + "\n" + gh_otra("ana", "tienda", "<p>Contacto</p>", "Agrega contacto")),
 order("Ordena un buen ritmo de trabajo con GitHub Desktop.",
    ["Pulsar Fetch origin al empezar", "Pulsar Pull origin si hay novedades", "Trabajar y hacer commits", "Pulsar Push origin al terminar"]),
 write("Estás en ~/proyectos/tienda. Escribe el comando equivalente al botón Fetch origin: descarga las novedades de origin sin tocar tus archivos.",
    ["git fetch", "git fetch origin"],
    expect=lambda files, out: out == "## main...origin/main [behind 1]",
    setup=TIENDA + "\n" + gh_otra("ana", "tienda", "<p>Contacto</p>", "Agrega contacto"), probe="git status -sb",
    hint="Es una sola palabra después de git."),
]})

# ---------------------------------------------------------------- 37
H37 = REPO2 + IR
t37 = tr(H37, ["git log --oneline", "git reset HEAD~1", "git status -s"])
LESSONS.append({"id": "git-github-37", "title": "GitHub Desktop: historial y deshacer cambios",
"theory": f"""La pestaña History, junto a Changes, es el `git log` de GitHub Desktop: lista los commits del más reciente al más antiguo, con su mensaje, su autor y su fecha. Al hacer clic en uno ves qué archivos tocó y sus diferencias, como `git show`. También puedes ver el historial de una rama distinta eligiéndola primero.

Para deshacer, según el caso (las mismas ideas de la lección 15):

Descartar cambios sin guardar: en Changes, clic derecho sobre el archivo, Discard Changes. Es `git restore archivo`. Desktop pide confirmación y manda lo descartado a la papelera.

Deshacer el último commit que aún no subiste: es la acción Undo. El commit desaparece del historial y sus cambios vuelven a tus archivos como cambios sin guardar, listos para corregirlos y volver a guardar. Equivale a `git reset HEAD~1`:

{t37}

Desktop solo permite deshacer commits que todavía no están en GitHub.

Volver a un commit anterior: clic derecho sobre el commit en History, Reset to Commit. Quita los commits posteriores y deja sus cambios en tus archivos. También solo hasta el último commit subido.

Deshacer un commit que ya subiste: clic derecho, Revert Changes in Commit. Crea un commit nuevo que invierte los cambios de aquel. Es `git revert` y es la opción segura para commits compartidos, porque no reescribe la historia.

Otras opciones del mismo menú: Amend (corregir el mensaje o agregar cambios al último commit), Cherry-pick (copiar un commit a otra rama), Squash (juntar varios commits en uno) y Create Branch from Commit (nacer una rama desde un commit viejo).

Regla de la lección 15 que sigue valiendo: no reescribas commits que ya están en GitHub y que otras personas pueden haber usado.

{AVISO}""",
"exercises": [
 mc("¿Qué pestaña de GitHub Desktop muestra la lista de commits del repositorio?",
    ["History", "Changes", "Current Repository"], 0),
 mc("El commit ya está en GitHub y quieres deshacerlo sin reescribir la historia compartida. ¿Qué eliges en GitHub Desktop?",
    ["Revert Changes in Commit, que crea un commit nuevo que lo invierte", "Undo, que borra el commit", "Discard Changes"], 0),
 mc("Estás en ~/proyectos/web con dos commits. Este comando equivale a Undo sobre el último commit. ¿Qué pasa con sus cambios?",
    ["Quedan en la carpeta como cambios sin guardar", "Se pierden para siempre", "Quedan guardados en otra rama"], 0,
    code="git reset HEAD~1\ngit status -s", has=["\n M index.html"], setup=H37),
 fill("Relaciona cada acción de Desktop con su comando de consola.",
    "Revert Changes in Commit equivale a git ___.\nDiscard Changes sobre un archivo equivale a git ___.",
    ["revert", "restore", "push", "stash"], ["revert", "restore"]),
 write("Estás en ~/proyectos/web con index.html modificado y sin guardar. Escribe el comando equivalente a Discard Changes sobre index.html.",
    ["git restore index.html"],
    expect=lambda files, out: out == "", setup=REPO + "\necho \"<h1>Cambio</h1>\" > index.html" + IR, probe="git status -s",
    hint="Es el comando de la lección 15 para descartar cambios de un archivo."),
]})

# ---------------------------------------------------------------- 38
CONF0 = (REPO + "\ngit switch -q -c saludo\necho \"<h1>Hola Luis</h1>\" > index.html\ngit commit -q -am \"Saluda a Luis\"\n"
         "git switch -q main\necho \"<h1>Hola Ana</h1>\" > index.html\ngit commit -q -am \"Saluda a Ana\"")
CONF = CONF0 + "\ngit merge saludo >/dev/null 2>&1 || true"
MARCAS = "<<<<<<< HEAD\n<h1>Hola Ana</h1>\n=======\n<h1>Hola Luis</h1>\n>>>>>>> saludo"
RES = "<h1>Hola a todos</h1>"
LESSONS.append({"id": "git-github-38", "title": "GitHub Desktop: resolver conflictos con la interfaz",
"theory": f"""Un conflicto (lección 18) ocurre en Desktop igual que en la consola: al hacer Pull origin o al unir ramas con Merge, dos ramas cambiaron la misma parte de un archivo. Lo que cambia es cómo te lo muestran.

Antes de unir, si Desktop detecta que habrá conflictos, lo avisa por encima del botón de merge. Si igual lo haces (o el conflicto aparece en un pull), se abre una ventana con la lista de los archivos en conflicto y cuántos conflictos tiene cada uno. Desktop no tiene su propio editor de conflictos: te manda a tu editor de código. Esa lista tiene una opción para abrir cada archivo en tu editor (el que elegiste en las opciones de Desktop, por ejemplo Visual Studio Code).

Dentro del editor ves las mismas marcas de siempre:

{MARCAS}

Tu tarea es la de la lección 18: decidir qué queda, borrar las tres líneas de marcas y guardar el archivo. Al volver a Desktop, la ventana se actualiza y el número de conflictos baja a medida que resuelves. Cuando ya no queda ninguno, aparece el botón Commit merge, que guarda el commit de unión. Eso equivale a `git add` del archivo y `git commit`.

Si te asustas, hay un botón Abort merge que cancela todo y deja el repositorio como estaba antes. Es `git merge --abort`. Puedes usarlo en cualquier momento; si ya habías resuelto algo, Desktop te pide confirmar que lo vas a perder.

Para escoger entre una versión u otra sin tocar el texto, algunos conflictos ofrecen opciones rápidas para quedarte con la tuya o con la de la otra rama, pero en archivos de texto lo normal es abrirlos en el editor.

El resultado final es idéntico al de la consola. Usa la que te resulte más cómoda.

{AVISO}""",
"exercises": [
 mc("Abres en tu editor un archivo en conflicto y ves estas marcas. ¿Qué debes hacer?",
    ["Elegir qué versión queda (o mezclarlas), borrar las marcas y guardar", "Dejar las marcas, porque Git las necesita", "Borrar el archivo"], 0, code=MARCAS),
 mc("Estás en ~/proyectos/web, en medio de un merge con conflicto. Este comando equivale al botón Abort merge. ¿Cómo queda el repositorio?",
    ["Limpio, sin conflictos y como antes de empezar el merge", "Con el conflicto resuelto a favor de tu rama", "Con el archivo borrado"], 0,
    code="git merge --abort\ngit status -s", out="", setup=CONF + IR),
 fill("Relaciona cada botón de Desktop con su comando de consola.",
    "Abort merge equivale a git merge ___.\nCommit merge equivale a git ___ (después de git add).",
    ["--abort", "commit", "push", "--continue"], ["--abort", "commit"]),
 order("Ordena los pasos para resolver un conflicto en GitHub Desktop.",
    ["Hacer el merge o el pull y ver la ventana de conflictos", "Abrir cada archivo en conflicto en tu editor",
     "Elegir qué queda, borrar las marcas y guardar", "Pulsar Commit merge"]),
 write("Estás en medio de un merge con conflicto y ya dejaste index.html como querías. Escribe los dos comandos equivalentes a marcarlo como resuelto y pulsar Commit merge (acepta el mensaje automático con --no-edit).",
    ["git add index.html\ngit commit --no-edit", "git add .\ngit commit --no-edit", "git add -A\ngit commit --no-edit", "git add --all\ngit commit --no-edit"],
    expect=lambda files, out: out == "Merge branch 'saludo'", setup=CONF + IR + f"\necho \"{RES}\" > index.html",
    probe="git log --format=%s -1; git status -s", hint="Primero git add del archivo, después git commit --no-edit."),
]})

# ---------------------------------------------------------------- 39
CL = REPO + "\necho a >> index.html\ngit commit -q -am \"Agrega el login (#2)\"\necho b >> index.html\ngit commit -q -am \"Corrige el menú, closes #3\"\necho c >> index.html\ngit commit -q -am \"Cambia los colores\"" + IR
LESSONS.append({"id": "git-github-39", "title": "Cuándo usar la consola y cuándo GitHub Desktop",
"theory": """No tienes que elegir una para siempre. Las dos usan el mismo Git por debajo y trabajan sobre las mismas carpetas: lo que haces en una lo ves en la otra. Puedes empezar un cambio en Desktop y terminarlo en la consola.

GitHub Desktop es mejor cuando:

Quieres ver los cambios antes de guardar. Las diferencias en color de la pestaña Changes son más claras que un `git diff`.
Haces commits parciales: elegir líneas con un clic es más cómodo que `git add -p`.
Estás aprendiendo y te ayuda ver las ramas y el historial de forma gráfica.
Quieres evitar errores de tecleo: no puedes escribir mal un nombre de rama.
Haces las tareas del día a día: clonar, commit, push, pull y cambiar de rama.

La consola es mejor cuando:

Necesitas algo que Desktop no ofrece: buscar en el historial (`git log --grep`), `git stash` a fondo, rebase interactivo, `git bisect` para encontrar un error, limpiar el historial.
Trabajas en un servidor o en una máquina sin pantalla, por ejemplo por SSH.
Quieres automatizar con scripts y repetir una secuencia de comandos.
Necesitas entender exactamente qué hace cada paso (la consola no oculta nada).
Algo falla y quieres leer el mensaje de error completo de Git.

Una combinación frecuente: Desktop para el trabajo diario y la consola para lo especial. Si en Desktop aparece un error que no entiendes, abre la carpeta en la consola (en Desktop hay una opción para abrir el repositorio en tu consola, en el menú Repository) y mira `git status`.

Lo más importante es que las ideas son las mismas: commits, ramas, merge, remotos, Pull Requests. Si las entiendes, puedes usar cualquier herramienta, incluidos los editores de código, que casi todos traen Git integrado.

Y para trabajar en equipo recuerda lo de este bloque: ramas pequeñas, Pull Requests con revisión, issues para las tareas, nada de secretos en el repositorio y una licencia clara.""",
"exercises": [
 mc("Quieres guardar solo algunas líneas de un archivo en un commit, sin teclear comandos. ¿Qué te conviene?",
    ["GitHub Desktop, haciendo clic en las líneas del panel de diferencias", "Solo se puede con la consola, no con Desktop", "No se puede hacer nunca"], 0),
 mc("Necesitas trabajar con Git en un servidor remoto al que entras por SSH, sin pantalla gráfica. ¿Qué usas?",
    ["La consola", "GitHub Desktop", "Ninguna de las dos"], 0),
 mc("Haces un cambio en GitHub Desktop y luego escribes git status en la consola, en la misma carpeta. ¿Qué ves?",
    ["Los mismos cambios, porque las dos herramientas trabajan sobre el mismo repositorio", "Nada, porque son repositorios distintos", "Un error de Git"], 0),
 fill("Completa las frases.",
    "Para buscar en el historial por el texto del mensaje conviene la ___.\nPara ver los cambios en colores antes de guardar conviene GitHub ___.",
    ["consola", "Desktop", "Actions", "Issues"], ["consola", "Desktop"]),
 write("Estás en ~/proyectos/web. Escribe el comando que cuenta cuántos commits del historial tienen la palabra closes en su mensaje.",
    ["git log --oneline --grep=closes | wc -l", "git log --oneline --grep=\"closes\" | wc -l", "git log --oneline --grep closes | wc -l",
     "git log --grep=closes --oneline | wc -l", "git log --grep=\"closes\" --oneline | wc -l"],
    expect=lambda files, out: out == "1", setup=CL, tests=[T("1")],
    hint="git log --oneline --grep=palabra, y cuenta las líneas con wc -l."),
]})

# ---------------------------------------------------------------- 40
VACIO = gh_repo("ana", "web", con_commit=False)
t40a = tr(VACIO + "\ncd ~/proyectos/web", ['echo "# Mi tienda" > README.md', 'echo ".env" > .gitignore', "git init", "git add .",
          'git commit -q -m "Primer commit"', "git remote add origin https://github.com/ana/web.git", "git push -u origin main"])
t40b = tr(VACIO + "\ncd ~/proyectos/web\ngit init -q\necho '# Mi tienda' > README.md\ngit add .\ngit commit -q -m 'Primer commit'\ngit remote add origin https://github.com/ana/web.git\ngit push -q -u origin main",
          ["git switch -c mejora-readme", 'echo "Hecho con Git y GitHub." >> README.md', 'git commit -q -am "Mejora el README"', "git push -u origin mejora-readme",
           ("En GitHub: abres el Pull Request, lo revisas y pulsas Merge pull request", gh_merge_pr("ana", "web", "mejora-readme")),
           "git switch main", "git pull", "git branch -d mejora-readme", "git log --oneline"])
FIN = (VACIO + "\ncd ~/proyectos/web\ngit init -q\necho '# Mi tienda' > README.md\ngit add .\ngit commit -q -m 'Primer commit'\ngit remote add origin https://github.com/ana/web.git\n"
       "git push -q -u origin main\ngit switch -q -c mejora-readme\necho 'Hecho con Git y GitHub.' >> README.md\ngit commit -q -am \"Mejora el README\"\n"
       "git push -q -u origin mejora-readme\n" + gh_merge_pr("ana", "web", "mejora-readme"))
LESSONS.append({"id": "git-github-40", "title": "Mini-proyecto: sube tu proyecto a GitHub y colabora con un Pull Request",
"theory": f"""Es hora de unir todo el curso. Vas a llevar un proyecto tuyo desde una carpeta en tu computador hasta GitHub, y a cambiarlo con una rama y un Pull Request, como se trabaja de verdad en equipo.

Elige un proyecto pequeño: la carpeta `web` de las lecciones (con `index.html` y `estilos.css`) o cualquier cosa tuya.

Parte 1: preparar y subir tu proyecto.

1. En la carpeta, crea un `README.md` con el nombre del proyecto y una frase (lección 25). Crea un `.gitignore` con lo que no debe subirse (lección 14 y 30).
2. Inicia el repositorio, prepara los archivos y haz el primer commit (lecciones 11 y 12).
3. En GitHub, crea un repositorio vacío con el mismo nombre (lección 22). Elige público o privado.
4. Conecta y sube (lecciones 22 y 24; usa HTTPS con el administrador de credenciales, o SSH si ya lo configuraste):

{t40a}

Parte 2: un cambio con rama y Pull Request (lección 27).

1. Crea una rama, haz un cambio y súbela.
2. En GitHub, abre el Pull Request desde esa rama hacia `main`, con un título claro y una descripción. Si tienes un issue de esta tarea (lección 26), escribe `Closes #1`.
3. Revisa la pestaña Files changed y pulsa Merge pull request. Borra la rama.
4. De vuelta en la consola, actualiza `main` y limpia:

{t40b}

El `# En GitHub` es lo único que haces fuera de la consola: el resto es lo que ya sabes.

Para cerrar con broche de oro, haz uno o más de estos retos opcionales:

Agrega una licencia (lección 29) y una etiqueta `v1.0` (lección 20), y súbela con `git push origin v1.0`.
Crea un workflow de GitHub Actions sencillo (lección 31).
Pídele a una persona que haga un fork, cambie algo y te envíe un Pull Request (lección 28).
Repite una parte del proyecto usando GitHub Desktop (lecciones 32 a 38).

Cuando termines, comparte el enlace de tu repositorio: ya tienes un proyecto real en tu portafolio.""",
"exercises": [
 mc("Vas a subir un proyecto que ya tienes en tu computador. ¿Por qué se crea el repositorio de GitHub vacío, sin README ni licencia?",
    ["Para que no tenga commits propios que choquen con los de tu proyecto local", "Porque GitHub no permite crear README al inicio", "Porque un repositorio vacío es más rápido"], 0),
 mc("Estás en ~/proyectos/web, que no es repositorio, y ya creaste ana/web vacío en GitHub. ¿Qué muestra la última línea de este código?",
    ["La rama main enlazada con origin/main", "Un error, porque falta crear la rama", "Nada: el comando no muestra información"], 0,
    code="git init\ngit add .\ngit commit -m \"Primer commit\"\ngit remote add origin https://github.com/ana/web.git\ngit push -u origin main\ngit status -sb",
    has=["## main...origin/main"], setup=VACIO + "\ncd ~/proyectos/web"),
 fill("Estás en ~/proyectos/web, que ya está en GitHub. Crea una rama de trabajo y súbela con seguimiento.",
    "git ___ -c mejora-readme\n(haces un cambio y un commit)\ngit ___ -u origin mejora-readme",
    ["switch", "push", "pull", "merge"], ["switch", "push"]),
 order("Ordena el flujo completo del mini-proyecto.",
    ["Crear README.md y .gitignore, y hacer el primer commit", "Crear en GitHub un repositorio vacío", "Conectar origin y subir main con git push -u",
     "Crear una rama, hacer un cambio y subirla", "Abrir el Pull Request en GitHub y unirlo", "Volver a main, hacer git pull y borrar la rama"]),
 write("El Pull Request ya se unió en GitHub. Estás en ~/proyectos/web, en la rama mejora-readme. Escribe los tres comandos para volver a main, traer lo nuevo y borrar la rama local.",
    ["git switch main\ngit pull\ngit branch -d mejora-readme", "git checkout main\ngit pull\ngit branch -d mejora-readme"],
    expect=lambda files, out: out == "* main\nMerge pull request #1 from ana/mejora-readme", setup=FIN,
    probe="git branch; git log --format=%s -1", hint="Cambia de rama, haz pull y borra la rama con -d."),
]})

guardar(LESSONS, 32)
