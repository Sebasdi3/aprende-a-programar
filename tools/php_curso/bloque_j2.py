"""Bloque J (2.ª parte) — Base de datos con PDO y SQLite (lecciones 55 a 57)."""
from comun import *

TIENDA = r'''
$pdo = new PDO("sqlite::memory:", options: [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION, PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC]);
$pdo->exec("PRAGMA foreign_keys = ON");
$pdo->exec("CREATE TABLE categorias (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL)");
$pdo->exec("CREATE TABLE productos (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL, categoria_id INTEGER NOT NULL REFERENCES categorias(id), precio REAL NOT NULL)");
$pdo->exec("CREATE TABLE clientes (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL, ciudad TEXT NOT NULL)");
$pdo->exec("CREATE TABLE pedidos (id INTEGER PRIMARY KEY, cliente_id INTEGER NOT NULL REFERENCES clientes(id), fecha TEXT NOT NULL, estado TEXT NOT NULL)");
$pdo->exec("CREATE TABLE detalle_pedido (pedido_id INTEGER NOT NULL REFERENCES pedidos(id), producto_id INTEGER NOT NULL REFERENCES productos(id), cantidad INTEGER NOT NULL, PRIMARY KEY (pedido_id, producto_id))");
$pdo->exec("INSERT INTO categorias VALUES (1, 'Periféricos'), (2, 'Pantallas'), (3, 'Accesorios'), (4, 'Sin uso')");
$pdo->exec("INSERT INTO productos VALUES (1, 'Teclado', 1, 25.5), (2, 'Ratón', 1, 12), (3, 'Monitor', 2, 150), (4, 'Cable HDMI', 3, 5.25)");
$pdo->exec("INSERT INTO clientes VALUES (1, 'Ana', 'Bogotá'), (2, 'Luis', 'Medellín'), (3, 'María', 'Bogotá')");
$pdo->exec("INSERT INTO pedidos VALUES (1, 1, '2026-01-10', 'pagado'), (2, 1, '2026-02-05', 'pendiente'), (3, 2, '2026-02-07', 'pagado')");
$pdo->exec("INSERT INTO detalle_pedido VALUES (1, 1, 1), (1, 2, 2), (2, 3, 1), (3, 4, 3), (3, 2, 1)");
'''.strip("\n")

# ---------------------------------------------------------------- 55
ej(TIENDA + r'''
foreach ($pdo->query("SELECT p.nombre AS producto, c.nombre AS categoria
                      FROM productos p
                      JOIN categorias c ON c.id = p.categoria_id
                      ORDER BY p.id") as $f) {
    echo $f["producto"], " -> ", $f["categoria"], "\n";
}
echo "--\n";
foreach ($pdo->query("SELECT c.nombre, COUNT(p.id) AS n
                      FROM categorias c
                      LEFT JOIN productos p ON p.categoria_id = c.id
                      GROUP BY c.id
                      ORDER BY c.id") as $f) {
    echo $f["nombre"], ": ", $f["n"], "\n";
}
echo "--\n";
$sql = "SELECT pe.id, cl.nombre AS cliente, SUM(d.cantidad * pr.precio) AS total
        FROM pedidos pe
        JOIN clientes cl ON cl.id = pe.cliente_id
        JOIN detalle_pedido d ON d.pedido_id = pe.id
        JOIN productos pr ON pr.id = d.producto_id
        GROUP BY pe.id
        ORDER BY pe.id";
foreach ($pdo->query($sql) as $f) {
    echo "Pedido ", $f["id"], " de ", $f["cliente"], ": ", $f["total"], "\n";
}
''', "Teclado -> Periféricos\nRatón -> Periféricos\nMonitor -> Pantallas\nCable HDMI -> Accesorios\n--\nPeriféricos: 2\nPantallas: 1\nAccesorios: 1\nSin uso: 0\n--\nPedido 1 de Ana: 49.5\nPedido 2 de Ana: 150\nPedido 3 de Luis: 27.75")
ej(TIENDA + r'''
$grupos = $pdo->query("SELECT c.nombre AS categoria, p.nombre
                       FROM productos p JOIN categorias c ON c.id = p.categoria_id
                       ORDER BY p.id")->fetchAll(PDO::FETCH_GROUP | PDO::FETCH_COLUMN);
echo json_encode($grupos, JSON_UNESCAPED_UNICODE), "\n";
$st = $pdo->query("SELECT cl.nombre, COUNT(*) AS n FROM clientes cl LEFT JOIN pedidos pe ON pe.cliente_id = cl.id GROUP BY cl.id");
echo json_encode($st->fetchAll(PDO::FETCH_KEY_PAIR), JSON_UNESCAPED_UNICODE), "\n";
$st = $pdo->query("SELECT cl.nombre, COUNT(pe.id) AS n FROM clientes cl LEFT JOIN pedidos pe ON pe.cliente_id = cl.id GROUP BY cl.id");
echo json_encode($st->fetchAll(PDO::FETCH_KEY_PAIR), JSON_UNESCAPED_UNICODE), "\n";
$st = $pdo->query("SELECT pe.id, pr.nombre FROM pedidos pe JOIN detalle_pedido d ON d.pedido_id = pe.id JOIN productos pr ON pr.id = d.producto_id ORDER BY pe.id, pr.id");
$porPedido = [];
foreach ($st as $f) {
    $porPedido[$f["id"]][] = $f["nombre"];
}
echo json_encode($porPedido, JSON_UNESCAPED_UNICODE), "\n";
''', '{"Periféricos":["Teclado","Ratón"],"Pantallas":["Monitor"],"Accesorios":["Cable HDMI"]}\n{"Ana":2,"Luis":1,"María":1}\n{"Ana":2,"Luis":1,"María":0}\n{"1":["Teclado","Ratón"],"2":["Monitor"],"3":["Ratón","Cable HDMI"]}')
ej_error(TIENDA + r'''
$pdo->exec("INSERT INTO productos VALUES (9, 'Fantasma', 99, 1)");''', "Fatal error: Uncaught PDOException: SQLSTATE[23000]: Integrity constraint violation: 19 FOREIGN KEY constraint failed")
ej_error(TIENDA + r'''
$pdo->exec("DELETE FROM categorias WHERE id = 1");''', "SQLSTATE[23000]: Integrity constraint violation: 19 FOREIGN KEY constraint failed")

