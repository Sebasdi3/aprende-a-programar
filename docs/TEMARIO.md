# Temario completo de ProgramApp

Documento de referencia para el contenido de la app. Cualquier lección nueva debe seguir estas reglas y encajar en este orden.

## Reglas generales

- Cada lección tiene teoría corta y de 3 a 5 ejercicios distintos.
- Los ejercicios son **acumulativos**: combinan la lección actual con las anteriores. Lo importante es que el código funcione, incluso en interfaces gráficas.
- La dificultad sube de forma gradual. Cada curso sigue la ruta estándar del lenguaje, desde "hola mundo" hasta proyectos grandes.
- Cada curso cierra con un mini-proyecto y trae una **referencia rápida** que se puede consultar sin internet.
- La teoría puede incluir videos descargados para uso personal.
- Orden de cursos: Lógica y estructuras de datos → Git, GitHub y consola → Python → PHP → SQL → HTML y CSS → JavaScript → Laravel → Java → Fortran.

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

**Bloque A: fundamentos**
1. Hola mundo e intérprete
2. Variables y tipos
3. Entrada y salida: `input`, `print`
4. Operadores
5. Cadenas y f-strings
6. Condicionales
7. Ciclos `while` y `for`, `range`
8. Listas
9. Tuplas
10. Diccionarios
11. Conjuntos
12. Funciones: parámetros, retorno y valores por defecto
13. Alcance de variables
14. Comprensiones de listas

**Bloque B: programas más sólidos**
15. Manejo de errores: `try` / `except`
16. Archivos: leer y escribir
17. JSON y CSV
18. **Modularización:** módulos, `import`, carpetas, paquetes, `__init__.py`, `if __name__ == "__main__"`
19. Entornos virtuales y `pip`
20. Biblioteca estándar: `datetime`, `random`, `os`, `pathlib`
21. Pruebas con `unittest` / `pytest`

**Bloque C: programación orientada a objetos**
22. Clases y objetos
23. Herencia
24. Polimorfismo y encapsulamiento
25. Métodos especiales y propiedades

**Bloque D: aplicaciones**
26. Interfaces gráficas con Tkinter
27. Bases de datos con SQLite
28. Consumir APIs con `requests`

**Bloque E: proyectos grandes**
29. Calculadora con interfaz gráfica
30. Lista de tareas
31. Sistema de contaduría
32. Caja registradora de supermercado
33. Inventario de almacén mayorista

**Bloque F: avanzado, crear un LLM**
34. NumPy básico
35. Probabilidad y modelos de lenguaje simples (n-gramas)
36. Tokenización
37. Una red neuronal simple desde cero
38. Embeddings
39. Atención y mini Transformer
40. Entrenar un modelo pequeño y generar texto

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

## 10. Fortran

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
