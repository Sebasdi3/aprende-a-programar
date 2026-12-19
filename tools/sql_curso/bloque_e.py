"""Lecciones 21 a 24 del curso de SQL: índices, vistas, transacciones, CTE y funciones de ventana."""
from comun import *

# ---------------------------------------------------------------- 21 (PostgreSQL)
OC_PG = "CREATE TABLE registros AS SELECT g AS id, g % 1000 AS cliente, g % 97 AS monto FROM generate_series(1, 50000) AS g;\nANALYZE registros"
OC_MY = ("CREATE TABLE registros (id INT PRIMARY KEY, cliente INT NOT NULL, monto INT NOT NULL);\n"
         "SET SESSION cte_max_recursion_depth = 50000;\n"
         "INSERT INTO registros WITH RECURSIVE s(n) AS (SELECT 1 UNION ALL SELECT n + 1 FROM s WHERE n < 50000) SELECT n, n % 1000, n % 97 FROM s;\n"
         "ANALYZE TABLE registros")
IDX = "CREATE INDEX idx_registros_cliente ON registros(cliente);\nANALYZE registros"
IDX_MY = "CREATE INDEX idx_registros_cliente ON registros(cliente);\nANALYZE TABLE registros"
t = P(
"Imagina buscar la palabra «pingüino» en un libro de 800 páginas sin índice: tendrías que leer página por página. Con el índice alfabético del final, vas directo a la página. Un índice de base de datos es exactamente eso: una estructura ordenada, aparte de la tabla, que le permite al motor encontrar filas sin leer toda la tabla.",
"Sin índice, ante un `WHERE cliente = 77` el motor revisa fila por fila de toda la tabla (un recorrido completo, full scan). En una tabla de 10 filas ni se nota; en una de 50 millones, es la diferencia entre milisegundos y minutos. Para ver cómo piensa el motor existe EXPLAIN, que muestra el plan sin ejecutar la consulta. Probemos con una tabla de 50.000 filas llamada registros:",
ej_oculto(OC_PG, "EXPLAIN SELECT * FROM registros WHERE cliente = 77;", "pg", crudo=True, titulo="Plan sin índice:"),
"«Seq Scan» significa recorrido secuencial: lee toda la tabla y descarta lo que no cumple. Ahora creamos un índice sobre esa columna. La sintaxis es igual en PostgreSQL y en MySQL:",
codigo("CREATE INDEX idx_registros_cliente ON registros(cliente);"),
ej_oculto(OC_PG + ";\n" + IDX, "EXPLAIN SELECT * FROM registros WHERE cliente = 77;", "pg", crudo=True, titulo="Plan con índice:"),
"Ahora usa el índice (la línea «Index Scan» o «Bitmap Index Scan») y estima leer unas 50 filas en lugar de 50.000. Tus números exactos serán distintos, pero la forma del plan será parecida. En MySQL el mismo experimento se ve así (usando `EXPLAIN FORMAT=TREE`, que muestra el plan como un árbol):",
ej_oculto(OC_MY, "EXPLAIN FORMAT=TREE SELECT * FROM registros WHERE cliente = 77;", "my", crudo=True, titulo="Plan sin índice:", etiq=True),
ej_oculto(OC_MY + ";\n" + IDX_MY, "EXPLAIN FORMAT=TREE SELECT * FROM registros WHERE cliente = 77;", "my", crudo=True, titulo="Plan con índice:"),
"Los índices no son gratis. Cada INSERT, UPDATE y DELETE tiene que mantener los índices al día, así que demasiados índices vuelven lentas las escrituras, y además ocupan espacio. La regla práctica: indexa lo que se busca, une y ordena mucho (columnas de WHERE, claves foráneas usadas en JOIN, columnas de ORDER BY), y no indexes a ciegas.",
"Algunos detalles que conviene conocer:\nLa clave primaria y las columnas UNIQUE ya tienen un índice automático.\nUn índice puede ser único: `CREATE UNIQUE INDEX idx_correo ON clientes(correo)` además impide repetidos.\nUn índice compuesto cubre varias columnas, `CREATE INDEX idx ON pedidos(cliente_id, fecha)`, y sirve para búsquedas que usen la primera columna sola o la primera y la segunda; no sirve si solo buscas por la segunda (importa el orden).\nUn índice normal no ayuda si aplicas una función a la columna (`WHERE LOWER(nombre) = 'ana'`) ni con un comodín al inicio (`LIKE '%ana'`): no hay forma de ir «directo» a un texto que puede empezar por cualquier cosa.\nSi la columna casi siempre tiene el mismo valor (por ejemplo, tiene solo dos valores distintos), el índice casi no ayuda.",
"Para borrar un índice la sintaxis cambia: PostgreSQL usa solo el nombre del índice; MySQL necesita decir de qué tabla es.",
ok("DROP INDEX idx_clientes_ciudad;", "pg", previo="CREATE INDEX idx_clientes_ciudad ON clientes(ciudad)", etiq=True),
ok("DROP INDEX idx_clientes_ciudad ON clientes;", "my", previo="CREATE INDEX idx_clientes_ciudad ON clientes(ciudad)", etiq=True),
)
L = Leccion(21, "Índices y EXPLAIN", "pg", t)
L.mc("¿Sobre qué columna conviene crear un índice?", "pedidos.cliente_id, porque se usa constantemente en JOIN y en WHERE",
     ["Todas las columnas de todas las tablas, por si acaso", "Una columna que casi nunca se consulta", "Una columna que solo se escribe y nunca se lee"])
