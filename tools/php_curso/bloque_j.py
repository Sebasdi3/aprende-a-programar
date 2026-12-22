"""Bloque J (1.ª parte) — Base de datos con PDO y SQLite (lecciones 52 a 54)."""
from comun import *

# ---------------------------------------------------------------- 52
ej(r'''
<?php
$pdo = new PDO("sqlite::memory:", options: [
    PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
    PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
]);
$pdo->exec("CREATE TABLE productos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    categoria TEXT NOT NULL,
    precio REAL NOT NULL,
    stock INTEGER NOT NULL DEFAULT 0
)");
$filas = $pdo->exec("INSERT INTO productos (nombre, categoria, precio, stock) VALUES
    ('Teclado', 'Periféricos', 25.5, 40),
    ('Ratón', 'Periféricos', 12, 100),
    ('Monitor', 'Pantallas', 150, 15),
    ('Cable HDMI', 'Accesorios', 5.25, 200)");
echo "Insertadas: $filas, último id: ", $pdo->lastInsertId(), "\n";
foreach ($pdo->query("SELECT id, nombre, precio FROM productos ORDER BY precio DESC") as $fila) {
    echo $fila["id"], " ", $fila["nombre"], " ", $fila["precio"], "\n";
}
''', "Insertadas: 4, último id: 4\n3 Monitor 150\n1 Teclado 25.5\n2 Ratón 12\n4 Cable HDMI 5.25", etiqueta=False)
BD = r'''
$pdo = new PDO("sqlite::memory:", options: [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION, PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC]);
$pdo->exec("CREATE TABLE productos (id INTEGER PRIMARY KEY AUTOINCREMENT, nombre TEXT NOT NULL, categoria TEXT NOT NULL, precio REAL NOT NULL, stock INTEGER NOT NULL DEFAULT 0)");
$pdo->exec("INSERT INTO productos (nombre, categoria, precio, stock) VALUES ('Teclado', 'Periféricos', 25.5, 40), ('Ratón', 'Periféricos', 12, 100), ('Monitor', 'Pantallas', 150, 15), ('Cable HDMI', 'Accesorios', 5.25, 200)");
'''
ej(BD + r'''
$st = $pdo->query("SELECT nombre, precio FROM productos WHERE categoria = 'Periféricos' ORDER BY id");
echo json_encode($st->fetch(), JSON_UNESCAPED_UNICODE), "\n";
echo json_encode($st->fetch(PDO::FETCH_NUM), JSON_UNESCAPED_UNICODE), "\n";
var_dump($st->fetch());
echo implode(",", $pdo->query("SELECT nombre FROM productos ORDER BY id")->fetchAll(PDO::FETCH_COLUMN)), "\n";
echo $pdo->query("SELECT COUNT(*) FROM productos")->fetchColumn(), " ", $pdo->query("SELECT SUM(stock) FROM productos")->fetchColumn(), "\n";
echo json_encode($pdo->query("SELECT nombre, stock FROM productos ORDER BY id")->fetchAll(PDO::FETCH_KEY_PAIR), JSON_UNESCAPED_UNICODE), "\n";
$obj = $pdo->query("SELECT nombre FROM productos WHERE id = 3")->fetch(PDO::FETCH_OBJ);
echo $obj->nombre, " ", count($pdo->query("SELECT * FROM productos")->fetchAll()), "\n";
echo $pdo->exec("UPDATE productos SET stock = stock + 1 WHERE categoria = 'Periféricos'"), " ", $pdo->exec("DELETE FROM productos WHERE id = 99"), "\n";
''', '{"nombre":"Teclado","precio":25.5}\n["Ratón",12]\nbool(false)\nTeclado,Ratón,Monitor,Cable HDMI\n4 355\n{"Teclado":40,"Ratón":100,"Monitor":15,"Cable HDMI":200}\nMonitor 4\n2 0')
ej_error(BD + r'''
$pdo->query("SELECT * FROM clientes");''', "Fatal error: Uncaught PDOException: SQLSTATE[HY000]: General error: 1 no such table: clientes")
ej(r'''
try {
    $pdo = new PDO("sqlite::memory:");
    $pdo->exec("INSERT INTO nada VALUES (1)");
} catch (PDOException $e) {
    echo "Error de base de datos: ", $e->getMessage(), "\n";
}
echo in_array("sqlite", PDO::getAvailableDrivers()) ? "driver sqlite disponible" : "falta el driver";
''', "Error de base de datos: SQLSTATE[HY000]: General error: 1 no such table: nada\ndriver sqlite disponible")

