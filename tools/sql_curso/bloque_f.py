"""Lecciones 25 a 28 del curso de SQL: lo propio de PostgreSQL y de MySQL, y los dos mini-proyectos."""
from comun import *

# ---------------------------------------------------------------- 25 (PostgreSQL)
UPS_PG = "INSERT INTO productos (id, nombre, categoria, precio, stock)\nVALUES (1, 'Teclado', 'Tecnología', 30.00, 10)\nON CONFLICT (id) DO UPDATE\n  SET precio = EXCLUDED.precio, stock = EXCLUDED.stock;"
UPS_MY = "INSERT INTO productos (id, nombre, categoria, precio, stock)\nVALUES (1, 'Teclado', 'Tecnología', 30.00, 10) AS nuevo\nON DUPLICATE KEY UPDATE\n  precio = nuevo.precio, stock = nuevo.stock;"
FICHAS = "CREATE TABLE fichas (id INT PRIMARY KEY, datos JSONB);\nINSERT INTO fichas VALUES\n (1, '{\"marca\": \"Acme\", \"specs\": {\"peso\": 450}, \"colores\": [\"negro\", \"gris\"]}'),\n (2, '{\"marca\": \"Zeta\", \"specs\": {\"peso\": 900}, \"colores\": [\"rojo\"]}');"
FICHAS_MY = FICHAS.replace("JSONB", "JSON")
t = P(
"Ya conoces el 90 % del SQL que es común a los dos motores. En esta lección y la siguiente verás lo que cada uno hace a su manera, para que puedas aprovechar sus ventajas y, sobre todo, para que sepas qué no se puede copiar de uno al otro. Empezamos con PostgreSQL.",
"Conversión con `::`. Además de CAST, PostgreSQL permite convertir con dos puntos dobles. Es una abreviatura muy usada:",
ej("SELECT '42'::int + 1 AS suma, '2026-03-15'::date AS fecha;", "pg"),
"UPSERT con ON CONFLICT. Insertar una fila y, si ya existe una con esa clave, actualizarla, en una sola sentencia. EXCLUDED es la fila que intentabas insertar. Existe también `ON CONFLICT DO NOTHING` para ignorar el duplicado:",
ej_sonda(UPS_PG, "SELECT id, nombre, precio, stock FROM productos WHERE id = 1;", "pg"),
"En MySQL lo mismo se hace con ON DUPLICATE KEY UPDATE (lo practicarás en la siguiente lección):",
ok(UPS_MY, "my", etiq=True),
"DISTINCT ON. Un atajo muy cómodo para «la primera fila de cada grupo». Aquí, el producto más caro de cada categoría (el ORDER BY define cuál es «el primero»). Es exclusivo de PostgreSQL; en MySQL se resuelve con funciones de ventana, como viste en la lección 24:",
ej("SELECT DISTINCT ON (categoria) categoria, nombre, precio\nFROM productos\nORDER BY categoria, precio DESC;", "pg"),
"STRING_AGG une los textos de un grupo en uno solo (MySQL tiene GROUP_CONCAT para esto):",
ej("SELECT categoria, STRING_AGG(nombre, ', ' ORDER BY nombre) AS productos\nFROM productos\nGROUP BY categoria\nORDER BY categoria;", "pg"),
"GENERATE_SERIES genera una serie de números o fechas como si fuera una tabla. Es ideal para rellenar huecos: aquí queremos todos los días entre el 3 y el 7 de marzo, aunque ese día no haya habido pedidos (un LEFT JOIN con la serie):",
ej("SELECT d::date AS dia, COUNT(p.id) AS pedidos\nFROM generate_series('2026-03-03'::date, '2026-03-07'::date, '1 day'::interval) AS d\nLEFT JOIN pedidos p ON p.fecha = d::date\nGROUP BY d\nORDER BY d;", "pg"),
"JSONB guarda documentos JSON en una columna, con la posibilidad de consultarlos e indexarlos. `->` obtiene una parte como JSON, `->>` la obtiene como texto, y `@>` pregunta si el documento contiene cierto fragmento:",
codigo(FICHAS),
ej_sonda(FICHAS, "SELECT id, datos ->> 'marca' AS marca, datos -> 'specs' ->> 'peso' AS peso\nFROM fichas\nWHERE datos @> '{\"colores\": [\"negro\"]}';", "pg", titulo="Las fichas con color negro:"),
"MySQL también tiene un tipo JSON, pero se consulta distinto: no existe `@>` ni `->` encadenado igual; se usan rutas con `$`, como `datos->>'$.marca'` o `JSON_EXTRACT`:",
ok(FICHAS_MY + "\nSELECT id, datos->>'$.marca' AS marca, datos->>'$.specs.peso' AS peso FROM fichas;", "my", etiq=True),
"Todo lo demás que ya viste (RETURNING, ILIKE, IDENTITY, transacciones en el DDL, vistas materializadas) completa el kit de PostgreSQL. Cuando uses un proyecto con PostgreSQL (por ejemplo, Supabase), estas funciones te ahorrarán mucho código.",
)
L = Leccion(25, "Lo propio de PostgreSQL", "pg", t)
L.mc("¿Qué devuelve esta consulta?", "43", ["4243", "42", "Da un error"], codigo="SELECT '42'::int + 1;", calc=unico)
L.mc("¿Qué devuelve esta consulta?", "Escritorio, Silla", ["Silla, Escritorio", "Escritorio", "Escritorio Silla"],
     codigo="SELECT STRING_AGG(nombre, ', ' ORDER BY nombre)\nFROM productos\nWHERE categoria = 'Muebles';", calc=unico)
