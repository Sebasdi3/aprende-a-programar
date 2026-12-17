"""Git, GitHub y consola, lecciones 27 a 31 (Bloque C: GitHub, segunda parte).
Uso: python3 bloque_c2.py ../../assets/content/git-github
"""
from comun import *
import yaml

LESSONS = []
WEB = "cd proyectos/web"
IR = "\ncd ~/proyectos/web"
NOTA_PROGRESO = ("Tu consola mostrará además unas líneas de progreso (por ejemplo `Enumerating objects`). "
                 "Aquí las omitimos para que se vea lo importante.")

# ---------------------------------------------------------------- 27
BR = (TIENDA + "\ngit switch -q -c cambia-color\necho 'h1 { color: blue; }' > estilos.css\n"
      "git add estilos.css\ngit commit -q -m \"Cambia el color\"")
BR_FUS = BR + "\ngit push -q -u origin cambia-color >/dev/null 2>&1\n" + gh_merge_pr("ana", "tienda", "cambia-color")
t27a = tr(TIENDA, ["git switch -c cambia-color", 'echo "h1 { color: blue; }" > estilos.css', "git add estilos.css",
                   'git commit -q -m "Cambia el color"', "git push -u origin cambia-color"])
t27b = tr(BR_FUS, ["git switch main", "git pull", "git branch -d cambia-color", "git branch"])
LESSONS.append({"id": "git-github-27", "title": "Ramas y Pull Requests",
"theory": f"""Un Pull Request (PR) es una solicitud para unir los cambios de una rama con otra, por ejemplo con `main`. Antes de unirlos, otras personas pueden revisar el código, comentar y aprobar. Se hace en GitHub, no en la consola. Es la forma habitual de trabajar en equipo.

El camino completo:

1. Crea una rama para el cambio (nunca trabajes directo en `main`) y haz tus commits.
2. Súbela a GitHub:

{t27a}

`git push -u origin cambia-color` crea la rama también en GitHub. Fíjate en `[new branch]`. {NOTA_PROGRESO} Además GitHub te devuelve una línea con un enlace para abrir el Pull Request.

3. En GitHub, en la página del repositorio, aparece un aviso amarillo con el botón Compare & pull request. Púlsalo.
4. Completa el formulario: arriba verás `base: main` (a dónde van los cambios) y `compare: cambia-color` (la rama con los cambios). Escribe un título claro y una descripción de qué cambiaste y por qué. Si resuelve un issue, escribe `Closes #3`. Pulsa Create pull request.
5. Se revisa: en la pestaña Files changed se ven las diferencias (como `git diff`), se dejan comentarios y quien revisa puede aprobar o pedir cambios. Si pides cambios, no abres otro PR: haces más commits en la misma rama y los subes con `git push`; el PR se actualiza solo.
6. Cuando está aprobado, se pulsa Merge pull request. GitHub ofrece tres formas: Create a merge commit (conserva todos los commits), Squash and merge (junta todos en uno solo) y Rebase and merge (los reordena en línea recta). Después puedes pulsar Delete branch: la rama ya cumplió su trabajo.
7. De vuelta en tu computador, actualiza `main` y limpia:

{t27b}

Tu `main` local avanzó con lo que se unió en GitHub y ya puedes borrar la rama local con `-d`. (Si el PR se unió con Squash and merge, `-d` se queja de que la rama no está unida: confirma en GitHub que sí lo está y usa `-D`.)

Un PR pequeño y con un solo propósito se revisa más rápido que uno gigante.""",
"exercises": [
 mc("¿Qué es un Pull Request?",
    ["Una solicitud para unir los cambios de una rama con otra, con revisión de otras personas", "Un comando para descargar un repositorio", "Un archivo con la lista de colaboradores"], 0),
 mc("Estás en ~/proyectos/tienda, en la rama cambia-color (con un commit sin subir). ¿Qué muestra la última línea de este código?",
    ["La rama local cambia-color enlazada con origin/cambia-color", "La rama main enlazada con origin/main", "Un error, porque la rama no existe en GitHub"], 0,
    code="git push -u origin cambia-color\ngit status -sb", has=["cambia-color -> cambia-color", "## cambia-color...origin/cambia-color"], setup=BR),
 fill("Estás en ~/proyectos/tienda, en la rama cambia-color. Sube la rama a GitHub dejando el seguimiento configurado.",
    "git ___ ___ origin cambia-color", ["push", "-u", "pull", "-d"], ["push", "-u"],
    has=["set up to track"], setup=BR),
 order("El Pull Request ya se unió en GitHub. Ordena los pasos en tu computador: vuelve a main, trae lo nuevo, borra la rama local y mira las ramas.",
    ["git switch -q main", "git pull -q", "git branch -d -q cambia-color", "git branch"], out="* main", setup=BR_FUS),
 write("Estás en ~/proyectos/tienda, en la rama cambia-color, con un commit sin subir. Escribe el comando que sube la rama a GitHub y deja configurado el seguimiento.",
    ["git push -u origin cambia-color", "git push --set-upstream origin cambia-color", "git push -u origin HEAD"],
    expect=lambda files, out: out == "## cambia-color...origin/cambia-color", setup=BR, probe="git status -sb",
    hint="git push con -u, el remoto origin y el nombre de la rama."),
]})

