"""Lecciones 6 a 10 del curso de SQL: ordenar, modificar datos, tipos, crear tablas, claves foráneas."""
from comun import *

# ---------------------------------------------------------------- 6 (MySQL)
t = P(
"Si no pides un orden, el motor te devuelve las filas como le resulte más cómodo, y ese orden puede cambiar. Cuando el orden importa, hay que pedirlo con ORDER BY, que va casi al final de la consulta. Por defecto ordena de menor a mayor (ASC); con DESC, de mayor a menor.",
ej("SELECT nombre, precio FROM productos ORDER BY precio DESC;", "my"),
"Puedes ordenar por varias columnas: se usa la primera y, solo si hay empates, la segunda, y así. También puedes ordenar por un alias o por una expresión:",
ej("SELECT nombre, categoria, precio FROM productos ORDER BY categoria, precio DESC;", "my"),
ej("SELECT nombre, precio * stock AS valor FROM productos ORDER BY valor DESC;", "my"),
"LIMIT recorta el resultado a las primeras n filas. Junto con ORDER BY responde preguntas como «¿cuál es el producto más caro?» o «los 3 más baratos». Con OFFSET saltas filas al comienzo: es la base de la paginación («página 2 de a 3 resultados»).",
ej("SELECT nombre, precio FROM productos ORDER BY precio DESC LIMIT 3;", "my"),
ej("SELECT nombre, precio FROM productos ORDER BY precio DESC LIMIT 3 OFFSET 3;", "my"),
"`LIMIT 3 OFFSET 3` funciona igual en PostgreSQL y en MySQL. MySQL además acepta una forma abreviada, `LIMIT 3, 3`, donde el primer número es el salto y el segundo la cantidad (¡al revés de como suena!). Es mejor usar siempre OFFSET, que es más claro y portable.",
"DISTINCT elimina las filas repetidas del resultado. Muy útil para preguntar «¿qué valores distintos existen?»:",
ej("SELECT DISTINCT ciudad FROM clientes ORDER BY ciudad;", "my"),
"Ahora una diferencia que sorprende: dónde van los NULL al ordenar. MySQL los considera los más pequeños (primero en ASC); PostgreSQL los considera los más grandes (al final en ASC):",
ej("SELECT nombre, correo FROM clientes ORDER BY correo, nombre;", "my", etiq=True),
ej("SELECT nombre, correo FROM clientes ORDER BY correo, nombre;", "pg", etiq=True),
"En PostgreSQL puedes decidirlo con NULLS FIRST o NULLS LAST (`ORDER BY correo NULLS FIRST`). MySQL no lo tiene, pero se logra con un truco: ordenar primero por `correo IS NULL`, que vale 0 si hay correo y 1 si no.",
ej("SELECT nombre, correo FROM clientes ORDER BY correo IS NULL, correo, nombre;", "my"),
"Por último, el orden de los textos depende de la collation: no todos los entornos ordenan igual las tildes ni las mayúsculas. Si tu orden debe ser idéntico en todas partes, prueba siempre con tus datos reales.",
)
L = Leccion(6, "ORDER BY, LIMIT, OFFSET y DISTINCT", "my", t)
L.mc("¿Qué producto muestra esta consulta?", "Monitor", ["Silla", "Escritorio", "Lápiz"],
     codigo="SELECT nombre FROM productos\nORDER BY precio DESC\nLIMIT 1;", calc=unico)
L.mc("¿Cuántas filas devuelve esta consulta?", "4", ["6", "3", "2"],
     codigo="SELECT DISTINCT ciudad FROM clientes;", calc=nfilas)
L.mc("En MySQL, ¿qué cliente aparece primero con esta consulta? (Recuerda dónde van los NULL.)", "María Ruiz",
     ["Ana Gómez", "Carlos Díaz", "Pedro Nieto"],
     codigo="SELECT nombre FROM clientes\nORDER BY correo, nombre\nLIMIT 1;", calc=unico)
L.orden("Ordena la consulta de los 3 productos más caros.",
        ["SELECT nombre, precio", "FROM productos", "ORDER BY precio DESC", "LIMIT 3;"])
