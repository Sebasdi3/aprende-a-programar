# Temario completo de ProgramApp

Documento de referencia para el contenido de la app. Cualquier lección nueva debe seguir estas reglas y encajar en este orden.

## Reglas generales

- Cada lección tiene teoría corta y de 3 a 5 ejercicios distintos, repartidos así:
  - **3 ejercicios** en las lecciones de teoría.
  - **4 ejercicios** en las lecciones de práctica.
  - **5 ejercicios** en las lecciones que cierran un bloque o un proyecto.
  - Las lecciones marcadas con ★ (ver "Temas de énfasis") siempre llevan 5 ejercicios.
- Los ejercicios son **acumulativos**: combinan la lección actual con las anteriores. Lo importante es que el código funcione, incluso en interfaces gráficas.
- La dificultad sube de forma gradual. Cada curso sigue la ruta estándar del lenguaje, desde "hola mundo" hasta proyectos grandes.
- Cada curso cierra con un mini-proyecto y trae una **referencia rápida** que se puede consultar sin internet.
- La teoría puede incluir videos descargados para uso personal.
- **Estado actual:** PHP está completo: 67 lecciones (rama `php-curso-completo`). Python está completo (lecciones 1–69); Lógica está completa (lecciones 1–21: 19 temas más 2 mini-proyectos); Git, GitHub y consola está completo (lecciones 1–40: consola, Git local, GitHub, GitHub Desktop y el mini-proyecto). Las redactadas se marcan con ✅ en las listas de abajo. Se redactaron con 5 ejercicios cada una (el formato admite de 3 a 5); si se prefiere seguir al pie de la letra la regla de arriba (3 en teoría, 4 en práctica), se pueden recortar. El detalle de cada lección redactada (temas, estructura y descripción de sus ejercicios) está en la sección «Lecciones ya redactadas» al final de este documento.
- Orden de cursos: Lógica y estructuras de datos → Git, GitHub y consola → Python → PHP → SQL → HTML y CSS → JavaScript → Laravel → Java → COBOL → Fortran.

---

## 1. Lógica y estructuras de datos

**Bloque A: pensar como programador**
1. Qué es un algoritmo ✅
2. Pseudocódigo y diagramas de flujo ✅
3. Variables y tipos de datos ✅
4. Operadores aritméticos, de comparación y lógicos ✅
5. Condicionales (si / si no) ✅
6. Ciclos (mientras, para) ✅
7. Seguir un programa a mano con tablas de seguimiento ✅
8. Funciones y dividir un problema en partes ✅

**Bloque B: estructuras de datos**
9. Listas y arreglos ✅
10. Cadenas de texto ✅
11. Diccionarios (mapas) y conjuntos ✅
12. Pilas y colas ✅
13. Listas enlazadas ✅
14. Árboles ✅
15. Grafos (introducción) ✅

**Bloque C: algoritmos**
16. Búsqueda (lineal y binaria) ✅
17. Ordenamiento (burbuja, selección, inserción, rápido) ✅
18. Recursión ✅
19. Complejidad: introducción a la notación Big O ✅

**Mini-proyectos (en pseudocódigo):**
20. Adivina el número ✅
21. Agenda de contactos ✅

---

## 2. Git, GitHub y consola

**Bloque A: consola Git Bash**
1. Qué es una consola y cómo abrir Git Bash ✅
2. Moverse: `pwd`, `ls`, `cd` ✅
3. Rutas absolutas y relativas ✅
4. Crear y organizar: `mkdir`, `touch`, `cp`, `mv` ✅
5. Borrar con cuidado: `rm` ✅
6. Ver y escribir archivos: `cat`, `less`, `echo`, redirección `>` ✅
7. Tuberías y búsqueda básica: `|`, `grep` ✅
8. Atajos y trucos (tabulador, historial, `clear`) ✅

**Bloque B: Git**
9. Qué es el control de versiones ✅
10. Instalar y configurar Git (nombre y correo) ✅
11. Primer repositorio: `git init`, `git status` ✅
12. Guardar cambios: `git add`, `git commit` ✅
13. Ver el historial: `git log`, `git diff` ✅
14. Ignorar archivos con `.gitignore` ✅
15. Deshacer cambios: `restore`, `reset`, `revert` ✅
16. Ramas: `branch`, `switch` ✅
17. Unir ramas: `merge` ✅
18. Resolver conflictos ✅
19. Guardar trabajo a medias: `stash` ✅
20. Etiquetas y versiones (`tag`) ✅

**Bloque C: GitHub**
21. Qué es GitHub y crear una cuenta ✅
22. Crear un repositorio (público y privado) ✅
23. `clone`, `remote`, `push`, `pull`, `fetch` ✅
24. Autenticación: HTTPS con token y llaves SSH ✅
25. README y Markdown ✅
26. Issues ✅
27. Ramas y Pull Requests ✅
28. Forks y colaborar en proyectos ajenos ✅
29. Licencias ✅
30. Seguridad: no subir contraseñas ni llaves ✅
31. GitHub Actions (introducción) ✅

**Bloque D: GitHub Desktop**
32. Instalar e iniciar sesión ✅
33. Clonar y crear repositorios ✅
34. Hacer commits desde la interfaz ✅
35. Ramas y Pull Requests desde la interfaz ✅
36. Push, pull y sincronizar ✅
37. Historial y deshacer cambios ✅
38. Resolver conflictos con la interfaz ✅
39. Cuándo usar consola y cuándo usar Desktop ✅

40. **Mini-proyecto:** subir un proyecto propio a GitHub, crear una rama, hacer un Pull Request y unirlo ✅

---

## 3. Python

Las lecciones marcadas con ★ son **temas de énfasis**: llevan explicaciones más detalladas y ejercicios más difíciles y prácticos (ver más abajo).

**Bloque A: fundamentos**
1. Hola mundo e intérprete ✅
2. Variables y tipos ✅
3. Entrada y salida: `input`, `print` ✅
4. Operadores ✅
5. Cadenas y f-strings ✅
6. ★ Métodos de cadenas en profundidad (`split`, `join`, `replace`, `strip`, `find`, cortes, `format`...) ✅
7. Condicionales ✅
8. Ciclos `while` y `for`, `range` ✅
9. Listas ✅
10. Tuplas ✅
11. Diccionarios ✅
12. Conjuntos ✅
13. ★ Funciones: parámetros, retorno y valores por defecto ✅
14. ★ Funciones avanzadas: `*args`, `**kwargs`, `lambda`, recursión y funciones como valores ✅
15. Alcance de variables ✅
16. Comprensiones de listas ✅

**Bloque B: programas más sólidos**
17. Manejo de errores: `try` / `except` ✅
18. ★ Archivos: leer y escribir ✅
19. ★ Archivos externos: rutas con `pathlib`, `with`, codificación y archivos de texto vs. binarios ✅
20. ★ Serialización: JSON, CSV y `pickle` ✅
21. ★ **Modularización:** módulos e `import` ✅
22. ★ Paquetes: carpetas, `__init__.py` y `if __name__ == "__main__"` ✅
23. Entornos virtuales y `pip` ✅
24. Biblioteca estándar: `datetime`, `random`, `os` ✅
25. Pruebas con `unittest` / `pytest` ✅

**Bloque C: programación orientada a objetos**
26. Clases y objetos ✅
27. ★ Herencia ✅
28. ★ Herencia múltiple, `super()` y orden de resolución (MRO) ✅
29. ★ Polimorfismo ✅
30. Encapsulamiento ✅
31. Métodos especiales y propiedades ✅

**Bloque D: aplicaciones**
32. Interfaces gráficas con Tkinter ✅
33. Bases de datos con SQLite ✅
34. Consumir APIs con `requests` ✅

**Bloque E: proyectos grandes**
35. Calculadora con interfaz gráfica ✅
36. Lista de tareas ✅
37. Sistema de contaduría ✅
38. Caja registradora de supermercado ✅
39. Inventario de almacén mayorista ✅

**Bloque F: avanzado, crear un LLM**
40. NumPy básico ✅
41. Probabilidad y modelos de lenguaje simples (n-gramas) ✅
42. Tokenización ✅
43. Una red neuronal simple desde cero ✅
44. Introducción a PyTorch: tensores, gradientes automáticos y un ciclo de entrenamiento ✅
45. Rehacer la misma red neuronal con PyTorch y comparar con la versión de NumPy ✅
46. Embeddings ✅
47. Atención y mini Transformer ✅
48. Entrenar un modelo pequeño y generar texto ✅

**Bloque G: OCR, convertir imágenes y archivos a texto**

Primero se usa un OCR ya hecho para entender cómo funciona; después se construye uno propio desde cero. Todo corre sin internet y con los archivos solo en el equipo.

*Etapa 1: usar un OCR ya hecho*
49. Qué es el OCR y cómo funciona (de píxeles a letras) ✅
50. Leer texto de una imagen con Tesseract y `pytesseract` ✅
51. Probar PaddleOCR y comparar resultados ✅
52. Mejorar la lectura: preprocesar imágenes (escala de grises, contraste, binarización, rotación) con Pillow y OpenCV ✅
53. Medir la calidad: tasa de error de caracteres y de palabras ✅
54. Extraer texto de PDF, Word y archivos de texto (`PyMuPDF`, `python-docx`) y OCR para PDF escaneados ✅
55. Guardar el resultado: `.txt`, JSON y SQLite, con el nombre del archivo original, la fecha y la página ✅
56. Procesar carpetas completas por lotes, con barra de progreso y manejo de errores ✅

*Etapa 2: crear tu propio OCR desde cero*
57. Un OCR "a mano" sin inteligencia artificial: binarizar, separar líneas y separar caracteres ✅
58. Reconocer caracteres comparando con plantillas ✅
59. Preparar los datos: generar texto sintético (tipografías, ruido, rotaciones) y recortar campos de documentos reales ✅
60. Etiquetar tus propios recortes con una herramienta local ✅
61. Una red neuronal para caracteres sueltos (primero dígitos, luego letras y acentos) ✅
62. Entrenar, evaluar y mejorar: sobreajuste y aumento de datos ✅
63. Leer una línea completa de una vez: CRNN y CTC ✅
64. Entrenar tu modelo de líneas con datos sintéticos y afinarlo con recortes reales ✅
65. Detectar y leer los campos de un documento de formato fijo (cédula, RIF) ✅
66. Comparar tu OCR con Tesseract y PaddleOCR y decidir cuál usar en cada caso ✅

*Etapa 3: el asistente completo*
67. Buscar en el texto guardado (búsqueda de palabras y búsqueda por similitud con embeddings) ✅
68. Preguntarle a un LLM sobre los documentos guardados (recuperar los fragmentos relevantes y responder con ellos) ✅
69. Interfaz gráfica final: arrastrar archivos, ver el texto extraído, buscar y preguntar ✅

**Proyecto final:** una aplicación que recibe imágenes, PDF y documentos, extrae su texto con un OCR propio (para documentos de formato fijo como la cédula y el RIF) o con uno ya hecho (para cartas y evidencias), lo guarda en una base de datos local y responde preguntas sobre él.

> **Notas técnicas:**
> - El OCR (reconocer letras en una imagen) y el LLM (entender y responder con texto) son dos piezas distintas. El LLM se usa sobre el texto ya extraído.
> - Un OCR propio funciona mejor en documentos de formato fijo y con pocos caracteres posibles (cédula, RIF). En documentos libres (cartas, evidencias) es normal que uno ya hecho lo supere.
> - Los documentos de personas reales (cédulas, RIF) se procesan solo en el equipo: no se suben a internet, a servicios en línea ni al repositorio.

### Temas de énfasis en Python (★)

Herencia, polimorfismo, métodos de cadenas, módulos, paquetes, archivos externos, serialización y funciones son los temas donde más se traba la gente, así que reciben un trato especial.

**Cómo se explican**
- Primero una analogía de la vida real y un ejemplo mínimo.
- Luego un ejemplo real, con **traza paso a paso**: qué hace Python línea por línea y qué valor tiene cada variable.
- Una sección de "errores comunes" con el mensaje de error que aparece y por qué.
- Un resumen final con la idea clave en una o dos frases.

**Cómo se practican (5 ejercicios, dificultad creciente)**
1. **Predecir la salida:** ¿qué imprime este código y por qué?
2. **Completar el código:** faltan líneas o partes clave.
3. **Corregir el error:** el código falla y hay que arreglarlo.
4. **Escribir desde cero:** a partir de un enunciado, con pruebas automáticas que verifican que funcione.
5. **Mini-reto integrador:** combina el tema con lecciones anteriores (por ejemplo, herencia + archivos + funciones).

Ejemplos de ejercicios prácticos:
- *Cadenas:* limpiar y normalizar una lista de nombres sucios; contar palabras de un texto.
- *Funciones:* una calculadora con funciones y valores por defecto; una función que recibe cualquier cantidad de números.
- *Archivos y serialización:* guardar y cargar una agenda en JSON; leer un CSV de ventas y totalizarlo.
- *Módulos y paquetes:* separar un programa en carpetas (`modelos/`, `utilidades/`) con su `__init__.py`.
- *Herencia y polimorfismo:* una jerarquía de empleados (gerente, vendedor) que calculan su sueldo de forma distinta, usados desde un mismo ciclo.

---

## 4. PHP

Curso de **PHP 8** (se verifica con PHP 8.3), pensado para quien ya pasó por Lógica, Git y Python: se parte de cero en PHP, pero no de cero en programación (se comparan ideas con Python cuando ayuda). Va desde «hola mundo» hasta una aplicación web con base de datos, sesiones, seguridad y una API. **Temario de 67 lecciones, aprobado por el dueño el 2026-12-20, que además autorizó ampliarlo si hace falta para que se entienda a la perfección**; las ✅ ya están redactadas y verificadas con PHP real.

Convenciones del curso (detalle en `docs/FORMATO-LECCIONES.md`): los ejercicios de escribir llevan el cuerpo del programa **sin** `<?php` (se antepone solo); la entrada se lee con `fgets(STDIN)` y cada ejemplo de prueba la proporciona; nombres de variables y funciones en español y en `camelCase`; las lecciones ★ llevan analogía, paso a paso, errores comunes con el mensaje real de PHP, idea clave y un ejercicio de corregir el error.

**Primeros pasos**
1. Qué es PHP y cómo se ejecuta ✅
2. Variables y tipos ✅
3. Texto: comillas, interpolación y concatenación ✅
4. Pedir datos y convertir tipos ✅
5. Operadores ✅

**Control del flujo**
6. Condicionales: `if`, `elseif` y `else` ✅
7. `match` y `switch` ✅
8. Ciclos `while` y `do-while` ✅
9. El ciclo `for`, `break` y `continue` ✅
10. Ciclos anidados y patrones comunes ✅

**Arreglos**
11. Arreglos indexados ✅
12. ★ `foreach`: recorrer arreglos ✅
13. Arreglos asociativos ✅
14. Arreglos de arreglos (multidimensionales) ✅
15. Agregar, quitar y buscar en arreglos ✅
16. Ordenar, cortar y unir arreglos ✅

**Funciones**
17. ★ Funciones: parámetros y `return` ✅
18. Tipos en funciones, `strict_types`, `null` y tipos unión ✅
19. Valores por defecto, argumentos con nombre y variádicas ✅
20. Alcance de las variables, `static` y referencias ✅
21. Funciones anónimas, funciones flecha y callbacks ✅
22. `array_map`, `array_filter`, `array_reduce` y `usort` ✅
23. Recursión ✅

**Texto, fechas y formato**
24. Cadenas a fondo ✅
25. Dar formato: `sprintf`, `printf` y `number_format` ✅
26. Expresiones regulares básicas ✅
27. Fechas y horas con `DateTime` ✅

**Archivos y JSON**
28. Archivos de texto ✅
29. JSON ✅
30. CSV y carpetas ✅

**La web**
31. PHP dentro de HTML y el servidor integrado ✅
32. Formularios con GET ✅
33. ★ Formularios con POST ✅
34. Validar datos y escapar la salida ✅
35. Redirecciones, cabeceras y códigos HTTP ✅
36. Cookies ✅
37. ★ Sesiones ✅
38. `include`, `require` y plantillas ✅

**Programación orientada a objetos**
39. ★ Clases y objetos ✅
40. Constructores y propiedades promovidas ✅
41. Visibilidad, encapsulación y `readonly` ✅
42. ★ Herencia ✅
43. Clases abstractas e interfaces ✅
44. Traits ✅
45. `static`, constantes de clase y enums ✅
46. Polimorfismo y composición ✅
47. ★ Excepciones ✅
48. Métodos mágicos, comparar y clonar objetos ✅

**Organización del código**
49. Namespaces y autoload ✅
50. Composer y paquetes ✅
51. Estilo (PSR-12) y pruebas con PHPUnit ✅

**Base de datos con PDO** (SQLite para practicar sin instalar nada; MySQL como motor de producción, enlazado con el curso de SQL)
52. PDO: conectarse a la base de datos ✅
53. ★ Consultas preparadas ✅
54. CRUD completo ✅
55. Relaciones y `JOIN` desde PHP ✅
56. Transacciones ✅
57. Patrón repositorio ✅

**Seguridad**
58. XSS e inyección SQL ✅
59. ★ Contraseñas con hash y inicio de sesión ✅
60. CSRF y sesiones seguras ✅

**APIs**
61. Una API con JSON ✅
62. Consumir APIs con cURL ✅
63. Un router y una API REST mínima ✅

**Proyectos**
64. Inventario web: diseño y base de datos ✅
65. Inventario: CRUD y búsqueda ✅
66. Inventario: inicio de sesión y permisos ✅
67. Inventario: API y cierre ✅

**Mini-proyecto final:** inventario web con inicio de sesión (lecciones 64 a 67).

Ejemplos de ejercicios prácticos:
- *Ciclos:* tablas de multiplicar, números primos, contar dígitos, triángulos con `str_repeat`.
- *Arreglos:* promedios, máximos, contar palabras con un arreglo asociativo, ordenar una lista de productos.
- *Formularios:* validar un registro (nombre, correo, edad) y mostrar los errores sin perder lo escrito.
- *POO:* una jerarquía de empleados que calculan su sueldo de forma distinta, usados desde un mismo ciclo.
- *Base de datos:* un CRUD de productos que reutiliza la tabla `productos` de la tienda del curso de SQL.

---

## 5. SQL

Curso con **PostgreSQL y MySQL**. Las lecciones **alternan el motor de práctica**: las impares practican con PostgreSQL 16 y las pares con MySQL 8.0; la teoría de cada lección explica los dos y marca sus diferencias (mayúsculas al comparar, `||`, `/`, orden de los NULL, `FULL JOIN`, fechas, transacciones, etc.). Todos los ejemplos, resultados y ejercicios se verifican contra los dos motores reales (`tools/sql_curso/`). En la app, los ejercicios de escribir SQL se califican además **por resultado** ejecutando la consulta en PGlite (PostgreSQL real en WebAssembly) cuando es posible; MySQL se compara por texto donde la sintaxis es exclusiva de ese motor. Base de práctica común: la tienda (`clientes`, `productos`, `pedidos`, `detalle_pedido`).

**Primeros pasos**
1. Qué es una base de datos y qué es SQL ✅
2. Tablas, filas y columnas: la base «tienda» ✅

**Consultar datos**
3. `SELECT`: elegir y calcular columnas ✅
4. `WHERE`: filtrar filas ✅
5. `IN`, `BETWEEN`, `LIKE` y `NULL` ✅
6. `ORDER BY`, `LIMIT`, `OFFSET` y `DISTINCT` ✅

**Modificar datos y crear tablas**
7. `INSERT`, `UPDATE` y `DELETE` ✅
8. Tipos de datos ✅
9. `CREATE TABLE`, restricciones y `ALTER` ✅
10. Claves foráneas y relaciones 1:N ✅

**Unir y resumir datos**
11. ★ `INNER JOIN`: unir tablas ✅
12. ★ `LEFT`, `RIGHT`, `FULL`, `CROSS` y auto-`JOIN` ✅
13. Funciones de agregación ✅
14. ★ `GROUP BY`: agrupar filas ✅
15. `HAVING`: filtrar grupos ✅

**Consultas avanzadas**
16. ★ Subconsultas ✅
17. `CASE`, `UNION`, `INTERSECT` y `EXCEPT` ✅
18. Funciones de texto ✅
19. Fechas y horas ✅

**Diseño, rendimiento y seguridad de los datos**
20. Normalización y relaciones muchos a muchos ✅
21. Índices y `EXPLAIN` ✅
22. Vistas ✅
23. Transacciones ✅
24. CTE y funciones de ventana ✅

**Cada motor a su manera**
25. Lo propio de PostgreSQL (el motor que usa Supabase) ✅
26. Lo propio de MySQL ✅

**Mini-proyectos**
27. Inventario con proveedores (PostgreSQL) ✅
28. Ventas y reportes (MySQL) ✅

---

## 6. HTML y CSS

**HTML**
1. Estructura de una página
2. Texto, títulos y párrafos
3. Enlaces e imágenes
4. Listas y tablas
5. Formularios
6. Etiquetas semánticas
7. Accesibilidad

**CSS**
8. Selectores
9. Colores y tipografía
10. Modelo de caja
11. `display` y posicionamiento
12. Flexbox
13. Grid
14. Diseño responsive y `media queries`
15. Variables CSS
16. Transiciones y animaciones

**Mini-proyecto:** página personal y landing page.

---

## 7. JavaScript

1. Sintaxis, variables y tipos
2. Operadores, condicionales y ciclos
3. Funciones y funciones flecha
4. Arreglos y métodos (`map`, `filter`, `reduce`)
5. Objetos
6. El DOM
7. Eventos
8. Formularios
9. JSON y `localStorage`
10. Asincronía: callbacks, promesas, `async` / `await`
11. `fetch` y APIs
12. Módulos
13. Clases
14. Manejo de errores
15. Node.js (introducción)

**Mini-proyectos:** lista de tareas, calculadora y app del clima con una API.

---

## 8. Laravel

1. Requisitos: PHP y Composer
2. Instalación y estructura de carpetas
3. Rutas
4. Controladores
5. Vistas con Blade
6. Migraciones
7. Eloquent y modelos
8. Relaciones entre modelos
9. Formularios y validación
10. Autenticación (Breeze)
11. Middleware
12. CRUD completo
13. API REST y recursos
14. Pruebas
15. Despliegue

**Mini-proyecto:** sistema de inventario completo.

---

## 9. Java

1. Instalar el JDK y hola mundo
2. Variables, tipos y operadores
3. Condicionales y ciclos
4. Métodos
5. Arreglos y `String`
6. Clases y objetos
7. Herencia, clases abstractas e interfaces
8. Colecciones y genéricos
9. Excepciones
10. Archivos
11. Lambdas y Streams
12. Interfaces gráficas (Swing o JavaFX)
13. JDBC y bases de datos
14. Maven
15. Pruebas con JUnit

**Mini-proyecto:** aplicación de escritorio con base de datos.

---

## 10. COBOL

El lenguaje de bancos, seguros y gobierno: sigue moviendo millones de transacciones al día. Se practica con GnuCOBOL, que es gratuito y corre en cualquier equipo.

**Bloque A: fundamentos**
1. Qué es COBOL y dónde se usa (bancos, seguros, gobierno, mainframes)
2. Instalar GnuCOBOL y hola mundo
3. Estructura de un programa: las cuatro divisiones (`IDENTIFICATION`, `ENVIRONMENT`, `DATA`, `PROCEDURE`)
4. Reglas de escritura: columnas, punto final y formato libre
5. Datos: `WORKING-STORAGE`, niveles y la cláusula `PICTURE` (`9`, `X`, `A`, `V`, `S`)
6. Variables numéricas y alfanuméricas, `VALUE` y constantes
7. Pantalla y teclado: `DISPLAY` y `ACCEPT`
8. Aritmética: `ADD`, `SUBTRACT`, `MULTIPLY`, `DIVIDE`, `COMPUTE`, `ROUNDED` y `ON SIZE ERROR`

**Bloque B: control y datos**
9. Condicionales: `IF`, `EVALUATE` y nombres de condición (nivel 88)
10. Ciclos y párrafos: `PERFORM` (`UNTIL`, `VARYING`, `TIMES`)
11. Cadenas: `STRING`, `UNSTRING`, `INSPECT` y referencias de modificación
12. Tablas (`OCCURS`) e índices
13. Registros y grupos: `MOVE CORRESPONDING` y `REDEFINES`
14. Formato de salida: `PICTURE` editado (`Z`, `$`, comas y puntos)

**Bloque C: programas reales**
15. Subprogramas: `CALL`, `LINKAGE SECTION` y `COPY` (copybooks)
16. Archivos secuenciales: `SELECT`, `FD`, `OPEN`, `READ`, `WRITE`, `CLOSE`
17. Archivos indexados y relativos
18. Control de errores de archivo con `FILE STATUS`
19. Ordenar y combinar: `SORT` y `MERGE`
20. Informes con encabezados, totales y cortes de control
21. Fechas y funciones intrínsecas
22. SQL embebido (introducción)

**Mini-proyecto:** inventario de almacén con archivo indexado y un reporte de ventas por lotes con cortes de control y totales.

---

## 11. Fortran

1. Qué es Fortran y para qué se usa (cálculo científico)
2. Instalar `gfortran` y hola mundo
3. Variables, tipos e `implicit none`
4. Operadores
5. Condicionales
6. Ciclos `do`
7. Arreglos
8. Funciones y subrutinas
9. Módulos
10. Entrada y salida de archivos
11. Precisión numérica (`kind`)

**Mini-proyecto:** cálculo numérico (raíces de ecuaciones e integración) y una simulación sencilla.

---

## Lecciones ya redactadas (detalle)

Estructura de cada lección redactada: teoría corta con ejemplos y 5 ejercicios. En los cursos de lenguajes el orden habitual es: 1) predecir la salida (opción múltiple), 2) completar con fichas, 3) ordenar líneas, 4) escribir código sencillo, 5) escribir código que mezcla lo anterior. El curso de Lógica usa opción múltiple, completar y ordenar (sin escribir código, porque el pseudocódigo no se puede comprobar). El detalle de cada tipo está en `docs/FORMATO-LECCIONES.md`.

<!-- DETALLE-LECCIONES:INICIO -->
**Resumen:** Lógica y estructuras de datos: 21 lecciones, Git, GitHub y consola: 40 lecciones, Python: 69 lecciones, PHP: 67 lecciones, SQL: 28 lecciones (total 225).


Generado con `python3 tools/resumen_lecciones.py` a partir de los JSON de `assets/content/`. Las líneas «Qué enseña» y «Retoma» salen de las notas escritas a mano en ese script.

### Lógica y estructuras de datos

#### Lógica y estructuras de datos · lección 1: Qué es un algoritmo

- Identificador y archivo: `logica-01` · `assets/content/logica/leccion-01.json`
- Qué enseña: Qué es un algoritmo; sus tres cualidades (claro, con orden, que termina); un programa es un algoritmo escrito para la computadora.
- Retoma de antes: Es la primera lección.
- Teoría: 103 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Qué es un algoritmo?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Este algoritmo para hervir agua tiene un defecto. ¿Cuál?
  3. **Completar** (3 huecos, 5 fichas): Completa los pasos del café.
  4. **Ordenar líneas** (4 líneas): Ordena los pasos para sacar dinero de un cajero.
  5. **Opción múltiple** (3 opciones): ¿Cuál de estos es un buen algoritmo para cruzar la calle?

#### Lógica y estructuras de datos · lección 2: Pseudocódigo y diagramas de flujo

- Identificador y archivo: `logica-02` · `assets/content/logica/leccion-02.json`
- Qué enseña: Pseudocódigo (`Inicio`, `Fin`, `Escribir`, `Leer`), ejecución de arriba hacia abajo y figuras del diagrama de flujo (óvalo, rectángulo, paralelogramo, rombo).
- Retoma de antes: El orden y el final de un algoritmo (lección 1).
- Teoría: 137 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo?
  2. **Opción múltiple** (3 opciones): ¿Qué figura del diagrama de flujo se usa para una decisión de sí o no?
  3. **Completar** (2 huecos, 4 fichas): Completa las palabras que abren y cierran el algoritmo.
  4. **Ordenar líneas** (5 líneas): Ordena las líneas: debe saludar, presentarse y despedirse, en ese orden.
  5. **Opción múltiple** (3 opciones): ¿Cuál es un algoritmo completo y bien escrito? (recuerda las tres cualidades de un buen algoritmo)

#### Lógica y estructuras de datos · lección 3: Variables y tipos de datos

- Identificador y archivo: `logica-03` · `assets/content/logica/leccion-03.json`
- Qué enseña: Variables y asignación con `<-`; tipos entero, real, texto y lógico; una variable copia el valor de otra; buenos nombres.
- Retoma de antes: `Escribir` y la ejecución en orden (lección 2).
- Teoría: 145 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo?
  2. **Opción múltiple** (4 opciones): ¿De qué tipo es el dato 9.5?
  3. **Completar** (2 huecos, 4 fichas): Guarda el nombre "Ana" (texto) y la edad 20 (número), y muéstralos.
  4. **Ordenar líneas** (3 líneas): Ordena las líneas para que se muestre 15.
  5. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo? Recuerda que una variable copia el valor, no queda unida a la otra.

#### Lógica y estructuras de datos · lección 4: Operadores

- Identificador y archivo: `logica-04` · `assets/content/logica/leccion-04.json`
- Qué enseña: Operadores aritméticos (`+ - * /`, `DIV`, `MOD`), de comparación (`= <> < > <= >=`) y lógicos (`Y`, `O`, `NO`); precedencia; saber si un número es par.
- Retoma de antes: Variables y asignación (lección 3).
- Teoría: 157 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (2 opciones): Si x vale 5, ¿qué valor tiene x > 3 Y x < 10?
  3. **Completar** (2 huecos, 4 fichas): Muestra el resto y luego el cociente entero de dividir a entre b.
  4. **Ordenar líneas** (3 líneas): Ordena las líneas para mostrar el área de un cuadrado de lado 4.
  5. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo? (¿n es par?)

#### Lógica y estructuras de datos · lección 5: Condicionales

- Identificador y archivo: `logica-05` · `assets/content/logica/leccion-05.json`
- Qué enseña: Condicionales `Si … Entonces … Sino … FinSi`, condiciones compuestas con `Y`/`O`/`NO`, sangría y el rombo del diagrama de flujo.
- Retoma de antes: Comparaciones y operadores lógicos (lección 4) y variables (lección 3).
- Teoría: 140 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo?
  3. **Completar** (4 huecos, 5 fichas): Completa las palabras del condicional para saber si n es par o impar.
  4. **Ordenar líneas** (6 líneas): Ordena las líneas: lee un número y muestra si es positivo o no.
  5. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué valor tiene x al final? Sigue el algoritmo paso a paso.

#### Lógica y estructuras de datos · lección 6: Ciclos: mientras y para

- Identificador y archivo: `logica-06` · `assets/content/logica/leccion-06.json`
- Qué enseña: Ciclos `Mientras` y `Para` (con `Con Paso` y `Para cada`), ciclo infinito, acumuladores y condicionales dentro de un ciclo.
- Retoma de antes: Condicionales y operadores (lecciones 4 y 5), variables (lección 3) y las tres cualidades de un algoritmo (lección 1).
- Teoría: 260 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué pasa con este algoritmo?
  3. **Completar** (3 huecos, 5 fichas): Completa el ciclo que suma los números del 1 al 4.
  4. **Ordenar líneas** (6 líneas): Ordena las líneas para una cuenta regresiva: 3, 2, 1 y luego ¡Despegue!
  5. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo? (cuenta algo con un ciclo y un condicional)

#### Lógica y estructuras de datos · lección 7: Seguir un programa con tablas de seguimiento

- Identificador y archivo: `logica-07` · `assets/content/logica/leccion-07.json`
- Qué enseña: Tablas de seguimiento: una columna por variable y una fila por vuelta; usarlas para predecir resultados y encontrar errores de una vuelta de más o de menos.
- Retoma de antes: Los ciclos `Mientras` y los acumuladores (lección 6).
- Teoría: 231 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Sigue el algoritmo con una tabla de seguimiento. ¿Qué muestra?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Esta tabla muestra los valores de x al terminar cada vuelta de un ciclo. ¿Cuánto valía x al empezar la vuelta 3?
  3. **Completar** (3 huecos, 6 fichas): Completa la tabla de seguimiento de este algoritmo.
  4. **Ordenar líneas** (5 líneas): Ordena las líneas para mostrar los pares hasta 6: 2, 4 y 6.
  5. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Este algoritmo debía sumar 1 + 2 + 3, pero tiene un error. Sigue su tabla: ¿qué muestra de verdad?

