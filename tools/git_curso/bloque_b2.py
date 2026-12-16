"""Git, GitHub y consola, lecciones 15 a 20 (Bloque B: Git local, segunda parte).
Uso: python3 bloque_b2.py ../../assets/content/git-github
"""
from comun import *

LESSONS = []
WEB = "cd proyectos/web"
IR = "\ncd ~/proyectos/web"
MOD = "\necho \"h1 { color: blue; }\" > estilos.css"

# ---------------------------------------------------------------- 15
t15a = tr(REPO2 + MOD + IR, ["git status -s", "git restore estilos.css", "git status -s"])
t15b = tr(REPO2 + MOD + "\ngit add estilos.css" + IR, ["git status -s", "git restore --staged estilos.css", "git status -s"])
t15c = tr(REPO2 + IR, ["git log --oneline", "git reset --soft HEAD~1", "git status -s", "git log --oneline"])
t15d = tr(REPO2 + IR, ["git revert --no-edit HEAD", "git log --oneline"])
LESSONS.append({"id": "git-github-15", "title": "Deshacer cambios: restore, reset y revert",
"theory": f"""Git casi siempre te deja volver atrás. Qué comando usar depende de dónde esté el cambio que quieres deshacer.

1. Cambiaste un archivo y todavía no lo preparas: `git restore archivo` lo deja como estaba en el último commit. Cuidado: ese cambio se pierde para siempre, porque nunca se guardó.

{t15a}

2. Ya lo preparaste con `git add` y te arrepentiste: `git restore --staged archivo` lo saca del área de preparación, pero conserva el cambio en el archivo.

{t15b}

3. Ya hiciste el commit y quieres deshacerlo:

`git reset --soft HEAD~1` elimina el último commit pero deja sus cambios preparados, para que los corrijas y vuelvas a guardar. `HEAD` es el commit actual y `~1` significa "uno antes".
`git reset --hard HEAD~1` elimina el último commit y también sus cambios en los archivos. Es peligroso: no hay vuelta atrás.

{t15c}

4. Si el commit ya lo compartiste con otras personas, no reescribas la historia. Usa `git revert`, que crea un commit nuevo que deshace al anterior. El historial se conserva completo, y por eso es la opción segura. La opción `--no-edit` acepta el mensaje automático sin abrir el editor.

{t15d}

Regla práctica: antes de cualquier `--hard` o `restore`, mira `git status` y `git diff` para saber exactamente qué vas a perder.""",
"exercises": [
 mc("El último commit ya se compartió con tu equipo y tiene un error. ¿Qué comando es el más seguro para deshacerlo?",
    ["git revert, que crea un commit nuevo que lo deshace", "git reset --hard HEAD~1, que lo borra del historial", "git restore, que borra el archivo"], 0),
 mc("Estás en ~/proyectos/web: dos commits y estilos.css modificado sin preparar. ¿Qué muestra este código?",
    ["Nada: el cambio se descartó y no queda nada pendiente", "estilos.css sigue modificado", "Un error, porque el archivo no está preparado"], 0,
    code="git restore estilos.css\ngit status -s", out="", setup=REPO2 + MOD),
 order("Estás en ~/proyectos/web con estilos.css modificado y preparado. Ordena los pasos: sácalo del área de preparación, descarta el cambio y comprueba el estado.",
    ["git restore --staged estilos.css", "git restore estilos.css", "git status -s"], out="",
    setup=REPO2 + MOD + "\ngit add estilos.css"),
 fill("Estás en ~/proyectos/web con dos commits. Deshace el último commit dejando sus cambios preparados.",
    "git ___ --soft HEAD~1\ngit ___ -s", ["reset", "status", "revert", "restore"], ["reset", "status"],
    out="M  index.html", setup=REPO2),
 write("Estás en ~/proyectos/web con dos commits. Escribe el comando que crea un commit nuevo que deshace el último, aceptando el mensaje automático (sin abrir el editor).",
    ["git revert --no-edit HEAD", "git revert HEAD --no-edit"],
    expect=lambda files, out: out == "Revert \"Cambia el título\"\nCambia el título\nPrimer commit", setup=REPO2,
    probe="git log --format=%s", hint="git revert, la opción --no-edit y HEAD."),
]})

# ---------------------------------------------------------------- 16
t16 = tr(REPO2 + IR, ["git branch", "git branch luz", "git branch", "git switch luz", "git branch",
         'echo "luz" > luz.txt', "git add luz.txt", 'git commit -q -m "Agrega luz"', "ls", "git switch main", "ls"])
