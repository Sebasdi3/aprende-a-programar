"""Git, GitHub y consola, lecciones 21 a 26 (Bloque C: GitHub, primera parte).
Uso: python3 bloque_c1.py ../../assets/content/git-github

GitHub se simula con repositorios remotos locales detrás de la URL
https://github.com/ (ver comun.py): los comandos se ejecutan de verdad.
"""
from comun import *

LESSONS = []
WEB = "cd proyectos/web"
IR = "\ncd ~/proyectos/web"
NOTA_PROGRESO = ("Tu consola mostrará además unas líneas de progreso (por ejemplo `Enumerating objects` y "
                 "`Counting objects`). Aquí las omitimos para que se vea lo importante.")

# ---------------------------------------------------------------- 21
LESSONS.append({"id": "git-github-21", "title": "Qué es GitHub y cómo crear una cuenta",
"theory": """Git guarda la historia de tu proyecto en tu computador. GitHub es un sitio web donde puedes guardar copias de tus repositorios de Git en internet. Son cosas distintas: Git es la herramienta y GitHub es un servicio que usa esa herramienta. Existen otros servicios parecidos (GitLab, Bitbucket) y todos funcionan con los mismos comandos de Git.

Para qué sirve GitHub:

Copia de seguridad: si tu computador falla, tu proyecto sigue en internet.
Compartir: cualquiera con el enlace puede ver un proyecto público.
Colaborar: varias personas trabajan en el mismo proyecto con ramas, issues y pull requests (los verás en este bloque).
Portafolio: tu perfil muestra lo que has construido.

Para crear una cuenta:

1. Entra a github.com y elige Sign up.
2. Escribe tu correo, una contraseña y un nombre de usuario. El usuario aparecerá en las direcciones de tus proyectos (github.com/usuario/proyecto), así que elige uno que no te dé pena enseñar en una hoja de vida.
3. Verifica tu correo con el código que te envían.
4. Activa la verificación en dos pasos desde la configuración de seguridad de tu cuenta. GitHub la pide a quienes contribuyen código y protege tu cuenta si alguien descubre tu contraseña.

El plan gratuito (Free) alcanza para todo este curso: permite repositorios públicos y privados.

Un detalle importante: usa en Git (`git config --global user.email`, lección 10) el mismo correo de tu cuenta. Así GitHub reconoce que tus commits son tuyos y los muestra en tu perfil. Si prefieres no mostrar tu correo, en la configuración de GitHub hay una opción para usar un correo privado de GitHub en su lugar.

Las pantallas de GitHub cambian de vez en cuando: los nombres de los botones pueden variar un poco, pero los pasos son los mismos.""",
"exercises": [
 mc("¿Cuál es la diferencia entre Git y GitHub?",
    ["Git es la herramienta que guarda el historial en tu computador y GitHub es un sitio web que aloja repositorios de Git", "Git es un sitio web y GitHub es un programa de la consola", "Son dos nombres del mismo programa"], 0),
 mc("¿Por qué conviene usar en Git el mismo correo de tu cuenta de GitHub?",
    ["Para que GitHub reconozca tus commits como tuyos", "Para que Git funcione sin internet", "Porque GitHub borra los commits de otros correos"], 0),
 fill("Completa las frases.",
    "GitHub guarda ___ de Git en internet.\nTu nombre de ___ aparece en la dirección de tus proyectos.",
    ["repositorios", "usuario", "commits", "contraseña"], ["repositorios", "usuario"]),
 order("Ordena los pasos para crear tu cuenta de GitHub.",
    ["Entrar a github.com y elegir Sign up", "Escribir correo, contraseña y nombre de usuario", "Verificar el correo con el código que llega", "Activar la verificación en dos pasos"]),
 write("Escribe el comando que configura en Git el correo ana@correo.com (el mismo de tu cuenta de GitHub) para todos tus repositorios.",
    ["git config --global user.email \"ana@correo.com\"", "git config --global user.email ana@correo.com"],
    expect=lambda files, out: out == "ana@correo.com", probe="git config --global user.email",
    hint="Es el mismo comando de la lección 10."),
]})

