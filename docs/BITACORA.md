# Bitácora de ProgramApp

Registro detallado de lo que se decidió y se hizo, para poder retomar el proyecto en una conversación nueva sin explicar todo desde cero. **Se actualiza en cada cambio**: lo más reciente va al final de la sección "Historial".

Si empiezas una conversación nueva: lee este archivo completo, luego `docs/FORMATO-LECCIONES.md`, `docs/ARQUITECTURA.md` y `docs/TEMARIO.md`.

---

## 1. Qué es el proyecto

App móvil (Flutter, Android primero) para aprender a programar, con lecciones y ejercicios de dificultad creciente. Repositorio: `Sebasdi3/aprende-a-programar` (privado). El APK se compila con GitHub Actions (`.github/workflows/build-apk.yml`).

Dueño: Sebastiam (estudiante de Informática). Todo el texto de la app y de las lecciones va **en español**.

## 2. Requisitos y decisiones del dueño (no cambiar sin preguntar)

**Funcionamiento**
- Debe funcionar **sin internet**.
- La app **descarga las clases de noche, cerca de la 1:00 a. m.**, pidiéndolas a un **servidor** donde está alojado todo el material. Solo con Wi-Fi; si falla, reintenta al abrir la app; además hay un botón para bajar un curso completo cuando se quiera. (Android no garantiza la hora exacta.)
- Servidor: **Supabase**.
- Cuenta con **correo y contraseña** para guardar el progreso.

**Estructura del contenido**
- Cada lección tiene **3 a 5 ejercicios con dificultad creciente**, y **cada lección debe usar lo aprendido en la anterior**.
- **Cursos libres** (se puede abrir cualquiera), pero **lecciones estrictas**: sin aprobar una no se ve la siguiente.
- Para aprobar una lección: los ejercicios fallados **se repiten al final hasta acertarlos**.
- Ruta de cursos (orden del temario): Lógica y estructuras de datos → Git, GitHub y consola → Python → PHP → SQL → HTML y CSS → JavaScript → Laravel → Java → COBOL → Fortran. Detalle en `docs/TEMARIO.md`.
- Las lecciones las **redacta Claude** y el dueño las revisa. Primero se redactan 3 cursos completos: **Lógica, Python, y Git y consola**.

**Ejercicios**
- Quiere los 4 tipos: opción múltiple (incluye "predecir la salida"), completar el código, ordenar líneas y escribir código.
- **No hace falta mostrar la ejecución**: basta saber si el código escrito da el resultado esperado. Desde la rama `diseno-coddy` el código de Python SÍ se ejecuta de verdad (ver «Ejecución real de Python»); mostrar la consola completa como Coddy queda para el futuro.

**Flujo de trabajo con `main` (regla del dueño, 2026-12-15)**
- Cada vez que se **termine de crear un curso y se pruebe que funciona correctamente** (compila, pasa los tests y el dueño lo prueba en el teléfono), ese trabajo **se une a la rama principal (`main`)** mediante un Pull Request, **manteniendo el orden de versiones**, y todo se sigue detallando en esta bitácora.
- Cómo se aplica (interpretación de Claude; el dueño puede corregirla): una versión por curso terminado, en orden (`v0.3`, `v0.4`…; hoy `main` está en `v0.2`), con una etiqueta de Git en el commit de la unión y la entrada correspondiente en el historial. La bitácora y el README se actualizan en el mismo Pull Request. No se une un curso a medias ni sin probar.
- Estado al 2026-12-15: ningún curso se ha unido aún. Python (69) y Lógica (21) están redactados y verificados por scripts, pero **sin probar en un teléfono**; Git y consola tiene 5 de 39. Como `diseno-coddy` mezcla cambios de la app con esos cursos, la primera unión llevará la app nueva más Python.
- **Orden de unión (decidido por el dueño, 2026-12-15):** primero **Python** (`v0.3`); después los demás cursos en el orden del temario: Lógica y estructuras de datos (`v0.4`), Git, GitHub y consola (`v0.5`), PHP, SQL, HTML y CSS, JavaScript, Laravel, Java, COBOL y Fortran (una versión más por cada uno). Los números de versión son una propuesta mía. Cada curso se une cuando esté terminado y probado: si Lógica o Git ya llegaron a `main` en la unión de Python por estar en la rama, se anotará aquí, pero su versión propia se marca solo cuando se pruebe.

**Juego**
- **Racha diaria**: cuenta mínimo 1 lección aprobada al día. El día que no se hace una lección la racha **se congela** (no se pierde) y **se descongela al hacer una lección**.

**Diseño visual**
- Primero se probó estilo Mimo (oscuro y morado) y estilo Coddy.tech; **eligió el estilo Coddy.tech**: fondo casi negro, acento verde, bordes finos, letra de editor para el código, editor con barra de símbolos y consola de pruebas.
- Las maquetas (10 pantallas Mimo + 6 pantallas Coddy) están en un diseño de claude.ai llamado "Pantallas de ProgramApp" (enlace privado del dueño: https://claude.ai/artifact/J6vCxbKe5WchG1nBHF2ppU). Las pantallas Coddy son las de nombre `Coddy*` (C1 a C6).

## 3. Estructura del repositorio

```
lib/
  main.dart                 arranque; usa el tema de theme.dart
  theme.dart                colores (AppColors) y tema oscuro (buildAppTheme)
  data/
    models.dart             Exercise (4 tipos), Lesson, Course
    content_repository.dart lee index.json y las lecciones desde assets
    progress_store.dart     guarda las lecciones completadas (shared_preferences)
    code_matcher.dart       compara el código escrito con las soluciones (respaldo y comandos de consola)
  runner/
    python_runner.dart      ejecuta Python real (Pyodide en un WebView sin interfaz) + outputsMatch
  screens/
    route_screen.dart       "Cursos": lista de cursos
    course_screen.dart      mapa del curso en zigzag, por bloques, con candados
    lesson_screen.dart      teoría (usa TheoryView)
    exercise_screen.dart    cola de ejercicios, barra de progreso, resultado
  widgets/
    code_block.dart         panel de código y estilo de código
    theory_view.dart        dibuja la teoría (párrafos, `código`, bloques ```)
    exercise_views.dart     las 4 vistas de ejercicio + ExerciseController
assets/content/
  index.json                cursos, bloques (sections) y orden de lecciones
  logica/ git-github/ python/ sql/ php/   lecciones en JSON
  pglite/                    ejecutor de SQL (PostgreSQL en WebAssembly): runner.html, sql_check.js y tienda.sql se suben; el resto lo baja tools/descargar_pglite.sh
assets/pyodide/
  runner.html, worker.js    ejecutor de Python (los de este repo)
  (el resto —pyodide.*, python_stdlib.zip, pyodide-lock.json y los .whl de NumPy y Pillow— NO está en git: lo baja tools/descargar_pyodide.sh)
laboratorio/                ejemplos de escritorio con las librerías que la app no ejecuta (Tkinter, PyTorch, OCR…); ver su README
.github/workflows/
  build-apk.yml             compila el APK y corre flutter test
docs/
  BITACORA.md               este archivo
  FORMATO-LECCIONES.md      formato JSON de lecciones y ejercicios
  ARQUITECTURA.md           decisiones técnicas iniciales
  TEMARIO.md                temario completo de los 11 cursos
tools/
  python_lessons.py         genera y VERIFICA las lecciones de Python 1 a 5
  python_curso/             genera y VERIFICA las lecciones de Python 6 a 69
  logica_lessons.py         genera y VERIFICA las lecciones de Lógica 1 a 5 (traduce el pseudocódigo a Python)
  logica_curso/             genera y VERIFICA las lecciones de Lógica 6 a 21 (comun.py = intérprete ampliado)
  git_lessons.py            genera y VERIFICA las lecciones de Git y consola (ejecuta los comandos en bash)
  descargar_pglite.sh       baja PGlite 0.4.6 (PostgreSQL 17.5 en WebAssembly) de npm a assets/pglite/ (~17 MB, no se sube al repo)
  php_curso/                genera y VERIFICA las lecciones de PHP ejecutándolas con PHP real (verificar.sh; comun.py = utilidades; notas.json = «qué enseña / retoma»)
  sql_curso/                genera y VERIFICA las lecciones de SQL 1 a 28 contra PostgreSQL 16 y MySQL 8.0 reales (verificar.sh arranca los servidores; comun.py = utilidades)
  resumen_lecciones.py      escribe en docs/TEMARIO.md el detalle de las lecciones redactadas
  descargar_pyodide.sh      baja Pyodide de npm a assets/pyodide/ (lo usa el CI)
  descargar_paquetes_pyodide.py  baja NumPy y Pillow (.whl) de la CDN de Pyodide, con comprobación sha256
test/
  widget_test.dart          flujo Cursos → Python → lecciones
  code_matcher_test.dart    pruebas de la comparación de código
  python_runner_test.dart   pruebas de la comparación de salidas del ejecutor de Python