leccion(52, "PDO: conectarse a la base de datos", r'''
Casi toda aplicación web guarda datos que deben sobrevivir: usuarios, productos, pedidos. En el curso de SQL aprendiste a pedirle cosas a una base de datos con `SELECT`, `INSERT`, `UPDATE` y `DELETE`. Ahora toca que PHP hable con ella. Se usa PDO (PHP Data Objects), una pieza que viene con PHP y ofrece **una sola forma** de trabajar con distintas bases de datos: SQLite, MySQL, PostgreSQL y otras. Cambias una línea (la conexión) y el resto del programa sigue igual.

Para practicar sin instalar nada usaremos SQLite: una base de datos completa que vive en un solo archivo (o en la memoria, mientras corre el programa). Es perfecta para aprender, para proyectos pequeños y para pruebas. Todo lo que aprendas se traslada igual a MySQL o PostgreSQL. Y trabajaremos con la misma tienda del curso de SQL: una tabla `productos` con `id`, `nombre`, `categoria`, `precio` y `stock`.

```
<?php
$pdo = new PDO("sqlite::memory:", options: [
    PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
    PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
]);
$pdo->exec("CREATE TABLE productos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    categoria TEXT NOT NULL,
    precio REAL NOT NULL,
    stock INTEGER NOT NULL DEFAULT 0
)");
$filas = $pdo->exec("INSERT INTO productos (nombre, categoria, precio, stock) VALUES
    ('Teclado', 'Periféricos', 25.5, 40),
    ('Ratón', 'Periféricos', 12, 100),
    ('Monitor', 'Pantallas', 150, 15),
    ('Cable HDMI', 'Accesorios', 5.25, 200)");
echo "Insertadas: $filas, último id: ", $pdo->lastInsertId(), "\n";
foreach ($pdo->query("SELECT id, nombre, precio FROM productos ORDER BY precio DESC") as $fila) {
    echo $fila["id"], " ", $fila["nombre"], " ", $fila["precio"], "\n";
}
```

Salida:

```
Insertadas: 4, último id: 4
3 Monitor 150
1 Teclado 25.5
2 Ratón 12
4 Cable HDMI 5.25
```

Paso a paso:
`new PDO("sqlite::memory:")` crea la conexión. El primer texto se llama DSN (nombre de origen de datos): dice qué motor y dónde. `sqlite::memory:` es una base temporal en memoria; `sqlite:/ruta/tienda.db` usaría un archivo (se crea si no existe)
Las opciones (tercer argumento) importan mucho. `PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION` hace que un error de SQL lance una excepción (en PHP 8 ya es el valor por defecto, pero se escribe para dejarlo claro). `PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC` hace que cada fila llegue como un arreglo asociativo
`$pdo->exec("...")` ejecuta una instrucción que **no devuelve filas** (`CREATE`, `INSERT`, `UPDATE`, `DELETE`) y devuelve cuántas filas afectó
`$pdo->lastInsertId()` da el `id` que la base asignó a la última fila insertada
`$pdo->query("SELECT ...")` ejecuta una consulta que devuelve filas, y se puede recorrer directamente con `foreach`; cada `$fila` es un arreglo asociativo

Con SQLite, desde PHP 8.1 los números llegan como números de PHP (`int` o `float`) y no como textos; en otros motores y versiones, conviene convertir con `(int)` o `(float)`.

Para conectarse a otros motores solo cambia el DSN y se agregan usuario y clave. Estos ejemplos no se pueden ejecutar sin un servidor de base de datos instalado, pero así se escriben:

```
$pdo = new PDO("mysql:host=localhost;dbname=tienda;charset=utf8mb4", $usuario, $clave, $opciones);
$pdo = new PDO("pgsql:host=localhost;dbname=tienda", $usuario, $clave, $opciones);
```

Hay que indicar `charset=utf8mb4` en MySQL para que las tildes, la ñ y los emojis se guarden bien. Y las credenciales (usuario y clave) **nunca** se escriben en el código ni se suben a Git: se leen de un archivo de configuración fuera de la carpeta pública, o de variables de entorno (`getenv("DB_CLAVE")`).

Formas de leer los resultados. Una consulta devuelve un objeto «resultado» (`PDOStatement`) del que se van sacando filas:

```
$st = $pdo->query("SELECT nombre, precio FROM productos WHERE categoria = 'Periféricos' ORDER BY id");
echo json_encode($st->fetch()), "\n";
echo json_encode($st->fetch(PDO::FETCH_NUM)), "\n";
var_dump($st->fetch());
```

Salida:

```
{"nombre":"Teclado","precio":25.5}
["Ratón",12]
bool(false)
```

`fetch()` entrega la siguiente fila (cada llamada avanza una) y devuelve `false` cuando no quedan. Según el «modo»: `PDO::FETCH_ASSOC` (arreglo con nombres de columna), `PDO::FETCH_NUM` (arreglo por posición), `PDO::FETCH_OBJ` (objeto: `$fila->nombre`). Las otras formas de leer:
`fetchAll()` trae todas las filas de una vez en un arreglo (cuidado con tablas enormes)
`fetchAll(PDO::FETCH_COLUMN)` trae solo la primera columna, como lista: `Teclado,Ratón,Monitor,Cable HDMI`
`fetchAll(PDO::FETCH_KEY_PAIR)` con dos columnas arma un arreglo `columna1 => columna2`: `{"Teclado":40,"Ratón":100,...}`
`fetchColumn()` trae un solo valor: ideal para `SELECT COUNT(*)` o `SUM(...)`; aquí `4` productos y `355` unidades en total

Para `UPDATE` y `DELETE`, `exec()` devuelve las filas afectadas: subir en 1 el stock de los periféricos devolvió `2`, y borrar el id 99 (que no existe) devolvió `0`. Esa cifra sirve para saber si «algo cambió».

Cuando algo sale mal. Un error de SQL, como pedir una tabla que no existe, lanza una `PDOException` (la lección 47 te enseñó qué hacer con ella):

```
$pdo->query("SELECT * FROM clientes");
```

Muestra `Fatal error: Uncaught PDOException: SQLSTATE[HY000]: General error: 1 no such table: clientes`. Con `try`/`catch` la puedes atrapar y mostrar un mensaje en vez de dejar caer el programa. **Un detalle de seguridad:** en un sitio real, el mensaje técnico de la base de datos nunca se le muestra al visitante (revela nombres de tablas y columnas); se guarda en un registro y se muestra un aviso genérico.

Una advertencia que verás en cuanto leas código de otros: nunca pegues datos del visitante dentro del texto SQL. Es el error de seguridad más grave que existe y tiene solución sencilla, que es el tema de la próxima lección.

Errores comunes:
Confundir `exec` (instrucciones sin resultado) con `query` (consultas con filas).
Esperar que `fetch()` devuelva todo: devuelve una fila por llamada; para todas, `fetchAll()` o un `foreach`.
Olvidar el modo de lectura y acabar con filas duplicadas (un arreglo por nombre y otro por posición): se fija con `ATTR_DEFAULT_FETCH_MODE`.
Dejar las credenciales dentro del código.
Mostrar `$e->getMessage()` de la base de datos al visitante.

Idea clave: PDO conecta PHP con la base de datos con un DSN y opciones; `exec` ejecuta instrucciones y cuenta filas, `query` devuelve resultados que se leen con `fetch`, `fetchAll` o `fetchColumn`, y los errores llegan como `PDOException`.
''', [
 P("¿Qué se imprime?", BD.strip("\n") + r'''
$pdo->exec("DELETE FROM productos WHERE categoria = 'Periféricos'");
echo $pdo->query("SELECT COUNT(*) FROM productos")->fetchColumn();
''', "2", "4", "0"),
 F("Conéctate a una base SQLite en memoria y muestra los nombres como lista.", r'''
$pdo = new PDO("{{sqlite}}::memory:");
$pdo->exec("CREATE TABLE t (nombre TEXT)");
$pdo->exec("INSERT INTO t VALUES ('Ana'), ('Luis')");
echo implode(",", $pdo->query("SELECT nombre FROM t")->fetchAll(PDO::{{FETCH_COLUMN}}));
''', ["mysql", "FETCH_ASSOC", "FETCH_OBJ"], "Ana,Luis"),
 O("Ordena el programa: conecta, crea la tabla, inserta un valor y muéstralo con una consulta.", [
   r'$pdo = new PDO("sqlite::memory:");', r'$pdo->exec("CREATE TABLE t (n INTEGER)");',
   r'$pdo->exec("INSERT INTO t VALUES (7)");', r'echo $pdo->query("SELECT n FROM t")->fetchColumn();'], "7"),
 X("Este programa lee las filas como arreglos asociativos pero las usa como objetos y da un error. Arréglalo usando la sintaxis de arreglo.", r'''
$pdo = new PDO("sqlite::memory:", options: [PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC]);
$pdo->exec("CREATE TABLE t (nombre TEXT)");
$pdo->exec("INSERT INTO t VALUES ('Ana')");
foreach ($pdo->query("SELECT nombre FROM t") as $fila) {
    echo $fila->nombre;
}
''', r'''
$pdo = new PDO("sqlite::memory:", options: [PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC]);
$pdo->exec("CREATE TABLE t (nombre TEXT)");
$pdo->exec("INSERT INTO t VALUES ('Ana')");
foreach ($pdo->query("SELECT nombre FROM t") as $fila) {
    echo $fila["nombre"];
}
''', [([], "Ana")], "Con FETCH_ASSOC cada fila es un arreglo."),
 W("Reto: crea en memoria la tabla productos (id, nombre, categoria, precio, stock) con los cuatro productos de la lección. Lee un número entero (stock mínimo) y muestra, uno por línea y ordenados por id, el nombre y el stock de los productos con stock mayor o igual a ese número, así: Teclado 40. Si no hay ninguno, muestra: ninguno. (Convierte el número con (int) antes de armar la consulta.)", [
   BD.strip("\n") + r'''
$minimo = (int) trim(fgets(STDIN));
$hay = false;
foreach ($pdo->query("SELECT nombre, stock FROM productos WHERE stock >= " . $minimo . " ORDER BY id") as $fila) {
    echo $fila["nombre"], " ", $fila["stock"], "\n";
    $hay = true;
}
if (!$hay) {
    echo "ninguno";
}
'''],
   [(["100"], "Ratón 100\nCable HDMI 200"), (["0"], "Teclado 40\nRatón 100\nMonitor 15\nCable HDMI 200"), (["500"], "ninguno"),
    (["40"], "Teclado 40\nRatón 100\nCable HDMI 200")],
   "Arma el WHERE con el número ya convertido; en la próxima lección verás la forma correcta de pasar datos."),
], "PDO y su DSN, SQLite en memoria y en archivo, opciones (`ATTR_ERRMODE`, `ATTR_DEFAULT_FETCH_MODE`), `exec`, `query`, `lastInsertId`, `fetch`, `fetchAll`, los modos `FETCH_ASSOC`/`NUM`/`OBJ`/`COLUMN`/`KEY_PAIR`, `fetchColumn`, `PDOException` y por qué no mostrar errores técnicos ni guardar credenciales en el código.",
   "`SELECT`, `INSERT`, `UPDATE` y `DELETE` del curso de SQL, arreglos asociativos (lección 13), excepciones (lección 47) y JSON (lección 29).")