L.fill("Inserta el producto 8 y, si ya existe, actualiza su precio y su stock.",
       "INSERT INTO productos VALUES (8, 'Audífonos', 'Tecnología', 40.00, 30)\nON ___ (id) DO ___ SET precio = 40.00, stock = 30;", ["CONFLICT", "UPDATE"], ["DUPLICATE", "KEY", "NOTHING"],
       ref="INSERT INTO productos VALUES (8, 'Audífonos', 'Tecnología', 40.00, 30) ON CONFLICT (id) DO UPDATE SET precio = 40.00, stock = 30",
       sonda="SELECT id, precio, stock FROM productos WHERE id = 8", ambos=False)
L.orden("Ordena la consulta que muestra el producto más caro de cada categoría con DISTINCT ON.",
        ["SELECT DISTINCT ON (categoria)", "categoria, nombre, precio", "FROM productos", "ORDER BY categoria, precio DESC;"])
L.codigo("Sube un 10 % el precio de los productos de la categoría Papelería (precio * 1.1) y haz que la misma sentencia devuelva id, nombre y el precio nuevo con RETURNING.",
         ["UPDATE productos SET precio = precio * 1.1 WHERE categoria = 'Papelería' RETURNING id, nombre, precio;",
          "UPDATE productos SET precio = precio * 1.10 WHERE categoria = 'Papelería' RETURNING id, nombre, precio;"],
         cols=True, ambos=False, pista="RETURNING va al final de la sentencia, con las columnas que quieres ver.")
L.guardar()