```

## 4. Cómo funciona (resumen técnico)

- **Pantallas:** Cursos → Ruta del curso → Teoría → Ejercicios → Resultado. La ruta del curso es un mapa en zigzag (como el de Duolingo), dividido en bloques (`sections` de `index.json`), que marca cada lección como aprobada (verde con ✓), actual (círculo grande con "EMPEZAR") o bloqueada (candado).
- **Ejercicios:** `ExerciseScreen` mantiene una cola de índices. Cada ejercicio se dibuja con una vista (`exercise_views.dart`) que se comunica con la barra inferior mediante un `ExerciseController` (`canCheck`, `checked`, `correct`, `evaluate`). Si se falla, el ejercicio pasa al final de la cola. Cuando la cola queda vacía, se guarda la lección como completada.
- **Completada:** se guarda el `id` de la lección en `shared_preferences` (solo local por ahora).
- **Escribir código:** si `language` es `python` y hay `tests`, se **ejecuta** con Pyodide (`lib/runner/python_runner.dart`) y se comparan las salidas de cada ejemplo. Si es `shell` (Git y consola) o el ejecutor no está disponible, `matchesSolution` normaliza ambos textos y los compara (ver `FORMATO-LECCIONES.md`).

## 5. Historial de cambios

### v0.1 — prototipo inicial (2026-12-09)
- Pantallas básicas con datos fijos, Flutter + Material.

### v0.2 — contenido desde JSON y progreso local (2026-12-09)
- Las lecciones se leen de `assets/content/` y el progreso se guarda en el teléfono (`shared_preferences`).
- Cursos con lecciones de ejemplo: Lógica 1, Git y GitHub 1, Python 1 (todas de opción múltiple). Los otros 8 cursos figuran como "Próximamente".

### Diseño — 2026-12-10 / 2026-12-11
- Se consultó al dueño y se definieron los requisitos de la sección 2.
- Se hicieron maquetas estilo Mimo y estilo Coddy en claude.ai; el dueño eligió **Coddy**.

### Rediseño estilo Coddy (2026-12-11, rama `diseno-coddy`)
- Nuevo `lib/theme.dart`: paleta (fondo `#0D1117`, panel `#161B22`, borde `#30363D`, acento verde `#3DDC97`, error `#FF7B72`, código `#79C0FF`) y tema oscuro único.
- Pantalla de cursos: tarjetas con símbolo (`Py`, `{ }`, `>_`…) y barra de avance; cursos sin lecciones con candado y "Próximamente". Título cambiado de "Mi ruta" a "Cursos" (se actualizó el test).
- Ruta del curso con **lecciones estrictas** (candado hasta aprobar la anterior).
- Ejercicios con barra de progreso, **repetición de los fallados al final** y pantalla "¡Lección aprobada!" con "N de M a la primera".
- Sin compilar ni probar en este entorno (no hay Flutter); la verificación real es el workflow del APK.

### Lecciones y 4 tipos de ejercicio (2026-12-11, rama `diseno-coddy`)
- **Formato nuevo** (ver `docs/FORMATO-LECCIONES.md`): `models.dart` ahora tiene `Exercise` sellada con `MultipleChoiceExercise` (con `code` opcional), `FillBlankExercise`, `OrderLinesExercise` y `WriteCodeExercise`. Los tipos desconocidos se ignoran.
- **Vistas nuevas** en `lib/widgets/exercise_views.dart`: opción múltiple, completar con fichas (tocar ficha para llenar un hueco, tocar el hueco para quitarla), ordenar líneas (arrastrando con el asa), escribir código (editor con barra de símbolos `( ) " " : = [ ] ⇥` y ejemplos de entrada/salida; si falla muestra pista y una solución).
- `lib/data/code_matcher.dart` + `test/code_matcher_test.dart`: comparación de código sin ejecutarlo.
- `TheoryView`: la teoría ahora admite `` `código` `` en línea y bloques ``` ```.
- **Python, lecciones 1 a 5 redactadas** (`assets/content/python/leccion-01..05.json`, 5 ejercicios cada una: opción, completar, ordenar, escribir, escribir más difícil): 1 Hola mundo, 2 Variables y tipos, 3 Entrada y salida, 4 Operadores, 5 Cadenas y f-strings. Cada una reutiliza lo anterior (variables → input → operadores con `int(input())` → f-strings y `len`).
- **Verificadas ejecutando Python real**: cada solución con cada ejemplo da la salida esperada, las salidas de los ejercicios de predecir coinciden con la opción correcta, y el orden de cada ejercicio de ordenar es único (se probaron todas las permutaciones).
- `index.json`: el curso Python ahora lista las 5 lecciones.
- `tools/python_lessons.py`: script que genera los JSON de Python y los verifica.
- Esta bitácora y `docs/FORMATO-LECCIONES.md` creados.
- **Sin compilar**: igual que arriba, no se pudo ejecutar Flutter aquí; puede haber errores de compilación o de diseño que aparezcan en el primer build.

### Lógica y estructuras de datos, lecciones 1 a 5 (2026-12-12, rama `diseno-coddy`)
- Redactadas las 5 primeras: 1 Qué es un algoritmo, 2 Pseudocódigo y diagramas de flujo, 3 Variables y tipos de datos, 4 Operadores, 5 Condicionales (`assets/content/logica/leccion-01..05.json`, 5 ejercicios cada una). La lección 1 se rehízo (antes tenía 3 preguntas de opción múltiple).
- **Pseudocódigo en español, estilo PSeInt**: `Inicio`/`Fin`, `Escribir`, `Leer`, asignación `<-`, `Si … Entonces … Sino … FinSi`, operadores `MOD`, `DIV`, `Y`, `O`, `NO`, `=` compara, `<>` distinto, `Verdadero`/`Falso`. `Escribir a, b` muestra los valores pegados, sin espacios. Cualquier lección futura de Lógica debe respetar estas convenciones.
- **El curso de Lógica no usa "escribir código"**: el pseudocódigo no se puede comprobar de forma fiable, así que usa opción múltiple (predecir/seguir el algoritmo), completar y ordenar.
- `tools/logica_lessons.py` traduce el pseudocódigo a Python y lo ejecuta: verifica las salidas de los ejercicios de predecir, de completar y de ordenar, y que cada orden sea único (con la regla de que `Inicio` va primero y `Fin` al final). El ejercicio de ordenar de la lección 1 (cajero) es texto libre y no se puede verificar así.
- `index.json`: el curso Lógica ahora lista las 5 lecciones.

### Limitación detectada: "escribir código" no ejecuta (2026-12-12) — RESUELTA para Python el 2026-12-14
- El dueño preguntó si habría problema al escribir el código "a su manera" (otros nombres de variables u otra forma válida). **Sí**: hoy la app solo compara con las `solutions` escritas de antemano, así que una solución válida pero no prevista se marca mal. Los enunciados fijan los nombres de variables como parche.
- Lo correcto, y lo que pidió el dueño ("saber si el código da el resultado esperado"), es **ejecutar** el código con las entradas de los ejemplos y comparar la salida. Para Python se puede hacer sin internet con Pyodide (Python dentro de un WebView, unos 10 MB). Las lecciones ya traen `tests` con entrada y salida, así que no hay que reescribirlas: solo cambia el comprobador. Para otros lenguajes se evaluará caso por caso (JavaScript en el WebView, SQL con SQLite; PHP, Java y COBOL son más difíciles).
- Queda como **siguiente prioridad después de las primeras lecciones de los 3 cursos**.

### Git, GitHub y consola, lecciones 1 a 5 (2026-12-13, rama `diseno-coddy`)
- Redactadas siguiendo el orden del temario (Bloque A, consola Git Bash): 1 Qué es una consola y cómo abrir Git Bash, 2 Moverse (`pwd`, `ls`, `cd`), 3 Rutas absolutas y relativas, 4 Crear y organizar (`mkdir`, `touch`, `cp`, `mv`), 5 Borrar con cuidado (`rm`). Archivos `assets/content/git-github/leccion-01..05.json`, 5 ejercicios cada una.
- **La lección 1 se reemplazó**: antes era "Qué es Git y qué es GitHub" (3 preguntas de opción múltiple). Ese contenido corresponde a las lecciones 9 (control de versiones) y 21 (qué es GitHub) del temario y se reescribirá allí. Su `id` (`git-github-01`) se mantiene, así que el progreso guardado sigue valiendo.
- **Estructura de carpetas común** de las lecciones 2 a 5: `~` (= `/c/Users/ana` en Git Bash) con `Documentos/` y `proyectos/` (que tiene `notas.txt` y `web/` con `index.html` y `estilos.css`). Las lecciones nuevas del curso deben seguir usándola y decir siempre desde qué carpeta se parte.
- **Ejercicios de escribir en este curso**: la persona escribe comandos de consola (`cd proyectos/web`, `rm -r web`…). Siguen sin ejecutarse: se comparan con las formas válidas que se listaron. Como los comandos tienen pocas variantes, esto funciona mejor que con Python, pero un comando válido no previsto se marcaría mal (ver la limitación de abajo).
- `tools/git_lessons.py` **ejecuta de verdad cada comando en bash** en una carpeta temporal con esa estructura: comprueba las salidas de los ejercicios de predecir, de completar y de ordenar (con orden único), que todas las soluciones de "escribir" dejen exactamente el mismo estado (carpeta final y archivos), y los ejemplos de la teoría.
- **Cambio en el ordenar líneas** (`lib/widgets/exercise_views.dart`): ahora las líneas se comparan por su texto, no por su posición original. Antes, un ejercicio con dos líneas idénticas (el de la lección 5 tiene dos `ls`) habría marcado mal a quien las pusiera al revés.
- `index.json`: el curso Git ahora lista las 5 lecciones. Con esto, los 3 primeros cursos tienen sus 5 primeras lecciones.