LESSONS.append({"id": "git-github-16", "title": "Ramas: branch y switch",
"theory": f"""Una rama es una línea de trabajo independiente. Imagina que quieres probar una idea sin arriesgar lo que ya funciona: creas una rama, trabajas ahí, y si sale bien la unes al proyecto principal; si sale mal, la borras y nada se dañó.

La rama principal se llama `main`. Todos los repositorios empiezan con ella.

`git branch` lista las ramas; la que tiene un asterisco es en la que estás.
`git branch nombre` crea una rama nueva (pero no cambia a ella).
`git switch nombre` cambia a esa rama.
`git switch -c nombre` crea la rama y cambia a ella de una vez.
`git branch -d nombre` borra una rama que ya se unió. Con `-D` la borra aunque tenga trabajo sin unir.

{t16}

Mira el final: al cambiar de rama, los archivos de la carpeta cambian solos. En `luz` existe `luz.txt`; al volver a `main`, desaparece (sigue guardado en la rama luz). Cada rama tiene su propia versión del proyecto.

Un nombre claro ayuda: `login`, `corrige-menu`, `pagina-contacto`. Sin espacios ni tildes.

Antes de cambiar de rama, guarda tus cambios con un commit (o con `git stash`, que verás pronto).""",
"exercises": [
 mc("En la lista que muestra git branch, ¿qué significa el asterisco?",
    ["Que esa es la rama en la que estás", "Que esa rama tiene errores", "Que esa rama está en GitHub"], 0),
 mc("Estás en ~/proyectos/web. ¿Cuál es el resultado de este código?",
    ["Quedas en la rama luz y main sigue existiendo", "Se borra main y queda solo luz", "Se crea luz pero sigues en main"], 0,
    code="git switch -c luz\ngit branch", out="Switched to a new branch 'luz'\n* luz\n  main", setup=REPO2),
 mc("Estás en ~/proyectos/web. Creas la rama luz, agregas luz.txt con un commit y vuelves a main. ¿Qué archivos muestra ls al final?",
    ["estilos.css e index.html (luz.txt está solo en la rama luz)", "estilos.css, index.html y luz.txt", "Ninguno, la carpeta queda vacía"], 0,
    code="git switch -c luz\necho \"luz\" > luz.txt\ngit add luz.txt\ngit commit -q -m \"Agrega luz\"\ngit switch main\nls",
    has=["Switched to branch 'main'\nestilos.css\nindex.html"], setup=REPO2),
 fill("Estás en ~/proyectos/web. Crea la rama login, cambia a ella y muestra en qué rama estás.",
    "git ___ ___ login\ngit branch --show-current", ["switch", "-c", "branch", "-d"], ["switch", "-c"],
    out="Switched to a new branch 'login'\nlogin", setup=REPO2),
 write("Estás en ~/proyectos/web. Escribe el comando que crea la rama login y cambia a ella.",
    ["git switch -c login", "git switch --create login", "git checkout -b login"],
    expect=lambda files, out: out == "login", setup=REPO2, probe="git branch --show-current",
    hint="git switch con una opción para crear la rama."),
]})

# ---------------------------------------------------------------- 17
LUZ = (REPO2 + "\ngit switch -q -c luz\necho \"luz\" > luz.txt\ngit add luz.txt\ngit commit -q -m \"Agrega luz\"")
DIV = (REPO2 + "\ngit switch -q -c luz\necho \"luz\" > luz.txt\ngit add luz.txt\ngit commit -q -m \"Agrega luz\"\n"
       "git switch -q main\necho \"h1 { color: blue; }\" > estilos.css\ngit commit -q -am \"Cambia el color\"")