# ---------------------------------------------------------------- 28
FORK = (gh_repo("luis", "recetas", archivo="README.md", texto="# Recetas") + "\n" + gh_fork("luis", "recetas", "ana")
        + "\ncd ~/proyectos\ngit clone -q https://github.com/ana/recetas.git >/dev/null 2>&1\ncd ~/proyectos/recetas")
UP = FORK + "\ngit remote add upstream https://github.com/luis/recetas.git"
NUEVO = gh_otra("luis", "recetas", "- Arepas", "Agrega arepas", archivo="README.md")
t28a = tr(FORK, ["git remote -v", "git remote add upstream https://github.com/luis/recetas.git", "git remote -v"])
t28b = tr(UP + "\n" + NUEVO, ["git fetch upstream", "git switch main", "git merge upstream/main", "git push", "git status -sb"])
LESSONS.append({"id": "git-github-28", "title": "Forks: colaborar en proyectos ajenos",
"theory": f"""No puedes subir cambios directamente al repositorio de otra persona: no tienes permiso. Para colaborar con proyectos ajenos se usa un fork: una copia del repositorio en tu propia cuenta, sobre la que sí tienes todos los permisos.

El flujo, con un proyecto de Luis llamado `recetas` (luis/recetas):

1. En GitHub, en la página del repositorio original, pulsa Fork. GitHub crea ana/recetas, tu copia.
2. Clona tu fork (no el original): `git clone https://github.com/ana/recetas.git`.
3. Agrega el repositorio original como un segundo remoto, por convención llamado `upstream`:

{t28a}

`origin` es tu fork (donde puedes subir) y `upstream` es el original (de donde traes las novedades).

4. Trabaja en una rama, haz commits y súbela a tu fork: `git push -u origin mi-cambio`.
5. En GitHub abre un Pull Request desde tu fork hacia el original (base repository: luis/recetas). Luis lo revisa y, si le gusta, lo une.
6. Mientras tanto el original sigue cambiando. Para mantener tu fork al día:

{t28b}

`git fetch upstream` descarga las novedades del original, `git merge upstream/main` las une con tu `main` y `git push` actualiza tu fork en GitHub. En la página de tu fork también existe un botón Sync fork que hace lo mismo desde la web.

Buenas costumbres al colaborar con proyectos de otras personas: lee el archivo `CONTRIBUTING.md` si existe (explica cómo quieren recibir ayuda), mira los issues abiertos, y si el cambio es grande, escribe un issue antes para preguntar si lo quieren.""",
"exercises": [
 mc("¿Por qué haces un fork en lugar de clonar directamente el repositorio de otra persona y subir tus cambios?",
    ["Porque no tienes permiso para subir al repositorio original; en tu fork sí", "Porque un fork descarga más rápido", "Porque clonar está prohibido en GitHub"], 0),
 mc("Estás en ~/proyectos/recetas, clon de tu fork con upstream configurado. ¿Qué muestra este comando?",
    ["Dos remotos: origin (tu fork) y upstream (el repositorio original), cada uno para bajar y para subir", "Solo origin", "Un error: no se pueden tener dos remotos"], 0,
    code="git remote -v",
    out="origin\thttps://github.com/ana/recetas.git (fetch)\norigin\thttps://github.com/ana/recetas.git (push)\n"
        "upstream\thttps://github.com/luis/recetas.git (fetch)\nupstream\thttps://github.com/luis/recetas.git (push)", setup=UP),
 fill("Estás en ~/proyectos/recetas. Agrega el repositorio original como upstream y descarga sus novedades.",
    "git remote ___ upstream https://github.com/luis/recetas.git\ngit ___ upstream",
    ["add", "fetch", "push", "clone"], ["add", "fetch"], has=["upstream/main"], setup=FORK + "\n" + NUEVO),
 order("Luis subió novedades al original. Ordena los pasos para actualizar tu fork: descarga lo nuevo de upstream, únelo a main, súbelo a tu fork y cuenta cuántos commits tiene ya tu fork en GitHub (origin/main).",
    ["git fetch -q upstream", "git merge -q upstream/main", "git push -q", "git log --oneline origin/main | wc -l"],
    out="2", setup=UP + "\n" + NUEVO),
 write("Estás en ~/proyectos/recetas (clon de tu fork ana/recetas). Escribe el comando que agrega el repositorio original https://github.com/luis/recetas.git como remoto llamado upstream.",
    ["git remote add upstream https://github.com/luis/recetas.git"],
    expect=lambda files, out: out == "https://github.com/luis/recetas.git", setup=FORK,
    probe="git remote get-url upstream", hint="git remote add, el nombre y la dirección."),
]})

