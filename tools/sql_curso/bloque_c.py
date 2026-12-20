"""Lecciones 11 a 15 del curso de SQL: JOIN, JOIN externos, agregaciones, GROUP BY, HAVING."""
from comun import *

# ---------------------------------------------------------------- 11 (PostgreSQL) ★
t = P(
"Hasta ahora consultabas una tabla a la vez. Pero la información de la tienda está repartida a propósito: el pedido solo guarda cliente_id, no el nombre. Si quieres ver «el pedido 3 es de Luis Pérez», hay que unir las tablas. Eso hace JOIN. Imagina dos listas de papel: una de pedidos con un número de cliente, otra de clientes con su número y su nombre. Unir es emparejar cada pedido con el cliente que tiene ese mismo número.",
"Así se escribe: después del FROM pones la primera tabla, luego JOIN con la segunda, y con ON dices cuál es la regla de emparejamiento.",
ej("SELECT p.id AS pedido, c.nombre AS cliente, p.estado\nFROM pedidos p\nJOIN clientes c ON p.cliente_id = c.id\nORDER BY p.id;", "pg"),
"Vamos paso a paso. Para cada fila de pedidos, el motor mira su cliente_id (el pedido 1 tiene cliente_id = 1), busca en clientes la fila cuyo id sea igual (Ana Gómez) y pega las dos en una sola fila. Si una fila no encuentra pareja, desaparece del resultado; por eso este JOIN se llama también INNER JOIN (se puede escribir de las dos formas, es lo mismo).",
"Fíjate en las letras p y c: son alias de tabla. Se escriben justo después del nombre de la tabla y acortan el código. Son casi obligatorios por una razón: tanto pedidos como clientes tienen una columna llamada `id`. Si escribieras solo `id`, el motor no sabría a cuál te refieres y daría error de ambigüedad. Por eso se escribe `p.id` y `c.id`: «la columna id de p».",
ej_error("SELECT id, nombre FROM pedidos p JOIN clientes c ON p.cliente_id = c.id;", "pg"),
"Puedes encadenar tantos JOIN como necesites; cada uno une una tabla más a lo que ya tienes. Para saber quién compró qué, hay que pasar por cuatro tablas: clientes → pedidos → detalle_pedido → productos. Lee el camino de ids en las condiciones ON:",
ej("SELECT c.nombre AS cliente, pr.nombre AS producto, d.cantidad\nFROM clientes c\nJOIN pedidos p ON p.cliente_id = c.id\nJOIN detalle_pedido d ON d.pedido_id = p.id\nJOIN productos pr ON pr.id = d.producto_id\nWHERE p.estado = 'entregado'\nORDER BY c.nombre, pr.nombre;", "pg"),
"Observa dónde va cada cosa: ON define cómo se emparejan las tablas, y WHERE filtra el resultado ya unido. Mantén esa costumbre: ON para las reglas de unión, WHERE para los filtros.",
"El peor error con JOIN es olvidar la regla de emparejamiento. En PostgreSQL, JOIN sin ON es un error de sintaxis. Pero MySQL lo acepta sin protestar y empareja cada fila con todas las de la otra tabla (un producto cartesiano), con lo que el resultado se llena de parejas absurdas:",
ej_error("SELECT p.id, c.nombre FROM pedidos p JOIN clientes c ORDER BY p.id LIMIT 3;", "pg", etiq=True),
ej("SELECT p.id, c.nombre FROM pedidos p JOIN clientes c ORDER BY p.id, c.id LIMIT 3;", "my", etiq=True),
"Ves que el pedido 1 aparece emparejado con Ana, Luis y María a la vez. Si un JOIN te devuelve muchísimas más filas de las esperadas, casi seguro falta o está mal el ON.",
"Errores comunes:\nOlvidar el ON (PostgreSQL da error; MySQL te llena de parejas absurdas).\nEmparejar columnas que no son el par correcto, como `p.id = c.id` en lugar de `p.cliente_id = c.id`: no da error, pero devuelve datos equivocados.\nEscribir una columna repetida sin su alias de tabla (`id`): error de ambigüedad.\nEsperar ver filas que no tienen pareja: el INNER JOIN las descarta (la próxima lección muestra cómo conservarlas).",
"Idea clave: un JOIN empareja filas de dos tablas usando una regla en el ON (casi siempre clave foránea = clave primaria), y solo quedan las filas que tienen pareja.",
)
L = Leccion(11, "INNER JOIN: unir tablas", "pg", t)
L.mc("¿Cuántas filas devuelve esta consulta?", "1", ["0", "2", "7"],
     codigo="SELECT p.id, c.nombre\nFROM pedidos p\nJOIN clientes c ON p.cliente_id = c.id\nWHERE c.ciudad = 'Cali';", calc=nfilas)