L.mc("¿Cuál de estas condiciones NO puede aprovechar un índice normal sobre la columna nombre?", "WHERE nombre LIKE '%ana'",
     ["WHERE nombre = 'Ana'", "WHERE nombre >= 'M'", "ORDER BY nombre LIMIT 10"])
L.fill("Crea un índice sobre la columna cliente_id de la tabla pedidos.",
       "CREATE ___ idx_pedidos_cliente ON pedidos(___);", ["INDEX", "cliente_id"], ["VIEW", "TABLE", "id"],
       ref="CREATE INDEX idx_pedidos_cliente ON pedidos(cliente_id)")
L.orden("Ordena: crear una tabla, crearle un índice, borrar el índice y por último borrar la tabla.",
        ["CREATE TABLE logs (id INT PRIMARY KEY, nivel VARCHAR(10));", "CREATE INDEX idx_logs_nivel ON logs(nivel);",
         "DROP INDEX idx_logs_nivel;", "DROP TABLE logs;"])
L.codigo("Las consultas buscan pedidos por cliente y luego por fecha. Crea un índice compuesto llamado idx_pedidos_cliente_fecha sobre pedidos con las columnas cliente_id y fecha (en ese orden).",
         ["CREATE INDEX idx_pedidos_cliente_fecha ON pedidos(cliente_id, fecha);",
          "CREATE INDEX idx_pedidos_cliente_fecha ON pedidos (cliente_id, fecha);",
          "CREATE INDEX idx_pedidos_cliente_fecha ON pedidos USING btree (cliente_id, fecha);"],
         sonda="SELECT indexdef FROM pg_indexes WHERE indexname = 'idx_pedidos_cliente_fecha'",
         salida="Después de ejecutarla, consultar el índice en pg_indexes debe mostrar:", ambos=False,
         pista="Las columnas van entre paréntesis, en el orden en que se buscan.")
L.guardar()