### Git, GitHub y consola, lecciones 21 a 40: curso completo (2026-12-17, rama `git-curso-completo`)
- Redactadas las lecciones 21 a 40: GitHub (21 cuenta, 22 repositorio remoto, 23 clone/push/pull/fetch, 24 token y SSH, 25 README y Markdown, 26 issues, 27 Pull Requests, 28 forks, 29 licencias, 30 seguridad, 31 GitHub Actions), GitHub Desktop (32 a 38), comparación consola/Desktop (39) y el **mini-proyecto (40)**. Con esto el curso queda en 40 lecciones; `index.json` ya las lista y `docs/TEMARIO.md` las marca con ✅.
- **GitHub simulado para verificar**: `tools/git_curso/comun.py` redirige `https://github.com/` a repositorios remotos locales (`url.<ruta>.insteadOf`) y ofrece `gh_repo`, `gh_otra` (otra persona sube un commit), `gh_fork` y `gh_merge_pr` (el botón Merge pull request). Así `clone`, `push -u`, `fetch`, `pull`, forks, `upstream` y el flujo completo de un Pull Request se ejecutan de verdad, sin internet ni cuenta. Scripts: `bloque_c1.py` (21-26), `bloque_c2.py` (27-31) y `bloque_d.py` (32-40).
- Qué NO se puede ejecutar y cómo se cuidó: las pantallas de GitHub (crear cuenta, formulario de repositorio, revisión de PR, Settings, pestaña Actions) y todo GitHub Desktop son interfaz gráfica. Los nombres de menús y botones se comprobaron contra la documentación oficial de GitHub y de GitHub Desktop (diciembre de 2026), y de cada acción de Desktop se verifica con Git real su equivalente en consola. Las lecciones avisan que los nombres exactos pueden variar. `ssh-keygen` se ejecuta en la verificación pero su diálogo interactivo se escribió a mano; el ejercicio de `ssh -T` solo es texto.
- Datos que conviene revisar de vez en cuando porque cambian: la versión de `actions/checkout` (las lecciones usan `@v6`; el workflow de la app todavía usa `@v4`), los 2.000 minutos mensuales de Actions del plan Free para repositorios privados, y el camino de menús para crear un token (Settings, Developer settings, Personal access tokens, Fine-grained tokens).
- Mejora en las utilidades: cada comando de Git avanza el reloj un minuto (función `git` en `sh`), así los historiales de las transcripciones salen en orden realista y siguen siendo reproducibles. Todas las lecciones 6 a 40 se regeneraron con eso.
- Hay lecciones con salidas parecidas a las de GitHub pero no idénticas: la consola real muestra además líneas de progreso (`Enumerating objects`...) y el aviso `remote: Create a pull request...`; las lecciones lo mencionan.
- Pendiente: lanzar **Actions, Build APK, Run workflow** eligiendo la rama `git-curso-completo` y probar las 40 lecciones en un teléfono; luego unir a `diseno-coddy`/`main`. El workflow solo corre en push a `main` o a mano.

### Git, GitHub y consola, lecciones 6 a 20 (2026-12-16, rama `diseno-coddy`)
- Redactadas las lecciones 6 a 20 del temario: Bloque A completo (6 `cat`/`echo`/redirección, 7 tuberías y `grep`, 8 atajos) y Bloque B completo (9 control de versiones, 10 configurar Git, 11 `init`/`status`, 12 `add`/`commit`, 13 `log`/`diff`, 14 `.gitignore`, 15 `restore`/`reset`/`revert`, 16 ramas, 17 `merge`, 18 conflictos, 19 `stash`, 20 `tag`). Archivos `assets/content/git-github/leccion-06..20.json`, 5 ejercicios cada una, y `index.json` pasó a listar 20 lecciones (después se completaron las 40, ver la entrada siguiente).
- **Por qué faltaban**: en GitHub solo existían las lecciones 1 a 5 (revisado en las 3 ramas, el historial y la API; no hay PR, forks, etiquetas ni releases). Las lecciones 6 a 39 no estaban en el repositorio, así que se escribieron de nuevo siguiendo `docs/TEMARIO.md` y `docs/FORMATO-LECCIONES.md`.
- **Cómo se verificaron**: nuevo `tools/git_curso/` (`comun.py` y un script por bloque: `bloque_a2.py` lecciones 6-8, `bloque_b1.py` 9-14, `bloque_b2.py` 15-20). **Ejecutan Git y bash de verdad** en una carpeta temporal (misma estructura de `~` de las lecciones 1 a 5): comprueban las salidas de los ejercicios de predecir, completar y ordenar (con orden único), que todas las soluciones de "escribir" dejen exactamente el mismo estado del repositorio (`probe`: estado, log, ramas, stash, etiquetas) y que las transcripciones de la teoría sean salidas reales. Autor, fecha y rama inicial van fijos por variables de entorno, así que el resultado es reproducible y no toca el `~/.gitconfig` de nadie. Los hashes que se ven en la teoría son de ejemplo (los reales cambian).
- Durante la redacción el verificador encontró y obligó a corregir 5 ejercicios de ordenar con más de un orden válido.
- Las opciones de opción múltiple se barajan de forma estable (según el enunciado), para que la respuesta correcta no quede siempre en la primera posición.
- Para regenerar: `cd tools/git_curso && python3 bloque_b2.py ../../assets/content/git-github` (idem los otros dos), luego `python3 tools/resumen_lecciones.py` para actualizar el temario.
- Limitación conocida: los ejercicios de escribir se comparan con la lista de `solutions`; un comando válido no previsto se marcaría mal. Los editores (por ejemplo vim al hacer un merge) no se simulan; la teoría avisa y usa `--no-edit`.
- No se compiló ninguna APK con estos cambios (no hay Flutter en el entorno de redacción). Pendiente: lanzar el workflow **Build APK** sobre `diseno-coddy` y probar las lecciones en un teléfono.

### Primer APK de la rama `diseno-coddy` y temario detallado (2026-12-13)
- Se lanzó a mano el workflow **Build APK** sobre la rama `diseno-coddy` (el workflow solo se ejecuta automáticamente al hacer push a `main`; en otras ramas hay que lanzarlo con `workflow_dispatch`, por ejemplo `gh workflow run build-apk.yml --ref diseno-coddy`). Ejecución: https://github.com/Sebasdi3/aprende-a-programar/actions/runs/49186501680
- **Resultado: compiló bien y pasaron los 5 tests de ese momento** (`flutter test`; hoy hay más pruebas, por ejemplo `test/python_runner_test.dart`), con el rediseño Coddy, los 4 tipos de ejercicio y las 15 lecciones. Tardó 7 min 16 s. Queda pendiente la revisión visual en un teléfono: que compile no garantiza que se vea bien.
- El APK queda como artefacto `programapp-apk` de esa ejecución (un .zip con `app-release.apk`; GitHub lo guarda 90 días). Desde el entorno de Claude no se pudo descargar (la red bloquea el servidor de artefactos), así que el dueño lo descarga desde la página de la ejecución. Para instalarlo en Android hay que permitir "instalar apps de origen desconocido".
- `docs/TEMARIO.md` ahora tiene: (a) una línea de **estado actual** en las reglas generales, (b) ✅ junto a las 15 lecciones ya redactadas, y (c) la sección **«Lecciones ya redactadas (detalle)»**, generada por `tools/resumen_lecciones.py`, con por cada lección: identificador y archivo, qué enseña, qué retoma de las anteriores, tamaño de la teoría y la descripción de sus ejercicios (tipo, enunciado y tamaño).
- **Regla de ejercicios por lección sin decidir:** ver la sección 6, punto 3.
- **Al redactar una lección nueva:** añadir su nota «qué enseña / retoma» en el diccionario `NOTAS` de `tools/resumen_lecciones.py`, ejecutarlo (`python3 tools/resumen_lecciones.py`) para actualizar el temario, y marcar la lección con ✅ en la lista del curso.