t17a = tr(LUZ + IR, ["git switch main", "git merge luz", "ls", "git log --oneline"])
t17b = tr(DIV + IR, ["git merge luz --no-edit", "git log --oneline --graph"])
LESSONS.append({"id": "git-github-17", "title": "Unir ramas: git merge",
"theory": f"""Cuando el trabajo de una rama está listo, se une a otra con `git merge`. Regla clave: te colocas en la rama que va a recibir los cambios y le dices cuál traer.

```
git switch main
git merge luz
```

Eso trae los commits de `luz` hacia `main`. La rama `luz` no se modifica.

Caso 1: `main` no cambió mientras trabajabas en `luz`. Git solo tiene que avanzar `main` hasta el último commit de `luz`. Se llama fast-forward (avance rápido).

{t17a}

Caso 2: las dos ramas avanzaron por separado. Git crea un commit especial, el commit de merge, que junta ambas historias. Si se abre un editor pidiendo el mensaje, guarda y cierra (en el editor vim: Esc, luego `:wq` y Enter); con `--no-edit` aceptas el mensaje automático.

{t17b}

En el dibujo de `--graph` se ve cómo las dos líneas se juntan en el commit de merge.

Cuando una rama ya se unió, puedes borrarla con `git branch -d luz`: sus commits ya están en `main`. Si dos ramas cambiaron la misma línea de un archivo, Git no sabe cuál elegir y aparece un conflicto. De eso trata la próxima lección.""",
"exercises": [
 mc("Quieres traer los cambios de la rama luz a main. ¿En qué rama debes estar antes de escribir git merge luz?",
    ["En main, que es la que recibe los cambios", "En luz, que es la que los tiene", "Da igual, en cualquiera"], 0),
 mc("Estás en la rama luz (que tiene luz.txt). ¿Qué muestra ls al final de este código?",
    ["estilos.css, index.html y luz.txt", "Solo estilos.css e index.html", "Un error: no se puede unir una rama a main"], 0,
    code="git switch main\ngit merge luz\nls", has=["Fast-forward", "estilos.css\nindex.html\nluz.txt"], setup=LUZ),
 fill("Estás en la rama luz. Pasa a main y trae los cambios de luz.",
    "git ___ main\ngit ___ luz\nls", ["switch", "merge", "branch", "commit"], ["switch", "merge"],
    has=["estilos.css\nindex.html\nluz.txt"], setup=LUZ),
 order("Estás en la rama luz. Ordena los pasos: cambia a main, cuenta cuántos archivos tiene, trae los cambios de luz (sin mensajes) y muestra los archivos.",
    ["git switch -q main", "ls | wc -l", "git merge -q luz", "ls"], out="2\nestilos.css\nindex.html\nluz.txt", setup=LUZ),
 write("Estás en la rama luz, con un commit que main no tiene. Escribe los dos comandos que cambian a main y traen los cambios de luz.",
    ["git switch main\ngit merge luz", "git checkout main\ngit merge luz"],
    expect=lambda files, out: out == "main\nestilos.css\nindex.html\nluz.txt", setup=LUZ,
    probe="git branch --show-current; ls", hint="Primero cambia de rama, después merge."),
]})

# ---------------------------------------------------------------- 18
CONF0 = (REPO + "\ngit switch -q -c saludo\necho \"<h1>Hola Luis</h1>\" > index.html\ngit commit -q -am \"Saluda a Luis\"\n"
         "git switch -q main\necho \"<h1>Hola Ana</h1>\" > index.html\ngit commit -q -am \"Saluda a Ana\"")