# ---------------------------------------------------------------- 26 (MySQL)
VIS = "CREATE TABLE visitas (\n  id INT AUTO_INCREMENT PRIMARY KEY,\n  pagina VARCHAR(30) NOT NULL\n);\nINSERT INTO visitas (pagina) VALUES ('inicio');\nINSERT INTO visitas (pagina) VALUES ('contacto');"
t = P(
"Ahora el turno de MySQL. Cada una de estas funciones tiene su equivalente en PostgreSQL, que verás indicado.",
"AUTO_INCREMENT y LAST_INSERT_ID(). Una columna AUTO_INCREMENT se numera sola (en PostgreSQL es GENERATED ... AS IDENTITY, o SERIAL). Justo después de insertar, LAST_INSERT_ID() te dice qué número se asignó a esa conexión, muy útil para guardar después filas relacionadas (en PostgreSQL esto se hace con RETURNING id):",
ej_sonda(VIS, "SELECT id, pagina, LAST_INSERT_ID() AS ultimo_id FROM visitas ORDER BY id;", "my", titulo="Se numeran solos; el último id asignado fue el 2:"),
"INSERT IGNORE. Si una fila viola una clave única, en vez de dar error se omite en silencio (queda solo un aviso). Equivale a `ON CONFLICT DO NOTHING` de PostgreSQL. Cuidado: «ignorar» también oculta otros errores que quizá sí querías ver.",
ej_sonda("INSERT IGNORE INTO productos VALUES (1, 'Otro', 'Otra', 1.00, 1)", "SELECT id, nombre FROM productos WHERE id = 1;", "my", titulo="No dio error y la fila original quedó intacta:"),
"ON DUPLICATE KEY UPDATE. El UPSERT de MySQL: si la clave ya existe, actualiza.",
ej_sonda("INSERT INTO productos VALUES (1, 'Teclado', 'Tecnología', 30.00, 10) AS nuevo\nON DUPLICATE KEY UPDATE precio = nuevo.precio, stock = nuevo.stock", "SELECT id, nombre, precio, stock FROM productos WHERE id = 1;", "my"),
"MySQL tiene también REPLACE INTO: borra la fila vieja y la inserta de nuevo. Suena parecido, pero es peligroso: si hay claves foráneas puede fallar o borrar en cascada, y las columnas que no escribas vuelven a su valor por defecto, no conservan el que tenían. Casi siempre es mejor ON DUPLICATE KEY UPDATE.",
"GROUP_CONCAT junta los valores de un grupo en un solo texto (equivale a STRING_AGG de PostgreSQL). Admite ORDER BY y SEPARATOR dentro de los paréntesis. Ojo: por defecto corta el resultado en 1024 caracteres:",
ej("SELECT ciudad, GROUP_CONCAT(nombre ORDER BY nombre SEPARATOR ', ') AS clientes\nFROM clientes\nGROUP BY ciudad\nORDER BY ciudad;", "my"),
"UPDATE y DELETE con ORDER BY y LIMIT. MySQL permite limitar cuántas filas se afectan, por ejemplo «borra el pedido más antiguo». PostgreSQL no lo permite directamente (se hace con una subconsulta):",
ej_sonda("DELETE FROM pedidos ORDER BY fecha LIMIT 1", "SELECT id, fecha FROM pedidos ORDER BY fecha LIMIT 3;", "my", titulo="Se borró el pedido 1 (el más antiguo); ahora los más antiguos son:"),
"Otros detalles útiles del día a día:\nIFNULL(a, b) y IF(condición, si, no) son atajos propios de MySQL; COALESCE y CASE funcionan en los dos y son más portables.\nLos nombres con espacios o palabras reservadas se escriben entre acentos graves: `` `orden` ``. En PostgreSQL se usan comillas dobles.\nENUM('pendiente', 'enviado') es un tipo que solo acepta esos valores; en PostgreSQL se logra con CHECK o con un tipo ENUM propio.\nSHOW TABLES, DESCRIBE, SHOW CREATE TABLE y SHOW INDEX FROM tabla consultan la estructura (en PostgreSQL: `\\dt`, `\\d` y las vistas de information_schema).",
ok("CREATE TABLE pedidos_web (id INT PRIMARY KEY, estado ENUM('pendiente', 'enviado', 'entregado') NOT NULL DEFAULT 'pendiente');\nINSERT INTO pedidos_web (id) VALUES (1);\nSHOW CREATE TABLE pedidos_web;", "my"),
"Una última costumbre importante: MySQL cambió varias cosas de una versión a otra (por ejemplo, CTE, funciones de ventana e INTERSECT solo existen desde la 8.0). Antes de usar algo nuevo, comprueba tu versión con `SELECT VERSION();`.",
)
L = Leccion(26, "Lo propio de MySQL", "my", t)
L.mc("¿Qué devuelve esta consulta?", "Escritorio, Silla", ["Silla, Escritorio", "Escritorio", "Escritorio,Silla"],
     codigo="SELECT GROUP_CONCAT(nombre ORDER BY nombre SEPARATOR ', ')\nFROM productos\nWHERE categoria = 'Muebles';", calc=unico)