# ---------------------------------------------------------------- 29
LIC = "cd proyectos/web\necho \"MIT License\" > LICENSE\necho \"\" >> LICENSE\necho \"Copyright (c) 2026 Ana Pérez\" >> LICENSE"
t29 = tr(LIC + "\ncd ~/proyectos/web", ["ls", "head -n 3 LICENSE"])
LESSONS.append({"id": "git-github-29", "title": "Licencias: qué pueden hacer otros con tu código",
"theory": f"""Cuando publicas código en un repositorio público, mucha gente lo puede ver. Pero ver no es lo mismo que poder usarlo. Si tu repositorio no tiene licencia, por defecto quedan reservados todos los derechos de autor: otras personas pueden leerlo y, dentro de GitHub, hacer un fork, pero no tienen permiso para copiarlo, modificarlo ni usarlo en sus propios proyectos sin preguntarte. Si quieres que se pueda reutilizar, necesitas una licencia.

Una licencia es un archivo de texto en la raíz del repositorio, normalmente llamado `LICENSE`, que dice qué pueden hacer los demás con tu trabajo. Las más comunes para código:

MIT: muy corta y permisiva. Cualquiera puede usar, copiar, modificar y distribuir tu código, incluso en productos comerciales, siempre que conserve tu aviso de copyright. Es la más usada en proyectos pequeños y de aprendizaje.
Apache 2.0: parecida a MIT, pero además incluye una concesión explícita de patentes y pide indicar los cambios hechos.
GPL v3: copyleft. Quien use y distribuya tu código en otro programa debe publicar ese programa también con licencia GPL.
Dominio público (por ejemplo CC0 o Unlicense): renuncias a los derechos; cualquiera puede hacer lo que quiera.

Para textos, imágenes y documentación (no código) existen las licencias Creative Commons, como CC BY, que pide dar crédito al autor.

Cómo agregarla: al crear el repositorio hay un menú Choose a license. Si ya existe, en GitHub usa Add file, Create new file, escribe `LICENSE` como nombre y aparece el botón Choose a license template. El sitio choosealicense.com explica cada una en lenguaje sencillo. Dentro del archivo irá tu nombre y el año:

{t29}

Antes de copiar código ajeno a tu proyecto, mira su licencia: algunas piden mantener el aviso, otras te obligan a usar la misma licencia.

Esto es información general, no asesoría legal. Para proyectos de empresa o con dinero de por medio, consulta a una persona experta.""",
"exercises": [
 mc("Tu repositorio es público y no tiene licencia. ¿Qué pasa con tu código?",
    ["Otros pueden verlo, pero no tienen permiso para copiarlo ni usarlo en sus proyectos sin preguntarte", "Cualquiera puede usarlo libremente, porque es público", "GitHub lo borra a los 30 días"], 0),
 mc("¿Qué licencia exige que los programas que usen tu código se publiquen también con la misma licencia?",
    ["GPL", "MIT", "Ninguna: todas son iguales"], 0),
 mc("Quieres una licencia corta y permisiva para un proyecto de aprendizaje. ¿Cuál es una opción habitual?",
    ["MIT", "GPL v3", "No poner ninguna"], 0),
 fill("Completa las frases.",
    "El archivo de licencia se llama ___ y se guarda en la ___ del repositorio.",
    ["LICENSE", "raíz", "README", "carpeta .git"], ["LICENSE", "raíz"]),
 write("Estás en ~/proyectos/web, donde existe un archivo LICENSE. Escribe el comando que muestra solo su primera línea.",
    ["head -n 1 LICENSE", "head -1 LICENSE", "head -n1 LICENSE", "cat LICENSE | head -n 1", "cat LICENSE | head -1"],
    expect=lambda files, out: out == "MIT License", setup=LIC + IR, tests=[T("MIT License")],
    hint="head -n 1 muestra el principio de un archivo."),
]})