CONF = CONF0 + "\ngit merge saludo >/dev/null 2>&1 || true"
MARCAS = "<<<<<<< HEAD\n<h1>Hola Ana</h1>\n=======\n<h1>Hola Luis</h1>\n>>>>>>> saludo"
assert sh(CONF + "\ncat index.html") == MARCAS
RES = "<h1>Hola a todos</h1>"
t18a = tr(CONF0 + IR, ["git merge saludo", "git status -s", "cat index.html"])
t18b = tr(CONF + IR, [f"echo \"{RES}\" > index.html", "git add index.html", "git commit --no-edit", "git log --oneline"])
LESSONS.append({"id": "git-github-18", "title": "Resolver conflictos de merge",
"theory": f"""Un conflicto ocurre cuando dos ramas cambian la misma parte de un mismo archivo y Git no puede decidir cuál versión conservar. No es un error grave ni significa que hiciste algo mal: es Git pidiéndote ayuda.

Ejemplo: en `main` la línea del título dice "Hola Ana" y en la rama `saludo` dice "Hola Luis". Al unirlas:

{t18a}

`UU` en el estado corto significa que el archivo tiene un conflicto sin resolver. Git escribió dentro del archivo las dos versiones, separadas por marcas:

`<<<<<<< HEAD` empieza lo que hay en tu rama actual.
`=======` separa las dos versiones.
`>>>>>>> saludo` termina lo que viene de la otra rama.

Para resolverlo:

1. Abre el archivo en tu editor.
2. Decide qué queda: una versión, la otra o una mezcla. Borra las tres líneas de marcas. El archivo debe quedar como lo quieres, sin `<<<<<<<`, `=======` ni `>>>>>>>`.
3. Prepara el archivo con `git add archivo`.
4. Termina el merge con `git commit` (con `--no-edit` aceptas el mensaje automático).

{t18b}

Si te asustas o prefieres empezar de nuevo, `git merge --abort` cancela el merge y deja todo como estaba antes. Siempre puedes salir.""",
"exercises": [
 mc("En un archivo en conflicto ves estas marcas. ¿Qué significan?",
    ["Arriba está lo de tu rama actual y abajo lo de la otra rama; tienes que elegir y borrar las marcas", "Git ya resolvió el conflicto solo", "El archivo está dañado y hay que borrarlo"], 0,
    code=MARCAS),
 mc("Estás en ~/proyectos/web, en medio de un merge con conflicto. ¿Qué muestra este comando?",
    ["UU index.html: el archivo tiene un conflicto sin resolver", "Nada: el merge terminó bien", "?? index.html: el archivo es nuevo"], 0,
    code="git status -s", out="UU index.html", setup=CONF),
 fill("Ya dejaste index.html como querías. Márcalo como resuelto, termina el merge y cuenta los commits.",
    f"echo \"{RES}\" > index.html\ngit ___ index.html\ngit ___ --no-edit\ngit log --oneline | wc -l",
    ["add", "commit", "merge", "restore"], ["add", "commit"], has=["Merge branch 'saludo'", "\n4"], setup=CONF),
 order("Estás en medio de un merge con conflicto. Ordena los pasos: deja el archivo como quieres, márcalo como resuelto, termina el merge (sin mensajes) y muestra cómo quedó index.html en el último commit.",
    [f"echo \"{RES}\" > index.html", "git add index.html", "git commit -q --no-edit", "git show HEAD:index.html"], out=RES, setup=CONF),
 write("Estás en medio de un merge con conflicto y ya dejaste index.html como querías (sin marcas). Escribe el comando que marca index.html como resuelto.",
    ["git add index.html", "git add .", "git add -A", "git add --all"],
    expect=lambda files, out: out == "M  index.html", setup=CONF + f"\necho \"{RES}\" > index.html",
    probe="git status -s", hint="Resolver un conflicto termina con git add sobre el archivo."),
]})

# ---------------------------------------------------------------- 19
PEND = REPO + "\necho \"<h2>Borrador</h2>\" >> index.html"
t19 = tr(PEND + IR, ["git status -s", 'git stash push -m "cambio a medias"', "git status -s", "git stash list",
                     "git stash pop -q", "git status -s", "git stash list"])
LESSONS.append({"id": "git-github-19", "title": "Guardar trabajo a medias: git stash",
"theory": f"""Estás a mitad de un cambio, sin terminar, y de pronto necesitas arreglar algo urgente en otra rama. No quieres hacer un commit de algo incompleto. Para eso existe `git stash`: guarda tus cambios en un cajón aparte y deja la carpeta limpia, como en el último commit.

`git stash push -m "mensaje"` guarda los cambios (con un mensaje para reconocerlos).
`git stash list` muestra lo que tienes guardado.
`git stash pop` recupera el último guardado y lo saca del cajón.
`git stash apply` lo recupera pero lo deja también en el cajón.
`git stash drop` borra el último guardado sin recuperarlo.

{t19}

Fíjate en el segundo `git status -s`: no muestra nada, la carpeta está limpia. Los cambios estaban en el stash, y `pop` los devolvió.

Detalles útiles:

Por defecto, `stash` solo guarda archivos que Git ya seguía. Si tienes archivos nuevos sin seguimiento, agrega la opción `-u`.
Los cambios guardados con stash son locales: no viajan a GitHub.
No uses el stash como archivo de largo plazo. Si algo importa, haz un commit en una rama.""",
"exercises": [
 mc("¿Para qué sirve git stash?",
    ["Para guardar temporalmente cambios sin hacer commit y dejar la carpeta limpia", "Para subir el proyecto a GitHub", "Para borrar un commit"], 0),
 mc("Estás en ~/proyectos/web con index.html modificado. ¿Qué muestra al final este código?",
    ["Nada en el estado (la carpeta está limpia) y una entrada guardada en la lista del stash", "index.html sigue como modificado", "Un error, porque falta hacer commit"], 0,
    code="git stash push -m \"borrador\"\ngit status -s\ngit stash list",
    out="Saved working directory and index state On main: borrador\nstash@{0}: On main: borrador", setup=PEND),
 fill("Estás en ~/proyectos/web con index.html modificado. Guarda el cambio en el stash, recupéralo y muestra el estado.",
    "git stash ___ -m \"pausa\"\ngit stash ___ -q\ngit status -s", ["push", "pop", "drop", "list"], ["push", "pop"],
    has=["\n M index.html"], setup=PEND),
 order("Estás en ~/proyectos/web con index.html modificado. Ordena los pasos: guarda el cambio en el stash, cuenta cuántas entradas tiene el stash, recupera el cambio y vuelve a contar.",
    ["git stash push -q -m \"pausa\"", "git stash list | wc -l", "git stash pop -q", "git stash list | wc -l"], out="1\n0", setup=PEND),
 write("Estás en ~/proyectos/web con cambios sin guardar en index.html. Escribe el comando que los guarda en el stash con el mensaje: cambio a medias",
    ["git stash push -m \"cambio a medias\"", "git stash save \"cambio a medias\"", "git stash -m \"cambio a medias\""],
    expect=lambda files, out: out == "stash@{0}: On main: cambio a medias", setup=PEND,
    probe="git stash list; git status -s", hint="git stash push con la opción -m."),
]})