L.fill("Muestra el id de cada pedido junto al nombre de su cliente.",
       "SELECT p.id, c.nombre FROM pedidos p ___ clientes c ___ p.cliente_id = c.id;", ["JOIN", "ON"], ["WHERE", "FROM", "HAVING"],
       ref="SELECT p.id, c.nombre FROM pedidos p JOIN clientes c ON p.cliente_id = c.id")
L.orden("Ordena la consulta de los pedidos pendientes con el nombre del cliente, del más antiguo al más reciente.",
        ["SELECT c.nombre, p.fecha", "FROM pedidos p", "JOIN clientes c ON c.id = p.cliente_id", "WHERE p.estado = 'pendiente'", "ORDER BY p.fecha;"])
L.codigo("Esta consulta debería mostrar el id de cada pedido con el nombre de su cliente, pero empareja mal las tablas y devuelve datos equivocados. Corrígela.",
         ["SELECT p.id, c.nombre FROM pedidos p JOIN clientes c ON p.cliente_id = c.id;",
          "SELECT p.id, c.nombre FROM pedidos p JOIN clientes c ON c.id = p.cliente_id;",
          "SELECT p.id, c.nombre FROM pedidos p INNER JOIN clientes c ON p.cliente_id = c.id;",
          "SELECT p.id, c.nombre FROM pedidos p INNER JOIN clientes c ON c.id = p.cliente_id;"],
         inicio="SELECT p.id, c.nombre\nFROM pedidos p\nJOIN clientes c ON p.id = c.id;",
         pista="El pedido guarda el número de su cliente en cliente_id, no en id.")
L.codigo("Muestra el cliente, el producto y la cantidad de cada línea de los pedidos entregados (alias cliente, producto, cantidad), ordenado por cliente y luego por producto. Usa los alias de tabla c (clientes), p (pedidos), d (detalle_pedido) y pr (productos).",
         ["SELECT c.nombre AS cliente, pr.nombre AS producto, d.cantidad FROM clientes c JOIN pedidos p ON p.cliente_id = c.id JOIN detalle_pedido d ON d.pedido_id = p.id JOIN productos pr ON pr.id = d.producto_id WHERE p.estado = 'entregado' ORDER BY c.nombre, pr.nombre;",
          "SELECT c.nombre AS cliente, pr.nombre AS producto, d.cantidad FROM clientes c INNER JOIN pedidos p ON p.cliente_id = c.id INNER JOIN detalle_pedido d ON d.pedido_id = p.id INNER JOIN productos pr ON pr.id = d.producto_id WHERE p.estado = 'entregado' ORDER BY c.nombre, pr.nombre;",
          "SELECT c.nombre AS cliente, pr.nombre AS producto, d.cantidad FROM clientes c JOIN pedidos p ON c.id = p.cliente_id JOIN detalle_pedido d ON p.id = d.pedido_id JOIN productos pr ON d.producto_id = pr.id WHERE p.estado = 'entregado' ORDER BY c.nombre, pr.nombre;",
          "SELECT c.nombre cliente, pr.nombre producto, d.cantidad FROM clientes c JOIN pedidos p ON p.cliente_id = c.id JOIN detalle_pedido d ON d.pedido_id = p.id JOIN productos pr ON pr.id = d.producto_id WHERE p.estado = 'entregado' ORDER BY c.nombre, pr.nombre;"],
         cols=True, pista="Une clientes con pedidos, pedidos con detalle_pedido y detalle_pedido con productos; filtra el estado en el WHERE.")
L.guardar()