L.mc("¿Qué muestra la última consulta? (El producto 1 ya existe.)", "Teclado", ["Otro", "NULL", "Da un error"],
     codigo="INSERT IGNORE INTO productos VALUES (1, 'Otro', 'X', 1.00, 1);\nSELECT nombre FROM productos WHERE id = 1;", calc=unico)
L.fill("Inserta el producto 8 y, si ya existe, actualiza su precio y su stock.",
       "INSERT INTO productos VALUES (8, 'Audífonos', 'Tecnología', 40.00, 30)\nON ___ KEY ___ precio = 40.00, stock = 30;", ["DUPLICATE", "UPDATE"], ["CONFLICT", "IGNORE", "NOTHING"],
       ref="INSERT INTO productos VALUES (8, 'Audífonos', 'Tecnología', 40.00, 30) ON DUPLICATE KEY UPDATE precio = 40.00, stock = 30",
       sonda="SELECT id, precio, stock FROM productos WHERE id = 8", ambos=False)
L.orden("Ordena para crear la tabla de visitas y registrar primero «inicio» y después «contacto».",
        ["CREATE TABLE visitas (id INT AUTO_INCREMENT PRIMARY KEY, pagina VARCHAR(30));", "INSERT INTO visitas (pagina) VALUES ('inicio');", "INSERT INTO visitas (pagina) VALUES ('contacto');"],
        sonda="SELECT id, pagina FROM visitas ORDER BY id")
L.codigo("Muestra cada ciudad con los nombres de sus clientes en una sola celda, separados por coma y espacio y en orden alfabético. Columnas: ciudad y clientes. Ordena por ciudad.",
         ["SELECT ciudad, GROUP_CONCAT(nombre ORDER BY nombre SEPARATOR ', ') AS clientes FROM clientes GROUP BY ciudad ORDER BY ciudad;",
          "SELECT ciudad, GROUP_CONCAT(nombre ORDER BY nombre ASC SEPARATOR ', ') AS clientes FROM clientes GROUP BY ciudad ORDER BY ciudad;"],
         cols=True, ambos=False, pista="GROUP_CONCAT(columna ORDER BY ... SEPARATOR ', ') junto a un GROUP BY.")
L.guardar()

# ---------------------------------------------------------------- 27 (PostgreSQL) — proyecto 1
PROY = """CREATE TABLE proveedores (
  id INT PRIMARY KEY,
  nombre VARCHAR(50) NOT NULL,
  pais VARCHAR(30) NOT NULL DEFAULT 'Colombia'
);
CREATE TABLE movimientos (
  id INT PRIMARY KEY,
  producto_id INT NOT NULL,
  tipo VARCHAR(10) NOT NULL CHECK (tipo IN ('entrada', 'salida')),
  cantidad INT NOT NULL CHECK (cantidad > 0),
  fecha DATE NOT NULL,
  proveedor_id INT,
  FOREIGN KEY (producto_id) REFERENCES productos(id),
  FOREIGN KEY (proveedor_id) REFERENCES proveedores(id)
);
INSERT INTO proveedores VALUES (1, 'Distri SA', 'Colombia'), (2, 'TecnoImport', 'México'), (3, 'PapelCo', 'Colombia');
INSERT INTO movimientos VALUES
 (1, 1, 'entrada', 50, '2026-01-05', 2),
 (2, 2, 'entrada', 100, '2026-01-05', 2),
 (3, 3, 'entrada', 20, '2026-01-12', 2),
 (4, 4, 'entrada', 300, '2026-01-15', 3),
 (5, 5, 'entrada', 600, '2026-01-15', 3),
 (6, 6, 'entrada', 10, '2026-02-01', 1),
 (7, 7, 'entrada', 10, '2026-02-01', 1),
 (8, 1, 'salida', 10, '2026-02-10', NULL),
 (9, 2, 'salida', 15, '2026-02-11', NULL),
 (10, 3, 'salida', 8, '2026-03-02', NULL),
 (11, 6, 'salida', 10, '2026-03-03', NULL),
 (12, 4, 'salida', 100, '2026-03-10', NULL);"""