### Ejecución real de Python (2026-12-14, rama `diseno-coddy`)
- **Motor:** Pyodide 314.0.8 (Python 3.14 en WebAssembly), 100 % sin conexión. Corre en un *Web Worker* dentro de un WebView sin interfaz (`flutter_inappwebview ^6.1.5`, `HeadlessInAppWebView`).
- `assets/pyodide/runner.html` (maneja el worker: `warmUp()`, `runPython(codigo, entradas, timeoutMs)`; si el programa se cuelga, mata y reinicia el worker) y `assets/pyodide/worker.js` (módulo; ejecuta con `input()` simulado y `print` capturado, tope de 50 000 caracteres, devuelve `{ok,out,error,line}`; `line` es la línea del código de la persona).
- **Los archivos de Pyodide (~14 MB) NO están en el repo** (`.gitignore`): `tools/descargar_pyodide.sh` los baja de npm a `assets/pyodide/`; el workflow lo ejecuta antes de compilar. Para probar en local hay que correrlo una vez.
- `lib/runner/python_runner.dart`: `PythonRunner.instance` (reemplazable en pruebas), `RunResult`, `RunnerUnavailable`, `outputsMatch` (ignora espacios al final de línea y líneas vacías en los extremos) y un mini servidor `HttpServer` en localhost que entrega los assets con el MIME correcto (`.mjs`, `.wasm`).
- `ExerciseController.evaluate` ahora es asíncrono (`Future<bool>`), con estado `checking` (botón «Comprobando…»).
- `WriteCodeView`: botón **Probar** (no cuenta como intento) y panel **CONSOLA** con ✓/✗ por ejemplo, salida obtenida, error de Python con línea y «Se esperaba». Al **Comprobar** se ejecutan todos los ejemplos. Si el ejecutor falla (p. ej. WebView no disponible), se avisa y se usa el comparador de soluciones como respaldo.
- `WriteCodeExercise.language` (`python` por defecto, `shell` para Git y consola); los generadores lo escriben en los JSON. Los comandos de consola **siguen sin ejecutarse**.
- Workflow: paso «Descargar Pyodide» y paso que añade al `AndroidManifest.xml` el permiso `INTERNET` y `usesCleartextTraffic="true"` (necesarios para el servidor local; la app sigue sin usar internet).
- Primer intento de compilación falló: `flutter_inappwebview_android 1.1.3` usa `proguard-android.txt`, que el Gradle actual rechaza. El workflow lo parchea tras `flutter pub get` (cambia a `proguard-android-optimize.txt`). Si se actualiza el plugin y el parche sobra, quitar ese paso.
- Compilación correcta (tests + APK): https://github.com/Sebasdi3/aprende-a-programar/actions/runs/49283630636
- **Mayúsculas (2026-12-14):** al probar, `print("hola mundo")` fallaba contra `Hola mundo`. Ahora se acepta ignorando mayúsculas/minúsculas (la consola avisa «aceptado, pero ojo con las mayúsculas»), salvo en ejercicios cuyas soluciones usan `upper/lower/title/capitalize/swapcase/casefold`, donde se exige exacto. Los espacios al final de línea y líneas vacías en los extremos ya se ignoraban.
- **Espacios (2026-12-14):** el dueño aclaró que lo importante es la sintaxis. Ahora también se ignora el número de espacios dentro de cada línea de la salida (varios seguidos = uno), salvo en ejercicios cuyas soluciones usan `sep=`, `end=`, `ljust`, `rjust`, `center`, `zfill`, `expandtabs` o `\t`. El espaciado del código ya no importaba (se ejecuta). El aviso de la consola es «aceptado; la salida difiere en mayúsculas o espacios».
- **Verificado:** el runner + worker en Chromium real (Playwright): las 30 combinaciones solución × ejemplo de las lecciones de Python pasan; error en tiempo de ejecución con línea, `SyntaxError`, `EOFError` si pide más datos, y `while True` cortado a los 2 s con reinicio correcto. Test unitario de `outputsMatch`.
- **NO verificado:** la parte Flutter/WebView en un teléfono (aquí no hay Flutter ni Android; solo compila y pasa tests en CI). Riesgos: el primer arranque de Python puede tardar varios segundos (se precarga al abrir un ejercicio de escribir); el APK crece ~14 MB; versión de `flutter_inappwebview` no resuelta localmente (pub.dev no es accesible desde el entorno del agente).
- Con esto queda **resuelta** la limitación descrita arriba (entrada del 2026-12-12) para Python: variables con otros nombres o soluciones distintas pasan si dan la salida correcta. Ojo: un programa que imprima la salida a mano podría pasar los ejemplos visibles; por eso conviene 2 o más ejemplos por ejercicio (ya hay en varios).

### Curso de Python completo: lecciones 6 a 69 (2026-12-14, rama `diseno-coddy`)
- El dueño pidió terminar todas las lecciones de Python. Redactadas las 64 que faltaban (`leccion-06.json` … `leccion-69.json`), 5 ejercicios cada una, en el orden del temario. **Python queda completo: 69 lecciones.** `index.json` actualizado.
- Las ★ llevan analogía, ejemplo, traza, errores comunes e idea clave, y un ejercicio de corregir el error (`write_code` con `starter` roto).
- Generadores en `tools/python_curso/`. Verifican: salidas de predecir/completar/ordenar, orden único, que las soluciones pasen sus ejemplos y que el código inicial roto falle. Las opciones se barajan.
- **En la app no hay numpy, torch, Tkinter, requests ni librerías de OCR**: en esas lecciones los ejercicios de escribir practican la lógica en Python puro; la sintaxis de la librería va en teoría, opción múltiple, completar y ordenar.
- Verificado: los 149 ejercicios de escribir Python (lecciones 1 a 69), en el `runner.html` con Pyodide en Chromium: 327 ejecuciones sin fallos.
- **Sin ejecutar** (solo sintaxis comprobada, o no comprobable): los ejemplos de Tkinter (32, 35, 69), requests (34), PaddleOCR (51) y algunos de Tesseract/OpenCV que leen archivos (50, 52). Los bloques de teoría de librerías no se probaron uno por uno. Conviene revisarlos en una computadora.
- APK compilado y pruebas pasadas con las 69 lecciones: https://github.com/Sebasdi3/aprende-a-programar/actions/runs/49414524397
- Pendiente de revisión del dueño: el contenido y la dificultad. Escribir programas largos en el teléfono puede ser incómodo.