#### Lógica y estructuras de datos · lección 8: Funciones: dividir un problema en partes

- Identificador y archivo: `logica-08` · `assets/content/logica/leccion-08.json`
- Qué enseña: Funciones: `Funcion`, parámetros, `Retornar`, variables locales y dividir un problema en partes con nombre.
- Retoma de antes: Operadores `MOD` (lección 4), condicionales (lección 5) y ciclos (lección 6).
- Teoría: 182 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo?
  2. **Opción múltiple** (3 opciones): ¿Qué hace `Retornar` dentro de una función?
  3. **Completar** (3 huecos, 5 fichas): Completa la función que calcula el promedio de dos números.
  4. **Ordenar líneas** (5 líneas): Ordena las líneas: define la función triple y muestra el triple de 5.
  5. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo? (suma solo los pares)

#### Lógica y estructuras de datos · lección 9: Listas y arreglos

- Identificador y archivo: `logica-09` · `assets/content/logica/leccion-09.json`
- Qué enseña: Listas: posiciones desde 0, `Longitud`, cambiar datos, `Agregar`, recorrer con `Para` y `Para cada`; `b <- a` no copia una lista.
- Retoma de antes: Ciclos (lección 6), funciones (lección 8) y la copia de variables simples (lección 3).
- Teoría: 204 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo? Recuerda que `b <- a` no copia una lista.
  3. **Completar** (2 huecos, 4 fichas): Completa el ciclo que suma todas las notas.
  4. **Ordenar líneas** (8 líneas): Ordena las líneas para mostrar el mayor número de la lista (12).
  5. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo? (cuenta cuántos datos superan el límite)

#### Lógica y estructuras de datos · lección 10: Cadenas de texto

- Identificador y archivo: `logica-10` · `assets/content/logica/leccion-10.json`
- Qué enseña: Cadenas de texto: posiciones, `+`, `Mayusculas`, `Minusculas`, `Contiene`, recorrer letra por letra, invertir y palíndromos.
- Retoma de antes: Listas y posiciones (lección 9), ciclos `Para cada` (lección 6) y funciones (lección 8).
- Teoría: 159 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Qué muestra este algoritmo? Recuerda que las posiciones empiezan en 0.
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo?
  3. **Completar** (2 huecos, 4 fichas): Completa el algoritmo que cuenta las vocales de una frase.
  4. **Ordenar líneas** (5 líneas): Ordena las líneas para invertir el texto sol y mostrar los.
  5. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo? (¿son palíndromos?)

#### Lógica y estructuras de datos · lección 11: Diccionarios y conjuntos

- Identificador y archivo: `logica-11` · `assets/content/logica/leccion-11.json`
- Qué enseña: Diccionarios (clave y valor, `Contiene`, `Borrar`), conjuntos (sin repetidos, `Conjunto`) y contar frecuencias.
- Retoma de antes: Listas (lección 9), cadenas (lección 10), condicionales y funciones.
- Teoría: 208 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo? Un conjunto no guarda repetidos.
  3. **Completar** (2 huecos, 4 fichas): Completa el algoritmo que cuenta cuántas veces aparece cada palabra.
  4. **Ordenar líneas** (4 líneas): Ordena las líneas para que se muestre 10.
  5. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo? (cuenta los datos que ya habían aparecido)

#### Lógica y estructuras de datos · lección 12: Pilas y colas

- Identificador y archivo: `logica-12` · `assets/content/logica/leccion-12.json`
- Qué enseña: Pilas (último en entrar, primero en salir, `Sacar`) y colas (primero en entrar, primero en salir, `SacarPrimero`); comprobar paréntesis.
- Retoma de antes: Listas y `Agregar` (lección 9), ciclos `Mientras` (lección 6) y cadenas (lección 10).
- Teoría: 175 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo? Recuerda que una pila saca primero el último que entró.
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo? Una cola atiende primero al primero que llegó.
  3. **Completar** (2 huecos, 4 fichas): Completa el algoritmo que invierte un texto usando una pila.
  4. **Ordenar líneas** (5 líneas): Ordena las líneas: atiende a los clientes de la cola, uno por uno, y al final avisa.
  5. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo? (¿están bien cerrados los paréntesis?)

#### Lógica y estructuras de datos · lección 13: Listas enlazadas

- Identificador y archivo: `logica-13` · `assets/content/logica/leccion-13.json`
- Qué enseña: Listas enlazadas: nodos con `valor` y `siguiente`, `Nulo`, recorrer, insertar al principio.
- Retoma de antes: Variables que apuntan a lo mismo (lección 9), ciclos `Mientras` y funciones.
- Teoría: 227 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué valor tiene `siguiente` en el último nodo de una lista enlazada?
  3. **Completar** (2 huecos, 4 fichas): Completa el algoritmo que cuenta cuántos nodos tiene la lista.
  4. **Ordenar líneas** (6 líneas): Ordena las líneas: pon un nodo nuevo al principio de la lista y muestra los dos primeros valores (1 y 2).
  5. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo? (suma los valores de todos los nodos)

#### Lógica y estructuras de datos · lección 14: Árboles

- Identificador y archivo: `logica-14` · `assets/content/logica/leccion-14.json`
- Qué enseña: Árboles binarios: raíz, hijos, hojas, `izquierdo` y `derecho`; árbol de búsqueda y búsqueda bajando por las ramas.
- Retoma de antes: Nodos y enlaces de la lista enlazada (lección 13), ciclos y condicionales.
- Teoría: 244 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo? Usa el árbol de la teoría.
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): En este árbol, ¿cuál de estos nodos es una hoja (no tiene hijos)?
  3. **Completar** (2 huecos, 4 fichas): Completa la búsqueda del 6: baja por el árbol comparando con cada nodo.
  4. **Ordenar líneas** (6 líneas): Con el árbol de la teoría, ordena las líneas para mostrar el camino 8, 3 y 6.
  5. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo? (busca dos números en el árbol)

#### Lógica y estructuras de datos · lección 15: Grafos (introducción)

- Identificador y archivo: `logica-15` · `assets/content/logica/leccion-15.json`
- Qué enseña: Grafos: nodos y conexiones, representarlos con un diccionario de listas de vecinos, y recorrido en anchura con una cola.
- Retoma de antes: Diccionarios (lección 11), colas (lección 12) y funciones.
- Teoría: 238 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Con cuántos nodos está conectada Ana? (la longitud de su lista de vecinos)
  3. **Completar** (2 huecos, 4 fichas): Completa el algoritmo que dice si Ana y Rosa están conectadas directamente.
  4. **Ordenar líneas** (4 líneas): Ordena las líneas para mostrar los vecinos de A (B y C), uno por línea.
  5. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo? (D no está conectado con los demás)

#### Lógica y estructuras de datos · lección 16: Búsqueda lineal y binaria

- Identificador y archivo: `logica-16` · `assets/content/logica/leccion-16.json`
- Qué enseña: Búsqueda lineal y binaria; la binaria exige una lista ordenada y descarta la mitad en cada paso.
- Retoma de antes: Listas (lección 9), ciclos, funciones y `DIV` (lección 4).
- Teoría: 266 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo? (la posición del 9)
  2. **Opción múltiple** (3 opciones): ¿Qué necesita la lista para poder usar búsqueda binaria?
  3. **Completar** (2 huecos, 4 fichas): Completa la búsqueda binaria: decide qué mitad descartar.
  4. **Ordenar líneas** (8 líneas): Ordena las líneas de la función que busca x en una lista: devuelve su posición, o -1 si no está.
  5. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo? (la lista ya está ordenada)

#### Lógica y estructuras de datos · lección 17: Ordenamiento

- Identificador y archivo: `logica-17` · `assets/content/logica/leccion-17.json`
- Qué enseña: Ordenamiento: intercambio con variable auxiliar, burbuja, selección e inserción; idea del ordenamiento rápido.
- Retoma de antes: Listas (lección 9), ciclos anidados (lección 6), funciones y el valor de una variable (lección 3).
- Teoría: 302 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿En qué posición está el menor dato? (así empieza el ordenamiento por selección)
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Esta es una sola pasada del método burbuja. ¿Cómo queda la lista?
  3. **Completar** (3 huecos, 6 fichas): Completa la burbuja para ordenar de menor a mayor.
  4. **Ordenar líneas** (5 líneas): Ordena las líneas para intercambiar los dos primeros datos y mostrar la lista.
  5. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo? (ordenamiento por inserción)

#### Lógica y estructuras de datos · lección 18: Recursión

- Identificador y archivo: `logica-18` · `assets/content/logica/leccion-18.json`
- Qué enseña: Recursión: caso base y caso recursivo, factorial, suma, recorrido de un árbol en orden y ordenamiento rápido.
- Retoma de antes: Funciones (lección 8), árboles (lección 14) y ordenamiento (lección 17).
- Teoría: 330 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué le falta a esta función para que termine?
  3. **Completar** (2 huecos, 5 fichas): Completa la función recursiva que suma los números de 1 a n.
  4. **Ordenar líneas** (6 líneas): Ordena las líneas de la función recursiva que cuenta hacia atrás (cuenta(3) muestra 3, 2 y 1).
  5. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo? (recorre el árbol de la lección 14)

#### Lógica y estructuras de datos · lección 19: Complejidad: notación Big O

- Identificador y archivo: `logica-19` · `assets/content/logica/leccion-19.json`
- Qué enseña: Complejidad y notación Big O: contar pasos, O(1), O(log n), O(n), O(n log n) y O(n²), comparadas con los algoritmos del curso.
- Retoma de antes: Búsqueda y ordenamiento (lecciones 16 y 17), ciclos anidados y acumuladores.
- Teoría: 220 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo? (cuenta los pasos de dos ciclos, uno dentro del otro)
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Este algoritmo recorre una lista con un solo ciclo. ¿Qué complejidad tiene?
  3. **Completar** (2 huecos, 4 fichas): Completa el algoritmo que cuenta cuántas veces se puede partir 16 por la mitad hasta llegar a 1.
  4. **Ordenar líneas** (5 líneas): Ordena las líneas para mostrar cómo se reduce n a la mitad en cada vuelta: 8, 4, 2 y 1.
  5. **Opción múltiple** (3 opciones): Tienes una lista ORDENADA de 1.000.000 de datos. ¿Cuál método de búsqueda es más rápido?

#### Lógica y estructuras de datos · lección 20: Mini-proyecto: adivina el número

- Identificador y archivo: `logica-20` · `assets/content/logica/leccion-20.json`
- Qué enseña: Mini-proyecto: juego de adivinar el número, con variable lógica, `Leer`, ciclo, condicionales anidados, función `pista` y límite de intentos.
- Retoma de antes: Todo el bloque A y la búsqueda binaria (lección 16).
- Teoría: 239 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Si la persona escribe 50, 30 y 42, ¿qué muestra el programa?
  2. **Opción múltiple** (3 opciones): ¿Por qué `adivinado` empieza en Falso?
  3. **Completar** (2 huecos, 4 fichas): Completa la función que da la pista.
  4. **Ordenar líneas** (6 líneas): Ordena las líneas: el juego da 3 intentos y avisa cuando se acaban.
  5. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Esta versión solo da 3 intentos. Si la persona escribe 10, 20, 30 y 42, ¿qué muestra?

#### Lógica y estructuras de datos · lección 21: Mini-proyecto: agenda de contactos

- Identificador y archivo: `logica-21` · `assets/content/logica/leccion-21.json`
- Qué enseña: Mini-proyecto: agenda de contactos con un diccionario, funciones para agregar, buscar, borrar y listar, y un menú con ciclo.
- Retoma de antes: Diccionarios (lección 11), funciones (lección 8), ciclos y condicionales.
- Teoría: 224 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este algoritmo? (borra dos veces el mismo contacto)
  3. **Completar** (2 huecos, 4 fichas): Completa la función que muestra todos los contactos.
  4. **Ordenar líneas** (4 líneas): Ordena las líneas: lee un nombre y un teléfono, crea la agenda con ese contacto y muéstrala.
  5. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Si la persona escribe nuevo, Ana, 555-1111, ver, Ana, ver, Luis y salir, ¿qué muestra el programa?

### Git, GitHub y consola

#### Git, GitHub y consola · lección 1: Qué es una consola y cómo abrir Git Bash

- Identificador y archivo: `git-github-01` · `assets/content/git-github/leccion-01.json`
- Qué enseña: Qué es una consola, cómo abrir Git Bash, el prompt `$`, las partes de un comando (nombre, opción, argumento), `echo` y `clear`.
- Retoma de antes: Es la primera lección.
- Teoría: 207 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Qué es Git Bash?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Escribes este comando y pulsas Enter. ¿Qué muestra la consola?
  3. **Completar** (3 huecos, 4 fichas): Completa las partes del comando.
  4. **Ordenar líneas** (4 líneas): Ordena los pasos para usar un comando.
  5. **Escribir código** (3 soluciones aceptadas, 1 ejemplos): Escribe el comando que muestra en la consola el texto: Hola Git

#### Git, GitHub y consola · lección 2: Moverse: pwd, ls y cd

- Identificador y archivo: `git-github-02` · `assets/content/git-github/leccion-02.json`
- Qué enseña: `pwd`, `ls`, `ls -a`, `cd`, `cd ..`, `cd` solo para ir a `~`; mayúsculas y minúsculas; el error `No such file or directory`. Presenta la estructura de carpetas del curso.
- Retoma de antes: Escribir comandos y leer su resultado (lección 1).
- Teoría: 181 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Estás en ~. ¿Qué muestra el último comando?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Estás en ~. ¿Qué muestra este comando?
  3. **Completar** (1 huecos, 4 fichas): Estás en ~/proyectos/web. Con un solo comando vuelve a tu carpeta personal y comprueba dónde estás.
  4. **Ordenar líneas** (3 líneas): Estás en ~. Ordena los comandos para ver los archivos de la carpeta web.
  5. **Escribir código** (4 soluciones aceptadas, 0 ejemplos): Estás en ~. Escribe un solo comando que te lleve a la carpeta web, que está dentro de proyectos.

#### Git, GitHub y consola · lección 3: Rutas absolutas y relativas

- Identificador y archivo: `git-github-03` · `assets/content/git-github/leccion-03.json`
- Qué enseña: Rutas absolutas (`/c/Users/ana/...`) y relativas; los símbolos `.`, `..` y `~`; cuándo usar cada clase.
- Retoma de antes: `pwd`, `ls` y `cd` (lección 2).
- Teoría: 146 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Estás en ~. ¿Qué muestra el último comando?
  2. **Opción múltiple** (3 opciones): ¿Cuál de estas es una ruta absoluta?
  3. **Completar** (2 huecos, 4 fichas): Estás en ~/proyectos/web. Ve a Documentos con una ruta relativa y comprueba dónde quedaste.
  4. **Ordenar líneas** (3 líneas): Estás en ~. Ordena los comandos: entra a web, pasa a Documentos con una ruta relativa y muestra dónde quedaste.
  5. **Escribir código** (3 soluciones aceptadas, 0 ejemplos): Estás en ~/proyectos/web. Escribe un comando que te lleve a Documentos usando la ruta absoluta /c/Users/ana/Documentos

#### Git, GitHub y consola · lección 4: Crear y organizar: mkdir, touch, cp y mv

- Identificador y archivo: `git-github-04` · `assets/content/git-github/leccion-04.json`
- Qué enseña: `mkdir` (y `-p`), `touch`, `cp` (y `-r`), `mv` para mover y renombrar; `cp` deja el original y `mv` no; los reemplazos son silenciosos.
- Retoma de antes: Moverse y usar rutas relativas (lecciones 2 y 3).
- Teoría: 162 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Estás en ~. ¿Qué muestra este comando?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Estás en ~. ¿Qué muestra este comando?
  3. **Completar** (2 huecos, 4 fichas): Estás en ~. En proyectos, haz una copia de notas.txt llamada copia.txt y crea la carpeta archivo.
  4. **Ordenar líneas** (5 líneas): Estás en ~. Ordena: entra a proyectos, crea la carpeta juegos, entra en ella, crea el archivo mapa.txt y lista su contenido.
  5. **Escribir código** (4 soluciones aceptadas, 0 ejemplos): Estás en ~. Escribe dos comandos: crea la carpeta respaldo y copia dentro el archivo notas.txt, que está en proyectos.

#### Git, GitHub y consola · lección 5: Borrar con cuidado: rm

- Identificador y archivo: `git-github-05` · `assets/content/git-github/leccion-05.json`
- Qué enseña: `rm`, `rm -i`, `rmdir`, `rm -r`, el comodín `*`; no hay papelera; hábito seguro (`pwd`, `ls`, borrar, `ls`); peligro de `rm -rf`.
- Retoma de antes: Crear y mover archivos (lección 4) para tener algo que borrar; rutas y `ls` (lecciones 2 y 3).
- Teoría: 143 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Estás en ~. ¿Qué muestra este comando?
  2. **Opción múltiple** (3 opciones): Estás en ~/proyectos. ¿Qué hace rm -r web?
  3. **Completar** (2 huecos, 4 fichas): Estás en ~. Borra todos los archivos .txt de proyectos con un comodín y comprueba el resultado.
  4. **Ordenar líneas** (5 líneas): Estás en ~. Ordena el hábito seguro: entra a proyectos, mira dónde estás, mira qué hay, borra notas.txt y vuelve a mirar qué hay.
  5. **Escribir código** (7 soluciones aceptadas, 0 ejemplos): Estás en ~/proyectos. Escribe el comando que borra la carpeta web con todo su contenido.

#### Git, GitHub y consola · lección 6: Ver y escribir archivos: cat, less, echo y >

- Identificador y archivo: `git-github-06` · `assets/content/git-github/leccion-06.json`
- Qué enseña: `cat`, `less`, `echo` con redirección `>` (crea o reemplaza) y `>>` (agrega al final); `>` sobrescribe sin avisar.
- Retoma de antes: `echo`, `touch` y las rutas relativas (lecciones 1 a 4).
- Teoría: 154 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Estás en ~. ¿Qué muestra la consola al final?
  2. **Opción múltiple** (3 opciones): ¿Qué diferencia hay entre > y >> al escribir en un archivo?
  3. **Completar** (2 huecos, 4 fichas): Estás en ~. Guarda "hola" y luego agrega "adiós" sin borrar lo anterior.
  4. **Ordenar líneas** (4 líneas): Estás en ~/proyectos. Ordena los pasos: mira qué hay en la carpeta, escribe "hola" en saludo.txt, agrega "adiós" y muestra el archivo.
  5. **Escribir código** (3 soluciones aceptadas, 0 ejemplos): Estás en ~/proyectos. notas.txt ya tiene una línea. Escribe el comando que agrega al final la línea: terminar tarea (sin borrar lo que ya había).

#### Git, GitHub y consola · lección 7: Tuberías y búsqueda básica: | y grep

- Identificador y archivo: `git-github-07` · `assets/content/git-github/leccion-07.json`
- Qué enseña: Tubería `|`, `grep` (con `-i`, `-n`, `-c`, `-r`) y `wc -l`; combinar comandos.
- Retoma de antes: `cat`, `echo` y la redirección (lección 6).
- Teoría: 166 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): tareas.txt tiene 4 líneas: comprar pan, llamar a Luis, comprar leche y estudiar Git. ¿Qué muestra este comando?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Con ese mismo archivo, ¿qué muestra este comando?
  3. **Completar** (2 huecos, 4 fichas): Cuenta cuántas líneas de tareas.txt contienen "comprar".
  4. **Ordenar líneas** (4 líneas): Estás en ~/proyectos. Ordena los pasos: escribe uno en nums.txt, agrega dos, cuenta cuántas líneas tiene el archivo y comprueba con ls que existe (filtrando por nums).
  5. **Escribir código** (9 soluciones aceptadas, 1 ejemplos): Estás en ~/proyectos, donde está tareas.txt (4 líneas, 2 con "comprar"). Escribe el comando que muestra cuántas líneas de tareas.txt contienen la palabra comprar.

#### Git, GitHub y consola · lección 8: Atajos y trucos de la consola

- Identificador y archivo: `git-github-08` · `assets/content/git-github/leccion-08.json`
- Qué enseña: Tabulador, flechas, `history`, Ctrl+R, Ctrl+C, `clear`/Ctrl+L, pegar en Git Bash y `--help` con `head`.
- Retoma de antes: Tuberías y `grep` (lección 7), `ls` (lección 2).
- Teoría: 212 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): Escribes `cd proy` y pulsas Tab. ¿Qué pasa?
  2. **Opción múltiple** (3 opciones): Un comando se quedó ejecutando sin terminar. ¿Qué atajo lo cancela?
  3. **Completar** (3 huecos, 4 fichas): Une cada atajo con lo que hace.
  4. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este comando?
  5. **Escribir código** (6 soluciones aceptadas, 1 ejemplos): Estás en ~/proyectos. Escribe el comando que muestra solo los nombres de esta carpeta que contienen la letra w (usa una tubería).

#### Git, GitHub y consola · lección 9: Qué es el control de versiones

- Identificador y archivo: `git-github-09` · `assets/content/git-github/leccion-09.json`
- Qué enseña: Qué es el control de versiones y por qué existe; repositorio, commit, historial, rama y remoto; Git no es GitHub; el ciclo de trabajo.
- Retoma de antes: Es el inicio del bloque de Git; solo usa `git --version` en la consola.
- Teoría: 250 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Qué problema resuelve el control de versiones?
  2. **Opción múltiple** (3 opciones): ¿Qué es un commit?
  3. **Completar** (3 huecos, 5 fichas): Completa las definiciones.
  4. **Ordenar líneas** (4 líneas): Ordena el ciclo de trabajo con Git.
  5. **Escribir código** (2 soluciones aceptadas, 0 ejemplos): Escribe el comando que muestra qué versión de Git tienes instalada.

#### Git, GitHub y consola · lección 10: Instalar y configurar Git

- Identificador y archivo: `git-github-10` · `assets/content/git-github/leccion-10.json`
- Qué enseña: Instalar Git, `git --version` y configurar `user.name`, `user.email` e `init.defaultBranch` con `git config --global`.
- Retoma de antes: Qué es un commit y quién lo firma (lección 9).
- Teoría: 223 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Para qué se configuran user.name y user.email?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra la consola al final?
  3. **Completar** (3 huecos, 5 fichas): Configura tu nombre y tu correo y muestra todo lo configurado.
  4. **Ordenar líneas** (3 líneas): Ordena los comandos: configura el nombre, configura el correo y muestra la configuración.
  5. **Escribir código** (2 soluciones aceptadas, 0 ejemplos): Escribe el comando que configura tu correo como ana@correo.com para todos tus repositorios.

#### Git, GitHub y consola · lección 11: Tu primer repositorio: git init y git status

- Identificador y archivo: `git-github-11` · `assets/content/git-github/leccion-11.json`
- Qué enseña: `git init` (carpeta oculta `.git`), `git status` y `git status -s` (`??`).
- Retoma de antes: Configuración (lección 10) y `ls -a` (lección 2).
- Teoría: 224 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Qué crea el comando git init?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Estás en ~. ¿Qué muestra la consola?
  3. **Completar** (2 huecos, 4 fichas): Estás en ~. Crea el repositorio (sin mensajes) y muestra el estado corto.
  4. **Ordenar líneas** (3 líneas): Estás en ~. Ordena los pasos: entra a la carpeta web, crea el repositorio sin mensajes y mira el estado corto.
  5. **Escribir código** (2 soluciones aceptadas, 0 ejemplos): Estás en ~/proyectos/web, que todavía no es un repositorio. Escribe el comando que la convierte en repositorio de Git.

#### Git, GitHub y consola · lección 12: Guardar cambios: git add y git commit

- Identificador y archivo: `git-github-12` · `assets/content/git-github/leccion-12.json`
- Qué enseña: Área de preparación; `git add` (archivo o `.`), `git commit -m`, buenos mensajes y `git commit -am`.
- Retoma de antes: `git init` y `git status -s` (lección 11); tuberías con `wc -l` (lección 7).
- Teoría: 280 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Qué hace git add?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Estás en ~. ¿Qué muestra este código al final?
  3. **Completar** (2 huecos, 4 fichas): Estás en ~. Crea el repositorio, prepara todo, guarda el primer commit y cuenta los commits del historial.
  4. **Ordenar líneas** (4 líneas): Estás en ~/proyectos/web. Ordena los pasos: crea el repositorio, prepara todo, guarda el commit y cuenta los commits del historial.
  5. **Escribir código** (6 soluciones aceptadas, 0 ejemplos): Estás en ~/proyectos/web, un repositorio recién creado con dos archivos sin seguimiento. Escribe los dos comandos que guardan todo en un commit con el mensaje: Primer commit

#### Git, GitHub y consola · lección 13: Ver el historial y los cambios: git log y git diff

- Identificador y archivo: `git-github-13` · `assets/content/git-github/leccion-13.json`
- Qué enseña: `git log` y `git log --oneline`; `git diff`, `--staged` y `--stat`; cómo leer líneas con `+` y `-`.
- Retoma de antes: Commits y `git status` (lecciones 11 y 12); `wc -l` (lección 7).
- Teoría: 287 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Qué muestra git log --oneline?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Estás en ~/proyectos/web, un repositorio con dos commits. ¿Qué muestra este comando?
  3. **Opción múltiple** (3 opciones): En un git diff aparece una línea que empieza con - y otra con +. ¿Qué significan?
  4. **Completar** (2 huecos, 4 fichas): Estás en ~/proyectos/web (dos commits y estilos.css modificado). Cuenta los commits y resume los cambios sin preparar.
  5. **Escribir código** (2 soluciones aceptadas, 0 ejemplos): Estás en ~/proyectos/web. Acabas de preparar un cambio con git add. Escribe el comando que muestra solo los cambios ya preparados (los que irán en el próximo commit).

#### Git, GitHub y consola · lección 14: Ignorar archivos: .gitignore

- Identificador y archivo: `git-github-14` · `assets/content/git-github/leccion-14.json`
- Qué enseña: `.gitignore`: qué no guardar, patrones (`*.log`, `carpeta/`, `#`, `!`) y por qué crearlo antes del primer commit.
- Retoma de antes: `echo` con `>`/`>>` (lección 6), `git add` y `git commit` (lección 12).
- Teoría: 225 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Cuál de estos archivos NO deberías guardar en un repositorio que vas a subir a internet?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Estás en ~/proyectos/web (con un commit y los archivos sueltos debug.log y secretos.env). ¿Qué muestra este código?
  3. **Completar** (1 huecos, 4 fichas): Ignora todos los archivos .env y comprueba el estado.
  4. **Ordenar líneas** (4 líneas): Estás en ~/proyectos/web. Ordena los pasos: crea el .gitignore, prepáralo, guarda el commit y cuenta los commits.
  5. **Escribir código** (2 soluciones aceptadas, 0 ejemplos): Estás en ~/proyectos/web. Hay un archivo secretos.env que no debe subirse nunca, ni este ni otros .env. Escribe el comando que crea .gitignore ignorando todos los archivos que terminan en .env

#### Git, GitHub y consola · lección 15: Deshacer cambios: restore, reset y revert

- Identificador y archivo: `git-github-15` · `assets/content/git-github/leccion-15.json`
- Qué enseña: `git restore` (descartar y `--staged`), `git reset --soft/--hard HEAD~1` y `git revert --no-edit`; cuál es seguro al compartir.
- Retoma de antes: `git status`, `git diff` y los commits (lecciones 11 a 13).
- Teoría: 316 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): El último commit ya se compartió con tu equipo y tiene un error. ¿Qué comando es el más seguro para deshacerlo?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Estás en ~/proyectos/web: dos commits y estilos.css modificado sin preparar. ¿Qué muestra este código?
  3. **Ordenar líneas** (3 líneas): Estás en ~/proyectos/web con estilos.css modificado y preparado. Ordena los pasos: sácalo del área de preparación, descarta el cambio y comprueba el estado.
  4. **Completar** (2 huecos, 4 fichas): Estás en ~/proyectos/web con dos commits. Deshace el último commit dejando sus cambios preparados.
  5. **Escribir código** (2 soluciones aceptadas, 0 ejemplos): Estás en ~/proyectos/web con dos commits. Escribe el comando que crea un commit nuevo que deshace el último, aceptando el mensaje automático (sin abrir el editor).

#### Git, GitHub y consola · lección 16: Ramas: branch y switch

- Identificador y archivo: `git-github-16` · `assets/content/git-github/leccion-16.json`
- Qué enseña: Ramas: `git branch`, `git switch` y `-c`, `branch -d`, `--show-current`; cada rama tiene sus archivos.
- Retoma de antes: Commits y el historial (lecciones 12 y 13).
- Teoría: 253 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): En la lista que muestra git branch, ¿qué significa el asterisco?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Estás en ~/proyectos/web. ¿Cuál es el resultado de este código?
  3. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Estás en ~/proyectos/web. Creas la rama luz, agregas luz.txt con un commit y vuelves a main. ¿Qué archivos muestra ls al final?
  4. **Completar** (2 huecos, 4 fichas): Estás en ~/proyectos/web. Crea la rama login, cambia a ella y muestra en qué rama estás.
  5. **Escribir código** (3 soluciones aceptadas, 0 ejemplos): Estás en ~/proyectos/web. Escribe el comando que crea la rama login y cambia a ella.

#### Git, GitHub y consola · lección 17: Unir ramas: git merge

- Identificador y archivo: `git-github-17` · `assets/content/git-github/leccion-17.json`
- Qué enseña: `git merge`: estar en la rama que recibe, fast-forward, commit de merge y `--graph`.
- Retoma de antes: Ramas (lección 16).
- Teoría: 297 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): Quieres traer los cambios de la rama luz a main. ¿En qué rama debes estar antes de escribir git merge luz?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Estás en la rama luz (que tiene luz.txt). ¿Qué muestra ls al final de este código?
  3. **Completar** (2 huecos, 4 fichas): Estás en la rama luz. Pasa a main y trae los cambios de luz.
  4. **Ordenar líneas** (4 líneas): Estás en la rama luz. Ordena los pasos: cambia a main, cuenta cuántos archivos tiene, trae los cambios de luz (sin mensajes) y muestra los archivos.
  5. **Escribir código** (2 soluciones aceptadas, 0 ejemplos): Estás en la rama luz, con un commit que main no tiene. Escribe los dos comandos que cambian a main y traen los cambios de luz.

#### Git, GitHub y consola · lección 18: Resolver conflictos de merge

- Identificador y archivo: `git-github-18` · `assets/content/git-github/leccion-18.json`
- Qué enseña: Conflictos: marcas `<<<<<<<`, `=======`, `>>>>>>>`, estado `UU`, resolver con `git add` y `git commit`, y `git merge --abort`.
- Retoma de antes: `merge` y ramas (lecciones 16 y 17), `git add`/`commit` (lección 12).
- Teoría: 272 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): En un archivo en conflicto ves estas marcas. ¿Qué significan?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Estás en ~/proyectos/web, en medio de un merge con conflicto. ¿Qué muestra este comando?
  3. **Completar** (2 huecos, 4 fichas): Ya dejaste index.html como querías. Márcalo como resuelto, termina el merge y cuenta los commits.
  4. **Ordenar líneas** (4 líneas): Estás en medio de un merge con conflicto. Ordena los pasos: deja el archivo como quieres, márcalo como resuelto, termina el merge (sin mensajes) y muestra cómo quedó index.html en el último commit.
  5. **Escribir código** (4 soluciones aceptadas, 0 ejemplos): Estás en medio de un merge con conflicto y ya dejaste index.html como querías (sin marcas). Escribe el comando que marca index.html como resuelto.

#### Git, GitHub y consola · lección 19: Guardar trabajo a medias: git stash

- Identificador y archivo: `git-github-19` · `assets/content/git-github/leccion-19.json`
- Qué enseña: `git stash push -m`, `list`, `pop`, `apply`, `drop` y `-u`; guardar trabajo a medias antes de cambiar de rama.
- Retoma de antes: Ramas (lección 16) y `git status` (lección 11).
- Teoría: 233 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Para qué sirve git stash?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Estás en ~/proyectos/web con index.html modificado. ¿Qué muestra al final este código?
  3. **Completar** (2 huecos, 4 fichas): Estás en ~/proyectos/web con index.html modificado. Guarda el cambio en el stash, recupéralo y muestra el estado.
  4. **Ordenar líneas** (4 líneas): Estás en ~/proyectos/web con index.html modificado. Ordena los pasos: guarda el cambio en el stash, cuenta cuántas entradas tiene el stash, recupera el cambio y vuelve a contar.
  5. **Escribir código** (3 soluciones aceptadas, 0 ejemplos): Estás en ~/proyectos/web con cambios sin guardar en index.html. Escribe el comando que los guarda en el stash con el mensaje: cambio a medias