# ---------------------------------------------------------------- 22
VACIO = gh_repo("ana", "web", con_commit=False) + "\n" + REPO
t22 = tr(VACIO + IR, ["git remote add origin https://github.com/ana/web.git", "git remote -v",
                      "git branch -M main", "git push -u origin main", "git status -sb"])
LESSONS.append({"id": "git-github-22", "title": "Crear un repositorio en GitHub: público y privado",
"theory": f"""Un repositorio de GitHub es la copia de tu proyecto que vive en internet. Se llama remoto, para distinguirlo del repositorio local de tu computador.

Para crearlo, en GitHub pulsa el botón `+` de la parte de arriba y elige New repository. El formulario pide:

Repository name: el nombre, sin espacios (usa guiones: `mi-tienda`). Debe ser único en tu cuenta.
Description: una frase que explique de qué trata (opcional).
Public o Private: en uno público cualquiera puede ver el código; en uno privado solo lo ves tú y las personas que invites. Aunque sea público, solo quien tenga permiso puede cambiarlo. Puedes cambiar esto después en la configuración del repositorio.
Add a README file, `.gitignore` y License: opciones para crear esos archivos de una vez.

Si ya tienes un proyecto en tu computador, crea el repositorio vacío (sin README ni licencia): así no tendrá commits propios que choquen con los tuyos. GitHub muestra entonces tres comandos para conectar tu proyecto, que son los que usarás siempre:

{t22}

`git remote add origin URL` guarda la dirección del repositorio remoto con el apodo `origin` (es el apodo habitual).
`git remote -v` lista los remotos que tiene el repositorio.
`git branch -M main` asegura que tu rama principal se llame `main`.
`git push -u origin main` sube la rama `main` a `origin`. La opción `-u` deja anotado el seguimiento (`main` con `origin/main`), así que desde entonces basta escribir `git push` y `git pull`. Fíjate en el `git status -sb`: la línea `## main...origin/main` confirma que quedaron enlazadas.

{NOTA_PROGRESO}

Si el repositorio se llama distinto en tu cuenta, cambia la dirección: siempre es `https://github.com/TU-USUARIO/NOMBRE.git`.""",
"exercises": [
 mc("¿Qué diferencia hay entre un repositorio público y uno privado?",
    ["En el público cualquiera puede ver el código y en el privado solo quienes invites", "El privado no puede tener commits", "El público se borra a los 30 días"], 0),
 mc("Estás en ~/proyectos/web (repositorio con un commit). ¿Qué muestra este código?",
    ["origin queda asociado a la dirección del repositorio de GitHub, para bajar (fetch) y para subir (push)", "Un error: falta hacer push", "Nada: el comando no muestra información"], 0,
    code="git remote add origin https://github.com/ana/web.git\ngit remote -v",
    out="origin\thttps://github.com/ana/web.git (fetch)\norigin\thttps://github.com/ana/web.git (push)", setup=VACIO + IR),
 fill("Conecta tu repositorio con GitHub y sube main dejando el seguimiento configurado.",
    "git remote ___ origin https://github.com/ana/web.git\ngit push ___ origin main",
    ["add", "-u", "remove", "-f"], ["add", "-u"], has=["main -> main", "set up to track"], setup=VACIO + IR),
 order("Estás en ~/proyectos/web. Ordena los pasos: conecta origin, sube main con seguimiento y comprueba con el estado corto que quedó enlazada.",
    ["git remote add origin https://github.com/ana/web.git", "git push -q -u origin main", "git status -sb"],
    out="## main...origin/main", setup=VACIO + IR),
 write("Estás en ~/proyectos/web (repositorio con un commit). Acabas de crear en GitHub el repositorio vacío ana/web. Escribe los dos comandos que lo conectan como origin y suben main dejando el seguimiento configurado.",
    ["git remote add origin https://github.com/ana/web.git\ngit push -u origin main",
     "git remote add origin https://github.com/ana/web.git\ngit push --set-upstream origin main"],
    expect=lambda files, out: out == "## main...origin/main\nhttps://github.com/ana/web.git",
    setup=VACIO + IR, probe="git status -sb; git remote get-url origin",
    hint="Primero git remote add origin con la dirección; después git push con -u."),
]})