# ---------------------------------------------------------------- 12 (MySQL) ★
t = P(
"El JOIN de la lección anterior descarta las filas sin pareja. Pero a veces justamente quieres verlas: «todos los clientes, hayan comprado o no». Para eso están los JOIN externos. LEFT JOIN conserva todas las filas de la tabla de la izquierda (la que escribes antes de JOIN); si no encuentra pareja, rellena con NULL las columnas de la derecha.",
ej("SELECT c.nombre, p.id AS pedido\nFROM clientes c\nLEFT JOIN pedidos p ON p.cliente_id = c.id\nORDER BY c.id, p.id;", "my"),
"Observa a Pedro Nieto: no tiene pedidos, pero sigue en el resultado con NULL en la columna del pedido. Con un INNER JOIN habría desaparecido. Y de aquí sale una de las consultas más útiles de SQL: filtrar por esos NULL para encontrar lo que NO tiene relación, es decir, los clientes que nunca compraron.",
ej("SELECT c.nombre\nFROM clientes c\nLEFT JOIN pedidos p ON p.cliente_id = c.id\nWHERE p.id IS NULL;", "my"),
"Un detalle sutil: dónde pones un filtro cambia el significado. Si la condición va en el ON, se aplica al emparejar y los clientes sin coincidencia se conservan. Si va en el WHERE, se aplica al final y borra esas filas con NULL, ¡dejando un INNER JOIN disfrazado!",
ej("SELECT c.nombre, p.fecha\nFROM clientes c\nLEFT JOIN pedidos p ON p.cliente_id = c.id AND p.estado = 'pendiente'\nORDER BY c.id, p.fecha;", "my", titulo="Con el filtro en ON (todos los clientes):"),
ej("SELECT c.nombre, p.fecha\nFROM clientes c\nLEFT JOIN pedidos p ON p.cliente_id = c.id\nWHERE p.estado = 'pendiente'\nORDER BY c.id, p.fecha;", "my", titulo="Con el filtro en WHERE (solo los que tienen pedido pendiente):"),
"RIGHT JOIN es el espejo: conserva todas las filas de la tabla de la derecha. En la práctica casi nadie lo usa, porque `A RIGHT JOIN B` es lo mismo que `B LEFT JOIN A`; basta con cambiar el orden de las tablas.",
"FULL JOIN (o FULL OUTER JOIN) conserva las filas sin pareja de ambos lados. PostgreSQL lo tiene; MySQL no lo tiene y da error de sintaxis (se imita uniendo un LEFT JOIN con un RIGHT JOIN usando UNION, que verás más adelante).",
ej("SELECT c.nombre, p.id AS pedido\nFROM clientes c\nFULL JOIN pedidos p ON p.cliente_id = c.id\nORDER BY c.id, p.id;", "pg", resultado=False),
ej_error("SELECT c.nombre, p.id AS pedido\nFROM clientes c\nFULL JOIN pedidos p ON p.cliente_id = c.id;", "my"),
"CROSS JOIN no lleva ON: empareja cada fila de una tabla con cada fila de la otra. Sirve para generar todas las combinaciones posibles (talla por color, día por turno). Con n y m filas da n × m, así que ten cuidado con las tablas grandes.",
ej("SELECT c.nombre, pr.nombre AS producto\nFROM clientes c\nCROSS JOIN productos pr\nWHERE c.id <= 2 AND pr.id <= 2\nORDER BY c.id, pr.id;", "my"),
"Por último, una tabla también se puede unir consigo misma (auto-JOIN), usando dos alias distintos como si fueran dos copias. Por ejemplo, para formar parejas de clientes de la misma ciudad (la condición a.id < b.id evita repetir la pareja al revés y emparejar a alguien consigo mismo):",
ej("SELECT a.nombre AS cliente, b.nombre AS vecino, a.ciudad\nFROM clientes a\nJOIN clientes b ON a.ciudad = b.ciudad AND a.id < b.id\nORDER BY a.id, b.id;", "my"),
"Paso a paso con `c LEFT JOIN p`: para Ana el motor encuentra dos pedidos y produce dos filas. Para Pedro no encuentra ninguno, y en lugar de descartarlo produce una fila con su nombre y NULL en todas las columnas de p. Después, `WHERE p.id IS NULL` se queda justo con esas filas «sin pareja».",
"Errores comunes:\nPoner en el WHERE un filtro sobre la tabla de la derecha (`WHERE p.estado = 'pendiente'`): elimina las filas con NULL y el LEFT JOIN se comporta como un INNER JOIN.\nBuscar los «sin pareja» con `p.id = NULL`: nunca encuentra nada; se usa IS NULL.\nUsar FULL JOIN en MySQL: no existe.\nUn CROSS JOIN sin querer (un JOIN de MySQL sin ON) en tablas grandes: millones de filas.",
"Idea clave: LEFT JOIN conserva todo lo de la izquierda y rellena con NULL lo que no tiene pareja; el filtro sobre la derecha va en el ON, y el WHERE ... IS NULL encuentra lo que falta.",
)
L = Leccion(12, "LEFT, RIGHT, FULL, CROSS y auto-JOIN", "my", t)
L.mc("¿Qué cliente devuelve esta consulta?", "Pedro Nieto", ["Ana Gómez", "Sofía Torres", "Ninguno"],
     codigo="SELECT c.nombre\nFROM clientes c\nLEFT JOIN pedidos p ON p.cliente_id = c.id\nWHERE p.id IS NULL;", calc=unico)