# ---------------------------------------------------------------- 20
t20 = tr(REPO2 + IR, ["git tag v1.0", 'git tag -a v1.1 -m "Agrega estilos"', "git tag", "git tag -n", "git tag -d v1.0", "git tag"])
LESSONS.append({"id": "git-github-20", "title": "Etiquetas y versiones: git tag",
"theory": f"""Una etiqueta (tag) es un nombre fijo para un commit importante. Se usa para marcar versiones: "este commit es la versión 1.0". A diferencia de una rama, una etiqueta no se mueve.

`git tag v1.0` crea una etiqueta simple en el commit actual.
`git tag -a v1.1 -m "mensaje"` crea una etiqueta anotada, con mensaje, autor y fecha. Es la recomendada para versiones.
`git tag` lista las etiquetas.
`git tag -n` las lista junto con su mensaje.
`git tag -d v1.0` borra una etiqueta.

{t20}

Para etiquetar un commit anterior, agrega su hash al final: `git tag v0.9 3f2a9c1`.

Las versiones suelen escribirse con tres números, `v2.1.3`:

El primero (mayor) sube cuando haces cambios grandes que rompen cosas anteriores.
El segundo (menor) sube cuando agregas algo nuevo sin romper lo anterior.
El tercero (parche) sube cuando corriges un error pequeño.

Las etiquetas se quedan en tu computador hasta que las envías a GitHub (con `git push origin v1.0`, que verás más adelante). Allí GitHub las convierte en versiones descargables.""",
"exercises": [
 mc("¿Para qué sirve una etiqueta (tag)?",
    ["Para ponerle un nombre fijo a un commit importante, como una versión", "Para crear una línea de trabajo paralela", "Para ignorar archivos"], 0),
 mc("Estás en ~/proyectos/web. ¿Qué muestra este código?",
    ["v0.1 y v1.0, una por línea", "Solo v1.0", "Un error: falta el mensaje"], 0,
    code="git tag v1.0\ngit tag v0.1\ngit tag", out="v0.1\nv1.0", setup=REPO2),
 mc("En la versión v2.1.3 corriges un error pequeño sin agregar nada nuevo. ¿Cuál será la nueva versión?",
    ["v2.1.4", "v2.2.3", "v3.1.3"], 0),
 fill("Estás en ~/proyectos/web. Crea una etiqueta anotada y muéstrala junto con su mensaje.",
    "git tag ___ v1.0 -m \"Primera versión\"\ngit tag ___", ["-a", "-n", "-d", "-m"], ["-a", "-n"],
    out="v1.0            Primera versión", setup=REPO2),
 write("Estás en ~/proyectos/web. Escribe el comando que crea la etiqueta anotada v2.0 con el mensaje: Gran cambio",
    ["git tag -a v2.0 -m \"Gran cambio\"", "git tag -a -m \"Gran cambio\" v2.0", "git tag -m \"Gran cambio\" -a v2.0"],
    expect=lambda files, out: out.startswith("v2.0") and out.endswith("Gran cambio"), setup=REPO2, probe="git tag -n",
    hint="Una etiqueta con mensaje usa -a y -m."),
]})

guardar(LESSONS, 15)