#### Git, GitHub y consola · lección 20: Etiquetas y versiones: git tag

- Identificador y archivo: `git-github-20` · `assets/content/git-github/leccion-20.json`
- Qué enseña: Etiquetas simples y anotadas (`git tag`, `-a`, `-m`, `-n`, `-d`) y versiones `vMAYOR.MENOR.PARCHE`.
- Retoma de antes: Commits y el historial (lecciones 12 y 13).
- Teoría: 212 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Para qué sirve una etiqueta (tag)?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Estás en ~/proyectos/web. ¿Qué muestra este código?
  3. **Opción múltiple** (3 opciones): En la versión v2.1.3 corriges un error pequeño sin agregar nada nuevo. ¿Cuál será la nueva versión?
  4. **Completar** (2 huecos, 4 fichas): Estás en ~/proyectos/web. Crea una etiqueta anotada y muéstrala junto con su mensaje.
  5. **Escribir código** (3 soluciones aceptadas, 0 ejemplos): Estás en ~/proyectos/web. Escribe el comando que crea la etiqueta anotada v2.0 con el mensaje: Gran cambio

#### Git, GitHub y consola · lección 21: Qué es GitHub y cómo crear una cuenta

- Identificador y archivo: `git-github-21` · `assets/content/git-github/leccion-21.json`
- Qué enseña: Qué es GitHub y en qué se diferencia de Git; para qué sirve; crear la cuenta (usuario, correo, verificación en dos pasos) y usar el mismo correo en Git.
- Retoma de antes: `git config --global user.email` (lección 10) y qué es un repositorio (lección 9).
- Teoría: 293 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Cuál es la diferencia entre Git y GitHub?
  2. **Opción múltiple** (3 opciones): ¿Por qué conviene usar en Git el mismo correo de tu cuenta de GitHub?
  3. **Completar** (2 huecos, 4 fichas): Completa las frases.
  4. **Ordenar líneas** (4 líneas): Ordena los pasos para crear tu cuenta de GitHub.
  5. **Escribir código** (2 soluciones aceptadas, 0 ejemplos): Escribe el comando que configura en Git el correo ana@correo.com (el mismo de tu cuenta de GitHub) para todos tus repositorios.

#### Git, GitHub y consola · lección 22: Crear un repositorio en GitHub: público y privado

- Identificador y archivo: `git-github-22` · `assets/content/git-github/leccion-22.json`
- Qué enseña: Repositorio remoto: crear uno público o privado (nombre, descripción, README, `.gitignore`, licencia); `git remote add origin`, `git remote -v`, `git branch -M main`, `git push -u origin main`.
- Retoma de antes: `init`, `add`, `commit` (lecciones 11 y 12) y `git status` (lección 11).
- Teoría: 342 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Qué diferencia hay entre un repositorio público y uno privado?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Estás en ~/proyectos/web (repositorio con un commit). ¿Qué muestra este código?
  3. **Completar** (2 huecos, 4 fichas): Conecta tu repositorio con GitHub y sube main dejando el seguimiento configurado.
  4. **Ordenar líneas** (3 líneas): Estás en ~/proyectos/web. Ordena los pasos: conecta origin, sube main con seguimiento y comprueba con el estado corto que quedó enlazada.
  5. **Escribir código** (2 soluciones aceptadas, 0 ejemplos): Estás en ~/proyectos/web (repositorio con un commit). Acabas de crear en GitHub el repositorio vacío ana/web. Escribe los dos comandos que lo conectan como origin y suben main dejando el seguimiento configurado.

#### Git, GitHub y consola · lección 23: clone, remote, push, pull y fetch

- Identificador y archivo: `git-github-23` · `assets/content/git-github/leccion-23.json`
- Qué enseña: `git clone`, `git push`, `git fetch` y `git pull`; `origin/main`; `[ahead]` y `[behind]` en `git status -sb`.
- Retoma de antes: Remotos y `push -u` (lección 22), `git log` (lección 13).
- Teoría: 344 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Cuál es la diferencia entre git fetch y git pull?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Estás en ~/proyectos/tienda y alguien subió un commit a GitHub. ¿Qué muestra al final este código?
  3. **Completar** (2 huecos, 4 fichas): Estás en ~/proyectos. Descarga el repositorio ana/tienda de GitHub, entra en él y lista sus remotos.
  4. **Ordenar líneas** (4 líneas): Estás en ~/proyectos/tienda con index.html modificado. Ordena los pasos: prepara todo, guarda el commit, súbelo a GitHub y comprueba el estado.
  5. **Escribir código** (2 soluciones aceptadas, 0 ejemplos): Estás en ~/proyectos/tienda y alguien subió un cambio a GitHub. Escribe el comando que descarga ese cambio y lo une con tu rama main en un solo paso.

#### Git, GitHub y consola · lección 24: Autenticación: HTTPS con token y llaves SSH

- Identificador y archivo: `git-github-24` · `assets/content/git-github/leccion-24.json`
- Qué enseña: Autenticación: HTTPS con administrador de credenciales y token de acceso personal (fine-grained), y llaves SSH (`ssh-keygen`, llave pública y privada, `ssh -T`); `git remote set-url`.
- Retoma de antes: `git remote` (lección 22) y no compartir secretos.
- Teoría: 457 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): De las dos llaves SSH que creaste, ¿cuál se pega en GitHub?
  2. **Opción múltiple** (3 opciones): La consola te pide una contraseña al hacer push por HTTPS. ¿Qué debes escribir?
  3. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Ya creaste tu par de llaves. ¿Qué muestra este comando desde ~?
  4. **Completar** (1 huecos, 4 fichas): Estás en ~/proyectos/tienda, clonado por HTTPS. Cambia la dirección de origin a la versión SSH y compruébalo.
  5. **Escribir código** (1 soluciones aceptadas, 0 ejemplos): Estás en ~/proyectos/tienda, clonado por HTTPS. Escribe el comando que cambia la dirección de origin a la versión SSH: git@github.com:ana/tienda.git

#### Git, GitHub y consola · lección 25: README y Markdown

- Identificador y archivo: `git-github-25` · `assets/content/git-github/leccion-25.json`
- Qué enseña: README.md y Markdown (títulos, negrita, cursiva, listas, enlaces, imágenes, código, citas); crear un README con `echo`.
- Retoma de antes: `echo` con `>` y `>>` y `cat` (lección 6); subir cambios (lección 23).
- Teoría: 276 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Este texto está en un README.md. ¿Cómo se ve en GitHub?
  2. **Opción múltiple** (3 opciones): ¿Cuál de estas líneas crea un enlace en Markdown?
  3. **Completar** (2 huecos, 4 fichas): Completa el Markdown: un título principal y un elemento de lista.
  4. **Ordenar líneas** (3 líneas): Estás en ~/proyectos/web. Ordena los pasos: crea README.md con un título, agrega una línea de texto y muestra el archivo.
  5. **Escribir código** (1 soluciones aceptadas, 0 ejemplos): Estás en ~/proyectos/web. Escribe el comando que crea README.md con el título: # Mi tienda (un solo # delante).

#### Git, GitHub y consola · lección 26: Issues: tareas, errores e ideas

- Identificador y archivo: `git-github-26` · `assets/content/git-github/leccion-26.json`
- Qué enseña: Issues: título, descripción, etiquetas, asignación y milestones; cerrar issues con `closes #N` en un commit o Pull Request; `git log --grep`.
- Retoma de antes: `git commit -am` (lección 12), `grep` y tuberías (lección 7).
- Teoría: 303 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Para qué sirven los issues de GitHub?
  2. **Opción múltiple** (3 opciones): Escribes "closes #3" en un Pull Request que se une a la rama principal. ¿Qué pasa?
  3. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Estás en ~/proyectos/web. ¿Cuántas líneas muestra este comando?
  4. **Completar** (1 huecos, 4 fichas): Estás en ~/proyectos/web con index.html modificado. Guarda un commit que cierre el issue 3 y muestra el último mensaje.
  5. **Escribir código** (3 soluciones aceptadas, 0 ejemplos): Estás en ~/proyectos/web con index.html modificado. Escribe el comando que guarda un commit (preparando el archivo modificado con -a) con el mensaje: Arregla el título, fixes #5

#### Git, GitHub y consola · lección 27: Ramas y Pull Requests

- Identificador y archivo: `git-github-27` · `assets/content/git-github/leccion-27.json`
- Qué enseña: Pull Requests: rama, `git push -u origin rama`, Compare & pull request, revisión, formas de unir (merge commit, squash, rebase), borrar la rama y actualizar `main` con `git pull` y `git branch -d`.
- Retoma de antes: Ramas y `merge` (lecciones 16 y 17), `push`/`pull` (lección 23) e issues (lección 26).
- Teoría: 473 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Qué es un Pull Request?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Estás en ~/proyectos/tienda, en la rama cambia-color (con un commit sin subir). ¿Qué muestra la última línea de este código?
  3. **Completar** (2 huecos, 4 fichas): Estás en ~/proyectos/tienda, en la rama cambia-color. Sube la rama a GitHub dejando el seguimiento configurado.
  4. **Ordenar líneas** (4 líneas): El Pull Request ya se unió en GitHub. Ordena los pasos en tu computador: vuelve a main, trae lo nuevo, borra la rama local y mira las ramas.
  5. **Escribir código** (3 soluciones aceptadas, 0 ejemplos): Estás en ~/proyectos/tienda, en la rama cambia-color, con un commit sin subir. Escribe el comando que sube la rama a GitHub y deja configurado el seguimiento.

#### Git, GitHub y consola · lección 28: Forks: colaborar en proyectos ajenos

- Identificador y archivo: `git-github-28` · `assets/content/git-github/leccion-28.json`
- Qué enseña: Forks: copiar un repositorio ajeno, clonar tu fork, remoto `upstream`, `git fetch upstream` y `git merge upstream/main`, y abrir un Pull Request desde tu fork.
- Retoma de antes: Remotos, `clone`, `push` y `pull` (lecciones 22 y 23) y Pull Requests (lección 27).
- Teoría: 335 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Por qué haces un fork en lugar de clonar directamente el repositorio de otra persona y subir tus cambios?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Estás en ~/proyectos/recetas, clon de tu fork con upstream configurado. ¿Qué muestra este comando?
  3. **Completar** (2 huecos, 4 fichas): Estás en ~/proyectos/recetas. Agrega el repositorio original como upstream y descarga sus novedades.
  4. **Ordenar líneas** (4 líneas): Luis subió novedades al original. Ordena los pasos para actualizar tu fork: descarga lo nuevo de upstream, únelo a main, súbelo a tu fork y cuenta cuántos commits tiene ya tu fork en GitHub (origin/main).
  5. **Escribir código** (1 soluciones aceptadas, 0 ejemplos): Estás en ~/proyectos/recetas (clon de tu fork ana/recetas). Escribe el comando que agrega el repositorio original https://github.com/luis/recetas.git como remoto llamado upstream.

#### Git, GitHub y consola · lección 29: Licencias: qué pueden hacer otros con tu código

- Identificador y archivo: `git-github-29` · `assets/content/git-github/leccion-29.json`
- Qué enseña: Licencias: sin licencia no hay permiso de reutilización; MIT, Apache 2.0, GPL v3, dominio público y Creative Commons; archivo `LICENSE` y choosealicense.com.
- Retoma de antes: Repositorios públicos y privados (lección 22) y `head` (lección 8).
- Teoría: 331 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): Tu repositorio es público y no tiene licencia. ¿Qué pasa con tu código?
  2. **Opción múltiple** (3 opciones): ¿Qué licencia exige que los programas que usen tu código se publiquen también con la misma licencia?
  3. **Opción múltiple** (3 opciones): Quieres una licencia corta y permisiva para un proyecto de aprendizaje. ¿Cuál es una opción habitual?
  4. **Completar** (2 huecos, 4 fichas): Completa las frases.
  5. **Escribir código** (5 soluciones aceptadas, 1 ejemplos): Estás en ~/proyectos/web, donde existe un archivo LICENSE. Escribe el comando que muestra solo su primera línea.

#### Git, GitHub y consola · lección 30: Seguridad: no subir contraseñas ni llaves

- Identificador y archivo: `git-github-30` · `assets/content/git-github/leccion-30.json`
- Qué enseña: Seguridad: qué no subir (contraseñas, tokens, llaves privadas, `.env`), cómo evitarlo, qué hacer si se filtra un secreto (revocarlo primero) y `git rm --cached`; el historial conserva lo borrado.
- Retoma de antes: `.gitignore` (lección 14), llaves SSH y tokens (lección 24) y `git show`.
- Teoría: 380 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Cuál de estas cosas NO debes subir nunca a un repositorio?
  2. **Opción múltiple** (3 opciones): Subiste por error la clave de una API a un repositorio público. ¿Qué haces primero?
  3. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Estás en ~/proyectos/web, donde .env ya está en un commit. ¿Qué pasa con el archivo .env de tu carpeta?
  4. **Completar** (1 huecos, 4 fichas): Estás en ~/proyectos/web, donde .env ya está en un commit. Haz que Git deje de seguirlo (sin borrarlo de tu carpeta) y mira el estado corto: verás que .env aparece como borrado del seguimiento (D) y, a la vez, como archivo sin seguimiento (??), porque sigue en tu carpeta.
  5. **Escribir código** (1 soluciones aceptadas, 0 ejemplos): Estás en ~/proyectos/web y .env ya está en un commit. Escribe el comando que le dice a Git que deje de seguir .env sin borrar el archivo de tu carpeta.

#### Git, GitHub y consola · lección 31: GitHub Actions: introducción

- Identificador y archivo: `git-github-31` · `assets/content/git-github/leccion-31.json`
- Qué enseña: GitHub Actions: workflows en `.github/workflows/`, YAML con `on`, `jobs`, `runs-on`, `steps`, `uses` y `run`; pestaña Actions, minutos gratuitos y secretos.
- Retoma de antes: Push y Pull Requests (lecciones 23 y 27), secretos (lección 30) y `mkdir -p` (lección 4).
- Teoría: 342 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿En qué carpeta del repositorio se guardan los workflows de GitHub Actions?
  2. **Opción múltiple** (3 opciones): En un workflow aparece la línea `on: push`. ¿Qué significa?
  3. **Completar** (3 huecos, 4 fichas): Completa el workflow para que se ejecute al hacer push, en un Linux de GitHub, descargando primero el código del repositorio.
  4. **Ordenar líneas** (3 líneas): Estás en ~/proyectos/web. Ordena los pasos: crea la carpeta de workflows, escribe un archivo dentro y comprueba con ls que está.
  5. **Escribir código** (1 soluciones aceptadas, 0 ejemplos): Estás en ~/proyectos/web. Escribe el comando que crea la carpeta .github/workflows (y la carpeta .github, si no existe) en un solo paso.

#### Git, GitHub y consola · lección 32: GitHub Desktop: instalar e iniciar sesión

- Identificador y archivo: `git-github-32` · `assets/content/git-github/leccion-32.json`
- Qué enseña: GitHub Desktop: descargarlo e instalarlo, iniciar sesión por el navegador, Configure Git (nombre y correo) y las opciones (editor y consola).
- Retoma de antes: Configuración de Git (lección 10) y cuenta de GitHub (lección 21).
- Teoría: 315 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Necesitas tener Git instalado por separado para usar GitHub Desktop?
  2. **Opción múltiple** (3 opciones): Al elegir Sign in to GitHub.com, ¿dónde inicias sesión?
  3. **Completar** (2 huecos, 4 fichas): Completa la frase sobre la pantalla Configure Git.
  4. **Ordenar líneas** (4 líneas): Ordena los pasos para empezar con GitHub Desktop.
  5. **Escribir código** (1 soluciones aceptadas, 0 ejemplos): GitHub Desktop usa el mismo nombre de Git que la consola. Escribe el comando que muestra el nombre configurado en Git para todos tus repositorios.

#### Git, GitHub y consola · lección 33: GitHub Desktop: clonar y crear repositorios

- Identificador y archivo: `git-github-33` · `assets/content/git-github/leccion-33.json`
- Qué enseña: GitHub Desktop: File, Clone repository; File, New repository; Publish repository; Add local repository; equivalencias con `clone`, `init` y `push -u`.
- Retoma de antes: `clone` (lección 23) y crear repositorios en GitHub (lección 22).
- Teoría: 289 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Qué opción de GitHub Desktop descarga a tu computador un repositorio que está en GitHub?
  2. **Opción múltiple** (3 opciones): Tienes la carpeta ~/proyectos/web con archivos, pero sin Git. ¿Qué haces en GitHub Desktop?
  3. **Completar** (2 huecos, 4 fichas): Relaciona cada acción de Desktop con su comando de consola.
  4. **Ordenar líneas** (4 líneas): Ordena los pasos en GitHub Desktop para crear un proyecto nuevo y subirlo a GitHub.
  5. **Escribir código** (1 soluciones aceptadas, 0 ejemplos): Estás en ~/proyectos. Escribe el comando equivalente a File, Clone repository para el repositorio https://github.com/ana/tienda.git

#### Git, GitHub y consola · lección 34: GitHub Desktop: hacer commits desde la interfaz

- Identificador y archivo: `git-github-34` · `assets/content/git-github/leccion-34.json`
- Qué enseña: GitHub Desktop: pestaña Changes, casillas de archivos, Summary y Description, Commit to main, commit parcial por líneas y Discard Changes.
- Retoma de antes: `add`, `commit` y `git diff` (lecciones 12 y 13).
- Teoría: 345 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): En la pestaña Changes de GitHub Desktop, ¿qué campo es obligatorio para poder hacer el commit?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Hay dos archivos cambiados (index.html y estilos.css) y dejas marcado solo estilos.css. Esto es lo que harías en consola. ¿Qué muestra al final?
  3. **Opción múltiple** (3 opciones): Un archivo tiene tres cambios, pero solo quieres guardar uno en este commit. ¿Cómo lo haces en GitHub Desktop?
  4. **Completar** (2 huecos, 4 fichas): Completa cómo se relaciona Desktop con la consola.
  5. **Escribir código** (5 soluciones aceptadas, 0 ejemplos): Estás en ~/proyectos/web con dos archivos modificados. Escribe los dos comandos equivalentes a dejar marcados todos los archivos, escribir en Summary: Agrega estilos y pulsar Commit to main.

#### Git, GitHub y consola · lección 35: GitHub Desktop: ramas y Pull Requests

- Identificador y archivo: `git-github-35` · `assets/content/git-github/leccion-35.json`
- Qué enseña: GitHub Desktop: Current Branch, New Branch, Publish branch, Create Pull Request y unir ramas con Choose a branch to merge.
- Retoma de antes: Ramas, `merge` y Pull Requests (lecciones 16, 17 y 27).
- Teoría: 372 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Dónde creas una rama nueva en GitHub Desktop?
  2. **Opción múltiple** (3 opciones): ¿Qué hace el botón Publish branch?
  3. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Estás en ~/proyectos/tienda. Estos dos comandos equivalen a New Branch y Publish branch. ¿Qué muestra la última línea?
  4. **Completar** (2 huecos, 4 fichas): Completa cómo unir ramas, en Desktop y en la consola.
  5. **Escribir código** (4 soluciones aceptadas, 0 ejemplos): Estás en ~/proyectos/tienda. Escribe los dos comandos equivalentes a crear la rama login con New Branch y subirla con Publish branch.

#### Git, GitHub y consola · lección 36: GitHub Desktop: push, pull y sincronizar

- Identificador y archivo: `git-github-36` · `assets/content/git-github/leccion-36.json`
- Qué enseña: GitHub Desktop: el botón de sincronización (Fetch origin, Pull origin, Push origin, Publish, Force push origin) y su equivalencia con `fetch`, `pull` y `push`.
- Retoma de antes: `fetch`, `pull` y `push` (lección 23).
- Teoría: 323 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): En la barra de GitHub Desktop aparece el botón Pull origin. ¿Qué significa?
  2. **Opción múltiple** (3 opciones): ¿Cuándo aparece el botón Push origin?
  3. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Estás en ~/proyectos/tienda y alguien subió un commit a GitHub. Haces lo equivalente a Pull origin. ¿Cuál es el último mensaje de tu historial?
  4. **Ordenar líneas** (4 líneas): Ordena un buen ritmo de trabajo con GitHub Desktop.
  5. **Escribir código** (2 soluciones aceptadas, 0 ejemplos): Estás en ~/proyectos/tienda. Escribe el comando equivalente al botón Fetch origin: descarga las novedades de origin sin tocar tus archivos.

#### Git, GitHub y consola · lección 37: GitHub Desktop: historial y deshacer cambios

- Identificador y archivo: `git-github-37` · `assets/content/git-github/leccion-37.json`
- Qué enseña: GitHub Desktop: pestaña History, Undo, Reset to Commit, Revert Changes in Commit, Discard Changes, Amend, Cherry-pick y Squash; equivalencias con `reset`, `revert` y `restore`.
- Retoma de antes: Deshacer cambios (lección 15) y `git log` (lección 13).
- Teoría: 331 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Qué pestaña de GitHub Desktop muestra la lista de commits del repositorio?
  2. **Opción múltiple** (3 opciones): El commit ya está en GitHub y quieres deshacerlo sin reescribir la historia compartida. ¿Qué eliges en GitHub Desktop?
  3. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Estás en ~/proyectos/web con dos commits. Este comando equivale a Undo sobre el último commit. ¿Qué pasa con sus cambios?
  4. **Completar** (2 huecos, 4 fichas): Relaciona cada acción de Desktop con su comando de consola.
  5. **Escribir código** (1 soluciones aceptadas, 0 ejemplos): Estás en ~/proyectos/web con index.html modificado y sin guardar. Escribe el comando equivalente a Discard Changes sobre index.html.

#### Git, GitHub y consola · lección 38: GitHub Desktop: resolver conflictos con la interfaz

- Identificador y archivo: `git-github-38` · `assets/content/git-github/leccion-38.json`
- Qué enseña: GitHub Desktop: conflictos de merge con la ventana de conflictos, editor externo, Commit merge y Abort merge; equivalencias con `git add`, `git commit` y `git merge --abort`.
- Retoma de antes: Conflictos (lección 18) y unir ramas (lecciones 17 y 35).
- Teoría: 327 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Abres en tu editor un archivo en conflicto y ves estas marcas. ¿Qué debes hacer?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Estás en ~/proyectos/web, en medio de un merge con conflicto. Este comando equivale al botón Abort merge. ¿Cómo queda el repositorio?
  3. **Completar** (2 huecos, 4 fichas): Relaciona cada botón de Desktop con su comando de consola.
  4. **Ordenar líneas** (4 líneas): Ordena los pasos para resolver un conflicto en GitHub Desktop.
  5. **Escribir código** (4 soluciones aceptadas, 0 ejemplos): Estás en medio de un merge con conflicto y ya dejaste index.html como querías. Escribe los dos comandos equivalentes a marcarlo como resuelto y pulsar Commit merge (acepta el mensaje automático con --no-edit).

#### Git, GitHub y consola · lección 39: Cuándo usar la consola y cuándo GitHub Desktop

- Identificador y archivo: `git-github-39` · `assets/content/git-github/leccion-39.json`
- Qué enseña: Cuándo usar la consola y cuándo GitHub Desktop; las dos trabajan sobre el mismo repositorio; qué hace mejor cada una.
- Retoma de antes: Todo el curso: consola (lecciones 1 a 8), Git (9 a 20), GitHub (21 a 31) y Desktop (32 a 38).
- Teoría: 320 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): Quieres guardar solo algunas líneas de un archivo en un commit, sin teclear comandos. ¿Qué te conviene?
  2. **Opción múltiple** (3 opciones): Necesitas trabajar con Git en un servidor remoto al que entras por SSH, sin pantalla gráfica. ¿Qué usas?
  3. **Opción múltiple** (3 opciones): Haces un cambio en GitHub Desktop y luego escribes git status en la consola, en la misma carpeta. ¿Qué ves?
  4. **Completar** (2 huecos, 4 fichas): Completa las frases.
  5. **Escribir código** (5 soluciones aceptadas, 1 ejemplos): Estás en ~/proyectos/web. Escribe el comando que cuenta cuántos commits del historial tienen la palabra closes en su mensaje.

#### Git, GitHub y consola · lección 40: Mini-proyecto: sube tu proyecto a GitHub y colabora con un Pull Request

- Identificador y archivo: `git-github-40` · `assets/content/git-github/leccion-40.json`
- Qué enseña: Mini-proyecto: subir un proyecto propio a GitHub (README, `.gitignore`, commit, repositorio vacío, `push -u`), crear una rama, abrir un Pull Request, unirlo y actualizar `main`.
- Retoma de antes: Todo el bloque de GitHub; usa las lecciones 11, 12, 14, 22, 25, 26 y 27.
- Teoría: 520 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): Vas a subir un proyecto que ya tienes en tu computador. ¿Por qué se crea el repositorio de GitHub vacío, sin README ni licencia?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Estás en ~/proyectos/web, que no es repositorio, y ya creaste ana/web vacío en GitHub. ¿Qué muestra la última línea de este código?
  3. **Completar** (2 huecos, 4 fichas): Estás en ~/proyectos/web, que ya está en GitHub. Crea una rama de trabajo y súbela con seguimiento.
  4. **Ordenar líneas** (6 líneas): Ordena el flujo completo del mini-proyecto.
  5. **Escribir código** (2 soluciones aceptadas, 0 ejemplos): El Pull Request ya se unió en GitHub. Estás en ~/proyectos/web, en la rama mejora-readme. Escribe los tres comandos para volver a main, traer lo nuevo y borrar la rama local.

### Python

#### Python · lección 1: Hola mundo

- Identificador y archivo: `python-01` · `assets/content/python/leccion-01.json`
- Qué enseña: `print()`, el intérprete ejecuta de arriba hacia abajo, texto entre comillas, comentarios con `#`.
- Retoma de antes: Es la primera lección.
- Teoría: 89 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este programa?
  2. **Completar** (2 huecos, 4 fichas): Completa el programa: una instrucción que muestra texto y un comentario.
  3. **Ordenar líneas** (4 líneas): Ordena las líneas para hacer una cuenta regresiva.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Escribe un programa que muestre: Hola mundo
  5. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Escribe un programa que muestre tres líneas: Python, es y genial (cada palabra en su línea).

#### Python · lección 2: Variables y tipos

- Identificador y archivo: `python-02` · `assets/content/python/leccion-02.json`
- Qué enseña: Variables y asignación con `=`; tipos `int`, `float`, `str`, `bool`; `type()`; `7` no es `"7"`; el último valor es el que queda.
- Retoma de antes: `print()` (lección 1).
- Teoría: 130 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 4 fichas): Guarda el precio 9.5 (un número) y el nombre "Pan" (un texto), y muéstralos.
  3. **Ordenar líneas** (3 líneas): Ordena las líneas para que se imprima 15.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Guarda tu nombre en una variable llamada nombre con el valor "Ana" y muéstrala.
  5. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Crea la variable ciudad con "Caracas" y la variable habitantes con 2. Muestra las dos en una sola línea con un solo print().

#### Python · lección 3: Entrada y salida

- Identificador y archivo: `python-03` · `assets/content/python/leccion-03.json`
- Qué enseña: `input()` y su mensaje opcional; `input()` siempre entrega texto; `int()`; `print()` con varios valores.
- Retoma de antes: Variables y `print()` (lecciones 1 y 2).
- Teoría: 99 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Si la persona escribe Luis, ¿qué se imprime?
  2. **Completar** (2 huecos, 4 fichas): Pide una ciudad y muéstrala.
  3. **Ordenar líneas** (3 líneas): Ordena las líneas para que muestre primero la edad y luego Gracias.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Pide la edad con input() (sin texto dentro) y muestra: Tienes 20 años, si la persona escribe 20. Usa la variable edad.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Pide el nombre y luego la ciudad (cada uno con input() sin texto, usando las variables nombre y ciudad). Muestra: Ana vive en Caracas, si se escribe Ana y Caracas.

#### Python · lección 4: Operadores

- Identificador y archivo: `python-04` · `assets/content/python/leccion-04.json`
- Qué enseña: Operadores `+ - * / // % **`, precedencia y paréntesis; combinar `int(input())` con cuentas.
- Retoma de antes: `input()`, `int()` y variables (lecciones 2 y 3).
- Teoría: 115 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 4 fichas): Muestra el resto de dividir a entre b, y luego a elevado a la b.
  3. **Ordenar líneas** (3 líneas): Ordena las líneas para que se imprima el área de un cuadrado de lado 4.
  4. **Escribir código** (3 soluciones aceptadas, 2 ejemplos): Pide un número entero con input() (sin texto) en la variable n y muestra su doble.
  5. **Escribir código** (4 soluciones aceptadas, 2 ejemplos): Pide dos números enteros a y b (cada uno con input() sin texto). Muestra su suma en la primera línea y su producto en la segunda.

#### Python · lección 5: Cadenas y f-strings

- Identificador y archivo: `python-05` · `assets/content/python/leccion-05.json`
- Qué enseña: Cadenas: `+`, `*`, `len()`, f-strings con `{}`; no se suman texto y número.
- Retoma de antes: Operadores (lección 4), `input()` (lección 3) y variables (lección 2).
- Teoría: 110 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 4 fichas): Completa: una f-string para saludar y la función que cuenta las letras del nombre.
  3. **Ordenar líneas** (3 líneas): Ordena las líneas: pide una palabra y muestra cuántas letras tiene.
  4. **Escribir código** (2 soluciones aceptadas, 2 ejemplos): Pide el nombre con input() (sin texto, variable nombre) y muestra: Hola, Luis! si se escribe Luis. Usa una f-string.
  5. **Escribir código** (2 soluciones aceptadas, 2 ejemplos): Pide una palabra con input() (sin texto, variable palabra). Muestra la palabra repetida 3 veces seguidas en una línea y, en la siguiente, su cantidad de letras.

#### Python · lección 6: Métodos de cadenas a fondo

- Identificador y archivo: `python-06` · `assets/content/python/leccion-06.json`
- Qué enseña: `strip`, `split`, `join`, `replace`, `find`, `count`, `title`, `format` y cortes `[inicio:fin]`.
- Retoma de antes: Cadenas y f-strings (lección 5) e `input()` (lección 3).
- Teoría: 226 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 4 fichas): Limpia los espacios y separa las palabras.
  3. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Este programa debería mostrar el nombre con la primera letra en mayúscula, pero muestra el original. Arréglalo.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee una frase con input() y muestra cuántas palabras tiene.
  5. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Reto: lee un nombre escrito con espacios de sobra y mayúsculas mezcladas (por ejemplo ' mARía '). Muestra: Hola, María. Tiene 5 letras.

#### Python · lección 7: Condicionales

- Identificador y archivo: `python-07` · `assets/content/python/leccion-07.json`
- Qué enseña: `if`, `elif`, `else`, comparaciones y `and` / `or` / `not`.
- Retoma de antes: `int(input())` (lección 4) y métodos de cadenas (lección 6).
- Teoría: 113 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 5 fichas): Completa para saber si un número es par.
  3. **Ordenar líneas** (5 líneas): Ordena: según la temperatura 35 debe mostrar calor.
  4. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Lee un número entero y muestra positivo, negativo o cero.
  5. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Lee un usuario y una clave (dos input()). Si el usuario es admin (sin importar mayúsculas) y la clave es 1234, muestra Acceso concedido; si no, Acceso denegado.

#### Python · lección 8: Ciclos: while, for y range

- Identificador y archivo: `python-08` · `assets/content/python/leccion-08.json`
- Qué enseña: `for`, `range`, `while`, acumuladores, `break` y `continue`.
- Retoma de antes: Condicionales (lección 7).
- Teoría: 136 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Suma los números del 1 al 10.
  3. **Ordenar líneas** (5 líneas): Ordena la cuenta regresiva con while: 3, 2, 1.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee un número n y muestra su tabla de multiplicar del 1 al 5, una línea por resultado, como: 3 x 1 = 3
  5. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Lee números enteros hasta que se escriba 0. Luego muestra la suma de los que eran pares.

#### Python · lección 9: Listas