### Mapa de lecciones, NumPy/Pillow y laboratorio (2026-12-15, rama `diseno-coddy`)
- **Mapa tipo Duolingo** en `lib/screens/course_screen.dart`: camino en zigzag con nodos circulares (hecho, actual con "EMPEZAR", bloqueado), encabezados por bloque y la vista se centra en la lección actual. Los bloques salen de `sections` en `assets/content/index.json` (`from` = número de lección). Pendiente de revisión visual en el teléfono (no se pudo compilar Flutter en el entorno de trabajo; lo compila el CI). Sin líneas que unan los nodos, a propósito.
- **NumPy y Pillow en la app**: `tools/descargar_paquetes_pyodide.py` baja los `.whl` de la CDN de Pyodide (con sha256 del lock) a `assets/pyodide/` (ignorados por git); `worker.js` los carga solo si el programa los importa (`loadPackagesFromImports`). OpenCV no se incluye (pesa mucho); `import cv2` da un mensaje claro. El CI sí descargó los `.whl` (NumPy 2.4.6 ≈ 2,9 MB, Pillow 12.2.0 ≈ 1 MB; compiló y pasó las pruebas: https://github.com/Sebasdi3/aprende-a-programar/actions/runs/49509543005). **Falta probar `import numpy` en el teléfono**: aquí no se pudo cargar (la CDN está bloqueada). Las lecciones 40+ no se cambiaron para usarlos.
- **Laboratorio de escritorio** en `laboratorio/` (8 ejemplos reales: Tkinter, NumPy, PyTorch, Tesseract, PDF/Word, CRNN+CTC). 03 a 08 ejecutados; 01 y 02 (Tkinter) solo sintaxis.
- Siguiente idea: botón "Probar en tu computadora" en las lecciones que lo necesiten; versión de escritorio de la app.

### Curso de Lógica completo: lecciones 6 a 21 (2026-12-15, rama `diseno-coddy`)
- El dueño pidió crear todas las lecciones de Lógica y estructuras de datos. Redactadas las 16 que faltaban (`assets/content/logica/leccion-06.json` … `leccion-21.json`), 5 ejercicios cada una, siguiendo `docs/TEMARIO.md`: **Lógica queda completa con 21 lecciones** (19 temas + 2 mini-proyectos).
  - Bloque A: 6 Ciclos, 7 Tablas de seguimiento, 8 Funciones.
  - Bloque B: 9 Listas, 10 Cadenas, 11 Diccionarios y conjuntos, 12 Pilas y colas, 13 Listas enlazadas, 14 Árboles, 15 Grafos.
  - Bloque C: 16 Búsqueda, 17 Ordenamiento, 18 Recursión, 19 Big O.
  - Mini-proyectos (se numeran 20 y 21): 20 Adivina el número, 21 Agenda de contactos. `index.json` tiene una sección nueva «Mini-proyectos» (`from: 20`).
- **Convenciones nuevas del pseudocódigo** (se suman a las de la lección 5; las lecciones futuras deben respetarlas):
  - Ciclos: `Mientras cond Hacer … FinMientras`; `Para i <- a Hasta b Hacer … FinPara` (b se incluye; `Con Paso k` opcional); `Para cada x En coleccion Hacer … FinPara`.
  - Funciones: `Funcion nombre(a, b) … Retornar valor … FinFuncion`; se definen antes de usarlas.
  - **Las posiciones de listas y textos empiezan en 0** (como en Python y casi todos los lenguajes), no en 1 como en PSeInt. Decisión mía, conviene que el dueño la confirme.
  - `Longitud(x)`, `Agregar c, x`, `Borrar c, pos_o_clave`, `Sacar(pila)` (quita y devuelve el último), `SacarPrimero(cola)`, `Contiene(c, x)`, `Conjunto([...])`, `Mayusculas(t)`, `Minusculas(t)`, diccionarios `{"a": 1}`, `Nodo(valor)` con `.valor .siguiente .izquierdo .derecho`, y `Nulo`.
  - Con listas y diccionarios `b <- a` NO copia (apuntan a lo mismo); la lección 9 lo explica y las funciones modifican la estructura que reciben.
  - `Escribir` de una lista, conjunto o diccionario muestra `[1, 2]`, `{1, 2}`, `{"a": 1}` (textos con comillas dobles dentro de la estructura); los conjuntos se muestran ordenados.
  - `Leer` convierte a número si puede; un teléfono como `0414-111` queda como texto, pero `0414` se leería como 414 (evitar en ejercicios).
- **Generadores** en `tools/logica_curso/` (`comun.py` + `bloque_a.py`, `bloque_b.py`, `bloque_c.py`): traducen el pseudocódigo a Python y lo ejecutan. Verifican: salida de cada ejercicio de predecir (y que la opción correcta sea esa salida cuando es literal), que los de completar den la salida esperada, **que el orden de los ejercicios de ordenar sea único** (se prueban todas las permutaciones distintas; máximo 8 líneas) y que los ciclos y recursiones infinitas de ejemplo de verdad no terminen (límite de 20 000 vueltas). Las tablas de seguimiento de la lección 7 se generan ejecutando el algoritmo. Las opciones y fichas se barajan con semilla fija. Uso: `cd tools/logica_curso && python3 bloque_a.py ../../assets/content/logica` (igual con `bloque_b.py` y `bloque_c.py`). Las lecciones 1 a 5 siguen en `tools/logica_lessons.py` y no se tocaron.
- Problemas que detectó el verificador y se corrigieron: en la lección 9 el ejercicio de «mayor de la lista» aceptaba también imprimir dentro del `Si` (cambió la lista a `[3, 9, 12, 4]`); en la 19 un ordenar con dos `FinPara` seguidos era ambiguo (se cambió por «dividir n a la mitad»). Regla: en un ejercicio de ordenar no poner dos líneas que solo se distingan por la sangría.
- El curso sigue sin ejercicios de «escribir código» (el pseudocódigo no se puede comprobar de forma fiable). Las lecciones 20 y 21 son proyectos pero se resuelven con los mismos 3 tipos: predecir, completar y ordenar.
- **Sin compilar ni probar en un teléfono.** Los JSON usan el mismo formato de siempre, pero hay lecciones con código largo (la 15, 17 y 21 pasan de 20 líneas en un ejercicio de predecir): conviene mirar en el teléfono si el panel de código se lee bien. Pendiente de revisión del dueño: contenido y dificultad.

### Curso de SQL completo con PostgreSQL y MySQL: lecciones 1 a 28 (2026-12-19, rama `sql-curso-completo`, ramificada de `git-curso-completo`)
- **Pedido del dueño:** armar las clases de SQL siendo didáctico, anotando todo en la bitácora y en los demás documentos, con mucho detalle, muy pedagógico y con dificultad creciente; empezar **desde cero**; usar **PostgreSQL y MySQL**; seguir el estilo del repositorio; y que cada lección tenga 5 ejercicios de PostgreSQL y 5 de MySQL «o intercalar las lecciones», a elección mía.
- **Decisión (mía, el dueño puede cambiarla): las lecciones alternan el motor de práctica.** Las impares practican con PostgreSQL y las pares con MySQL; cada lección sigue teniendo **5 ejercicios** (como el resto de la app), no 10. A cambio, **la teoría de todas las lecciones explica los dos motores** y muestra, con resultados reales, dónde se comportan distinto. Razón: 10 ejercicios por lección rompían la regla de 3 a 5 y alargaban mucho cada lección; alternar da la misma práctica total en cada motor (14 lecciones por motor) sin repetir conceptos.
- **28 lecciones** (el temario antiguo tenía 18 más un proyecto; se ampliaron porque el dueño pidió mucho detalle y porque PostgreSQL y MySQL exigen explicar diferencias). Bloques del mapa (`index.json`): Primeros pasos (1-2), Consultar datos (3-6), Modificar datos y crear tablas (7-10), Unir y resumir datos (11-15), Consultas avanzadas (16-19), Diseño, rendimiento y seguridad de los datos (20-24), Cada motor a su manera (25-26), Proyectos (27-28). Lista completa en `docs/TEMARIO.md` §5 y el detalle de cada lección (qué enseña, qué retoma, ejercicios) en la sección generada.
- **Lecciones ★** (temas de énfasis, con analogía, paso a paso, errores comunes, idea clave y un ejercicio de corregir el error con `starter` roto): 11 `INNER JOIN`, 12 `LEFT/RIGHT/FULL/CROSS` y auto-`JOIN`, 14 `GROUP BY` y 16 subconsultas.
- **Base común «tienda»** (`tools/sql_curso/comun.py`, constante `BASE`): `clientes` (6), `productos` (8), `pedidos` (7) y `detalle_pedido` (11), con sintaxis válida en los dos motores y un cliente sin pedidos y dos sin correo (para enseñar `LEFT JOIN` y `NULL`). Las claves foráneas se agregan en la lección 10. Los mini-proyectos agregan `proveedores` y `movimientos` (27) y la vista `v_ventas` (28).
- **Cómo se comprueba un ejercicio de escribir SQL en la app** (primera versión, que sigue siendo la base; ver la entrada siguiente para la ejecución real): se compara con una lista de soluciones usando un normalizador propio de SQL (`normalizeSql` en `lib/data/code_matcher.dart`; ver `docs/FORMATO-LECCIONES.md`). Es un cambio de **Dart sin compilar ni probar** (aquí no hay Flutter): `matchesSolution` recibe `language`, `exercise_views.dart` muestra «RESULTADO ESPERADO», una pista con `--` y una barra de símbolos para SQL (`( ) ' ' , ; * =`), y `test/code_matcher_test.dart` tiene 5 pruebas nuevas de SQL. Las 5 pruebas se ejecutaron contra el port equivalente en Python (`norm_sql`), pero **no** contra el Dart: lo comprobará el CI al subir la rama.
- **Verificación (lo que sí se ejecutó):** `tools/sql_curso/verificar.sh` arranca PostgreSQL 16.16 y MySQL 8.0.46 reales y comprueba, en las 28 lecciones: todos los resultados y mensajes de error que muestra la teoría (son la respuesta real del motor); cada opción correcta de «predecir»; que todas las soluciones de cada ejercicio de escribir den el mismo resultado (o el mismo estado de las tablas), y también en el otro motor salvo en los ejercicios marcados `ambos=False` (cosas exclusivas de un motor: `pg_indexes`, `ON CONFLICT`, `RETURNING`, `GROUP_CONCAT`…); que el código roto de los ejercicios de corregir falle; y que el orden de los ejercicios de ordenar sea único (se probaron todas las permutaciones). Eso encontró errores míos antes de publicar (por ejemplo, `decimal` es palabra reservada en MySQL, y los `DOUBLE` se mostraban redondeados).
- **Diferencias entre motores que el curso enseña** (todas con salida real): mayúsculas y tildes al comparar textos (MySQL las ignora, PostgreSQL no), `||` (concatenar en PostgreSQL, `OR` en MySQL), `7 / 2` (3 frente a 3.5000), comillas dobles, orden de los NULL en `ORDER BY`, `LIMIT a, b`, `JOIN` sin `ON` (error frente a producto cartesiano), `FULL JOIN` (solo PostgreSQL), `HAVING` con alias, `LENGTH` (bytes en MySQL), `CONCAT` con NULL, fechas (`+ 30` / `DATE_ADD`, resta / `DATEDIFF`, `TO_CHAR` / `DATE_FORMAT`), `CAST` inválido (error frente a 0.00), booleanos (`t`/`f` frente a 1/0), `DROP INDEX`, `ALTER COLUMN TYPE` frente a `MODIFY`, comportamiento tras un error dentro de una transacción, DDL transaccional, `INTERSECT`/`EXCEPT` (MySQL desde 8.0.31), UPSERT, `DISTINCT ON`, `JSONB`, `AUTO_INCREMENT`, `INSERT IGNORE`.
- **Limitaciones conocidas:**
  - La comparación es por texto: una consulta correcta pero escrita de otra forma (otros alias, otro orden de las condiciones, `JOIN` en otro orden, subconsulta en lugar de `JOIN`) puede marcarse mal. Se mitigó listando variantes razonables y fijando los alias en el enunciado, pero **no es exhaustivo**; si al probar en el teléfono una respuesta válida se rechaza, se agrega a `solutions` en el script del bloque y se regenera.
  - Las tablas ordenadas por texto dependen de la collation. El verificador usó PostgreSQL con `C.UTF-8` y MySQL con `utf8mb4_0900_ai_ci` (el valor por defecto de MySQL 8). Los datos de ejemplo se eligieron para que el orden sea el mismo en cualquier collation habitual, pero en un servidor con otra configuración las tildes podrían ordenarse distinto.
  - Los planes de `EXPLAIN` de la lección 21 son los reales de esas versiones; los costos exactos variarán en otras (la teoría lo avisa).
  - Contenido y dificultad **pendientes de revisión del dueño**; no se probó en un teléfono.
- **Dónde quedó el trabajo:** rama local `sql-curso-completo` (desde `git-curso-completo`); **no se subió a GitHub** (el entorno de Claude no tiene credenciales). Se entrega como paquete de Git (`git bundle`) y parche para que el dueño haga el `push`/Pull Request.
- Archivos: `assets/content/sql/leccion-01.json` … `leccion-28.json`; `assets/content/index.json` (curso `sql` con 28 lecciones y 8 bloques); `tools/sql_curso/` (`comun.py`, `verificar.sh`, `bloque_a.py` … `bloque_g.py`); `tools/resumen_lecciones.py` (notas de las 28 lecciones); `docs/TEMARIO.md`, `docs/FORMATO-LECCIONES.md`, `README.md` y esta bitácora; `lib/data/code_matcher.dart`, `lib/data/models.dart`, `lib/widgets/exercise_views.dart` y `test/code_matcher_test.dart`.

### SQL: ejecución real en la app con PGlite (sistema mixto) (2026-12-19, rama `sql-curso-completo`)
- **Qué se acordó con el dueño:** que la app pueda ejecutar SQL de verdad donde sea preciso y deje el resto como estaba. PostgreSQL se ejecuta con PGlite (PostgreSQL real compilado a WebAssembly); MySQL **no tiene** equivalente usable en un teléfono (se buscó: solo hay un emulador de Linux completo en el navegador, experimental), así que sus ejercicios exclusivos se siguen comparando por texto.
- **Regla de calificación de un ejercicio de escribir SQL** (en `_evaluate` de `exercise_views.dart`): 1) si el texto coincide con alguna solución (normalizador), es correcto; 2) si no, y el ejercicio tiene `exec`, se ejecuta la consulta de la persona y `solutions[0]` en PGlite, cada una dentro de una transacción que se deshace, y se comparan los resultados (con `ORDER BY` importa el orden; si no, no; los decimales equivalentes como 25.00 y 25 son iguales; los nombres de columna importan solo cuando el ejercicio pide alias); 3) si PGlite no está disponible, solo vale el texto. Así se acepta cualquier forma correcta de escribir la consulta, que era el punto débil de la comparación por texto.
- **Qué ejercicios se ejecutan:** 32 de los 34 ejercicios de escribir. Quedan solo por texto el 5 de la lección 23 (transacciones: `BEGIN`/`COMMIT` chocan con la transacción que usa el calificador para deshacer) y el 5 de la lección 26 (`GROUP_CONCAT`, exclusivo de MySQL). Dentro de los 32, dos variantes de la lección 6 con `LIMIT 3, 3` (solo MySQL) valen únicamente por texto.
- **Protecciones del calificador** (`assets/pglite/sql_check.js`): en las lecciones de MySQL se rechaza por resultado la sintaxis que solo existe en PostgreSQL (`::`, `ILIKE`, `RETURNING`, `||`, `FULL JOIN`, `INTERVAL '…'`, etc.), para no «enseñar» PostgreSQL en una lección de MySQL; se rechazan transacciones en ejercicios que no las usan (romperían el aislamiento); y se bloquean `RECURSIVE`, `GENERATE_SERIES` y `PG_SLEEP` salvo que la solución los use, porque PGlite corre en el mismo hilo y una consulta sin fin colgaría el ejecutor.
- **Qué cambió en el código:** `assets/pglite/` (`runner.html`, `sql_check.js`, `tienda.sql` generado por `tools/sql_curso/exportar_base.py`), `lib/runner/sql_runner.dart` (puente con el WebView, mismo patrón que `PyodideRunner`), `lib/runner/python_runner.dart` (el servidor local de assets pasó a ser la clase pública `LocalAssetServer(folder, index)`, compartida por Python y SQL), `lib/data/models.dart` (`SqlExec`), `lib/widgets/exercise_views.dart` (calificación por resultado, botón «Probar» y consola con la tabla o el error del motor), `pubspec.yaml`, `.gitignore` y `tools/descargar_pglite.sh`. En el CI (`.github/workflows/build-apk.yml`) hay dos pasos nuevos: descargar PGlite y ejecutar `probar_pglite.mjs`. (Se subieron en un commit aparte porque el primer token no tenía permiso `workflow`.) OJO: ese workflow solo se dispara con un `push` a `main` o a mano (`workflow_dispatch`), no con ramas ni con Pull Requests. `tools/sql_curso/comun.py` agrega el campo `exec` a los ejercicios y `verificar.sh` exporta la base.
- **Versión elegida y por qué:** PGlite **0.4.6**, que trae **PostgreSQL 17.5**. Las 0.5.x traen PostgreSQL 18 y las 0.6.x una 19 en desarrollo; se prefirió una versión estable lo más cercana posible a la 16.16 con la que se verificó el curso. La collation de PGlite es `C.UTF-8`, la misma del servidor de verificación. Peso: `pglite.wasm` 9,9 MB, `pglite.data` 6,2 MB y unos 1,5 MB de JavaScript (≈17 MB sin comprimir; el APK los comprime).
- **Qué sí se probó** (`node tools/sql_curso/probar_pglite.mjs`, que ejecuta **el mismo `sql_check.js` que usará la app** sobre PGlite 17.5 real): las 98 soluciones de los 32 ejercicios ejecutables se califican como correctas, salvo las 2 de `LIMIT 3, 3` (esperado); los 4 códigos rotos de los ejercicios de corregir se rechazan; la solución de otro ejercicio no pasa en ningún caso (32 cruces); 8 casos sueltos (transacciones, `RECURSIVE`, `ILIKE` y `::` en lecciones de MySQL, errores de sintaxis, tabla inexistente, resultado distinto) dan el motivo esperado; «Probar» devuelve tabla en los 32; y la base queda intacta al terminar. También se comprobó que los 6 archivos de Dart modificados no tienen errores de **sintaxis** (parser tree-sitter).
- **Qué NO se pudo probar (importante):** (1) **No se compiló la app**: no hay Flutter aquí, así que errores de tipos o referencias en Dart solo saldrían en el CI (`flutter test`/`build apk`). (2) **No se ejecutó PGlite dentro de un WebView**: en Node se probó la lógica, pero no la carga de módulos ES, WASM y `fetch('tienda.sql')` desde `http://localhost` en el WebView de Android; es la parte más probable de dar sorpresas. (3) No se midió el tiempo de arranque (carga de ~17 MB de WASM la primera vez; se precarga en segundo plano con `warmUp` al abrir un ejercicio) ni la memoria. (4) No se midió el peso final del APK. (5) Los mensajes de error que muestra «Probar» vienen de PostgreSQL 17.5 y pueden diferir en detalles de los de 16.16 que muestra la teoría.
- **Si PGlite falla en el teléfono:** la app lo detecta (`RunnerUnavailable`), muestra «No se pudo ejecutar el código en este dispositivo; se comparará con las soluciones conocidas» y sigue funcionando por texto, como antes. Quitar `assets/pglite/` del `pubspec.yaml` desactiva todo sin tocar nada más.
- **Incidente (corregido):** la primera ejecución del CI en la rama falló en `flutter test` (`widget_test`: «No apareció: text "Python"»). Causa: **faltaba declarar `assets/content/sql/` en `pubspec.yaml`**. El índice ya listaba las 28 lecciones y la app lee **todas** las lecciones de **todos** los cursos al arrancar, así que fallaba la carga entera (habría roto toda la app, no solo SQL). Las comprobaciones de escritorio no lo detectaron porque leen los archivos del disco, no el paquete de assets. Arreglo: se agregó la carpeta a `pubspec.yaml` y se creó `tools/revisar_assets.py` (comprueba que cada lección del índice exista y esté declarada), que ahora corre en el CI antes de `flutter test`. **Regla para cursos nuevos:** al agregar la carpeta de un curso, declararla en `pubspec.yaml`.
- **Pendiente derivado:** probar en un teléfono real y, si hay problemas, depurar el WebView; decidir si se agrega un tiempo máximo con un Worker (hoy no se puede cortar una consulta infinita, solo se bloquean las construcciones peligrosas conocidas).