leccion(55, "Relaciones y JOIN desde PHP", r'''
Una base de datos relacional no guarda todo en una sola tabla enorme. Separa la información en tablas pequeñas que se **relacionan**: los productos están en una tabla, las categorías en otra, y cada producto indica a qué categoría pertenece con el número (`categoria_id`) de la fila de la otra tabla. Así el nombre «Periféricos» se escribe una sola vez, y si cambia, cambia en un solo lugar. Ese número se llama clave foránea (foreign key): apunta a la clave primaria de otra tabla.

Para trabajar con la tienda completa del curso de SQL, usaremos cinco tablas:
`categorias` (id, nombre)
`productos` (id, nombre, categoria_id, precio)
`clientes` (id, nombre, ciudad)
`pedidos` (id, cliente_id, fecha, estado): cada pedido es de un cliente
`detalle_pedido` (pedido_id, producto_id, cantidad): qué productos incluye cada pedido y en qué cantidad

Con datos de ejemplo: cuatro productos (Teclado y Ratón en Periféricos, Monitor en Pantallas, Cable HDMI en Accesorios), una categoría «Sin uso» sin productos, tres clientes (Ana, Luis y María) y tres pedidos (dos de Ana y uno de Luis). Para leer información repartida en varias tablas se usa `JOIN` (que ya conoces del curso de SQL): une las filas de dos tablas que coinciden en la condición del `ON`. Desde PHP se escribe exactamente igual, dentro de `query` o `prepare`:

```
foreach ($pdo->query("SELECT p.nombre AS producto, c.nombre AS categoria
                      FROM productos p
                      JOIN categorias c ON c.id = p.categoria_id
                      ORDER BY p.id") as $f) {
    echo $f["producto"], " -> ", $f["categoria"], "\n";
}
```

Salida:

```
Teclado -> Periféricos
Ratón -> Periféricos
Monitor -> Pantallas
Cable HDMI -> Accesorios
```

`p` y `c` son apodos (alias) de las tablas para escribir menos, y `AS producto` y `AS categoria` renombran las columnas del resultado (si dos tablas tienen una columna `nombre`, sin alias la segunda taparía a la primera en el arreglo). El `JOIN` simple (que es un `INNER JOIN`) devuelve solo las filas que tienen pareja en ambas tablas: la categoría «Sin uso» no aparece porque ningún producto la usa.

Cuando también quieres las filas sin pareja, se usa `LEFT JOIN`: conserva **todas** las filas de la tabla de la izquierda, y rellena con `NULL` lo que no tiene pareja. Contando los productos por categoría:

```
foreach ($pdo->query("SELECT c.nombre, COUNT(p.id) AS n
                      FROM categorias c
                      LEFT JOIN productos p ON p.categoria_id = c.id
                      GROUP BY c.id
                      ORDER BY c.id") as $f) {
    echo $f["nombre"], ": ", $f["n"], "\n";
}
```

Salida:

```
Periféricos: 2
Pantallas: 1
Accesorios: 1
Sin uso: 0
```

«Sin uso» aparece con 0. Detalle importante: se cuenta `COUNT(p.id)` (la columna de la tabla derecha), no `COUNT(*)`, porque `COUNT(*)` contaría la fila de «Sin uso» como 1, mientras que `COUNT(p.id)` ignora los `NULL`.

Con varios `JOIN` encadenados se recorre toda la cadena de relaciones. El total de cada pedido sale de unir pedidos, clientes, detalles y productos:

```
$sql = "SELECT pe.id, cl.nombre AS cliente, SUM(d.cantidad * pr.precio) AS total
        FROM pedidos pe
        JOIN clientes cl ON cl.id = pe.cliente_id
        JOIN detalle_pedido d ON d.pedido_id = pe.id
        JOIN productos pr ON pr.id = d.producto_id
        GROUP BY pe.id
        ORDER BY pe.id";
foreach ($pdo->query($sql) as $f) {
    echo "Pedido ", $f["id"], " de ", $f["cliente"], ": ", $f["total"], "\n";
}
```

Salida:

```
Pedido 1 de Ana: 49.5
Pedido 2 de Ana: 150
Pedido 3 de Luis: 27.75
```

(El pedido 1 es 1 Teclado de 25.5 más 2 Ratones de 12.)

Dar forma al resultado. Una consulta con `JOIN` devuelve una fila plana por cada combinación, pero en el programa muchas veces quieres agrupar: las categorías con la lista de sus productos, o los pedidos con sus artículos. PDO puede agrupar con `FETCH_GROUP`: usa la **primera columna** como clave del grupo. También se puede hacer a mano con un `foreach`:

```
$grupos = $pdo->query("SELECT c.nombre AS categoria, p.nombre
                       FROM productos p JOIN categorias c ON c.id = p.categoria_id
                       ORDER BY p.id")->fetchAll(PDO::FETCH_GROUP | PDO::FETCH_COLUMN);
echo json_encode($grupos, JSON_UNESCAPED_UNICODE), "\n";
```

Muestra `{"Periféricos":["Teclado","Ratón"],"Pantallas":["Monitor"],"Accesorios":["Cable HDMI"]}`. Y a mano, con un arreglo de arreglos:

```
$porPedido = [];
foreach ($st as $f) {
    $porPedido[$f["id"]][] = $f["nombre"];
}
```

Cada vez que aparece una fila de un pedido, se agrega su producto a la lista de ese pedido (el arreglo anidado se crea solo): `{"1":["Teclado","Ratón"],"2":["Monitor"],"3":["Ratón","Cable HDMI"]}`.

El problema N+1. Un error muy común es hacer una consulta para la lista y luego una consulta más por **cada** fila (por ejemplo, pedir los pedidos y, dentro del `foreach`, preguntar a la base el nombre del cliente de cada pedido). Con 3 pedidos son 4 consultas, con 1000 pedidos son 1001. La solución es casi siempre un `JOIN` que traiga todo en una sola consulta.

Integridad referencial. Las claves foráneas también **protegen** los datos: la base puede impedir que un producto apunte a una categoría que no existe, o que se borre una categoría que está en uso. Eso se declara con `REFERENCES` al crear la tabla, y en SQLite hay que activarlo en cada conexión con `PRAGMA foreign_keys = ON` (en MySQL con InnoDB y en PostgreSQL ya está activo). Entonces:

```
$pdo->exec("INSERT INTO productos VALUES (9, 'Fantasma', 99, 1)");
```

lanza `PDOException: SQLSTATE[23000]: Integrity constraint violation: 19 FOREIGN KEY constraint failed` (la categoría 99 no existe), y también falla `DELETE FROM categorias WHERE id = 1` mientras haya productos que la usen. El motor evita datos huérfanos aunque tu programa tenga un error.

Errores comunes:
Usar `JOIN` cuando necesitas conservar las filas sin pareja (usa `LEFT JOIN`).
Contar con `COUNT(*)` sobre un `LEFT JOIN`: cuenta las filas vacías como 1.
Olvidar el `ON` o escribir mal la condición: el resultado se llena de combinaciones sin sentido.
No dar alias a columnas con el mismo nombre en tablas distintas.
Hacer una consulta por fila dentro de un ciclo (N+1).
Olvidar activar las claves foráneas en SQLite.

Idea clave: las tablas se relacionan con claves foráneas y se leen juntas con `JOIN` (`LEFT JOIN` para conservar las filas sin pareja); evita las consultas dentro de ciclos, agrupa con `FETCH_GROUP` o con arreglos, y deja que la base de datos garantice la integridad.
''', [
 P("¿Qué se imprime?", TIENDA + r'''
$st = $pdo->query("SELECT p.nombre FROM productos p JOIN categorias c ON c.id = p.categoria_id WHERE c.nombre = 'Periféricos' ORDER BY p.id");
echo implode(",", $st->fetchAll(PDO::FETCH_COLUMN));
''', "Teclado,Ratón", "Teclado", "Teclado,Ratón,Monitor,Cable HDMI"),
 F("Une pedidos con clientes para mostrar de quién es cada pedido.", TIENDA + r'''
$st = $pdo->query("SELECT pe.id, cl.nombre FROM pedidos pe {{JOIN}} clientes cl {{ON}} cl.id = pe.cliente_id ORDER BY pe.id");
foreach ($st as $f) {
    echo $f["id"], ":", $f["nombre"], " ";
}
''', ["WHERE", "FROM", "HAVING"], "1:Ana 2:Ana 3:Luis"),
 O("Ordena el programa: prepara la consulta de los productos que compró un cliente, ejecútala con «Luis», recoge los nombres y muéstralos.", [
   r'''$st = $pdo->prepare("SELECT DISTINCT pr.nombre FROM clientes cl JOIN pedidos pe ON pe.cliente_id = cl.id JOIN detalle_pedido d ON d.pedido_id = pe.id JOIN productos pr ON pr.id = d.producto_id WHERE cl.nombre = ? ORDER BY pr.id");''',
   r'$st->execute(["Luis"]);', r'$nombres = $st->fetchAll(PDO::FETCH_COLUMN);', r'echo implode(",", $nombres);'],
   "Ratón,Cable HDMI", antes=TIENDA),
 X("Este programa debería mostrar todas las categorías con su cantidad de productos, incluida «Sin uso» con 0, pero esa categoría no aparece. Arréglalo.", TIENDA + r'''
$sql = "SELECT c.nombre, COUNT(p.id) AS n FROM categorias c JOIN productos p ON p.categoria_id = c.id GROUP BY c.id ORDER BY c.id";
foreach ($pdo->query($sql) as $f) {
    echo $f["nombre"], ":", $f["n"], " ";
}
''', TIENDA + r'''
$sql = "SELECT c.nombre, COUNT(p.id) AS n FROM categorias c LEFT JOIN productos p ON p.categoria_id = c.id GROUP BY c.id ORDER BY c.id";
foreach ($pdo->query($sql) as $f) {
    echo $f["nombre"], ":", $f["n"], " ";
}
''', [([], "Periféricos:2 Pantallas:1 Accesorios:1 Sin uso:0")], "Hay que conservar las categorías que no tienen pareja."),
 W("Reto: pedidos de un cliente. Con la tienda de la lección, lee el nombre de un cliente. Si no existe, muestra: cliente no existe. Si existe pero no tiene pedidos, muestra: sin pedidos. Si tiene, muestra una línea por pedido con el formato id: total (el total del pedido, calculado con los detalles y los precios), ordenadas por id.", [
   TIENDA + r'''
$nombre = trim(fgets(STDIN));
$st = $pdo->prepare("SELECT id FROM clientes WHERE nombre = ?");
$st->execute([$nombre]);
$clienteId = $st->fetchColumn();
if ($clienteId === false) {
    echo "cliente no existe";
} else {
    $st = $pdo->prepare("SELECT pe.id, SUM(d.cantidad * pr.precio) AS total
                         FROM pedidos pe
                         JOIN detalle_pedido d ON d.pedido_id = pe.id
                         JOIN productos pr ON pr.id = d.producto_id
                         WHERE pe.cliente_id = ?
                         GROUP BY pe.id
                         ORDER BY pe.id");
    $st->execute([$clienteId]);
    $filas = $st->fetchAll();
    if (!$filas) {
        echo "sin pedidos";
    }
    foreach ($filas as $f) {
        echo $f["id"], ": ", $f["total"], "\n";
    }
}
'''],
   [(["Ana"], "1: 49.5\n2: 150"), (["Luis"], "3: 27.75"), (["María"], "sin pedidos"), (["Zoe"], "cliente no existe")],
   "Primero busca el id del cliente; después suma cantidad × precio por cada pedido con JOIN."),
], "Claves foráneas, `JOIN` y `LEFT JOIN` desde PDO, alias de tablas y columnas, `COUNT(columna)` frente a `COUNT(*)` en un `LEFT JOIN`, varios `JOIN` encadenados, `FETCH_GROUP`, agrupar a mano en arreglos anidados, el problema N+1 y la integridad referencial con `PRAGMA foreign_keys`.",
   "CRUD con PDO (lección 54), consultas preparadas (lección 53), arreglos de arreglos (lección 14) y los `JOIN` del curso de SQL.")