CREA_PROY = PROY.split("INSERT INTO proveedores")[0].strip()
CALC = "SELECT producto_id,\n       SUM(CASE WHEN tipo = 'entrada' THEN cantidad ELSE -cantidad END) AS calculado\nFROM movimientos\nGROUP BY producto_id\nORDER BY producto_id;"
DISC = "WITH calc AS (\n  SELECT producto_id,\n         SUM(CASE WHEN tipo = 'entrada' THEN cantidad ELSE -cantidad END) AS calculado\n  FROM movimientos\n  GROUP BY producto_id\n)\nSELECT p.nombre, p.stock AS registrado, COALESCE(c.calculado, 0) AS calculado\nFROM productos p\nLEFT JOIN calc c ON c.producto_id = p.id\nWHERE p.stock <> COALESCE(c.calculado, 0)\nORDER BY p.nombre;"
t = P(
"Llegó la hora de usar todo junto. En los dos mini-proyectos no hay conceptos nuevos: hay un problema real que se resuelve con lo que ya sabes, y la dificultad está en saber por dónde empezar. Este es un método de trabajo que sirve para cualquier proyecto:\nPrimero, entender el negocio: qué información hay que guardar y qué preguntas debe responder la base.\nSegundo, diseñar las tablas (normalizadas) y sus relaciones.\nTercero, cargar datos de prueba pequeños, donde puedas calcular a mano el resultado.\nCuarto, construir cada consulta por partes, comprobando cada parte.\nQuinto, comparar con lo que calculaste a mano.",
"El problema: la tienda necesita llevar el inventario. Hasta ahora, productos.stock guarda un número que alguien actualiza a mano, sin historial: ¿cómo saber de dónde salió? La solución es registrar cada movimiento (entradas de proveedores y salidas) en una tabla propia, y que el stock salga de la suma de los movimientos. Diseño: una tabla proveedores y una tabla movimientos, relacionadas con productos por claves foráneas. Una entrada lleva proveedor; una salida no (por eso proveedor_id admite NULL). CHECK impide tipos inventados y cantidades cero o negativas:",
codigo(CREA_PROY),
"Esas tablas ya existen en la base y tienen estos datos de movimientos (12 filas: siete entradas y cinco salidas). Primera pregunta: ¿cuánto stock debería haber de cada producto según los movimientos? Entradas suman, salidas restan; un CASE logra el signo y un GROUP BY lo hace por producto:",
ej_oculto(PROY, CALC, "pg"),
"Compara con la columna stock de la tabla productos: el Teclado tiene 40 (coincide), pero el Lápiz tiene 500 en la tabla y 600 en los movimientos. Alguien actualizó mal el stock. Encontrar esas diferencias es justo el tipo de problema que el SQL resuelve bien. Se construye por partes: ya tenemos el cálculo por producto (paso 1); falta unirlo con productos, incluyendo los productos sin movimientos (LEFT JOIN, y COALESCE para convertir su NULL en 0) (paso 2), y quedarse solo con las diferencias (paso 3). Todo junto, con una CTE:",
ej_oculto(PROY, DISC, "pg"),
"Mira el resultado: el Lápiz y el Escritorio no coinciden, y los Audífonos no tienen ningún movimiento registrado pero figuran con 25 unidades. Eso es lo que una persona tardaría horas en encontrar a mano.",
"Y para registrar un movimiento nuevo sin dejar la base a medias, se usa lo que sabes de transacciones: insertar el movimiento y actualizar el stock deben ocurrir juntos, o ninguno. Sus pasos están en los ejercicios.",
)
L = Leccion(27, "Mini-proyecto: inventario con proveedores", "pg", t)
L.mc("Con las tablas del proyecto, ¿cuántas unidades han entrado en total?", "1090", ["965", "125", "12"],
     codigo="SELECT SUM(cantidad)\nFROM movimientos\nWHERE tipo = 'entrada';", calc=unico, previo=PROY)
