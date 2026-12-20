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
 "git-github-21": ('Qué es GitHub y en qué se diferencia de Git; para qué sirve; crear la cuenta (usuario, correo, verificación en dos pasos) y usar el mismo correo en Git.', '`git config --global user.email` (lección 10) y qué es un repositorio (lección 9).'),
 "git-github-22": ('Repositorio remoto: crear uno público o privado (nombre, descripción, README, `.gitignore`, licencia); `git remote add origin`, `git remote -v`, `git branch -M main`, `git push -u origin main`.', '`init`, `add`, `commit` (lecciones 11 y 12) y `git status` (lección 11).'),
 "git-github-23": ('`git clone`, `git push`, `git fetch` y `git pull`; `origin/main`; `[ahead]` y `[behind]` en `git status -sb`.', 'Remotos y `push -u` (lección 22), `git log` (lección 13).'),
 "git-github-24": ('Autenticación: HTTPS con administrador de credenciales y token de acceso personal (fine-grained), y llaves SSH (`ssh-keygen`, llave pública y privada, `ssh -T`); `git remote set-url`.', '`git remote` (lección 22) y no compartir secretos.'),
 "git-github-25": ('README.md y Markdown (títulos, negrita, cursiva, listas, enlaces, imágenes, código, citas); crear un README con `echo`.', '`echo` con `>` y `>>` y `cat` (lección 6); subir cambios (lección 23).'),
 "git-github-26": ('Issues: título, descripción, etiquetas, asignación y milestones; cerrar issues con `closes #N` en un commit o Pull Request; `git log --grep`.', '`git commit -am` (lección 12), `grep` y tuberías (lección 7).'),
 "git-github-27": ('Pull Requests: rama, `git push -u origin rama`, Compare & pull request, revisión, formas de unir (merge commit, squash, rebase), borrar la rama y actualizar `main` con `git pull` y `git branch -d`.', 'Ramas y `merge` (lecciones 16 y 17), `push`/`pull` (lección 23) e issues (lección 26).'),
 "git-github-28": ('Forks: copiar un repositorio ajeno, clonar tu fork, remoto `upstream`, `git fetch upstream` y `git merge upstream/main`, y abrir un Pull Request desde tu fork.', 'Remotos, `clone`, `push` y `pull` (lecciones 22 y 23) y Pull Requests (lección 27).'),
 "git-github-29": ('Licencias: sin licencia no hay permiso de reutilización; MIT, Apache 2.0, GPL v3, dominio público y Creative Commons; archivo `LICENSE` y choosealicense.com.', 'Repositorios públicos y privados (lección 22) y `head` (lección 8).'),
 "git-github-30": ('Seguridad: qué no subir (contraseñas, tokens, llaves privadas, `.env`), cómo evitarlo, qué hacer si se filtra un secreto (revocarlo primero) y `git rm --cached`; el historial conserva lo borrado.', '`.gitignore` (lección 14), llaves SSH y tokens (lección 24) y `git show`.'),
 "git-github-31": ('GitHub Actions: workflows en `.github/workflows/`, YAML con `on`, `jobs`, `runs-on`, `steps`, `uses` y `run`; pestaña Actions, minutos gratuitos y secretos.', 'Push y Pull Requests (lecciones 23 y 27), secretos (lección 30) y `mkdir -p` (lección 4).'),
 "git-github-32": ('GitHub Desktop: descargarlo e instalarlo, iniciar sesión por el navegador, Configure Git (nombre y correo) y las opciones (editor y consola).', 'Configuración de Git (lección 10) y cuenta de GitHub (lección 21).'),
 "git-github-33": ('GitHub Desktop: File, Clone repository; File, New repository; Publish repository; Add local repository; equivalencias con `clone`, `init` y `push -u`.', '`clone` (lección 23) y crear repositorios en GitHub (lección 22).'),
 "git-github-34": ('GitHub Desktop: pestaña Changes, casillas de archivos, Summary y Description, Commit to main, commit parcial por líneas y Discard Changes.', '`add`, `commit` y `git diff` (lecciones 12 y 13).'),
 "git-github-35": ('GitHub Desktop: Current Branch, New Branch, Publish branch, Create Pull Request y unir ramas con Choose a branch to merge.', 'Ramas, `merge` y Pull Requests (lecciones 16, 17 y 27).'),
 "git-github-36": ('GitHub Desktop: el botón de sincronización (Fetch origin, Pull origin, Push origin, Publish, Force push origin) y su equivalencia con `fetch`, `pull` y `push`.', '`fetch`, `pull` y `push` (lección 23).'),
 "git-github-37": ('GitHub Desktop: pestaña History, Undo, Reset to Commit, Revert Changes in Commit, Discard Changes, Amend, Cherry-pick y Squash; equivalencias con `reset`, `revert` y `restore`.', 'Deshacer cambios (lección 15) y `git log` (lección 13).'),
 "git-github-38": ('GitHub Desktop: conflictos de merge con la ventana de conflictos, editor externo, Commit merge y Abort merge; equivalencias con `git add`, `git commit` y `git merge --abort`.', 'Conflictos (lección 18) y unir ramas (lecciones 17 y 35).'),
 "git-github-39": ('Cuándo usar la consola y cuándo GitHub Desktop; las dos trabajan sobre el mismo repositorio; qué hace mejor cada una.', 'Todo el curso: consola (lecciones 1 a 8), Git (9 a 20), GitHub (21 a 31) y Desktop (32 a 38).'),
 "git-github-40": ('Mini-proyecto: subir un proyecto propio a GitHub (README, `.gitignore`, commit, repositorio vacío, `push -u`), crear una rama, abrir un Pull Request, unirlo y actualizar `main`.', 'Todo el bloque de GitHub; usa las lecciones 11, 12, 14, 22, 25, 26 y 27.'),
 "python-01": ("`print()`, el intérprete ejecuta de arriba hacia abajo, texto entre comillas, comentarios con `#`.", "Es la primera lección."),
 "python-02": ("Variables y asignación con `=`; tipos `int`, `float`, `str`, `bool`; `type()`; `7` no es `\"7\"`; el último valor es el que queda.", "`print()` (lección 1)."),
 "python-03": ("`input()` y su mensaje opcional; `input()` siempre entrega texto; `int()`; `print()` con varios valores.", "Variables y `print()` (lecciones 1 y 2)."),
 "python-04": ("Operadores `+ - * / // % **`, precedencia y paréntesis; combinar `int(input())` con cuentas.", "`input()`, `int()` y variables (lecciones 2 y 3)."),
 "python-05": ("Cadenas: `+`, `*`, `len()`, f-strings con `{}`; no se suman texto y número.", "Operadores (lección 4), `input()` (lección 3) y variables (lección 2)."),
 "sql-01": ('Qué es una base de datos relacional, un motor (SGBD) y SQL; PostgreSQL y MySQL; sentencias, `;`, mayúsculas, comentarios `--`, alias `AS`.', 'Es la primera lección del curso.'),
 "sql-02": ('Tablas, filas, columnas, clave primaria y compuesta, NULL; las cuatro tablas de la tienda y cómo se relacionan por ids; `SHOW TABLES`, `DESCRIBE` y `\\dt`.', 'Qué es una base de datos y una sentencia SELECT sencilla (lección 1).'),
 "sql-03": ('`SELECT` con columnas, `*`, expresiones y alias; `CONCAT` frente a `||`; división entera frente a decimal; el error de la coma olvidada.', 'Tablas y columnas de la tienda (lección 2) y alias (lección 1).'),
 "sql-04": ('`WHERE`, operadores de comparación, `AND`/`OR`/`NOT`, precedencia y paréntesis; comparar textos (MySQL ignora mayúsculas, PostgreSQL no); comillas simples.', '`SELECT` y alias (lección 3).'),
 "sql-05": ('`IN`, `BETWEEN`, `LIKE` (`%` y `_`), `ILIKE`, `IS NULL`, por qué `= NULL` no funciona y `COALESCE`.', '`WHERE` y operadores lógicos (lección 4).'),
 "sql-06": ('`ORDER BY` (varias columnas, `DESC`, alias), `LIMIT`/`OFFSET` y paginación, `DISTINCT`, dónde van los NULL al ordenar en cada motor.', '`WHERE` y `SELECT` con expresiones (lecciones 3 y 4).'),
 "sql-07": ('`INSERT` (con columnas, varias filas), `UPDATE`, `DELETE`, el peligro de olvidar el `WHERE`, `RETURNING` (PostgreSQL).', '`SELECT`/`WHERE` para comprobar antes de cambiar (lecciones 3 y 4) y `NULL` (lección 5).'),
 "sql-08": ('Tipos de datos (enteros, `DECIMAL`, aproximados, texto, fechas, booleanos, JSON), por qué no usar `FLOAT` para dinero, `CAST` y sus diferencias entre motores.', 'Expresiones y `NULL` (lecciones 3 y 5) e `INSERT` (lección 7).'),
 "sql-09": ('`CREATE TABLE`, `PRIMARY KEY`, `NOT NULL`, `UNIQUE`, `DEFAULT`, `CHECK`, `IDENTITY`/`AUTO_INCREMENT`, `ALTER TABLE`, `DROP TABLE`.', 'Tipos de datos (lección 8) e `INSERT` (lección 7).'),
 "sql-10": ('Claves foráneas (`FOREIGN KEY ... REFERENCES`), relación 1:N, errores de integridad, `ON DELETE RESTRICT/CASCADE/SET NULL`.', '`CREATE TABLE`, `ALTER TABLE` y claves primarias (lección 9).'),
 "sql-11": ('`INNER JOIN` con alias de tabla, encadenar varios `JOIN`, `ON` frente a `WHERE`, el JOIN sin `ON`. ★ Con traza, errores comunes e idea clave.', 'Claves foráneas (lección 10) y `WHERE`/`ORDER BY` (lecciones 4 y 6).'),
 "sql-12": ('`LEFT`/`RIGHT`/`FULL` `JOIN`, `CROSS JOIN`, auto-`JOIN`, encontrar filas sin pareja con `IS NULL`, filtro en `ON` o en `WHERE`. ★', '`INNER JOIN` (lección 11) y `IS NULL` (lección 5).'),
 "sql-13": ('`COUNT`, `SUM`, `AVG`, `MIN`, `MAX`, `COUNT(DISTINCT)`, cómo tratan los NULL, `ROUND` y `COALESCE` sobre agregaciones.', '`WHERE`, `NULL` y `COALESCE` (lecciones 4 y 5).'),
 "sql-14": ('`GROUP BY`, una fila por grupo, regla de qué columnas pueden ir en el `SELECT`, orden lógico de ejecución, agrupar con `JOIN`. ★', 'Agregaciones (lección 13) y `LEFT JOIN` (lección 12).'),
 "sql-15": ('`HAVING` frente a `WHERE`, filtrar grupos, alias en `HAVING` (MySQL sí, PostgreSQL no).', '`GROUP BY` y agregaciones (lecciones 13 y 14).'),
 "sql-16": ('Subconsultas escalares, con `IN`, correlacionadas con `EXISTS`, en el `FROM`; la trampa de `NOT IN` con NULL. ★', 'Agregaciones, `GROUP BY` y `JOIN` (lecciones 11 a 15).'),
 "sql-17": ('`CASE`, conteo condicional, `UNION`/`UNION ALL`, `INTERSECT` y `EXCEPT` y su disponibilidad en cada versión de MySQL.', 'Agregaciones y subconsultas (lecciones 13 y 16).'),
 "sql-18": ('`UPPER`, `LOWER`, `CHAR_LENGTH` (y `LENGTH` en bytes en MySQL), `LEFT`, `SUBSTRING`, `POSITION`, `REPLACE`, `TRIM`, `LPAD`, `CONCAT` con NULL.', '`WHERE`, `SELECT` con expresiones y NULL (lecciones 3 a 5).'),
 "sql-19": ('Rangos de fechas, `EXTRACT`, sumar días y diferencia de fechas en cada motor, formatear fechas, agrupar por mes.', '`GROUP BY`, `HAVING` y funciones (lecciones 14, 15 y 18).'),
 "sql-20": ('Anomalías, 1FN, 2FN y 3FN, relaciones muchos a muchos con tabla de unión y clave compuesta.', 'Claves foráneas, `JOIN` y el diseño de la tienda (lecciones 10 y 11).'),
 "sql-21": ('Qué es un índice, `CREATE INDEX`, `EXPLAIN`, índices únicos y compuestos, cuándo no se usa un índice, `DROP INDEX` en cada motor.', '`WHERE`, `JOIN` y claves (lecciones 4, 10 y 11).'),
 "sql-22": ('`CREATE VIEW`, vistas actualizables y `WITH CHECK OPTION`, `CREATE OR REPLACE`, `DROP VIEW` y vistas materializadas (PostgreSQL).', '`JOIN`, `GROUP BY` y consultas complejas (lecciones 11 a 14).'),
 "sql-23": ('`BEGIN`/`COMMIT`/`ROLLBACK`, ACID, qué pasa tras un error dentro de una transacción en cada motor, DDL transaccional, `SAVEPOINT`, aislamiento.', '`INSERT`/`UPDATE`, restricciones `CHECK` (lecciones 7 y 9).'),
 "sql-24": ('CTE con `WITH`, CTE recursivas, funciones de ventana (`OVER`, `PARTITION BY`, `ROW_NUMBER`, `RANK`, `LAG`, acumulados).', 'Subconsultas, agregaciones y `GROUP BY` (lecciones 13, 14 y 16).'),
 "sql-25": ('Lo propio de PostgreSQL: `::`, `ON CONFLICT` (UPSERT), `DISTINCT ON`, `STRING_AGG`, `generate_series`, `JSONB`.', '`INSERT`, `RETURNING`, `JOIN` externos y vistas (lecciones 7, 12 y 22).'),
 "sql-26": ('Lo propio de MySQL: `AUTO_INCREMENT` y `LAST_INSERT_ID`, `INSERT IGNORE`, `ON DUPLICATE KEY UPDATE`, `GROUP_CONCAT`, `DELETE ... LIMIT`, `ENUM`.', 'UPSERT de PostgreSQL (lección 25), tipos y restricciones (lecciones 8 y 9).'),
 "sql-27": ('Proyecto de inventario: diseño con proveedores y movimientos, stock calculado con `CASE`, transacciones y detección de diferencias con CTE y `LEFT JOIN`.', 'Casi todo el curso: `JOIN`, `GROUP BY`, `HAVING`, `CASE`, CTE y claves foráneas.'),
 "sql-28": ('Proyecto de ventas: vista de totales por pedido, ingresos por mes, mejores clientes y porcentaje del total con funciones de ventana.', 'Vistas, fechas, agregaciones, `JOIN` y ventanas (lecciones 11 a 24).'),
}

# Python 6 en adelante: las notas salen de los scripts de tools/python_curso/
with open(os.path.join(ROOT, "tools/python_curso/notas.json"), encoding="utf-8") as f:
    NOTAS.update(json.load(f))

# PHP: las notas salen de los scripts de tools/php_curso/
with open(os.path.join(ROOT, "tools/php_curso/notas.json"), encoding="utf-8") as f:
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
