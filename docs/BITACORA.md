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
    course_screen.dart      ruta del curso: lecciones con candado
    lesson_screen.dart      teoría (usa TheoryView)
    exercise_screen.dart    cola de ejercicios, barra de progreso, resultado
  widgets/
    code_block.dart         panel de código y estilo de código
    theory_view.dart        dibuja la teoría (párrafos, `código`, bloques ```)
    exercise_views.dart     las 4 vistas de ejercicio + ExerciseController
assets/content/
  index.json                cursos y orden de lecciones
  logica/ git-github/ python/   lecciones en JSON
docs/
  BITACORA.md               este archivo
  FORMATO-LECCIONES.md      formato JSON de lecciones y ejercicios
  ARQUITECTURA.md           decisiones técnicas iniciales
  TEMARIO.md                temario completo de los 11 cursos
  SERVIDOR.md               servidor Supabase: diseño, puesta en marcha y contrato con la app
supabase/
  migrations/               esquema SQL del servidor (lecciones, cuentas, progreso, racha)
  tests/                    pruebas del esquema (probar_esquema.py + stub de Supabase)
tools/
  subir_lecciones.py        valida y sube assets/content a Supabase (con la clave service_role)
  python_lessons.py         genera y VERIFICA las lecciones de Python 1 a 5
  python_curso/             genera y VERIFICA las lecciones de Python 6 a 69
  logica_lessons.py         genera y VERIFICA las lecciones de Lógica (traduce el pseudocódigo a Python)
  git_lessons.py            genera y VERIFICA las lecciones de Git y consola (ejecuta los comandos en bash)
  resumen_lecciones.py      escribe en docs/TEMARIO.md el detalle de las lecciones redactadas
test/
  widget_test.dart          flujo Cursos → Python → lecciones
  code_matcher_test.dart    pruebas de la comparación de código
```

## 4. Cómo funciona (resumen técnico)

- **Pantallas:** Cursos → Ruta del curso → Teoría → Ejercicios → Resultado. La ruta marca cada lección como aprobada, actual (borde verde, botón "Empezar") o bloqueada (candado).
- **Ejercicios:** `ExerciseScreen` mantiene una cola de índices. Cada ejercicio se dibuja con una vista (`exercise_views.dart`) que se comunica con la barra inferior mediante un `ExerciseController` (`canCheck`, `checked`, `correct`, `evaluate`). Si se falla, el ejercicio pasa al final de la cola. Cuando la cola queda vacía, se guarda la lección como completada.
- **Completada:** se guarda el `id` de la lección en `shared_preferences` (solo local por ahora).
- **Escribir código:** si `language` es `python` y hay `tests`, se **ejecuta** con Pyodide (`lib/runner/python_runner.dart`) y se comparan las salidas de cada ejemplo. Si es `shell` (Git y consola) o el ejecutor no está disponible, `matchesSolution` normaliza ambos textos y los compara (ver `FORMATO-LECCIONES.md`).

## 5. Historial de cambios

### v0.1 — prototipo inicial
- Pantallas básicas con datos fijos, Flutter + Material.

### v0.2 — contenido desde JSON y progreso local
- Las lecciones se leen de `assets/content/` y el progreso se guarda en el teléfono (`shared_preferences`).
- Cursos con lecciones de ejemplo: Lógica 1, Git y GitHub 1, Python 1 (todas de opción múltiple). Los otros 8 cursos figuran como "Próximamente".

### Diseño — 2026-12-10 / 2026-12-11
- Se consultó al dueño y se definieron los requisitos de la sección 2.
- Se hicieron maquetas estilo Mimo y estilo Coddy en claude.ai; el dueño eligió **Coddy**.

### Rediseño estilo Coddy (rama `diseno-coddy`)
- Nuevo `lib/theme.dart`: paleta (fondo `#0D1117`, panel `#161B22`, borde `#30363D`, acento verde `#3DDC97`, error `#FF7B72`, código `#79C0FF`) y tema oscuro único.
- Pantalla de cursos: tarjetas con símbolo (`Py`, `{ }`, `>_`…) y barra de avance; cursos sin lecciones con candado y "Próximamente". Título cambiado de "Mi ruta" a "Cursos" (se actualizó el test).
- Ruta del curso con **lecciones estrictas** (candado hasta aprobar la anterior).
- Ejercicios con barra de progreso, **repetición de los fallados al final** y pantalla "¡Lección aprobada!" con "N de M a la primera".
- Sin compilar ni probar en este entorno (no hay Flutter); la verificación real es el workflow del APK.

### Lecciones y 4 tipos de ejercicio (esta tanda, rama `diseno-coddy`)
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

### Git, GitHub y consola, lecciones 1 a 5 (2026-12-13, rama `diseno-coddy`)
- Redactadas siguiendo el orden del temario (Bloque A, consola Git Bash): 1 Qué es una consola y cómo abrir Git Bash, 2 Moverse (`pwd`, `ls`, `cd`), 3 Rutas absolutas y relativas, 4 Crear y organizar (`mkdir`, `touch`, `cp`, `mv`), 5 Borrar con cuidado (`rm`). Archivos `assets/content/git-github/leccion-01..05.json`, 5 ejercicios cada una.
- **La lección 1 se reemplazó**: antes era "Qué es Git y qué es GitHub" (3 preguntas de opción múltiple). Ese contenido corresponde a las lecciones 9 (control de versiones) y 21 (qué es GitHub) del temario y se reescribirá allí. Su `id` (`git-github-01`) se mantiene, así que el progreso guardado sigue valiendo.
- **Estructura de carpetas común** de las lecciones 2 a 5: `~` (= `/c/Users/ana` en Git Bash) con `Documentos/` y `proyectos/` (que tiene `notas.txt` y `web/` con `index.html` y `estilos.css`). Las lecciones nuevas del curso deben seguir usándola y decir siempre desde qué carpeta se parte.
- **Ejercicios de escribir en este curso**: la persona escribe comandos de consola (`cd proyectos/web`, `rm -r web`…). Siguen sin ejecutarse: se comparan con las formas válidas que se listaron. Como los comandos tienen pocas variantes, esto funciona mejor que con Python, pero un comando válido no previsto se marcaría mal (ver la limitación de abajo).
- `tools/git_lessons.py` **ejecuta de verdad cada comando en bash** en una carpeta temporal con esa estructura: comprueba las salidas de los ejercicios de predecir, de completar y de ordenar (con orden único), que todas las soluciones de "escribir" dejen exactamente el mismo estado (carpeta final y archivos), y los ejemplos de la teoría.
- **Cambio en el ordenar líneas** (`lib/widgets/exercise_views.dart`): ahora las líneas se comparan por su texto, no por su posición original. Antes, un ejercicio con dos líneas idénticas (el de la lección 5 tiene dos `ls`) habría marcado mal a quien las pusiera al revés.
- `index.json`: el curso Git ahora lista las 5 lecciones. Con esto, los 3 primeros cursos tienen sus 5 primeras lecciones.

### Primer APK de la rama `diseno-coddy` y temario detallado (2026-12-13)
- Se lanzó a mano el workflow **Build APK** sobre la rama `diseno-coddy` (el workflow solo se ejecuta solo al hacer push a `main`; en otras ramas hay que lanzarlo con `workflow_dispatch`, por ejemplo `gh workflow run build-apk.yml --ref diseno-coddy`). Ejecución: https://github.com/Sebasdi3/aprende-a-programar/actions/runs/49186501680
- **Resultado: compiló bien y pasaron los 5 tests** (`flutter test`), con el rediseño Coddy, los 4 tipos de ejercicio y las 15 lecciones. Tardó 7 min 16 s. Queda pendiente la revisión visual en un teléfono: que compile no garantiza que se vea bien.
- El APK queda como artefacto `programapp-apk` de esa ejecución (un .zip con `app-release.apk`; GitHub lo guarda 90 días). Desde el entorno de Claude no se pudo descargar (la red bloquea el servidor de artefactos), así que el dueño lo descarga desde la página de la ejecución. Para instalarlo en Android hay que permitir "instalar apps de origen desconocido".
- `docs/TEMARIO.md` ahora tiene: (a) una línea de **estado actual** en las reglas generales, (b) ✅ junto a las 15 lecciones ya redactadas, y (c) la sección **«Lecciones ya redactadas (detalle)»**, generada por `tools/resumen_lecciones.py`, con por cada lección: identificador y archivo, qué enseña, qué retoma de las anteriores, tamaño de la teoría y la descripción de sus ejercicios (tipo, enunciado y tamaño).
- **Regla pendiente de decidir:** las reglas generales del temario piden 3 ejercicios en lecciones de teoría y 4 en las de práctica, pero las 15 lecciones redactadas llevan 5 cada una. El formato admite de 3 a 5. Si se quiere cumplir la regla al pie de la letra hay que recortar ejercicios.
- **Al redactar una lección nueva:** añadir su nota «qué enseña / retoma» en el diccionario `NOTAS` de `tools/resumen_lecciones.py`, ejecutarlo (`python3 tools/resumen_lecciones.py`) para actualizar el temario, y marcar la lección con ✅ en la lista del curso.

### Limitación detectada: "escribir código" no ejecuta (2026-12-12) — RESUELTA para Python el 2026-12-14
- El dueño preguntó si habría problema al escribir el código "a su manera" (otros nombres de variables u otra forma válida). **Sí**: hoy la app solo compara con las `solutions` escritas de antemano, así que una solución válida pero no prevista se marca mal. Los enunciados fijan los nombres de variables como parche.
- Lo correcto, y lo que pidió el dueño ("saber si el código da el resultado esperado"), es **ejecutar** el código con las entradas de los ejemplos y comparar la salida. Para Python se puede hacer sin internet con Pyodide (Python dentro de un WebView, unos 10 MB). Las lecciones ya traen `tests` con entrada y salida, así que no hay que reescribirlas: solo cambia el comprobador. Para otros lenguajes se evaluará caso por caso (JavaScript en el WebView, SQL con SQLite; PHP, Java y COBOL son más difíciles).
- Queda como **siguiente prioridad después de las primeras lecciones de los 3 cursos**.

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
- Con esto queda **resuelta** la limitación de abajo para Python: variables con otros nombres o soluciones distintas pasan si dan la salida correcta. Ojo: un programa que imprima la salida a mano podría pasar los ejemplos visibles; por eso conviene 2 o más ejemplos por ejercicio (ya hay en varios).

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

### Servidor en Supabase (2026-12-15, rama `servidor-supabase`)

- Diseñado y escrito el **servidor completo**: `supabase/migrations/20261215120000_esquema_inicial.sql`. Detalle y puesta en marcha en `docs/SERVIDOR.md`.
- **Lecciones en la base de datos** (`lessons.content` = el mismo JSON), con `version` automática, catálogo liviano (`lesson_catalog`) y lecciones que se despublican, nunca se borran.
- **Cuentas** con correo y contraseña (Supabase Auth) y perfil con zona horaria. **Progreso** y **racha** (calculada desde `activity_days`; regla actual: un día sin lección congela la racha y no la pierde).
- La app **no escribe tablas**: usa `complete_lesson` / `sync_progress` (orden estricto igual que el candado de la app, idempotentes para la cola sin conexión). Permisos y RLS mínimos; `delete_my_account()` para borrar la cuenta.
- `tools/subir_lecciones.py`: valida el contenido y lo sube con la clave `service_role` (solo en el computador del dueño). Contenido real validado: 11 cursos, 14 bloques, 79 lecciones.
- **Verificado** en un PostgreSQL 16 local: 19 pruebas (`supabase/tests/probar_esquema.py`) y se comprobó que fallan si se rompe un permiso o el orden estricto; el contenido real se cargó y se aprobó una secuencia de lecciones de punta a punta. **No verificado:** la capa HTTP real de Supabase, el correo y la integración con Flutter (no hay acceso a supabase.co desde el entorno de trabajo); `subir_lecciones.py` se probó contra un servidor falso.
- **Falta:** que el dueño cree el proyecto y siga los pasos de `docs/SERVIDOR.md`; después, integrar `supabase_flutter` en la app (inicio de sesión, descarga por versiones, cola sin conexión, pantalla de racha). Decisiones abiertas en la sección 9 de `docs/SERVIDOR.md`.

## 6. Pendiente (en este orden sugerido)

1. Revisar en un teléfono el APK de la rama `diseno-coddy` (ya compila y pasa los tests) y corregir lo visual; después abrir el Pull Request hacia `main`.
2. **Más lecciones:** Lógica 6 en adelante y Git 6 en adelante (Python ya está completo) (temario en `docs/TEMARIO.md`; las marcadas ★ llevan explicación más detallada, traza paso a paso y errores comunes); Las lecciones de Git 9 y 21 deben cubrir lo que decía la antigua lección 1. Meta acordada: primero 5 lecciones por cada uno de los 3 cursos (los tres ya las tienen).
3. ~~Ejecución real del código en Python~~ (hecha, falta probarla en un teléfono). Pendiente: otros lenguajes (JavaScript en el WebView, SQL con SQLite…).
4. Cuentas (correo y contraseña) y progreso en **Supabase**. *Servidor listo (rama `servidor-supabase`, ver `docs/SERVIDOR.md`); falta crear el proyecto y conectar la app.*
5. **Descarga nocturna** (~1:00 a. m., solo Wi-Fi, reintento al abrir, botón de bajar curso) y lecciones guardadas localmente. *El servidor ya da el catálogo con versiones para esto.*
6. **Racha** con congelación (pantalla de perfil/racha de las maquetas Coddy). *El servidor ya la calcula (`my_streak()`).*
7. Resaltado de sintaxis en los bloques de código.
8. A futuro: ampliar la consola (ya hay un panel con salida y errores) y el editor al estilo Coddy.

## 7. Cómo trabajar las lecciones nuevas

8. Escribir la lección en el formato de `docs/FORMATO-LECCIONES.md`: 5 ejercicios de menor a mayor dificultad (opción/predecir → completar → ordenar → escribir → escribir integrador que mezcle lo anterior).
9. **Probar todo con el lenguaje real** antes de publicar (`tools/python_lessons.py` lo hace para Python): soluciones con sus ejemplos, salidas de los ejercicios de predecir, y que el orden de los ejercicios de ordenar sea único.
3. Agregar el archivo a `assets/content/index.json` (el orden importa: es el orden estricto de las lecciones).
10. Anotar la lección en esta bitácora.

## 8. Notas

- El entorno de Claude no tiene Flutter: los cambios se escriben sin compilar y se comprueban lanzando el workflow "Build APK" (compila y corre `flutter test`). Se pueden lanzar compilaciones con `gh workflow run build-apk.yml --ref <rama>`.
- Todo se sube a ramas (hoy `diseno-coddy`), no directo a `main`.