# ---------------------------------------------------------------- 23
t23a = tr(gh_repo("ana", "tienda") + "\ncd ~/proyectos", ["git clone https://github.com/ana/tienda.git", "cd tienda", "git remote -v", "git status -sb"])
t23b = tr(TIENDA + "\necho '<p>Ofertas</p>' >> index.html\ngit commit -q -am \"Agrega ofertas\"", ["git status -sb", "git push", "git status -sb"])
t23c = tr(TIENDA + "\n" + gh_otra("ana", "tienda", "<p>Contacto</p>", "Agrega contacto"), ["git fetch", "git status -sb", "git pull", "git log --oneline"])
LESSONS.append({"id": "git-github-23", "title": "clone, remote, push, pull y fetch",
"theory": f"""Cinco comandos te permiten llevar y traer proyectos entre tu computador y GitHub.

`git clone URL` descarga una copia completa de un repositorio de GitHub (con todo su historial) en una carpeta nueva, y deja configurado `origin` apuntando a él. Se hace una sola vez por computador.

{t23a}

Ahora trabajas con dos copias: la tuya (local) y la de GitHub (remota). Git recuerda cómo va la remota en una rama de solo lectura llamada `origin/main`.

`git push` sube a GitHub los commits que tienes y GitHub todavía no:

{t23b}

`git status -sb` muestra la rama con su estado respecto a la remota: `[ahead 1]` significa "tienes 1 commit que no has subido". Después del push desaparece.

Cuando otra persona (o tú desde otro computador) sube commits, tu copia no se entera sola. Hay dos formas de actualizarla:

`git fetch` descarga las novedades pero no toca tus archivos. Es seguro: solo te informa.
`git pull` hace fetch y además une los cambios con tu rama (equivale a `git fetch` seguido de `git merge`).

{t23c}

Tras el `fetch`, el estado dice `[behind 1]`: GitHub tiene un commit que tú no. El `pull` lo trae y avanza tu rama.

Hábito sano: haz `git pull` antes de empezar a trabajar y `git push` al terminar. Si hay conflicto al hacer pull, se resuelve igual que en la lección 18.

{NOTA_PROGRESO}""",
"exercises": [
 mc("¿Cuál es la diferencia entre git fetch y git pull?",
    ["fetch solo descarga las novedades; pull las descarga y además las une con tu rama", "fetch sube tus commits y pull los baja", "No hay diferencia"], 0),
 mc("Estás en ~/proyectos/tienda y alguien subió un commit a GitHub. ¿Qué muestra al final este código?",
    ["Que tu rama main va un commit por detrás de origin/main", "Que tu rama tiene un commit sin subir", "Un error, porque fetch no se puede usar con main"], 0,
    code="git fetch -q\ngit status -sb", out="## main...origin/main [behind 1]",
    setup=TIENDA + "\n" + gh_otra("ana", "tienda", "<p>Contacto</p>", "Agrega contacto")),
 fill("Estás en ~/proyectos. Descarga el repositorio ana/tienda de GitHub, entra en él y lista sus remotos.",
    "git ___ https://github.com/ana/tienda.git\ncd tienda\ngit ___ -v",
    ["clone", "remote", "pull", "push"], ["clone", "remote"],
    has=["origin\thttps://github.com/ana/tienda.git (fetch)"],
    setup=gh_repo("ana", "tienda") + "\ncd ~/proyectos"),
 order("Estás en ~/proyectos/tienda con index.html modificado. Ordena los pasos: prepara todo, guarda el commit, súbelo a GitHub y comprueba el estado.",
    ["git add .", "git commit -q -m \"Agrega ofertas\"", "git push -q", "git status -sb"],
    out="## main...origin/main", setup=TIENDA + "\necho '<p>Ofertas</p>' >> index.html"),
 write("Estás en ~/proyectos/tienda y alguien subió un cambio a GitHub. Escribe el comando que descarga ese cambio y lo une con tu rama main en un solo paso.",
    ["git pull", "git pull origin main"],
    expect=lambda files, out: out == "Agrega contacto\n## main...origin/main",
    setup=TIENDA + "\n" + gh_otra("ana", "tienda", "<p>Contacto</p>", "Agrega contacto"),
    probe="git log --format=%s -1; git status -sb", hint="Una sola palabra después de git."),
]})

