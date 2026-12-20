"""Lecciones 16 a 20 del curso de SQL: subconsultas, CASE y conjuntos, texto, fechas, normalización."""
from comun import *

# ---------------------------------------------------------------- 16 (MySQL) ★
t = P(
"A veces, para responder una pregunta primero hay que responder otra. «¿Qué productos cuestan más que el promedio?» necesita dos pasos: calcular el promedio y luego comparar cada precio con él. Una subconsulta es una consulta escrita dentro de otra, entre paréntesis, que le entrega su resultado a la consulta de afuera. Es como preguntarle a un compañero un dato antes de seguir con tu trabajo.",
ej("SELECT nombre, precio\nFROM productos\nWHERE precio > (SELECT AVG(precio) FROM productos)\nORDER BY precio;", "my"),
"Paso a paso: el motor resuelve primero la consulta de adentro, `SELECT AVG(precio) FROM productos`, que da un único número (61.4375). Después ejecuta la de afuera como si hubieras escrito `WHERE precio > 61.4375`. Cuando una subconsulta se usa con un operador como `>` o `=`, debe devolver exactamente una fila y una columna. Si devuelve más, el motor protesta:",
ej_error("SELECT nombre FROM productos WHERE precio > (SELECT precio FROM productos);", "my", etiq=True),
ej_error("SELECT nombre FROM productos WHERE precio > (SELECT precio FROM productos);", "pg", etiq=True),
"Cuando la subconsulta devuelve una lista de valores se usa IN, como en la lección 5, pero con la lista calculada por el motor. Por ejemplo, los clientes que tienen algún pedido pendiente:",
ej("SELECT nombre\nFROM clientes\nWHERE id IN (SELECT cliente_id FROM pedidos WHERE estado = 'pendiente')\nORDER BY nombre;", "my"),
"NOT IN pide lo contrario, pero esconde una trampa: si la lista de la subconsulta contiene aunque sea un NULL, NOT IN no devuelve ninguna fila (porque «no es igual a NULL» tampoco es verdadero, es desconocido). Aquí, ninguna categoría es igual a un correo, y aun así sale vacío porque la columna correo tiene NULL:",
ej("SELECT nombre FROM productos\nWHERE categoria NOT IN (SELECT correo FROM clientes);", "my"),
"La alternativa segura es EXISTS / NOT EXISTS. EXISTS no mira valores: solo pregunta «¿la subconsulta devuelve al menos una fila?». Y aquí la subconsulta se vuelve correlacionada: usa una columna de la consulta de afuera (c.id), así que se evalúa para cada cliente. Los clientes que tienen algún pedido entregado:",
ej("SELECT c.nombre\nFROM clientes c\nWHERE EXISTS (SELECT 1 FROM pedidos p\n              WHERE p.cliente_id = c.id AND p.estado = 'entregado')\nORDER BY c.nombre;", "my"),
"También puedes poner una subconsulta en el FROM: sirve como una tabla temporal que construyes al vuelo. Siempre debe llevar un alias. Por ejemplo, el promedio de pedidos por cliente (entre los que han comprado):",
ej("SELECT ROUND(AVG(n), 2) AS promedio_de_pedidos\nFROM (SELECT cliente_id, COUNT(*) AS n\n      FROM pedidos\n      GROUP BY cliente_id) t;", "my"),
"Errores comunes:\nUsar una agregación directamente en el WHERE (`WHERE precio > AVG(precio)`): no se puede; la agregación va en una subconsulta.\nUsar `=` con una subconsulta que devuelve varias filas: error; usa IN.\nUsar NOT IN cuando la lista puede traer NULL: usa NOT EXISTS.\nOlvidar el alias de una subconsulta en el FROM: MySQL da error.",
"Idea clave: una subconsulta se resuelve primero y entrega un valor (con `>`, `=`), una lista (con IN) o un sí/no (con EXISTS) a la consulta de afuera.",
)
L = Leccion(16, "Subconsultas", "my", t)
L.mc("¿Cuántos productos devuelve esta consulta? (El promedio de precios es 61.4375.)", "3", ["1", "4", "5"],
     codigo="SELECT nombre\nFROM productos\nWHERE precio > (SELECT AVG(precio) FROM productos);", calc=nfilas)