### Curso de PHP: lecciones 1 a 10 (2026-12-20, rama `php-curso-completo`, ramificada de `sql-curso-completo`)
- **Pedido del dueño:** armar las clases de PHP en una rama nueva a partir de `sql-curso-completo`, siendo didáctico, anotando todo en la bitácora y en los demás documentos, con mucho detalle y muy pedagógico, con dificultad creciente, y preguntándole todo lo necesario. Repositorio: `Sebasdi3/aprende-a-programar`.
- **Alcance de esta sesión:** **10 de 66 lecciones propuestas** (bloques «Primeros pasos» 1-5 y «Control del flujo» 6-10), más toda la infraestructura. Se hizo así a propósito: el temario completo necesita tu aprobación antes de redactarlo entero (ver «Pendiente», punto 0a). Ningún bloque posterior está redactado.
- **Decisiones mías (el dueño puede cambiarlas):**
  1. **Temario de 66 lecciones** (el antiguo tenía 16 temas). Crece porque pediste mucho detalle y dificultad gradual, y porque el temario antiguo saltaba de «sintaxis» a «formularios» sin arreglos, ni funciones a fondo, ni archivos, y metía POO, PDO y seguridad en una lección cada una. Bloques: Primeros pasos, Control del flujo, Arreglos, Funciones, Texto/fechas/formato, Archivos y JSON, La web, POO, Organización (namespaces, Composer, PSR-12, PHPUnit), Base de datos con PDO, Seguridad, APIs y Proyectos (inventario web en 4 lecciones). Lista completa en `docs/TEMARIO.md` §4.
  2. **Quien llega sabe programar, no PHP.** La ruta de cursos pone Python antes de PHP, así que la teoría compara con Python donde ayuda (`for` frente a `range`, `.strip()` frente a `trim()`, `elif` frente a `elseif`) sin explicar de cero qué es una variable o un ciclo.
  3. **PHP 8.x.** Se verifica con PHP 8.3.6. Se enseña lo moderno (`match`, tipos, `readonly`, enums, argumentos con nombre) y se avisa de lo que cambió respecto a tutoriales viejos (por ejemplo `0 == "a"` ahora es `false`).
  4. **Práctica por consola, web después.** Las lecciones 1-29 se practican con entrada por `STDIN` (como Python con `input()`); los formularios y sesiones (30-37) se verán con el servidor integrado `php -S`. **Pregunta abierta:** cómo practicar la web en un ejercicio de la app (ver Pendiente 0a).
  5. **Convención de código:** los ejercicios de escribir van **sin `<?php`** (se antepone solo); nombres en español y `camelCase` (`$precioFinal`); entrada con `fgets(STDIN)`.
  6. **SQL y PHP se enlazan:** la base de datos del curso (lecciones 51-56) practica con **SQLite vía PDO** (verificable aquí, sin instalar servidor) y explica MySQL, y el CRUD reutiliza la tabla `productos` de la tienda del curso de SQL.