L.fill("Muestra solo los clientes que no tienen ningún pedido.",
       "SELECT c.nombre FROM clientes c ___ JOIN pedidos p ON p.cliente_id = c.id WHERE p.id ___ NULL;", ["LEFT", "IS"], ["INNER", "CROSS", "="],
       ref="SELECT c.nombre FROM clientes c LEFT JOIN pedidos p ON p.cliente_id = c.id WHERE p.id IS NULL")
L.orden("Ordena la consulta de los clientes sin pedidos.",
        ["SELECT c.nombre", "FROM clientes c", "LEFT JOIN pedidos p ON p.cliente_id = c.id", "WHERE p.id IS NULL;"])
L.codigo("Esta consulta debería mostrar TODOS los clientes y la fecha de sus pedidos pendientes (NULL si no tienen), pero solo aparecen los que tienen un pedido pendiente. Corrígela cambiando de lugar el filtro.",
         ["SELECT c.nombre, p.fecha FROM clientes c LEFT JOIN pedidos p ON p.cliente_id = c.id AND p.estado = 'pendiente' ORDER BY c.id, p.fecha;",
          "SELECT c.nombre, p.fecha FROM clientes c LEFT OUTER JOIN pedidos p ON p.cliente_id = c.id AND p.estado = 'pendiente' ORDER BY c.id, p.fecha;",
          "SELECT c.nombre, p.fecha FROM clientes c LEFT JOIN pedidos p ON c.id = p.cliente_id AND p.estado = 'pendiente' ORDER BY c.id, p.fecha;",
          "SELECT c.nombre, p.fecha FROM clientes c LEFT JOIN pedidos p ON p.estado = 'pendiente' AND p.cliente_id = c.id ORDER BY c.id, p.fecha;"],
         inicio="SELECT c.nombre, p.fecha\nFROM clientes c\nLEFT JOIN pedidos p ON p.cliente_id = c.id\nWHERE p.estado = 'pendiente'\nORDER BY c.id, p.fecha;",
         cols=True, pista="La condición p.estado = 'pendiente' va en el ON, junto a la de emparejamiento, no en el WHERE.")
L.codigo("Muestra el nombre de los clientes que NO tienen ningún pedido entregado (aunque tengan pedidos en otros estados), ordenados por id. Usa los alias c y p y un LEFT JOIN.",
         ["SELECT c.nombre FROM clientes c LEFT JOIN pedidos p ON p.cliente_id = c.id AND p.estado = 'entregado' WHERE p.id IS NULL ORDER BY c.id;",
          "SELECT c.nombre FROM clientes c LEFT OUTER JOIN pedidos p ON p.cliente_id = c.id AND p.estado = 'entregado' WHERE p.id IS NULL ORDER BY c.id;",
          "SELECT c.nombre FROM clientes c LEFT JOIN pedidos p ON c.id = p.cliente_id AND p.estado = 'entregado' WHERE p.id IS NULL ORDER BY c.id;",
          "SELECT c.nombre FROM clientes c LEFT JOIN pedidos p ON p.estado = 'entregado' AND p.cliente_id = c.id WHERE p.id IS NULL ORDER BY c.id;"],
         pista="El estado va en el ON (para que los clientes sin pedidos entregados se conserven) y el IS NULL en el WHERE.")