L.codigo("Un sitio web muestra los productos de a 3 por página, del más barato al más caro. Escribe la consulta de la página 2: nombre y precio.",
         ["SELECT nombre, precio FROM productos ORDER BY precio LIMIT 3 OFFSET 3;",
          "SELECT nombre, precio FROM productos ORDER BY precio ASC LIMIT 3 OFFSET 3;",
          "SELECT nombre, precio FROM productos ORDER BY precio LIMIT 3, 3;",
          "SELECT nombre, precio FROM productos ORDER BY precio ASC LIMIT 3, 3;"],
         pista="La página 2 se salta las 3 primeras filas y muestra las 3 siguientes.")
L.guardar()

# ---------------------------------------------------------------- 7 (PostgreSQL)
t = P(
"Hasta ahora solo leías datos. Estas tres sentencias los cambian, así que se usan con cuidado: INSERT agrega filas, UPDATE modifica filas que ya existen y DELETE las borra.",
"INSERT INTO nombra la tabla, entre paréntesis las columnas que vas a llenar y, después de VALUES, los valores en el mismo orden. Las fechas se escriben como texto 'AAAA-MM-DD'.",
ej_sonda("INSERT INTO clientes (id, nombre, ciudad, correo, fecha_registro)\nVALUES (7, 'Laura Mora', 'Cali', 'laura@correo.com', '2026-02-01');", "SELECT * FROM clientes WHERE id = 7;", "pg"),
"Si omites una columna, la fila recibe su valor por defecto o, si no tiene, NULL (siempre que la columna admita NULL). Puedes insertar varias filas en una sola sentencia separándolas con comas:",
ej_sonda("INSERT INTO productos (id, nombre, categoria, precio, stock)\nVALUES (9, 'Webcam', 'Tecnología', 45.00, 10),\n       (10, 'Regla', 'Papelería', 1.50, 300);", "SELECT id, nombre, stock FROM productos WHERE id >= 9;", "pg"),
"UPDATE cambia valores: SET dice qué columnas y con qué valor, y WHERE dice a cuáles filas. El valor nuevo puede calcularse a partir del actual:",
ej_sonda("UPDATE productos SET stock = stock - 5, precio = 26.00 WHERE id = 1;", "SELECT id, nombre, precio, stock FROM productos WHERE id = 1;", "pg"),
"Ahora el error más temido de SQL: olvidar el WHERE. La sentencia es válida, el motor no avisa y cambia TODAS las filas.",
ej_sonda("UPDATE productos SET stock = 0;", "SELECT nombre, stock FROM productos;", "pg"),
"DELETE borra las filas que cumplan la condición. Sin WHERE vacía toda la tabla.",
ej_sonda("DELETE FROM clientes WHERE id = 6;", "SELECT COUNT(*) AS clientes_que_quedan FROM clientes;", "pg"),
"Hábito de profesionales: antes de un UPDATE o un DELETE, escribe un SELECT con el mismo WHERE y mira qué filas toca. Si te convence, cambias SELECT por UPDATE o DELETE. Y recuerda que por defecto cada sentencia se guarda de inmediato; en la lección de transacciones verás cómo poder deshacer.",
"PostgreSQL tiene un regalo que MySQL no ofrece: RETURNING, que devuelve las filas afectadas sin necesidad de un SELECT aparte. Muy cómodo para ver qué cambiaste:",
ej("UPDATE productos SET stock = stock - 1 WHERE id = 1 RETURNING id, nombre, stock;", "pg"),
"En MySQL esa palabra no existe y da error de sintaxis:",
ej_error("UPDATE productos SET stock = stock - 1 WHERE id = 1 RETURNING id, nombre, stock;", "my"),
)
L = Leccion(7, "INSERT, UPDATE y DELETE", "pg", t)
L.mc("¿Cuántas filas modifica esta sentencia?", "8", ["1", "0", "Da un error por no tener WHERE"],
     codigo="UPDATE productos SET stock = 0;", calc=lambda r: str(r.afectadas))
L.mc("¿Cuál sentencia borra únicamente al cliente con id 6?", "DELETE FROM clientes WHERE id = 6;",
     ["DELETE FROM clientes;", "DELETE clientes WHERE id = 6;", "REMOVE FROM clientes WHERE id = 6;"])