# ---------------------------------------------------------------- 53
ej(BD + r'''
$pdo->exec("CREATE TABLE usuarios (nombre TEXT, clave TEXT)");
$pdo->exec("INSERT INTO usuarios VALUES ('ana', 'x1'), ('luis', 'x2')");
$entrada = "zzz' OR '1'='1";
$mal = $pdo->query("SELECT nombre FROM usuarios WHERE nombre = '" . $entrada . "'")->fetchAll(PDO::FETCH_COLUMN);
echo "concatenando: ", count($mal), " filas\n";
$st = $pdo->prepare("SELECT nombre FROM usuarios WHERE nombre = ?");
$st->execute([$entrada]);
echo "preparada: ", count($st->fetchAll(PDO::FETCH_COLUMN)), " filas\n";
''', "concatenando: 2 filas\npreparada: 0 filas")
ej(BD + r'''
$st = $pdo->prepare("SELECT nombre FROM productos WHERE categoria = :cat AND precio < :max ORDER BY id");
$st->execute(["cat" => "Periféricos", "max" => 20]);
echo implode(",", $st->fetchAll(PDO::FETCH_COLUMN)), "\n";
$st = $pdo->prepare("SELECT nombre FROM productos WHERE precio > ? AND stock < ? ORDER BY id");
$st->execute([10, 100]);
echo implode(",", $st->fetchAll(PDO::FETCH_COLUMN)), "\n";
$insertar = $pdo->prepare("INSERT INTO productos (nombre, categoria, precio, stock) VALUES (?, ?, ?, ?)");
$insertar->execute(["Alfombrilla", "Accesorios", 7.9, 30]);
$insertar->execute(["O'Brien (edición \"especial\")", "Accesorios", 1, 1]);
echo $pdo->lastInsertId(), " ", $insertar->rowCount(), "\n";
echo $pdo->query("SELECT nombre FROM productos WHERE id = 6")->fetchColumn(), "\n";
$buscar = $pdo->prepare("SELECT nombre FROM productos WHERE nombre LIKE ? ORDER BY id");
$buscar->execute(["%on%"]);
echo implode(",", $buscar->fetchAll(PDO::FETCH_COLUMN)), "\n";
$ids = [1, 3, 4];
$marcas = implode(",", array_fill(0, count($ids), "?"));
$st = $pdo->prepare("SELECT nombre FROM productos WHERE id IN ($marcas) ORDER BY id");
$st->execute($ids);
echo implode(",", $st->fetchAll(PDO::FETCH_COLUMN)), "\n";
$st = $pdo->prepare("SELECT nombre FROM productos ORDER BY id LIMIT :n OFFSET :o");
$st->bindValue(":n", 2, PDO::PARAM_INT);
$st->bindValue(":o", 1, PDO::PARAM_INT);
$st->execute();
echo implode(",", $st->fetchAll(PDO::FETCH_COLUMN)), "\n";
''', "Ratón\nTeclado,Monitor\n6 1\nO'Brien (edición \"especial\")\nMonitor\nTeclado,Monitor,Cable HDMI\nRatón,Monitor")