# ---------------------------------------------------------------- 56
CUENTAS = r'''
$pdo = new PDO("sqlite::memory:", options: [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION, PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC]);
$pdo->exec("CREATE TABLE cuentas (id INTEGER PRIMARY KEY, titular TEXT NOT NULL, saldo REAL NOT NULL CHECK (saldo >= 0))");
$pdo->exec("INSERT INTO cuentas VALUES (1, 'Ana', 100), (2, 'Luis', 50)");
function saldos(PDO $pdo): string {
    $partes = [];
    foreach ($pdo->query("SELECT titular, saldo FROM cuentas ORDER BY id") as $f) {
        $partes[] = $f["titular"] . "=" . $f["saldo"];
    }
    return implode(" ", $partes);
}
'''.strip("\n")
ej(CUENTAS + r'''
function transferirMal(PDO $pdo, int $de, int $a, float $monto): void {
    $st = $pdo->prepare("UPDATE cuentas SET saldo = saldo - ? WHERE id = ?");
    $st->execute([$monto, $de]);
    throw new RuntimeException("se cayó la conexión");
    $st = $pdo->prepare("UPDATE cuentas SET saldo = saldo + ? WHERE id = ?");
    $st->execute([$monto, $a]);
}
function transferir(PDO $pdo, int $de, int $a, float $monto): void {
    $pdo->beginTransaction();
    try {
        $st = $pdo->prepare("UPDATE cuentas SET saldo = saldo - ? WHERE id = ?");
        $st->execute([$monto, $de]);
        if ($monto == 13) {
            throw new RuntimeException("se cayó la conexión");
        }
        $st = $pdo->prepare("UPDATE cuentas SET saldo = saldo + ? WHERE id = ?");
        $st->execute([$monto, $a]);
        $pdo->commit();
    } catch (Throwable $e) {
        $pdo->rollBack();
        throw $e;
    }
}
try {
    transferirMal($pdo, 1, 2, 30);
} catch (RuntimeException $e) {
    echo "sin transacción: ", saldos($pdo), "\n";
}
transferir($pdo, 1, 2, 10);
echo "transferencia ok: ", saldos($pdo), "\n";
try {
    transferir($pdo, 1, 2, 13);
} catch (RuntimeException $e) {
    echo "con transacción, falla a medias: ", saldos($pdo), "\n";
}
try {
    transferir($pdo, 1, 2, 500);
} catch (PDOException $e) {
    echo "CHECK: ", saldos($pdo), "\n";
    echo $e->getMessage(), "\n";
}
var_dump($pdo->inTransaction());
''', "sin transacción: Ana=70 Luis=50\ntransferencia ok: Ana=60 Luis=60\ncon transacción, falla a medias: Ana=60 Luis=60\nCHECK: Ana=60 Luis=60\nSQLSTATE[23000]: Integrity constraint violation: 19 CHECK constraint failed: saldo >= 0\nbool(false)")
ej_error(CUENTAS + r'''
$pdo->commit();''', "PDOException: There is no active transaction")
ej_error(CUENTAS + r'''
$pdo->beginTransaction();
$pdo->beginTransaction();''', "PDOException: There is already an active transaction")
ej(CUENTAS + r'''
function transaccion(PDO $pdo, callable $trabajo): mixed {
    $pdo->beginTransaction();
    try {
        $resultado = $trabajo($pdo);
        $pdo->commit();
        return $resultado;
    } catch (Throwable $e) {
        $pdo->rollBack();
        throw $e;
    }
}
$nuevoSaldo = transaccion($pdo, function (PDO $pdo): float {
    $pdo->exec("UPDATE cuentas SET saldo = saldo - 20 WHERE id = 1");
    $pdo->exec("UPDATE cuentas SET saldo = saldo + 20 WHERE id = 2");
    return (float) $pdo->query("SELECT saldo FROM cuentas WHERE id = 2")->fetchColumn();
});
echo $nuevoSaldo, " ", saldos($pdo), "\n";
try {
    transaccion($pdo, function (PDO $pdo): void {
        $pdo->exec("UPDATE cuentas SET saldo = saldo - 20 WHERE id = 1");
        throw new Exception("algo falló después");
    });
} catch (Exception $e) {
    echo $e->getMessage(), " -> ", saldos($pdo), "\n";
}
''', "70 Ana=80 Luis=70\nalgo falló después -> Ana=80 Luis=70")