L.fill("Muestra los clientes que tienen algún pedido pendiente.",
       "SELECT nombre FROM clientes WHERE id ___ (SELECT ___ FROM pedidos WHERE estado = 'pendiente');", ["IN", "cliente_id"], ["=", "id", "estado"],
       ref="SELECT nombre FROM clientes WHERE id IN (SELECT cliente_id FROM pedidos WHERE estado = 'pendiente')")
L.orden("Ordena la consulta que muestra los clientes con algún pedido pendiente.",
        ["SELECT nombre", "FROM clientes", "WHERE id IN (SELECT cliente_id", "FROM pedidos", "WHERE estado = 'pendiente');"])
L.codigo("Esta consulta debería mostrar los productos más caros que el promedio, pero da error porque una agregación no puede ir directamente en el WHERE. Corrígela con una subconsulta.",
         ["SELECT nombre, precio FROM productos WHERE precio > (SELECT AVG(precio) FROM productos);"],
         inicio="SELECT nombre, precio\nFROM productos\nWHERE precio > AVG(precio);",
         pista="Calcula el promedio en una subconsulta entre paréntesis.")
L.codigo("Muestra el nombre de los clientes que compraron algún producto de la categoría Tecnología, ordenados por nombre y sin repetir. Usa los alias c, p, d y pr.",
         ["SELECT c.nombre FROM clientes c WHERE c.id IN (SELECT p.cliente_id FROM pedidos p JOIN detalle_pedido d ON d.pedido_id = p.id JOIN productos pr ON pr.id = d.producto_id WHERE pr.categoria = 'Tecnología') ORDER BY c.nombre;",
          "SELECT c.nombre FROM clientes c WHERE EXISTS (SELECT 1 FROM pedidos p JOIN detalle_pedido d ON d.pedido_id = p.id JOIN productos pr ON pr.id = d.producto_id WHERE p.cliente_id = c.id AND pr.categoria = 'Tecnología') ORDER BY c.nombre;",
          "SELECT DISTINCT c.nombre FROM clientes c JOIN pedidos p ON p.cliente_id = c.id JOIN detalle_pedido d ON d.pedido_id = p.id JOIN productos pr ON pr.id = d.producto_id WHERE pr.categoria = 'Tecnología' ORDER BY c.nombre;"],
         pista="Puedes usar IN con una subconsulta que una pedidos, detalle_pedido y productos, o EXISTS, o JOIN con DISTINCT.")
L.guardar()