- Identificador y archivo: `python-09` · `assets/content/python/leccion-09.json`
- Qué enseña: Listas, índices, `append`, `remove`, `pop`, `sort`, `sum`, `max` y copias.
- Retoma de antes: Ciclos `for` (lección 8) y `split`/`join` (lección 6).
- Teoría: 119 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 5 fichas): Agrega un elemento, ordena y muestra el mayor.
  3. **Ordenar líneas** (4 líneas): Ordena para que copie la lista y le agregue un 4.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee 3 nombres, guárdalos en una lista y muéstralos en orden alfabético separados por coma y espacio.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee en una sola línea varias notas separadas por espacio. Muestra la mayor y el promedio con 1 decimal, en dos líneas.

#### Python · lección 10: Tuplas

- Identificador y archivo: `python-10` · `assets/content/python/leccion-10.json`
- Qué enseña: Tuplas, inmutabilidad, desempaquetado y `enumerate`.
- Retoma de antes: Listas (lección 9).
- Teoría: 109 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Desempaqueta la tupla y muestra los datos.
  3. **Ordenar líneas** (4 líneas): Ordena para mostrar los productos numerados desde 1.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee dos números y guárdalos en una tupla. Intercámbialos y muestra los dos en una línea.
  5. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): La lista notas ya está escrita. Muestra el nombre y la nota del mejor estudiante, como: Luis 19

#### Python · lección 11: Diccionarios

- Identificador y archivo: `python-11` · `assets/content/python/leccion-11.json`
- Qué enseña: Diccionarios, `get`, `in`, `items` y conteo.
- Retoma de antes: Ciclos (lección 8) y tuplas (lección 10).
- Teoría: 103 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 5 fichas): Busca sin provocar error.
  3. **Ordenar líneas** (4 líneas): Ordena para contar las palabras repetidas.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): El diccionario precios ya está escrito. Lee un producto y muestra su precio, o No disponible.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee una palabra y muestra cuántas veces sale cada letra, en el orden en que aparecen, así: a=3 (una por línea).

#### Python · lección 12: Conjuntos

- Identificador y archivo: `python-12` · `assets/content/python/leccion-12.json`
- Qué enseña: Conjuntos, `add`, unión, intersección y diferencia.
- Retoma de antes: Listas (lección 9) y diccionarios (lección 11).
- Teoría: 113 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 4 fichas): Muestra los alumnos que están en los dos cursos y los que solo están en el primero.
  3. **Ordenar líneas** (4 líneas): Ordena para mostrar los números sin repetir y ordenados.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee una línea de palabras separadas por espacio y muestra cuántas palabras distintas hay (sin importar mayúsculas).
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee dos líneas de nombres separados por espacio. Muestra, en orden alfabético y separados por espacio, los que aparecen en ambas. Si no hay, muestra Ninguno.

#### Python · lección 13: Funciones: parámetros y retorno

- Identificador y archivo: `python-13` · `assets/content/python/leccion-13.json`
- Qué enseña: `def`, parámetros, argumentos, `return` y valores por defecto.
- Retoma de antes: Ciclos, condicionales y métodos de cadenas (lecciones 6 a 8).
- Teoría: 191 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Completa la función con un valor por defecto.
  3. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): La función debe devolver el área, pero el programa muestra None. Corrígelo.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Escribe la función calcular(a, b, op="+") que sume o reste según op. Lee dos enteros y muestra la suma y luego la resta.
  5. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Reto: escribe contar_vocales(texto) que devuelva cuántas vocales (sin tildes) tiene. Lee una frase y muestra el resultado.

#### Python · lección 14: Funciones avanzadas

- Identificador y archivo: `python-14` · `assets/content/python/leccion-14.json`
- Qué enseña: `*args`, `**kwargs`, `lambda`, recursión y funciones como valores.
- Retoma de antes: Funciones (lección 13), tuplas y diccionarios (lecciones 10 y 11).
- Teoría: 205 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Ordena por longitud y suma cualquier cantidad de números.
  3. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Esta función recursiva nunca se detiene. Añade el caso base: la suma desde 0 es 0.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Escribe mayor(*nums) que devuelva el mayor. Lee una línea de enteros y muéstralo usando mayor(*lista).
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: crea un diccionario de operaciones con lambdas para + y *. Lee dos enteros y el símbolo, y muestra el resultado.

#### Python · lección 15: Alcance de variables

- Identificador y archivo: `python-15` · `assets/content/python/leccion-15.json`
- Qué enseña: Variables locales y globales, `global` y por qué preferir `return`.
- Retoma de antes: Funciones (lecciones 13 y 14) y listas (lección 9).
- Teoría: 130 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Haz que la función cambie el contador global.
  3. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Falla con UnboundLocalError. Arréglalo sin usar global: que la función reciba el total y devuelva el nuevo.
  5. **Ordenar líneas** (5 líneas): Ordena las líneas para que muestre 16.

#### Python · lección 16: Comprensiones de listas

- Identificador y archivo: `python-16` · `assets/content/python/leccion-16.json`
- Qué enseña: Comprensiones de listas, diccionarios y conjuntos con filtro.
- Retoma de antes: Ciclos, listas, diccionarios y funciones (lecciones 8 a 14).
- Teoría: 126 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 5 fichas): Convierte a mayúsculas solo los nombres cortos.
  3. **Ordenar líneas** (4 líneas): Ordena para mostrar los cuadrados de los números leídos.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee una línea de enteros y muestra la lista de los que son mayores que 10.
  5. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Reto: escribe precios_con_iva(precios) que devuelva un diccionario con cada precio aumentado en un 10 por ciento (precio + precio // 10). Muestra el resultado para {"pan": 20, "leche": 30}.

#### Python · lección 17: Manejo de errores

- Identificador y archivo: `python-17` · `assets/content/python/leccion-17.json`
- Qué enseña: `try`, `except`, `else`, `finally` y `raise`.
- Retoma de antes: Funciones (lección 13), diccionarios e `int(input())`.
- Teoría: 108 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Atrapa el error de clave y muestra el mensaje.
  3. **Ordenar líneas** (5 líneas): Ordena para atrapar la división entre cero y mostrar el mensaje.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee un texto. Si es un número entero muestra su doble; si no, muestra No es un número.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Escribe dividir(a, b) que lance ValueError("divisor cero") si b es 0. Lee dos enteros y muestra el resultado o el mensaje del error.

#### Python · lección 18: Archivos: leer y escribir

- Identificador y archivo: `python-18` · `assets/content/python/leccion-18.json`
- Qué enseña: `open`, `with`, modos `r` `w` `a`, `read` y `write`.
- Retoma de antes: Ciclos, cadenas y manejo de errores (lección 17).
- Teoría: 174 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Agrega una línea sin borrar lo anterior.
  3. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Quieres guardar el número y leerlo, pero falla. Corrígelo.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee 3 productos, guárdalos en lista.txt (uno por línea) y luego lee el archivo mostrando cada uno numerado: 1. pan
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: lee una línea de enteros, guárdalos en datos.txt uno por línea, léelos del archivo y muestra la suma.

#### Python · lección 19: Rutas, codificación y archivos binarios

- Identificador y archivo: `python-19` · `assets/content/python/leccion-19.json`
- Qué enseña: `pathlib`, `encoding`, texto frente a binario.
- Retoma de antes: Archivos (lección 18).
- Teoría: 188 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (4 huecos, 7 fichas): Crea la carpeta y el archivo, y comprueba que existe.
  3. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): El archivo es binario (bytes), pero se abre en modo texto. Corrígelo.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee un nombre de archivo (por ejemplo informe.pdf) y muestra su nombre sin extensión y su extensión, en dos líneas.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: lee una frase, guárdala en datos/frase.txt con UTF-8, léela y muestra cuántos caracteres y cuántos bytes tiene, en una línea.

#### Python · lección 20: Serialización: JSON, CSV y pickle

- Identificador y archivo: `python-20` · `assets/content/python/leccion-20.json`
- Qué enseña: `json`, `csv` y `pickle`, con sus precauciones.
- Retoma de antes: Archivos y rutas (lecciones 18 y 19), diccionarios y listas.
- Teoría: 192 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Guarda y recupera una lista con JSON.
  3. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Las ventas del CSV se concatenan en vez de sumarse. Arréglalo.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee nombre y edad, crea un diccionario, conviértelo a texto JSON y muéstralo. Luego recupéralo y muestra la edad más 1.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: lee 2 ventas como producto y monto ("pan 5"), guárdalas en ventas.csv, léelas y muestra el total.

#### Python · lección 21: Modularización: módulos e import

- Identificador y archivo: `python-21` · `assets/content/python/leccion-21.json`
- Qué enseña: Módulos propios y de la biblioteca, `import`, `from` y `as`.
- Retoma de antes: Funciones (lecciones 13 y 14) y archivos.
- Teoría: 161 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Con saludos.py definiendo hola(n), ¿qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Usa el módulo math de dos formas.
  3. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): El módulo se importó con un apodo, pero se usa su nombre original. Corrígelo.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Usando math, lee el radio de un círculo y muestra su área con 2 decimales.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: lee dos enteros y muestra su máximo común divisor y su mínimo común múltiplo (math.gcd y math.lcm), en una línea.

#### Python · lección 22: Paquetes y __name__

- Identificador y archivo: `python-22` · `assets/content/python/leccion-22.json`
- Qué enseña: Paquetes, `__init__.py` y `if __name__ == "__main__"`.
- Retoma de antes: Módulos e `import` (lección 21).
- Teoría: 166 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Con saludos.py (tiene un if __name__ que imprime "directo"), ¿qué se imprime?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): En tienda/precios.py, IVA es 16 y con_iva(p) devuelve p + p * IVA // 100. ¿Qué se imprime?
  3. **Completar** (2 huecos, 5 fichas): Haz que principal() solo se llame al ejecutar el archivo.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): La condición está mal y el programa no muestra nada. Corrígela.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Escribe las funciones subtotal(precio, cantidad) y principal(), que lee ambos enteros y muestra el subtotal. Llama a principal() con el if de __name__.

#### Python · lección 23: Entornos virtuales y pip

- Identificador y archivo: `python-23` · `assets/content/python/leccion-23.json`
- Qué enseña: Entornos virtuales, `pip` y `requirements.txt`.
- Retoma de antes: Consola, módulos (lección 21) y archivos.
- Teoría: 113 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Para qué sirve un entorno virtual?
  2. **Opción múltiple** (3 opciones): ¿Qué comando instala todo lo que lista requirements.txt?
  3. **Opción múltiple** (3 opciones): ¿Qué se debe añadir a .gitignore?
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee una línea de requirements como requests==2.32.3 y muestra el nombre y la versión en dos líneas.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: lee 3 líneas paquete==versión, guárdalas en requirements.txt, léelo y muestra solo los nombres en orden alfabético, separados por coma.

#### Python · lección 24: datetime, random y os

- Identificador y archivo: `python-24` · `assets/content/python/leccion-24.json`
- Qué enseña: `datetime`, `random` y `os`.
- Retoma de antes: Módulos (lección 21), archivos y `split`.
- Teoría: 69 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Lanza un dado y comprueba que está en rango.
  3. **Ordenar líneas** (5 líneas): Ordena para crear un archivo, comprobarlo y borrarlo.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee año, mes y día (tres enteros) y muestra la fecha como dd/mm/aaaa.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: lee una fecha como 2026-12-24 y muestra cuántos días faltan desde el 2026-12-14.

#### Python · lección 25: Pruebas automáticas

- Identificador y archivo: `python-25` · `assets/content/python/leccion-25.json`
- Qué enseña: `assert`, `unittest`, `pytest` y casos límite.
- Retoma de antes: Funciones, módulos y excepciones (lecciones 13 a 22).
- Teoría: 100 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Opción múltiple** (3 opciones): ¿Cómo debe empezar el nombre de una función para que pytest la encuentre?
  3. **Completar** (3 huecos, 5 fichas): Completa las pruebas.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Las pruebas fallan porque la función no trata bien la lista vacía. Arréglala para que devuelva 0.
  5. **Escribir código** (1 soluciones aceptadas, 4 ejemplos): Escribe es_bisiesto(a): divisible entre 4 y no entre 100, o divisible entre 400. Lee un año y muestra True o False.

#### Python · lección 26: Clases y objetos

- Identificador y archivo: `python-26` · `assets/content/python/leccion-26.json`
- Qué enseña: `class`, `__init__`, `self`, atributos y métodos.
- Retoma de antes: Funciones (lección 13) y diccionarios.
- Teoría: 98 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Completa la clase.
  3. **Ordenar líneas** (5 líneas): Ordena la clase y su uso.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Crea la clase Rectangulo(base, altura) con el método area(). Lee los dos enteros y muestra el área.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: crea Cuenta con saldo 0, depositar(m) y retirar(m), que no permite dejar saldo negativo. Lee depósito y retiro y muestra el saldo.

#### Python · lección 27: Herencia

- Identificador y archivo: `python-27` · `assets/content/python/leccion-27.json`
- Qué enseña: Clases hijas, `super().__init__` y redefinir métodos.
- Retoma de antes: Clases (lección 26) y archivos (lección 18).
- Teoría: 165 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Haz que Alumno herede de Persona.
  3. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Falla con AttributeError. La clase hija no inicializa al padre. Corrígelo.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Gerente hereda de Empleado y su sueldo es la base más 500. Escribe la clase Gerente y muestra su sueldo a partir de nombre y base leídos.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: Ahorro hereda de Cuenta y agrega interes(), que suma el 10 (saldo // 10). Lee el saldo inicial, aplica el interés y guarda el resultado en saldo.txt; luego léelo y muéstralo.

#### Python · lección 28: Herencia múltiple, super() y MRO

- Identificador y archivo: `python-28` · `assets/content/python/leccion-28.json`
- Qué enseña: Varios padres, MRO y cómo `super()` sigue la fila.
- Retoma de antes: Herencia (lección 27).
- Teoría: 176 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  3. **Completar** (3 huecos, 5 fichas): La clase debe buscar primero en Volador.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Solo se muestra un saludo: falta encadenar con super(). Debe salir Hola desde B y luego desde A.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: crea las clases Camara (foto() devuelve foto) y Telefono (llamar() devuelve llamando), y Celular que herede de ambas. Lee foto o llamar y muestra el resultado.

#### Python · lección 29: Polimorfismo

- Identificador y archivo: `python-29` · `assets/content/python/leccion-29.json`
- Qué enseña: Misma llamada, comportamientos distintos; duck typing.
- Retoma de antes: Herencia (lecciones 27 y 28).
- Teoría: 189 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 5 fichas): Completa para que cada figura calcule su área.
  3. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): El ciclo falla porque una clase nombró distinto su método. Corrígelo.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Vendedor cobra base más 5 por cada venta y Gerente base más 300. Escribe ambas clases y muestra los dos sueldos con un mismo ciclo, leyendo base y ventas.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: crea Circulo(r) (área 3 * r * r) y Rect(a, b). Lee 2 líneas como "c 2" o "r 3 4", guarda los objetos en una lista y muestra el área total.

#### Python · lección 30: Encapsulamiento

- Identificador y archivo: `python-30` · `assets/content/python/leccion-30.json`
- Qué enseña: Atributos con `_` y `__`, y métodos como puerta de acceso.
- Retoma de antes: Clases (lección 26) y excepciones (lección 17).
- Teoría: 94 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 5 fichas): Guarda la edad como atributo privado.
  3. **Ordenar líneas** (5 líneas): Ordena la clase con su contador protegido.
  4. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Crea Termometro con temperatura privada, poner(t) que solo acepte entre -50 y 60, y ver(). Empieza en 0. Lee un valor y muestra la temperatura.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: crea Caja con una lista privada, agregar(precio) que rechace precios negativos lanzando ValueError, y total(). Lee 3 precios; por cada inválido muestra Inválido y al final el total.

#### Python · lección 31: Métodos especiales y propiedades

- Identificador y archivo: `python-31` · `assets/content/python/leccion-31.json`
- Qué enseña: `__str__`, `__len__`, `__eq__`, `__add__`, `__lt__` y `@property`.
- Retoma de antes: Clases, herencia y encapsulamiento (lecciones 26 a 30).
- Teoría: 97 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Haz que total se use sin paréntesis.
  3. **Ordenar líneas** (5 líneas): Ordena la clase para que print muestre Libro: Ana.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Crea Punto(x, y) con __eq__. Lee cuatro enteros (dos puntos) y muestra True o False.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: crea Producto(nombre, precio) con __str__ (nombre: precio) y __lt__ por precio. Lee 2 productos como "pan 3" y muéstralos del más barato al más caro con sorted().

#### Python · lección 32: Interfaces gráficas con Tkinter

- Identificador y archivo: `python-32` · `assets/content/python/leccion-32.json`
- Qué enseña: Ventanas, `Label`, `Entry`, `Button`, `pack` y eventos.
- Retoma de antes: Funciones y clases.
- Teoría: 108 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Qué widget sirve para que la persona escriba una línea?
  2. **Completar** (3 huecos, 6 fichas): Completa la ventana (se ejecuta en una computadora).
  3. **Opción múltiple** (3 opciones): ¿Por qué se escribe command=sumar y no command=sumar()?
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lógica de un botón Saludar: escribe saludar(nombre) que devuelva Hola, nombre; si está vacío devuelve Escribe tu nombre. Lee el nombre y muéstralo.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: simula un contador con botones. Lee 3 pulsaciones (mas, menos o cero) y muestra el valor después de cada una.

#### Python · lección 33: Bases de datos con SQLite

- Identificador y archivo: `python-33` · `assets/content/python/leccion-33.json`
- Qué enseña: `sqlite3`, `execute`, `?`, `commit` y consultas.
- Retoma de antes: Tuplas, ciclos y archivos.
- Teoría: 105 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (4 huecos, 7 fichas): Inserta de forma segura y lee todo.
  3. **Ordenar líneas** (5 líneas): Ordena para crear la tabla, insertar y consultar.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee 3 nombres, insértalos en una tabla en memoria y muéstralos ordenados con ORDER BY, uno por línea.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: lee 3 ventas como "pan 5", guárdalas y muestra el total vendido de pan (0 si no hay).

#### Python · lección 34: Consumir APIs con requests

- Identificador y archivo: `python-34` · `assets/content/python/leccion-34.json`
- Qué enseña: `requests`, códigos de estado, `params`, `timeout` y JSON.
- Retoma de antes: JSON (lección 20) y excepciones.
- Teoría: 106 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Qué significa el código 404?
  2. **Completar** (4 huecos, 7 fichas): Completa la petición (necesita internet).
  3. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): La API respondió este texto. ¿Qué se imprime?
  4. **Escribir código** (1 soluciones aceptadas, 4 ejemplos): Escribe explicar(codigo): 200 es OK, 404 No existe, cualquier 500 o más Error del servidor, otro Desconocido. Lee el código.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: lee una respuesta JSON como {"ciudad": "Lara", "temp": 27} y muestra: Lara: 27 grados. Si el texto no es JSON, muestra Respuesta inválida.

#### Python · lección 35: Proyecto: calculadora con interfaz

- Identificador y archivo: `python-35` · `assets/content/python/leccion-35.json`
- Qué enseña: Separar lógica e interfaz y manejar errores de una calculadora.
- Retoma de antes: Tkinter (lección 32), funciones, diccionarios y excepciones.
- Teoría: 120 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Por qué separar la lógica de la ventana?
  2. **Completar** (3 huecos, 6 fichas): Completa la división segura.
  3. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): La calculadora junta los textos en vez de sumarlos. Corrígelo.
  4. **Escribir código** (1 soluciones aceptadas, 4 ejemplos): Lee un número, un operador (+ - * /) y otro número (enteros). Muestra el resultado, o Error si se divide entre cero o el operador no existe.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: agrega historial. Lee sumas como "2 3" hasta la palabra fin; muestra cada resultado y al final cuántas operaciones hubo.

#### Python · lección 36: Proyecto: lista de tareas

- Identificador y archivo: `python-36` · `assets/content/python/leccion-36.json`
- Qué enseña: Un programa completo: datos, menú y guardado en JSON.
- Retoma de antes: Listas, diccionarios, JSON y ciclos.
- Teoría: 87 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Marca la primera tarea como hecha.
  3. **Ordenar líneas** (5 líneas): Ordena: convierte a JSON, recupera la lista y agrégale una tarea.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee órdenes: "add texto", "ver" y "fin". Con ver, muestra las tareas numeradas.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: lee 3 tareas y el número de la que se completó. Guarda en tareas.json, vuelve a cargar y muestra solo las pendientes.

#### Python · lección 37: Proyecto: sistema de contaduría

- Identificador y archivo: `python-37` · `assets/content/python/leccion-37.json`
- Qué enseña: Saldo, ingresos, egresos y `Decimal` para dinero.
- Retoma de antes: CSV (lección 20), comprensiones y ciclos.
- Teoría: 93 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Calcula los ingresos totales.
  3. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Los montos decimales dan un total raro. Usa Decimal.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee movimientos como "ingreso 100" o "egreso 30" hasta fin, y muestra el saldo.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: lee 3 movimientos como "concepto monto" (negativo si es gasto). Guárdalos en libro.csv, léelo y muestra ingresos, egresos y saldo en tres líneas.

#### Python · lección 38: Proyecto: caja registradora

- Identificador y archivo: `python-38` · `assets/content/python/leccion-38.json`
- Qué enseña: Catálogo, carrito, impuesto, vuelto y validaciones.
- Retoma de antes: Diccionarios, tuplas, ciclos y `get`.
- Teoría: 102 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Calcula el IVA y el total.
  3. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Si el código no existe, el programa se cae. Haz que muestre No existe.
  4. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Lee el total y el pago. Muestra el vuelto, o Falta dinero.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: con el catálogo dado, lee "codigo cantidad" hasta fin, ignora códigos inexistentes mostrando No existe, y al final muestra el total.

#### Python · lección 39: Proyecto: inventario de almacén

- Identificador y archivo: `python-39` · `assets/content/python/leccion-39.json`
- Qué enseña: Un sistema con clases, validaciones y reportes.
- Retoma de antes: Clases, excepciones, comprensiones y SQLite.
- Teoría: 94 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Impide sacar más de lo que hay.
  3. **Ordenar líneas** (5 líneas): Ordena la entrada y salida de mercancía.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee movimientos "entra n" o "sale n" hasta fin. Si una salida supera el stock, muestra Insuficiente y no la apliques. Al final muestra el stock.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: crea la clase Producto con un método valor() (precio por stock). Lee 2 productos como "nombre precio stock" y muestra el de mayor valor de inventario y el valor total.

#### Python · lección 40: NumPy básico

- Identificador y archivo: `python-40` · `assets/content/python/leccion-40.json`
- Qué enseña: Arreglos de NumPy, `shape`, operaciones y `@`.
- Retoma de antes: Listas, comprensiones y funciones.
- Teoría: 115 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (4 huecos, 7 fichas): Crea un arreglo y muestra su forma y promedio.
  3. **Ordenar líneas** (4 líneas): Ordena para crear ceros y cambiar un valor.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): En Python puro, escribe punto(a, b): la suma de los productos posición por posición. Lee dos líneas de enteros.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: multiplica una matriz 2x2 por sí misma en Python puro. Lee dos filas ("1 2") y muestra cada fila del resultado.

#### Python · lección 41: Probabilidad y n-gramas

- Identificador y archivo: `python-41` · `assets/content/python/leccion-41.json`
- Qué enseña: Bigramas, probabilidades y generación simple.
- Retoma de antes: Diccionarios, `zip`, comprensiones y NumPy.
- Teoría: 120 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Cuenta los pares.
  3. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Después de "el" aparece sol 3 veces y mar 1. ¿Qué se imprime?
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee un texto y una palabra. Muestra la palabra que más veces la sigue, o Ninguna.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: lee un texto y una palabra inicial. Genera 4 palabras (contando la inicial) eligiendo siempre la siguiente más frecuente y muéstralas en una línea.

#### Python · lección 42: Tokenización

- Identificador y archivo: `python-42` · `assets/content/python/leccion-42.json`
- Qué enseña: Vocabulario, codificar, decodificar y la idea de BPE.
- Retoma de antes: Diccionarios, conjuntos y n-gramas.
- Teoría: 116 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Convierte texto a números.
  3. **Ordenar líneas** (4 líneas): Ordena el codificador y decodificador.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Vocabulario por palabras: lee una frase de entrenamiento y otra nueva. Numera las palabras en orden de aparición desde 1 y codifica la nueva; desconocidas son 0.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto (un paso de BPE): lee una palabra, halla el par de letras seguidas más repetido (el primero si empatan) y muestra el par y cuántas veces sale.

#### Python · lección 43: Una red neuronal desde cero

- Identificador y archivo: `python-43` · `assets/content/python/leccion-43.json`
- Qué enseña: Neurona, pérdida, gradiente y ritmo de aprendizaje.
- Retoma de antes: NumPy (lección 40), ciclos y funciones.
- Teoría: 126 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Completa el paso de entrenamiento.
  3. **Ordenar líneas** (5 líneas): Ordena un paso: predecir, medir, ajustar.
  4. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Escribe neurona(x1, x2) con pesos 1 y 1 y sesgo -1 que devuelva 1 si la suma es mayor que 0 y 0 si no. Lee x1 y x2 (0 o 1).
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: entrena un peso para que peso * 1 se acerque al número leído: empieza en 0, ritmo 0.25, 10 pasos. Muestra el peso con 2 decimales.

#### Python · lección 44: Introducción a PyTorch

- Identificador y archivo: `python-44` · `assets/content/python/leccion-44.json`
- Qué enseña: Tensores, gradientes automáticos y ciclo de entrenamiento.
- Retoma de antes: La red desde cero (lección 43).
- Teoría: 95 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (4 huecos, 7 fichas): Completa el ciclo de entrenamiento.
  3. **Opción múltiple** (3 opciones): ¿Para qué sirve zero_grad()?
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): En Python puro: lee x y muestra el gradiente de x al cuadrado (2 por x) y el nuevo x tras un paso con ritmo 0.1, con un decimal, en dos líneas.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: baja por la función (x - 3) al cuadrado desde el x leído: 20 pasos con ritmo 0.25. Muestra x con 2 decimales.

#### Python · lección 45: La misma red: NumPy frente a PyTorch

- Identificador y archivo: `python-45` · `assets/content/python/leccion-45.json`
- Qué enseña: Comparar gradiente manual y automático.
- Retoma de antes: NumPy, la red desde cero y PyTorch.
- Teoría: 129 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Qué hace PyTorch por ti que en NumPy haces a mano?
  2. **Completar** (3 huecos, 6 fichas): Completa la capa y su entrenamiento.
  3. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): En Python puro: lee una línea x y calcula el gradiente medio de la pérdida para w = 0 con y = 2x, es decir el promedio de 2*(0 - y)*x. Muéstralo con 1 decimal.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: entrena w en Python puro con x leídas e y = 3x (50 pasos, ritmo 0.05, empezando en 0). Muestra w con 2 decimales.

#### Python · lección 46: Embeddings

- Identificador y archivo: `python-46` · `assets/content/python/leccion-46.json`
- Qué enseña: Vectores de significado, similitud coseno y `nn.Embedding`.
- Retoma de antes: Listas, `zip`, tokenización y PyTorch.
- Teoría: 121 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Crea la tabla y pide los vectores de dos tokens.
  3. **Opción múltiple** (3 opciones): ¿Qué indica una similitud coseno cercana a 1?
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee dos vectores (líneas de enteros) y muestra su similitud coseno con 2 decimales.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: con los vectores dados, lee una palabra y muestra la más parecida (mayor producto punto) distinta de ella.

#### Python · lección 47: Atención y mini Transformer

- Identificador y archivo: `python-47` · `assets/content/python/leccion-47.json`
- Qué enseña: Consultas, claves, valores, `softmax` y máscara causal.
- Retoma de antes: Embeddings (lección 46) y producto punto.
- Teoría: 135 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Calcula pesos con PyTorch.
  3. **Opción múltiple** (3 opciones): ¿Qué impide la máscara causal?
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Escribe la mezcla: lee 2 pesos (decimales) y 2 valores, y muestra la suma ponderada con 2 decimales.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: implementa softmax. Lee puntajes y muestra cada peso con 2 decimales, separados por espacio.

#### Python · lección 48: Entrenar un modelo pequeño y generar

- Identificador y archivo: `python-48` · `assets/content/python/leccion-48.json`
- Qué enseña: Entrenar, medir la pérdida, generar y guardar un modelo.
- Retoma de antes: Tokenización, embeddings, PyTorch y n-gramas.
- Teoría: 127 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Guarda y vuelve a cargar los pesos.
  3. **Opción múltiple** (3 opciones): La pérdida de entrenamiento baja, pero la de texto nuevo sube. ¿Qué pasa?
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Entrena por conteo: lee un texto y genera 6 caracteres empezando por su primera letra, eligiendo siempre el siguiente más frecuente.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: calcula la pérdida de una predicción: lee la probabilidad dada a la respuesta correcta y muestra -log(p) con 2 decimales y si es Buena (menor que 0.5) o Mala.

#### Python · lección 49: Qué es el OCR

- Identificador y archivo: `python-49` · `assets/content/python/leccion-49.json`
- Qué enseña: Píxeles, escala de grises y las etapas de un OCR.
- Retoma de antes: Listas, ciclos y comprensiones.
- Teoría: 124 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Qué hace un OCR?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  3. **Completar** (3 huecos, 6 fichas): Cuenta los píxeles negros.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee 3 filas de píxeles (enteros separados por espacio) y dibújalas: # si es menor que 128 y . si no.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: lee 2 filas de píxeles y muestra el porcentaje de píxeles oscuros (menores que 128) con 1 decimal.

#### Python · lección 50: Leer imágenes con Tesseract

- Identificador y archivo: `python-50` · `assets/content/python/leccion-50.json`
- Qué enseña: `pytesseract`, idiomas, `--psm` y confianza.
- Retoma de antes: Qué es el OCR (lección 49) y cadenas.
- Teoría: 95 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Qué función de pytesseract devuelve el texto de una imagen?
  2. **Completar** (3 huecos, 6 fichas): Lee el texto de una imagen dibujada.
  3. **Ordenar líneas** (5 líneas): Ordena para abrir una imagen y leer su texto.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): El OCR devolvió texto con espacios y líneas vacías. Lee 4 líneas y muestra solo las que tienen contenido, sin espacios en los extremos.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: lee palabras con su confianza como "Hola 96" hasta fin, y muestra en una línea solo las que tienen 60 o más.

#### Python · lección 51: PaddleOCR y comparar resultados

- Identificador y archivo: `python-51` · `assets/content/python/leccion-51.json`
- Qué enseña: PaddleOCR y cómo comparar motores.
- Retoma de antes: Tesseract (lección 50) y `zip`.
- Teoría: 104 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): Para comparar dos motores de OCR con justicia se deben usar…
  2. **Completar** (3 huecos, 6 fichas): Completa la lectura con PaddleOCR (se ejecuta en una computadora).
  3. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  4. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Lee el texto correcto, la salida del motor A y la del motor B. Muestra A, B o Empate según quién acertó exactamente.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: lee la referencia y dos salidas, y muestra cuántas palabras acertó cada motor en su posición, como: A=3 B=1

#### Python · lección 52: Preprocesar imágenes

- Identificador y archivo: `python-52` · `assets/content/python/leccion-52.json`
- Qué enseña: Grises, binarización, rotación y escala.
- Retoma de antes: Píxeles (lección 49) y NumPy (lección 40).
- Teoría: 100 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (4 huecos, 7 fichas): Convierte a gris y binariza.
  3. **Ordenar líneas** (5 líneas): Ordena el preprocesamiento de una foto.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Binariza a mano: lee un umbral y una fila de píxeles. Los mayores que el umbral son 255 y los demás 0.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: convierte píxeles de color a gris con la fórmula (299*R + 587*G + 114*B) // 1000. Lee 2 píxeles "R G B" y muestra cada gris.

#### Python · lección 53: Medir la calidad del OCR

- Identificador y archivo: `python-53` · `assets/content/python/leccion-53.json`
- Qué enseña: Distancia de edición, CER y WER.
- Retoma de antes: Comparar motores (lección 51) y funciones.
- Teoría: 115 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): El texto correcto tiene 20 letras y hay 2 errores. ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Calcula el CER de dos textos del mismo largo.
  3. **Opción múltiple** (3 opciones): ¿Qué diferencia hay entre CER y WER?
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee la referencia y la salida (mismo número de palabras) y muestra el WER con 2 decimales.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: implementa distancia(a, b) y muestra el CER con 2 decimales (referencia primero).