- **Estructura de cada lección** (igual que el resto de la app): teoría con analogía o ejemplo guiado, «Paso a paso», errores comunes con el **mensaje real de PHP**, «Idea clave», y 5 ejercicios de menor a mayor dificultad: predecir la salida o concepto → completar con fichas → ordenar líneas → escribir código (a veces **corregir el error**, con `starter` roto) → escribir un reto integrador que mezcla lo anterior. Cada lección usa y nombra lo aprendido en las anteriores (campo «Retoma» de cada lección en `TEMARIO.md`).
- **Las 10 lecciones:** 1 Qué es PHP y cómo se ejecuta · 2 Variables y tipos · 3 Texto: comillas, interpolación y concatenación · 4 Pedir datos y convertir tipos · 5 Operadores · 6 Condicionales · 7 `match` y `switch` · 8 `while` y `do-while` · 9 `for`, `break` y `continue` · 10 Ciclos anidados y patrones. Retos finales (todos con 3 a 7 ejemplos de prueba): grabar la entrada del cine por tramos de edad, una calculadora con `match`, contar dígitos con `do-while`, primalidad con `for` y `break`, y contar los números con un 7.
- **Verificación (lo que sí se ejecutó):** `tools/php_curso/verificar.sh` ejecuta **PHP 8.3.6 real** y comprueba: que cada ejemplo de la teoría imprime exactamente lo escrito en el texto y que cada mensaje de error citado es el real (`Parse error`, `Undefined variable`, `Unsupported operand types: string + string`, `DivisionByZeroError`, `UnhandledMatchError`…); que la opción correcta de cada «predecir» es la salida real; que todas las soluciones pasan todos los ejemplos sin ningún `Warning`/`Notice`; que el código roto de los ejercicios de corregir falla; y que el orden de cada ejercicio de ordenar es **único** probando todas las permutaciones. También se probó que el verificador **detecta** errores (predicción falsa, orden no único, «código roto» que ya funciona, un `Warning` en la salida).
- **Lo que encontró el verificador antes de publicar:** dos ejercicios de ordenar (lecciones 6 y 7) tenían **varios órdenes válidos** con un solo caso de prueba (por ejemplo, con un número par, un `echo` dentro o fuera del `if` imprime lo mismo); la app habría marcado como mal una respuesta correcta. Se rediseñaron y `O()` ahora exige que el orden correcto sea el único que pasa **varios casos** (`mas=[(entrada, salida)]`). Además, algunas permutaciones generaban ciclos infinitos: se cortan con `max_execution_time=2`. También se comprobó que sin llaves `"$frutas"` da el `Warning` que dice la teoría (un dato que había escrito sin ejecutar).
- **Cambios en la app (Dart, SIN compilar ni probar: aquí no hay Flutter):** `lib/data/code_matcher.dart` ahora ignora también los comentarios `//` al comparar código (necesario para PHP; en Python no cambia nada porque ninguna línea empieza con `//`); `lib/data/models.dart` solo documenta `language: 'php'`; `test/code_matcher_test.dart` tiene 1 prueba nueva (se comprobó su lógica con un port en Python de `normalizeCode`, no con Dart). **No se tocó** `exercise_views.dart`: un ejercicio con `language: "php"` cae en la rama «comparar con las soluciones» que ya existe para Git. `pubspec.yaml` declara `assets/content/php/` (regla aprendida en SQL) y `tools/revisar_assets.py` pasa (168 lecciones).
- **Limitaciones conocidas:**
  - **La app no ejecuta PHP**: un ejercicio de escribir solo acepta lo que coincide, tras normalizar, con alguna de las `solutions`; una respuesta correcta escrita de otra forma puede rechazarse (mitigado listando variantes y fijando nombres de variable en el enunciado, pero no es exhaustivo). Ejecutar PHP de verdad en el teléfono sería con PHP compilado a WebAssembly en un WebView (el mismo patrón que PGlite y Pyodide); existe como paquetes de npm, pero **no se probó** y añade decenas de MB al APK: decisión pendiente.
  - Varios retos de lecciones sin entrada (lecciones 1, 2 y 3) tienen un solo ejemplo, por lo que se podrían «pasar» imprimiendo la respuesta a mano; en esas lecciones el enunciado pide usar la función que se enseña.
  - Contenido y dificultad **pendientes de revisión del dueño**; nada se probó en un teléfono.
- **Dónde quedó el trabajo:** rama `php-curso-completo` (desde `sql-curso-completo`), subida a GitHub el 2026-12-20 (la primera vez no hubo credenciales y se entregó como paquete de Git y parche).
- Archivos nuevos o cambiados: `assets/content/php/leccion-01.json` … `leccion-10.json`; `assets/content/index.json` (curso `php` con 10 lecciones y 2 bloques); `tools/php_curso/` (`comun.py`, `bloque_a.py`, `bloque_b.py`, `verificar.sh`, `notas.json`); `tools/resumen_lecciones.py` (lee las notas de PHP); `docs/TEMARIO.md` (§4 reescrita y detalle generado), `docs/FORMATO-LECCIONES.md`, `README.md`, `pubspec.yaml`, `lib/data/code_matcher.dart`, `lib/data/models.dart`, `test/code_matcher_test.dart` y esta bitácora.

### Curso de PHP: lecciones 11 a 16 y decisiones del dueño (2026-12-20, rama `php-curso-completo`)
- **Respuestas del dueño a las preguntas de la entrada anterior:** (1) **temario aprobado**, y se pueden agregar las lecciones que hagan falta: «la idea es que se entienda a la perfección»; (2) la práctica web debería abrirse en una **ventana tipo navegador** (como el navegador interno de Instagram o Telegram) y, si es posible, **ejecutar PHP de verdad en el celular**, o si no, una simulación que no se note; (3) PDO: **a mi elección** → **SQLite** para practicar (se puede verificar en el verificador y en el celular sin servidor) y MySQL explicado y enlazado con el curso de SQL; (4) **mínimo 5 ejercicios por lección**, se pueden agregar más. También entregó el token de GitHub con permisos (se usó solo para subir la rama, sin guardarlo en ningún archivo ni en la configuración de Git; **conviene revocarlo**, porque quedó escrito en el chat).
- **Temario: 67 lecciones** (antes 66). La lección «Funciones de arreglos» era demasiado densa y se dividió en **15 «Agregar, quitar y buscar en arreglos»** y **16 «Ordenar, cortar y unir arreglos»**; todas las posteriores se corrieron un número. Las referencias cruzadas ya usan la numeración nueva (referencias = lección 20, `usort` = lección 22).
- **Bloque C «Arreglos», lecciones 11 a 16:** 11 Arreglos indexados · 12 ★ `foreach` · 13 Arreglos asociativos · 14 Arreglos de arreglos · 15 Agregar, quitar y buscar · 16 Ordenar, cortar y unir. Retos finales: invertir una lista leída, contar cuántos superan el promedio, frecuencia de palabras, el alumno con la mejor nota (lista de registros), buscar la posición de un nombre y las 3 mejores notas. Los ejercicios de «corregir» atacan los errores típicos de cada tema: el `<=` de más al recorrer un arreglo, modificar la copia del `foreach`, leer una clave que no existe, el índice de fila y columna al revés, el 0 de `array_search` y el `$ordenado = sort($a)`.
- **Lo que encontró el verificador esta vez:** (a) tres ejercicios de ordenar con **más de un orden válido** (líneas independientes: «pan» y «leche», «agregar» y «sacar» de la cola); se rediseñaron para que cada línea dependa de la anterior; (b) un error **mío en la teoría**: escribí que `ksort` dejaba `Eva,Luis,Ana`, y el orden real es `Ana,Eva,Luis`; se corrigió. Además se ejecutaron las afirmaciones de la teoría que no tenían ejemplo (`max([])` lanza `ValueError`, `foreach` sobre un texto o `null` da `Warning: foreach() argument must be of type array|object`, `"$a['nombre']"` es un `Parse error`, y `sort` pone las mayúsculas antes que las minúsculas).
- **Viabilidad de PHP en el celular (prueba hecha en este entorno, no en un teléfono):** se instaló `@php-wasm/node` 3.1.71 (PHP 8.3.37 compilado a WebAssembly) y se comprobó que ejecuta código PHP, `PDO` con SQLite en memoria (`select` devuelve 7) y `mb_strtoupper("café")` da `CAFÉ`. Nota técnica: hay que pasar `emscriptenOptions: { processId: 1 }` al cargar el runtime o falla con «PHPLoader.processId must be set before init». El binario `.wasm` de PHP 8.3 pesa unos 23 MB. **No se probó** dentro de un WebView de Android ni el manejo de peticiones HTTP (`php.request` pide un manejador que no se configuró).
- **Plan propuesto para PHP en la app** (reutiliza lo que ya existe para Python y SQL: `flutter_inappwebview`, `LocalAssetServer`, una página `runner.html` y un script de descarga desde npm):
  1. `tools/descargar_php_wasm.sh` baja `@php-wasm/web` a `assets/php/` (como `descargar_pglite.sh`); `assets/php/runner.html` carga PHP 8.3 y expone `ejecutar(codigo, entradas)`; `lib/runner/php_runner.dart` lo llama y devuelve la salida, y la calificación compara la salida con los `tests` del ejercicio (igual que Python).
  2. **STDIN:** PHP en WebAssembly no tiene teclado; se simula definiendo la constante `STDIN` sobre un archivo en memoria con las líneas de entrada (o con `php://memory`), y se comprueba con la misma prueba de Node que corre en el CI.
  3. **Ventana tipo navegador para la parte web (lecciones 31 a 38):** una pantalla con un `InAppWebView` y una barra superior con la URL, atrás/adelante y recargar, que se ve como el navegador interno de Instagram. Las «páginas» son archivos `.php` del ejercicio; el WebView intercepta las navegaciones y los envíos de formularios (`shouldInterceptRequest` en Android) y responde con el HTML que devuelve PHP, con `$_GET`, `$_POST`, cookies y sesiones simuladas en memoria. Se comporta como un servidor real, sin red. **No** es posible abrir el Chrome real (Custom Tab) apuntando a PHP, porque no hay ningún servidor al que apuntar en el teléfono; un WebView propio da el mismo aspecto y además permite calificar lo que ocurre.
  4. **Antes de construirlo:** (a) prueba en Node que `@php-wasm` reproduce la salida de `php` CLI en TODOS los ejercicios ya escritos (`tools/php_curso/probar_php_wasm.mjs`, para el CI); (b) prueba en un celular real de la carga, el tiempo de arranque y el tamaño del APK. Hasta entonces los ejercicios de PHP se califican por texto, como se explicó.