# ---------------------------------------------------------------- 17 (PostgreSQL)
t = P(
"CASE es el «si… entonces… si no…» de SQL: devuelve un valor distinto según una condición. Se evalúa de arriba abajo y gana la primera condición verdadera; si ninguna lo es, devuelve lo del ELSE (y NULL si no escribes ELSE). Sirve para clasificar, traducir códigos y personalizar resultados:",
ej("SELECT nombre, precio,\n       CASE\n         WHEN precio < 10 THEN 'económico'\n         WHEN precio < 100 THEN 'medio'\n         ELSE 'premium'\n       END AS gama\nFROM productos\nORDER BY id;", "pg"),
"Como un CASE produce un valor, puede ir en cualquier lugar donde irían valores: en el SELECT, en un ORDER BY, y dentro de una agregación. Esto último permite contar por categorías en una sola fila (una especie de tabla resumen):",
ej("SELECT COUNT(CASE WHEN estado = 'entregado' THEN 1 END) AS entregados,\n       COUNT(CASE WHEN estado = 'pendiente' THEN 1 END) AS pendientes,\n       COUNT(*) AS total\nFROM pedidos;", "pg"),
"Funciona porque, sin ELSE, el CASE da NULL cuando no se cumple la condición, y COUNT ignora los NULL.",
"Otra herramienta para combinar resultados son los operadores de conjuntos, que juntan los resultados de dos consultas completas (con el mismo número de columnas y tipos compatibles). UNION junta y elimina repetidos; UNION ALL junta y conserva todo; INTERSECT deja lo que está en las dos; EXCEPT deja lo que está en la primera pero no en la segunda. Tomemos dos listas de productos:",
ej("SELECT nombre FROM productos WHERE precio > 30\nORDER BY nombre;", "pg", titulo="Lista A (precio mayor a 30):"),
ej("SELECT nombre FROM productos WHERE categoria = 'Tecnología'\nORDER BY nombre;", "pg", titulo="Lista B (de Tecnología):"),
ej("(SELECT nombre FROM productos WHERE precio > 30)\nUNION\n(SELECT nombre FROM productos WHERE categoria = 'Tecnología')\nORDER BY nombre;", "pg", titulo="A UNION B:"),
ej("(SELECT nombre FROM productos WHERE precio > 30)\nINTERSECT\n(SELECT nombre FROM productos WHERE categoria = 'Tecnología')\nORDER BY nombre;", "pg", titulo="A INTERSECT B:"),
ej("(SELECT nombre FROM productos WHERE precio > 30)\nEXCEPT\n(SELECT nombre FROM productos WHERE categoria = 'Tecnología')\nORDER BY nombre;", "pg", titulo="A EXCEPT B:"),
"Un solo ORDER BY, al final, ordena todo el resultado combinado. Los nombres de las columnas los pone la primera consulta. UNION ALL es más rápido porque no tiene que buscar repetidos, así que úsalo cuando sepas que no los hay o no te importan.",
"Sobre compatibilidad: UNION y UNION ALL existen en los dos motores desde siempre. INTERSECT y EXCEPT existen en PostgreSQL de toda la vida, pero MySQL solo los incorporó en la versión 8.0.31; en versiones más antiguas no existen y se imitan con JOIN o con NOT IN/NOT EXISTS. Antes de depender de ellos, comprueba la versión de tu servidor.",
)
L = Leccion(17, "CASE, UNION, INTERSECT y EXCEPT", "pg", t)
L.mc("¿Qué devuelve esta consulta? (Gana la primera condición verdadera.)", "a", ["b", "c", "NULL"],
     codigo="SELECT CASE\n         WHEN 7 > 5 THEN 'a'\n         WHEN 7 > 3 THEN 'b'\n         ELSE 'c'\n       END;", calc=unico)
L.mc("¿Cuántas filas devuelve esta consulta?", "7", ["4", "5", "6"],
     codigo="SELECT ciudad FROM clientes\nUNION ALL\nSELECT ciudad FROM clientes WHERE ciudad = 'Cali';", calc=nfilas)
L.fill("Muestra los productos que cuestan más de 30 y además son de Tecnología.",
       "SELECT nombre FROM productos WHERE precio > 30\n___\nSELECT nombre FROM productos WHERE categoria = 'Tecnología';", ["INTERSECT"], ["UNION", "EXCEPT", "UNION ALL"],
       ref="SELECT nombre FROM productos WHERE precio > 30 INTERSECT SELECT nombre FROM productos WHERE categoria = 'Tecnología'")
L.orden("Ordena la consulta que clasifica el stock de cada producto.",
        ["SELECT nombre,", "CASE WHEN stock = 0 THEN 'agotado'", "WHEN stock < 20 THEN 'poco'", "ELSE 'suficiente' END AS estado", "FROM productos;"])