leccion(56, "Transacciones", r'''
Imagina que transfieres 30 pesos de tu cuenta a la de un amigo. El banco hace dos cosas: resta 30 de tu cuenta y suma 30 a la de tu amigo. ¿Qué pasa si el sistema se cae justo entre las dos? Tu cuenta perdió 30 y la de tu amigo no recibió nada: el dinero desapareció. Una transacción es un grupo de operaciones que se ejecutan como una sola: o se hacen **todas**, o no se hace **ninguna**. Es todo o nada.

Se usa en la base de datos con tres instrucciones, y PDO las ofrece como métodos: `beginTransaction()` empieza el grupo, `commit()` lo confirma (todo se guarda de forma definitiva) y `rollBack()` lo deshace (todo vuelve a como estaba antes de empezar).

Veamos primero el problema, sin transacción, con una tabla `cuentas` (Ana con 100, Luis con 50, y una regla `CHECK (saldo >= 0)` que prohíbe saldos negativos). Esta función resta y, antes de sumar, algo falla:

```
function transferirMal(PDO $pdo, int $de, int $a, float $monto): void {
    $st = $pdo->prepare("UPDATE cuentas SET saldo = saldo - ? WHERE id = ?");
    $st->execute([$monto, $de]);
    throw new RuntimeException("se cayó la conexión");
    $st = $pdo->prepare("UPDATE cuentas SET saldo = saldo + ? WHERE id = ?");
    $st->execute([$monto, $a]);
}
```

Al llamarla con 30, queda `Ana=70 Luis=50`: Ana perdió 30 y Luis no recibió nada. Los 30 pesos se esfumaron. Ahora la versión correcta, con una transacción:

```
function transferir(PDO $pdo, int $de, int $a, float $monto): void {
    $pdo->beginTransaction();
    try {
        $st = $pdo->prepare("UPDATE cuentas SET saldo = saldo - ? WHERE id = ?");
        $st->execute([$monto, $de]);
        $st = $pdo->prepare("UPDATE cuentas SET saldo = saldo + ? WHERE id = ?");
        $st->execute([$monto, $a]);
        $pdo->commit();
    } catch (Throwable $e) {
        $pdo->rollBack();
        throw $e;
    }
}
```

Paso a paso:
`beginTransaction()` abre el grupo: de aquí en adelante los cambios son provisionales
Se hacen las dos actualizaciones
Si llegan a `commit()`, los cambios se vuelven definitivos
Si **cualquier** cosa lanza una excepción, el `catch` ejecuta `rollBack()` (todo vuelve atrás) y vuelve a lanzar la excepción con `throw $e;`, para que quien llamó se entere de que falló. Se atrapa `Throwable` y no solo `PDOException` porque cualquier error, incluso uno que no sea de la base de datos, debe deshacer todo

El resultado: una transferencia de 10 deja `Ana=60 Luis=60`. Si falla a medias (en el ejemplo, una excepción después de restar), los saldos siguen en `Ana=60 Luis=60`: la resta provisional se deshizo. Y una transferencia de 500, que dejaría a Ana en negativo, hace que la base de datos rechace el primer `UPDATE` con `PDOException: SQLSTATE[23000]: Integrity constraint violation: 19 CHECK constraint failed: saldo >= 0`, se hace `rollBack` y nada cambia.

Las propiedades de una transacción se resumen con la sigla ACID:
Atomicidad: todo o nada
Consistencia: la base pasa de un estado válido a otro válido (las reglas como `CHECK` y las claves foráneas se cumplen)
Aislamiento: lo que hace una transacción no se ve a medias desde las demás
Durabilidad: lo confirmado con `commit` no se pierde, aunque se apague el equipo

Para no repetir el `try`/`catch` en cada función, se escribe una función de utilidad que reciba el trabajo como un callable (lección 21):

```
function transaccion(PDO $pdo, callable $trabajo): mixed {
    $pdo->beginTransaction();
    try {
        $resultado = $trabajo($pdo);
        $pdo->commit();
        return $resultado;
    } catch (Throwable $e) {
        $pdo->rollBack();
        throw $e;
    }
}
$nuevoSaldo = transaccion($pdo, function (PDO $pdo): float {
    $pdo->exec("UPDATE cuentas SET saldo = saldo - 20 WHERE id = 1");
    $pdo->exec("UPDATE cuentas SET saldo = saldo + 20 WHERE id = 2");
    return (float) $pdo->query("SELECT saldo FROM cuentas WHERE id = 2")->fetchColumn();
});
```

Si el trabajo termina, se confirma y devuelve su resultado (`70`, el nuevo saldo de Luis, con los saldos `Ana=80 Luis=70`). Si lanza una excepción, se deshace todo y la excepción sigue su camino: un trabajo que resta 20 y después falla deja los saldos intactos.

Cuándo usarlas: siempre que varias instrucciones deban cumplirse juntas. Ejemplos: crear un pedido (la fila del pedido, sus detalles y el descenso del stock de cada producto), transferir dinero, crear un usuario con su perfil y sus permisos. Una instrucción sola (un `INSERT`) ya es atómica por sí misma y no necesita transacción.

Errores comunes:
Escribir `commit()` o `rollBack()` sin una transacción abierta: `PDOException: There is no active transaction`.
Abrir una transacción dentro de otra: `PDOException: There is already an active transaction` (PDO no admite transacciones anidadas; abre una en el nivel más alto y usa las funciones dentro de ella, o comprueba antes con `$pdo->inTransaction()`).
Atrapar la excepción, hacer `rollBack()` y **no** volver a lanzarla: el resto del programa cree que todo salió bien.
Dejar la transacción abierta (olvidar `commit`): los cambios se pierden al terminar el programa, y se bloquean tablas.
Hacer dentro de la transacción cosas lentas (llamar a una API externa, enviar un correo): mientras tanto, las tablas quedan bloqueadas para otros usuarios.
Creer que `rollBack` deshace también cosas que no son de la base de datos (un correo ya enviado, un archivo ya escrito).

Idea clave: una transacción (`beginTransaction`, `commit`, `rollBack`) hace que varias operaciones se cumplan todas o ninguna; se atrapa cualquier error, se deshace y se vuelve a lanzar.
''', [
 P("¿Qué se imprime?", CUENTAS + r'''
$pdo->beginTransaction();
$pdo->exec("UPDATE cuentas SET saldo = 0 WHERE id = 1");
$pdo->rollBack();
echo saldos($pdo);
''', "Ana=100 Luis=50", "Ana=0 Luis=50", "Ana=0 Luis=0"),
 F("Confirma la transacción cuando todo salió bien.", CUENTAS + r'''
$pdo->{{beginTransaction}}();
$pdo->exec("UPDATE cuentas SET saldo = saldo - 10 WHERE id = 1");
$pdo->exec("UPDATE cuentas SET saldo = saldo + 10 WHERE id = 2");
$pdo->{{commit}}();
echo saldos($pdo);
''', ["rollBack", "exec", "prepare"], "Ana=90 Luis=60"),
 O("Ordena la función transaccion: abre la transacción, ejecuta el trabajo (que debe correr dentro de ella), confirma y devuelve el resultado. Se prueba con un trabajo que dice si está dentro de una transacción y después se comprueba que la transacción quedó cerrada.", [
   r'function transaccion(PDO $conexion, callable $trabajo): mixed {', r'    $conexion->beginTransaction();',
   r'    $resultado = $trabajo($conexion);', r'    $conexion->commit();', r'    return $resultado;', r'}'], "dentro cerrada",
   antes=CUENTAS,
   despues=r'echo transaccion($pdo, fn(PDO $p) => $p->inTransaction() ? "dentro" : "fuera"), " ", $pdo->inTransaction() ? "abierta" : "cerrada";'),
 X("Este programa debería dejar los saldos intactos cuando falla algo a mitad de la transferencia, pero Ana pierde 30. Arréglalo usando una transacción (con rollBack en el catch).", CUENTAS + r'''
try {
    $pdo->exec("UPDATE cuentas SET saldo = saldo - 30 WHERE id = 1");
    throw new RuntimeException("falló");
    $pdo->exec("UPDATE cuentas SET saldo = saldo + 30 WHERE id = 2");
} catch (RuntimeException $e) {
    echo saldos($pdo);
}
''', CUENTAS + r'''
try {
    $pdo->beginTransaction();
    $pdo->exec("UPDATE cuentas SET saldo = saldo - 30 WHERE id = 1");
    throw new RuntimeException("falló");
    $pdo->exec("UPDATE cuentas SET saldo = saldo + 30 WHERE id = 2");
    $pdo->commit();
} catch (RuntimeException $e) {
    $pdo->rollBack();
    echo saldos($pdo);
}
''', [([], "Ana=100 Luis=50")], "Los cambios deben ser provisionales hasta que todo termine bien."),
 W("Reto: transferencias. Con la tabla cuentas (Ana 100, Luis 50), lee comandos hasta el final de la entrada con el formato «de a monto» (los nombres de los titulares). Cada transferencia es una transacción: si el titular de origen no tiene saldo suficiente (la base lo rechaza con el CHECK) o algún nombre no existe, se deshace y se muestra Rechazada; si sale bien, se muestra Hecha. Al final muestra los saldos con el formato Ana=X Luis=Y.", [
   CUENTAS + r'''
function idDe(PDO $pdo, string $titular): ?int {
    $st = $pdo->prepare("SELECT id FROM cuentas WHERE titular = ?");
    $st->execute([$titular]);
    $id = $st->fetchColumn();
    return $id === false ? null : (int) $id;
}
function transferir(PDO $pdo, string $de, string $a, float $monto): void {
    $idDe = idDe($pdo, $de);
    $idA = idDe($pdo, $a);
    if ($idDe === null || $idA === null) {
        throw new InvalidArgumentException("titular desconocido");
    }
    $pdo->beginTransaction();
    try {
        $st = $pdo->prepare("UPDATE cuentas SET saldo = saldo - ? WHERE id = ?");
        $st->execute([$monto, $idDe]);
        $st = $pdo->prepare("UPDATE cuentas SET saldo = saldo + ? WHERE id = ?");
        $st->execute([$monto, $idA]);
        $pdo->commit();
    } catch (Throwable $e) {
        $pdo->rollBack();
        throw $e;
    }
}
while (($linea = fgets(STDIN)) !== false) {
    [$de, $a, $monto] = explode(" ", trim($linea));
    try {
        transferir($pdo, $de, $a, (float) $monto);
        echo "Hecha\n";
    } catch (PDOException | InvalidArgumentException $e) {
        echo "Rechazada\n";
    }
}
echo saldos($pdo);
'''],
   [(["Ana Luis 30", "Luis Ana 500", "Ana Zoe 10", "Luis Ana 80"], "Hecha\nRechazada\nRechazada\nHecha\nAna=150 Luis=0"),
    (["Ana Luis 100"], "Hecha\nAna=0 Luis=150"), ([], "Ana=100 Luis=50")],
   "Cada transferencia abre su propia transacción y deshace todo si algo falla."),
], "Transacciones con `beginTransaction`, `commit` y `rollBack`, el problema de dos operaciones separadas, el patrón `try`/`catch` con `throw $e`, una función de utilidad con un callable, la sigla ACID, la restricción `CHECK` y los errores de transacciones inexistentes o anidadas.",
   "Excepciones (lección 47), funciones callable (lección 21), CRUD y `UPDATE` preparados (lección 54) y restricciones del curso de SQL.")

