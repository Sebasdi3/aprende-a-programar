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
- **Estado actual:** las primeras 15 lecciones (Lógica 1–5, Git 1–5 y Python 1–5) ya están redactadas y se marcan con ✅ en las listas de abajo. Se redactaron con 5 ejercicios cada una (el formato admite de 3 a 5); si se prefiere seguir al pie de la letra la regla de arriba (3 en teoría, 4 en práctica), se pueden recortar. El detalle de cada lección redactada (temas, estructura y descripción de sus ejercicios) está en la sección «Lecciones ya redactadas» al final de este documento.
- Orden de cursos: Lógica y estructuras de datos → Git, GitHub y consola → Python → PHP → SQL → HTML y CSS → JavaScript → Laravel → Java → COBOL → Fortran.

---

## 1. Lógica y estructuras de datos

**Bloque A: pensar como programador**
1. Qué es un algoritmo ✅
2. Pseudocódigo y diagramas de flujo ✅
3. Variables y tipos de datos ✅
4. Operadores aritméticos, de comparación y lógicos ✅
5. Condicionales (si / si no) ✅
6. Ciclos (mientras, para)
7. Seguir un programa a mano con tablas de seguimiento
8. Funciones y dividir un problema en partes

**Bloque B: estructuras de datos**
9. Listas y arreglos
10. Cadenas de texto
11. Diccionarios (mapas) y conjuntos
12. Pilas y colas
13. Listas enlazadas
14. Árboles
15. Grafos (introducción)

**Bloque C: algoritmos**
16. Búsqueda (lineal y binaria)
17. Ordenamiento (burbuja, selección, inserción, rápido)
18. Recursión
19. Complejidad: introducción a la notación Big O

**Mini-proyecto:** adivina el número y agenda de contactos, ambos en pseudocódigo.

---

## 2. Git, GitHub y consola

**Bloque A: consola Git Bash**
1. Qué es una consola y cómo abrir Git Bash ✅
2. Moverse: `pwd`, `ls`, `cd` ✅
3. Rutas absolutas y relativas ✅
4. Crear y organizar: `mkdir`, `touch`, `cp`, `mv` ✅
5. Borrar con cuidado: `rm` ✅
6. Ver y escribir archivos: `cat`, `less`, `echo`, redirección `>`
7. Tuberías y búsqueda básica: `|`, `grep`
8. Atajos y trucos (tabulador, historial, `clear`)

**Bloque B: Git**
9. Qué es el control de versiones
10. Instalar y configurar Git (nombre y correo)
11. Primer repositorio: `git init`, `git status`
12. Guardar cambios: `git add`, `git commit`
13. Ver el historial: `git log`, `git diff`
14. Ignorar archivos con `.gitignore`
15. Deshacer cambios: `restore`, `reset`, `revert`
16. Ramas: `branch`, `switch`
17. Unir ramas: `merge`
18. Resolver conflictos
19. Guardar trabajo a medias: `stash`
20. Etiquetas y versiones (`tag`)

**Bloque C: GitHub**
21. Qué es GitHub y crear una cuenta
22. Crear un repositorio (público y privado)
23. `clone`, `remote`, `push`, `pull`, `fetch`
24. Autenticación: HTTPS con token y llaves SSH
25. README y Markdown
26. Issues
27. Ramas y Pull Requests
28. Forks y colaborar en proyectos ajenos
29. Licencias
30. Seguridad: no subir contraseñas ni llaves
31. GitHub Actions (introducción)

**Bloque D: GitHub Desktop**
32. Instalar e iniciar sesión
33. Clonar y crear repositorios
34. Hacer commits desde la interfaz
35. Ramas y Pull Requests desde la interfaz
36. Push, pull y sincronizar
37. Historial y deshacer cambios
38. Resolver conflictos con la interfaz
39. Cuándo usar consola y cuándo usar Desktop

**Mini-proyecto:** subir un proyecto propio a GitHub, crear una rama, hacer un Pull Request y unirlo.

---

## 3. Python

Las lecciones marcadas con ★ son **temas de énfasis**: llevan explicaciones más detalladas y ejercicios más difíciles y prácticos (ver más abajo).

**Bloque A: fundamentos**
1. Hola mundo e intérprete ✅
2. Variables y tipos ✅
3. Entrada y salida: `input`, `print` ✅
4. Operadores ✅
5. Cadenas y f-strings ✅
6. ★ Métodos de cadenas en profundidad (`split`, `join`, `replace`, `strip`, `find`, cortes, `format`...)
7. Condicionales
8. Ciclos `while` y `for`, `range`
9. Listas
10. Tuplas
11. Diccionarios
12. Conjuntos
13. ★ Funciones: parámetros, retorno y valores por defecto
14. ★ Funciones avanzadas: `*args`, `**kwargs`, `lambda`, recursión y funciones como valores
15. Alcance de variables
16. Comprensiones de listas

**Bloque B: programas más sólidos**
17. Manejo de errores: `try` / `except`
18. ★ Archivos: leer y escribir
19. ★ Archivos externos: rutas con `pathlib`, `with`, codificación y archivos de texto vs. binarios
20. ★ Serialización: JSON, CSV y `pickle`
21. ★ **Modularización:** módulos e `import`
22. ★ Paquetes: carpetas, `__init__.py` y `if __name__ == "__main__"`
23. Entornos virtuales y `pip`
24. Biblioteca estándar: `datetime`, `random`, `os`
25. Pruebas con `unittest` / `pytest`