L.codigo("Muestra en una sola fila cuántos pedidos están entregados (alias entregados), cuántos pendientes (alias pendientes) y cuántos tienen cualquier otro estado (alias otros). Usa CASE.",
         ["SELECT COUNT(CASE WHEN estado = 'entregado' THEN 1 END) AS entregados, COUNT(CASE WHEN estado = 'pendiente' THEN 1 END) AS pendientes, COUNT(CASE WHEN estado NOT IN ('entregado', 'pendiente') THEN 1 END) AS otros FROM pedidos;",
          "SELECT SUM(CASE WHEN estado = 'entregado' THEN 1 ELSE 0 END) AS entregados, SUM(CASE WHEN estado = 'pendiente' THEN 1 ELSE 0 END) AS pendientes, SUM(CASE WHEN estado NOT IN ('entregado', 'pendiente') THEN 1 ELSE 0 END) AS otros FROM pedidos;",
          "SELECT COUNT(CASE WHEN estado = 'entregado' THEN 1 END) AS entregados, COUNT(CASE WHEN estado = 'pendiente' THEN 1 END) AS pendientes, COUNT(CASE WHEN estado <> 'entregado' AND estado <> 'pendiente' THEN 1 END) AS otros FROM pedidos;"],
         cols=True, pista="Dentro de COUNT, un CASE sin ELSE devuelve NULL cuando no se cumple, y COUNT ignora los NULL.")
L.guardar()

# ---------------------------------------------------------------- 18 (MySQL)
t = P(
"Las funciones de texto transforman y analizan cadenas. La mayoría funciona igual en PostgreSQL y en MySQL. Estas son las más útiles:",
ej("SELECT nombre,\n       UPPER(nombre) AS mayusculas,\n       LOWER(ciudad) AS ciudad_min,\n       CHAR_LENGTH(nombre) AS letras\nFROM clientes\nORDER BY id;", "my"),
"UPPER y LOWER cambian mayúsculas y minúsculas. CHAR_LENGTH cuenta caracteres. Cuidado con LENGTH: en PostgreSQL cuenta caracteres, pero en MySQL cuenta bytes, y una letra con tilde ocupa 2 bytes. Con «María», el resultado cambia según el motor:",
ej("SELECT LENGTH('María') AS length, CHAR_LENGTH('María') AS char_length;", "my", etiq=True),
ej("SELECT LENGTH('María') AS length, CHAR_LENGTH('María') AS char_length;", "pg", etiq=True),
"Para extraer pedazos: LEFT(texto, n) y RIGHT(texto, n) toman los n primeros o últimos caracteres; SUBSTRING(texto, inicio, cantidad) toma un trozo (la primera posición es 1). POSITION('x' IN texto) dice en qué posición está el texto buscado (0 si no está). Con esto se puede sacar el dominio de un correo:",
ej("SELECT correo,\n       LEFT(correo, POSITION('@' IN correo) - 1) AS usuario,\n       SUBSTRING(correo, POSITION('@' IN correo) + 1) AS dominio\nFROM clientes\nWHERE correo IS NOT NULL\nORDER BY id;", "my"),
"REPLACE(texto, buscar, nuevo) sustituye todas las apariciones; TRIM quita los espacios de los extremos; LPAD(texto, largo, relleno) completa a la izquierda, útil para códigos con ceros:",
ej("SELECT REPLACE(ciudad, 'í', 'i') AS sin_tilde,\n       TRIM('   hola   ') AS recortado,\n       LPAD(CAST(id AS CHAR), 5, '0') AS codigo\nFROM clientes\nWHERE id <= 2;", "my"),
"Para unir textos usa CONCAT, y recuerda cómo reacciona a NULL: en MySQL, si cualquier argumento es NULL el resultado entero es NULL; en PostgreSQL, CONCAT ignora los NULL. CONCAT_WS (con separador) ignora los NULL en los dos motores y suele ser la opción más segura:",
ej("SELECT CONCAT('a', NULL, 'b') AS concat, CONCAT_WS('-', 'a', NULL, 'b') AS concat_ws;", "my", etiq=True),
ej("SELECT CONCAT('a', NULL, 'b') AS concat, CONCAT_WS('-', 'a', NULL, 'b') AS concat_ws;", "pg", etiq=True),
"Un último aviso: lo que viste de mayúsculas (MySQL ignora mayúsculas al comparar, PostgreSQL no) vale para todo, incluido LIKE. Si quieres que dé igual en los dos motores, convierte ambos lados con LOWER: `WHERE LOWER(ciudad) = 'cali'`.",
)
L = Leccion(18, "Funciones de texto", "my", t)
L.mc("¿Qué devuelve esta consulta?", "9", ["8", "10", "7"], codigo="SELECT CHAR_LENGTH('SQL fácil');", calc=unico)
L.mc("¿Qué devuelve esta consulta en MySQL?", "NULL", ["ab", "a b", "Da un error"],
     codigo="SELECT CONCAT('a', NULL, 'b');", calc=unico)