L.guardar()

# ---------------------------------------------------------------- 13 (PostgreSQL)
t = P(
"Las funciones de agregación toman muchas filas y las resumen en un solo valor: cuántas hay, cuánto suman, cuál es la mayor. Son las que responden las preguntas del negocio («¿cuántos clientes tenemos?», «¿cuál es el precio promedio?»).",
"COUNT(*) cuenta filas; SUM suma; AVG saca el promedio; MIN y MAX dan el menor y el mayor. Funcionan igual en PostgreSQL y en MySQL.",
ej("SELECT COUNT(*) AS productos,\n       SUM(stock) AS unidades,\n       MIN(precio) AS mas_barato,\n       MAX(precio) AS mas_caro\nFROM productos;", "pg"),
"El promedio suele dar muchos decimales; se redondea con ROUND(valor, decimales):",
ej("SELECT ROUND(AVG(precio), 2) AS precio_promedio FROM productos;", "pg"),
"WHERE se aplica antes de agregar, así que puedes resumir solo una parte de la tabla:",
ej("SELECT COUNT(*) AS en_bogota FROM clientes WHERE ciudad = 'Bogotá';", "pg"),
"Ahora, la trampa de siempre: los NULL. COUNT(*) cuenta todas las filas, pero COUNT(columna) cuenta solo las filas donde esa columna NO es NULL. SUM, AVG, MIN y MAX también ignoran los NULL. Y COUNT(DISTINCT columna) cuenta los valores diferentes:",
ej("SELECT COUNT(*) AS clientes,\n       COUNT(correo) AS con_correo,\n       COUNT(DISTINCT ciudad) AS ciudades\nFROM clientes;", "pg"),
"Si ninguna fila cumple el WHERE, COUNT da 0, pero SUM, AVG, MIN y MAX dan NULL (no hay nada que resumir). Con COALESCE puedes convertir ese NULL en 0:",
ej("SELECT COUNT(*) AS cantidad,\n       SUM(precio) AS suma,\n       COALESCE(SUM(precio), 0) AS suma_o_cero\nFROM productos WHERE precio > 1000;", "pg"),
"Una regla importante: si mezclas una función de agregación con una columna normal, el motor no sabe qué nombre mostrar junto a un único resumen, y da error. La solución es agrupar, y la verás en la próxima lección.",
ej_error("SELECT nombre, COUNT(*) FROM productos;", "pg"),
)
L = Leccion(13, "Funciones de agregación", "pg", t)
L.mc("¿Qué devuelve esta consulta?", "4", ["6", "2", "0"], codigo="SELECT COUNT(correo) FROM clientes;", calc=unico)
L.mc("¿Qué devuelve esta consulta?", "235", ["95", "140", "47"],
     codigo="SELECT SUM(precio) FROM productos WHERE categoria = 'Muebles';", calc=unico)
L.fill("Muestra el precio del producto más caro y el del más barato.",
       "SELECT ___(precio) AS mas_caro, ___(precio) AS mas_barato FROM productos;", ["MAX", "MIN"], ["SUM", "AVG", "COUNT"],
       ref="SELECT MAX(precio) AS mas_caro, MIN(precio) AS mas_barato FROM productos", cols=True)
L.orden("Ordena la consulta que cuenta los pedidos entregados.",
        ["SELECT COUNT(*) AS entregados", "FROM pedidos", "WHERE estado = 'entregado';"])
L.codigo("Muestra en una sola fila: el número de productos (alias total), la suma de sus unidades en stock (alias stock_total) y el precio promedio redondeado a 2 decimales (alias precio_promedio).",
         ["SELECT COUNT(*) AS total, SUM(stock) AS stock_total, ROUND(AVG(precio), 2) AS precio_promedio FROM productos;",
          "SELECT COUNT(id) AS total, SUM(stock) AS stock_total, ROUND(AVG(precio), 2) AS precio_promedio FROM productos;"],
         cols=True, pista="Tres funciones en el mismo SELECT: COUNT, SUM y AVG (esta última dentro de ROUND).")