# ---------------------------------------------------------------- 57
REPO = r'''
final class Producto
{
    public function __construct(
        public readonly ?int $id,
        public readonly string $nombre,
        public readonly float $precio,
        public readonly int $stock,
    ) {
    }

    public function conStock(int $stock): self
    {
        return new self($this->id, $this->nombre, $this->precio, $stock);
    }
}

class ProductoNoEncontrado extends RuntimeException
{
}

interface ProductoRepositorio
{
    /** @return Producto[] */
    public function todos(): array;

    public function buscar(int $id): ?Producto;

    public function guardar(Producto $producto): Producto;

    public function borrar(int $id): bool;
}

class MemoriaProductoRepositorio implements ProductoRepositorio
{
    private array $productos = [];
    private int $siguienteId = 1;

    public function todos(): array
    {
        return array_values($this->productos);
    }

    public function buscar(int $id): ?Producto
    {
        return $this->productos[$id] ?? null;
    }

    public function guardar(Producto $producto): Producto
    {
        $id = $producto->id ?? $this->siguienteId++;
        $guardado = new Producto($id, $producto->nombre, $producto->precio, $producto->stock);
        $this->productos[$id] = $guardado;
        return $guardado;
    }

    public function borrar(int $id): bool
    {
        $existia = isset($this->productos[$id]);
        unset($this->productos[$id]);
        return $existia;
    }
}

class SqliteProductoRepositorio implements ProductoRepositorio
{
    public function __construct(private PDO $pdo)
    {
        $this->pdo->exec("CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            precio REAL NOT NULL,
            stock INTEGER NOT NULL
        )");
    }

    public function todos(): array
    {
        $filas = $this->pdo->query("SELECT id, nombre, precio, stock FROM productos ORDER BY id")->fetchAll(PDO::FETCH_ASSOC);
        return array_map([$this, "desdeFila"], $filas);
    }

    public function buscar(int $id): ?Producto
    {
        $st = $this->pdo->prepare("SELECT id, nombre, precio, stock FROM productos WHERE id = ?");
        $st->execute([$id]);
        $fila = $st->fetch(PDO::FETCH_ASSOC);
        return $fila === false ? null : $this->desdeFila($fila);
    }

    public function guardar(Producto $producto): Producto
    {
        if ($producto->id === null) {
            $st = $this->pdo->prepare("INSERT INTO productos (nombre, precio, stock) VALUES (?, ?, ?)");
            $st->execute([$producto->nombre, $producto->precio, $producto->stock]);
            return new Producto((int) $this->pdo->lastInsertId(), $producto->nombre, $producto->precio, $producto->stock);
        }
        $st = $this->pdo->prepare("UPDATE productos SET nombre = ?, precio = ?, stock = ? WHERE id = ?");
        $st->execute([$producto->nombre, $producto->precio, $producto->stock, $producto->id]);
        return $producto;
    }

    public function borrar(int $id): bool
    {
        $st = $this->pdo->prepare("DELETE FROM productos WHERE id = ?");
        $st->execute([$id]);
        return $st->rowCount() > 0;
    }

    private function desdeFila(array $fila): Producto
    {
        return new Producto((int) $fila["id"], $fila["nombre"], (float) $fila["precio"], (int) $fila["stock"]);
    }
}

class Inventario
{
    public function __construct(private ProductoRepositorio $repositorio)
    {
    }

    public function valorTotal(): float
    {
        $total = 0;
        foreach ($this->repositorio->todos() as $p) {
            $total += $p->precio * $p->stock;
        }
        return $total;
    }

    public function reponer(int $id, int $cantidad): Producto
    {
        $producto = $this->repositorio->buscar($id);
        if ($producto === null) {
            throw new ProductoNoEncontrado("No existe el producto $id");
        }
        return $this->repositorio->guardar($producto->conStock($producto->stock + $cantidad));
    }
}
'''.strip("\n")
USO57 = r'''
function probar(ProductoRepositorio $repo): string
{
    $repo->guardar(new Producto(null, "Teclado", 25.5, 40));
    $repo->guardar(new Producto(null, "Ratón", 12, 100));
    $inventario = new Inventario($repo);
    $reponido = $inventario->reponer(1, 10);
    $salida = $reponido->nombre . "=" . $reponido->stock . " valor=" . $inventario->valorTotal();
    try {
        $inventario->reponer(99, 1);
    } catch (ProductoNoEncontrado $e) {
        $salida .= " | " . $e->getMessage();
    }
    $repo->borrar(2);
    return $salida . " | quedan " . count($repo->todos());
}
echo probar(new MemoriaProductoRepositorio()), "\n";
echo probar(new SqliteProductoRepositorio(new PDO("sqlite::memory:"))), "\n";
'''.strip("\n")
ej(REPO + "\n" + USO57, "Teclado=50 valor=2475 | No existe el producto 99 | quedan 1\nTeclado=50 valor=2475 | No existe el producto 99 | quedan 1")