L.fill("Muestra cada cliente en mayúsculas y la cantidad de caracteres de su nombre.",
       "SELECT ___(nombre) AS grito, ___(nombre) AS tamano FROM clientes;", ["UPPER", "CHAR_LENGTH"], ["LOWER", "TRIM", "REVERSE"],
       ref="SELECT UPPER(nombre) AS grito, CHAR_LENGTH(nombre) AS tamano FROM clientes", cols=True)
L.orden("Ordena la consulta que cuenta cuántos clientes hay por ciudad escrita en mayúsculas.",
        ["SELECT UPPER(ciudad) AS ciudad,", "COUNT(*) AS clientes", "FROM clientes", "GROUP BY UPPER(ciudad)", "ORDER BY ciudad;"])
L.codigo("Muestra el nombre en mayúsculas (alias nombre_mayus) y las 3 primeras letras de la ciudad en minúsculas (alias ciudad_corta) de los clientes cuyo nombre tiene más de 9 caracteres. Ordena por id.",
         ["SELECT UPPER(nombre) AS nombre_mayus, LOWER(LEFT(ciudad, 3)) AS ciudad_corta FROM clientes WHERE CHAR_LENGTH(nombre) > 9 ORDER BY id;",
          "SELECT UPPER(nombre) AS nombre_mayus, LOWER(SUBSTRING(ciudad, 1, 3)) AS ciudad_corta FROM clientes WHERE CHAR_LENGTH(nombre) > 9 ORDER BY id;",
          "SELECT UPPER(nombre) AS nombre_mayus, LEFT(LOWER(ciudad), 3) AS ciudad_corta FROM clientes WHERE CHAR_LENGTH(nombre) > 9 ORDER BY id;",
          "SELECT UPPER(nombre) AS nombre_mayus, LOWER(LEFT(ciudad, 3)) AS ciudad_corta FROM clientes WHERE CHAR_LENGTH(nombre) >= 10 ORDER BY id;",
          "SELECT UPPER(nombre) AS nombre_mayus, LOWER(SUBSTRING(ciudad, 1, 3)) AS ciudad_corta FROM clientes WHERE CHAR_LENGTH(nombre) >= 10 ORDER BY id;"],
         cols=True, pista="Combina UPPER, LOWER, LEFT (o SUBSTRING) y CHAR_LENGTH en el WHERE.")
L.guardar()