L.guardar()

# ---------------------------------------------------------------- 14 (MySQL) ★
t = P(
"Las agregaciones de la lección anterior resumen toda la tabla en una fila. Pero lo habitual es preguntar por grupos: «¿cuántos productos hay en cada categoría?», «¿cuánto ha gastado cada cliente?». Para eso existe GROUP BY. Imagina que tienes las fichas de los productos sobre la mesa: las separas en montones, un montón por categoría, y luego cuentas cada montón. GROUP BY forma los montones y la función de agregación se calcula una vez por cada uno.",
ej("SELECT categoria, COUNT(*) AS productos, ROUND(AVG(precio), 2) AS precio_promedio\nFROM productos\nGROUP BY categoria\nORDER BY categoria;", "my"),
"Hay tres montones (Muebles, Papelería, Tecnología) y por eso salen tres filas: una por grupo, no una por producto. Dentro de cada grupo, COUNT(*) cuenta cuántas fichas hay y AVG promedia sus precios.",
"Esto lleva a la regla de oro de GROUP BY: en el SELECT solo puedes poner dos cosas, las columnas por las que agrupas y funciones de agregación. Cualquier otra columna no tiene un valor único por grupo (¿qué nombre mostrar si en el montón de Muebles hay dos?), y los motores modernos lo prohíben con un error:",
ej_error("SELECT categoria, nombre, COUNT(*) FROM productos GROUP BY categoria;", "my", etiq=True),
ej_error("SELECT categoria, nombre, COUNT(*) FROM productos GROUP BY categoria;", "pg", etiq=True),
"Mucha gente se pregunta en qué momento se hace cada cosa. El motor sigue este orden: primero FROM y JOIN (juntar las tablas), luego WHERE (descartar filas), luego GROUP BY (formar los montones), luego calcula el SELECT y por último ORDER BY y LIMIT. Por eso el WHERE filtra filas antes de agrupar:",
ej("SELECT categoria, COUNT(*) AS caros\nFROM productos\nWHERE precio > 30\nGROUP BY categoria\nORDER BY categoria;", "my"),
"Puedes agrupar por varias columnas; cada combinación distinta es un grupo. Y GROUP BY combina de maravilla con JOIN. Aquí, cuántos pedidos ha hecho cada cliente. Fíjate en una sutileza con LEFT JOIN: Pedro no tiene pedidos. COUNT(*) contaría su fila con NULL como 1; COUNT(p.id) cuenta solo los pedidos reales y le da el 0 correcto.",
ej("SELECT c.nombre, COUNT(*) AS cuenta_filas, COUNT(p.id) AS pedidos\nFROM clientes c\nLEFT JOIN pedidos p ON p.cliente_id = c.id\nGROUP BY c.id, c.nombre\nORDER BY c.id;", "my"),
"Se agrupa por c.id y c.nombre juntos: el id garantiza que dos clientes homónimos no se mezclen, y el nombre se incluye porque aparece en el SELECT. (Algunos motores permiten omitirlo si agrupas por la clave primaria, pero escribirlo siempre funciona en ambos.)",
"Paso a paso con `GROUP BY categoria`: el motor recorre las 8 filas y las reparte (Tecnología: 4 filas, Papelería: 2, Muebles: 2). Luego calcula COUNT y AVG dentro de cada reparto y devuelve una sola fila por reparto.",
"Errores comunes:\nPonerle al SELECT una columna que no está en el GROUP BY ni dentro de una agregación: error.\nUsar WHERE para filtrar por el resultado de una agregación (`WHERE COUNT(*) > 2`): no se puede; eso es trabajo de HAVING (siguiente lección).\nContar con COUNT(*) después de un LEFT JOIN y obtener 1 donde debería haber 0: cuenta una columna de la tabla de la derecha, como COUNT(p.id).",
"Idea clave: GROUP BY forma un grupo por cada valor distinto y devuelve una fila por grupo; en el SELECT solo caben las columnas del grupo y las agregaciones.",
)
L = Leccion(14, "GROUP BY: agrupar filas", "my", t)
L.mc("¿Cuántas filas devuelve esta consulta?", "3", ["8", "1", "2"],
     codigo="SELECT categoria, COUNT(*)\nFROM productos\nGROUP BY categoria;", calc=nfilas)