L.fill("Suma 10 unidades al stock del producto 5 (solo a ese producto).",
       "UPDATE productos ___ stock = stock + 10 ___ id = 5;", ["SET", "WHERE"], ["VALUES", "FROM", "AND"],
       ref="UPDATE productos SET stock = stock + 10 WHERE id = 5", sonda="SELECT id, stock FROM productos ORDER BY id")
L.orden("Ordena las sentencias: crear el producto 9, restarle una unidad de stock y borrarlo solo cuando le queden 9.",
        ["INSERT INTO productos VALUES (9, 'Webcam', 'Tecnología', 45.00, 10);",
         "UPDATE productos SET stock = stock - 1 WHERE id = 9;",
         "DELETE FROM productos WHERE id = 9 AND stock = 9;"],
        sonda="SELECT id, stock FROM productos WHERE id = 9")
L.codigo("Registra a la cliente con id 7, nombre Laura Mora, ciudad Cali, fecha de registro 2026-02-01 y sin correo (déjalo en NULL).",
         ["INSERT INTO clientes (id, nombre, ciudad, fecha_registro) VALUES (7, 'Laura Mora', 'Cali', '2026-02-01');",
          "INSERT INTO clientes (id, nombre, ciudad, correo, fecha_registro) VALUES (7, 'Laura Mora', 'Cali', NULL, '2026-02-01');",
          "INSERT INTO clientes VALUES (7, 'Laura Mora', 'Cali', NULL, '2026-02-01');"],
         sonda="SELECT * FROM clientes WHERE id = 7",
         salida="Después de ejecutarla, SELECT * FROM clientes WHERE id = 7 debe mostrar:",
         pista="Si nombras las columnas, puedes omitir correo; si no las nombras, debes poner todos los valores en orden.")
L.guardar()

# ---------------------------------------------------------------- 8 (MySQL)
t = P(
"Cada columna guarda un solo tipo de dato, y elegir bien el tipo importa: ahorra espacio, evita errores y hace que las comparaciones y los cálculos funcionen como esperas. Estos son los que más usarás, con su nombre en cada motor:",
"Enteros: SMALLINT, INT y BIGINT (igual en los dos; INT guarda hasta unos 2.147 millones).\nDecimales exactos: NUMERIC(p, s) o DECIMAL(p, s), donde p son los dígitos totales y s los que van tras la coma. NUMERIC(10,2) guarda hasta 99.999.999,99. Igual en los dos.\nDecimales aproximados: FLOAT y DOUBLE en MySQL; REAL y DOUBLE PRECISION en PostgreSQL.\nTexto: CHAR(n) de largo fijo, VARCHAR(n) de largo variable hasta n y TEXT para textos largos.\nFechas: DATE (solo día), TIME (solo hora), y para día y hora juntos DATETIME en MySQL o TIMESTAMP en PostgreSQL.\nVerdadero o falso: BOOLEAN real en PostgreSQL; en MySQL BOOLEAN es solo otro nombre de un entero pequeño (1 y 0).\nDatos con forma de documento: JSON en MySQL; JSON y JSONB en PostgreSQL.",
"La regla de oro: para dinero usa siempre DECIMAL o NUMERIC, nunca FLOAT ni DOUBLE. Los aproximados guardan los números en binario y algunos decimales sencillos no caben exactamente, como 0,1 o 0,2:",
ej("SELECT 0.1 + 0.2 AS exacto,\n       0.1e0 + 0.2e0 AS aproximado,\n       0.1e0 + 0.2e0 = 0.3e0 AS son_iguales;", "my"),
"El resultado aproximado arrastra un error diminuto y la comparación con 0,3 resulta falsa (0). Con un precio de tienda ese error terminaría descuadrando las cuentas.",
"Otra regla: un teléfono, una cédula o un código postal son números solo en apariencia. No se suman, y pueden empezar por cero. Se guardan como texto (VARCHAR).",
"Para convertir un valor de un tipo a otro se usa CAST(valor AS tipo), que funciona igual en los dos motores para los tipos comunes:",
ej("SELECT CAST('2026-03-15' AS DATE) AS fecha,\n       CAST('12.345' AS DECIMAL(10,2)) AS dinero,\n       CAST(7 AS DECIMAL(5,1)) AS con_decimal;", "my"),
"Pero ante una conversión imposible los motores reaccionan distinto: MySQL silenciosamente la convierte en 0 y PostgreSQL protesta con un error. Mejor un error claro que un dato equivocado, pero hay que saberlo:",
ej("SELECT CAST('abc' AS DECIMAL(10,2)) AS numero;", "my", etiq=True),
ej_error("SELECT CAST('abc' AS DECIMAL(10,2)) AS numero;", "pg", etiq=True),
"Y una última diferencia visible: las comparaciones lógicas. En PostgreSQL devuelven un verdadero booleano (se muestra t o f); en MySQL devuelven 1 o 0:",
ej("SELECT 5 > 3 AS es_mayor;", "pg", etiq=True),
ej("SELECT 5 > 3 AS es_mayor;", "my", etiq=True),
)
L = Leccion(8, "Tipos de datos", "my", t)
L.mc("¿Qué tipo es el adecuado para guardar el precio de un producto en dinero?", "NUMERIC(10,2) (o DECIMAL(10,2))",
     ["FLOAT", "VARCHAR(10)", "BOOLEAN"])
