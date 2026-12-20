"""Lecciones 1 a 5 del curso de SQL: fundamentos, SELECT, WHERE, IN/BETWEEN/LIKE/NULL."""
from comun import *

# ---------------------------------------------------------------- 1 (PostgreSQL)
t = P(
"Imagina un archivador de oficina. Cada cajón guarda un tipo de fichas: uno las de los clientes, otro las de los productos, otro las de los pedidos. Una base de datos es ese archivador, pero dentro de un computador: guarda información de forma organizada para poder encontrarla, cambiarla y relacionarla muy rápido, aunque haya millones de fichas y muchas personas trabajando a la vez.",
"Una base de datos relacional guarda la información en tablas. Cada tabla es un cajón (por ejemplo clientes), cada fila es una ficha (un cliente) y cada columna es un dato de la ficha (su nombre, su ciudad). Las tablas se relacionan entre sí; de ahí lo de «relacional». Casi todas las apps y páginas web que usas tienen una detrás.",
"¿Y por qué no usar una hoja de cálculo? Porque una base de datos garantiza reglas (no puede haber dos clientes con el mismo id), aguanta muchos usuarios a la vez sin que se pisen y responde rápido con millones de filas.",
"El programa que guarda los datos y los atiende se llama motor de bases de datos (o SGBD). Piensa en un restaurante: tú eres el cliente, el mesero toma tu pedido y la cocina es el motor. Para pedirle algo al motor se necesita un idioma común: ese idioma es SQL (Structured Query Language, «lenguaje de consulta estructurado»).",
"En este curso aprenderás SQL con los dos motores gratuitos más usados del mundo: PostgreSQL y MySQL. El 90 % del lenguaje es idéntico en ambos y un 10 % cambia. Las lecciones impares practican con PostgreSQL y las pares con MySQL, pero la teoría siempre te dice en qué se diferencian. Así sales sabiendo trabajar con cualquiera de los dos.",
"Para escribir SQL te conectas al motor con un programa de consola (el cliente) y escribes tus órdenes. Así se entra a la base `tienda` del curso:",
codigo("psql -U postgres -d tienda      -- PostgreSQL\nmysql -u root -p tienda         -- MySQL"),
"Una orden SQL se llama sentencia y termina con punto y coma. La más sencilla: pedirle al motor que calcule algo.",
ej("SELECT 2 + 3 AS suma;", "pg"),
"Las palabras como SELECT se llaman palabras clave. No importa si las escribes en mayúsculas o minúsculas (`select` funciona igual), pero por costumbre se escriben en MAYÚSCULAS para distinguirlas de tus nombres. Los textos van entre comillas simples: `'Hola'`. Y todo lo que escribas después de dos guiones (`--`) es un comentario: el motor lo ignora.",
ej("SELECT 'Hola, SQL' AS saludo;  -- esto es un comentario", "pg"),
"Dos detalles: `AS saludo` le pone nombre a la columna del resultado (se llama alias), y una sentencia puede ocupar varias líneas; solo el `;` marca el final. En este curso los resultados se muestran siempre con el mismo formato sencillo (nombres de columna arriba, una línea por fila abajo), aunque cada cliente real los dibuje un poco distinto.",
)
L = Leccion(1, "Qué es una base de datos y qué es SQL", "pg", t)
L.mc("¿Qué es un motor de bases de datos (SGBD)?",
     "El programa que guarda los datos y responde a las sentencias SQL",
     ["El lenguaje con el que se escriben las consultas", "Una tabla muy grande con todos los datos", "El archivo donde se guardan las contraseñas"])
L.mc("¿Qué muestra esta consulta?", "14", ["20", "24", "9"], codigo="SELECT 2 + 3 * 4;", calc=unico)
L.fill("Completa para mostrar el texto Hola con el nombre de columna saludo.",
       "___ 'Hola' ___ saludo;", ["SELECT", "AS"], ["FROM", "WHERE", "SET"],
       ref="SELECT 'Hola' AS saludo", cols=True)
L.orden("Ordena la sentencia que muestra el texto y la suma con sus nombres de columna.",
        ["SELECT 'Hola' AS saludo,", "10 + 5 AS suma;"])
L.codigo("Escribe una consulta que muestre el texto Hola, SQL en una columna llamada saludo.",
         ["SELECT 'Hola, SQL' AS saludo;", "SELECT 'Hola, SQL' saludo;"], cols=True,
         pista="Las palabras van entre comillas simples y el alias se escribe después de AS.")