L.fill("Muestra cuántas unidades en stock hay en cada categoría.",
       "SELECT categoria, SUM(stock) AS unidades FROM productos ___ ___ categoria;", ["GROUP", "BY"], ["ORDER", "WHERE", "SORT"],
       ref="SELECT categoria, SUM(stock) AS unidades FROM productos GROUP BY categoria", cols=True)
L.mc_error("¿Qué ocurre al ejecutar esta consulta en MySQL?", "Da error: nombre no está en el GROUP BY ni dentro de una función de agregación",
           ["Muestra el primer nombre de cada categoría", "Muestra todos los nombres de cada categoría", "Muestra NULL en la columna nombre"],
           codigo="SELECT categoria, nombre\nFROM productos\nGROUP BY categoria;")
L.codigo("Esta consulta debería mostrar cuántos productos hay en cada categoría, pero da error. Corrígela.",
         ["SELECT categoria, COUNT(*) AS productos FROM productos GROUP BY categoria;"],
         inicio="SELECT categoria, COUNT(*) AS productos\nFROM productos;", cols=True,
         pista="Falta decirle al motor por qué columna formar los grupos.")
L.codigo("Muestra cada cliente (aunque no tenga pedidos) con la cantidad de sus pedidos. Columnas: nombre y pedidos. Ordena por id del cliente. Usa los alias c y p y agrupa por c.id y c.nombre.",
         ["SELECT c.nombre, COUNT(p.id) AS pedidos FROM clientes c LEFT JOIN pedidos p ON p.cliente_id = c.id GROUP BY c.id, c.nombre ORDER BY c.id;",
          "SELECT c.nombre, COUNT(p.id) AS pedidos FROM clientes c LEFT JOIN pedidos p ON p.cliente_id = c.id GROUP BY c.nombre, c.id ORDER BY c.id;",
          "SELECT c.nombre, COUNT(p.cliente_id) AS pedidos FROM clientes c LEFT JOIN pedidos p ON p.cliente_id = c.id GROUP BY c.id, c.nombre ORDER BY c.id;",
          "SELECT c.nombre, COUNT(p.id) AS pedidos FROM clientes c LEFT OUTER JOIN pedidos p ON p.cliente_id = c.id GROUP BY c.id, c.nombre ORDER BY c.id;",
          "SELECT c.nombre, COUNT(p.id) AS pedidos FROM clientes c LEFT JOIN pedidos p ON c.id = p.cliente_id GROUP BY c.id, c.nombre ORDER BY c.id;"],
         cols=True, pista="Con LEFT JOIN, usa COUNT(p.id) (no COUNT(*)) para que Pedro dé 0.")
L.guardar()