# ---------------------------------------------------------------- 19 (PostgreSQL)
t = P(
"Las fechas se guardan con tipos propios (DATE, y TIMESTAMP o DATETIME si llevan hora) y se escriben como texto 'AAAA-MM-DD'. Como son tipos de verdad, se pueden comparar, restar y descomponer. Dos funciones te dan el momento actual y funcionan en ambos motores: `CURRENT_DATE` (la fecha de hoy) y `CURRENT_TIMESTAMP` (fecha y hora). Como cambian cada día, los ejemplos de esta lección usan las fechas de los pedidos.",
"Para filtrar por rango de fechas, lo más seguro y rápido es comparar contra los límites del período: desde el primer día (incluido) hasta el primer día del mes siguiente (excluido). Funciona igual en los dos motores:",
ej("SELECT id, fecha, estado\nFROM pedidos\nWHERE fecha >= '2026-03-01' AND fecha < '2026-04-01'\nORDER BY fecha;", "pg"),
"EXTRACT(parte FROM fecha) saca el año, mes, día…, y también funciona igual en PostgreSQL y en MySQL. Sirve para agrupar por mes:",
ej("SELECT EXTRACT(MONTH FROM fecha) AS mes, COUNT(*) AS pedidos\nFROM pedidos\nGROUP BY EXTRACT(MONTH FROM fecha)\nORDER BY mes;", "pg"),
"Hasta aquí todo es igual. Lo que cambia entre motores es la aritmética de fechas. Para sumar días, PostgreSQL permite sumar un entero a una fecha; MySQL usa DATE_ADD o la palabra INTERVAL:",
ej("SELECT id, fecha, fecha + 30 AS plazo_de_pago\nFROM pedidos\nWHERE id <= 3\nORDER BY id;", "pg", etiq=True),
ej("SELECT id, fecha, DATE_ADD(fecha, INTERVAL 30 DAY) AS plazo_de_pago\nFROM pedidos\nWHERE id <= 3\nORDER BY id;", "my", etiq=True),
"Para saber cuántos días hay entre dos fechas, PostgreSQL las resta con el signo menos; MySQL usa la función DATEDIFF (primero la fecha mayor):",
ej("SELECT DATE '2026-04-15' - DATE '2026-01-10' AS dias;", "pg", etiq=True),
ej("SELECT DATEDIFF('2026-04-15', '2026-01-10') AS dias;", "my", etiq=True),
"Para mostrar una fecha con otro formato: TO_CHAR en PostgreSQL y DATE_FORMAT en MySQL (cada uno con su propia lista de códigos):",
ej("SELECT TO_CHAR(fecha, 'DD/MM/YYYY') AS fecha_bonita FROM pedidos WHERE id = 1;", "pg", etiq=True),
ej("SELECT DATE_FORMAT(fecha, '%d/%m/%Y') AS fecha_bonita FROM pedidos WHERE id = 1;", "my", etiq=True),
"Un consejo de rendimiento que se repite en toda la carrera: filtrar con `WHERE fecha >= ... AND fecha < ...` es mejor que `WHERE EXTRACT(MONTH FROM fecha) = 3`, porque el segundo aplica una función a cada fila y los índices (lección 21) no pueden ayudar. Y recuerda que, con columnas que llevan hora, `BETWEEN '2026-03-01' AND '2026-03-31'` se deja fuera casi todo el último día: otra razón para preferir el «menor que el día siguiente».",
)
L = Leccion(19, "Fechas y horas", "pg", t)
L.mc("¿Cuántos días hay entre las dos fechas?", "28", ["27", "29", "31"],
     codigo="SELECT DATE '2026-03-01' - DATE '2026-02-01';", calc=unico)
L.mc("¿Cuántos pedidos se hicieron en marzo de 2026?", "2", ["1", "3", "7"],
     codigo="SELECT id FROM pedidos\nWHERE fecha >= '2026-03-01'\n  AND fecha < '2026-04-01';", calc=nfilas)
L.fill("Muestra los pedidos hechos en febrero (cualquier año).",
       "SELECT id FROM pedidos WHERE EXTRACT(___ FROM fecha) = ___;", ["MONTH", "2"], ["YEAR", "DAY", "3"],
       ref="SELECT id FROM pedidos WHERE EXTRACT(MONTH FROM fecha) = 2")
L.orden("Ordena la consulta que cuenta los pedidos de cada mes.",
        ["SELECT EXTRACT(MONTH FROM fecha) AS mes,", "COUNT(*) AS pedidos", "FROM pedidos", "GROUP BY EXTRACT(MONTH FROM fecha)", "ORDER BY mes;"])