# ---------------------------------------------------------------- 22 (MySQL)
V_DET = "CREATE VIEW v_detalle AS\nSELECT p.id AS pedido, c.nombre AS cliente, pr.nombre AS producto,\n       d.cantidad, d.cantidad * pr.precio AS subtotal\nFROM pedidos p\nJOIN clientes c ON c.id = p.cliente_id\nJOIN detalle_pedido d ON d.pedido_id = p.id\nJOIN productos pr ON pr.id = d.producto_id;"
V_CAROS = "CREATE VIEW caros AS\nSELECT * FROM productos WHERE precio > 100\nWITH CHECK OPTION;"
t = P(
"En la lección 11 escribiste una consulta con cuatro JOIN. Imagina tener que repetirla en cada reporte. Una vista es una consulta con nombre: la guardas una vez y después la usas como si fuera una tabla. Es como un atajo en el escritorio que, al abrirlo, ejecuta la consulta.",
codigo(V_DET),
"Y ahora se consulta como cualquier tabla, filtrando, ordenando o agrupando:",
ej_sonda(V_DET, "SELECT cliente, SUM(subtotal) AS total\nFROM v_detalle\nGROUP BY cliente\nORDER BY total DESC;", "my", titulo="Resultado:"),
"Algo importante: una vista normal no guarda datos, solo la consulta. Cada vez que la usas, el motor la ejecuta con los datos de ese momento. Si cambian las tablas de origen, la vista cambia sola:",
ej_sonda("CREATE VIEW caros AS SELECT * FROM productos WHERE precio > 100;\nUPDATE productos SET precio = 150 WHERE id = 6", "SELECT nombre, precio FROM caros ORDER BY nombre;", "my", titulo="Con la silla subida a 150, la vista incluye tres productos:"),
"Para qué sirven: simplifican consultas complejas, dan un nombre claro a una lógica de negocio y permiten esconder columnas (por ejemplo, mostrar clientes sin su correo). Una vista simple, sobre una sola tabla y sin agrupaciones, incluso se puede actualizar: los cambios van a la tabla original. WITH CHECK OPTION añade una protección: impide cambios que dejarían una fila fuera de la vista.",
ej_error(V_CAROS + "\nUPDATE caros SET precio = 50 WHERE id = 3;", "my", ver="UPDATE caros SET precio = 50 WHERE id = 3;", etiq=True),
ej_error(V_CAROS + "\nUPDATE caros SET precio = 50 WHERE id = 3;", "pg", ver="UPDATE caros SET precio = 50 WHERE id = 3;", etiq=True),
"Otras sentencias que debes conocer, iguales en los dos motores: `CREATE OR REPLACE VIEW` cambia la definición de una vista existente y `DROP VIEW nombre` la borra (sin tocar los datos de las tablas).",
"Una diferencia: PostgreSQL tiene vistas materializadas, que sí guardan el resultado en disco y se actualizan cuando tú lo pides. Son útiles para reportes pesados. MySQL no las tiene (se imitan con una tabla de resumen que se recarga periódicamente).",
ok("CREATE MATERIALIZED VIEW mv_ventas AS SELECT categoria, SUM(precio * stock) AS valor FROM productos GROUP BY categoria;\nREFRESH MATERIALIZED VIEW mv_ventas;", "pg", etiq=True),
)
L = Leccion(22, "Vistas", "my", t)
L.mc("¿Qué guarda una vista normal?", "La consulta, no los datos", ["Una copia de los datos en el momento de crearla", "Solo los índices de la tabla", "Una copia de seguridad de la tabla"])
L.mc("¿Cuántas filas tiene la vista al final? (La vista se evalúa cada vez que se usa.)", "3", ["2", "1", "6"],
     codigo="CREATE VIEW caros AS\nSELECT * FROM productos WHERE precio > 100;\nUPDATE productos SET precio = 150 WHERE id = 6;\nSELECT COUNT(*) FROM caros;", calc=unico)
L.fill("Crea una vista con los pedidos pendientes.",
       "CREATE ___ v_pendientes ___ SELECT * FROM pedidos WHERE estado = 'pendiente';", ["VIEW", "AS"], ["TABLE", "FROM", "INDEX"],
       ref="CREATE VIEW v_pendientes AS SELECT * FROM pedidos WHERE estado = 'pendiente'", sonda="SELECT COUNT(*) AS n FROM v_pendientes")
L.orden("Ordena: crear una vista con el valor de inventario por categoría y luego consultarla.",
        ["CREATE VIEW v_valor AS", "SELECT categoria, SUM(precio * stock) AS valor", "FROM productos", "GROUP BY categoria;", "SELECT * FROM v_valor ORDER BY categoria;"])