L.guardar()

# ---------------------------------------------------------------- 2 (MySQL)
t = P(
"Ya sabes que una base de datos guarda la información en tablas. Veamos una de cerca. Esta es la tabla `clientes` de la base `tienda`, la que usaremos durante todo el curso (la orden `SELECT * FROM clientes` significa «muéstrame todo lo que hay en la tabla clientes»; la estudiaremos a fondo en la próxima lección):",
ej("SELECT * FROM clientes;", "my"),
"Observa la estructura. Cada columna tiene un nombre y guarda un único tipo de dato (números, textos, fechas). Cada fila es un registro: un cliente completo. El orden de las filas no importa; el de las columnas, tampoco. Para el motor una tabla es un conjunto de filas.",
"Mira la columna `id`. Es la clave primaria: un valor que identifica una única fila y nunca se repite. Piensa en tu número de cédula o de pasaporte: dos personas pueden llamarse igual, pero su documento es único. Gracias a la clave primaria sabemos exactamente de qué cliente hablamos aunque haya dos «Ana Gómez».",
"Fíjate también en la columna `correo`: María y Sofía tienen la palabra NULL. NULL no es un cero ni un texto vacío; significa «no hay dato» (no sabemos su correo). Es uno de los conceptos que más confunden y le dedicaremos tiempo.",
"La base de datos `tienda` tiene cuatro tablas. No tienes que memorizarlas, vuelve aquí cuando las necesites:",
"clientes (id, nombre, ciudad, correo, fecha_registro): las personas que compran.\nproductos (id, nombre, categoria, precio, stock): lo que se vende.\npedidos (id, cliente_id, fecha, estado): cada compra, hecha por un cliente.\ndetalle_pedido (pedido_id, producto_id, cantidad): qué productos y cuántos lleva cada pedido.",
"¿Ves la gracia? `pedidos` no repite el nombre del cliente: solo guarda `cliente_id`, el id de la ficha en `clientes`. Así, si Ana cambia de ciudad, se corrige en un solo lugar. Esa conexión entre tablas por medio de ids es lo que hace «relacional» a la base. En `detalle_pedido` ninguna columna sola identifica la fila: la clave es la pareja (pedido_id, producto_id), una clave compuesta.",
"Para explorar qué tablas y columnas existen, cada motor tiene sus propios comandos. En MySQL:",
ej("SHOW TABLES;", "my"),
ej("DESCRIBE productos;", "my"),
"En PostgreSQL se usa, dentro de psql, `\\dt` para listar las tablas y `\\d productos` para describir una. Son comandos propios de cada cliente, no sentencias SQL estándar. Y aquí aparece la primera diferencia entre motores, pero no será la última: lo que cambia casi siempre son detalles como estos.",
)
L = Leccion(2, "Tablas, filas y columnas: la base «tienda»", "my", t)
L.mc("En la tabla clientes, ¿qué representa cada fila?", "Un cliente completo, con todos sus datos",
     ["Un dato suelto, como la ciudad", "El nombre de una columna", "Una relación con otra tabla"])
L.mc("¿Cuántas columnas y cuántas filas tiene el resultado de esta consulta?", "5 columnas y 8 filas",
     ["8 columnas y 5 filas", "5 columnas y 5 filas", "4 columnas y 8 filas"],
     codigo="SELECT * FROM productos;", calc=lambda r: f"{len(r.cols)} columnas y {len(r.filas)} filas")
L.mc("En detalle_pedido, ¿qué identifica de forma única cada fila?",
     "La pareja pedido_id y producto_id juntas",
     ["Solo pedido_id", "Solo cantidad", "No hay forma de identificarla"])
L.orden("Ordena la sentencia que muestra todas las filas y columnas de pedidos.",
        ["SELECT *", "FROM pedidos;"])
L.codigo("Escribe la consulta que muestra todas las columnas y todas las filas de la tabla pedidos.",
         ["SELECT * FROM pedidos;"], pista="SELECT * significa «todas las columnas».")
L.guardar()