L.codigo("Muestra los meses en los que hubo 2 o más pedidos y cuántos fueron. Columnas: mes (número del mes) y pedidos. Ordena por mes.",
         ["SELECT EXTRACT(MONTH FROM fecha) AS mes, COUNT(*) AS pedidos FROM pedidos GROUP BY EXTRACT(MONTH FROM fecha) HAVING COUNT(*) >= 2 ORDER BY mes;",
          "SELECT EXTRACT(MONTH FROM fecha) AS mes, COUNT(*) AS pedidos FROM pedidos GROUP BY EXTRACT(MONTH FROM fecha) HAVING COUNT(*) > 1 ORDER BY mes;",
          "SELECT EXTRACT(MONTH FROM fecha) AS mes, COUNT(id) AS pedidos FROM pedidos GROUP BY EXTRACT(MONTH FROM fecha) HAVING COUNT(id) >= 2 ORDER BY mes;"],
         cols=True, pista="Agrupa por EXTRACT(MONTH FROM fecha) y filtra los grupos con HAVING.")
L.guardar()

# ---------------------------------------------------------------- 20 (MySQL)
plano = "SELECT p.id AS pedido, c.nombre AS cliente, c.ciudad, pr.nombre AS producto, pr.precio, d.cantidad\nFROM pedidos p\nJOIN clientes c ON c.id = p.cliente_id\nJOIN detalle_pedido d ON d.pedido_id = p.id\nJOIN productos pr ON pr.id = d.producto_id\nWHERE p.id <= 3\nORDER BY p.id, pr.id;"
junta = "CREATE TABLE etiquetas (\n  id INT PRIMARY KEY,\n  nombre VARCHAR(30) NOT NULL\n);\nCREATE TABLE producto_etiqueta (\n  producto_id INT NOT NULL,\n  etiqueta_id INT NOT NULL,\n  PRIMARY KEY (producto_id, etiqueta_id),\n  FOREIGN KEY (producto_id) REFERENCES productos(id),\n  FOREIGN KEY (etiqueta_id) REFERENCES etiquetas(id)\n);"
t = P(
"Hasta ahora usaste una base de datos ya diseñada. ¿Por qué está repartida en cuatro tablas y no en una sola gigante? Normalizar es ordenar los datos para que cada hecho se guarde una sola vez. Veamos qué pasaría con una sola tabla que lo mezcle todo (esto se ve al unir las tablas de los pedidos 1 a 3):",
ej(plano, "my"),
"Mira cuánto se repite: «Ana Gómez» y «Bogotá» aparecen en cada línea de sus pedidos, y los datos del Teclado en cada compra del Teclado. Eso provoca tres problemas, llamados anomalías:\nActualización: si Ana se muda a Cali, hay que corregir muchas filas; si se te olvida una, la base se contradice.\nInserción: no puedes registrar a un cliente nuevo hasta que haga un pedido, porque no habría fila donde ponerlo.\nBorrado: si borras el único pedido de un cliente, pierdes también todos sus datos.",
"La normalización tiene reglas llamadas formas normales. Las tres primeras bastan casi siempre:",
"Primera forma normal (1FN): cada celda guarda un solo valor. Una columna `telefonos` con «300111, 300222» la rompe; deben ser filas distintas.\nSegunda forma normal (2FN): estando en 1FN, cada columna que no es clave depende de la clave completa, no de una parte. Si la clave es (pedido, producto), el nombre del producto depende solo del producto, así que va en la tabla productos.\nTercera forma normal (3FN): estando en 2FN, las columnas no clave dependen solo de la clave y no de otra columna no clave. Si pedidos guardara el nombre del cliente junto a cliente_id, el nombre dependería de cliente_id y no del pedido: va en clientes.",
"Se resume con una frase famosa: cada columna depende «de la clave, de toda la clave y de nada más que la clave».",
"El diseño de la tienda ya cumple esto. Y contiene un ejemplo de la relación más interesante: muchos a muchos (N:M). Un pedido tiene muchos productos y un producto aparece en muchos pedidos. Una columna no puede resolverlo, así que se crea una tabla intermedia o de unión, `detalle_pedido`, con las claves de las dos tablas. Cada fila dice «este pedido incluye este producto, tantas unidades». Su clave primaria suele ser la pareja de claves foráneas (clave compuesta), así no se repite la misma pareja.",
"Veamos cómo se crea la misma idea para etiquetar productos (un producto puede tener varias etiquetas y una etiqueta puede servir a varios productos):",
ok(junta, "my"),
"La sintaxis es la misma en MySQL y en PostgreSQL. Cuidado con un exceso: normalizar demasiado también tiene costo, porque más tablas significan más JOIN. En sistemas de reportes grandes a veces se «desnormaliza» a propósito, pero eso se decide sabiendo bien qué se pierde.",
)
L = Leccion(20, "Normalización y relaciones muchos a muchos", "my", t)
L.mc("¿Cuál de estas columnas rompe la primera forma normal?", "telefonos con el valor '300111, 300222'",
     ["telefono con el valor '300111'", "ciudad con el valor 'Cali'", "id con el valor 7"])