#### Python · lección 54: Extraer texto de PDF y Word

- Identificador y archivo: `python-54` · `assets/content/python/leccion-54.json`
- Qué enseña: `pymupdf`, `python-docx` y cuándo hace falta OCR.
- Retoma de antes: Rutas (lección 19) y Tesseract.
- Teoría: 82 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Completar** (3 huecos, 6 fichas): Crea un PDF de una página y lee su texto.
  2. **Completar** (3 huecos, 6 fichas): Crea un documento de Word y recorre sus párrafos.
  3. **Opción múltiple** (3 opciones): Un PDF escaneado devuelve texto vacío. ¿Qué se hace?
  4. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Lee un nombre de archivo y muestra qué lector usar: pdf, word (.docx), texto (.txt), ocr (.png o .jpg) o no soportado. Sin importar mayúsculas.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: lee el texto extraído de 3 páginas (una línea cada una). Muestra los números de las páginas vacías que necesitan OCR, o Ninguna.

#### Python · lección 55: Guardar el resultado

- Identificador y archivo: `python-55` · `assets/content/python/leccion-55.json`
- Qué enseña: Guardar en TXT, JSON y SQLite con su origen.
- Retoma de antes: SQLite (lección 33) y JSON (lección 20).
- Teoría: 113 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Inserta el registro con nombres.
  3. **Opción múltiple** (3 opciones): ¿Qué datos conviene guardar junto al texto extraído?
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee archivo y página y muestra el registro como JSON, con las claves archivo y pagina (número).
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: lee 2 registros (archivo y texto en líneas seguidas), guárdalos en SQLite y muestra los archivos cuyo texto contiene "rif" (en minúsculas).

#### Python · lección 56: Procesar carpetas por lotes

- Identificador y archivo: `python-56` · `assets/content/python/leccion-56.json`
- Qué enseña: Recorrer carpetas, progreso y errores por archivo.
- Retoma de antes: Rutas, excepciones y guardado de resultados.
- Teoría: 81 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Busca los .txt en todas las subcarpetas.
  3. **Ordenar líneas** (5 líneas): Ordena para mostrar el avance de dos archivos.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee nombres hasta fin. Cuenta cuántos son imágenes (.png o .jpg, sin importar mayúsculas) y muestra el total.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: procesa 3 entradas, cada una un número que simula un archivo. Si no es número, anota el fallo. Muestra el avance i/3 tras cada una y al final Fallaron: n.

#### Python · lección 57: Un OCR a mano: separar líneas y letras

- Identificador y archivo: `python-57` · `assets/content/python/leccion-57.json`
- Qué enseña: Proyecciones para separar líneas y caracteres.
- Retoma de antes: Píxeles, binarización, `zip` y ciclos.
- Teoría: 109 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Calcula la proyección de filas y columnas.
  3. **Opción múltiple** (3 opciones): ¿Qué indica una columna con suma 0 dentro de una línea?
  4. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Lee una proyección de filas (enteros) y muestra cuántas líneas de texto hay: cada grupo seguido de valores mayores que 0 es una.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: lee la proyección de columnas y muestra cada carácter como inicio-fin (posiciones, incluidas).

#### Python · lección 58: Reconocer con plantillas

- Identificador y archivo: `python-58` · `assets/content/python/leccion-58.json`
- Qué enseña: Comparar letras con plantillas y elegir la mejor.
- Retoma de antes: Segmentación (lección 57), `max` con `key`.
- Teoría: 91 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Elige la plantilla más parecida.
  3. **Opción múltiple** (3 opciones): ¿Cuándo falla la comparación con plantillas?
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee dos cadenas de píxeles del mismo largo y muestra el porcentaje de coincidencia, sin decimales.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: reconoce 2 letras con las plantillas dadas y muestra la palabra.

#### Python · lección 59: Preparar los datos de entrenamiento

- Identificador y archivo: `python-59` · `assets/content/python/leccion-59.json`
- Qué enseña: Generar datos sintéticos con texto, ruido y rotación.
- Retoma de antes: PIL, `random` y preprocesamiento.
- Teoría: 99 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Cuál es la ventaja de los datos sintéticos?
  2. **Completar** (4 huecos, 7 fichas): Dibuja una imagen de texto rotada.
  3. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Genera etiquetas: lee un prefijo y 3 números, y muestra cada etiqueta con 4 cifras, como V-0007.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: añade ruido controlado. Lee una fila de píxeles y los índices a invertir (255 - valor) y muestra la fila.

#### Python · lección 60: Etiquetar tus recortes

- Identificador y archivo: `python-60` · `assets/content/python/leccion-60.json`
- Qué enseña: Herramienta de etiquetado reanudable en CSV.
- Retoma de antes: CSV, rutas y datos de entrenamiento (lección 59).
- Teoría: 101 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Por qué se abre el CSV en modo "a"?
  2. **Completar** (3 huecos, 6 fichas): Salta los archivos ya etiquetados.
  3. **Ordenar líneas** (5 líneas): Ordena para escribir una etiqueta y leerla.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee 3 pares (nombre y texto). Si el texto está vacío, no lo guardes. Muestra cuántas etiquetas quedaron.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: lee etiquetas como "a.png,V-1" hasta fin, guárdalas en etiquetas.csv y muestra las que tienen texto repetido (el texto, una vez).

#### Python · lección 61: Red neuronal para caracteres

- Identificador y archivo: `python-61` · `assets/content/python/leccion-61.json`
- Qué enseña: Red densa para clasificar caracteres y `argmax`.
- Retoma de antes: PyTorch (lecciones 44 y 45) y datos etiquetados.
- Teoría: 98 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (4 huecos, 7 fichas): Completa la red.
  3. **Opción múltiple** (3 opciones): ¿Cuántas entradas tiene una imagen de 28 x 28 aplanada?
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee las puntuaciones de 3 clases y los nombres de las clases, y muestra la ganadora.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: calcula la exactitud. Lee predicciones y etiquetas y muestra el porcentaje de aciertos con 1 decimal.

#### Python · lección 62: Entrenar, evaluar y mejorar

- Identificador y archivo: `python-62` · `assets/content/python/leccion-62.json`
- Qué enseña: Conjuntos de datos, sobreajuste, aumento y evaluación.
- Retoma de antes: Red de caracteres (lección 61) y NumPy/PyTorch.
- Teoría: 93 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Evalúa sin calcular gradientes.
  3. **Opción múltiple** (3 opciones): Entrenamiento 99 de acierto y validación 60. ¿Qué indica?
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Parada temprana: lee las pérdidas de validación y muestra el número de la mejor época (la primera es 1).
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: confusiones. Lee etiquetas reales y predichas; muestra el error más repetido como 0->O y cuántas veces.

#### Python · lección 63: Leer líneas completas: CRNN y CTC

- Identificador y archivo: `python-63` · `assets/content/python/leccion-63.json`
- Qué enseña: CRNN, CTC y decodificación.
- Retoma de antes: Redes (lecciones 61 y 62) y cadenas.
- Teoría: 119 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Crea la LSTM y la pérdida.
  3. **Opción múltiple** (3 opciones): ¿Para qué sirve el símbolo en blanco de CTC?
  4. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Escribe el decodificador CTC: lee la secuencia y muestra el texto.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: elige en cada columna el símbolo de mayor puntaje y decodifica. Lee el vocabulario (ej: -ab) y 3 líneas de puntajes.

#### Python · lección 64: Entrenar tu modelo de líneas

- Identificador y archivo: `python-64` · `assets/content/python/leccion-64.json`
- Qué enseña: Preentrenar, afinar, congelar capas y puntos de control.
- Retoma de antes: CTC (lección 63) y CER (lección 53).
- Teoría: 94 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Qué es afinar un modelo?
  2. **Completar** (3 huecos, 6 fichas): Congela una capa.
  3. **Ordenar líneas** (5 líneas): Ordena para guardar un tensor y volver a cargarlo.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Rellena anchos: lee los anchos de un lote y muestra cuánto hay que añadir a cada uno para igualar al mayor.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: lee el CER de cada época. Cada vez que mejore muestra Guardado época n; al final, el mejor CER.

#### Python · lección 65: Campos de cédula y RIF

- Identificador y archivo: `python-65` · `assets/content/python/leccion-65.json`
- Qué enseña: Recortar zonas fijas y validar con expresiones regulares.
- Retoma de antes: PIL, cadenas y tu modelo de líneas (lección 64).
- Teoría: 102 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Recorta la mitad izquierda de la imagen.
  3. **Opción múltiple** (3 opciones): Un número cumple el formato de cédula. ¿Qué garantiza eso?
  4. **Escribir código** (1 soluciones aceptadas, 4 ejemplos): Lee un texto y muestra Válido si es una cédula: V o E, guion opcional y de 6 a 9 dígitos. Si no, Inválido.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: corrige errores típicos del OCR en el número: tras la letra y el guion, cambia O por 0, I y l por 1, S por 5. Lee y muestra el resultado.

#### Python · lección 66: Comparar y elegir el OCR

- Identificador y archivo: `python-66` · `assets/content/python/leccion-66.json`
- Qué enseña: Criterios para comparar motores y elegir por caso.
- Retoma de antes: CER, lotes y campos (lecciones 53 a 65).
- Teoría: 101 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): Para elegir motor se debe usar…
  2. **Completar** (3 huecos, 6 fichas): Mide cuánto tarda una tarea.
  3. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee 3 líneas "motor cer" y muestra el motor con menor CER.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: para cada tipo de documento elige el menor CER. Lee líneas "tipo motor cer" hasta fin y muestra tipo: motor.

#### Python · lección 67: Buscar en el texto guardado

- Identificador y archivo: `python-67` · `assets/content/python/leccion-67.json`
- Qué enseña: Búsqueda por palabras y por similitud.
- Retoma de antes: Embeddings (lección 46), conjuntos y SQLite.
- Teoría: 95 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Quita las tildes.
  3. **Opción múltiple** (3 opciones): ¿Qué permite la búsqueda con embeddings?
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Lee 3 textos y una palabra; muestra los números (desde 1) de los que la contienen, o Nada.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: ordena por relevancia. Lee la consulta y 3 textos; muestra los textos con alguna palabra en común, del que más comparte al que menos.

#### Python · lección 68: Preguntar a un LLM sobre tus documentos

- Identificador y archivo: `python-68` · `assets/content/python/leccion-68.json`
- Qué enseña: RAG: trocear, recuperar, armar la instrucción y verificar.
- Retoma de antes: Búsqueda (lección 67) y LLM (bloque F).
- Teoría: 118 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Qué hace primero un sistema RAG al recibir una pregunta?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  3. **Completar** (3 huecos, 6 fichas): Arma el contexto numerado.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Trocea: lee un texto y un tamaño, y muestra cada fragmento en una línea.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: lee la pregunta y 3 fragmentos. Si alguno comparte palabras, muestra Contexto: (el mejor); si no, No lo sé.

#### Python · lección 69: Interfaz final: el asistente completo

- Identificador y archivo: `python-69` · `assets/content/python/leccion-69.json`
- Qué enseña: Integrar extracción, almacén, búsqueda, preguntas e interfaz.
- Retoma de antes: Todo el curso: módulos, SQLite, OCR, búsqueda y Tkinter.
- Teoría: 100 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Por qué procesar los archivos en un hilo aparte?
  2. **Completar** (3 huecos, 6 fichas): Completa la elección de archivos (se ejecuta en una computadora).
  3. **Ordenar líneas** (5 líneas): Ordena el flujo: extraer, guardar y buscar.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Escribe extraer(nombre): txt y pdf devuelven Texto directo; png y jpg, OCR; otro, No soportado. Lee 2 nombres.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Proyecto: lee órdenes hasta salir: "add nombre texto", "buscar palabra" (muestra los nombres que la contienen o Nada) y "total".

### PHP

#### PHP · lección 1: Qué es PHP y cómo se ejecuta

- Identificador y archivo: `php-01` · `assets/content/php/leccion-01.json`
- Qué enseña: Qué es PHP y dónde se ejecuta, la etiqueta `<?php`, `echo`, el `;`, los comentarios y los saltos de línea `\n`; cómo se ejecuta un archivo (`php archivo.php` y `php -S`).
- Retoma de antes: Nada nuevo que retomar: es la primera lección. Se apoya en lo aprendido de Python (imprimir, comentarios).
- Teoría: 494 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (3 opciones): ¿Dónde se ejecuta el código PHP de una página web?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  3. **Completar** (3 huecos, 6 fichas): Escribe un comentario y luego muestra el saludo.
  4. **Ordenar líneas** (4 líneas): Ordena la cuenta regresiva.
  5. **Escribir código** (5 soluciones aceptadas, 1 ejemplos): Escribe un programa que muestre estas dos líneas: Hola, mundo y Soy PHP.

#### PHP · lección 2: Variables y tipos

- Identificador y archivo: `php-02` · `assets/content/php/leccion-02.json`
- Qué enseña: Variables con `$`, los tipos `string`, `int`, `float`, `bool` y `null`, `var_dump` y `gettype`, nombres válidos (camelCase), constantes con `const` y los errores `Undefined variable` y `Undefined constant`.
- Retoma de antes: `echo`, el `;` y los saltos de línea (lección 1). Variables y tipos de Python, que aquí se comparan.
- Teoría: 492 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué muestra este programa?
  2. **Completar** (2 huecos, 5 fichas): Guarda la edad en una variable y muestra su tipo y valor.
  3. **Ordenar líneas** (4 líneas): Ordena el cálculo: cada línea usa la anterior.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería guardar el nombre y mostrarlo, pero da un error. Arréglalo.
  5. **Escribir código** (3 soluciones aceptadas, 1 ejemplos): Reto: guarda $producto con el texto Lápiz, $precio con 1.5 y $cantidad con 4. Muestra el producto en una línea y, con var_dump, el precio y la cantidad.

#### PHP · lección 3: Texto: comillas, interpolación y concatenación

- Identificador y archivo: `php-03` · `assets/content/php/leccion-03.json`
- Qué enseña: Comillas dobles y simples, interpolación (`$x` y `{$x}`), caracteres especiales, concatenación con `.` y `.=`, `strlen`, `mb_strlen`, `strtoupper`, `mb_strtoupper`, `ucfirst`, `str_repeat` y heredoc.
- Retoma de antes: Variables y tipos (lección 2) y `echo` con saltos de línea (lección 1).
- Teoría: 454 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Une el saludo, un espacio y el nombre para mostrar Hola Eva.
  3. **Ordenar líneas** (4 líneas): Arma la frase paso a paso y muéstrala.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería mostrar Hola Eva, pero da un error. Arréglalo.
  5. **Escribir código** (3 soluciones aceptadas, 1 ejemplos): Reto: con $palabra = "programar", muestra la palabra en mayúsculas y cuántas letras tiene, así: PROGRAMAR tiene 9 letras

#### PHP · lección 4: Pedir datos y convertir tipos

- Identificador y archivo: `php-04` · `assets/content/php/leccion-04.json`
- Qué enseña: `fgets(STDIN)` y `trim()`, que lo leído llega como texto, casts `(int)`, `(float)`, `(string)`, `(bool)`, `is_numeric()` y los casos raros de la conversión.
- Retoma de antes: Variables y tipos (lección 2), concatenación con `.` (lección 3) y mostrar con `echo` (lección 1).
- Teoría: 501 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Si la persona escribe « Ana » (con dos espacios antes y uno después), ¿qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Lee la edad, conviértela a entero y muéstrala en una frase.
  3. **Ordenar líneas** (4 líneas): Ordena el programa que lee dos números y muestra su resta.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Este programa debería mostrar Hola, Ana! en una sola línea, pero el signo de cierre sale en otra. Arréglalo.
  5. **Escribir código** (2 soluciones aceptadas, 3 ejemplos): Reto: lee dos notas (pueden tener decimales) y muestra su promedio.

#### PHP · lección 5: Operadores

- Identificador y archivo: `php-05` · `assets/content/php/leccion-05.json`
- Qué enseña: Operadores aritméticos (`+ - * / % **`, `intdiv`), atajos (`+=`, `++`), comparación (`==` frente a `===`, `<=>`), lógicos (`&& || !`), `??`, la prioridad y los errores de división entre cero.
- Retoma de antes: Leer con `fgets` y convertir con `(int)` y `(float)` (lección 4), variables (2) y concatenación (3).
- Teoría: 595 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Calcula el promedio de dos números enteros.
  3. **Ordenar líneas** (5 líneas): Reparte caramelos: ordena el programa. Lee el total y cuántas personas son, y muestra cuánto toca a cada una y cuántos sobran.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Este programa debería mostrar el promedio de dos números, pero el resultado es otro. Arréglalo.
  5. **Escribir código** (3 soluciones aceptadas, 4 ejemplos): Reto: lee un año y muestra con var_dump si es bisiesto. Un año es bisiesto si es divisible entre 4 y, además, no lo es entre 100, salvo que sí lo sea entre 400.

#### PHP · lección 6: Condicionales: if, elseif y else

- Identificador y archivo: `php-06` · `assets/content/php/leccion-06.json`
- Qué enseña: `if`, `elseif`, `else` con paréntesis y llaves, el orden de evaluación, qué valores son «falsos», el operador ternario `? :` y el error de `=` en lugar de `===`.
- Retoma de antes: Comparaciones y operadores lógicos (lección 5), leer y convertir con `fgets`, `trim` y `(int)` (lección 4) y `echo` con variables (lecciones 1 a 3).
- Teoría: 521 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Si la persona escribe 12, ¿qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Muestra Mayor si la edad es 18 o más, y Menor en caso contrario.
  3. **Ordenar líneas** (5 líneas): Ordena el programa: si el número es par muestra «par » y, en todos los casos, al final muestra «fin».
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Este programa debería mostrar si el número es 10 o no, pero con el 7 dice «es diez». Arréglalo.
  5. **Escribir código** (2 soluciones aceptadas, 6 ejemplos): Reto: entrada del cine. Menores de 5 años no pagan (0); de 5 a 17 pagan 8; de 18 a 59 pagan 15; de 60 en adelante pagan 10. Lee la edad y muestra: Precio: N

#### PHP · lección 7: match y switch: elegir entre muchas opciones

- Identificador y archivo: `php-07` · `assets/content/php/leccion-07.json`
- Qué enseña: `switch` con `case`, `default` y `break` (y la caída al caso siguiente), `match` como expresión con comparación estricta, `match (true)` para rangos y `UnhandledMatchError`.
- Retoma de antes: Condicionales y el ternario (lección 6), comparación `==` frente a `===` (lección 5) y lectura de datos (lección 4).
- Teoría: 498 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Devuelve un mensaje según el color del semáforo.
  3. **Ordenar líneas** (6 líneas): Ordena el programa: lee un número y escribe el día con un switch.
  4. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Este programa debería mostrar solo Lunes cuando se escribe 1, pero muestra más. Arréglalo.
  5. **Escribir código** (2 soluciones aceptadas, 7 ejemplos): Reto: calculadora. Lee un número, una operación (+, -, * o /) y otro número, y muestra el resultado. Si se divide entre cero muestra: No se puede dividir entre cero. Si la operación no es una de las cuatro muestra: Operación inválida

#### PHP · lección 8: Ciclos while y do-while

- Identificador y archivo: `php-08` · `assets/content/php/leccion-08.json`
- Qué enseña: `while` y `do-while`, el patrón preparar, condición y actualizar, contadores y acumuladores, el centinela, los ciclos infinitos y los errores de «uno de más o de menos».
- Retoma de antes: Condiciones con comparaciones y `&&`/`||` (lecciones 5 y 6), `intdiv` (lección 5) y lectura con `fgets` (lección 4).
- Teoría: 567 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Haz una cuenta regresiva: 3 2 1.
  3. **Ordenar líneas** (6 líneas): Ordena la cuenta regresiva: debe terminar con ¡Fin!
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería mostrar 1 2 3 4 5, pero se detiene en 4. Arréglalo.
  5. **Escribir código** (2 soluciones aceptadas, 5 ejemplos): Reto: lee un número entero (0 o mayor) y muestra cuántos dígitos tiene. El 0 tiene 1 dígito.

#### PHP · lección 9: El ciclo for, break y continue

- Identificador y archivo: `php-09` · `assets/content/php/leccion-09.json`
- Qué enseña: `for` (inicio, condición y cambio), equivalencia con `while` y con `range` de Python, `break`, `continue`, las banderas booleanas y la prueba de números primos.
- Retoma de antes: `while` y los patrones contador y acumulador (lección 8), el ternario (lección 6) y el resto `%` (lección 5).
- Teoría: 554 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Muestra los cuadrados de 1 a 5.
  3. **Ordenar líneas** (5 líneas): Ordena el programa que suma los números del 1 al 4.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería mostrar los números del 1 al 10 salvo los múltiplos de 3, pero se detiene en el 2. Arréglalo.
  5. **Escribir código** (2 soluciones aceptadas, 7 ejemplos): Reto: lee un número y muestra primo si lo es, o no primo si no lo es. Recuerda que el 1 y los menores no son primos.

#### PHP · lección 10: Ciclos anidados y patrones comunes

- Identificador y archivo: `php-10` · `assets/content/php/leccion-10.json`
- Qué enseña: Ciclos anidados (y cuántas veces se ejecuta el de adentro), dibujos con `str_repeat`, los patrones contador, acumulador, máximo, bandera y centinela, y `break 2`.
- Retoma de antes: `for` con `break` y `continue` (lección 9), `while` e `intdiv` (lección 8) y las condiciones con `&&` y `||` (lecciones 5 y 6).
- Teoría: 607 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Dibuja un triángulo de # con tres filas.
  3. **Ordenar líneas** (6 líneas): Ordena el programa que lee tres números y muestra el mayor.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería mostrar una tabla de multiplicar de 3 filas y 3 columnas, pero todo sale en una sola línea. Arréglalo.
  5. **Escribir código** (2 soluciones aceptadas, 5 ejemplos): Reto: lee un número N y muestra cuántos números de 1 a N contienen al menos un dígito 7 (por ejemplo 7, 17, 70 o 77).

#### PHP · lección 11: Arreglos indexados

- Identificador y archivo: `php-11` · `assets/content/php/leccion-11.json`
- Qué enseña: Arreglos indexados: crear con `[ ]`, leer y cambiar con `$a[i]`, agregar con `$a[]`, `count`, `implode`, `explode`, `range`, `end`, `print_r`, recorrerlos con `for` y el aviso `Undefined array key`.
- Retoma de antes: Variables y tipos (lección 2), `for` (lección 9) y leer números con `fgets` y `(int)` (lección 4).
- Teoría: 509 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (4 huecos, 7 fichas): Crea una lista con dos colores, agrega uno más y muestra cuántos hay.
  3. **Ordenar líneas** (4 líneas): Ordena el programa: crea el arreglo, agrega un número y suma los tres.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería mostrar los tres días, pero también da un aviso al final. Arréglalo.
  5. **Escribir código** (2 soluciones aceptadas, 3 ejemplos): Reto: lee un número N y después N números. Muestra los números en orden inverso, separados por un espacio.

#### PHP · lección 12: foreach: recorrer arreglos

- Identificador y archivo: `php-12` · `assets/content/php/leccion-12.json`
- Qué enseña: `foreach` con valor y con clave (`$i => $x`), que la variable del `foreach` es una copia, los patrones suma, promedio y máximo con arreglos, `str_split` y cuándo elegir `for`, `foreach` o `while`.
- Retoma de antes: Arreglos indexados (lección 11), los patrones contador, acumulador y máximo (lección 10) y `break`/`continue` (lección 9).
- Teoría: 563 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Suma los precios de la lista.
  3. **Ordenar líneas** (5 líneas): Ordena el programa que suma los números de la lista.
  4. **Escribir código** (2 soluciones aceptadas, 1 ejemplos): Este programa debería duplicar cada número del arreglo, pero lo muestra sin cambios. Arréglalo.
  5. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Reto: lee N y después N números. Muestra cuántos de ellos son mayores que el promedio.

#### PHP · lección 13: Arreglos asociativos

- Identificador y archivo: `php-13` · `assets/content/php/leccion-13.json`
- Qué enseña: Arreglos asociativos (`clave => valor`), leer y cambiar con `$a["clave"]`, `foreach` con `$clave => $valor`, `isset`, `array_key_exists`, `??`, `array_keys`, `array_values`, `unset`, el patrón de contar frecuencias y el aviso `Undefined array key`.
- Retoma de antes: Arreglos indexados y `explode` (lección 11), `foreach` (lección 12) y el operador `??` (lección 5).
- Teoría: 513 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Muestra cada persona con su edad.
  3. **Ordenar líneas** (4 líneas): Ordena el programa del inventario: se venden 2 panes, y se compra leche en doble cantidad que el pan que queda. Muestra el total de unidades.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Este programa debería decir el precio de un producto, o «no existe» si no está en la lista, pero da un aviso con «queso». Arréglalo.
  5. **Escribir código** (2 soluciones aceptadas, 3 ejemplos): Reto: lee una línea de palabras separadas por espacios y muestra cuántas veces aparece cada una, en el orden en que aparecen por primera vez, con el formato palabra: veces (una por línea).

#### PHP · lección 14: Arreglos de arreglos

- Identificador y archivo: `php-14` · `assets/content/php/leccion-14.json`
- Qué enseña: Arreglos dentro de arreglos: matrices (`$m[fila][columna]`), listas de registros (`$lista[i]["campo"]`), `foreach` anidados, `array_column`, `array_sum` (adelanto) y la interpolación `{$a['campo']}`.
- Retoma de antes: Arreglos asociativos (lección 13), `foreach` (lección 12), ciclos anidados (lección 10) y `explode` (lección 11).
- Teoría: 532 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Muestra el nombre de cada alumno.
  3. **Ordenar líneas** (5 líneas): Ordena el programa que suma todos los números de la matriz.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería mostrar el número de la segunda fila y tercera columna, pero da un aviso. Arréglalo.
  5. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Reto: lee N y después N líneas con el formato nombre nota (por ejemplo: Ana 15). Muestra el nombre y la nota de quien tiene la nota más alta, como: Ana (15). No habrá empates.

#### PHP · lección 15: Agregar, quitar y buscar en arreglos

- Identificador y archivo: `php-15` · `assets/content/php/leccion-15.json`
- Qué enseña: `array_push`, `array_pop`, `array_shift`, `array_unshift`, `unset` y `array_values`, `in_array` (con `true`), `array_search` y su trampa con la posición 0, `array_sum`, `max`, `min` y `array_unique`.
- Retoma de antes: Arreglos indexados y asociativos (lecciones 11 y 13), `foreach` (lección 12), la comparación estricta `===` (lección 5) y el ternario/`if` (lección 6).
- Teoría: 480 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Muestra si el pan está en la lista de compras.
  3. **Ordenar líneas** (4 líneas): Ordena el programa: primero sale el primero de la cola y después Eva se pone al principio. Muestra la cola.
  4. **Escribir código** (2 soluciones aceptadas, 1 ejemplos): Este programa debería decir si Ana está en la lista, pero dice «no está» aunque es el primer nombre. Arréglalo.
  5. **Escribir código** (2 soluciones aceptadas, 3 ejemplos): Reto: lee N, después N nombres (uno por línea) y por último el nombre a buscar. Muestra su posición contando desde 1, o no está si no aparece.

#### PHP · lección 16: Ordenar, cortar y unir arreglos

- Identificador y archivo: `php-16` · `assets/content/php/leccion-16.json`
- Qué enseña: Ordenar con `sort`, `rsort`, `asort`, `arsort`, `ksort` (y que devuelven `true`), cortar con `array_slice`, `array_reverse`, unir con `array_merge` y con `...`, y combinar funciones para obtener los tres mayores.
- Retoma de antes: Arreglos y sus funciones de búsqueda y resumen (lección 15), asociativos (lección 13) y `implode`/`explode` (lección 11).
- Teoría: 550 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Muestra los números de mayor a menor.
  3. **Ordenar líneas** (4 líneas): Ordena el programa que muestra los dos primeros de la lista ya ordenada de menor a mayor.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería mostrar los números ordenados, pero muestra 1. Arréglalo.
  5. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Reto: lee N y después N notas. Muestra las 3 mejores, de mayor a menor, separadas por un espacio. Si hay menos de 3 notas, muestra todas.

#### PHP · lección 17: Funciones: parámetros y return

- Identificador y archivo: `php-17` · `assets/content/php/leccion-17.json`
- Qué enseña: Definir funciones con `function`, parámetros y argumentos, `return` (y varios `return`), que sin `return` se devuelve `null`, usar funciones antes de definirlas y los errores `ArgumentCountError` y `Call to undefined function`.
- Retoma de antes: Ciclos `for` y `while` (lecciones 8 y 9), condicionales (lección 6) y los patrones acumulador y contador (lección 10).
- Teoría: 601 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Escribe una función que devuelva el cuadrado de un número.
  3. **Ordenar líneas** (4 líneas): Ordena las líneas de la función triple para que triple(5) devuelva 15.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Esta función debería devolver la suma, pero el programa no muestra nada. Arréglala.
  5. **Escribir código** (2 soluciones aceptadas, 4 ejemplos): Reto: escribe una función factorial($n) que devuelva el factorial de n (n! = 1 × 2 × … × n, y 0! = 1). Lee un número y muestra su factorial.

#### PHP · lección 18: Tipos en funciones: strict_types, null y tipos unión

- Identificador y archivo: `php-18` · `assets/content/php/leccion-18.json`
- Qué enseña: Tipos de parámetros y de retorno (`int`, `float`, `string`, `bool`, `array`, `mixed`, `void`), `?tipo` y tipos unión `a|b`, conversión silenciosa frente a `declare(strict_types=1);` y el error `TypeError`.
- Retoma de antes: Funciones, parámetros y `return` (lección 17), conversión de tipos con `(int)` (lección 4) y el ternario (lección 6).
- Teoría: 609 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): Con el código en modo normal (sin strict_types), ¿qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Declara los tipos: dos enteros que entran y un decimal que sale.
  3. **Ordenar líneas** (4 líneas): Ordena la función para que doble(4) devuelva 8. Recuerda dónde va declare(strict_types=1);
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Este programa usa strict_types y falla con un error de tipo al leer el número. Arréglalo.
  5. **Escribir código** (2 soluciones aceptadas, 3 ejemplos): Reto: escribe una función descripcion(?int $edad): string que devuelva «N años» si hay edad, o «edad desconocida» si es null. Lee una línea: si está vacía, la edad es null; si no, es ese número. Muestra el resultado de la función.

#### PHP · lección 19: Valores por defecto, argumentos con nombre y variádicas

- Identificador y archivo: `php-19` · `assets/content/php/leccion-19.json`
- Qué enseña: Valores por defecto, argumentos con nombre, funciones variádicas (`...$args`), el operador `...` al llamar, devolver varios valores con un arreglo y desestructurar con `[$a, $b] = ...`.
- Retoma de antes: Funciones y tipos (lecciones 17 y 18), el operador `...` con arreglos (lección 16) y `array_sum`, `min` y `max` (lección 15).
- Teoría: 595 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Haz que el saludo sea opcional y llámalo con el nombre del parámetro.
  3. **Ordenar líneas** (4 líneas): Ordena la función precio para que precio(100) devuelva 118.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Esta función debería sumar todos los números que reciba, pero da un error con tres argumentos. Arréglala.
  5. **Escribir código** (2 soluciones aceptadas, 3 ejemplos): Reto: escribe una función promedio(float ...$notas): float y úsala con las notas que se lean. La primera línea de la entrada es N y luego vienen N notas. Muestra el promedio redondeado a 1 decimal con round(…, 1).

#### PHP · lección 20: Alcance de las variables, static y referencias

- Identificador y archivo: `php-20` · `assets/content/php/leccion-20.json`
- Qué enseña: Alcance local de las variables, por qué no se ve afuera lo de adentro, pasar lo necesario por parámetro, `global` (y por qué evitarlo), `static`, paso por referencia con `&` y la trampa del `foreach` por referencia.
- Retoma de antes: Funciones, parámetros y `return` (lecciones 17 a 19), que el `foreach` trabaja con copias (lección 12) y los arreglos (lecciones 11 a 16).
- Teoría: 644 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Haz que la función cambie la variable original, no una copia.
  3. **Ordenar líneas** (5 líneas): Ordena la función para que el contador recuerde su valor entre llamadas. Después se llama tres veces y se muestra la última.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Esta función debería decir si un número supera el límite, pero da un aviso de variable no definida. Arréglala pasando el límite como parámetro.
  5. **Escribir código** (2 soluciones aceptadas, 3 ejemplos): Reto: escribe una función intercambiar(&$a, &$b) que cambie los valores de dos variables. Lee dos números, intercámbialos y muestra: primero segundo (con un espacio).