# ---------------------------------------------------------------- 3 (PostgreSQL)
t = P(
"SELECT es la sentencia que más vas a escribir: sirve para consultar datos. No cambia nada en la base; solo lee y te devuelve una tabla de resultados. Su forma básica es «elige estas columnas FROM esta tabla».",
ej("SELECT nombre, precio FROM productos;", "pg"),
"Las columnas salen en el orden en que las escribes, no en el orden en que están guardadas. Si quieres todas, usas el asterisco: `SELECT * FROM productos`. En pruebas rápidas es cómodo, pero en programas reales conviene nombrar las columnas: es más claro y no se rompe si luego alguien agrega una.",
"Puedes calcular valores nuevos con operadores (`+ - * /`) sobre las columnas. El resultado es una columna calculada y le pones nombre con un alias (`AS`). Si el alias tiene espacios o tildes, va entre comillas dobles en PostgreSQL (en MySQL se usan acentos graves: `` `precio final` ``):",
ej("SELECT nombre, precio * stock AS valor_en_bodega FROM productos;", "pg"),
ej("SELECT nombre, precio * 1.19 AS \"Precio con IVA\" FROM productos;", "pg"),
"Ojo con un error muy común: olvidar la coma entre dos columnas. No da error: el motor entiende que la segunda palabra es el alias de la primera.",
ej("SELECT nombre precio FROM productos;", "pg"),
"Aquí sale una sola columna, que contiene los nombres pero se llama «precio». Si el resultado tiene menos columnas de las que esperabas, revisa las comas.",
"Para unir textos hay dos caminos. `CONCAT(a, b)` funciona en PostgreSQL y en MySQL. El operador `||` es el estándar en PostgreSQL, pero en MySQL significa OR, así que da un resultado absurdo:",
ej("SELECT 'Hola' || ' ' || 'SQL' AS texto;", "pg", etiq=True),
ej("SELECT 'Hola' || ' ' || 'SQL' AS texto;", "my", etiq=True),
"Regla práctica: usa `CONCAT` si quieres que tu código sirva en los dos motores.",
"Otra diferencia importante son las divisiones entre números enteros. PostgreSQL devuelve un entero (descarta los decimales); MySQL devuelve el resultado con decimales:",
ej("SELECT 7 / 2 AS resultado;", "pg", etiq=True),
ej("SELECT 7 / 2 AS resultado;", "my", etiq=True),
"Si quieres decimales en PostgreSQL, haz que uno de los números lo sea: `7 / 2.0`. Y puedes ejecutar un SELECT sin FROM cuando solo quieres calcular, como hiciste en la primera lección.",
)
L = Leccion(3, "SELECT: elegir y calcular columnas", "pg", t)
L.mc("¿Qué muestra esta consulta en PostgreSQL?", "3", ["3.5", "4", "2"], codigo="SELECT 7 / 2;", calc=unico)
L.mc("¿Cuántas columnas devuelve esta consulta (¡mira bien las comas!)?", "1", ["2", "0", "Da un error"],
     codigo="SELECT nombre precio FROM productos;", calc=lambda r: str(len(r.cols)))
L.fill("Muestra el nombre de cada producto y su precio con IVA del 19 % en una columna llamada con_iva.",
       "SELECT ___, precio * ___ AS con_iva FROM productos;", ["nombre", "1.19"], ["0.19", "iva", "precio"],
       ref="SELECT nombre, precio * 1.19 AS con_iva FROM productos", cols=True)
L.orden("Ordena la consulta que muestra el nombre y el valor total del stock de cada producto.",
        ["SELECT nombre,", "precio * stock AS valor_total", "FROM productos;"])
L.codigo("Muestra el nombre de cada producto y su precio con un 10 % de descuento (precio * 0.9) en una columna llamada precio_final.",
         ["SELECT nombre, precio * 0.9 AS precio_final FROM productos;",
          "SELECT nombre, precio * 0.90 AS precio_final FROM productos;",
          "SELECT nombre, precio * 0.9 precio_final FROM productos;"], cols=True,
         pista="Multiplica la columna precio por 0.9 y ponle alias con AS.")
L.guardar()