L.fill("Calcula el stock según los movimientos de cada producto (las entradas suman y las salidas restan).",
       "SELECT producto_id,\n       SUM(CASE WHEN tipo = ___ THEN cantidad ELSE -cantidad END) AS calculado\nFROM movimientos\nGROUP BY ___\nORDER BY producto_id;", ["'entrada'", "producto_id"], ["'salida'", "tipo", "cantidad"],
       ref=CALC, previo=PROY, cols=True)
L.orden("Registra un proveedor nuevo, una entrada de 20 Audífonos (producto 8), súmala al stock y consulta el stock resultante.",
        ["INSERT INTO proveedores VALUES (4, 'ElectroChile', 'Chile');",
         "INSERT INTO movimientos VALUES (13, 8, 'entrada', 20, '2026-03-15', 4);",
         "UPDATE productos SET stock = stock + (SELECT cantidad FROM movimientos WHERE id = 13) WHERE id = 8;",
         "SELECT stock FROM productos WHERE id = 8;"], previo=PROY)
L.codigo("Muestra los proveedores que han entregado más de 100 unidades (solo cuentan las entradas): columnas nombre y unidades, de mayor a menor. Usa los alias pv y m.",
         ["SELECT pv.nombre, SUM(m.cantidad) AS unidades FROM proveedores pv JOIN movimientos m ON m.proveedor_id = pv.id WHERE m.tipo = 'entrada' GROUP BY pv.id, pv.nombre HAVING SUM(m.cantidad) > 100 ORDER BY unidades DESC;",
          "SELECT pv.nombre, SUM(m.cantidad) AS unidades FROM proveedores pv JOIN movimientos m ON m.proveedor_id = pv.id WHERE m.tipo = 'entrada' GROUP BY pv.id, pv.nombre HAVING SUM(m.cantidad) > 100 ORDER BY SUM(m.cantidad) DESC;",
          "SELECT pv.nombre, SUM(m.cantidad) AS unidades FROM proveedores pv JOIN movimientos m ON pv.id = m.proveedor_id WHERE m.tipo = 'entrada' GROUP BY pv.id, pv.nombre HAVING SUM(m.cantidad) > 100 ORDER BY unidades DESC;"],
         previo=PROY, cols=True, pista="JOIN entre proveedores y movimientos, WHERE para las entradas, GROUP BY, HAVING y ORDER BY.")
L.codigo("Muestra los productos cuyo stock registrado no coincide con el calculado por movimientos (los productos sin movimientos cuentan como 0). Columnas: nombre, registrado y calculado. Ordena por nombre. Usa una CTE llamada calc y los alias p y c.",
         [DISC.replace("\n", " "),
          "SELECT p.nombre, p.stock AS registrado, COALESCE(c.calculado, 0) AS calculado FROM productos p LEFT JOIN (SELECT producto_id, SUM(CASE WHEN tipo = 'entrada' THEN cantidad ELSE -cantidad END) AS calculado FROM movimientos GROUP BY producto_id) c ON c.producto_id = p.id WHERE p.stock <> COALESCE(c.calculado, 0) ORDER BY p.nombre;",
          DISC.replace("\n", " ").replace("<>", "!=")],
         previo=PROY, cols=True, pista="Paso 1: suma con CASE por producto. Paso 2: LEFT JOIN con productos. Paso 3: WHERE con la diferencia.")
L.guardar()
