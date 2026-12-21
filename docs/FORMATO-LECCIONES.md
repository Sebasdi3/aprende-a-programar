# Formato de las lecciones (JSON)

Cada lección es un archivo `assets/content/<curso>/leccion-NN.json`. El archivo `assets/content/index.json` lista los cursos y, en orden, el archivo de cada lección. En el futuro el mismo formato se descargará desde Supabase.

## Lección

```json
{
  "id": "python-03",
  "title": "Entrada y salida",
  "theory": "Texto de la teoría…",
  "exercises": [ ... 3 a 5 ejercicios ... ]
}
```

- `id`: único en toda la app. Es lo que se guarda como "completada".
- `title`: se muestra en la ruta del curso. (Ojo: el test `test/widget_test.dart` busca el título "Hola mundo" de Python 1.)
- `exercises`: de 3 a 5, con **dificultad creciente**, y cada lección debe **reutilizar lo aprendido en la anterior**.

### Formato del texto de `theory`

- Los párrafos se separan con una línea en blanco (`\n\n`).
- `` `código` `` entre acentos graves se dibuja como código en línea.
- Un bloque entre tres acentos graves (```` ``` ````) se dibuja como panel de código.
- No hay negritas ni listas: si hace falta una lista corta, se escribe una línea por elemento dentro del mismo párrafo.

## Tipos de ejercicio

Todos llevan `"type"` y `"question"`. Un tipo desconocido se ignora (así una app vieja no se rompe).

### `multiple_choice` — opción múltiple

```json
{ "type": "multiple_choice", "question": "¿Qué se imprime?",
  "code": "edad = 15\nedad = 16\nprint(edad)",
  "options": ["15", "16", "edad"], "answer": 1 }
```

`code` es opcional (se muestra en un panel). `answer` es el índice (desde 0) de la opción correcta. Es el tipo de "predecir la salida".

### `fill_blank` — completar el código con fichas

```json
{ "type": "fill_blank", "question": "Pide una ciudad y muéstrala.",
  "template": "ciudad = ___()\n___(ciudad)",
  "tokens": ["input", "print", "ciudad", "\"ciudad\""],
  "answers": ["input", "print"] }
```

Cada `___` de `template` es un hueco. `answers` trae la ficha correcta de cada hueco, en orden de aparición. `tokens` son todas las fichas (correctas y distractores). Si el número de `___` no coincide con `answers`, el ejercicio se ignora.

### `order_lines` — ordenar líneas

```json
{ "type": "order_lines", "question": "Ordena la cuenta regresiva.",
  "lines": ["print(\"3\")", "print(\"2\")", "print(\"1\")", "print(\"¡Despegue!\")"] }
```

`lines` va en el **orden correcto**; la app las baraja. Las líneas se comparan por su **texto**, así que dos líneas idénticas (por ejemplo dos `ls`) se pueden intercambiar sin problema. **El orden correcto debe ser único**: si dos líneas son independientes (por ejemplo `a = 5` y `b = 3`) la persona podría ordenarlas bien de otra forma y la app la marcaría mal. Se arregla haciendo que cada línea dependa de la anterior.

### `write_code` — escribir el código

```json
{ "type": "write_code", "question": "Pide la edad y muestra: Tienes 20 años.",
  "language": "python",
  "tests": [ { "input": ["20"], "output": "Tienes 20 años" } ],
  "solutions": ["edad = input()\nprint(\"Tienes\", edad, \"años\")"],
  "starter": "# opcional: código inicial",
  "hint": "opcional: una pista" }
```

- **`language`**: `"python"` (por defecto), `"shell"` o `"sql"`.
  - `python` con `tests`: la app **EJECUTA** el código de verdad (Pyodide, sin internet), le da las `input` de cada ejemplo y compara la salida con `output` (ignora espacios al final de línea, líneas vacías en los extremos y, salvo que alguna solución use `upper/lower/title/capitalize/swapcase/casefold`, mayúsculas y minúsculas; y salvo que usen `sep=`, `end=`, `ljust`, `rjust`, `center`, `zfill`, `expandtabs` o `\t`, también el número de espacios dentro de cada línea). Pasa si **todos** los ejemplos coinciden. Por tanto cualquier solución válida sirve (otros nombres de variables, otra forma de resolverlo).
  - `shell` (Git y consola): no se ejecuta; se compara con las `solutions` (ver `lib/data/code_matcher.dart`). La comparación ignora líneas en blanco, comentarios, espacios alrededor de operadores y signos y comillas simples/dobles; **no** ignora la sangría, los nombres ni los espacios dentro de un texto. Hay que escribir **todas las formas razonables**.
  - `sql` (curso de SQL): no se ejecuta en la app; se compara con las `solutions` usando `normalizeSql` (`lib/data/code_matcher.dart`), que **ignora** mayúsculas y minúsculas (salvo dentro de textos entre comillas simples), saltos de línea, espacios repetidos o alrededor de signos, comentarios `--` y `/* */`, el `;` final y la diferencia entre `!=` y `<>`; **no** ignora nombres de columnas o alias, el orden de las condiciones ni `AS`/`INNER` opcionales, así que hay que listar **todas las formas razonables**. Los `tests` llevan un solo elemento con `"input": []` y en `output` el **resultado esperado** (la tabla que devuelve la consulta, o el estado de las tablas después de ejecutarla), que la app muestra bajo el título «RESULTADO ESPERADO». Todas las soluciones de un ejercicio se ejecutan con PostgreSQL y MySQL reales al generar la lección y deben dar el mismo resultado.
  - **Campo `exec` (calificación por resultado).** Si el ejercicio puede ejecutarse en la app, el JSON lleva `"exec": {"engine": "pg"|"my", "setup": "…", "probe": "…", "ordered": bool, "columns": bool}`: `engine` es el motor con el que practica la lección (en `"my"` no se aceptan por resultado las consultas con sintaxis exclusiva de PostgreSQL), `setup` son sentencias que se ejecutan antes (p. ej. tablas del proyecto), `probe` es la consulta cuyo resultado se compara (vacía si se compara el de la propia consulta), `ordered` indica si importa el orden de las filas y `columns` si importan los nombres de columna. Con `exec`, la app primero compara por texto con `solutions` y, si no coincide, **ejecuta la consulta de la persona y `solutions[0]` en PGlite** (PostgreSQL real en WebAssembly, `assets/pglite/`) y compara los resultados; así vale cualquier forma correcta de escribirla. Lo genera `Leccion.codigo` en `tools/sql_curso/comun.py` y está presente cuando la lección practica con PostgreSQL, o cuando la solución principal también da lo mismo en MySQL (`ambos=True`), y no hay transacciones (`BEGIN`/`COMMIT`). Sin `exec` (p. ej. `GROUP_CONCAT`, transacciones) se compara solo por texto. Si PGlite no está disponible (por ejemplo, en las pruebas), la app usa solo el texto.
  - Si el ejecutor no está disponible en el dispositivo, Python también se comprueba con `solutions`, así que `solutions` es obligatorio y debe ser correcto en ambos casos.
  - `php` (curso de PHP): la app **todavía no ejecuta PHP**; se compara con las `solutions` igual que `shell` (con `normalizeCode`: ignora líneas en blanco, comentarios `#` y `//`, espacios alrededor de signos y comillas simples/dobles; **no** ignora la sangría ni los nombres). Por eso hay que listar **todas las formas razonables**. Las `solutions` y los `tests` **sí se ejecutan con PHP real al generar la lección** (`tools/php_curso/`). Convenciones: el código es el **cuerpo del programa, sin `<?php`** (el verificador, y en el futuro la app, lo antepone); la entrada se lee de `STDIN` (`fgets(STDIN)`) y cada elemento de `input` es una línea que termina en salto de línea, como al pulsar Enter; la salida que se compara es la de `echo`/`print`/`var_dump` (se ignoran espacios al final de línea y líneas vacías en los extremos); cualquier `Warning`, `Notice`, `Deprecated` o error fatal hace fallar el ejemplo. El plan para ejecutar PHP en la app (PHP en WebAssembly, como PGlite para SQL) está en la bitácora, sección «Pendiente».
- Escribe **al menos 2 ejemplos** distintos en `tests` para que no se pueda pasar imprimiendo la respuesta a mano. `input` son las líneas que se escribirían con `input()` (por eso el enunciado dice "sin texto dentro" si hace falta; el texto de `input("...")` sí se imprime).
- El enunciado ya no necesita fijar nombres de variables (aunque puede hacerlo si ayuda a enseñar). Los `tests` se muestran como ejemplos y el botón «Probar» los ejecuta.
- Si falla, se muestra la pista y `solutions[0]`, y el ejercicio se repite al final.

## Qué tipos usar en cada curso

- **Lenguajes reales (Python, etc.):** los cuatro tipos; el último ejercicio suele ser `write_code`.
- **Git, GitHub y consola:** los cuatro tipos. En `write_code` se escriben comandos de consola (por ejemplo `cd proyectos/web`); no se ejecutan, se comparan con una lista de formas válidas (`cd proyectos/web`, `cd proyectos/web/`, `cd ~/proyectos/web`…). Los enunciados indican siempre desde qué carpeta se parte.
- **SQL:** los cuatro tipos. Los ejercicios de predecir se calculan ejecutando la consulta; los de escribir se comparan con una lista de soluciones (ver `language: "sql"`). Las lecciones ★ llevan un ejercicio de **corregir el error** (`starter` con una consulta rota que da un resultado distinto o un error).
- **PHP:** los cuatro tipos, como Python. Los ejercicios de escribir llevan `language: "php"` y no se ejecutan en la app (ver arriba). Los ejemplos con errores muestran el mensaje **real** de PHP, y en la teoría se escribe el archivo completo con `<?php` en la línea 1 (por eso PHP señala una línea más abajo que en los ejercicios).
- **Lógica (pseudocódigo):** solo `multiple_choice`, `fill_blank` y `order_lines`. No usar `write_code`: el pseudocódigo no se puede comprobar de forma fiable. Convenciones del pseudocódigo en `docs/BITACORA.md`.

## Cómo se verifican las lecciones

Las lecciones de Python se generan con `tools/python_lessons.py`, que **ejecuta cada solución con cada ejemplo** y comprueba que la salida coincide, que las salidas de los ejercicios de predecir son las de la opción correcta, y que el orden de los ejercicios de ordenar es único. Para regenerar los JSON:

```
python3 tools/python_lessons.py assets/content/python
```

Las lecciones 6 a 69 están en `tools/python_curso/` (un script por bloque, con utilidades en `comun.py`):

```
cd tools/python_curso
python3 bloque_a1.py
```

Los bloques F y G necesitan `numpy`, `torch`, `pillow`, `opencv-python-headless`, `pymupdf`, `python-docx` y `pytesseract` (con Tesseract instalado) para verificar.

Las de Git y consola 6 a 40 con `tools/git_curso/` (`bloque_a2.py`, `bloque_b1.py`, `bloque_b2.py`, `bloque_c1.py`, `bloque_c2.py` y `bloque_d.py`; utilidades en `comun.py`, que simula GitHub con repositorios locales; ejecutan Git de verdad y fijan autor y fecha para que los resultados sean reproducibles). Las de Git y consola 1 a 5 con `tools/git_lessons.py`, que ejecuta cada comando en bash dentro de una carpeta temporal con la estructura del curso (comprueba salidas, orden único y que todas las soluciones dejen el mismo resultado). Las de Lógica 1 a 5 con `tools/logica_lessons.py` y las de la 6 a la 21 con `tools/logica_curso/` (`bloque_a.py`, `bloque_b.py`, `bloque_c.py`, con el intérprete en `comun.py`); traducen el pseudocódigo a Python para ejecutarlo. Para agregar lecciones se añade otra entrada al script (o se copia el script para otro curso). Regla general: nunca publicar un ejercicio sin comprobarlo con el lenguaje real.

El curso de SQL (28 lecciones) está en `tools/sql_curso/` (un script por bloque, `bloque_a.py` … `bloque_g.py`, con utilidades en `comun.py`). Necesita PostgreSQL 16, MySQL 8.0 y `pip install psycopg2-binary pymysql`. `verificar.sh` arranca los dos servidores en carpetas temporales, ejecuta los bloques (genera `assets/content/sql/leccion-NN.json`) y los apaga (se ejecuta como root, desde cualquier carpeta):

```
tools/sql_curso/verificar.sh              # todos los bloques
tools/sql_curso/verificar.sh bloque_c.py  # solo uno
```

Qué comprueba: cada ejemplo de la teoría (`ej`, `ej_error`, `ej_sonda`, `ej_cont`, `ej_oculto`) se ejecuta y muestra la respuesta real del motor; las opciones correctas de «predecir» coinciden con lo que devuelve el motor; las soluciones de «escribir» dan todas el mismo resultado (o dejan las tablas en el mismo estado) y, salvo `ambos=False`, también en el otro motor; el código inicial roto de las lecciones ★ falla; y el orden de los ejercicios de «ordenar» es único (prueba todas las permutaciones). Cada prueba corre en un estado limpio de la base `tienda` (se deshace con ROLLBACK; en MySQL, ante DDL o transacciones, se reconstruye la base).

Calificación en la app: `node tools/sql_curso/probar_pglite.mjs` (necesita `tools/descargar_pglite.sh`) carga el mismo `assets/pglite/sql_check.js` que usa la app y comprueba, sobre las 28 lecciones, que cada solución se califique como correcta, que cada código inicial roto se rechace, que la solución de otro ejercicio no pase, que en las lecciones de MySQL ninguna solución use sintaxis solo de PostgreSQL y que la base no quede contaminada. Se ejecuta también en el CI.

El curso de PHP (67 lecciones; hoy 1 a 30) está en `tools/php_curso/` (un script por bloque, `bloque_a.py`, `bloque_b.py`, `bloque_c.py`…, con utilidades en `comun.py`). Necesita el comando `php` (8.x; se probó con 8.3) con las extensiones `mbstring` y `pdo_sqlite`. `verificar.sh` ejecuta los bloques y genera `assets/content/php/leccion-NN.json`:

```
tools/php_curso/verificar.sh               # todos los bloques
tools/php_curso/verificar.sh bloque_b.py   # solo uno
```

Qué comprueba: cada ejemplo de la teoría (`ej`) imprime exactamente lo que dice el texto, y cada mensaje de error mostrado (`ej_error`) es el real de PHP; las opciones correctas de «predecir» coinciden con la salida real; las soluciones de «escribir» pasan todos los ejemplos sin avisos ni errores; el código roto de los ejercicios de corregir (`X`) falla; y el orden de los ejercicios de «ordenar» es **único**: se prueban todas las permutaciones y la correcta debe ser la única que pasa **todos** los casos (`mas=[(entrada, salida)]` agrega casos; sirve para descubrir que, con un solo caso, dos órdenes distintos darían el mismo resultado). Los huecos de «completar» se marcan `{{así}}` (no `[[así]]`, porque los arreglos de PHP se escriben `[[1, 2], [3]]`). Los ciclos infinitos se cortan a los 2 s (`max_execution_time`).