#### PHP · lección 21: Funciones anónimas, funciones flecha y callbacks

- Identificador y archivo: `php-21` · `assets/content/php/leccion-21.json`
- Qué enseña: Funciones anónimas, `use`, funciones flecha `fn`, `callable`, callbacks con nombre de función como texto y con `strlen(...)`, funciones que devuelven funciones, `call_user_func` y `call_user_func_array`.
- Retoma de antes: Funciones, tipos y argumentos (lecciones 17 a 19), alcance de las variables (lección 20) y arreglos (lecciones 11 a 16).
- Teoría: 603 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Crea una función flecha que sume 5 y úsala.
  3. **Ordenar líneas** (4 líneas): Ordena la función multiplicador para que multiplicador(3) devuelva una función que multiplica por 3 (con ella, el 4 da 12).
  4. **Escribir código** (2 soluciones aceptadas, 1 ejemplos): Esta función anónima debería sumar el IVA, pero da un aviso de variable no definida. Arréglala.
  5. **Escribir código** (2 soluciones aceptadas, 3 ejemplos): Reto: escribe una función aplicarDosVeces(callable $f, int $x): int que aplique f dos veces (f(f(x))). Lee x y muestra el resultado de aplicarle la función «multiplicar por 3» dos veces.

#### PHP · lección 22: array_map, array_filter, array_reduce y usort

- Identificador y archivo: `php-22` · `assets/content/php/leccion-22.json`
- Qué enseña: `array_map`, `array_filter` (y que conserva las claves), `array_reduce`, `usort` con `<=>` y `strcmp`, `array_column` y cuándo conviene un `foreach` en lugar de estas funciones.
- Retoma de antes: Funciones anónimas y flecha (lección 21), listas de registros (lección 14) y `sort`, `array_values` y `array_sum` (lecciones 15 y 16).
- Teoría: 682 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Calcula la suma de los cuadrados.
  3. **Ordenar líneas** (4 líneas): Ordena el programa: filtra los mayores de 10, duplícalos y muestra el resultado.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería ordenar los números de mayor a menor con usort, pero salen de menor a mayor. Arréglalo.
  5. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Reto: lee N y luego N líneas con el formato nombre nota. Muestra los nombres de los alumnos con nota 14 o más, ordenados por nota de mayor a menor, separados por coma. Si nadie aprueba, muestra: nadie

#### PHP · lección 23: Recursión

- Identificador y archivo: `php-23` · `assets/content/php/leccion-23.json`
- Qué enseña: Recursión: caso base y caso recursivo, la pila de llamadas, factorial, suma de dígitos, invertir un texto, Fibonacci (y por qué es lento), aplanar arreglos anidados y cuándo preferir un ciclo.
- Retoma de antes: Funciones con tipos y `return` (lecciones 17 y 18), `substr` y los índices de un texto (lección 3), condicionales (lección 6) y arreglos anidados (lección 14).
- Teoría: 708 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Escribe la potencia de forma recursiva: base elevada a exp.
  3. **Ordenar líneas** (5 líneas): Ordena la cuenta regresiva recursiva. Llámala con 3 para que muestre 3 2 1.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Esta función debería calcular la suma de 1 a n de forma recursiva, pero nunca termina. Arréglala.
  5. **Escribir código** (2 soluciones aceptadas, 5 ejemplos): Reto: escribe una función recursiva esPalindromo(string $t): bool que diga si un texto se lee igual al derecho y al revés (sin usar strrev). Lee una palabra (en minúsculas y sin espacios) y muestra sí o no.

#### PHP · lección 24: Cadenas a fondo

- Identificador y archivo: `php-24` · `assets/content/php/leccion-24.json`
- Qué enseña: `trim`, `substr`, `str_replace`, cambio de mayúsculas, `str_contains`/`str_starts_with`/`str_ends_with`, `strpos` y su trampa con el 0, `str_pad`, `strrev`, las funciones `mb_` para tildes, `ord`/`chr`, `str_split`, `explode` con límite y `wordwrap`.
- Retoma de antes: Texto, comillas y concatenación (lección 3), `explode`/`implode` (lección 11) y la trampa del 0 con `array_search` (lección 15).
- Teoría: 614 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Muestra sí si el texto contiene la palabra PHP.
  3. **Ordenar líneas** (4 líneas): Ordena el programa: quita los espacios, se queda con las dos primeras letras y las muestra en mayúsculas junto con su cantidad.
  4. **Escribir código** (2 soluciones aceptadas, 1 ejemplos): Este programa debería decir «está» si el texto empieza con la letra h, pero dice «no está». Arréglalo.
  5. **Escribir código** (2 soluciones aceptadas, 4 ejemplos): Reto: cifrado César. Lee un número N (el desplazamiento) y una palabra en minúsculas sin tildes ni espacios. Muestra la palabra con cada letra desplazada N lugares en el abecedario (después de la z vuelve a la a).

#### PHP · lección 25: Dar formato: sprintf, printf y number_format

- Identificador y archivo: `php-25` · `assets/content/php/leccion-25.json`
- Qué enseña: `sprintf`, `printf` y sus marcas (`%s`, `%d`, `%f`, `%x`, `%b`, ancho, relleno, alineación y posiciones `%1$s`), `number_format`, `round`, `floor`, `ceil` y el error de argumentos insuficientes.
- Retoma de antes: Cadenas (lección 24), decimales y su imprecisión (lecciones 2 y 5) y leer listas de registros con `explode` (lecciones 11 y 14).
- Teoría: 587 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Muestra el precio con dos decimales y separador de miles en formato español.
  3. **Ordenar líneas** (4 líneas): Ordena el programa: se compran 3 unidades, se suma un recargo de 0.03 y se muestra el total con dos decimales.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería mostrar el número con ceros a la izquierda hasta 4 cifras (0042), pero muestra 42. Arréglalo.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: recibo. Lee N y después N líneas con el formato producto cantidad precio (por ejemplo: Pan 3 1.5). Muestra cada línea como el producto alineado a la izquierda en 10 posiciones, la cantidad en 3 posiciones y el subtotal con 2 decimales en 8 posiciones, y al final una línea TOTAL con el total con 2 decimales en 8 posiciones, así: Pan 3 4.50

#### PHP · lección 26: Expresiones regulares básicas

- Identificador y archivo: `php-26` · `assets/content/php/leccion-26.json`
- Qué enseña: Expresiones regulares: delimitadores, `\d`, `\w`, `\s`, clases `[ ]`, cuantificadores, `^` y `$`, grupos y grupos con nombre, la opción `i`, `preg_match`, `preg_match_all`, `preg_replace`, `preg_split` y `filter_var` para validar correos y enteros.
- Retoma de antes: Funciones de texto (lección 24), arreglos y `array_sum` (lecciones 11 y 15) y condicionales y ternario (lección 6).
- Teoría: 608 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Comprueba que el texto sean exactamente 5 dígitos.
  3. **Ordenar líneas** (4 líneas): Ordena el programa: cuenta los números de la frase y muestra su suma.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería rechazar «ab12cd» como código de 2 dígitos, pero lo acepta. Arréglalo.
  5. **Escribir código** (2 soluciones aceptadas, 4 ejemplos): Reto: lee una línea de texto y muestra la suma de todos los números enteros que aparezcan en ella (0 si no hay ninguno).

#### PHP · lección 27: Fechas y horas con DateTime

- Identificador y archivo: `php-27` · `assets/content/php/leccion-27.json`
- Qué enseña: `DateTime` y `DateTimeImmutable`, `format` y sus letras, `modify`, `add` con `DateInterval`, `diff` (`days`, `y`, `m`, `invert`), comparar fechas, `checkdate`, timestamps con `strtotime`, `mktime` y `date`, la zona horaria y los errores de fechas mal escritas.
- Retoma de antes: Funciones y retornos (lecciones 17 a 19), `printf`/`sprintf` y formatos (lección 25) y ordenar con `usort` (lección 22).
- Teoría: 713 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Muestra la fecha en el formato día/mes/año.
  3. **Ordenar líneas** (4 líneas): Ordena el programa: crea una fecha, calcula otra 30 días después y muestra cuántos días hay entre las dos.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería decir si el 29 de febrero de 2026 existe, pero lanza un error. Arréglalo usando checkdate.
  5. **Escribir código** (2 soluciones aceptadas, 4 ejemplos): Reto: edad. Lee la fecha de nacimiento y la fecha de hoy (las dos con el formato AAAA-MM-DD) y muestra la edad en años cumplidos.

#### PHP · lección 28: Archivos de texto

- Identificador y archivo: `php-28` · `assets/content/php/leccion-28.json`
- Qué enseña: `file_put_contents` (con `FILE_APPEND`), `file_get_contents`, `file` con `FILE_IGNORE_NEW_LINES`, `file_exists`, `filesize`, `unlink`, `fopen`/`fgets`/`fwrite`/`fclose` y sus modos, `__DIR__` y el aviso `Failed to open stream`.
- Retoma de antes: Leer con `fgets(STDIN)` (lección 4), `while` (lección 8), arreglos y `count` (lección 11) y la comparación estricta `!== false` (lecciones 15 y 24).
- Teoría: 609 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Agrega una línea al final del archivo sin borrar lo anterior.
  3. **Ordenar líneas** (3 líneas): Ordena el programa: crea el archivo con «uno», agrega «dos» y muestra el contenido.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería guardar las dos líneas a y b, pero el archivo solo tiene b. Arréglalo.
  5. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Reto: lee N y luego N nombres. Guárdalos en un archivo (uno por línea), léelos de vuelta del archivo y muestra cuántos hay y cuál es el más largo (si hay empate, el primero), así: 3 Eva

#### PHP · lección 29: JSON

- Identificador y archivo: `php-29` · `assets/content/php/leccion-29.json`
- Qué enseña: Qué es JSON, `json_encode` y `json_decode` (con y sin `true`), cuándo sale lista y cuándo objeto, `JSON_UNESCAPED_UNICODE`, `JSON_UNESCAPED_SLASHES`, `JSON_PRETTY_PRINT`, `json_last_error_msg` y guardar datos en un archivo `.json`.
- Retoma de antes: Arreglos asociativos y de arreglos (lecciones 13 y 14), archivos de texto (lección 28) y leer listas de registros con `explode` (lección 14).
- Teoría: 621 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Convierte el texto JSON en un arreglo y muestra el nombre.
  3. **Ordenar líneas** (4 líneas): Ordena el programa: crea la lista, conviértela a JSON, léela de vuelta y muestra el segundo elemento.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería mostrar el nombre del JSON, pero da un error al usarlo como arreglo. Arréglalo.
  5. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Reto: lee N y luego N líneas con el formato nombre edad. Muestra la lista como JSON: un arreglo de objetos con las claves nombre (texto) y edad (número), en una sola línea y sin escapar las tildes.

#### PHP · lección 30: CSV y carpetas

- Identificador y archivo: `php-30` · `assets/content/php/leccion-30.json`
- Qué enseña: El formato CSV y sus comillas, `fputcsv`, `fgetcsv`, `str_getcsv`, `array_combine`, y manejo de carpetas y rutas con `mkdir`, `scandir`, `glob`, `is_dir`, `is_file`, `basename`, `dirname`, `pathinfo`, `rename`, `copy`, `unlink` y `rmdir`.
- Retoma de antes: Archivos de texto y `fopen`/`fgets` (lección 28), JSON y arreglos de registros (lecciones 14 y 29) y arreglos asociativos para sumar por categoría (lección 13).
- Teoría: 630 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Convierte cada fila del CSV en un registro con la cabecera como claves.
  3. **Ordenar líneas** (4 líneas): Ordena el programa: crea una carpeta, guarda un archivo y muestra su nombre con el comando que lista la carpeta.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería leer la línea CSV y mostrar el nombre completo (Luis, el grande), pero lo parte. Arréglalo.
  5. **Escribir código** (2 soluciones aceptadas, 3 ejemplos): Reto: lee líneas de entrada hasta el final, con el formato categoria,monto (la primera línea es la cabecera). Muestra el total de cada categoría, en el orden en que aparecen por primera vez, con el formato categoria: total.

#### PHP · lección 31: PHP dentro de HTML y el servidor integrado

- Identificador y archivo: `php-31` · `assets/content/php/leccion-31.json`
- Qué enseña: Cómo se ejecuta PHP en un servidor, `php -S`, mezclar PHP y HTML, `<?= ?>`, la sintaxis alternativa (`foreach:`/`endforeach;`, `if:`/`endif;`), `$_SERVER["REQUEST_METHOD"]` y `REQUEST_URI`, `PHP_SAPI`, y cómo se simulan las peticiones en los ejercicios de esta app.
- Retoma de antes: `echo` y el HTML generado (lecciones 1 y 3), `foreach` (lección 12) y las funciones (lección 17).
- Teoría: 787 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Escribe un párrafo con el texto de la variable.
  3. **Ordenar líneas** (5 líneas): Ordena el programa que escribe una lista HTML.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Este programa debería escribir un párrafo bien cerrado (<p>Hola</p>), pero el navegador se confundiría. Arréglalo.
  5. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Reto: lee N y luego N elementos. Muestra una lista HTML: una línea <ul>, una línea <li>…</li> con dos espacios de sangría por elemento, y una línea </ul>. Si N es 0, muestra solo <p>Sin elementos</p>.

#### PHP · lección 32: Formularios con GET

- Identificador y archivo: `php-32` · `assets/content/php/leccion-32.json`
- Qué enseña: Formularios HTML con `method="get"` y `action`, la cadena de consulta, `$_GET` y `??`, que todo llega como texto, `http_build_query`, `parse_str`, `urlencode`, `urldecode`, `parse_url`, cuándo usar GET y la regla de no confiar en lo que llega.
- Retoma de antes: PHP dentro de HTML y `$_SERVER` (lección 31), conversión de tipos (lección 4), el operador `??` (lección 5) y arreglos asociativos (lección 13).
- Teoría: 639 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Construye la dirección de búsqueda con sus parámetros.
  3. **Ordenar líneas** (4 líneas): Ordena el programa: interpreta la cadena de consulta y muestra el nombre y la edad del año siguiente.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Este programa debería saludar por el nombre de la cadena de consulta o a «invitado» si no viene, pero da un aviso cuando falta. Arréglalo.
  5. **Escribir código** (1 soluciones aceptadas, 6 ejemplos): Reto: simula un buscador. Lee una cadena de consulta (puede estar vacía). Si no hay q o está vacía, muestra: Escribe algo para buscar. Si hay, muestra: Buscando X (página N), donde N sale de pag (por defecto 1, y nunca menor que 1).

#### PHP · lección 33: Formularios con POST

- Identificador y archivo: `php-33` · `assets/content/php/leccion-33.json`
- Qué enseña: Formularios con `method="post"`, `$_POST`, el patrón mostrar o procesar con `$_SERVER["REQUEST_METHOD"]`, qué llega con campos de texto, casillas (`name="x[]"`), radios y selects, y por qué POST no es «más seguro» por sí solo.
- Retoma de antes: `$_GET`, `??` y los datos como texto (lección 32), `isset` (lección 13), arreglos (lecciones 11 a 13) y `trim` (lección 4).
- Teoría: 620 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Procesa el formulario solo si el método es POST y limpia el nombre.
  3. **Ordenar líneas** (4 líneas): Ordena el programa: toma el valor enviado (por defecto 0), súmale 1 y muéstralo.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería mostrar si la persona marcó el boletín, pero da un aviso cuando no lo marcó. Arréglalo.
  5. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Reto: simula el formulario de registro. Lee tres líneas: nombre, edad y boletín (la línea del boletín vale si cuando la casilla está marcada y viene vacía cuando no lo está: en ese caso el campo no se envía). Construye $_POST y muestra: Nombre: X | Edad: N | Boletín: sí/no, limpiando espacios del nombre y convirtiendo la edad.

#### PHP · lección 34: Validar datos y escapar la salida

- Identificador y archivo: `php-34` · `assets/content/php/leccion-34.json`
- Qué enseña: La regla de no confiar en el visitante, validar con `filter_var` (enteros con rango, correos, decimales, URL, booleanos), el patrón del arreglo de errores, conservar los valores del formulario, escapar la salida con `htmlspecialchars` (XSS), la función `e()` y `strip_tags`.
- Retoma de antes: Formularios GET y POST (lecciones 32 y 33), `filter_var` (lección 26), funciones con tipos (lecciones 17 y 18) y arreglos asociativos (lección 13).
- Teoría: 712 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Comprueba si el correo es válido.
  3. **Ordenar líneas** (4 líneas): Ordena la función que valida una edad entre 0 y 120 (devuelve true o false).
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Este programa muestra un comentario escrito por el visitante, pero un comentario con etiquetas se interpretaría como HTML. Arréglalo.
  5. **Escribir código** (1 soluciones aceptadas, 5 ejemplos): Reto: lee tres líneas (nombre, correo, edad). Valida: el nombre no puede estar vacío (mensaje: nombre: obligatorio), el correo debe ser válido (correo: inválido) y la edad debe ser un entero entre 0 y 120 (edad: fuera de rango). Muestra un error por línea en ese orden, o ok si no hay ninguno.

#### PHP · lección 35: Redirecciones, cabeceras y códigos HTTP

- Identificador y archivo: `php-35` · `assets/content/php/leccion-35.json`
- Qué enseña: Códigos de estado HTTP (2xx, 3xx, 4xx, 5xx), `header("Location: ...")` con `exit`, `http_response_code`, `Content-Type`, el aviso `headers already sent`, el patrón Post/Redirect/Get con el código 303 y las redirecciones abiertas.
- Retoma de antes: Formularios POST (lección 33), `urlencode` (lección 32), `htmlspecialchars` (lección 34) y `match` (lección 7).
- Teoría: 738 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (1 huecos, 4 fichas): Completa el texto que corresponde a cada código.
  3. **Ordenar líneas** (4 líneas): Ordena la función salir: debe mostrar el mensaje que recibe y después detener el programa. (Se la llama con salir("fin") y a continuación hay otro echo que no debe verse.)
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería enviar la cabecera de tipo de contenido y luego el texto, pero da un aviso de cabeceras ya enviadas. Arréglalo.
  5. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Reto: lee N códigos de estado HTTP (uno por línea) y muestra por cada uno el código y su nombre: 200 OK, 301 Movido, 302 Encontrado, 403 Prohibido, 404 No encontrado, 500 Error del servidor, y desconocido para cualquier otro. Formato: 404 No encontrado

#### PHP · lección 36: Cookies

- Identificador y archivo: `php-36` · `assets/content/php/leccion-36.json`
- Qué enseña: Qué es una cookie y por qué HTTP necesita cookies, `setcookie` con `expires`, `path`, `httponly`, `samesite` y `secure`, `$_COOKIE` (y que refleja la petición anterior), borrar una cookie, el formato de la cabecera `Cookie`, y que jamás se confía en ellas.
- Retoma de antes: Cabeceras (lección 35), `$_GET`/`$_POST` y `??` (lecciones 32 y 33), `explode` y `urlencode` (lecciones 11 y 32) y arreglos asociativos (lección 13).
- Teoría: 769 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Convierte la cabecera Cookie en pares clave y valor.
  3. **Ordenar líneas** (4 líneas): Ordena el programa: lee el contador de la cookie, súmale uno y muestra el nuevo valor.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería mostrar 1 en la primera visita (cuando la cookie todavía no existe), pero da un aviso. Arréglalo.
  5. **Escribir código** (1 soluciones aceptadas, 4 ejemplos): Reto: lee una cabecera Cookie en una línea (puede estar vacía), con pares como tema=oscuro; idioma=es; visitas=3. Muestra el idioma (por defecto es) y el número de visitas ya incrementado (por defecto empieza en 1), así: idioma=es visitas=4

#### PHP · lección 37: Sesiones

- Identificador y archivo: `php-37` · `assets/content/php/leccion-37.json`
- Qué enseña: Por qué existen las sesiones, `session_start()`, `$_SESSION`, la cookie `PHPSESSID`, el flujo de login, panel y logout, proteger páginas con redirección y `exit`, `session_regenerate_id` y la fijación de sesión, y cómo simular `$_SESSION` en los ejercicios.
- Retoma de antes: Cookies (lección 36), cabeceras y redirecciones (lección 35), formularios POST (lección 33) y arreglos anidados (lección 14).
- Teoría: 671 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Escribe una función que agregue un producto al carrito de la sesión (recibida por referencia).
  3. **Ordenar líneas** (4 líneas): Ordena el programa: guarda «ab» como usuario en la sesión, agrégale una c al final, dale la vuelta al texto y muéstralo.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería saludar al usuario de la sesión o a «invitado» si no inició sesión, pero da un aviso. Arréglalo.
  5. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Reto: simula un carrito de compras en la sesión. Lee comandos hasta el final de la entrada: «agregar X» añade X al carrito, «quitar X» lo quita (si está) y «ver» muestra los productos separados por coma, o vacío si no hay ninguno. Muestra una línea por cada «ver».

#### PHP · lección 38: include, require y plantillas

- Identificador y archivo: `php-38` · `assets/content/php/leccion-38.json`
- Qué enseña: `include`, `require`, `include_once` y `require_once` y su diferencia, `__DIR__` para las rutas, archivos que devuelven datos con `return`, plantillas con `extract`, `ob_start` y `ob_get_clean`, y los errores de redeclarar funciones y de rutas.
- Retoma de antes: PHP dentro de HTML y sintaxis alternativa (lección 31), `htmlspecialchars` (lección 34), archivos y `__DIR__` (lección 28) y funciones (lecciones 17 a 19).
- Teoría: 736 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Carga el archivo de funciones una sola vez y úsalo.
  3. **Ordenar líneas** (3 líneas): Ordena el programa: crea el archivo con la función, cárgalo y úsala.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería avisar de que falta la configuración y seguir, pero se detiene con un error fatal. Arréglalo.
  5. **Escribir código** (2 soluciones aceptadas, 4 ejemplos): Reto: escribe una función render(string $plantilla, array $datos): string que reemplace cada {{clave}} de la plantilla por su valor. Lee la plantilla en la primera línea y después líneas con el formato clave=valor hasta el final de la entrada. Muestra el resultado. Las claves que no tengan valor se quedan igual.

#### PHP · lección 39: Clases y objetos

- Identificador y archivo: `php-39` · `assets/content/php/leccion-39.json`
- Qué enseña: Clases y objetos con `class` y `new`, propiedades y métodos, `->`, `$this`, `instanceof` y `get_class`, que los objetos se comparten al asignarlos y se copian con `clone`, `stdClass` y el error de propiedad con tipo sin inicializar.
- Retoma de antes: Funciones, tipos y retornos (lecciones 17 y 18), arreglos asociativos (lección 13) y `json_decode` (lección 29).
- Teoría: 752 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Completa la clase: el método debe usar la propiedad del objeto.
  3. **Ordenar líneas** (4 líneas): Ordena el programa que usa un contador: lo crea, lo sube dos veces y muestra su valor.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería mostrar el nombre, pero da un error de propiedad sin inicializar. Arréglalo.
  5. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Reto: escribe una clase Rectangulo con las propiedades públicas ancho y alto (decimales) y los métodos area(), perimetro() y esCuadrado(). Lee el ancho y el alto y muestra: área, perímetro y sí o no si es cuadrado, separados por un espacio.

#### PHP · lección 40: Constructores y propiedades promovidas

- Identificador y archivo: `php-40` · `assets/content/php/leccion-40.json`
- Qué enseña: Constructores con `__construct`, propiedades promovidas (visibilidad en los parámetros), valores por defecto y argumentos con nombre al crear objetos, comparar objetos con `==` y `===`, destructores con `__destruct` y el error de argumentos faltantes.
- Retoma de antes: Clases, objetos y `$this` (lección 39), valores por defecto y argumentos con nombre (lección 19) y tipos (lección 18).
- Teoría: 713 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Escribe el constructor con propiedades promovidas.
  3. **Ordenar líneas** (4 líneas): Ordena el programa: crea un producto, duplica su precio, crea otro con ese precio y el nombre con una exclamación, y muéstralo.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería crear un producto de nombre Pan, pero da un error por falta de argumentos. Arréglalo.
  5. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Reto: escribe una clase Libro con constructor promovido (titulo, autor, anio) y dos métodos: descripcion() que devuelve «Título (Autor, año)» y esAntiguo(int $anioActual) que devuelve true si tiene más de 50 años (estrictamente más). Lee título, autor, año y el año actual (una línea cada uno) y muestra la descripción y, en otra línea, antiguo o moderno.

#### PHP · lección 41: Visibilidad, encapsulación y readonly

- Identificador y archivo: `php-41` · `assets/content/php/leccion-41.json`
- Qué enseña: Encapsulación, `public`, `private` y `protected`, getters y métodos con nombre de acción en lugar de setters automáticos, propiedades `readonly`, y los errores `Cannot access private property` y `Cannot modify readonly property`.
- Retoma de antes: Clases y constructores (lecciones 39 y 40), `max` y `min` (lección 15) y condiciones con `&&` y `||` (lección 6).
- Teoría: 731 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Haz que el saldo solo se pueda leer con el método.
  3. **Ordenar líneas** (4 líneas): Ordena el programa: crea la cuenta con 100, deposita 50, retira 130 y muestra el saldo.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa intenta leer el saldo privado directamente y da un error. Arréglalo usando el método de lectura.
  5. **Escribir código** (1 soluciones aceptadas, 4 ejemplos): Reto: escribe una clase Termostato con una temperatura privada (empieza en 20). Su método ajustar(int $grados) suma o resta grados, pero la temperatura nunca baja de 10 ni sube de 30 (se queda en el límite). Un método temperatura() la devuelve. Lee N y después N ajustes (pueden ser negativos) y muestra la temperatura final.

#### PHP · lección 42: Herencia

- Identificador y archivo: `php-42` · `assets/content/php/leccion-42.json`
- Qué enseña: Herencia con `extends`, sobrescribir métodos, `parent::` y `parent::__construct`, `protected`, `instanceof`, `get_parent_class`, `class_parents`, `final`, la prueba «es un» y los peligros de las jerarquías profundas.
- Retoma de antes: Clases, constructores y encapsulación (lecciones 39 a 41), `match` (lección 7) y listas de objetos con `foreach` (lección 12).
- Teoría: 719 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Haz que Gato herede de Animal y que agregue «miau» al sonido del padre.
  3. **Ordenar líneas** (4 líneas): Ordena el programa: crea el perro, guarda lo que dice, ponlo en mayúsculas y muéstralo.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería mostrar la marca del coche, pero da un error de propiedad sin inicializar. Arréglalo (el coche es un Fiat de 4 puertas).
  5. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Reto: nómina. Escribe la clase Empleado (nombre y sueldo base, con método sueldo() que devuelve el sueldo base) y dos hijas: Programador, cuyo sueldo suma 200 de bono, y Gerente, cuyo sueldo es el base multiplicado por 1.5. Lee N y después N líneas con el formato tipo nombre base (tipo: empleado, programador o gerente). Muestra por cada uno: nombre: sueldo, y al final: Total: suma.

#### PHP · lección 43: Clases abstractas e interfaces

- Identificador y archivo: `php-43` · `assets/content/php/leccion-43.json`
- Qué enseña: Clases abstractas y métodos abstractos, interfaces con `interface` e `implements`, varias interfaces por clase, constantes de interfaz, usar la interfaz como tipo de parámetro, `static::class`, cuándo elegir cada una y los errores de instanciar una abstracta o de no implementar un método.
- Retoma de antes: Herencia y `parent` (lección 42), encapsulación (lección 41), constructores promovidos (lección 40) y `match` (lección 7).
- Teoría: 693 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Declara la interfaz y haz que la clase la cumpla.
  3. **Ordenar líneas** (4 líneas): Ordena el programa: crea la lista, agrégale un elemento, y muestra la cantidad antes y después usando el método de la interfaz.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa intenta crear una Figura directamente y da un error. Arréglalo creando un Cuadrado de lado 2 (la clase Cuadrado ya existe).
  5. **Escribir código** (1 soluciones aceptadas, 4 ejemplos): Reto: descuentos. Declara la interfaz Descuento con el método aplicar(float $precio): float y tres clases que la cumplan: SinDescuento (devuelve el precio igual), Porcentaje (recibe un porcentaje y lo descuenta) y Fijo (recibe un monto y lo resta, sin bajar de 0). Escribe una función total(float $precio, Descuento $d): float. Lee el precio, el tipo (ninguno, porcentaje o fijo) y el valor, y muestra el precio final.

#### PHP · lección 44: Traits

- Identificador y archivo: `php-44` · `assets/content/php/leccion-44.json`
- Qué enseña: Traits con `trait` y `use`, varios traits por clase, métodos y propiedades en traits (también `static` y abstractos), `class_uses`, la diferencia con herencia e interfaces, y cómo resolver colisiones con `insteadof` y `as` y cambiar la visibilidad.
- Retoma de antes: Herencia (lección 42), interfaces (lección 43), encapsulación (lección 41) y arreglos (lección 11).
- Teoría: 824 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Declara el trait y úsalo dentro de la clase.
  3. **Ordenar líneas** (4 líneas): Ordena el programa: crea el servicio, registra «a» y después «b», y muestra los mensajes separados por coma.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería mostrar AB, pero da un error de colisión entre los dos traits. Arréglalo.
  5. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Reto: escribe un trait ConHistorial (con un arreglo privado de anotaciones, un método protegido anotar(string) y un método público historial(): array) y una clase Calculadora que lo use y tenga sumar(int $a, int $b): int, que anota «a+b» cada vez. Lee N y después N líneas con dos números; muestra cada resultado en su línea y, al final, Historial: seguido de las anotaciones separadas por coma y espacio.

#### PHP · lección 45: static, constantes de clase y enums

- Identificador y archivo: `php-45` · `assets/content/php/leccion-45.json`
- Qué enseña: Propiedades y métodos `static`, el operador `::`, constantes de clase (con visibilidad), `self` frente a `static`, y enums respaldados y puros con `case`, `->value`, `->name`, `from`, `tryFrom`, `cases()`, métodos en enums y su uso como tipos.
- Retoma de antes: Clases y herencia (lecciones 39 y 42), `match` (lección 7) y tipos de parámetros (lección 18).
- Teoría: 827 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Usa la constante de la clase dentro del método estático.
  3. **Ordenar líneas** (3 líneas): Ordena el programa: lee un texto y conviértelo a Estado (si no es válido da null), usa Activo por defecto en ese caso y muestra el valor.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Este programa debería mostrar la etiqueta del estado, o «desconocido» si el texto no es un estado válido, pero se detiene con un ValueError con «zzz». Arréglalo.
  5. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Reto: escribe un enum Talla respaldado por texto con los casos S (valor «s»), M («m») y L («l») y un método precio() que devuelva 10, 12.5 y 15. Lee N y después N tallas en texto. Muestra por cada una: talla: precio (con la talla en mayúsculas) o talla: inválida (tal cual se escribió), y al final Total: suma de los precios válidos.

#### PHP · lección 46: Polimorfismo y composición

- Identificador y archivo: `php-46` · `assets/content/php/leccion-46.json`
- Qué enseña: Polimorfismo (tratar objetos distintos por su interfaz común), composición («tiene un») frente a herencia («es un»), inyección de dependencias por el constructor, objetos que contienen a otros y la regla de preferir composición.
- Retoma de antes: Herencia (lección 42), interfaces (lección 43), encapsulación (lección 41) y listas de registros (lección 14).
- Teoría: 804 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Haz que Aviso reciba cualquier canal a través de la interfaz.
  3. **Ordenar líneas** (4 líneas): Ordena el programa: crea el canal, entrégaselo al aviso, pide que envíe «hola» y muestra lo que devolvió.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Esta clase dice implementar la interfaz Canal pero le falta un método, y el programa no arranca. Arréglalo agregando nombre() que devuelva «sms».
  5. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Reto: tienda. Escribe la interfaz Descuento (aplicar(float $subtotal): float), las clases Ninguno, Porcentaje (recibe el porcentaje) y Fijo (recibe el monto, sin bajar el total de 0), y una clase Carrito que reciba un Descuento por el constructor, guarde productos (agregar(string $nombre, float $precio, int $cantidad)) y tenga subtotal(), descuento() y total(). Lee el descuento (ninguno, porcentaje o fijo y su valor, una línea cada uno) y luego N con N líneas «nombre precio cantidad». Muestra tres líneas: Subtotal: X, Descuento: Y y Total: Z.