leccion(57, "El patrón repositorio", r'''
Hasta ahora, las consultas a la base de datos estaban mezcladas con el resto del programa: un `prepare` en medio de una página, un `UPDATE` dentro de un formulario. Funciona, pero cuando el proyecto crece aparecen problemas: el mismo `SELECT` copiado en varios lugares, imposibilidad de probar la lógica sin una base de datos de verdad, y un código que se enreda. El patrón repositorio (repository) separa **qué datos necesita** el programa de **cómo se guardan**.

Un repositorio es una clase (con su interfaz) que ofrece operaciones con el vocabulario del negocio: `buscar`, `guardar`, `borrar`, `todos`. Quien lo usa no sabe si por debajo hay SQLite, MySQL, un archivo o una lista en memoria. Es la aplicación directa de lo que viste en las lecciones 43 y 46: programar contra una interfaz.

Se necesitan tres piezas. Primero, una clase que represente los datos como un objeto, en vez de arreglos con claves de texto. Es un objeto inmutable (`readonly`): para «cambiar» un producto se crea uno nuevo (lección 41):

```
final class Producto
{
    public function __construct(
        public readonly ?int $id,
        public readonly string $nombre,
        public readonly float $precio,
        public readonly int $stock,
    ) {
    }

    public function conStock(int $stock): self
    {
        return new self($this->id, $this->nombre, $this->precio, $stock);
    }
}
```

El `id` puede ser `null`: un producto nuevo todavía no lo tiene, lo asigna la base al guardarlo. Segundo, la interfaz con el contrato de qué se puede hacer, expresado con objetos y sin una sola palabra de SQL:

```
interface ProductoRepositorio
{
    public function todos(): array;
    public function buscar(int $id): ?Producto;
    public function guardar(Producto $producto): Producto;
    public function borrar(int $id): bool;
}
```

Tercero, las implementaciones. La de SQLite traduce cada operación a consultas preparadas y convierte cada fila en un `Producto` (`desdeFila`):

```
class SqliteProductoRepositorio implements ProductoRepositorio
{
    public function __construct(private PDO $pdo) { /* crea la tabla si no existe */ }

    public function buscar(int $id): ?Producto
    {
        $st = $this->pdo->prepare("SELECT id, nombre, precio, stock FROM productos WHERE id = ?");
        $st->execute([$id]);
        $fila = $st->fetch(PDO::FETCH_ASSOC);
        return $fila === false ? null : $this->desdeFila($fila);
    }

    public function guardar(Producto $producto): Producto
    {
        if ($producto->id === null) {
            $st = $this->pdo->prepare("INSERT INTO productos (nombre, precio, stock) VALUES (?, ?, ?)");
            $st->execute([$producto->nombre, $producto->precio, $producto->stock]);
            return new Producto((int) $this->pdo->lastInsertId(), $producto->nombre, $producto->precio, $producto->stock);
        }
        $st = $this->pdo->prepare("UPDATE productos SET nombre = ?, precio = ?, stock = ? WHERE id = ?");
        $st->execute([$producto->nombre, $producto->precio, $producto->stock, $producto->id]);
        return $producto;
    }

    // ... todos(), borrar() y desdeFila() siguen la misma idea
}
```

`guardar` decide sola si inserta (cuando no hay `id`) o actualiza (cuando sí lo hay), y devuelve el producto ya con su `id`. Y una segunda implementación, que guarda todo en un arreglo dentro de la memoria (`MemoriaProductoRepositorio`), sin base de datos, con el mismo contrato:

```
class MemoriaProductoRepositorio implements ProductoRepositorio
{
    private array $productos = [];
    private int $siguienteId = 1;

    public function guardar(Producto $producto): Producto
    {
        $id = $producto->id ?? $this->siguienteId++;
        $guardado = new Producto($id, $producto->nombre, $producto->precio, $producto->stock);
        $this->productos[$id] = $guardado;
        return $guardado;
    }
    // ... el resto igual de corto
}
```

(El código completo de las dos clases, con todos los métodos, es el que se ejecutó para comprobar esta lección.)

Ahora viene la ganancia. La lógica del negocio vive en una clase aparte que **solo conoce la interfaz** y recibe el repositorio por el constructor (inyección de dependencias, lección 46):

```
class Inventario
{
    public function __construct(private ProductoRepositorio $repositorio)
    {
    }

    public function valorTotal(): float
    {
        $total = 0;
        foreach ($this->repositorio->todos() as $p) {
            $total += $p->precio * $p->stock;
        }
        return $total;
    }

    public function reponer(int $id, int $cantidad): Producto
    {
        $producto = $this->repositorio->buscar($id);
        if ($producto === null) {
            throw new ProductoNoEncontrado("No existe el producto $id");
        }
        return $this->repositorio->guardar($producto->conStock($producto->stock + $cantidad));
    }
}
```

Y para comprobar que las dos implementaciones se comportan igual, se ejecuta la **misma** función con cada una:

```
function probar(ProductoRepositorio $repo): string
{
    $repo->guardar(new Producto(null, "Teclado", 25.5, 40));
    $repo->guardar(new Producto(null, "Ratón", 12, 100));
    $inventario = new Inventario($repo);
    $reponido = $inventario->reponer(1, 10);
    $salida = $reponido->nombre . "=" . $reponido->stock . " valor=" . $inventario->valorTotal();
    try {
        $inventario->reponer(99, 1);
    } catch (ProductoNoEncontrado $e) {
        $salida .= " | " . $e->getMessage();
    }
    $repo->borrar(2);
    return $salida . " | quedan " . count($repo->todos());
}
echo probar(new MemoriaProductoRepositorio()), "\n";
echo probar(new SqliteProductoRepositorio(new PDO("sqlite::memory:"))), "\n";
```

Las dos líneas de salida son idénticas:

```
Teclado=50 valor=2475 | No existe el producto 99 | quedan 1
Teclado=50 valor=2475 | No existe el producto 99 | quedan 1
```

El teclado empezó con 40 unidades y se repusieron 10 (50), y el valor total es 50 × 25.5 + 100 × 12 = 1275 + 1200 = 2475. Lo importante es que el resultado es **exactamente el mismo** con el repositorio en memoria y con el de SQLite.

Eso es lo que da valor al patrón:
Se puede **probar** la lógica (`Inventario`) con el repositorio en memoria, rapidísimo y sin base de datos (lección 51)
Se puede **cambiar** de SQLite a MySQL escribiendo otra clase, sin tocar el negocio
El SQL está en **un solo lugar**, y cualquier cambio de la tabla se corrige ahí
El código que usa los datos habla en términos del negocio (`reponer`, `buscar`), no de filas y columnas

¿Cuándo vale la pena? En un proyecto con varias tablas, varias personas o pruebas automáticas, casi siempre. En un script de cincuenta líneas sería exagerado. Los frameworks grandes (Laravel, Symfony) traen sus propias versiones de esta idea, y ahora sabes qué hay detrás.

Errores comunes:
Que la interfaz devuelva arreglos con claves de la base de datos en vez de objetos del negocio: el resto del programa queda atado a la forma de la tabla.
Escribir lógica de negocio (calcular descuentos, validar reglas) dentro del repositorio: él solo guarda y recupera.
Que dos implementaciones se comporten distinto (por ejemplo, que una devuelva `null` y otra lance una excepción cuando no encuentra): el contrato debe ser claro.
Un repositorio «para todo» con cien métodos: mejor uno por concepto del negocio.
Olvidar convertir los tipos al leer filas (`(int)`, `(float)`) y trabajar con textos.

Idea clave: un repositorio oculta cómo se guardan los datos detrás de una interfaz con vocabulario del negocio; el código que contiene la lógica depende de la interfaz, por lo que se puede probar con una versión en memoria y cambiar de base de datos sin tocarlo.
''', [
 P("¿Qué se imprime?", REPO + r'''
$repo = new MemoriaProductoRepositorio();
$a = $repo->guardar(new Producto(null, "Pan", 2, 10));
$b = $repo->guardar(new Producto(null, "Té", 3, 5));
echo $a->id, $b->id, count($repo->todos()), var_export($repo->buscar(7), true);
''', "122NULL", "012NULL", "122false"),
 F("Haz que el servicio dependa de la interfaz, no de una clase concreta.", REPO + r'''
class Reporte
{
    public function __construct(private {{ProductoRepositorio}} $repo) {}
    public function cantidad(): int
    {
        return count($this->{{repo}}->todos());
    }
}
$r = new Reporte(new MemoriaProductoRepositorio());
echo $r->cantidad();
''', ["SqliteProductoRepositorio", "Producto", "repositorio"], "0"),
 O("Ordena el programa: crea el repositorio, guarda un producto de 10 unidades y muestra su stock después de reponer 5 con el servicio Inventario.", [
   r'$repo = new MemoriaProductoRepositorio();', r'$p = $repo->guardar(new Producto(null, "Pan", 2, 10));',
   r'echo (new Inventario($repo))->reponer($p->id, 5)->stock;'], "15", antes=REPO),
 X("Este programa debería mostrar el mensaje de error cuando se repone un producto que no existe, pero el programa termina con una excepción sin atrapar. Arréglalo.", REPO + r'''
$inventario = new Inventario(new MemoriaProductoRepositorio());
echo $inventario->reponer(5, 10)->stock;
''', REPO + r'''
$inventario = new Inventario(new MemoriaProductoRepositorio());
try {
    echo $inventario->reponer(5, 10)->stock;
} catch (ProductoNoEncontrado $e) {
    echo $e->getMessage();
}
''', [([], "No existe el producto 5")], "El servicio lanza una excepción propia cuando no encuentra el producto."),
 W("Reto: inventario con repositorio. Con las clases de la lección (Producto, Inventario y MemoriaProductoRepositorio), lee comandos hasta el final de la entrada: «nuevo nombre precio stock» guarda un producto y muestra Guardado id N; «reponer id cantidad» muestra el producto con el formato nombre=stock, o el mensaje de error si no existe; «borrar id» muestra Borrado o No existe; y «valor» muestra el valor total del inventario.", [
   REPO + r'''
$repo = new MemoriaProductoRepositorio();
$inventario = new Inventario($repo);
while (($linea = fgets(STDIN)) !== false) {
    $p = explode(" ", trim($linea));
    switch ($p[0]) {
        case "nuevo":
            $guardado = $repo->guardar(new Producto(null, $p[1], (float) $p[2], (int) $p[3]));
            echo "Guardado id ", $guardado->id, "\n";
            break;
        case "reponer":
            try {
                $r = $inventario->reponer((int) $p[1], (int) $p[2]);
                echo $r->nombre, "=", $r->stock, "\n";
            } catch (ProductoNoEncontrado $e) {
                echo $e->getMessage(), "\n";
            }
            break;
        case "borrar":
            echo $repo->borrar((int) $p[1]) ? "Borrado" : "No existe", "\n";
            break;
        case "valor":
            echo $inventario->valorTotal(), "\n";
            break;
    }
}
'''],
   [(["nuevo Pan 2 10", "nuevo Té 3 5", "reponer 1 5", "reponer 9 1", "valor", "borrar 2", "borrar 2", "valor"],
     "Guardado id 1\nGuardado id 2\nPan=15\nNo existe el producto 9\n45\nBorrado\nNo existe\n30"),
    (["valor"], "0")],
   "El programa solo habla con la interfaz del repositorio y con Inventario."),
], "El patrón repositorio: un objeto de datos inmutable (`readonly`), una interfaz con vocabulario del negocio, implementaciones en memoria y en SQLite, un servicio que depende de la interfaz e inyección de dependencias, probar la misma lógica con ambas implementaciones y cuándo conviene el patrón.",
   "Interfaces y polimorfismo (lecciones 43 y 46), `readonly` (lección 41), CRUD con PDO (lección 54) y pruebas (lección 51).")