L.codigo("Crea una vista llamada v_resumen_clientes con dos columnas: nombre del cliente y pedidos (cuántos pedidos tiene; los clientes sin pedidos deben aparecer con 0). Usa los alias c y p.",
         ["CREATE VIEW v_resumen_clientes AS SELECT c.nombre, COUNT(p.id) AS pedidos FROM clientes c LEFT JOIN pedidos p ON p.cliente_id = c.id GROUP BY c.id, c.nombre;",
          "CREATE OR REPLACE VIEW v_resumen_clientes AS SELECT c.nombre, COUNT(p.id) AS pedidos FROM clientes c LEFT JOIN pedidos p ON p.cliente_id = c.id GROUP BY c.id, c.nombre;",
          "CREATE VIEW v_resumen_clientes AS SELECT c.nombre, COUNT(p.id) AS pedidos FROM clientes c LEFT JOIN pedidos p ON c.id = p.cliente_id GROUP BY c.id, c.nombre;",
          "CREATE VIEW v_resumen_clientes AS SELECT c.nombre, COUNT(p.cliente_id) AS pedidos FROM clientes c LEFT JOIN pedidos p ON p.cliente_id = c.id GROUP BY c.id, c.nombre;"],
         sonda="SELECT * FROM v_resumen_clientes ORDER BY nombre", cols=True,
         salida="Después de ejecutarla, SELECT * FROM v_resumen_clientes ORDER BY nombre debe mostrar:",
         pista="Es la consulta de la lección 14 (LEFT JOIN + COUNT + GROUP BY) precedida de CREATE VIEW ... AS.")
L.guardar()

# ---------------------------------------------------------------- 23 (PostgreSQL)
CUENTAS = "CREATE TABLE cuentas (\n  id INT PRIMARY KEY,\n  titular VARCHAR(30) NOT NULL,\n  saldo NUMERIC(10,2) NOT NULL CHECK (saldo >= 0)\n);\nINSERT INTO cuentas VALUES (1, 'Ana', 500.00), (2, 'Luis', 100.00);"
FALLO = "BEGIN;\nUPDATE cuentas SET saldo = saldo + 900 WHERE id = 2;\nUPDATE cuentas SET saldo = saldo - 900 WHERE id = 1;\nSELECT * FROM cuentas ORDER BY id;\nCOMMIT;\nSELECT * FROM cuentas ORDER BY id;"
DDL = "BEGIN;\nCREATE TABLE temporal (x INT);\nROLLBACK;\nSELECT * FROM temporal;"
t = P(
"Piensa en una transferencia bancaria: se resta dinero de una cuenta y se suma a otra. Son dos sentencias. ¿Qué pasa si el sistema se cae entre las dos? El dinero desaparecería. Una transacción agrupa varias sentencias para que se cumplan todas o ninguna. Se abre con BEGIN, se confirma con COMMIT y, si algo sale mal, se deshace todo con ROLLBACK.",
"Se suele explicar con la sigla ACID: Atomicidad (todo o nada), Consistencia (la base pasa de un estado válido a otro válido, respetando las restricciones), Aislamiento (varias transacciones a la vez no se estorban) y Durabilidad (lo confirmado no se pierde aunque se apague el servidor). Para los ejemplos usaremos dos cuentas:",
ok(CUENTAS, "pg"),
ej_oculto(CUENTAS, "BEGIN;\nUPDATE cuentas SET saldo = saldo - 200 WHERE id = 1;\nUPDATE cuentas SET saldo = saldo + 200 WHERE id = 2;\nCOMMIT;\nSELECT * FROM cuentas ORDER BY id;", "pg", titulo="Con COMMIT, la transferencia queda guardada:"),
ej_oculto(CUENTAS, "BEGIN;\nUPDATE cuentas SET saldo = saldo - 200 WHERE id = 1;\nROLLBACK;\nSELECT * FROM cuentas ORDER BY id;", "pg", titulo="Con ROLLBACK, es como si nada hubiera pasado:"),
"Hasta ahora cada sentencia se guardaba sola (modo autocommit). Dentro de BEGIN ... COMMIT los cambios no son definitivos ni visibles para otros hasta el COMMIT. Se puede escribir START TRANSACTION en vez de BEGIN y funciona en los dos motores.",
"Ahora el caso que importa: ¿qué pasa si una sentencia falla en medio? Intentemos pasarle 900 a Luis sacándolos de la cuenta de Ana, que solo tiene 500 (la regla CHECK lo prohíbe, así que el segundo UPDATE falla). Fíjate cómo reaccionan los dos motores:",
ej_cont(FALLO, "pg", previo=CUENTAS, etiq=True),
ej_cont(FALLO, "my", previo=CUENTAS, etiq=True),
"PostgreSQL marca la transacción como abortada: rechaza todo lo que siga hasta que termines, y el COMMIT en realidad hace ROLLBACK, así que no se pierde nada. MySQL solo rechaza la sentencia que falló y deja la transacción abierta: el COMMIT confirma los 900 que ya se habían sumado a Luis y deja a Ana sin descontar. La base queda inconsistente. Moraleja: tu programa siempre debe revisar si hubo error y, si lo hubo, ejecutar ROLLBACK.",
"Otra diferencia importante: la estructura de la base. En PostgreSQL hasta CREATE TABLE y ALTER TABLE forman parte de la transacción y se pueden deshacer. En MySQL, cualquier sentencia que cambia la estructura confirma la transacción en curso por su cuenta (commit implícito):",
ej_cont(DDL, "pg", etiq=True),
ej_cont(DDL, "my", etiq=True),
"Para terminar, dos ideas más. SAVEPOINT marca un punto intermedio al que puedes volver con ROLLBACK TO sin cancelar toda la transacción. Y el aislamiento tiene niveles: por defecto PostgreSQL usa READ COMMITTED y MySQL (InnoDB) usa REPEATABLE READ, así que dos transacciones simultáneas pueden «ver» cosas distintas según el motor. Cuando necesites reservar una fila mientras decides qué hacer con ella, `SELECT ... FOR UPDATE` la bloquea para los demás hasta que termine tu transacción.",
)
L = Leccion(23, "Transacciones", "pg", t)
L.mc("¿Qué hace ROLLBACK?", "Deshace todos los cambios hechos desde el BEGIN",
     ["Confirma los cambios para que otros los vean", "Borra la tabla en la que se trabajaba", "Repite la última sentencia"])