#### PHP · lección 47: Excepciones

- Identificador y archivo: `php-47` · `assets/content/php/leccion-47.json`
- Qué enseña: Excepciones con `throw`, `try`, `catch` y `finally`, `getMessage`, `getCode` y `getPrevious`, la jerarquía `Exception` y `Error` con `Throwable`, excepciones propias con `extends`, varios `catch` y uniones con `|`, `JSON_THROW_ON_ERROR`, encadenar excepciones y las buenas prácticas.
- Retoma de antes: Herencia (lección 42), clases y encapsulación (lecciones 39 a 41), ciclos de lectura de entrada (lección 30) y errores de PHP (lecciones 17 a 19).
- Teoría: 923 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Atrapa el error de división entre cero.
  3. **Ordenar líneas** (5 líneas): Ordena el bloque: intenta dividir entre cero, atrapa el error mostrando su mensaje y siempre muestra «fin».
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Esta función lanza una excepción con una edad inválida y el programa termina con un error fatal. Arréglalo atrapándola y mostrando «Error: » seguido del mensaje.
  5. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Reto: cuenta bancaria con excepciones. Escribe la excepción SaldoInsuficiente (con el monto que falta) y la clase Cuenta (saldo inicial 0) con depositar(float) y retirar(float): ambos lanzan InvalidArgumentException con «Monto inválido» si el monto no es mayor que 0, y retirar lanza SaldoInsuficiente («Saldo insuficiente: faltan X») si no alcanza. Lee comandos hasta el final de la entrada («depositar 100», «retirar 30»). Muestra una línea Error: mensaje por cada fallo, y al final Saldo: N.

#### PHP · lección 48: Métodos mágicos, comparar y clonar objetos

- Identificador y archivo: `php-48` · `assets/content/php/leccion-48.json`
- Qué enseña: `__toString` y `Stringable`, `__invoke`, `__get`/`__isset` (y por qué usarlos poco), comparar objetos con `==` y `===`, copia superficial y profunda con `clone` y `__clone`, y `JsonSerializable`.
- Retoma de antes: Clases y constructores (lecciones 39 y 40), interfaces (lección 43), funciones callable (lección 21) y JSON (lección 29).
- Teoría: 811 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Haz que el objeto se pueda mostrar como texto.
  3. **Ordenar líneas** (4 líneas): Ordena el programa: crea una caja, clónala, cambia el valor de la copia y muestra los dos valores (original y copia).
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería dejar el pedido original en Lima al cambiar la ciudad de la copia, pero el original cambia también. Arréglalo con __clone.
  5. **Escribir código** (1 soluciones aceptadas, 5 ejemplos): Reto: fracciones. Escribe una clase Fraccion (numerador y denominador, siempre simplificada con el máximo común divisor) con el método sumar(Fraccion): Fraccion que devuelva una fracción nueva y __toString que muestre «n/d» (o solo «n» si el denominador es 1). Lee dos fracciones con el formato n/d y muestra su suma.

#### PHP · lección 49: Namespaces y autoload

- Identificador y archivo: `php-49` · `assets/content/php/leccion-49.json`
- Qué enseña: Namespaces (`namespace`, nombres completamente calificados), `use` (con `as`, agrupado, para funciones y constantes), la barra inicial para clases globales, `::class` y `__NAMESPACE__`, `spl_autoload_register` y la convención PSR-4 de un archivo por clase.
- Retoma de antes: Clases (lecciones 39 a 43), `require` y `__DIR__` (lección 38) y funciones de texto como `substr` y `str_replace` (lección 24).
- Teoría: 829 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Declara un namespace, y desde otro bloque importa la clase con su nombre corto.
  3. **Ordenar líneas** (5 líneas): Ordena la función que arma la ruta del archivo de una clase (con PSR-4), quitando el prefijo del namespace.
  4. **Escribir código** (2 soluciones aceptadas, 1 ejemplos): Este programa, dentro de un namespace, usa la clase DateTime y falla con «Class not found». Arréglalo (debe mostrar el año 2026).
  5. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Reto: resolutor de clases. La primera línea es N; después van N líneas con el formato prefijo=carpeta (por ejemplo App\=src/); después, nombres de clases hasta el final de la entrada. Por cada clase muestra el archivo que le corresponde (la carpeta del prefijo más largo que coincida + el resto del nombre con barras normales + .php), o no encontrada si ningún prefijo coincide.

#### PHP · lección 50: Composer y paquetes

- Identificador y archivo: `php-50` · `assets/content/php/leccion-50.json`
- Qué enseña: Qué es Composer y Packagist, `composer.json` (`name`, `require`, `autoload`, `scripts`), `composer init`, `require`, `install`, `update`, `remove`, `show`, `validate`, `dump-autoload` y `run-script`, `vendor/` y `composer.lock` (qué se sube a Git), `vendor/autoload.php` y el versionado semántico con `^`, `~` y `*`.
- Retoma de antes: Namespaces y autoload PSR-4 (lección 49), JSON (lección 29) y `require` (lección 38).
- Teoría: 929 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Recorre las dependencias de composer.json y muestra cada paquete con su versión.
  3. **Ordenar líneas** (4 líneas): Ordena el programa: lee las dependencias, agrega monolog y muestra los nombres en orden alfabético.
  4. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Esta función debería decir si una versión cumple la restricción ^X.Y.Z (misma versión mayor, igual o más nueva), pero acepta la 2.0.0 para ^1.2.3. Arréglala.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: comprobador de versiones. Lee N y después N líneas con el formato «versión restricción». La restricción puede ser ^X.Y.Z (X mayor que 0: igual o más nueva sin cambiar X), ~X.Y.Z (igual o más nueva sin cambiar X.Y) o una versión exacta. Muestra sí o no para cada una.

#### PHP · lección 51: Estilo (PSR-12) y pruebas con PHPUnit

- Identificador y archivo: `php-51` · `assets/content/php/leccion-51.json`
- Qué enseña: El estilo PSR-12 (sangría, nombres, llaves de clases y métodos, orden del archivo), `php -l`, qué son las pruebas automáticas, PHPUnit (`TestCase`, métodos `test...`, `assertSame`, `assertEqualsWithDelta`, `expectException`, `@dataProvider`, `--testdox`), cómo leer un fallo y un probador de juguete con callables y excepciones.
- Retoma de antes: Excepciones (lección 47), callables y funciones flecha (lección 21), Composer y `require-dev` (lección 50) y clases con dependencias inyectadas (lección 46).
- Teoría: 1145 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Convierte un nombre de snake_case a camelCase.
  3. **Ordenar líneas** (4 líneas): Ordena el programa que convierte «obtener_nombre_usuario» a camelCase paso a paso.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este probador debería mostrar «FALLÓ suma: esperaba 3» cuando una prueba falla, pero no muestra nada. Arréglalo.
  5. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Reto: probador de juguete. Lee N y después N líneas con el formato nombre esperado actual (números enteros). Por cada una, ejecuta una prueba que compare con === (convierte a entero) y muestra OK nombre o FALLÓ nombre: esperaba X y fue Y. Al final muestra N pruebas, F fallos.

#### PHP · lección 52: PDO: conectarse a la base de datos

- Identificador y archivo: `php-52` · `assets/content/php/leccion-52.json`
- Qué enseña: PDO y su DSN, SQLite en memoria y en archivo, opciones (`ATTR_ERRMODE`, `ATTR_DEFAULT_FETCH_MODE`), `exec`, `query`, `lastInsertId`, `fetch`, `fetchAll`, los modos `FETCH_ASSOC`/`NUM`/`OBJ`/`COLUMN`/`KEY_PAIR`, `fetchColumn`, `PDOException` y por qué no mostrar errores técnicos ni guardar credenciales en el código.
- Retoma de antes: `SELECT`, `INSERT`, `UPDATE` y `DELETE` del curso de SQL, arreglos asociativos (lección 13), excepciones (lección 47) y JSON (lección 29).
- Teoría: 958 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Conéctate a una base SQLite en memoria y muestra los nombres como lista.
  3. **Ordenar líneas** (4 líneas): Ordena el programa: conecta, crea la tabla, inserta un valor y muéstralo con una consulta.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa lee las filas como arreglos asociativos pero las usa como objetos y da un error. Arréglalo usando la sintaxis de arreglo.
  5. **Escribir código** (1 soluciones aceptadas, 4 ejemplos): Reto: crea en memoria la tabla productos (id, nombre, categoria, precio, stock) con los cuatro productos de la lección. Lee un número entero (stock mínimo) y muestra, uno por línea y ordenados por id, el nombre y el stock de los productos con stock mayor o igual a ese número, así: Teclado 40. Si no hay ninguno, muestra: ninguno. (Convierte el número con (int) antes de armar la consulta.)

#### PHP · lección 53: Consultas preparadas

- Identificador y archivo: `php-53` · `assets/content/php/leccion-53.json`
- Qué enseña: Qué es la inyección SQL, `prepare` y `execute`, marcadores `?` y `:nombre`, reutilizar una consulta preparada, `bindValue` con `PDO::PARAM_INT`, `LIKE` con `%` en el valor, listas `IN` con marcadores generados, que no se pueden usar marcadores para nombres de columnas, `rowCount` y la triple defensa validar, preparar y escapar.
- Retoma de antes: PDO y `fetch` (lección 52), validar y escapar (lección 34), arreglos y `implode` (lecciones 11 y 15) y excepciones (lección 47).
- Teoría: 942 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Busca los productos de una categoría con un marcador con nombre.
  3. **Ordenar líneas** (4 líneas): Ordena el programa: prepara la consulta del precio de un producto, ejecútala con el nombre, lee el valor y muéstralo.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Este programa busca un producto por el nombre escrito, pero con «x' OR '1'='1» devuelve productos que no deberían salir (es una inyección SQL). Arréglalo con una consulta preparada.
  5. **Escribir código** (1 soluciones aceptadas, 5 ejemplos): Reto: buscador con filtros. Con la tabla productos, lee tres líneas: un texto a buscar dentro del nombre (puede estar vacío), una categoría (puede estar vacía) y un precio máximo (puede estar vacío). Muestra los nombres que cumplan todos los filtros indicados, ordenados por id y separados por coma, o ninguno. Arma el WHERE solo con los filtros no vacíos y usa marcadores.

#### PHP · lección 54: CRUD completo

- Identificador y archivo: `php-54` · `assets/content/php/leccion-54.json`
- Qué enseña: El CRUD con `INSERT`, `SELECT`, `UPDATE` y `DELETE` preparados, funciones que devuelven `lastInsertId`, `null` o si algo cambió con `rowCount`, el riesgo de olvidar el `WHERE`, `ORDER BY` dinámico con una lista de columnas permitidas, paginación con `LIMIT` y `OFFSET`, y un CRUD web completo con POST, redirección y escape.
- Retoma de antes: Consultas preparadas (lección 53), formularios y Post/Redirect/Get (lecciones 33 y 35), `htmlspecialchars` (lección 34) y funciones con tipos (lecciones 17 y 18).
- Teoría: 1050 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Borra un producto por su id con una consulta preparada y di si se borró algo.
  3. **Ordenar líneas** (4 líneas): Ordena el programa: inserta un producto, recupera su id y muestra su nombre leyéndolo de la base con la función nombreDe.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería poner en 0 el stock solo del producto con id 3, pero deja en 0 todo el inventario. Arréglalo.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: administrador de productos. Con la tabla productos del inicio, lee comandos hasta el final de la entrada: «crear nombre precio stock» (sin espacios en el nombre) muestra Creado id N; «stock id cantidad» muestra Actualizado o No existe; «borrar id» muestra Borrado o No existe; y «listar» muestra una línea por producto con el formato id nombre stock. Usa consultas preparadas.

#### PHP · lección 55: Relaciones y JOIN desde PHP

- Identificador y archivo: `php-55` · `assets/content/php/leccion-55.json`
- Qué enseña: Claves foráneas, `JOIN` y `LEFT JOIN` desde PDO, alias de tablas y columnas, `COUNT(columna)` frente a `COUNT(*)` en un `LEFT JOIN`, varios `JOIN` encadenados, `FETCH_GROUP`, agrupar a mano en arreglos anidados, el problema N+1 y la integridad referencial con `PRAGMA foreign_keys`.
- Retoma de antes: CRUD con PDO (lección 54), consultas preparadas (lección 53), arreglos de arreglos (lección 14) y los `JOIN` del curso de SQL.
- Teoría: 1010 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Une pedidos con clientes para mostrar de quién es cada pedido.
  3. **Ordenar líneas** (4 líneas): Ordena el programa: prepara la consulta de los productos que compró un cliente, ejecútala con «Luis», recoge los nombres y muéstralos.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería mostrar todas las categorías con su cantidad de productos, incluida «Sin uso» con 0, pero esa categoría no aparece. Arréglalo.
  5. **Escribir código** (1 soluciones aceptadas, 4 ejemplos): Reto: pedidos de un cliente. Con la tienda de la lección, lee el nombre de un cliente. Si no existe, muestra: cliente no existe. Si existe pero no tiene pedidos, muestra: sin pedidos. Si tiene, muestra una línea por pedido con el formato id: total (el total del pedido, calculado con los detalles y los precios), ordenadas por id.

#### PHP · lección 56: Transacciones

- Identificador y archivo: `php-56` · `assets/content/php/leccion-56.json`
- Qué enseña: Transacciones con `beginTransaction`, `commit` y `rollBack`, el problema de dos operaciones separadas, el patrón `try`/`catch` con `throw $e`, una función de utilidad con un callable, la sigla ACID, la restricción `CHECK` y los errores de transacciones inexistentes o anidadas.
- Retoma de antes: Excepciones (lección 47), funciones callable (lección 21), CRUD y `UPDATE` preparados (lección 54) y restricciones del curso de SQL.
- Teoría: 872 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Confirma la transacción cuando todo salió bien.
  3. **Ordenar líneas** (6 líneas): Ordena la función transaccion: abre la transacción, ejecuta el trabajo (que debe correr dentro de ella), confirma y devuelve el resultado. Se prueba con un trabajo que dice si está dentro de una transacción y después se comprueba que la transacción quedó cerrada.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería dejar los saldos intactos cuando falla algo a mitad de la transferencia, pero Ana pierde 30. Arréglalo usando una transacción (con rollBack en el catch).
  5. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Reto: transferencias. Con la tabla cuentas (Ana 100, Luis 50), lee comandos hasta el final de la entrada con el formato «de a monto» (los nombres de los titulares). Cada transferencia es una transacción: si el titular de origen no tiene saldo suficiente (la base lo rechaza con el CHECK) o algún nombre no existe, se deshace y se muestra Rechazada; si sale bien, se muestra Hecha. Al final muestra los saldos con el formato Ana=X Luis=Y.

#### PHP · lección 57: El patrón repositorio

- Identificador y archivo: `php-57` · `assets/content/php/leccion-57.json`
- Qué enseña: El patrón repositorio: un objeto de datos inmutable (`readonly`), una interfaz con vocabulario del negocio, implementaciones en memoria y en SQLite, un servicio que depende de la interfaz e inyección de dependencias, probar la misma lógica con ambas implementaciones y cuándo conviene el patrón.
- Retoma de antes: Interfaces y polimorfismo (lecciones 43 y 46), `readonly` (lección 41), CRUD con PDO (lección 54) y pruebas (lección 51).
- Teoría: 1064 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Haz que el servicio dependa de la interfaz, no de una clase concreta.
  3. **Ordenar líneas** (3 líneas): Ordena el programa: crea el repositorio, guarda un producto de 10 unidades y muestra su stock después de reponer 5 con el servicio Inventario.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería mostrar el mensaje de error cuando se repone un producto que no existe, pero el programa termina con una excepción sin atrapar. Arréglalo.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: inventario con repositorio. Con las clases de la lección (Producto, Inventario y MemoriaProductoRepositorio), lee comandos hasta el final de la entrada: «nuevo nombre precio stock» guarda un producto y muestra Guardado id N; «reponer id cantidad» muestra el producto con el formato nombre=stock, o el mensaje de error si no existe; «borrar id» muestra Borrado o No existe; y «valor» muestra el valor total del inventario.

#### PHP · lección 58: XSS, inyección SQL y otros ataques comunes

- Identificador y archivo: `php-58` · `assets/content/php/leccion-58.json`
- Qué enseña: XSS y la defensa según el contexto (HTML, atributo, JavaScript, enlace), inyección SQL en un inicio de sesión, recorrido de rutas con `realpath`, inyección de comandos y `escapeshellarg`, subida de archivos con `finfo`, redirecciones abiertas, otros descuidos y el método «¿dónde termina este dato?».
- Retoma de antes: Validar y escapar (lección 34), consultas preparadas (lección 53), archivos y rutas (lección 30), `include` (lección 38) y redirecciones (lección 35).
- Teoría: 1076 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Pasa el nombre de archivo por una función que quita cualquier ruta y úsalo dentro de la carpeta permitida.
  3. **Ordenar líneas** (4 líneas): Ordena la función que decide si una redirección es segura (solo rutas locales).
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Este programa debería leer solo archivos de la carpeta docs, pero con «../secreto.txt» entrega el secreto. Arréglalo con basename (así «../secreto.txt» busca docs/secreto.txt, que no existe, y se responde «no encontrado»).
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: resolutor de rutas seguras, sin usar el sistema de archivos. La primera línea es la carpeta base (por ejemplo docs); después, rutas pedidas hasta el final de la entrada. Resuelve cada ruta contra la base interpretando «.» y «..» (que «..» retroceda un nivel) y muestra la ruta resultante, o rechazada si es absoluta (empieza con /) o si sale de la carpeta base.

#### PHP · lección 59: Contraseñas con hash y inicio de sesión

- Identificador y archivo: `php-59` · `assets/content/php/leccion-59.json`
- Qué enseña: Por qué no se guardan contraseñas en texto ni con `md5`/`sha1`, `password_hash` (sal automática y `$2y$`), `password_verify`, `password_needs_rehash`, `hash_equals`, `random_bytes`, el límite de 72 bytes de bcrypt, y el flujo completo de registro, inicio de sesión (mensaje único, tiempo parecido, límite de intentos, `session_regenerate_id`), panel y cierre.
- Retoma de antes: Sesiones y cabeceras (lecciones 35 a 37), validación (lección 34), consultas preparadas y PDO (lecciones 52 y 53) y seguridad general (lección 58).
- Teoría: 1378 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Guarda la huella de la contraseña y comprueba un intento.
  3. **Ordenar líneas** (4 líneas): Ordena la función que comprueba un inicio de sesión: obtiene el hash guardado del usuario (o vacío) y verifica la clave solo si hay hash.
  4. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Este programa tiene guardado el hash de la contraseña «secreta», pero compara la clave escrita con el hash directamente y nunca deja entrar. Arréglalo.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: simulador de cuentas. Lee comandos hasta el final de la entrada: «registrar correo clave» (si la clave tiene menos de 8 caracteres muestra contraseña débil; si el correo ya existe, ya existe; si no, registrado) y «entrar correo clave» (muestra ok si es correcta; credenciales inválidas si el correo no existe o la clave es mala; y después de 3 fallos seguidos de ese correo, bloqueada para ese y los siguientes intentos, aunque la clave sea correcta). Guarda solo hashes y reinicia los fallos tras un ok.

#### PHP · lección 60: CSRF y sesiones seguras

- Identificador y archivo: `php-60` · `assets/content/php/leccion-60.json`
- Qué enseña: El ataque CSRF, tokens CSRF con `random_bytes` y `hash_equals`, la cookie `SameSite`, el modo estricto de sesiones, `session_set_cookie_params` (`httponly`, `samesite`, `secure`), cabeceras de seguridad (`X-Frame-Options`, `nosniff`, `Referrer-Policy`, `Content-Security-Policy`), caducidad por inactividad y una checklist de producción.
- Retoma de antes: Sesiones y cabeceras (lecciones 35 a 37), inicio de sesión y `hash_equals` (lección 59) y XSS (lección 58).
- Teoría: 1128 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Compara el token recibido con el de la sesión de forma segura.
  3. **Ordenar líneas** (5 líneas): Ordena la función que valida el token: debe existir en la sesión, ser un texto no vacío y coincidir.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este programa debería rechazar la petición cuando no hay ningún token (ni en la sesión ni en el formulario), pero la acepta porque compara dos textos vacíos. Arréglalo.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: formulario con token de un solo uso. Lee comandos hasta el final de la entrada: «formulario» genera un token nuevo (muestra token generado); «enviar bueno» usa el token actual; «enviar viejo» usa el último token ya aceptado (si no hay, uno vacío); «enviar malo» usa un valor falso. Cada envío muestra aceptado o rechazado. Un token aceptado se consume: después hay que pedir otro formulario y el consumido queda como «viejo». Un envío sin haber pedido formulario antes se rechaza.

#### PHP · lección 61: Una API con JSON

- Identificador y archivo: `php-61` · `assets/content/php/leccion-61.json`
- Qué enseña: Qué es una API web, los métodos `GET`, `POST`, `PUT`, `DELETE` y los códigos `200`, `201`, `204`, `400`, `401`, `403`, `404`, `405` (con `Allow`), `422`, `429` y `500`, leer el cuerpo con `php://input`, `JSON_THROW_ON_ERROR`, una función única `responder`, validación con errores por campo, paginación acotada, la cabecera `Location` y buenas prácticas (formato de errores, versiones, CORS, tokens).
- Retoma de antes: JSON (lección 29), cabeceras y códigos de estado (lección 35), PDO y CRUD (lecciones 52 a 54) y excepciones (lección 47).
- Teoría: 1444 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (3 huecos, 6 fichas): Devuelve el código HTTP que corresponde a cada resultado.
  3. **Ordenar líneas** (4 líneas): Ordena el programa: decodifica el JSON de un producto, ponle stock 0 si no lo trae y vuelve a convertirlo a JSON.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Esta función debería devolver el código y el producto cuando se crea algo, pero responde 200 (que significa «bien», no «creado»). Arréglala.
  5. **Escribir código** (1 soluciones aceptadas, 6 ejemplos): Reto: validación de una API. Lee una línea con un JSON de producto (por ejemplo {"nombre":"Pan","precio":2}). Si el JSON está roto muestra: 400 JSON inválido. Si no es un objeto: 400 Se esperaba un objeto JSON. Si faltan o fallan campos, muestra 422 seguido del JSON de errores por campo (nombre: Obligatorio si falta o está vacío; precio: Debe ser un número mayor o igual a 0; stock: Debe ser un entero mayor o igual a 0, solo si viene). Si todo está bien muestra 200 ok.

#### PHP · lección 62: Consumir APIs con cURL

- Identificador y archivo: `php-62` · `assets/content/php/leccion-62.json`
- Qué enseña: cURL (`curl_init`, `curl_setopt_array`, `curl_exec`, `curl_getinfo`), una función de llamada con tiempo máximo, la diferencia entre fallos de red y códigos de estado, autenticación con `Authorization: Bearer`, tiempos agotados y conexiones rechazadas, reintentos con espera creciente, `file_get_contents` con un contexto y `$http_response_header`, y las reglas de oro para consumir APIs.
- Retoma de antes: API JSON (lección 61), excepciones (lección 47), funciones callable e inyección de dependencias (lecciones 21 y 46) y JSON (lección 29).
- Teoría: 1100 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Arma las opciones de la petición: un tiempo máximo y el token en la cabecera Authorization.
  3. **Ordenar líneas** (3 líneas): Ordena el programa: pide la respuesta, decodifica el JSON y muestra el campo nombre.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este cliente trata cualquier respuesta como correcta, pero debería lanzar una excepción con «No existe» cuando el servidor responde 404. Arréglalo.
  5. **Escribir código** (1 soluciones aceptadas, 4 ejemplos): Reto: cliente con reintentos y transporte simulado. Lee N y después N líneas «código texto» que son las respuestas sucesivas que dará el «servidor» (una por intento). Escribe una función que llame al transporte hasta 3 veces como máximo, reintentando solo con 429 o con códigos 500 o más, y muestra: el último código recibido, su texto y la cantidad de intentos, así: 200 listo (intento 2).

#### PHP · lección 63: Un router y una API REST mínima

- Identificador y archivo: `php-63` · `assets/content/php/leccion-63.json`
- Qué enseña: Rutas REST (recursos en plural, método como acción, versiones), el front controller con `php -S localhost:8000 index.php`, `$_SERVER["REQUEST_URI"]` y `parse_url`, convertir patrones `/productos/{id:\d+}` en expresiones regulares con grupos con nombre, un `Router` que devuelve `404` o `405` con `Allow`, el orden de las rutas y qué agregan los frameworks.
- Retoma de antes: API JSON y códigos de estado (lección 61), expresiones regulares (lección 26), clases y callables (lecciones 39 y 21) y PDO (lección 54).
- Teoría: 1331 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Escribe el patrón para que el id solo acepte dígitos y obtén la ruta sin la cadena de consulta.
  3. **Ordenar líneas** (5 líneas): Ordena la función que decide la respuesta cuando el patrón coincide pero con otro método (405), y la usa para PATCH.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este enrutador envía «/productos/nuevo» a la ruta general de «/productos/{id}», por lo que «nuevo» se toma como un id. Arréglalo cambiando el orden de las rutas (la específica primero).
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: mini enrutador. Lee N y después N líneas «MÉTODO patrón nombre» que registran rutas (los patrones pueden tener {parametro} o {parametro:regex}). Después se leen peticiones «MÉTODO ruta» hasta el final de la entrada. Por cada una muestra el nombre de la ruta y los parámetros en JSON (por ejemplo: ver {"id":"7"}), 405 si la ruta existe con otro método, o 404 si no existe.

#### PHP · lección 64: Inventario web: diseño y base de datos

- Identificador y archivo: `php-64` · `assets/content/php/leccion-64.json`
- Qué enseña: Cómo se empieza un proyecto: requisitos, diseño de tablas (con `CHECK`, `UNIQUE` y claves foráneas), estructura de carpetas con solo `public/` visible, `composer.json` con autoload PSR-4, una clase `Basedatos`, un objeto `Producto` inmutable, un repositorio con búsqueda, paginación y `ajustarStock` dentro de una transacción, excepciones propias y pruebas del núcleo antes de construir la web.
- Retoma de antes: PDO, repositorio y transacciones (lecciones 52 a 57), Composer y pruebas (lecciones 50 y 51), excepciones (lección 47) y objetos inmutables (lección 41).
- Teoría: 2520 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Haz que la base de datos rechace por sí misma un stock negativo.
  3. **Ordenar líneas** (6 líneas): Ordena la función que ajusta el stock en memoria: calcula el nuevo valor, rechaza si fuera negativo y solo entonces lo guarda. (Se prueba restando 50 a un stock de 10, y luego 4.)
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Este producto es inmutable (readonly), pero el programa intenta cambiarle el stock directamente y da un error. Arréglalo creando uno nuevo con conStock.
  5. **Escribir código** (1 soluciones aceptadas, 3 ejemplos): Reto: movimientos de stock en memoria. La primera línea es N; después N líneas «id stock» con los productos iniciales; después, comandos hasta el final de la entrada con el formato «ajustar id cantidad motivo». Por cada comando muestra OK id stock-nuevo, o ERROR No existe el producto ID, o ERROR Stock insuficiente: hay S y se piden C (C en positivo). Un comando fallido no cambia nada ni cuenta. Al final muestra Movimientos: K (los que sí se hicieron).

#### PHP · lección 65: Inventario: páginas, búsqueda y paginación

- Identificador y archivo: `php-65` · `assets/content/php/leccion-65.json`
- Qué enseña: La capa web del proyecto: front controller, `Router` que devuelve `[código, cuerpo, cabeceras]`, `Vista` con plantillas y mensajes flash, `Validador` con errores por campo, un controlador que usa el repositorio, respuestas `422` que conservan lo escrito, Post/Redirect/Get, búsqueda y paginación con `http_build_query`, y cómo ejecutar el proyecto con `php -S`.
- Retoma de antes: El núcleo del proyecto (lección 64), router y REST (lección 63), plantillas (lección 38), validación y escape (lección 34) y Post/Redirect/Get (lección 35).
- Teoría: 2468 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Lee el mensaje flash de la sesión y bórralo para que se muestre una sola vez.
  3. **Ordenar líneas** (4 líneas): Ordena el programa que valida la cantidad de un ajuste de stock: limpia el texto, lo convierte a entero, decide si hay error y muestra el resultado.
  4. **Escribir código** (1 soluciones aceptadas, 4 ejemplos): Este programa debería aceptar el precio «7,9» (con coma decimal) y mostrar 7.9, pero lo rechaza como inválido. Arréglalo.
  5. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Reto: la ventana de páginas de una paginación. Lee líneas «actual total» hasta el final de la entrada. Muestra, separados por un espacio, la primera y la última página, la actual y las dos vecinas, con la actual entre corchetes. Si entre dos números mostrados faltan varias páginas, escribe … ; si falta una sola, muestra esa página. Ejemplos: 5 de 10 → 1 … 4 [5] 6 … 10; 1 de 5 → [1] 2 … 5.

#### PHP · lección 66: Inventario: inicio de sesión, roles y seguridad

- Identificador y archivo: `php-66` · `assets/content/php/leccion-66.json`
- Qué enseña: Autenticación y autorización en el proyecto: la matriz de permisos por rol, una clase `Auth` (`intentar`, `iniciar`, `cerrar`, `puede`), `Csrf`, el protector por ruta `$proteger`, la guardia que revisa CSRF y sesión antes de despachar, sesiones y cabeceras endurecidas, botones según el permiso (comodidad, no seguridad), y la lista de lo que aún falta para producción.
- Retoma de antes: Contraseñas con hash y login (lección 59), CSRF y sesiones seguras (lección 60), roles y permisos con funciones (lecciones 17 y 21) y el proyecto de las lecciones 64 y 65.
- Teoría: 1649 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Comprueba el token CSRF recibido contra el de la sesión, rechazando un token vacío.
  3. **Ordenar líneas** (3 líneas): Ordena la guardia de la aplicación: primero el token CSRF de los POST, después la sesión, y al final se despacha la ruta.
  4. **Escribir código** (1 soluciones aceptadas, 4 ejemplos): Esta función debería permitir borrar solo al administrador, pero deja borrar a cualquiera que haya iniciado sesión. Arréglala comprobando el rol.
  5. **Escribir código** (1 soluciones aceptadas, 2 ejemplos): Reto: matriz de permisos. La primera línea es N; después N líneas con el formato «rol:accion1,accion2,…»; después, consultas «rol accion» hasta el final de la entrada. Por cada consulta muestra permitido o prohibido (un rol que no existe siempre es prohibido; la palabra «ninguno» como rol significa que no hay sesión y siempre es prohibido).

#### PHP · lección 67: Inventario: la API, pruebas y puesta en producción

- Identificador y archivo: `php-67` · `assets/content/php/leccion-67.json`
- Qué enseña: La API del proyecto: tokens aleatorios de los que solo se guarda la huella SHA-256, `Authorization: Bearer`, un envoltorio de rutas para la API, códigos `400`, `401`, `403`, `404`, `409`, `422` y `405` con `Allow`, reutilizar repositorio, validador, router y permisos, las pruebas, la lista de comprobación para producción, qué estudiar después y el mapa de todo el curso.
- Retoma de antes: Todo el curso: PDO y repositorio (lecciones 52 a 57), seguridad (lecciones 58 a 60), API y router (lecciones 61 a 63) y las tres lecciones anteriores del proyecto.
- Teoría: 2242 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (3 opciones): ¿Qué se imprime?
  2. **Completar** (2 huecos, 5 fichas): Extrae el token de la cabecera Authorization si empieza con «Bearer ».
  3. **Ordenar líneas** (4 líneas): Ordena el programa: quita «Bearer » de la cabecera, calcula la huella del token y muestra sus primeros 6 caracteres.
  4. **Escribir código** (1 soluciones aceptadas, 4 ejemplos): Esta función debería responder 403 cuando el rol no tiene permiso para crear (401 significa «no sé quién eres»), pero responde 401. Arréglala.
  5. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Reto: simulador de la API del inventario. La primera línea es N; después N líneas «token rol» con los tokens válidos; después, peticiones «MÉTODO ruta token» (el token puede ser «-» si no se envía) hasta el final de la entrada. Muestra el código de estado: 404 si la ruta no existe; 405 si existe con otro método; 401 si el token falta o no es válido; 403 si el rol no tiene permiso; y si todo va bien, 200 (o 201 al crear). Rutas: GET /productos (permiso ver: todos los roles); POST /productos (crear: operador y admin; responde 201); GET /productos/{id numérico} (ver); POST /productos/{id numérico}/stock (ajustar: operador y admin).