# ---------------------------------------------------------------- 24
KEYS = "mkdir -p ~/.ssh\nssh-keygen -q -t ed25519 -C \"ana@correo.com\" -f ~/.ssh/id_ed25519 -N \"\""
t24a = tr(KEYS + "\ncd ~", ["ls .ssh", "cut -d' ' -f1,3 .ssh/id_ed25519.pub", "head -n 1 .ssh/id_ed25519"])
t24b = tr(TIENDA, ["git remote -v", "git remote set-url origin git@github.com:ana/tienda.git", "git remote -v"])
LESSONS.append({"id": "git-github-24", "title": "Autenticación: HTTPS con token y llaves SSH",
"theory": f"""GitHub necesita saber que eres tú quien sube cambios a tus repositorios. Ya no acepta la contraseña de tu cuenta en la consola. Hay dos caminos.

Camino 1: HTTPS (direcciones que empiezan con `https://`). Es el más fácil.

Git para Windows trae el Git Credential Manager. La primera vez que haces `git push`, se abre una ventana del navegador para iniciar sesión en GitHub, y las credenciales quedan guardadas. Si en cambio la consola te pide una contraseña, no uses la de tu cuenta: usa un token de acceso personal. Para crear uno: en GitHub, tu foto de perfil, Settings, Developer settings, Personal access tokens, Fine-grained tokens, Generate new token. Elige solo el repositorio que necesitas, el permiso Contents con acceso de lectura y escritura, y una fecha de vencimiento. GitHub te muestra el token una sola vez: cópialo y pégalo cuando la consola pida la contraseña.

Un token funciona como una contraseña: quien lo tenga puede actuar en tu nombre. Nunca lo escribas en el código ni lo compartas. Si se filtra, revócalo en la misma pantalla.

Camino 2: SSH (direcciones que empiezan con `git@github.com:`). Usa un par de llaves: una privada que se queda en tu computador y una pública que le das a GitHub. Después no tendrás que escribir nada para subir cambios.

1. Crea el par de llaves (pulsa Enter para aceptar la carpeta que propone; la contraseña de la llave es opcional pero recomendable):

```
$ ssh-keygen -t ed25519 -C "ana@correo.com"
Generating public/private ed25519 key pair.
Enter file in which to save the key (/c/Users/ana/.ssh/id_ed25519):
Enter passphrase (empty for no passphrase):
Enter same passphrase again:
Your identification has been saved in /c/Users/ana/.ssh/id_ed25519
Your public key has been saved in /c/Users/ana/.ssh/id_ed25519.pub
```

2. Mira qué se creó:

{t24a}

`id_ed25519` es la llave privada: no la compartas con nadie, ni la subas a ningún repositorio. `id_ed25519.pub` es la pública, y es la única que se entrega.

3. Copia el contenido de la pública (`cat .ssh/id_ed25519.pub`) y pégalo en GitHub: Settings, SSH and GPG keys, New SSH key.
4. Comprueba que funciona con `ssh -T git@github.com`. Si todo está bien responde algo como: Hi ana! You've successfully authenticated, but GitHub does not provide shell access.

Un repositorio clonado por HTTPS se puede pasar a SSH cambiando la dirección de `origin`:

{t24b}

Cuál elegir: HTTPS con el administrador de credenciales es lo más sencillo para empezar. SSH es muy cómodo si trabajas mucho desde la consola.""",
"exercises": [
 mc("De las dos llaves SSH que creaste, ¿cuál se pega en GitHub?",
    ["La pública, id_ed25519.pub", "La privada, id_ed25519", "Las dos, juntas"], 0),
 mc("La consola te pide una contraseña al hacer push por HTTPS. ¿Qué debes escribir?",
    ["Un token de acceso personal (o iniciar sesión por el navegador), no la contraseña de la cuenta", "La contraseña de tu cuenta de GitHub", "El nombre del repositorio"], 0),
 mc("Ya creaste tu par de llaves. ¿Qué muestra este comando desde ~?",
    ["La llave privada id_ed25519 y la pública id_ed25519.pub", "Solo la llave pública", "Nada: las llaves se guardan fuera del computador"], 0,
    code="ls .ssh", out="id_ed25519\nid_ed25519.pub", setup=KEYS + "\ncd ~"),
 fill("Estás en ~/proyectos/tienda, clonado por HTTPS. Cambia la dirección de origin a la versión SSH y compruébalo.",
    "git remote ___ origin git@github.com:ana/tienda.git\ngit remote -v",
    ["set-url", "add", "remove", "rename"], ["set-url"],
    out="origin\tgit@github.com:ana/tienda.git (fetch)\norigin\tgit@github.com:ana/tienda.git (push)", setup=TIENDA),
 write("Estás en ~/proyectos/tienda, clonado por HTTPS. Escribe el comando que cambia la dirección de origin a la versión SSH: git@github.com:ana/tienda.git",
    ["git remote set-url origin git@github.com:ana/tienda.git"],
    expect=lambda files, out: out == "git@github.com:ana/tienda.git", setup=TIENDA,
    probe="git remote get-url origin", hint="git remote set-url, el nombre origin y la nueva dirección."),
]})