L.mc("La tabla cuentas tiene a Ana (id 1) con saldo 500 y a Luis (id 2) con 100. ¿Qué muestra la última consulta?", "500", ["400", "600", "0"],
     codigo="BEGIN;\nUPDATE cuentas SET saldo = saldo - 100 WHERE id = 1;\nROLLBACK;\nSELECT saldo FROM cuentas WHERE id = 1;", calc=unico, previo=CUENTAS)
L.fill("Confirma la transferencia de 100 de Ana a Luis.",
       "BEGIN;\nUPDATE cuentas SET saldo = saldo - 100 WHERE id = 1;\nUPDATE cuentas SET saldo = saldo + 100 WHERE id = 2;\n___;", ["COMMIT"], ["ROLLBACK", "SAVEPOINT", "DELETE"],
       ref="BEGIN; UPDATE cuentas SET saldo = saldo - 100 WHERE id = 1; UPDATE cuentas SET saldo = saldo + 100 WHERE id = 2; COMMIT", sonda="SELECT id, saldo FROM cuentas ORDER BY id", previo=CUENTAS)
L.orden("Ordena para probar un cambio en la cuenta de Ana y deshacerlo, dejando su saldo intacto.",
        ["BEGIN;", "UPDATE cuentas SET saldo = saldo - 100 WHERE id = 1;", "ROLLBACK;"],
        previo=CUENTAS, sonda="SELECT saldo FROM cuentas WHERE id = 1")