### SQL

#### SQL · lección 1: Qué es una base de datos y qué es SQL

- Identificador y archivo: `sql-01` · `assets/content/sql/leccion-01.json`
- Qué enseña: Qué es una base de datos relacional, un motor (SGBD) y SQL; PostgreSQL y MySQL; sentencias, `;`, mayúsculas, comentarios `--`, alias `AS`.
- Retoma de antes: Es la primera lección del curso.
- Teoría: 502 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (4 opciones): ¿Qué es un motor de bases de datos (SGBD)?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Qué muestra esta consulta?
  3. **Completar** (2 huecos, 5 fichas): Completa para mostrar el texto Hola con el nombre de columna saludo.
  4. **Ordenar líneas** (2 líneas): Ordena la sentencia que muestra el texto y la suma con sus nombres de columna.
  5. **Escribir código** (2 soluciones aceptadas, 1 ejemplos): Escribe una consulta que muestre el texto Hola, SQL en una columna llamada saludo.

#### SQL · lección 2: Tablas, filas y columnas: la base «tienda»

- Identificador y archivo: `sql-02` · `assets/content/sql/leccion-02.json`
- Qué enseña: Tablas, filas, columnas, clave primaria y compuesta, NULL; las cuatro tablas de la tienda y cómo se relacionan por ids; `SHOW TABLES`, `DESCRIBE` y `\dt`.
- Retoma de antes: Qué es una base de datos y una sentencia SELECT sencilla (lección 1).
- Teoría: 553 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (4 opciones): En la tabla clientes, ¿qué representa cada fila?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Cuántas columnas y cuántas filas tiene el resultado de esta consulta?
  3. **Opción múltiple** (4 opciones): En detalle_pedido, ¿qué identifica de forma única cada fila?
  4. **Ordenar líneas** (2 líneas): Ordena la sentencia que muestra todas las filas y columnas de pedidos.
  5. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Escribe la consulta que muestra todas las columnas y todas las filas de la tabla pedidos.

#### SQL · lección 3: SELECT: elegir y calcular columnas

- Identificador y archivo: `sql-03` · `assets/content/sql/leccion-03.json`
- Qué enseña: `SELECT` con columnas, `*`, expresiones y alias; `CONCAT` frente a `||`; división entera frente a decimal; el error de la coma olvidada.
- Retoma de antes: Tablas y columnas de la tienda (lección 2) y alias (lección 1).
- Teoría: 530 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Qué muestra esta consulta en PostgreSQL?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Cuántas columnas devuelve esta consulta (¡mira bien las comas!)?
  3. **Completar** (2 huecos, 5 fichas): Muestra el nombre de cada producto y su precio con IVA del 19 % en una columna llamada con_iva.
  4. **Ordenar líneas** (3 líneas): Ordena la consulta que muestra el nombre y el valor total del stock de cada producto.
  5. **Escribir código** (3 soluciones aceptadas, 1 ejemplos): Muestra el nombre de cada producto y su precio con un 10 % de descuento (precio * 0.9) en una columna llamada precio_final.

#### SQL · lección 4: WHERE: filtrar filas

- Identificador y archivo: `sql-04` · `assets/content/sql/leccion-04.json`
- Qué enseña: `WHERE`, operadores de comparación, `AND`/`OR`/`NOT`, precedencia y paréntesis; comparar textos (MySQL ignora mayúsculas, PostgreSQL no); comillas simples.
- Retoma de antes: `SELECT` y alias (lección 3).
- Teoría: 427 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Cuántas filas devuelve esta consulta?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Cuántas filas devuelve esta consulta? (Recuerda: AND se evalúa antes que OR.)
  3. **Completar** (2 huecos, 6 fichas): Muestra los productos que tienen stock disponible y cuestan menos de 100.
  4. **Ordenar líneas** (4 líneas): Ordena la consulta de los muebles que tienen stock.
  5. **Escribir código** (3 soluciones aceptadas, 1 ejemplos): Muestra el nombre y el precio de los productos que cuestan entre 10 y 100 (ambos incluidos) y que no son de la categoría Tecnología. Usa solo operadores de comparación, AND y NOT/distinto.

#### SQL · lección 5: IN, BETWEEN, LIKE y NULL

- Identificador y archivo: `sql-05` · `assets/content/sql/leccion-05.json`
- Qué enseña: `IN`, `BETWEEN`, `LIKE` (`%` y `_`), `ILIKE`, `IS NULL`, por qué `= NULL` no funciona y `COALESCE`.
- Retoma de antes: `WHERE` y operadores lógicos (lección 4).
- Teoría: 430 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Cuántas filas devuelve esta consulta?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Cuántas filas devuelve esta consulta en PostgreSQL?
  3. **Completar** (2 huecos, 5 fichas): Muestra el nombre de los clientes que sí tienen correo registrado.
  4. **Ordenar líneas** (5 líneas): Ordena la consulta de los productos de papelería o muebles que cuestan entre 1 y 100, del más barato al más caro.
  5. **Escribir código** (3 soluciones aceptadas, 1 ejemplos): Muestra el nombre de los clientes que no son de Bogotá y su correo en una columna llamada contacto; si no tienen correo, debe aparecer sin correo.

#### SQL · lección 6: ORDER BY, LIMIT, OFFSET y DISTINCT

- Identificador y archivo: `sql-06` · `assets/content/sql/leccion-06.json`
- Qué enseña: `ORDER BY` (varias columnas, `DESC`, alias), `LIMIT`/`OFFSET` y paginación, `DISTINCT`, dónde van los NULL al ordenar en cada motor.
- Retoma de antes: `WHERE` y `SELECT` con expresiones (lecciones 3 y 4).
- Teoría: 677 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Qué producto muestra esta consulta?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Cuántas filas devuelve esta consulta?
  3. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): En MySQL, ¿qué cliente aparece primero con esta consulta? (Recuerda dónde van los NULL.)
  4. **Ordenar líneas** (4 líneas): Ordena la consulta de los 3 productos más caros.
  5. **Escribir código** (4 soluciones aceptadas, 1 ejemplos): Un sitio web muestra los productos de a 3 por página, del más barato al más caro. Escribe la consulta de la página 2: nombre y precio.

#### SQL · lección 7: INSERT, UPDATE y DELETE

- Identificador y archivo: `sql-07` · `assets/content/sql/leccion-07.json`
- Qué enseña: `INSERT` (con columnas, varias filas), `UPDATE`, `DELETE`, el peligro de olvidar el `WHERE`, `RETURNING` (PostgreSQL).
- Retoma de antes: `SELECT`/`WHERE` para comprobar antes de cambiar (lecciones 3 y 4) y `NULL` (lección 5).
- Teoría: 531 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Cuántas filas modifica esta sentencia?
  2. **Opción múltiple** (4 opciones): ¿Cuál sentencia borra únicamente al cliente con id 6?
  3. **Completar** (2 huecos, 5 fichas): Suma 10 unidades al stock del producto 5 (solo a ese producto).
  4. **Ordenar líneas** (3 líneas): Ordena las sentencias: crear el producto 9, restarle una unidad de stock y borrarlo solo cuando le queden 9.
  5. **Escribir código** (3 soluciones aceptadas, 1 ejemplos): Registra a la cliente con id 7, nombre Laura Mora, ciudad Cali, fecha de registro 2026-02-01 y sin correo (déjalo en NULL).

#### SQL · lección 8: Tipos de datos

- Identificador y archivo: `sql-08` · `assets/content/sql/leccion-08.json`
- Qué enseña: Tipos de datos (enteros, `DECIMAL`, aproximados, texto, fechas, booleanos, JSON), por qué no usar `FLOAT` para dinero, `CAST` y sus diferencias entre motores.
- Retoma de antes: Expresiones y `NULL` (lecciones 3 y 5) e `INSERT` (lección 7).
- Teoría: 483 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (4 opciones): ¿Qué tipo es el adecuado para guardar el precio de un producto en dinero?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Qué muestra esta consulta en MySQL?
  3. **Opción múltiple** (4 opciones): ¿Qué tipo conviene para guardar el teléfono 0987654321?
  4. **Completar** (2 huecos, 5 fichas): Completa las conversiones: una fecha y un número con un decimal.
  5. **Escribir código** (5 soluciones aceptadas, 1 ejemplos): Muestra el nombre de cada producto y su precio redondeado a un número entero, en una columna llamada precio_entero.

#### SQL · lección 9: CREATE TABLE, restricciones y ALTER

- Identificador y archivo: `sql-09` · `assets/content/sql/leccion-09.json`
- Qué enseña: `CREATE TABLE`, `PRIMARY KEY`, `NOT NULL`, `UNIQUE`, `DEFAULT`, `CHECK`, `IDENTITY`/`AUTO_INCREMENT`, `ALTER TABLE`, `DROP TABLE`.
- Retoma de antes: Tipos de datos (lección 8) e `INSERT` (lección 7).
- Teoría: 519 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (4 opciones): ¿Qué restricción impide que una columna se quede sin valor?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Qué ocurre al ejecutar este código en PostgreSQL?
  3. **Completar** (2 huecos, 5 fichas): Crea una tabla de etiquetas con clave primaria y un texto obligatorio.
  4. **Ordenar líneas** (4 líneas): Ordena: crear la tabla, insertar una fila, consultarla y por último borrar la tabla.
  5. **Escribir código** (3 soluciones aceptadas, 1 ejemplos): Crea la tabla proveedores con: id entero y clave primaria, nombre de hasta 50 caracteres que no admita NULL, y pais de hasta 30 caracteres con valor por defecto 'Colombia'.

#### SQL · lección 10: Claves foráneas y relaciones 1:N

- Identificador y archivo: `sql-10` · `assets/content/sql/leccion-10.json`
- Qué enseña: Claves foráneas (`FOREIGN KEY ... REFERENCES`), relación 1:N, errores de integridad, `ON DELETE RESTRICT/CASCADE/SET NULL`.
- Retoma de antes: `CREATE TABLE`, `ALTER TABLE` y claves primarias (lección 9).
- Teoría: 509 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (4 opciones): ¿Para qué sirve una clave foránea?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): Con la clave foránea ya creada, ¿qué pasa al ejecutar este INSERT en MySQL?
  3. **Completar** (2 huecos, 5 fichas): Agrega a detalle_pedido una clave foránea de producto_id hacia productos.
  4. **Ordenar líneas** (3 líneas): Con las claves foráneas ya creadas, ordena las sentencias para borrar al cliente 1 sin que el motor las rechace.
  5. **Escribir código** (3 soluciones aceptadas, 1 ejemplos): Crea la tabla resenas con: id entero y clave primaria, producto_id entero que no admita NULL, comentario de hasta 100 caracteres, y una clave foránea de producto_id hacia productos(id). Usa la forma FOREIGN KEY (...) REFERENCES ....

#### SQL · lección 11: INNER JOIN: unir tablas

- Identificador y archivo: `sql-11` · `assets/content/sql/leccion-11.json`
- Qué enseña: `INNER JOIN` con alias de tabla, encadenar varios `JOIN`, `ON` frente a `WHERE`, el JOIN sin `ON`. ★ Con traza, errores comunes e idea clave.
- Retoma de antes: Claves foráneas (lección 10) y `WHERE`/`ORDER BY` (lecciones 4 y 6).
- Teoría: 752 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Cuántas filas devuelve esta consulta?
  2. **Completar** (2 huecos, 5 fichas): Muestra el id de cada pedido junto al nombre de su cliente.
  3. **Ordenar líneas** (5 líneas): Ordena la consulta de los pedidos pendientes con el nombre del cliente, del más antiguo al más reciente.
  4. **Escribir código** (4 soluciones aceptadas, 1 ejemplos): Esta consulta debería mostrar el id de cada pedido con el nombre de su cliente, pero empareja mal las tablas y devuelve datos equivocados. Corrígela.
  5. **Escribir código** (4 soluciones aceptadas, 1 ejemplos): Muestra el cliente, el producto y la cantidad de cada línea de los pedidos entregados (alias cliente, producto, cantidad), ordenado por cliente y luego por producto. Usa los alias de tabla c (clientes), p (pedidos), d (detalle_pedido) y pr (productos).

#### SQL · lección 12: LEFT, RIGHT, FULL, CROSS y auto-JOIN

- Identificador y archivo: `sql-12` · `assets/content/sql/leccion-12.json`
- Qué enseña: `LEFT`/`RIGHT`/`FULL` `JOIN`, `CROSS JOIN`, auto-`JOIN`, encontrar filas sin pareja con `IS NULL`, filtro en `ON` o en `WHERE`. ★
- Retoma de antes: `INNER JOIN` (lección 11) y `IS NULL` (lección 5).
- Teoría: 900 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Qué cliente devuelve esta consulta?
  2. **Completar** (2 huecos, 5 fichas): Muestra solo los clientes que no tienen ningún pedido.
  3. **Ordenar líneas** (4 líneas): Ordena la consulta de los clientes sin pedidos.
  4. **Escribir código** (4 soluciones aceptadas, 1 ejemplos): Esta consulta debería mostrar TODOS los clientes y la fecha de sus pedidos pendientes (NULL si no tienen), pero solo aparecen los que tienen un pedido pendiente. Corrígela cambiando de lugar el filtro.
  5. **Escribir código** (4 soluciones aceptadas, 1 ejemplos): Muestra el nombre de los clientes que NO tienen ningún pedido entregado (aunque tengan pedidos en otros estados), ordenados por id. Usa los alias c y p y un LEFT JOIN.

#### SQL · lección 13: Funciones de agregación

- Identificador y archivo: `sql-13` · `assets/content/sql/leccion-13.json`
- Qué enseña: `COUNT`, `SUM`, `AVG`, `MIN`, `MAX`, `COUNT(DISTINCT)`, cómo tratan los NULL, `ROUND` y `COALESCE` sobre agregaciones.
- Retoma de antes: `WHERE`, `NULL` y `COALESCE` (lecciones 4 y 5).
- Teoría: 366 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Qué devuelve esta consulta?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Qué devuelve esta consulta?
  3. **Completar** (2 huecos, 5 fichas): Muestra el precio del producto más caro y el del más barato.
  4. **Ordenar líneas** (3 líneas): Ordena la consulta que cuenta los pedidos entregados.
  5. **Escribir código** (2 soluciones aceptadas, 1 ejemplos): Muestra en una sola fila: el número de productos (alias total), la suma de sus unidades en stock (alias stock_total) y el precio promedio redondeado a 2 decimales (alias precio_promedio).

#### SQL · lección 14: GROUP BY: agrupar filas

- Identificador y archivo: `sql-14` · `assets/content/sql/leccion-14.json`
- Qué enseña: `GROUP BY`, una fila por grupo, regla de qué columnas pueden ir en el `SELECT`, orden lógico de ejecución, agrupar con `JOIN`. ★
- Retoma de antes: Agregaciones (lección 13) y `LEFT JOIN` (lección 12).
- Teoría: 696 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Cuántas filas devuelve esta consulta?
  2. **Completar** (2 huecos, 5 fichas): Muestra cuántas unidades en stock hay en cada categoría.
  3. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Qué ocurre al ejecutar esta consulta en MySQL?
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Esta consulta debería mostrar cuántos productos hay en cada categoría, pero da error. Corrígela.
  5. **Escribir código** (5 soluciones aceptadas, 1 ejemplos): Muestra cada cliente (aunque no tenga pedidos) con la cantidad de sus pedidos. Columnas: nombre y pedidos. Ordena por id del cliente. Usa los alias c y p y agrupa por c.id y c.nombre.

#### SQL · lección 15: HAVING: filtrar grupos

- Identificador y archivo: `sql-15` · `assets/content/sql/leccion-15.json`
- Qué enseña: `HAVING` frente a `WHERE`, filtrar grupos, alias en `HAVING` (MySQL sí, PostgreSQL no).
- Retoma de antes: `GROUP BY` y agregaciones (lecciones 13 y 14).
- Teoría: 400 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (4 opciones): ¿Qué cláusula se usa para filtrar grupos ya formados por GROUP BY?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Qué ciudades devuelve esta consulta?
  3. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Qué devuelve esta consulta? (Primero WHERE, luego GROUP BY, luego HAVING.)
  4. **Ordenar líneas** (5 líneas): Ordena la consulta de las categorías con más de 100 unidades en stock, de mayor a menor.
  5. **Escribir código** (4 soluciones aceptadas, 1 ejemplos): Muestra los clientes con 2 o más pedidos: nombre y cantidad de pedidos (alias pedidos), ordenados por nombre. Usa los alias c y p, y agrupa por c.id y c.nombre.

#### SQL · lección 16: Subconsultas

- Identificador y archivo: `sql-16` · `assets/content/sql/leccion-16.json`
- Qué enseña: Subconsultas escalares, con `IN`, correlacionadas con `EXISTS`, en el `FROM`; la trampa de `NOT IN` con NULL. ★
- Retoma de antes: Agregaciones, `GROUP BY` y `JOIN` (lecciones 11 a 15).
- Teoría: 594 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Cuántos productos devuelve esta consulta? (El promedio de precios es 61.4375.)
  2. **Completar** (2 huecos, 5 fichas): Muestra los clientes que tienen algún pedido pendiente.
  3. **Ordenar líneas** (5 líneas): Ordena la consulta que muestra los clientes con algún pedido pendiente.
  4. **Escribir código** (1 soluciones aceptadas, 1 ejemplos): Esta consulta debería mostrar los productos más caros que el promedio, pero da error porque una agregación no puede ir directamente en el WHERE. Corrígela con una subconsulta.
  5. **Escribir código** (3 soluciones aceptadas, 1 ejemplos): Muestra el nombre de los clientes que compraron algún producto de la categoría Tecnología, ordenados por nombre y sin repetir. Usa los alias c, p, d y pr.

#### SQL · lección 17: CASE, UNION, INTERSECT y EXCEPT

- Identificador y archivo: `sql-17` · `assets/content/sql/leccion-17.json`
- Qué enseña: `CASE`, conteo condicional, `UNION`/`UNION ALL`, `INTERSECT` y `EXCEPT` y su disponibilidad en cada versión de MySQL.
- Retoma de antes: Agregaciones y subconsultas (lecciones 13 y 16).
- Teoría: 559 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Qué devuelve esta consulta? (Gana la primera condición verdadera.)
  2. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Cuántas filas devuelve esta consulta?
  3. **Completar** (1 huecos, 4 fichas): Muestra los productos que cuestan más de 30 y además son de Tecnología.
  4. **Ordenar líneas** (5 líneas): Ordena la consulta que clasifica el stock de cada producto.
  5. **Escribir código** (3 soluciones aceptadas, 1 ejemplos): Muestra en una sola fila cuántos pedidos están entregados (alias entregados), cuántos pendientes (alias pendientes) y cuántos tienen cualquier otro estado (alias otros). Usa CASE.

#### SQL · lección 18: Funciones de texto

- Identificador y archivo: `sql-18` · `assets/content/sql/leccion-18.json`
- Qué enseña: `UPPER`, `LOWER`, `CHAR_LENGTH` (y `LENGTH` en bytes en MySQL), `LEFT`, `SUBSTRING`, `POSITION`, `REPLACE`, `TRIM`, `LPAD`, `CONCAT` con NULL.
- Retoma de antes: `WHERE`, `SELECT` con expresiones y NULL (lecciones 3 a 5).
- Teoría: 516 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Qué devuelve esta consulta?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Qué devuelve esta consulta en MySQL?
  3. **Completar** (2 huecos, 5 fichas): Muestra cada cliente en mayúsculas y la cantidad de caracteres de su nombre.
  4. **Ordenar líneas** (5 líneas): Ordena la consulta que cuenta cuántos clientes hay por ciudad escrita en mayúsculas.
  5. **Escribir código** (5 soluciones aceptadas, 1 ejemplos): Muestra el nombre en mayúsculas (alias nombre_mayus) y las 3 primeras letras de la ciudad en minúsculas (alias ciudad_corta) de los clientes cuyo nombre tiene más de 9 caracteres. Ordena por id.

#### SQL · lección 19: Fechas y horas

- Identificador y archivo: `sql-19` · `assets/content/sql/leccion-19.json`
- Qué enseña: Rangos de fechas, `EXTRACT`, sumar días y diferencia de fechas en cada motor, formatear fechas, agrupar por mes.
- Retoma de antes: `GROUP BY`, `HAVING` y funciones (lecciones 14, 15 y 18).
- Teoría: 544 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Cuántos días hay entre las dos fechas?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Cuántos pedidos se hicieron en marzo de 2026?
  3. **Completar** (2 huecos, 5 fichas): Muestra los pedidos hechos en febrero (cualquier año).
  4. **Ordenar líneas** (5 líneas): Ordena la consulta que cuenta los pedidos de cada mes.
  5. **Escribir código** (3 soluciones aceptadas, 1 ejemplos): Muestra los meses en los que hubo 2 o más pedidos y cuántos fueron. Columnas: mes (número del mes) y pedidos. Ordena por mes.

#### SQL · lección 20: Normalización y relaciones muchos a muchos

- Identificador y archivo: `sql-20` · `assets/content/sql/leccion-20.json`
- Qué enseña: Anomalías, 1FN, 2FN y 3FN, relaciones muchos a muchos con tabla de unión y clave compuesta.
- Retoma de antes: Claves foráneas, `JOIN` y el diseño de la tienda (lecciones 10 y 11).
- Teoría: 611 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (4 opciones): ¿Cuál de estas columnas rompe la primera forma normal?
  2. **Opción múltiple** (4 opciones): ¿Qué problema tiene una tabla pedidos(id, cliente_nombre, cliente_ciudad) donde cada pedido repite los datos de su cliente?
  3. **Opción múltiple** (4 opciones): ¿Cómo se representa una relación muchos a muchos entre dos tablas?
  4. **Completar** (2 huecos, 5 fichas): Completa la creación de la tabla de unión entre productos y etiquetas.
  5. **Escribir código** (3 soluciones aceptadas, 1 ejemplos): Ya existe la tabla etiquetas(id, nombre). Crea la tabla de unión producto_etiqueta con producto_id y etiqueta_id (enteros, no nulos), clave primaria compuesta por ambas y claves foráneas hacia productos(id) y etiquetas(id).

#### SQL · lección 21: Índices y EXPLAIN

- Identificador y archivo: `sql-21` · `assets/content/sql/leccion-21.json`
- Qué enseña: Qué es un índice, `CREATE INDEX`, `EXPLAIN`, índices únicos y compuestos, cuándo no se usa un índice, `DROP INDEX` en cada motor.
- Retoma de antes: `WHERE`, `JOIN` y claves (lecciones 4, 10 y 11).
- Teoría: 572 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (4 opciones): ¿Sobre qué columna conviene crear un índice?
  2. **Opción múltiple** (4 opciones): ¿Cuál de estas condiciones NO puede aprovechar un índice normal sobre la columna nombre?
  3. **Completar** (2 huecos, 5 fichas): Crea un índice sobre la columna cliente_id de la tabla pedidos.
  4. **Ordenar líneas** (4 líneas): Ordena: crear una tabla, crearle un índice, borrar el índice y por último borrar la tabla.
  5. **Escribir código** (2 soluciones aceptadas, 1 ejemplos): Las consultas buscan pedidos por cliente y luego por fecha. Crea un índice compuesto llamado idx_pedidos_cliente_fecha sobre pedidos con las columnas cliente_id y fecha (en ese orden).

#### SQL · lección 22: Vistas

- Identificador y archivo: `sql-22` · `assets/content/sql/leccion-22.json`
- Qué enseña: `CREATE VIEW`, vistas actualizables y `WITH CHECK OPTION`, `CREATE OR REPLACE`, `DROP VIEW` y vistas materializadas (PostgreSQL).
- Retoma de antes: `JOIN`, `GROUP BY` y consultas complejas (lecciones 11 a 14).
- Teoría: 481 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (4 opciones): ¿Qué guarda una vista normal?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Cuántas filas tiene la vista al final? (La vista se evalúa cada vez que se usa.)
  3. **Completar** (2 huecos, 5 fichas): Crea una vista con los pedidos pendientes.
  4. **Ordenar líneas** (5 líneas): Ordena: crear una vista con el valor de inventario por categoría y luego consultarla.
  5. **Escribir código** (4 soluciones aceptadas, 1 ejemplos): Crea una vista llamada v_resumen_clientes con dos columnas: nombre del cliente y pedidos (cuántos pedidos tiene; los clientes sin pedidos deben aparecer con 0). Usa los alias c y p.

#### SQL · lección 23: Transacciones

- Identificador y archivo: `sql-23` · `assets/content/sql/leccion-23.json`
- Qué enseña: `BEGIN`/`COMMIT`/`ROLLBACK`, ACID, qué pasa tras un error dentro de una transacción en cada motor, DDL transaccional, `SAVEPOINT`, aislamiento.
- Retoma de antes: `INSERT`/`UPDATE`, restricciones `CHECK` (lecciones 7 y 9).
- Teoría: 913 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple** (4 opciones): ¿Qué hace ROLLBACK?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): La tabla cuentas tiene a Ana (id 1) con saldo 500 y a Luis (id 2) con 100. ¿Qué muestra la última consulta?
  3. **Completar** (1 huecos, 4 fichas): Confirma la transferencia de 100 de Ana a Luis.
  4. **Ordenar líneas** (3 líneas): Ordena para probar un cambio en la cuenta de Ana y deshacerlo, dejando su saldo intacto.
  5. **Escribir código** (4 soluciones aceptadas, 1 ejemplos): Transfiere 150 de la cuenta 1 a la cuenta 2 como una sola transacción confirmada (primero resta a la cuenta 1 y después suma a la cuenta 2).

#### SQL · lección 24: CTE y funciones de ventana

- Identificador y archivo: `sql-24` · `assets/content/sql/leccion-24.json`
- Qué enseña: CTE con `WITH`, CTE recursivas, funciones de ventana (`OVER`, `PARTITION BY`, `ROW_NUMBER`, `RANK`, `LAG`, acumulados).
- Retoma de antes: Subconsultas, agregaciones y `GROUP BY` (lecciones 13, 14 y 16).
- Teoría: 959 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Qué producto aparece en la primera fila y qué puesto tiene?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Qué devuelve esta consulta?
  3. **Completar** (2 huecos, 5 fichas): Muestra cada producto junto al stock total de su categoría.
  4. **Ordenar líneas** (5 líneas): Ordena la consulta que cuenta los productos caros por categoría usando una CTE.
  5. **Escribir código** (3 soluciones aceptadas, 1 ejemplos): Muestra el producto más caro de cada categoría (columnas nombre, categoria y precio), ordenado por categoría. Usa ROW_NUMBER y una CTE.

#### SQL · lección 25: Lo propio de PostgreSQL

- Identificador y archivo: `sql-25` · `assets/content/sql/leccion-25.json`
- Qué enseña: Lo propio de PostgreSQL: `::`, `ON CONFLICT` (UPSERT), `DISTINCT ON`, `STRING_AGG`, `generate_series`, `JSONB`.
- Retoma de antes: `INSERT`, `RETURNING`, `JOIN` externos y vistas (lecciones 7, 12 y 22).
- Teoría: 698 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Qué devuelve esta consulta?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Qué devuelve esta consulta?
  3. **Completar** (2 huecos, 5 fichas): Inserta el producto 8 y, si ya existe, actualiza su precio y su stock.
  4. **Ordenar líneas** (4 líneas): Ordena la consulta que muestra el producto más caro de cada categoría con DISTINCT ON.
  5. **Escribir código** (2 soluciones aceptadas, 1 ejemplos): Sube un 10 % el precio de los productos de la categoría Papelería (precio * 1.1) y haz que la misma sentencia devuelva id, nombre y el precio nuevo con RETURNING.

#### SQL · lección 26: Lo propio de MySQL

- Identificador y archivo: `sql-26` · `assets/content/sql/leccion-26.json`
- Qué enseña: Lo propio de MySQL: `AUTO_INCREMENT` y `LAST_INSERT_ID`, `INSERT IGNORE`, `ON DUPLICATE KEY UPDATE`, `GROUP_CONCAT`, `DELETE ... LIMIT`, `ENUM`.
- Retoma de antes: UPSERT de PostgreSQL (lección 25), tipos y restricciones (lecciones 8 y 9).
- Teoría: 626 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Qué devuelve esta consulta?
  2. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): ¿Qué muestra la última consulta? (El producto 1 ya existe.)
  3. **Completar** (2 huecos, 5 fichas): Inserta el producto 8 y, si ya existe, actualiza su precio y su stock.
  4. **Ordenar líneas** (3 líneas): Ordena para crear la tabla de visitas y registrar primero «inicio» y después «contacto».
  5. **Escribir código** (2 soluciones aceptadas, 1 ejemplos): Muestra cada ciudad con los nombres de sus clientes en una sola celda, separados por coma y espacio y en orden alfabético. Columnas: ciudad y clientes. Ordena por ciudad.

#### SQL · lección 27: Mini-proyecto: inventario con proveedores

- Identificador y archivo: `sql-27` · `assets/content/sql/leccion-27.json`
- Qué enseña: Proyecto de inventario: diseño con proveedores y movimientos, stock calculado con `CASE`, transacciones y detección de diferencias con CTE y `LEFT JOIN`.
- Retoma de antes: Casi todo el curso: `JOIN`, `GROUP BY`, `HAVING`, `CASE`, CTE y claves foráneas.
- Teoría: 602 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): Con las tablas del proyecto, ¿cuántas unidades han entrado en total?
  2. **Completar** (2 huecos, 5 fichas): Calcula el stock según los movimientos de cada producto (las entradas suman y las salidas restan).
  3. **Ordenar líneas** (4 líneas): Registra un proveedor nuevo, una entrada de 20 Audífonos (producto 8), súmala al stock y consulta el stock resultante.
  4. **Escribir código** (3 soluciones aceptadas, 1 ejemplos): Muestra los proveedores que han entregado más de 100 unidades (solo cuentan las entradas): columnas nombre y unidades, de mayor a menor. Usa los alias pv y m.
  5. **Escribir código** (2 soluciones aceptadas, 1 ejemplos): Muestra los productos cuyo stock registrado no coincide con el calculado por movimientos (los productos sin movimientos cuentan como 0). Columnas: nombre, registrado y calculado. Ordena por nombre. Usa una CTE llamada calc y los alias p y c.

#### SQL · lección 28: Mini-proyecto: ventas y reportes

- Identificador y archivo: `sql-28` · `assets/content/sql/leccion-28.json`
- Qué enseña: Proyecto de ventas: vista de totales por pedido, ingresos por mes, mejores clientes y porcentaje del total con funciones de ventana.
- Retoma de antes: Vistas, fechas, agregaciones, `JOIN` y ventanas (lecciones 11 a 24).
- Teoría: 528 palabras, con ejemplos en bloques de código.
- Ejercicios (5), de menor a mayor dificultad:
  1. **Opción múltiple (predecir la salida / seguir el programa)** (4 opciones): Con la vista v_ventas, ¿cuántos pedidos tienen un total mayor a 100?
  2. **Completar** (2 huecos, 5 fichas): Calcula cuánto se ha vendido en cada estado de pedido.
  3. **Ordenar líneas** (5 líneas): Ordena la consulta de los 2 clientes que más han gastado (sin contar los pedidos cancelados).
  4. **Escribir código** (3 soluciones aceptadas, 1 ejemplos): Muestra por mes (número del mes) cuántos pedidos hubo y cuánto se vendió, sin contar los cancelados. Columnas: mes, pedidos e ingresos. Ordena por mes. Usa la vista v_ventas.
  5. **Escribir código** (3 soluciones aceptadas, 1 ejemplos): Para cada pedido no cancelado, muestra su número (pedido), su total y qué porcentaje representa de las ventas totales con un decimal (alias porcentaje). Ordena por pedido.

<!-- DETALLE-LECCIONES:FIN -->

---

## Notas para decidir después

- Las lecciones de cada curso son una propuesta inicial: se pueden dividir, unir o reordenar sin romper el resto.
- Pendiente de definir cuántas lecciones tendrá cada curso en el primer lanzamiento.