# ---------------------------------------------------------------- 4 (MySQL)
t = P(
"Hasta ahora SELECT te traía todas las filas. WHERE las filtra: solo pasan las que cumplen una condición. Se escribe después del FROM.",
ej("SELECT nombre, precio FROM productos WHERE precio > 100;", "my"),
"Los operadores de comparación son `=` (igual; con un solo signo, a diferencia de otros lenguajes), `<>` (distinto; también se acepta `!=`), `<`, `>`, `<=` y `>=`. Los textos se escriben entre comillas simples:",
ej("SELECT nombre FROM clientes WHERE ciudad = 'Cali';", "my"),
"Para combinar condiciones tienes tres operadores: AND (se deben cumplir las dos), OR (basta con una) y NOT (invierte la condición).",
ej("SELECT nombre, precio FROM productos WHERE categoria = 'Tecnología' AND precio < 30;", "my"),
"Cuidado con la precedencia: igual que en matemáticas la multiplicación va antes que la suma, AND se evalúa antes que OR. Estas dos consultas se leen casi igual pero no devuelven lo mismo:",
ej("SELECT nombre FROM productos WHERE categoria = 'Papelería' OR categoria = 'Muebles' AND precio > 100;", "my"),
ej("SELECT nombre FROM productos WHERE (categoria = 'Papelería' OR categoria = 'Muebles') AND precio > 100;", "my"),
"En la primera, AND va primero: son los productos de papelería, más los muebles caros. En la segunda, los paréntesis cambian el orden: productos de cualquiera de las dos categorías que además cuesten más de 100. Ante la duda, usa paréntesis; no cuestan nada y aclaran la intención.",
"Ahora una diferencia clave entre motores. MySQL compara los textos sin distinguir mayúsculas de minúsculas ni tildes (por su configuración de comparación, que se llama collation). PostgreSQL sí las distingue. La misma consulta da resultados distintos:",
ej("SELECT nombre FROM clientes WHERE ciudad = 'bogota';", "my", etiq=True),
ej("SELECT nombre FROM clientes WHERE ciudad = 'bogota';", "pg", etiq=True),
"Otra: las comillas dobles. En MySQL sirven para escribir textos, aunque no es lo estándar; en PostgreSQL significan «nombre de columna o tabla» y fallan:",
ej_error("SELECT nombre FROM clientes WHERE ciudad = \"Cali\";", "pg", etiq=True),
"Para que tu SQL sirva en los dos, usa siempre comillas simples para los textos.",
)
L = Leccion(4, "WHERE: filtrar filas", "my", t)
L.mc("¿Cuántas filas devuelve esta consulta?", "2", ["1", "3", "4"],
     codigo="SELECT nombre FROM productos\nWHERE precio > 30 AND categoria = 'Tecnología';", calc=nfilas)
L.mc("¿Cuántas filas devuelve esta consulta? (Recuerda: AND se evalúa antes que OR.)", "3", ["1", "2", "4"],
     codigo="SELECT nombre FROM productos\nWHERE categoria = 'Papelería'\n   OR categoria = 'Muebles' AND precio > 100;", calc=nfilas)
L.fill("Muestra los productos que tienen stock disponible y cuestan menos de 100.",
       "SELECT nombre FROM productos WHERE stock ___ 0 ___ precio < 100;", [">", "AND"], ["<", "=", "OR", "NOT"],
       ref="SELECT nombre FROM productos WHERE stock > 0 AND precio < 100")
L.orden("Ordena la consulta de los muebles que tienen stock.",
        ["SELECT nombre", "FROM productos", "WHERE categoria = 'Muebles'", "AND stock > 0;"])
L.codigo("Muestra el nombre y el precio de los productos que cuestan entre 10 y 100 (ambos incluidos) y que no son de la categoría Tecnología. Usa solo operadores de comparación, AND y NOT/distinto.",
         ["SELECT nombre, precio FROM productos WHERE precio >= 10 AND precio <= 100 AND categoria <> 'Tecnología';",
          "SELECT nombre, precio FROM productos WHERE precio >= 10 AND precio <= 100 AND categoria != 'Tecnología';",
          "SELECT nombre, precio FROM productos WHERE categoria <> 'Tecnología' AND precio >= 10 AND precio <= 100;",
          "SELECT nombre, precio FROM productos WHERE categoria != 'Tecnología' AND precio >= 10 AND precio <= 100;",
          "SELECT nombre, precio FROM productos WHERE precio >= 10 AND precio <= 100 AND NOT categoria = 'Tecnología';"],
         pista="Tres condiciones unidas con AND: precio >= 10, precio <= 100 y categoria distinta de 'Tecnología'.")
L.guardar()