# ---------------------------------------------------------------- 25
t25 = tr("cd proyectos/web", ['echo "# Mi tienda" > README.md', 'echo "Vende **ropa** y accesorios." >> README.md',
                              'echo "- Camisetas" >> README.md', 'echo "- Gorras" >> README.md', "cat README.md"])
LESSONS.append({"id": "git-github-25", "title": "README y Markdown",
"theory": f"""El README es el primer archivo que ve la gente al entrar a tu repositorio: GitHub lo muestra debajo de la lista de archivos. Se llama `README.md` y se escribe en Markdown, un formato de texto que usa símbolos sencillos en lugar de botones de formato.

Un buen README responde en pocas líneas: cómo se llama el proyecto, qué hace, cómo se instala o se usa y quién lo hizo (o bajo qué licencia está).

Lo básico de Markdown:

`# Título` es un título grande; `## Subtítulo` uno más pequeño (hasta seis `#`).
`**texto**` pone el texto en negrita y `*texto*` en cursiva.
`- elemento` crea una lista con viñetas; `1. paso` una lista numerada.
`[texto](https://sitio.com)` crea un enlace.
`![descripción](imagen.png)` inserta una imagen.
`` `código` `` muestra código dentro de una línea, y tres comillas invertidas seguidas abren y cierran un bloque de código.
`> texto` marca una cita.
Una línea en blanco separa párrafos.

Puedes escribir un README con tu editor, o desde la consola con lo que ya sabes:

{t25}

En GitHub ese archivo se vería así: "Mi tienda" como título grande, la palabra "ropa" en negrita y una lista de dos viñetas. Mientras escribes, el botón Preview de GitHub te deja ver el resultado antes de guardar.

Recuerda hacer commit y push del README para que aparezca en GitHub. Markdown se usa en muchos más lugares: issues, pull requests y documentación.""",
"exercises": [
 mc("Este texto está en un README.md. ¿Cómo se ve en GitHub?",
    ["Un título grande \"Mi tienda\" y un párrafo con \"ropa\" en negrita y \"accesorios\" en cursiva", "Todo el texto tal cual, con los símbolos # y *", "Solo la palabra ropa"], 0,
    code="# Mi tienda\n\nVende **ropa** y *accesorios*."),
 mc("¿Cuál de estas líneas crea un enlace en Markdown?",
    ["[GitHub](https://github.com)", "(GitHub)[https://github.com]", "<GitHub>(https://github.com)"], 0),
 fill("Completa el Markdown: un título principal y un elemento de lista.",
    "___ Mi proyecto\n\nPasos:\n___ Primer paso", ["#", "-", "**", ">"], ["#", "-"]),
 order("Estás en ~/proyectos/web. Ordena los pasos: crea README.md con un título, agrega una línea de texto y muestra el archivo.",
    ["echo \"# Mi tienda\" > README.md", "echo \"Vende ropa.\" >> README.md", "cat README.md"],
    out="# Mi tienda\nVende ropa.", setup=WEB),
 write("Estás en ~/proyectos/web. Escribe el comando que crea README.md con el título: # Mi tienda (un solo # delante).",
    ["echo \"# Mi tienda\" > README.md"],
    expect=lambda files, out: out == "# Mi tienda", setup=WEB, probe="cat README.md",
    hint="Pon el texto entre comillas para que el # no se tome como comentario."),
]})