L.codigo("Transfiere 150 de la cuenta 1 a la cuenta 2 como una sola transacción confirmada (primero resta a la cuenta 1 y después suma a la cuenta 2).",
         ["BEGIN; UPDATE cuentas SET saldo = saldo - 150 WHERE id = 1; UPDATE cuentas SET saldo = saldo + 150 WHERE id = 2; COMMIT;",
          "START TRANSACTION; UPDATE cuentas SET saldo = saldo - 150 WHERE id = 1; UPDATE cuentas SET saldo = saldo + 150 WHERE id = 2; COMMIT;",
          "BEGIN; UPDATE cuentas SET saldo = saldo + 150 WHERE id = 2; UPDATE cuentas SET saldo = saldo - 150 WHERE id = 1; COMMIT;",
          "START TRANSACTION; UPDATE cuentas SET saldo = saldo + 150 WHERE id = 2; UPDATE cuentas SET saldo = saldo - 150 WHERE id = 1; COMMIT;"],
         previo=CUENTAS, sonda="SELECT id, saldo FROM cuentas ORDER BY id",
         salida="Con las cuentas del ejemplo (Ana 500, Luis 100), después de ejecutarla SELECT id, saldo FROM cuentas ORDER BY id debe mostrar:",
         pista="BEGIN, dos UPDATE y COMMIT.")
L.guardar()

# ---------------------------------------------------------------- 24 (MySQL)
TOT = "WITH totales AS (\n  SELECT p.id AS pedido, p.fecha, SUM(d.cantidad * pr.precio) AS total\n  FROM pedidos p\n  JOIN detalle_pedido d ON d.pedido_id = p.id\n  JOIN productos pr ON pr.id = d.producto_id\n  GROUP BY p.id, p.fecha\n)\n"
t = P(
"Las dos herramientas de esta lección sirven para escribir consultas complejas de forma ordenada. Ambas existen en PostgreSQL desde hace años y en MySQL desde la versión 8.0 (antes no existían).",
"Una CTE (Common Table Expression) es una subconsulta con nombre, escrita antes de la consulta principal con WITH. Es como una subconsulta en el FROM, pero se lee de arriba abajo, puede reutilizarse y se pueden encadenar varias, separadas por comas:",
ej("WITH caros AS (\n  SELECT nombre, categoria, precio FROM productos WHERE precio > 30\n)\nSELECT categoria, COUNT(*) AS n, MAX(precio) AS maximo\nFROM caros\nGROUP BY categoria\nORDER BY categoria;", "my"),
"Una CTE recursiva se refiere a sí misma: tiene una parte inicial, una parte que se repite y una condición de parada. Sirve para recorrer jerarquías (árboles de categorías, organigramas) o generar series. Se escribe WITH RECURSIVE en los dos motores. Aquí, los números del 1 al 5:",
ej("WITH RECURSIVE n(x) AS (\n  SELECT 1\n  UNION ALL\n  SELECT x + 1 FROM n WHERE x < 5\n)\nSELECT x, x * x AS cuadrado FROM n;", "my"),
"Sin la condición `WHERE x < 5` el ciclo no terminaría; MySQL lo corta a las 1000 repeticiones con un error, PostgreSQL sigue hasta que lo detengas.",
"Las funciones de ventana calculan algo sobre un grupo de filas relacionadas con la actual, pero sin colapsarlas en una sola, como haría GROUP BY. Se reconocen por la palabra OVER. Dentro de OVER, PARTITION BY define los grupos y ORDER BY el orden dentro de cada grupo. Aquí, cada producto con el promedio de su categoría y su puesto por precio dentro de ella:",
ej("SELECT nombre, categoria, precio,\n       ROUND(AVG(precio) OVER (PARTITION BY categoria), 2) AS promedio_categoria,\n       ROW_NUMBER() OVER (PARTITION BY categoria ORDER BY precio DESC) AS puesto\nFROM productos\nORDER BY categoria, puesto;", "my"),
"Observa que todas las filas siguen ahí (con GROUP BY habrían quedado tres). Hay varias funciones para numerar: ROW_NUMBER da 1, 2, 3 sin repetir; RANK da el mismo número a los empates y salta los siguientes; DENSE_RANK da el mismo a los empates sin saltar. Con las cantidades de las líneas de pedido (hay muchas repetidas) se nota:",
ej("SELECT pedido_id, producto_id, cantidad,\n       ROW_NUMBER() OVER (ORDER BY cantidad DESC, pedido_id, producto_id) AS fila,\n       RANK() OVER (ORDER BY cantidad DESC) AS rango,\n       DENSE_RANK() OVER (ORDER BY cantidad DESC) AS rango_denso\nFROM detalle_pedido\nORDER BY fila;", "my"),
"También sirven para acumulados y para comparar con la fila anterior: SUM(...) OVER (ORDER BY ...) va sumando, y LAG(columna) trae el valor de la fila anterior. Combinadas con una CTE, resuelven reportes que de otra forma serían un enredo:",
ej(TOT + "SELECT pedido, fecha, total,\n       SUM(total) OVER (ORDER BY fecha, pedido) AS acumulado,\n       total - LAG(total) OVER (ORDER BY fecha, pedido) AS cambio\nFROM totales\nORDER BY fecha, pedido;", "my"),
"Una regla importante: una función de ventana no se puede usar directamente en el WHERE. Para filtrar por su resultado (por ejemplo, «el primero de cada grupo»), se calcula dentro de una CTE o subconsulta, y se filtra afuera:",
ej("WITH ranking AS (\n  SELECT nombre, categoria, precio,\n         ROW_NUMBER() OVER (PARTITION BY categoria ORDER BY precio DESC) AS puesto\n  FROM productos\n)\nSELECT categoria, nombre, precio\nFROM ranking\nWHERE puesto = 1\nORDER BY categoria;", "my"),
)
L = Leccion(24, "CTE y funciones de ventana", "my", t)
L.mc("¿Qué producto aparece en la primera fila y qué puesto tiene?", "Monitor, 1", ["Silla, 1", "Lápiz, 1", "Monitor, 2"],
     codigo="SELECT nombre,\n       ROW_NUMBER() OVER (ORDER BY precio DESC) AS puesto\nFROM productos\nORDER BY puesto\nLIMIT 1;", calc=fila(0))