leccion(53, "Consultas preparadas", r'''
Esta es la lección más importante del bloque de base de datos, porque trata del fallo de seguridad más grave y frecuente en las aplicaciones web: la inyección SQL.

Imagina que tienes una página con un buscador de usuarios, y escribes la consulta pegando lo que escribió el visitante:

```
$consulta = "SELECT nombre FROM usuarios WHERE nombre = '" . $entrada . "'";
```

Si el visitante escribe `ana`, la consulta es `... WHERE nombre = 'ana'`, que está bien. Pero si escribe `zzz' OR '1'='1`, la consulta queda `... WHERE nombre = 'zzz' OR '1'='1'`, que es verdadera para **todas** las filas. Con un poco más de ingenio, alguien puede leer cualquier tabla, saltarse un inicio de sesión o incluso borrar datos. El visitante no escribió un nombre: escribió código SQL, y tu programa lo ejecutó.

```
$entrada = "zzz' OR '1'='1";
$mal = $pdo->query("SELECT nombre FROM usuarios WHERE nombre = '" . $entrada . "'")->fetchAll(PDO::FETCH_COLUMN);
echo "concatenando: ", count($mal), " filas\n";
$st = $pdo->prepare("SELECT nombre FROM usuarios WHERE nombre = ?");
$st->execute([$entrada]);
echo "preparada: ", count($st->fetchAll(PDO::FETCH_COLUMN)), " filas\n";
```

Con una tabla de dos usuarios, la salida es:

```
concatenando: 2 filas
preparada: 0 filas
```

Con la concatenación el truco funcionó y devolvió a **todos** los usuarios. Con la consulta preparada, el mismo texto se trató como un nombre (que no existe) y devolvió 0 filas. Esa es la solución, y es muy simple: **nunca pegues datos de fuera dentro del texto SQL; usa consultas preparadas.**

Cómo funcionan. Se hace en dos pasos:
`prepare("...")` envía la consulta a la base de datos **con huecos** (llamados marcadores) donde irán los datos. La base la analiza y la deja lista, sin ningún dato
`execute([...])` envía los datos por separado. Se entregan como valores, nunca como código: no hay forma de que un dato «se convierta» en parte de la instrucción

Hay dos tipos de marcadores. Con signos de interrogación (`?`), los valores van en orden. Con nombres (`:nombre`), los valores van en un arreglo asociativo, y el orden da igual:

```
$st = $pdo->prepare("SELECT nombre FROM productos WHERE categoria = :cat AND precio < :max ORDER BY id");
$st->execute(["cat" => "Periféricos", "max" => 20]);
echo implode(",", $st->fetchAll(PDO::FETCH_COLUMN)), "\n";
$st = $pdo->prepare("SELECT nombre FROM productos WHERE precio > ? AND stock < ? ORDER BY id");
$st->execute([10, 100]);
echo implode(",", $st->fetchAll(PDO::FETCH_COLUMN)), "\n";
```

Salida:

```
Ratón
Teclado,Monitor
```

Los nombrados son más claros cuando hay varios datos. Una misma consulta preparada se puede ejecutar muchas veces con datos distintos (es más rápido, y es el estilo natural para insertar muchas filas). Además, como los datos no son código, las comillas y los caracteres especiales dejan de ser un problema:

```
$insertar = $pdo->prepare("INSERT INTO productos (nombre, categoria, precio, stock) VALUES (?, ?, ?, ?)");
$insertar->execute(["Alfombrilla", "Accesorios", 7.9, 30]);
$insertar->execute(["O'Brien (edición \"especial\")", "Accesorios", 1, 1]);
echo $pdo->lastInsertId(), " ", $insertar->rowCount(), "\n";
```

Salida: `6 1`. El producto con comilla simple y comillas dobles en el nombre se guardó sin problema; con concatenación habría roto la consulta.

Casos que confunden:
Búsquedas con `LIKE`: el comodín `%` va **dentro del valor**, no de la consulta: `prepare("... WHERE nombre LIKE ?")` y `execute(["%on%"])` (devuelve solo `Monitor`: «Ratón» no aparece porque la `ó` con tilde es una letra distinta de la `o` para la base de datos; si necesitas ignorar tildes hay que normalizar el texto o usar las opciones de ordenación del motor). Los marcadores no pueden ir entre comillas en la consulta (`'?'` es un texto literal)
Listas con `IN`: hay que generar tantos marcadores como valores:

```
$ids = [1, 3, 4];
$marcas = implode(",", array_fill(0, count($ids), "?"));
$st = $pdo->prepare("SELECT nombre FROM productos WHERE id IN ($marcas) ORDER BY id");
$st->execute($ids);
```

Aquí `$marcas` vale `?,?,?` (lo generas tú, sin datos del usuario), y el resultado es `Teclado,Monitor,Cable HDMI`.
Números en `LIMIT` y `OFFSET`: en algunos motores deben enviarse como enteros, y para eso se usa `bindValue` con el tipo: `$st->bindValue(":n", 2, PDO::PARAM_INT);`. Es la forma larga de asociar un valor a un marcador (la corta es el arreglo de `execute`); luego se llama a `execute()` sin argumentos
Nombres de tablas y columnas: **no** se pueden poner con marcadores (un marcador representa un valor, no un nombre). Si el usuario elige por qué columna ordenar, compara su elección con una lista fija de columnas permitidas y usa la de la lista (lo verás en el CRUD)

Cuando una consulta preparada no devuelve filas (un `INSERT`, `UPDATE` o `DELETE`), `$st->rowCount()` dice cuántas afectó, y `$pdo->lastInsertId()` el id de la última fila insertada.

Con esto, se cierra el círculo de seguridad que empezó en la lección 34: **validar** lo que llega, **escapar** (`htmlspecialchars`) lo que se muestra en HTML y **preparar** lo que va a la base de datos. Cada uno defiende un lugar distinto: una consulta preparada no te protege de XSS, y escapar HTML no te protege de una inyección SQL.

Errores comunes:
Concatenar o interpolar variables dentro del SQL (`"... WHERE id = $id"`): la mayor vulnerabilidad de las páginas web, y la más fácil de evitar.
Creer que `(int)` o `addslashes` o quitar comillas bastan: las consultas preparadas son la forma correcta y no hay atajo equivalente.
Poner comillas alrededor del marcador: `WHERE nombre = '?'` busca literalmente un signo de interrogación.
Dar a `execute` menos o más valores que marcadores: `PDOException: SQLSTATE[HY000]: General error: 25 column index out of range`.
Preparar la consulta dentro de un ciclo largo en vez de una vez, y reutilizarla.

Idea clave: separa siempre la consulta (con marcadores `?` o `:nombre`) de los datos (`execute([...])`); así un dato jamás puede convertirse en código SQL.
''', [
 P("¿Qué se imprime?", BD.strip("\n") + r'''
$st = $pdo->prepare("SELECT nombre FROM productos WHERE precio > ? ORDER BY id");
$st->execute([20]);
echo implode(",", $st->fetchAll(PDO::FETCH_COLUMN));
''', "Teclado,Monitor", "Monitor", "Teclado,Ratón,Monitor,Cable HDMI"),
 F("Busca los productos de una categoría con un marcador con nombre.", BD.strip("\n") + r'''
$st = $pdo->{{prepare}}("SELECT nombre FROM productos WHERE categoria = {{:cat}} ORDER BY id");
$st->execute(["cat" => "Pantallas"]);
echo $st->fetchColumn();
''', ["query", "?cat", "exec"], "Monitor"),
 O("Ordena el programa: prepara la consulta del precio de un producto, ejecútala con el nombre, lee el valor y muéstralo.", [
   r'$st = $pdo->prepare("SELECT precio FROM productos WHERE nombre = ?");', r'$st->execute(["Monitor"]);',
   r'$precio = $st->fetchColumn();', r'echo $precio;'], "150", antes=BD.strip("\n")),
 X("Este programa busca un producto por el nombre escrito, pero con «x' OR '1'='1» devuelve productos que no deberían salir (es una inyección SQL). Arréglalo con una consulta preparada.", BD.strip("\n") + r'''
$nombre = trim(fgets(STDIN));
$filas = $pdo->query("SELECT nombre FROM productos WHERE nombre = '" . $nombre . "'")->fetchAll(PDO::FETCH_COLUMN);
echo count($filas);
''', BD.strip("\n") + r'''
$nombre = trim(fgets(STDIN));
$st = $pdo->prepare("SELECT nombre FROM productos WHERE nombre = ?");
$st->execute([$nombre]);
echo count($st->fetchAll(PDO::FETCH_COLUMN));
''', [(["Monitor"], "1"), (["x' OR '1'='1"], "0")], "Los datos van en execute, nunca dentro del texto de la consulta."),
 W("Reto: buscador con filtros. Con la tabla productos, lee tres líneas: un texto a buscar dentro del nombre (puede estar vacío), una categoría (puede estar vacía) y un precio máximo (puede estar vacío). Muestra los nombres que cumplan todos los filtros indicados, ordenados por id y separados por coma, o ninguno. Arma el WHERE solo con los filtros no vacíos y usa marcadores.", [
   BD.strip("\n") + r'''
$texto = trim(fgets(STDIN));
$categoria = trim(fgets(STDIN));
$maximo = trim(fgets(STDIN));
$condiciones = [];
$valores = [];
if ($texto !== "") {
    $condiciones[] = "nombre LIKE ?";
    $valores[] = "%" . $texto . "%";
}
if ($categoria !== "") {
    $condiciones[] = "categoria = ?";
    $valores[] = $categoria;
}
if ($maximo !== "") {
    $condiciones[] = "precio <= ?";
    $valores[] = (float) $maximo;
}
$sql = "SELECT nombre FROM productos";
if ($condiciones) {
    $sql .= " WHERE " . implode(" AND ", $condiciones);
}
$st = $pdo->prepare($sql . " ORDER BY id");
$st->execute($valores);
$nombres = $st->fetchAll(PDO::FETCH_COLUMN);
echo $nombres ? implode(",", $nombres) : "ninguno";
'''],
   [(["", "", ""], "Teclado,Ratón,Monitor,Cable HDMI"), (["t", "", ""], "Teclado,Ratón,Monitor"),
    (["", "Periféricos", "20"], "Ratón"), (["c", "Pantallas", "100"], "ninguno"), (["", "", "10"], "Cable HDMI")],
   "Junta las condiciones que apliquen con AND y guarda sus valores en un arreglo en el mismo orden."),
], "Qué es la inyección SQL, `prepare` y `execute`, marcadores `?` y `:nombre`, reutilizar una consulta preparada, `bindValue` con `PDO::PARAM_INT`, `LIKE` con `%` en el valor, listas `IN` con marcadores generados, que no se pueden usar marcadores para nombres de columnas, `rowCount` y la triple defensa validar, preparar y escapar.",
   "PDO y `fetch` (lección 52), validar y escapar (lección 34), arreglos y `implode` (lecciones 11 y 15) y excepciones (lección 47).")