# ---------------------------------------------------------------- 26
ISS = REPO + "\necho '<nav></nav>' >> index.html"
t26 = tr(ISS + IR, ['git commit -q -am "Corrige el menú, closes #3"', 'git log --oneline --grep="#3"'])
LESSONS.append({"id": "git-github-26", "title": "Issues: tareas, errores e ideas",
"theory": f"""Un issue es una nota dentro del repositorio para anotar algo pendiente: un error, una idea, una pregunta o una tarea. Está en la pestaña Issues. Cada issue recibe un número (#1, #2, #3…) y se usa en proyectos de una sola persona o de cientos.

Para crear uno: Issues, New issue. Un buen issue tiene:

Un título corto y claro: "El menú no se ve en el celular" y no "Error".
Una descripción: qué pasa, cómo repetirlo y qué esperabas que pasara. Puedes usar Markdown.
Etiquetas (labels): `bug` para errores, `enhancement` para mejoras, `documentation`, `good first issue` para tareas fáciles de empezar.
Asignada (assignee): la persona que se encarga.
Milestone: una meta con fecha a la que pertenece (por ejemplo, la versión 1.0).

La gente comenta en el issue para discutir, y al terminar se cierra. Lo útil es que Git y GitHub se conectan: si en un commit o en la descripción de un Pull Request escribes una palabra clave seguida del número, el issue se cierra solo cuando ese trabajo llega a la rama principal. Las palabras que funcionan son `close`, `closes`, `closed`, `fix`, `fixes`, `fixed`, `resolve`, `resolves` y `resolved`.

{t26}

Con `#3` en el mensaje, GitHub enlaza el commit con el issue 3. Con `closes #3` en un commit (o Pull Request) que llegue a `main`, lo cierra. Si solo escribes `#3` sin palabra clave, el enlace se crea, pero el issue sigue abierto.

`git log --grep="texto"` filtra el historial por el texto del mensaje: aquí encuentra el commit que menciona el issue 3.

Consejo: un issue por tema y un commit o Pull Request por issue. Así el historial cuenta qué se hizo y por qué.""",
"exercises": [
 mc("¿Para qué sirven los issues de GitHub?",
    ["Para anotar errores, ideas y tareas pendientes del proyecto y conversar sobre ellos", "Para subir archivos grandes", "Para cambiar el nombre del repositorio"], 0),
 mc("Escribes \"closes #3\" en un Pull Request que se une a la rama principal. ¿Qué pasa?",
    ["El issue número 3 se cierra automáticamente", "Se borra la rama", "No pasa nada: GitHub ignora el texto"], 0),
 mc("Estás en ~/proyectos/web. ¿Cuántas líneas muestra este comando?",
    ["2", "1", "3"], 0,
    code="git log --oneline | grep -c \"#\"", out="2",
    setup=REPO + "\necho a >> index.html\ngit commit -q -am \"Agrega el login (#2)\"\necho b >> index.html\ngit commit -q -am \"Corrige el menú, closes #3\"\necho c >> index.html\ngit commit -q -am \"Cambia los colores\"" + IR),
 fill("Estás en ~/proyectos/web con index.html modificado. Guarda un commit que cierre el issue 3 y muestra el último mensaje.",
    "git commit -q -am \"Corrige el menú, ___ #3\"\ngit log --format=%s -1",
    ["closes", "opens", "reads", "sees"], ["closes"], out="Corrige el menú, closes #3", setup=ISS + IR),
 write("Estás en ~/proyectos/web con index.html modificado. Escribe el comando que guarda un commit (preparando el archivo modificado con -a) con el mensaje: Arregla el título, fixes #5",
    ["git commit -am \"Arregla el título, fixes #5\"", "git commit -a -m \"Arregla el título, fixes #5\"",
     "git commit -m \"Arregla el título, fixes #5\" -a"],
    expect=lambda files, out: out == "Arregla el título, fixes #5", setup=ISS + IR, probe="git log --format=%s -1",
    hint="git commit con -a y -m; el # va dentro de las comillas."),
]})

guardar(LESSONS, 21)