**Bloque C: programación orientada a objetos**
26. Clases y objetos
27. ★ Herencia
28. ★ Herencia múltiple, `super()` y orden de resolución (MRO)
29. ★ Polimorfismo
30. Encapsulamiento
31. Métodos especiales y propiedades

**Bloque D: aplicaciones**
32. Interfaces gráficas con Tkinter
33. Bases de datos con SQLite
34. Consumir APIs con `requests`

**Bloque E: proyectos grandes**
35. Calculadora con interfaz gráfica
36. Lista de tareas
37. Sistema de contaduría
38. Caja registradora de supermercado
39. Inventario de almacén mayorista

**Bloque F: avanzado, crear un LLM**
40. NumPy básico
41. Probabilidad y modelos de lenguaje simples (n-gramas)
42. Tokenización
43. Una red neuronal simple desde cero
44. Introducción a PyTorch: tensores, gradientes automáticos y un ciclo de entrenamiento
45. Rehacer la misma red neuronal con PyTorch y comparar con la versión de NumPy
46. Embeddings
47. Atención y mini Transformer
48. Entrenar un modelo pequeño y generar texto

**Bloque G: OCR, convertir imágenes y archivos a texto**

Primero se usa un OCR ya hecho para entender cómo funciona; después se construye uno propio desde cero. Todo corre sin internet y con los archivos solo en el equipo.

*Etapa 1: usar un OCR ya hecho*
49. Qué es el OCR y cómo funciona (de píxeles a letras)
50. Leer texto de una imagen con Tesseract y `pytesseract`
51. Probar PaddleOCR y comparar resultados
52. Mejorar la lectura: preprocesar imágenes (escala de grises, contraste, binarización, rotación) con Pillow y OpenCV
53. Medir la calidad: tasa de error de caracteres y de palabras
54. Extraer texto de PDF, Word y archivos de texto (`PyMuPDF`, `python-docx`) y OCR para PDF escaneados
55. Guardar el resultado: `.txt`, JSON y SQLite, con el nombre del archivo original, la fecha y la página
56. Procesar carpetas completas por lotes, con barra de progreso y manejo de errores

*Etapa 2: crear tu propio OCR desde cero*
57. Un OCR "a mano" sin inteligencia artificial: binarizar, separar líneas y separar caracteres
58. Reconocer caracteres comparando con plantillas
59. Preparar los datos: generar texto sintético (tipografías, ruido, rotaciones) y recortar campos de documentos reales
60. Etiquetar tus propios recortes con una herramienta local
61. Una red neuronal para caracteres sueltos (primero dígitos, luego letras y acentos)
62. Entrenar, evaluar y mejorar: sobreajuste y aumento de datos
63. Leer una línea completa de una vez: CRNN y CTC
64. Entrenar tu modelo de líneas con datos sintéticos y afinarlo con recortes reales
65. Detectar y leer los campos de un documento de formato fijo (cédula, RIF)
66. Comparar tu OCR con Tesseract y PaddleOCR y decidir cuál usar en cada caso

*Etapa 3: el asistente completo*
67. Buscar en el texto guardado (búsqueda de palabras y búsqueda por similitud con embeddings)
68. Preguntarle a un LLM sobre los documentos guardados (recuperar los fragmentos relevantes y responder con ellos)
69. Interfaz gráfica final: arrastrar archivos, ver el texto extraído, buscar y preguntar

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

1. Qué es PHP y cómo se ejecuta (servidor local)
2. Sintaxis, variables y tipos
3. Operadores
4. Condicionales y ciclos
5. Funciones
6. Arreglos y arreglos asociativos
7. Cadenas
8. Formularios: GET y POST
9. Sesiones y cookies
10. Archivos
11. Programación orientada a objetos
12. Namespaces, autoload y Composer
13. PDO y MySQL
14. CRUD completo
15. Seguridad: XSS, inyección SQL y contraseñas con hash
16. APIs con JSON

**Mini-proyecto:** inventario web con inicio de sesión.

---

## 5. SQL

1. Qué es una base de datos relacional
2. Tablas, filas y columnas
3. `SELECT`
4. `WHERE`, `ORDER BY`, `LIMIT`
5. `INSERT`, `UPDATE`, `DELETE`
6. Tipos de datos
7. `CREATE TABLE`, claves primarias y restricciones
8. Claves foráneas
9. `JOIN`
10. `GROUP BY` y funciones de agregación
11. `HAVING`
12. Subconsultas
13. Funciones de texto y fecha
14. Normalización y diseño de bases de datos
15. Índices
16. Vistas
17. Transacciones
18. PostgreSQL (el motor que usa Supabase)

**Mini-proyecto:** base de datos de inventario y contabilidad.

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
**Resumen:** Lógica y estructuras de datos: 5 lecciones, Git, GitHub y consola: 5 lecciones, Python: 5 lecciones (total 15).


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

<!-- DETALLE-LECCIONES:FIN -->

---

## Notas para decidir después

- Las lecciones de cada curso son una propuesta inicial: se pueden dividir, unir o reordenar sin romper el resto.
- Pendiente de definir cuántas lecciones tendrá cada curso en el primer lanzamiento.