L.mc("¿Qué muestra esta consulta en MySQL?", "0", ["1", "NULL", "0.3"],
     codigo="SELECT 0.1e0 + 0.2e0 = 0.3e0 AS iguales;", calc=unico)
L.mc("¿Qué tipo conviene para guardar el teléfono 0987654321?", "VARCHAR(15)", ["INT", "DECIMAL(10,2)", "DATE"])
L.fill("Completa las conversiones: una fecha y un número con un decimal.",
       "SELECT CAST('2026-03-15' AS ___) AS fecha, CAST('9.5' AS ___(4,1)) AS num;", ["DATE", "DECIMAL"], ["INT", "TEXT", "FLOAT"],
       ref="SELECT CAST('2026-03-15' AS DATE) AS fecha, CAST('9.5' AS DECIMAL(4,1)) AS num", cols=True)
L.codigo("Muestra el nombre de cada producto y su precio redondeado a un número entero, en una columna llamada precio_entero.",
         ["SELECT nombre, ROUND(precio) AS precio_entero FROM productos;",
          "SELECT nombre, ROUND(precio, 0) AS precio_entero FROM productos;",
          "SELECT nombre, CAST(precio AS DECIMAL(6,0)) AS precio_entero FROM productos;",
          "SELECT nombre, CAST(precio AS DECIMAL(10,0)) AS precio_entero FROM productos;",
          "SELECT nombre, ROUND(precio) precio_entero FROM productos;"],
         cols=True, pista="ROUND(valor) redondea al entero más cercano; también sirve CAST(... AS DECIMAL(6,0)).")
L.guardar()