# ---------------------------------------------------------------- 5 (PostgreSQL)
t = P(
"Cuando las condiciones se vuelven largas, SQL ofrece atajos. Los verás todo el tiempo.",
"IN comprueba si un valor está en una lista. Equivale a varios OR:",
ej("SELECT nombre, ciudad FROM clientes WHERE ciudad IN ('Cali', 'Barranquilla');", "pg"),
"BETWEEN comprueba si un valor está en un rango, con los dos extremos incluidos:",
ej("SELECT nombre, precio FROM productos WHERE precio BETWEEN 10 AND 40;", "pg"),
"LIKE busca patrones de texto. El signo `%` reemplaza cualquier cantidad de caracteres (incluso ninguno) y `_` reemplaza exactamente uno:",
ej("SELECT nombre FROM productos WHERE nombre LIKE 'M%';", "pg"),
ej("SELECT nombre FROM clientes WHERE nombre LIKE '_a%';", "pg"),
"El primero busca los que empiezan por M; el segundo, los de segunda letra «a». Aquí otra diferencia: en PostgreSQL, LIKE distingue mayúsculas, y existe ILIKE para ignorarlas. En MySQL, LIKE ya ignora mayúsculas (por la collation de la lección anterior) y ILIKE no existe.",
ej("SELECT nombre FROM productos WHERE nombre ILIKE 'm%';", "pg"),
"Ahora el concepto que más tropieza a quien empieza: NULL. Significa «dato desconocido», y cualquier comparación con algo desconocido no es ni verdadera ni falsa, sino desconocida; y WHERE solo deja pasar las filas verdaderas. Por eso `= NULL` nunca encuentra nada, ni siquiera las filas que sí tienen NULL:",
ej("SELECT nombre FROM clientes WHERE correo = NULL;", "pg"),
"Para preguntar por NULL existe una forma especial: IS NULL o IS NOT NULL.",
ej("SELECT nombre FROM clientes WHERE correo IS NULL;", "pg"),
"Y si quieres mostrar un valor por defecto cuando algo es NULL, COALESCE devuelve el primero de sus argumentos que no sea NULL (funciona igual en los dos motores):",
ej("SELECT nombre, COALESCE(correo, 'sin correo') AS contacto FROM clientes;", "pg"),
"Recuerda: NULL en una suma o en un texto contagia: `precio + NULL` es NULL. Más adelante veremos cómo se comportan los NULL en las funciones de agregación.",
)
L = Leccion(5, "IN, BETWEEN, LIKE y NULL", "pg", t)
L.mc("¿Cuántas filas devuelve esta consulta?", "0", ["2", "4", "Da un error"],
     codigo="SELECT nombre FROM clientes WHERE correo = NULL;", calc=nfilas)
L.mc("¿Cuántas filas devuelve esta consulta en PostgreSQL?", "2", ["1", "3", "6"],
     codigo="SELECT nombre FROM clientes WHERE nombre LIKE '_a%';", calc=nfilas)
L.fill("Muestra el nombre de los clientes que sí tienen correo registrado.",
       "SELECT nombre FROM clientes WHERE correo ___ ___ NULL;", ["IS", "NOT"], ["=", "<>", "LIKE"],
       ref="SELECT nombre FROM clientes WHERE correo IS NOT NULL")
L.orden("Ordena la consulta de los productos de papelería o muebles que cuestan entre 1 y 100, del más barato al más caro.",
        ["SELECT nombre, precio", "FROM productos", "WHERE categoria IN ('Muebles', 'Papelería')",
         "AND precio BETWEEN 1 AND 100", "ORDER BY precio;"])
L.codigo("Muestra el nombre de los clientes que no son de Bogotá y su correo en una columna llamada contacto; si no tienen correo, debe aparecer sin correo.",
         ["SELECT nombre, COALESCE(correo, 'sin correo') AS contacto FROM clientes WHERE ciudad <> 'Bogotá';",
          "SELECT nombre, COALESCE(correo, 'sin correo') AS contacto FROM clientes WHERE ciudad != 'Bogotá';",
          "SELECT nombre, COALESCE(correo, 'sin correo') contacto FROM clientes WHERE ciudad <> 'Bogotá';",
          "SELECT nombre, COALESCE(correo, 'sin correo') AS contacto FROM clientes WHERE NOT ciudad = 'Bogotá';"],
         cols=True, pista="COALESCE(correo, 'sin correo') reemplaza los NULL.")
L.guardar()