# ---------------------------------------------------------------- 15 (PostgreSQL)
t = P(
"Ya sabes filtrar filas con WHERE y formar grupos con GROUP BY. ¿Y si quieres filtrar grupos? Por ejemplo, «las categorías que tienen más de 2 productos». Esa condición se calcula sobre el resultado de una agregación (COUNT), que aún no existe cuando se evalúa el WHERE. Por eso hay otra cláusula, HAVING, que se escribe después de GROUP BY y filtra los grupos ya formados.",
ej("SELECT categoria, COUNT(*) AS productos\nFROM productos\nGROUP BY categoria\nHAVING COUNT(*) > 2;", "pg"),
"La regla para no confundirse: WHERE filtra filas (antes de agrupar) y HAVING filtra grupos (después). El orden completo en que el motor trabaja es: FROM / JOIN, WHERE, GROUP BY, HAVING, SELECT, ORDER BY, LIMIT. Y se pueden usar ambos en la misma consulta. Veamos las categorías que tienen al menos dos productos de más de 20:",
ej("SELECT categoria, COUNT(*) AS n\nFROM productos\nWHERE precio > 20\nGROUP BY categoria\nHAVING COUNT(*) >= 2\nORDER BY categoria;", "pg"),
"Primero el WHERE se queda con los productos caros; luego se agrupan por categoría; luego HAVING descarta los grupos con menos de dos. Papelería desapareció en el primer paso porque ninguno de sus productos cuesta más de 20.",
"HAVING puede usar cualquier agregación, no solo la que muestras. Y con JOIN sirve para preguntas como «clientes con 2 o más pedidos»:",
ej("SELECT c.nombre, COUNT(*) AS pedidos\nFROM clientes c\nJOIN pedidos p ON p.cliente_id = c.id\nGROUP BY c.id, c.nombre\nHAVING COUNT(*) >= 2\nORDER BY c.nombre;", "pg"),
"Una diferencia entre motores: MySQL permite usar el alias del SELECT dentro del HAVING (`HAVING pedidos >= 2`). PostgreSQL no, porque HAVING se evalúa antes que el SELECT; ahí hay que repetir la expresión. Repetir la expresión funciona en los dos, así que es la forma recomendable.",
ej_error("SELECT categoria, COUNT(*) AS n FROM productos GROUP BY categoria HAVING n > 2;", "pg", etiq=True),
ej("SELECT categoria, COUNT(*) AS n FROM productos GROUP BY categoria HAVING n > 2;", "my", etiq=True),
)
L = Leccion(15, "HAVING: filtrar grupos", "pg", t)
L.mc("¿Qué cláusula se usa para filtrar grupos ya formados por GROUP BY?", "HAVING", ["WHERE", "ORDER BY", "LIMIT"])
L.mc("¿Qué ciudades devuelve esta consulta?", "Bogotá, Medellín", ["Bogotá, Cali", "Cali, Barranquilla", "Medellín, Cali"],
     codigo="SELECT ciudad\nFROM clientes\nGROUP BY ciudad\nHAVING COUNT(*) >= 2\nORDER BY ciudad;", calc=col0)
L.mc("¿Qué devuelve esta consulta? (Primero WHERE, luego GROUP BY, luego HAVING.)", "Muebles, 2 | Tecnología, 3",
     ["Muebles, 2 | Papelería, 2 | Tecnología, 4", "Tecnología, 4", "Muebles, 2"],
     codigo="SELECT categoria, COUNT(*) AS n\nFROM productos\nWHERE precio > 20\nGROUP BY categoria\nHAVING COUNT(*) > 1\nORDER BY categoria;", calc=todo)
L.orden("Ordena la consulta de las categorías con más de 100 unidades en stock, de mayor a menor.",
        ["SELECT categoria, SUM(stock) AS unidades", "FROM productos", "GROUP BY categoria", "HAVING SUM(stock) > 100", "ORDER BY unidades DESC;"])
L.codigo("Muestra los clientes con 2 o más pedidos: nombre y cantidad de pedidos (alias pedidos), ordenados por nombre. Usa los alias c y p, y agrupa por c.id y c.nombre.",
         ["SELECT c.nombre, COUNT(*) AS pedidos FROM clientes c JOIN pedidos p ON p.cliente_id = c.id GROUP BY c.id, c.nombre HAVING COUNT(*) >= 2 ORDER BY c.nombre;",
          "SELECT c.nombre, COUNT(*) AS pedidos FROM clientes c JOIN pedidos p ON p.cliente_id = c.id GROUP BY c.id, c.nombre HAVING COUNT(*) > 1 ORDER BY c.nombre;",
          "SELECT c.nombre, COUNT(p.id) AS pedidos FROM clientes c JOIN pedidos p ON p.cliente_id = c.id GROUP BY c.id, c.nombre HAVING COUNT(p.id) >= 2 ORDER BY c.nombre;",
          "SELECT c.nombre, COUNT(p.id) AS pedidos FROM clientes c JOIN pedidos p ON p.cliente_id = c.id GROUP BY c.id, c.nombre HAVING COUNT(p.id) > 1 ORDER BY c.nombre;"],
         cols=True, pista="Une clientes con pedidos, agrupa, y filtra los grupos con HAVING COUNT(*) >= 2.")
L.guardar()