# ---------------------------------------------------------------- 9 (PostgreSQL)
crea_pg = """CREATE TABLE proveedores (
  id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  nombre VARCHAR(50) NOT NULL,
  correo VARCHAR(60) UNIQUE,
  pais VARCHAR(30) DEFAULT 'Colombia',
  calificacion INT CHECK (calificacion BETWEEN 1 AND 5)
);"""
crea_my = crea_pg.replace("INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY", "INT AUTO_INCREMENT PRIMARY KEY")
ins = "INSERT INTO proveedores (nombre, correo, calificacion) VALUES ('Distri SA', 'ventas@distri.com', 4);\nINSERT INTO proveedores (nombre) VALUES ('Mayorista Sur');"
t = P(
"CREATE TABLE crea una tabla nueva: le pones nombre y, entre paréntesis, describes cada columna con su nombre, su tipo y sus restricciones. Las restricciones son reglas que el motor hace cumplir siempre, aunque el programa que escribe los datos se equivoque. Esta es la tabla de proveedores de la tienda:",
codigo(crea_pg),
"PRIMARY KEY: clave primaria, valor único y obligatorio que identifica la fila.\nNOT NULL: la columna no puede quedar vacía.\nUNIQUE: no se puede repetir (pero admite NULL).\nDEFAULT: valor que se usa si no se indica ninguno.\nCHECK: una condición que cada fila debe cumplir (aquí, la calificación va de 1 a 5).",
"El `id` se numera solo: `GENERATED ALWAYS AS IDENTITY` en PostgreSQL. En MySQL se escribe `AUTO_INCREMENT` (la tabla es idéntica salvo esa columna):",
ok(crea_my, "my", etiq=True),
"Veamos qué pasa al insertar solo algunas columnas: el id se genera y el país toma su valor por defecto.",
ej_sonda(crea_pg + "\n" + ins, "SELECT * FROM proveedores;", "pg"),
"Cuando se rompe una regla, el motor rechaza la fila con un error y no guarda nada de esa sentencia. Esto es una red de seguridad, no un problema:",
ej_error(crea_pg + "\nINSERT INTO proveedores (nombre) VALUES (NULL);", "pg", ver="INSERT INTO proveedores (nombre) VALUES (NULL);"),
ej_error(crea_pg + "\nINSERT INTO proveedores (nombre, calificacion) VALUES ('Gran Surtido', 9);", "pg", ver="INSERT INTO proveedores (nombre, calificacion) VALUES ('Gran Surtido', 9);"),
"Una tabla ya creada se cambia con ALTER TABLE: agregar una columna, borrarla, renombrarla o cambiar su tipo. Agregar y borrar se escribe igual en los dos motores; renombrar y cambiar tipo tienen diferencias:",
ok("ALTER TABLE proveedores ADD COLUMN telefono VARCHAR(20);\nALTER TABLE proveedores DROP COLUMN telefono;\nALTER TABLE proveedores RENAME COLUMN pais TO nacionalidad;", "pg", previo=crea_pg, etiq=True),
ok("ALTER TABLE proveedores ALTER COLUMN pais TYPE VARCHAR(40);", "pg", previo=crea_pg),
ok("ALTER TABLE proveedores MODIFY COLUMN pais VARCHAR(40);", "my", previo=crea_my, etiq=True),
"Cambiar el tipo es `ALTER COLUMN ... TYPE` en PostgreSQL y `MODIFY COLUMN` en MySQL. Y para borrar una tabla entera está DROP TABLE (para siempre, con todos sus datos); con IF EXISTS no da error si ya no existe: `DROP TABLE IF EXISTS proveedores;`. Existe también TRUNCATE TABLE, que vacía una tabla pero conserva su estructura.",
)
L = Leccion(9, "CREATE TABLE, restricciones y ALTER", "pg", t)
L.mc("¿Qué restricción impide que una columna se quede sin valor?", "NOT NULL", ["UNIQUE", "DEFAULT", "CHECK"])
L.mc_error("¿Qué ocurre al ejecutar este código en PostgreSQL?", "Da error: el 15 no cumple la restricción CHECK",
           ["Inserta la fila con la nota 15", "Inserta la fila con la nota NULL", "Inserta la fila y corrige la nota a 10"],
           codigo="CREATE TABLE notas (\n  id INT PRIMARY KEY,\n  valor INT CHECK (valor BETWEEN 0 AND 10)\n);\nINSERT INTO notas VALUES (1, 15);")
L.fill("Crea una tabla de etiquetas con clave primaria y un texto obligatorio.",
       "CREATE TABLE etiquetas (id INT ___ KEY, texto VARCHAR(20) ___ NULL);", ["PRIMARY", "NOT"], ["FOREIGN", "UNIQUE", "DEFAULT"],
       ref="CREATE TABLE etiquetas (id INT PRIMARY KEY, texto VARCHAR(20) NOT NULL)")
L.orden("Ordena: crear la tabla, insertar una fila, consultarla y por último borrar la tabla.",
        ["CREATE TABLE etiquetas (id INT PRIMARY KEY, texto VARCHAR(20));",
         "INSERT INTO etiquetas VALUES (1, 'oferta');",
         "SELECT * FROM etiquetas;",
         "DROP TABLE etiquetas;"])