# ---------------------------------------------------------------- 54
CRUD = r'''<?php
$pdo = new PDO("sqlite:" . __DIR__ . "/tienda.db", options: [
    PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
    PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
]);
$pdo->exec("CREATE TABLE IF NOT EXISTS productos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    precio REAL NOT NULL,
    stock INTEGER NOT NULL DEFAULT 0
)");
if ($_SERVER["REQUEST_METHOD"] === "POST") {
    $accion = $_POST["accion"] ?? "";
    if ($accion === "crear") {
        $st = $pdo->prepare("INSERT INTO productos (nombre, precio, stock) VALUES (?, ?, ?)");
        $st->execute([trim($_POST["nombre"] ?? ""), (float) ($_POST["precio"] ?? 0), (int) ($_POST["stock"] ?? 0)]);
    } elseif ($accion === "borrar") {
        $st = $pdo->prepare("DELETE FROM productos WHERE id = ?");
        $st->execute([(int) ($_POST["id"] ?? 0)]);
    }
    header("Location: productos.php", true, 303);
    exit;
}
$productos = $pdo->query("SELECT id, nombre, precio, stock FROM productos ORDER BY id")->fetchAll();
?>
<ul>
<?php foreach ($productos as $p): ?>
  <li><?= htmlspecialchars($p["nombre"]) ?> — <?= number_format($p["precio"], 2) ?> (<?= (int) $p["stock"] ?>)</li>
<?php endforeach; ?>
</ul>
'''
ej_web({"productos.php": CRUD},
       [("GET", "/productos.php"),
        ("POST", "/productos.php", {"accion": "crear", "nombre": "Té <b>verde</b>", "precio": "3.5", "stock": "7"}),
        ("POST", "/productos.php", {"accion": "crear", "nombre": "Pan", "precio": "1.25", "stock": "20"}),
        ("GET", "/productos.php"),
        ("POST", "/productos.php", {"accion": "borrar", "id": "1"}),
        ("GET", "/productos.php")],
       [lambda r: "<li>" not in r.cuerpo and "<ul>" in r.cuerpo,
        lambda r: r.estado == 303 and r.cabeceras["location"] == ["productos.php"],
        lambda r: r.estado == 303,
        lambda r: "<li>Té &lt;b&gt;verde&lt;/b&gt; — 3.50 (7)</li>" in r.cuerpo and "<li>Pan — 1.25 (20)</li>" in r.cuerpo,
        lambda r: r.estado == 303,
        lambda r: "<li>Pan — 1.25 (20)</li>" in r.cuerpo and "Té" not in r.cuerpo])