- **Cómo practicar la web en los ejercicios (decisión):** los ejemplos de la teoría de las lecciones 31 a 38 se verificarán con el servidor integrado `php -S` y `curl`; los ejercicios de escribir serán, mientras no exista el navegador interno, **funciones puras** sobre arreglos que simulan `$_GET`/`$_POST` (por ejemplo `validarRegistro(array $datos): array`), que pasarán a ejecutarse de verdad cuando exista el ejecutor. Así el contenido no cambia el día que llegue el navegador interno.
- Archivos nuevos o cambiados: `assets/content/php/leccion-11.json` … `leccion-16.json`; `tools/php_curso/bloque_c.py` y `notas.json`; `assets/content/index.json` (sección «Arreglos» y 16 lecciones); `docs/TEMARIO.md` (67 lecciones, 11-16 marcadas ✅ y detalle generado), `docs/FORMATO-LECCIONES.md`, `README.md` y esta bitácora.

### Curso de PHP: continuación hasta terminar el curso (2026-12-20, rama `php-curso-completo`)
- **Pedido del dueño:** «continúa todo el curso y después pruebo todo». Se redactan los bloques que faltan del temario aprobado (67 lecciones), cada uno verificado con PHP 8.3 real, registrado con `tools/php_curso/registrar.py` (índice, ✅ del temario y contadores) y subido a la rama al terminar. **Nada de esto se ha probado en un teléfono ni la parte de Dart se ha compilado**: el dueño lo probará al final.
- **Utilidades nuevas** (`tools/php_curso/comun.py`): `O(..., despues="código")` agrega código fijo tras las líneas ordenadas al verificar (necesario en funciones y clases, porque PHP permite llamar a una función o usar una clase antes de su definición y habría varios órdenes válidos; el enunciado dice qué llamada se usa); `web()` y `ej_web()` levantan `php -S` en una carpeta temporal y hacen peticiones HTTP (GET y POST, cookies entre peticiones, sin seguir redirecciones) para verificar los ejemplos de las lecciones de la web; `registrar.py` actualiza todo lo que depende de cuántas lecciones hay.
- **Bloque D «Funciones», lecciones 17 a 23:** 17 ★ Funciones: parámetros y `return` · 18 Tipos, `strict_types`, `?tipo` y uniones · 19 Valores por defecto, argumentos con nombre y variádicas · 20 Alcance, `static` y referencias · 21 Funciones anónimas, flecha y callbacks · 22 `array_map`, `array_filter`, `array_reduce` y `usort` · 23 Recursión. Retos: factorial, descripción con `?int`, promedio variádico, intercambiar por referencia, `aplicarDosVeces`, alumnos aprobados ordenados y palíndromo recursivo.
  - Lo que atrapó el verificador: un ejercicio de ordenar de la lección 21 con 3 órdenes válidos (la llamada antes de la función); se pasó a ordenar solo la función con `despues=`. Mensajes comprobados en la teoría: `ArgumentCountError`, `Call to undefined function`, `TypeError` con y sin `strict_types`, `Deprecated` por parámetro opcional antes de uno obligatorio, `Unknown named parameter`, `declare(strict_types=1)` fuera de lugar y recursión infinita (`Allowed memory size ... exhausted`).

## 6. Pendiente (en este orden sugerido)

0a. **PHP (rama `php-curso-completo`): 16 de 67 lecciones.** Temario aprobado. Siguiente: bloque D «Funciones» (17-23), después E «Texto, fechas y formato» (24-27), F «Archivos y JSON» (28-30), G «La web» (31-38), H «POO» (39-48), I «Organización» (49-51), J «Base de datos con PDO y SQLite» (52-57), K «Seguridad» (58-60), L «APIs» (61-63) y M «Proyectos» (64-67). Cada bloque = un `bloque_x.py`, verificar, regenerar el resumen, bitácora y commit. **Ejecutar PHP en la app** (plan en la entrada «lecciones 11 a 16 y decisiones del dueño»): prueba en Node de `@php-wasm` contra todos los ejercicios, luego `php_runner.dart`, luego el navegador interno; requiere probar en un celular real. Pendiente del dueño: revocar el token de GitHub que compartió en el chat.
0b. **SQL (rama `sql-curso-completo`):** lanzar el workflow a mano sobre la rama (Actions → Build APK → Run workflow), abrir el Pull Request (que corra el CI: baja PGlite, corre `probar_pglite.mjs`, compila y ejecuta `flutter test`, incluidas las 5 pruebas nuevas de SQL), probar las lecciones en el teléfono (sobre todo que **PGlite cargue en el WebView** y los ejercicios de escribir SQL) y revisar contenido y dificultad. Decidir si la alternancia de motores (impares PostgreSQL, pares MySQL) se queda así.
0. **Regla permanente:** al terminar y probar cada curso, unirlo a `main` con versión y bitácora (ver sección 2, "Flujo de trabajo con `main`").
1. **Probar el APK de la rama `diseno-coddy` en un teléfono** (compila y pasa los tests) y corregir lo visual: el mapa de lecciones, que `import numpy` y `import PIL` funcionen en un ejercicio de escribir código, y si el panel de código se lee bien en las lecciones largas (Lógica 15, 17 y 21). Después **abrir el Pull Request hacia `main`**. Mientras no se haga, `main` no tiene el contenido ni esta bitácora y su README sigue en "v0.2".
2. **Más lecciones:** Git 6 en adelante (Python, Lógica y SQL ya están completos; temario en `docs/TEMARIO.md`; las marcadas ★ llevan explicación más detallada, traza paso a paso y errores comunes). Las lecciones de Git 9 y 21 deben cubrir lo que decía la antigua lección 1.
3. **Decisiones del dueño sin resolver:**
   - Ejercicios por lección: las reglas del temario piden 3 (teoría) o 4 (práctica), pero todas las lecciones redactadas llevan 5 y la sección 7 también indica 5. Hay que decidir si se recorta o se cambia la regla del temario.
   - Pseudocódigo con posiciones desde 0 (ver la entrada de Lógica 6 a 21): confirmar.
4. **Revisar lo que no se ejecutó:** ejemplos de Tkinter (Python 32, 35 y 69, y `laboratorio/01` y `02`), `requests` (34) y PaddleOCR (51); los bloques de teoría de librerías no se probaron uno por uno.
5. **Ideas para después de probar en el teléfono:** botón "Probar en tu computadora" en las lecciones que usan librerías que la app no ejecuta; versión de escritorio de la app.
6. Ejecución real de otros lenguajes (JavaScript en el WebView…). Python ya se ejecuta de verdad y SQL se ejecuta con PGlite (PostgreSQL real); MySQL no tiene un ejecutor posible en el teléfono y sus ejercicios exclusivos se comparan por texto.
7. Cuentas (correo y contraseña) y progreso en **Supabase**.
8. **Descarga nocturna** (~1:00 a. m., solo Wi-Fi, reintento al abrir, botón de bajar curso) y lecciones guardadas localmente.
9. **Racha** con congelación (pantalla de perfil/racha de las maquetas Coddy).
10. Resaltado de sintaxis en los bloques de código.
11. A futuro: ampliar la consola (ya hay un panel con salida y errores) y el editor al estilo Coddy.

## 7. Cómo trabajar las lecciones nuevas

1. Escribir la lección en el formato de `docs/FORMATO-LECCIONES.md`: 5 ejercicios de menor a mayor dificultad (opción/predecir → completar → ordenar → escribir → escribir integrador que mezcle lo anterior).
2. **Probar todo con el lenguaje real** antes de publicar (`tools/python_lessons.py` lo hace para Python): soluciones con sus ejemplos, salidas de los ejercicios de predecir, y que el orden de los ejercicios de ordenar sea único.
3. Agregar el archivo a `assets/content/index.json` (el orden importa: es el orden estricto de las lecciones).
4. Anotar la lección en esta bitácora.

## 8. Notas

- El entorno de Claude no tiene Flutter: los cambios se escriben sin compilar y se comprueban lanzando el workflow "Build APK" (compila y corre `flutter test`). Se pueden lanzar compilaciones con `gh workflow run build-apk.yml --ref <rama>`.
- Todo se sube a ramas (hoy `diseno-coddy`), no directo a `main`.
- Para verificar PHP hace falta `php` con `mbstring` y `pdo_sqlite` (`apt-get update && apt-get install -y php-cli php-mbstring php-sqlite3`; sin `apt-get update` previo el paquete no se encuentra). Si el entorno no tiene credenciales de GitHub, el trabajo se entrega como paquete de Git y parche.