L.codigo("Crea la tabla proveedores con: id entero y clave primaria, nombre de hasta 50 caracteres que no admita NULL, y pais de hasta 30 caracteres con valor por defecto 'Colombia'.",
         ["CREATE TABLE proveedores (id INT PRIMARY KEY, nombre VARCHAR(50) NOT NULL, pais VARCHAR(30) DEFAULT 'Colombia');",
          "CREATE TABLE proveedores (id INTEGER PRIMARY KEY, nombre VARCHAR(50) NOT NULL, pais VARCHAR(30) DEFAULT 'Colombia');",
          "CREATE TABLE proveedores (id INT NOT NULL PRIMARY KEY, nombre VARCHAR(50) NOT NULL, pais VARCHAR(30) DEFAULT 'Colombia');"],
         sonda="INSERT INTO proveedores (id, nombre) VALUES (1, 'Distri SA');\nSELECT * FROM proveedores",
         salida="Después de ejecutarla, si insertas (id, nombre) = (1, 'Distri SA') y haces SELECT * FROM proveedores, debe mostrar:",
         pista="El valor por defecto se escribe DEFAULT 'Colombia' justo después del tipo.")
L.guardar()

# ---------------------------------------------------------------- 10 (MySQL)
fk1 = "ALTER TABLE pedidos\n  ADD CONSTRAINT fk_pedidos_cliente\n  FOREIGN KEY (cliente_id) REFERENCES clientes(id);"
t = P(
"En la lección 2 viste que pedidos guarda cliente_id en lugar del nombre del cliente. Pero hasta ahora nada impide escribir un pedido para un cliente que no existe. Una clave foránea (FOREIGN KEY) cierra ese hueco: es una columna que obliga a que su valor exista en la clave primaria de otra tabla. Es la regla «no puedes inventar clientes».",
"A esto se le llama una relación uno a muchos (1:N): un cliente puede tener muchos pedidos, pero cada pedido pertenece a un solo cliente. La tabla del lado «muchos» (pedidos) lleva la clave foránea. La añadimos con ALTER TABLE; la sintaxis es la misma en MySQL y en PostgreSQL:",
ok(fk1, "my"),
"CONSTRAINT fk_pedidos_cliente es un nombre que tú eliges para la regla; si el motor la rechaza, lo usará en el mensaje de error. Ahora intentemos meter un pedido del cliente 99, que no existe:",
ej_error(fk1 + "\nINSERT INTO pedidos VALUES (8, 99, '2026-05-01', 'pendiente');", "my", etiq=True, ver="INSERT INTO pedidos VALUES (8, 99, '2026-05-01', 'pendiente');"),
ej_error(fk1 + "\nINSERT INTO pedidos VALUES (8, 99, '2026-05-01', 'pendiente');", "pg", etiq=True, ver="INSERT INTO pedidos VALUES (8, 99, '2026-05-01', 'pendiente');"),
"La regla también protege en sentido contrario: no puedes borrar un cliente que aún tiene pedidos, porque dejarías pedidos huérfanos.",
ej_error(fk1 + "\nDELETE FROM clientes WHERE id = 1;", "my", ver="DELETE FROM clientes WHERE id = 1;"),
"De ahí salen dos reglas de orden: al insertar se crea primero el lado «uno» (el cliente) y después el «muchos» (el pedido); al borrar se hace al revés.",
"Si prefieres que el motor se encargue, puedes elegir qué pasa con los hijos al borrar al padre:\nON DELETE RESTRICT (el valor por defecto): rechaza el borrado.\nON DELETE CASCADE: borra también las filas hijas.\nON DELETE SET NULL: deja la columna hija en NULL (debe admitirlo).",
"Veamos CASCADE: al borrar el pedido 1, se borran solas sus líneas de detalle_pedido.",
ej_sonda("ALTER TABLE detalle_pedido\n  ADD FOREIGN KEY (pedido_id) REFERENCES pedidos(id) ON DELETE CASCADE;\nDELETE FROM pedidos WHERE id = 1;",
         "SELECT COUNT(*) AS lineas_del_pedido_1 FROM detalle_pedido WHERE pedido_id = 1;", "my", titulo="Antes había 2 líneas del pedido 1; ahora:"),
"CASCADE es cómodo pero peligroso: un solo DELETE puede borrar cientos de filas. Úsalo solo cuando los hijos no tengan sentido sin el padre, como las líneas de un pedido.",
"Dos detalles técnicos para evitar dolores de cabeza: la columna y la clave a la que apunta deben ser del mismo tipo (INT con INT, no INT con BIGINT), y en MySQL la forma corta `columna INT REFERENCES otra(id)` dentro de CREATE TABLE se acepta pero se ignora en silencio, así que usa siempre la forma `FOREIGN KEY (...) REFERENCES ...`. Desde ahora asumiremos que las tablas de la tienda tienen sus claves foráneas.",
)
L = Leccion(10, "Claves foráneas y relaciones 1:N", "my", t)
L.mc("¿Para qué sirve una clave foránea?", "Para exigir que un valor exista en la clave primaria de otra tabla",
     ["Para hacer que una columna se numere sola", "Para que una consulta se ejecute más rápido", "Para impedir que una columna tenga NULL"])