ej(BD + r'''
function crear(PDO $pdo, string $nombre, string $categoria, float $precio, int $stock): int {
    $st = $pdo->prepare("INSERT INTO productos (nombre, categoria, precio, stock) VALUES (?, ?, ?, ?)");
    $st->execute([$nombre, $categoria, $precio, $stock]);
    return (int) $pdo->lastInsertId();
}
function obtener(PDO $pdo, int $id): ?array {
    $st = $pdo->prepare("SELECT * FROM productos WHERE id = ?");
    $st->execute([$id]);
    return $st->fetch() ?: null;
}
function actualizarStock(PDO $pdo, int $id, int $stock): bool {
    $st = $pdo->prepare("UPDATE productos SET stock = ? WHERE id = ?");
    $st->execute([$stock, $id]);
    return $st->rowCount() > 0;
}
function borrar(PDO $pdo, int $id): bool {
    $st = $pdo->prepare("DELETE FROM productos WHERE id = ?");
    $st->execute([$id]);
    return $st->rowCount() > 0;
}
function listar(PDO $pdo, string $ordenarPor = "id", int $pagina = 1, int $porPagina = 2): array {
    $permitidas = ["id", "nombre", "precio", "stock"];
    if (!in_array($ordenarPor, $permitidas, true)) {
        $ordenarPor = "id";
    }
    $st = $pdo->prepare("SELECT nombre FROM productos ORDER BY $ordenarPor LIMIT :n OFFSET :o");
    $st->bindValue(":n", $porPagina, PDO::PARAM_INT);
    $st->bindValue(":o", ($pagina - 1) * $porPagina, PDO::PARAM_INT);
    $st->execute();
    return $st->fetchAll(PDO::FETCH_COLUMN);
}
$nuevo = crear($pdo, "Alfombrilla", "Accesorios", 7.9, 30);
echo $nuevo, " ", obtener($pdo, $nuevo)["nombre"], " ", var_export(obtener($pdo, 99), true), "\n";
var_dump(actualizarStock($pdo, 1, 55), actualizarStock($pdo, 99, 1), borrar($pdo, 2), borrar($pdo, 2));
echo obtener($pdo, 1)["stock"], " ", $pdo->query("SELECT COUNT(*) FROM productos")->fetchColumn(), "\n";
echo implode(",", listar($pdo)), " | ", implode(",", listar($pdo, "precio")), " | ", implode(",", listar($pdo, "precio; DROP TABLE productos")), " | ", implode(",", listar($pdo, "nombre", 2)), "\n";
''', "5 Alfombrilla NULL\nbool(true)\nbool(false)\nbool(true)\nbool(false)\n55 4\nTeclado,Monitor | Cable HDMI,Alfombrilla | Teclado,Monitor | Monitor,Teclado")