L.mc("¿Qué devuelve esta consulta?", "15", ["5", "10", "25"],
     codigo="WITH RECURSIVE n(x) AS (\n  SELECT 1\n  UNION ALL\n  SELECT x + 1 FROM n WHERE x < 5\n)\nSELECT SUM(x) FROM n;", calc=unico)
L.fill("Muestra cada producto junto al stock total de su categoría.",
       "SELECT nombre, categoria, ___(stock) OVER (PARTITION ___ categoria) AS stock_categoria FROM productos;", ["SUM", "BY"], ["AVG", "COUNT", "GROUP"],
       ref="SELECT nombre, categoria, SUM(stock) OVER (PARTITION BY categoria) AS stock_categoria FROM productos", cols=True)
L.orden("Ordena la consulta que cuenta los productos caros por categoría usando una CTE.",
        ["WITH caros AS (", "SELECT nombre, categoria FROM productos", "WHERE precio > 30", ")", "SELECT categoria, COUNT(*) AS n FROM caros GROUP BY categoria ORDER BY categoria;"])
L.codigo("Muestra el producto más caro de cada categoría (columnas nombre, categoria y precio), ordenado por categoría. Usa ROW_NUMBER y una CTE.",
         ["WITH ranking AS (SELECT nombre, categoria, precio, ROW_NUMBER() OVER (PARTITION BY categoria ORDER BY precio DESC) AS puesto FROM productos) SELECT nombre, categoria, precio FROM ranking WHERE puesto = 1 ORDER BY categoria;",
          "WITH ranking AS (SELECT nombre, categoria, precio, RANK() OVER (PARTITION BY categoria ORDER BY precio DESC) AS puesto FROM productos) SELECT nombre, categoria, precio FROM ranking WHERE puesto = 1 ORDER BY categoria;",
          "SELECT nombre, categoria, precio FROM (SELECT nombre, categoria, precio, ROW_NUMBER() OVER (PARTITION BY categoria ORDER BY precio DESC) AS puesto FROM productos) r WHERE puesto = 1 ORDER BY categoria;"],
         cols=True, pista="Calcula el puesto con ROW_NUMBER() OVER (PARTITION BY categoria ORDER BY precio DESC) en la CTE y filtra puesto = 1 afuera.")
L.guardar()