L.mc("¿Qué problema tiene una tabla pedidos(id, cliente_nombre, cliente_ciudad) donde cada pedido repite los datos de su cliente?",
     "Si el cliente cambia de ciudad hay que corregir muchas filas y se pueden contradecir",
     ["Es imposible hacer consultas sobre ella", "No se puede crear una clave primaria", "Ocupa menos espacio pero es más lenta"])
L.mc("¿Cómo se representa una relación muchos a muchos entre dos tablas?", "Con una tabla intermedia que tiene una clave foránea hacia cada tabla",
     ["Con una columna de texto con los ids separados por comas", "Con una clave foránea doble en una de las dos tablas", "No se puede representar en SQL"])
L.fill("Completa la creación de la tabla de unión entre productos y etiquetas.",
       "CREATE ___ producto_etiqueta (\n  producto_id INT NOT NULL,\n  etiqueta_id INT NOT NULL,\n  PRIMARY KEY (producto_id, etiqueta_id),\n  FOREIGN KEY (producto_id) ___ productos(id)\n);", ["TABLE", "REFERENCES"], ["VIEW", "INDEX", "LINKS"],
       ref="CREATE TABLE producto_etiqueta (producto_id INT NOT NULL, etiqueta_id INT NOT NULL, PRIMARY KEY (producto_id, etiqueta_id), FOREIGN KEY (producto_id) REFERENCES productos(id))")
L.codigo("Ya existe la tabla etiquetas(id, nombre). Crea la tabla de unión producto_etiqueta con producto_id y etiqueta_id (enteros, no nulos), clave primaria compuesta por ambas y claves foráneas hacia productos(id) y etiquetas(id).",
         ["CREATE TABLE producto_etiqueta (producto_id INT NOT NULL, etiqueta_id INT NOT NULL, PRIMARY KEY (producto_id, etiqueta_id), FOREIGN KEY (producto_id) REFERENCES productos(id), FOREIGN KEY (etiqueta_id) REFERENCES etiquetas(id));",
          "CREATE TABLE producto_etiqueta (producto_id INT NOT NULL, etiqueta_id INT NOT NULL, PRIMARY KEY (producto_id, etiqueta_id), FOREIGN KEY (etiqueta_id) REFERENCES etiquetas(id), FOREIGN KEY (producto_id) REFERENCES productos(id));",
          "CREATE TABLE producto_etiqueta (producto_id INT NOT NULL, etiqueta_id INT NOT NULL, FOREIGN KEY (producto_id) REFERENCES productos(id), FOREIGN KEY (etiqueta_id) REFERENCES etiquetas(id), PRIMARY KEY (producto_id, etiqueta_id));"],
         previo="CREATE TABLE etiquetas (id INT PRIMARY KEY, nombre VARCHAR(30) NOT NULL)",
         sonda="SELECT COUNT(*) AS claves_foraneas FROM information_schema.table_constraints WHERE table_name = 'producto_etiqueta' AND constraint_type = 'FOREIGN KEY'",
         salida="Después de ejecutarla, contar las claves foráneas de producto_etiqueta debe dar:",
         pista="La clave primaria compuesta lleva las dos columnas: PRIMARY KEY (producto_id, etiqueta_id).")
L.guardar()