leccion(54, "CRUD completo", r'''
Casi todas las aplicaciones con datos hacen cuatro cosas con ellos: **C**rear, **R**eer, **A**ctualizar (Update) y **B**orrar (Delete). Son las siglas CRUD en inglés (Create, Read, Update, Delete), y las cuatro corresponden directamente a las instrucciones SQL `INSERT`, `SELECT`, `UPDATE` y `DELETE`. En esta lección las juntas con consultas preparadas, y las ves funcionando en una página web real.

Para ordenar el código, cada operación se escribe como una función pequeña que recibe la conexión (`PDO $pdo`) y los datos que necesita. Observa qué devuelve cada una: eso permite que quien la llama sepa qué pasó.

```
function crear(PDO $pdo, string $nombre, string $categoria, float $precio, int $stock): int {
    $st = $pdo->prepare("INSERT INTO productos (nombre, categoria, precio, stock) VALUES (?, ?, ?, ?)");
    $st->execute([$nombre, $categoria, $precio, $stock]);
    return (int) $pdo->lastInsertId();
}
function obtener(PDO $pdo, int $id): ?array {
    $st = $pdo->prepare("SELECT * FROM productos WHERE id = ?");
    $st->execute([$id]);
    return $st->fetch() ?: null;
}
function actualizarStock(PDO $pdo, int $id, int $stock): bool {
    $st = $pdo->prepare("UPDATE productos SET stock = ? WHERE id = ?");
    $st->execute([$stock, $id]);
    return $st->rowCount() > 0;
}
function borrar(PDO $pdo, int $id): bool {
    $st = $pdo->prepare("DELETE FROM productos WHERE id = ?");
    $st->execute([$id]);
    return $st->rowCount() > 0;
}
```

Con la tabla de la lección 52 (cuatro productos), esto da:

```
$nuevo = crear($pdo, "Alfombrilla", "Accesorios", 7.9, 30);
echo $nuevo, " ", obtener($pdo, $nuevo)["nombre"], " ", var_export(obtener($pdo, 99), true);
```

Salida: `5 Alfombrilla NULL`. `crear` devolvió el id nuevo (5), `obtener` encontró la fila, y para un id que no existe devuelve `null`, porque `fetch()` da `false` y `?:` lo convierte en `null`. Y estas dos:

```
var_dump(actualizarStock($pdo, 1, 55), actualizarStock($pdo, 99, 1), borrar($pdo, 2), borrar($pdo, 2));
```

Salida: `true`, `false`, `true`, `false`. Las funciones usan `rowCount()` para decir si **algo cambió**: actualizar el id 1 sí, el id 99 (que no existe) no; borrar el id 2 la primera vez sí, la segunda ya no estaba.

Una advertencia clásica sobre `UPDATE` y `DELETE`: **sin `WHERE`, afectan a todas las filas**. `UPDATE productos SET stock = 0` deja todo el inventario en cero, y `DELETE FROM productos` vacía la tabla. Es un descuido que ha costado mucho dinero a mucha gente. Escribe primero el `WHERE`, comprueba con un `SELECT` que elige lo que quieres, y solo entonces cambia el `SELECT` por `UPDATE` o `DELETE`.

Listar con orden y páginas. Cuando hay muchos registros, no se muestran todos a la vez: se muestran por páginas (con `LIMIT` y `OFFSET`) y a veces el visitante elige el orden. Aquí aparece el caso que vimos: **el nombre de una columna no se puede pasar como marcador**. La solución es una lista de valores permitidos:

```
function listar(PDO $pdo, string $ordenarPor = "id", int $pagina = 1, int $porPagina = 2): array {
    $permitidas = ["id", "nombre", "precio", "stock"];
    if (!in_array($ordenarPor, $permitidas, true)) {
        $ordenarPor = "id";
    }
    $st = $pdo->prepare("SELECT nombre FROM productos ORDER BY $ordenarPor LIMIT :n OFFSET :o");
    $st->bindValue(":n", $porPagina, PDO::PARAM_INT);
    $st->bindValue(":o", ($pagina - 1) * $porPagina, PDO::PARAM_INT);
    $st->execute();
    return $st->fetchAll(PDO::FETCH_COLUMN);
}
```

`$ordenarPor` se compara con la lista, y si no está, se usa `id`. Así, aunque alguien envíe `precio; DROP TABLE productos`, no es una columna permitida y se ignora. El resultado: `listar($pdo)` da `Teclado,Monitor` (página 1, ordenada por id), `listar($pdo, "precio")` da `Cable HDMI,Alfombrilla`, y `listar($pdo, "nombre", 2)` da la página 2 ordenada por nombre. Para pasar de página, el `OFFSET` es `(página - 1) × porPágina`.

El CRUD en una página web. Con lo aprendido en la unidad de la web, toda la aplicación cabe en un solo archivo, `productos.php`: una página que lista los productos, y un formulario que envía por POST las acciones. Este es el patrón completo:

```
<?php
$pdo = new PDO("sqlite:" . __DIR__ . "/tienda.db", options: [
    PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
    PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
]);
$pdo->exec("CREATE TABLE IF NOT EXISTS productos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    precio REAL NOT NULL,
    stock INTEGER NOT NULL DEFAULT 0
)");
if ($_SERVER["REQUEST_METHOD"] === "POST") {
    $accion = $_POST["accion"] ?? "";
    if ($accion === "crear") {
        $st = $pdo->prepare("INSERT INTO productos (nombre, precio, stock) VALUES (?, ?, ?)");
        $st->execute([trim($_POST["nombre"] ?? ""), (float) ($_POST["precio"] ?? 0), (int) ($_POST["stock"] ?? 0)]);
    } elseif ($accion === "borrar") {
        $st = $pdo->prepare("DELETE FROM productos WHERE id = ?");
        $st->execute([(int) ($_POST["id"] ?? 0)]);
    }
    header("Location: productos.php", true, 303);
    exit;
}
$productos = $pdo->query("SELECT id, nombre, precio, stock FROM productos ORDER BY id")->fetchAll();
?>
<ul>
<?php foreach ($productos as $p): ?>
  <li><?= htmlspecialchars($p["nombre"]) ?> — <?= number_format($p["precio"], 2) ?> (<?= (int) $p["stock"] ?>)</li>
<?php endforeach; ?>
</ul>
```

Probado con el servidor real: la primera visita muestra la lista vacía. Al enviar `crear` con el nombre `Té <b>verde</b>` (precio 3.5, stock 7) y luego `Pan` (1.25, 20), cada envío responde `303` y redirige a `productos.php` (patrón Post/Redirect/Get de la lección 35); la lista muestra entonces `<li>Té &lt;b&gt;verde&lt;/b&gt; — 3.50 (7)</li>` y `<li>Pan — 1.25 (20)</li>`; y tras enviar `borrar` con el id 1, solo queda el Pan.

Fíjate cómo se juntan todas las defensas aprendidas: `trim` y conversión con `(int)` y `(float)` (lección 32), consultas preparadas para guardar (lección 53), `htmlspecialchars` para mostrar (lección 34, el nombre con etiquetas HTML se ve como texto), redirección después de cada POST para que recargar no repita la acción (lección 35). A este ejemplo todavía le falta saber **quién** puede hacerlo: cualquiera puede crear y borrar. De eso se ocupan el inicio de sesión (lección 59) y los permisos del proyecto final.

Errores comunes:
Olvidar el `WHERE` en un `UPDATE` o un `DELETE`.
Borrar con un enlace `GET` (`borrar.php?id=3`): un buscador o una extensión del navegador podrían «visitar» el enlace y borrar datos. Las acciones que cambian datos se envían por POST.
Dar por hecho que un id existe: `obtener` debe poder devolver `null` y quien la usa debe comprobarlo.
Usar el nombre de columna del usuario en el `ORDER BY` sin lista de permitidos.
Cargar todos los registros de una tabla grande en una sola página: usa `LIMIT` y `OFFSET`.

Idea clave: CRUD es `INSERT`, `SELECT`, `UPDATE` y `DELETE` con consultas preparadas, cada uno en una función que dice qué pasó (`lastInsertId`, `rowCount`, `null`); los nombres de columnas dinámicos se validan con una lista, y las acciones se envían por POST con redirección.
''', [
 P("¿Qué se imprime?", BD.strip("\n") + r'''
$st = $pdo->prepare("UPDATE productos SET stock = stock - ? WHERE id = ?");
$st->execute([10, 1]);
echo $st->rowCount(), " ", $pdo->query("SELECT stock FROM productos WHERE id = 1")->fetchColumn();
''', "1 30", "1 40", "0 30"),
 F("Borra un producto por su id con una consulta preparada y di si se borró algo.", BD.strip("\n") + r'''
$st = $pdo->prepare("{{DELETE}} FROM productos WHERE id = ?");
$st->execute([2]);
echo $st->{{rowCount}}();
''', ["SELECT", "lastInsertId", "UPDATE"], "1"),
 O("Ordena el programa: inserta un producto, recupera su id y muestra su nombre leyéndolo de la base con la función nombreDe.", [
   r'$st = $pdo->prepare("INSERT INTO productos (nombre, categoria, precio, stock) VALUES (?, ?, ?, ?)");',
   r'$st->execute(["Webcam", "Periféricos", 40, 5]);', r'$id = (int) $pdo->lastInsertId();',
   r'echo nombreDe($pdo, $id);'], "Webcam",
   antes=BD.strip("\n") + r'''
function nombreDe(PDO $pdo, int $id): string {
    $st = $pdo->prepare("SELECT nombre FROM productos WHERE id = ?");
    $st->execute([$id]);
    return (string) $st->fetchColumn();
}'''),
 X("Este programa debería poner en 0 el stock solo del producto con id 3, pero deja en 0 todo el inventario. Arréglalo.", BD.strip("\n") + r'''
$pdo->exec("UPDATE productos SET stock = 0");
echo implode(",", $pdo->query("SELECT stock FROM productos ORDER BY id")->fetchAll(PDO::FETCH_COLUMN));
''', BD.strip("\n") + r'''
$st = $pdo->prepare("UPDATE productos SET stock = 0 WHERE id = ?");
$st->execute([3]);
echo implode(",", $pdo->query("SELECT stock FROM productos ORDER BY id")->fetchAll(PDO::FETCH_COLUMN));
''', [([], "40,100,0,200")], "Falta decir a cuál fila se refiere el cambio."),
 W("Reto: administrador de productos. Con la tabla productos del inicio, lee comandos hasta el final de la entrada: «crear nombre precio stock» (sin espacios en el nombre) muestra Creado id N; «stock id cantidad» muestra Actualizado o No existe; «borrar id» muestra Borrado o No existe; y «listar» muestra una línea por producto con el formato id nombre stock. Usa consultas preparadas.", [
   BD.strip("\n") + r'''
while (($linea = fgets(STDIN)) !== false) {
    $partes = explode(" ", trim($linea));
    switch ($partes[0]) {
        case "crear":
            $st = $pdo->prepare("INSERT INTO productos (nombre, categoria, precio, stock) VALUES (?, 'General', ?, ?)");
            $st->execute([$partes[1], (float) $partes[2], (int) $partes[3]]);
            echo "Creado id ", $pdo->lastInsertId(), "\n";
            break;
        case "stock":
            $st = $pdo->prepare("UPDATE productos SET stock = ? WHERE id = ?");
            $st->execute([(int) $partes[2], (int) $partes[1]]);
            echo $st->rowCount() > 0 ? "Actualizado" : "No existe", "\n";
            break;
        case "borrar":
            $st = $pdo->prepare("DELETE FROM productos WHERE id = ?");
            $st->execute([(int) $partes[1]]);
            echo $st->rowCount() > 0 ? "Borrado" : "No existe", "\n";
            break;
        case "listar":
            foreach ($pdo->query("SELECT id, nombre, stock FROM productos ORDER BY id") as $p) {
                echo $p["id"], " ", $p["nombre"], " ", $p["stock"], "\n";
            }
            break;
    }
}
'''],
   [(["crear Webcam 40 5", "stock 1 10", "stock 99 1", "borrar 2", "borrar 2", "listar"],
     "Creado id 5\nActualizado\nNo existe\nBorrado\nNo existe\n1 Teclado 10\n3 Monitor 15\n4 Cable HDMI 200\n5 Webcam 5"),
    (["listar"], "1 Teclado 40\n2 Ratón 100\n3 Monitor 15\n4 Cable HDMI 200")],
   "Cada comando es una consulta preparada; rowCount() dice si hubo algo que actualizar o borrar."),
], "El CRUD con `INSERT`, `SELECT`, `UPDATE` y `DELETE` preparados, funciones que devuelven `lastInsertId`, `null` o si algo cambió con `rowCount`, el riesgo de olvidar el `WHERE`, `ORDER BY` dinámico con una lista de columnas permitidas, paginación con `LIMIT` y `OFFSET`, y un CRUD web completo con POST, redirección y escape.",
   "Consultas preparadas (lección 53), formularios y Post/Redirect/Get (lecciones 33 y 35), `htmlspecialchars` (lección 34) y funciones con tipos (lecciones 17 y 18).")