# ---------------------------------------------------------------- 30
SEC = REPO + "\necho 'API_KEY=abc123' > .env\ngit add .env\ngit commit -q -m \"Agrega la configuración\""
t30 = tr(SEC + IR, ["git rm --cached .env", 'echo ".env" >> .gitignore', "git add .gitignore",
                    'git commit -q -m "Deja de seguir .env"', "git status -s", "ls -a", "git show HEAD~1:.env"])
LESSONS.append({"id": "git-github-30", "title": "Seguridad: no subir contraseñas ni llaves",
"theory": f"""Uno de los errores más comunes y más caros: subir a GitHub una contraseña, un token o una llave por descuido. Hay programas que recorren GitHub todo el día buscando justo eso, y un secreto público puede ser usado en minutos.

Qué nunca debe entrar a un repositorio:

Contraseñas, tokens y claves de servicios (las claves de una API, por ejemplo).
Llaves privadas, como `id_ed25519` (la lección 24). Solo la pública, `.pub`, se comparte.
Archivos de configuración con datos reales, como `.env`.
Datos personales de otras personas o bases de datos reales.

Cómo evitarlo:

Crea el `.gitignore` al empezar, antes del primer commit (lección 14), e incluye `.env` y similares.
Si el proyecto necesita configuración, sube un archivo de ejemplo con valores falsos, por ejemplo `.env.example`, y deja el real fuera del repositorio.
Revisa lo que vas a guardar: `git status` y `git diff --staged` antes de cada commit.
GitHub tiene detección de secretos (secret scanning), y puede bloquear un push que contenga claves de servicios conocidos. Ayuda, pero no es infalible: no dependas de ella.

Qué hacer si ya subiste un secreto. Lo primero, y lo más importante: revócalo o cámbialo en el servicio donde lo creaste (genera una contraseña, token o llave nueva). Considéralo comprometido aunque lo borres enseguida. La razón es que Git guarda toda la historia: borrar el archivo en un commit nuevo no lo quita de los commits anteriores. Mira cómo:

{t30}

Lo que hicimos: `git rm --cached .env` le dice a Git que deje de seguir el archivo pero lo conserva en tu carpeta (el `ls -a` lo sigue mostrando). Luego se ignora con `.gitignore` y se hace commit. Pero el último comando demuestra el problema: `git show HEAD~1:.env` aún muestra la clave guardada en el commit anterior. Limpiar el historial se puede hacer con herramientas como `git filter-repo`, pero es un trabajo delicado; por eso primero se cambia la clave.

Regla de oro: si un secreto estuvo en un commit que salió de tu computador, trátalo como robado.""",
"exercises": [
 mc("¿Cuál de estas cosas NO debes subir nunca a un repositorio?",
    ["Un archivo .env con las claves reales de tu proyecto", "El archivo README.md", "La carpeta con tu página index.html"], 0),
 mc("Subiste por error la clave de una API a un repositorio público. ¿Qué haces primero?",
    ["Revocar o cambiar la clave en el servicio, porque ya debe considerarse comprometida", "Borrar el archivo y hacer otro commit", "Esperar a ver si alguien la usa"], 0),
 mc("Estás en ~/proyectos/web, donde .env ya está en un commit. ¿Qué pasa con el archivo .env de tu carpeta?",
    ["Sigue en tu carpeta, pero Git deja de seguirlo", "Se borra de tu carpeta", "Se borra de GitHub y de todo el historial"], 0,
    code="git rm --cached .env\nls -a", has=[".env"], setup=SEC + IR),
 fill("Estás en ~/proyectos/web, donde .env ya está en un commit. Haz que Git deje de seguirlo (sin borrarlo de tu carpeta) y mira el estado corto: verás que .env aparece como borrado del seguimiento (D) y, a la vez, como archivo sin seguimiento (??), porque sigue en tu carpeta.",
    "git ___ --cached .env\ngit status -s", ["rm", "add", "restore", "commit"], ["rm"], out="rm '.env'\nD  .env\n?? .env", setup=SEC + IR),
 write("Estás en ~/proyectos/web y .env ya está en un commit. Escribe el comando que le dice a Git que deje de seguir .env sin borrar el archivo de tu carpeta.",
    ["git rm --cached .env"],
    expect=lambda files, out: out == "D  .env\n?? .env\nexiste", setup=SEC + IR, probe="git status -s; test -f .env && echo existe",
    hint="git rm con una opción que empieza con --c."),
]})

