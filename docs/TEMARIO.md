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
- Orden de cursos: Lógica y estructuras de datos → Git, GitHub y consola → Python → PHP → SQL → HTML y CSS → JavaScript → Laravel → Java → COBOL → Fortran.

---

## 1. Lógica y estructuras de datos

**Bloque A: pensar como programador**
1. Qué es un algoritmo
2. Pseudocódigo y diagramas de flujo
3. Variables y tipos de datos
4. Operadores aritméticos, de comparación y lógicos
5. Condicionales (si / si no)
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
1. Qué es una consola y cómo abrir Git Bash
2. Moverse: `pwd`, `ls`, `cd`
3. Rutas absolutas y relativas
4. Crear y organizar: `mkdir`, `touch`, `cp`, `mv`
5. Borrar con cuidado: `rm`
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
1. Hola mundo e intérprete
2. Variables y tipos
3. Entrada y salida: `input`, `print`
4. Operadores
5. Cadenas y f-strings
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

## Notas para decidir después

- Las lecciones de cada curso son una propuesta inicial: se pueden dividir, unir o reordenar sin romper el resto.
- Pendiente de definir cuántas lecciones tendrá cada curso en el primer lanzamiento.