L.mc_error("Con la clave foránea ya creada, ¿qué pasa al ejecutar este INSERT en MySQL?",
           "Da error: el cliente 99 no existe",
           ["Inserta el pedido sin problema", "Inserta el pedido y crea el cliente 99", "Inserta el pedido con cliente_id en NULL"],
           codigo=fk1 + "\nINSERT INTO pedidos VALUES (8, 99, '2026-05-01', 'pendiente');")
L.fill("Agrega a detalle_pedido una clave foránea de producto_id hacia productos.",
       "ALTER TABLE detalle_pedido ADD ___ KEY (producto_id) ___ productos(id);", ["FOREIGN", "REFERENCES"], ["PRIMARY", "UNIQUE", "LINKS"],
       ref="ALTER TABLE detalle_pedido ADD FOREIGN KEY (producto_id) REFERENCES productos(id)")
L.orden("Con las claves foráneas ya creadas, ordena las sentencias para borrar al cliente 1 sin que el motor las rechace.",
        ["DELETE FROM detalle_pedido WHERE pedido_id IN (1, 2);", "DELETE FROM pedidos WHERE cliente_id = 1;", "DELETE FROM clientes WHERE id = 1;"],
        previo="ALTER TABLE pedidos ADD FOREIGN KEY (cliente_id) REFERENCES clientes(id);\nALTER TABLE detalle_pedido ADD FOREIGN KEY (pedido_id) REFERENCES pedidos(id)",
        sonda="SELECT (SELECT COUNT(*) FROM clientes WHERE id = 1) AS c, (SELECT COUNT(*) FROM pedidos WHERE cliente_id = 1) AS p, (SELECT COUNT(*) FROM detalle_pedido WHERE pedido_id IN (1, 2)) AS d")
L.codigo("Crea la tabla resenas con: id entero y clave primaria, producto_id entero que no admita NULL, comentario de hasta 100 caracteres, y una clave foránea de producto_id hacia productos(id). Usa la forma FOREIGN KEY (...) REFERENCES ....",
         ["CREATE TABLE resenas (id INT PRIMARY KEY, producto_id INT NOT NULL, comentario VARCHAR(100), FOREIGN KEY (producto_id) REFERENCES productos(id));",
          "CREATE TABLE resenas (id INT PRIMARY KEY, producto_id INT NOT NULL, comentario VARCHAR(100), CONSTRAINT fk_resenas_producto FOREIGN KEY (producto_id) REFERENCES productos(id));",
          "CREATE TABLE resenas (id INT PRIMARY KEY, comentario VARCHAR(100), producto_id INT NOT NULL, FOREIGN KEY (producto_id) REFERENCES productos(id));"],
         sonda="SELECT COUNT(*) AS claves_foraneas FROM information_schema.table_constraints WHERE table_name = 'resenas' AND constraint_type = 'FOREIGN KEY'",
         salida="Después de ejecutarla, contar las claves foráneas de resenas debe dar:",
         pista="Las columnas van primero y la restricción FOREIGN KEY al final, dentro del mismo paréntesis.")
L.guardar()