# ---------------------------------------------------------------- 31
YML = """name: Revisar
on: [push, pull_request]
jobs:
  revisar:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v6
      - name: Saludar
        run: echo "Hola desde Actions\""""
d = yaml.safe_load(YML)
assert d["jobs"]["revisar"]["steps"][0]["uses"] == "actions/checkout@v6" and d[True] == ["push", "pull_request"]
t31 = tr(WEB, ["mkdir -p .github/workflows", 'echo "name: Revisar" > .github/workflows/revisar.yml', "ls .github/workflows"])
LESSONS.append({"id": "git-github-31", "title": "GitHub Actions: introducción",
"theory": f"""GitHub Actions es un servicio de GitHub que ejecuta tareas automáticamente cuando pasa algo en tu repositorio: por ejemplo, correr las pruebas cada vez que subes código, o compilar tu app y dejar el resultado listo para descargar. Esta app tiene uno de esos flujos: compila la APK desde GitHub.

Cada automatización se llama workflow y es un archivo de texto escrito en YAML dentro de la carpeta `.github/workflows/` del repositorio. Un ejemplo mínimo:

```
{YML}
```

Cómo se lee:

`name` es el nombre que verás en la pestaña Actions.
`on` dice cuándo se ejecuta: `push` (cada vez que subes commits), `pull_request` (al abrir o actualizar un PR) o `workflow_dispatch` (a mano, con un botón Run workflow).
`jobs` es la lista de trabajos; aquí hay uno, `revisar`.
`runs-on` elige la máquina virtual donde corre; `ubuntu-latest` es un Linux que GitHub te presta.
`steps` son los pasos, en orden. `uses` ejecuta una acción ya hecha por otras personas (`actions/checkout@v6` descarga tu código en esa máquina). `run` ejecuta un comando de consola.

YAML se guía por la sangría: usa espacios (nunca tabulaciones) y mantén la alineación exacta. Un espacio de más o de menos rompe el archivo.

Para crear el archivo desde la consola:

{t31}

Después haces commit y push. En GitHub, en la pestaña Actions, verás cada ejecución con una marca verde si salió bien o roja si falló, y puedes abrirla para leer el registro paso a paso.

Costos: en repositorios públicos Actions es gratis con las máquinas estándar. En repositorios privados, el plan Free incluye 2.000 minutos al mes; si te pasas se cobra o se detiene según la configuración de tu cuenta.

Secretos: si un workflow necesita una clave, no la escribas en el archivo. Guárdala en Settings, Secrets and variables, Actions, y úsala como `${{{{ secrets.NOMBRE }}}}`. (Lección 30: nunca subas secretos al repositorio.)""",
"exercises": [
 mc("¿En qué carpeta del repositorio se guardan los workflows de GitHub Actions?",
    [".github/workflows/", "actions/", ".git/workflows/"], 0),
 mc("En un workflow aparece la línea `on: push`. ¿Qué significa?",
    ["El workflow se ejecuta cada vez que subes commits al repositorio", "El workflow se ejecuta solo una vez al día", "El workflow sube los archivos a GitHub"], 0),
 fill("Completa el workflow para que se ejecute al hacer push, en un Linux de GitHub, descargando primero el código del repositorio.",
    "on: ___\njobs:\n  probar:\n    runs-on: ___\n    steps:\n      - uses: actions/___@v6\n      - run: echo \"Hola\"",
    ["push", "ubuntu-latest", "checkout", "clone"], ["push", "ubuntu-latest", "checkout"]),
 order("Estás en ~/proyectos/web. Ordena los pasos: crea la carpeta de workflows, escribe un archivo dentro y comprueba con ls que está.",
    ["mkdir -p .github/workflows", "echo \"name: Probar\" > .github/workflows/probar.yml", "ls .github/workflows"],
    out="probar.yml", setup=WEB),
 write("Estás en ~/proyectos/web. Escribe el comando que crea la carpeta .github/workflows (y la carpeta .github, si no existe) en un solo paso.",
    ["mkdir -p .github/workflows"],
    expect=lambda files, out: "./proyectos/web/.github/workflows" in files, setup=WEB,
    hint="mkdir con la opción -p crea también las carpetas intermedias."),
]})

guardar(LESSONS, 27)
