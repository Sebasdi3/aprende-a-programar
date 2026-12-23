"""Bloque L — APIs (lecciones 61 a 63). La API se prueba con peticiones HTTP reales a `php -S`."""
import json, re
import comun as _comun
from comun import *

ARCH_POR_LECCION = {}


def incrustar(texto, archivos):
    for nombre, contenido in archivos.items():
        texto = texto.replace(f"@@{nombre}@@", contenido.strip("\n"))
    assert "@@" not in texto, re.findall(r"@@[^@]+@@", texto)
    return texto


def leccion(n, titulo, teoria, ejercicios, ensena, retoma):
    _comun.leccion(n, titulo, incrustar(teoria, ARCH_POR_LECCION.get(n, {})), ejercicios, ensena, retoma)


def es_json(esperado, estado=200):
    return lambda r: r.estado == estado and json.loads(r.cuerpo) == esperado


# ---------------------------------------------------------------- 61
API = '''<?php

declare(strict_types=1);

header("Content-Type: application/json; charset=utf-8");

function responder(int $codigo, mixed $datos = null): never
{
    http_response_code($codigo);
    if ($datos !== null) {
        echo json_encode($datos, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    }
    exit;
}

function pdo(): PDO
{
    static $pdo = null;
    if ($pdo === null) {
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
    }
    return $pdo;
}

function cuerpoJson(): array
{
    try {
        $datos = json_decode(file_get_contents("php://input"), true, 512, JSON_THROW_ON_ERROR);
    } catch (JsonException) {
        responder(400, ["error" => "JSON inválido"]);
    }
    if (!is_array($datos)) {
        responder(400, ["error" => "Se esperaba un objeto JSON"]);
    }
    return $datos;
}

function validar(array $d): array
{
    $errores = [];
    if (!isset($d["nombre"]) || !is_string($d["nombre"]) || trim($d["nombre"]) === "") {
        $errores["nombre"] = "Obligatorio";
    }
    if (!isset($d["precio"]) || !is_numeric($d["precio"]) || $d["precio"] < 0) {
        $errores["precio"] = "Debe ser un número mayor o igual a 0";
    }
    if (isset($d["stock"]) && (!is_int($d["stock"]) || $d["stock"] < 0)) {
        $errores["stock"] = "Debe ser un entero mayor o igual a 0";
    }
    return $errores;
}

function buscar(int $id): ?array
{
    $st = pdo()->prepare("SELECT id, nombre, precio, stock FROM productos WHERE id = ?");
    $st->execute([$id]);
    return $st->fetch() ?: null;
}

$metodo = $_SERVER["REQUEST_METHOD"];
$id = isset($_GET["id"]) ? (int) $_GET["id"] : null;

if ($id === null) {
    if ($metodo === "GET") {
        $pagina = max(1, (int) ($_GET["pagina"] ?? 1));
        $porPagina = min(50, max(1, (int) ($_GET["por_pagina"] ?? 10)));
        $st = pdo()->prepare("SELECT id, nombre, precio, stock FROM productos ORDER BY id LIMIT :n OFFSET :o");
        $st->bindValue(":n", $porPagina, PDO::PARAM_INT);
        $st->bindValue(":o", ($pagina - 1) * $porPagina, PDO::PARAM_INT);
        $st->execute();
        $total = (int) pdo()->query("SELECT COUNT(*) FROM productos")->fetchColumn();
        responder(200, ["datos" => $st->fetchAll(), "total" => $total, "pagina" => $pagina]);
    }
    if ($metodo === "POST") {
        $d = cuerpoJson();
        $errores = validar($d);
        if ($errores) {
            responder(422, ["error" => "Datos inválidos", "campos" => $errores]);
        }
        $st = pdo()->prepare("INSERT INTO productos (nombre, precio, stock) VALUES (?, ?, ?)");
        $st->execute([trim($d["nombre"]), (float) $d["precio"], $d["stock"] ?? 0]);
        $nuevo = buscar((int) pdo()->lastInsertId());
        header("Location: api.php?id=" . $nuevo["id"]);
        responder(201, $nuevo);
    }
    header("Allow: GET, POST");
    responder(405, ["error" => "Método no permitido"]);
}

$producto = buscar($id);
if ($producto === null) {
    responder(404, ["error" => "No existe"]);
}
switch ($metodo) {
    case "GET":
        responder(200, $producto);
    case "PUT":
        $d = cuerpoJson();
        $errores = validar($d);
        if ($errores) {
            responder(422, ["error" => "Datos inválidos", "campos" => $errores]);
        }
        $st = pdo()->prepare("UPDATE productos SET nombre = ?, precio = ?, stock = ? WHERE id = ?");
        $st->execute([trim($d["nombre"]), (float) $d["precio"], $d["stock"] ?? 0, $id]);
        responder(200, buscar($id));
    case "DELETE":
        pdo()->prepare("DELETE FROM productos WHERE id = ?")->execute([$id]);
        responder(204);
    default:
        header("Allow: GET, PUT, DELETE");
        responder(405, ["error" => "Método no permitido"]);
}
'''
ARCH_POR_LECCION[61] = {"api.php": API}
J = {"Content-Type": "application/json"}
ej_web({"api.php": API},
       [("GET", "/api.php"),
        ("POST", "/api.php", '{"nombre":"Teclado","precio":25.5,"stock":40}', J),
        ("POST", "/api.php", '{"nombre":"Ratón","precio":12}', J),
        ("POST", "/api.php", "{mal", J),
        ("POST", "/api.php", "5", J),
        ("POST", "/api.php", '{"nombre":"","precio":-1}', J),
        ("GET", "/api.php?id=1"),
        ("GET", "/api.php?id=99"),
        ("PUT", "/api.php?id=1", '{"nombre":"Teclado mecánico","precio":30,"stock":35}', J),
        ("PUT", "/api.php?id=1", '{"nombre":"x","precio":"abc"}', J),
        ("GET", "/api.php?pagina=2&por_pagina=1"),
        ("DELETE", "/api.php?id=2"),
        ("DELETE", "/api.php?id=2"),
        ("PATCH", "/api.php?id=1", "{}", J),
        ("GET", "/api.php?pagina=-3&por_pagina=1000")],
       [es_json({"datos": [], "total": 0, "pagina": 1}),
        lambda r: r.estado == 201 and r.cabeceras["location"] == ["api.php?id=1"] and json.loads(r.cuerpo) == {"id": 1, "nombre": "Teclado", "precio": 25.5, "stock": 40}
                  and r.cabeceras["content-type"] == ["application/json; charset=utf-8"],
        es_json({"id": 2, "nombre": "Ratón", "precio": 12, "stock": 0}, 201),
        es_json({"error": "JSON inválido"}, 400),
        es_json({"error": "Se esperaba un objeto JSON"}, 400),
        es_json({"error": "Datos inválidos", "campos": {"nombre": "Obligatorio", "precio": "Debe ser un número mayor o igual a 0"}}, 422),
        es_json({"id": 1, "nombre": "Teclado", "precio": 25.5, "stock": 40}),
        es_json({"error": "No existe"}, 404),
        es_json({"id": 1, "nombre": "Teclado mecánico", "precio": 30, "stock": 35}),
        es_json({"error": "Datos inválidos", "campos": {"precio": "Debe ser un número mayor o igual a 0"}}, 422),
        es_json({"datos": [{"id": 2, "nombre": "Ratón", "precio": 12, "stock": 0}], "total": 2, "pagina": 2}),
        lambda r: r.estado == 204 and r.cuerpo == "",
        es_json({"error": "No existe"}, 404),
        lambda r: r.estado == 405 and r.cabeceras["allow"] == ["GET, PUT, DELETE"],
        lambda r: r.estado == 200 and json.loads(r.cuerpo)["pagina"] == 1 and len(json.loads(r.cuerpo)["datos"]) == 1])
ej(r'''
echo json_encode(["datos" => [], "total" => 0]), " ", json_encode(["id" => 1, "precio" => 30.0, "ok" => true, "x" => null]), " ", json_encode(30.0, JSON_PRESERVE_ZERO_FRACTION), "\n";
echo json_encode(["error" => "Datos inválidos", "campos" => ["nombre" => "Obligatorio"]], JSON_UNESCAPED_UNICODE), "\n";
try {
    json_decode("{mal", true, 512, JSON_THROW_ON_ERROR);
} catch (JsonException) {
    echo "JSON inválido\n";
}
var_dump(is_numeric("12.5"), is_numeric("abc"), is_numeric(""), is_int("5"), 30.0 == 30);
''', '{"datos":[],"total":0} {"id":1,"precio":30,"ok":true,"x":null} 30.0\n{"error":"Datos inválidos","campos":{"nombre":"Obligatorio"}}\nJSON inválido\nbool(true)\nbool(false)\nbool(false)\nbool(false)\nbool(true)')

leccion(61, "Una API con JSON", r'''
Hasta ahora, tus páginas generaban HTML para que lo viera una persona en un navegador. Pero hoy casi todo programa «conversa» con otros: la aplicación del teléfono pide datos a un servidor, una página los pide con JavaScript sin recargarse, otro sistema consulta tu inventario. Esos programas no necesitan HTML con colores, necesitan **datos**. Una API (interfaz de programación de aplicaciones) web es un servidor que responde a peticiones HTTP con datos, casi siempre en JSON.

Todo lo que has aprendido se reutiliza: leer el método (`GET`, `POST`, `PUT`, `DELETE`), leer datos de entrada, validar, usar la base de datos con consultas preparadas, y responder con un código de estado y un cuerpo. Las diferencias son tres:
La respuesta es JSON, con la cabecera `Content-Type: application/json`, en vez de HTML
Los datos de entrada también suelen llegar como JSON en el **cuerpo** de la petición (no como un formulario), y se leen con `file_get_contents("php://input")`
Los códigos de estado HTTP importan mucho más, porque son la forma de decirle al programa que llama qué pasó

Los métodos HTTP y lo que significan en una API de productos:
`GET` leer (nunca modifica). `GET /productos` lista, `GET /productos/1` uno
`POST` crear algo nuevo. Responde `201 Created` y, por convención, con la cabecera `Location` hacia lo creado
`PUT` reemplazar o actualizar algo que ya existe
`DELETE` borrar. Responde `204 No Content` (éxito sin cuerpo)
Y los códigos que más usarás: `200` bien, `201` creado, `204` bien y sin contenido, `400` petición mal hecha (por ejemplo, JSON roto), `401` falta identificarse, `403` prohibido, `404` no existe, `405` método no permitido (con la cabecera `Allow` diciendo cuáles sí), `422` el JSON es válido pero los datos no cumplen las reglas, `429` demasiadas peticiones y `500` fallo del servidor.

Veamos una API completa y pequeña de productos, en un solo archivo, `api.php`, con SQLite (lecciones 52 a 54). La probamos con un servidor real, y a continuación tienes exactamente el archivo que se ejecutó:

```
@@api.php@@
```

Los puntos importantes del código:
`responder($codigo, $datos)` es la única salida: pone el código, escribe el JSON y termina el programa (`never` indica que la función nunca regresa). Así ninguna rama «se olvida» de terminar
`cuerpoJson()` lee el cuerpo y lo decodifica con `JSON_THROW_ON_ERROR`; si el JSON está roto responde `400`, y si no es un objeto (por ejemplo, el número `5`), también `400`. Fíjate en `catch (JsonException)` sin variable (se permite desde PHP 8.0 cuando no la necesitas)
`validar()` devuelve un arreglo de errores por campo, y si hay alguno, la respuesta es `422` con la lista de campos, para que quien llama sepa qué corregir
Paginación en la lista: `pagina` y `por_pagina` se limitan (mínimo 1, máximo 50) para que nadie pida un millón de filas
Rutas: con `?id=` se trabaja con un producto, sin `id` con la colección. Un método no soportado responde `405` con `Allow`. Una API más ordenada usa direcciones como `/productos/1` (lección 63)

Probado contra el servidor real, en este orden:
`GET api.php` → `200` con `{"datos":[],"total":0,"pagina":1}`
`POST` con `{"nombre":"Teclado","precio":25.5,"stock":40}` → `201`, cabecera `Location: api.php?id=1` y el producto creado con su `id`
`POST` con `{"nombre":"Ratón","precio":12}` → `201` (el stock queda en 0)
`POST` con `{mal` → `400 {"error":"JSON inválido"}`; con `5` → `400 {"error":"Se esperaba un objeto JSON"}`
`POST` con `{"nombre":"","precio":-1}` → `422` con `{"error":"Datos inválidos","campos":{"nombre":"Obligatorio","precio":"Debe ser un número mayor o igual a 0"}}`
`GET ?id=1` → `200`; `GET ?id=99` → `404 {"error":"No existe"}`
`PUT ?id=1` con el producto actualizado → `200` con el producto nuevo; `PUT` con un precio `"abc"` → `422`
`GET ?pagina=2&por_pagina=1` → solo el segundo producto, con `"total":2`
`DELETE ?id=2` → `204` y cuerpo vacío; repetirlo → `404`
`PATCH ?id=1` → `405` con `Allow: GET, PUT, DELETE`

Buenas prácticas de diseño de una API:
Usa siempre los mismos nombres y la misma forma para los errores (`{"error": "..."}`), y mensajes que ayuden a quien programa del otro lado
No inventes códigos: usa los estándar. `200` con un `{"error": ...}` dentro es de las peores confusiones
Valida **todo** (la API recibe lo que cualquiera quiera enviar), consulta la base con consultas preparadas y no muestres errores internos
Si la API la usan páginas de otros sitios desde el navegador, hay que permitirlo con cabeceras CORS (`Access-Control-Allow-Origin`, y responder a las peticiones `OPTIONS`). Es un tema aparte; no actives `*` si la API usa cookies o datos privados
Una API que guarda datos privados necesita saber quién llama: normalmente con una clave o token en la cabecera `Authorization: Bearer ...`, que se revisa en cada petición, o con sesiones. Los tokens se tratan como contraseñas
Pon un número de versión en las direcciones (`/api/v1/...`) para poder cambiar la API sin romper a quienes ya la usan

Detalles de JSON con PHP: `json_encode(30.0)` escribe `30` (el `.0` se pierde; con la bandera `JSON_PRESERVE_ZERO_FRACTION` escribe `30.0`; para quien lee el JSON son el mismo número), y `null` y «ausente» son cosas distintas; `is_numeric` acepta números en texto (`"12.5"`) y rechaza el texto vacío, mientras que `is_int("5")` es falso (un texto no es un entero, aunque parezca): por eso `stock` se valida con `is_int`, para exigir un número y no un texto.

Errores comunes:
Responder `200` siempre, con el error en el cuerpo.
Olvidar `exit` después de responder, y que el programa siga escribiendo más cosas al JSON (y lo rompa).
Mezclar HTML, avisos de PHP o espacios sobrantes con el JSON: un solo carácter extra deja la respuesta inválida. Por eso los archivos de una API no tienen etiqueta de cierre `?>` y no escriben nada antes del JSON.
Aceptar `POST` sin comprobar que el cuerpo sea JSON válido.
Dejar al cliente adivinar: devuelve en el `POST` el recurso creado, con su `id`.
Confiar en que el campo llegue con el tipo correcto (`"stock": "5"` en vez de `5`).

Idea clave: una API responde con datos (JSON) y con el código de estado correcto; lee el cuerpo con `php://input`, valida todo, usa consultas preparadas y devuelve errores claros y uniformes.
''', [
 P("¿Qué se imprime?", r'''
echo json_encode(["datos" => [], "total" => 0]);
''', '{"datos":[],"total":0}', '{"datos":{},"total":0}', '["datos","total"]'),
 F("Devuelve el código HTTP que corresponde a cada resultado.", r'''
function codigoPara(string $resultado): int {
    return match ($resultado) {
        "creado" => {{201}},
        "borrado" => {{204}},
        "no existe" => {{404}},
        default => 200,
    };
}
echo codigoPara("creado"), codigoPara("borrado"), codigoPara("no existe");
''', ["200", "400", "500"], "201204404"),
 O("Ordena el programa: decodifica el JSON de un producto, ponle stock 0 si no lo trae y vuelve a convertirlo a JSON.", [
   r'''$texto = '{"nombre":"Pan","precio":2}';''', r'$d = json_decode($texto, true);', r'$d["stock"] ??= 0;', r'echo json_encode($d);'],
   '{"nombre":"Pan","precio":2,"stock":0}'),
 X("Esta función debería devolver el código y el producto cuando se crea algo, pero responde 200 (que significa «bien», no «creado»). Arréglala.", r'''
function respuestaCrear(array $nuevo): array {
    return [200, $nuevo];
}
[$codigo, $cuerpo] = respuestaCrear(["id" => 1]);
echo $codigo, " ", json_encode($cuerpo);
''', r'''
function respuestaCrear(array $nuevo): array {
    return [201, $nuevo];
}
[$codigo, $cuerpo] = respuestaCrear(["id" => 1]);
echo $codigo, " ", json_encode($cuerpo);
''', [([], '201 {"id":1}')], "El código de «recurso creado» es otro."),
 W("Reto: validación de una API. Lee una línea con un JSON de producto (por ejemplo {\"nombre\":\"Pan\",\"precio\":2}). Si el JSON está roto muestra: 400 JSON inválido. Si no es un objeto: 400 Se esperaba un objeto JSON. Si faltan o fallan campos, muestra 422 seguido del JSON de errores por campo (nombre: Obligatorio si falta o está vacío; precio: Debe ser un número mayor o igual a 0; stock: Debe ser un entero mayor o igual a 0, solo si viene). Si todo está bien muestra 200 ok.", [
   r'''
$linea = trim(fgets(STDIN));
try {
    $d = json_decode($linea, true, 512, JSON_THROW_ON_ERROR);
} catch (JsonException) {
    exit("400 JSON inválido");
}
if (!is_array($d) || array_is_list($d) && $d !== []) {
    exit("400 Se esperaba un objeto JSON");
}
$errores = [];
if (!isset($d["nombre"]) || !is_string($d["nombre"]) || trim($d["nombre"]) === "") {
    $errores["nombre"] = "Obligatorio";
}
if (!isset($d["precio"]) || !is_numeric($d["precio"]) || $d["precio"] < 0) {
    $errores["precio"] = "Debe ser un número mayor o igual a 0";
}
if (isset($d["stock"]) && (!is_int($d["stock"]) || $d["stock"] < 0)) {
    $errores["stock"] = "Debe ser un entero mayor o igual a 0";
}
echo $errores ? "422 " . json_encode($errores, JSON_UNESCAPED_UNICODE) : "200 ok";
'''],
   [(['{"nombre":"Pan","precio":2}'], "200 ok"), (["{mal"], "400 JSON inválido"), (["5"], "400 Se esperaba un objeto JSON"),
    (['{"nombre":" ","precio":-1}'], '422 {"nombre":"Obligatorio","precio":"Debe ser un número mayor o igual a 0"}'),
    (['{"nombre":"Té","precio":"3.5","stock":"5"}'], '422 {"stock":"Debe ser un entero mayor o igual a 0"}'),
    (['[1,2]'], "400 Se esperaba un objeto JSON")],
   "Decodifica con JSON_THROW_ON_ERROR, junta los errores en un arreglo y decide al final."),
], "Qué es una API web, los métodos `GET`, `POST`, `PUT`, `DELETE` y los códigos `200`, `201`, `204`, `400`, `401`, `403`, `404`, `405` (con `Allow`), `422`, `429` y `500`, leer el cuerpo con `php://input`, `JSON_THROW_ON_ERROR`, una función única `responder`, validación con errores por campo, paginación acotada, la cabecera `Location` y buenas prácticas (formato de errores, versiones, CORS, tokens).",
   "JSON (lección 29), cabeceras y códigos de estado (lección 35), PDO y CRUD (lecciones 52 a 54) y excepciones (lección 47).")

# ---------------------------------------------------------------- 62
SERVIDOR62 = {
    "api.php": API,
    "lento.php": '<?php\nsleep(2);\necho "tarde";',
    "fallo.php": '<?php\nhttp_response_code(500);\necho json_encode(["error" => "boom"]);',
    "privado.php": '<?php\nif (($_SERVER["HTTP_AUTHORIZATION"] ?? "") !== "Bearer secreto") {\n    http_response_code(401);\n    exit(json_encode(["error" => "No autorizado"]));\n}\necho json_encode(["ok" => true]);',
    "limite.php": '<?php\n$f = __DIR__ . "/contador.txt";\n$n = (int) @file_get_contents($f) + 1;\nfile_put_contents($f, (string) $n);\nif ($n <= 2) {\n    http_response_code(429);\n    header("Retry-After: 0");\n    exit(json_encode(["error" => "demasiadas peticiones"]));\n}\necho json_encode(["intento" => $n]);',
}
LLAMAR = r'''
function llamar(string $metodo, string $url, ?array $cuerpo = null, array $cabeceras = [], int $timeout = 5): array
{
    $ch = curl_init($url);
    $opciones = [
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_CUSTOMREQUEST => $metodo,
        CURLOPT_TIMEOUT => $timeout,
    ];
    if ($cuerpo !== null) {
        $opciones[CURLOPT_POSTFIELDS] = json_encode($cuerpo);
        $cabeceras[] = "Content-Type: application/json";
    }
    $opciones[CURLOPT_HTTPHEADER] = $cabeceras;
    curl_setopt_array($ch, $opciones);
    $respuesta = curl_exec($ch);
    if ($respuesta === false) {
        $error = curl_error($ch);
        curl_close($ch);
        throw new RuntimeException("Error de red: " . $error);
    }
    $codigo = curl_getinfo($ch, CURLINFO_HTTP_CODE);
    curl_close($ch);
    return [$codigo, $respuesta === "" ? null : json_decode($respuesta, true)];
}
'''.strip("\n")
BASE = "http://localhost:8000"
EJ62 = LLAMAR + r'''
$base = "http://localhost:8000";
[$codigo, $datos] = llamar("POST", $base . "/api.php", ["nombre" => "Té", "precio" => 3.5, "stock" => 7]);
echo $codigo, " ", $datos["id"], " ", $datos["nombre"], "\n";
[$codigo, $datos] = llamar("GET", $base . "/api.php?id=1");
echo $codigo, " ", $datos["precio"], "\n";
[$codigo, $datos] = llamar("GET", $base . "/api.php?id=99");
echo $codigo, " ", $datos["error"], "\n";
[$codigo, $datos] = llamar("POST", $base . "/api.php", ["nombre" => ""]);
echo $codigo, " ", implode(",", array_keys($datos["campos"])), "\n";
[$codigo, $datos] = llamar("DELETE", $base . "/api.php?id=1");
echo $codigo, " ", var_export($datos, true), "\n";
[$codigo, $datos] = llamar("GET", $base . "/privado.php");
echo $codigo, " ", $datos["error"], "\n";
[$codigo, $datos] = llamar("GET", $base . "/privado.php", null, ["Authorization: Bearer secreto"]);
echo $codigo, " ", var_export($datos["ok"], true), "\n";
[$codigo, $datos] = llamar("GET", $base . "/fallo.php");
echo $codigo, " ", $datos["error"], "\n";
'''
ej_cliente(SERVIDOR62, EJ62.replace(BASE, "{URL}"),
           "201 1 Té\n200 3.5\n404 No existe\n422 nombre,precio\n204 NULL\n401 No autorizado\n200 true\n500 boom")
EJ62B = LLAMAR + r'''
try {
    llamar("GET", "http://localhost:8000/lento.php", timeout: 1);
} catch (RuntimeException $e) {
    echo str_contains($e->getMessage(), "Operation timed out") ? "se agotó el tiempo" : $e->getMessage(), "\n";
}
try {
    llamar("GET", "http://127.0.0.1:1/nada");
} catch (RuntimeException $e) {
    echo str_contains($e->getMessage(), "Failed to connect") ? "no se pudo conectar" : $e->getMessage(), "\n";
}
function conReintentos(callable $f, int $maximo = 4): array
{
    for ($intento = 1; ; $intento++) {
        [$codigo, $datos] = $f();
        $esperable = $codigo === 429 || $codigo >= 500;
        if (!$esperable || $intento >= $maximo) {
            return [$codigo, $datos, $intento];
        }
        usleep(10000 * $intento);
    }
}
[$codigo, $datos, $intentos] = conReintentos(fn() => llamar("GET", "http://localhost:8000/limite.php"));
echo $codigo, " ", $datos["intento"], " tras ", $intentos, " intentos\n";
$ctx = stream_context_create(["http" => ["method" => "GET", "timeout" => 5, "ignore_errors" => true]]);
$texto = file_get_contents("http://localhost:8000/api.php?id=99", false, $ctx);
echo $http_response_header[0], " ", $texto;
'''
ej_cliente(SERVIDOR62, EJ62B.replace("http://localhost:8000", "{URL}"),
           "se agotó el tiempo\nno se pudo conectar\n200 3 tras 3 intentos\nHTTP/1.1 404 Not Found {\"error\":\"No existe\"}")

ARCH_POR_LECCION[62] = {"LLAMAR": LLAMAR}
leccion(62, "Consumir APIs con cURL", r'''
En la lección anterior fuiste el **servidor**: recibiste peticiones y respondiste. Ahora eres el **cliente**: tu programa PHP llama a la API de otro (un servicio de pagos, el clima, otro sistema de tu empresa) y usa lo que responde. La herramienta clásica de PHP para eso es cURL, una extensión que habla HTTP.

El esqueleto de una petición con cURL tiene cuatro pasos: `curl_init($url)` crea la petición, `curl_setopt_array` configura (método, cuerpo, cabeceras, tiempo máximo), `curl_exec` la ejecuta y devuelve el cuerpo (o `false` si falló), y `curl_getinfo` da datos como el código de estado. Como se repite siempre, se guarda en **una** función propia, que es donde se cuida lo importante:

```
@@LLAMAR@@
```

Lo que debe tener siempre una llamada a una API de otros:
`CURLOPT_RETURNTRANSFER => true`: devolver el cuerpo como texto en vez de imprimirlo
`CURLOPT_TIMEOUT`: un **tiempo máximo**. Sin él, si el otro servidor se cuelga, tu programa se queda esperando para siempre (y con él, la persona que visita tu página)
`json_encode` para el cuerpo y la cabecera `Content-Type: application/json`
La distinción entre dos tipos de fallo: **de red** (no se pudo conectar, se agotó el tiempo: `curl_exec` devuelve `false`) y **de aplicación** (el servidor respondió, pero con un `404` o `500`: `curl_exec` funciona y el error está en el código de estado). Esta función convierte los primeros en una excepción y deja los segundos como un código para que quien la llama decida

Con la API de la lección anterior (corriendo en `http://localhost:8000`), así se usa. Estos son los resultados reales:

```
$base = "http://localhost:8000";
[$codigo, $datos] = llamar("POST", $base . "/api.php", ["nombre" => "Té", "precio" => 3.5, "stock" => 7]);
echo $codigo, " ", $datos["id"], " ", $datos["nombre"], "\n";
[$codigo, $datos] = llamar("GET", $base . "/api.php?id=99");
echo $codigo, " ", $datos["error"], "\n";
[$codigo, $datos] = llamar("DELETE", $base . "/api.php?id=1");
echo $codigo, " ", var_export($datos, true), "\n";
```

Salida:

```
201 1 Té
404 No existe
204 NULL
```

Las llamadas continuaron así: `GET ?id=1` dio `200` con el precio `3.5`; un `POST` con datos inválidos dio `422` y los campos con error (`nombre,precio`); un servicio privado respondió `401 No autorizado` sin credenciales; y un `500` dio `{"error":"boom"}`, que la función entrega sin lanzar nada, porque llegó una respuesta válida.

Autenticación. Las APIs que no son públicas piden identificarte, casi siempre con una clave (token) en la cabecera `Authorization: Bearer ...`. Se pasa en el arreglo de cabeceras: `llamar("GET", $base . "/privado.php", null, ["Authorization: Bearer secreto"])` respondió `200` con `{"ok":true}`, mientras que sin la cabecera respondió `401`. Las claves de APIs son contraseñas: nunca las escribas en el código ni en Git, y léelas de variables de entorno (`getenv("API_CLAVE")`) o de un archivo de configuración fuera del repositorio.

Los fallos de red existen, y hay que planearlos:

```
try {
    llamar("GET", "http://localhost:8000/lento.php", timeout: 1);
} catch (RuntimeException $e) {
    // «Operation timed out after ... milliseconds»: se agotó el tiempo
}
try {
    llamar("GET", "http://127.0.0.1:1/nada");
} catch (RuntimeException $e) {
    // «Failed to connect to 127.0.0.1 port 1 ...»: no se pudo conectar
}
```

El primero esperaba una página que tarda 2 segundos con un máximo de 1, y falló por tiempo; el segundo apuntaba a un puerto donde no hay servidor, y falló al conectar. Tu programa debe poder seguir adelante (mostrar un mensaje, usar datos guardados) cuando el servicio de otros falla.

Reintentos. Algunos fallos son pasajeros: `429` (demasiadas peticiones), `500`, `503` o un corte de red. Reintentar unas pocas veces, **esperando un poco más cada vez**, suele funcionar. Pero solo para esos casos: un `404` o un `422` fallarán igual todas las veces.

```
function conReintentos(callable $f, int $maximo = 4): array
{
    for ($intento = 1; ; $intento++) {
        [$codigo, $datos] = $f();
        $esperable = $codigo === 429 || $codigo >= 500;
        if (!$esperable || $intento >= $maximo) {
            return [$codigo, $datos, $intento];
        }
        usleep(10000 * $intento);
    }
}
```

Con un servicio que responde `429` las dos primeras veces y `200` la tercera, esta función devolvió `200` con el intento `3`, «tras 3 intentos». Fíjate en los dos topes: un máximo de intentos (si no, sería un ciclo infinito) y una espera creciente (si miles de clientes reintentaran todos de inmediato, empeorarían el problema).

Una alternativa sin cURL: para peticiones simples, `file_get_contents` con un contexto también habla HTTP, y deja el estado en la variable especial `$http_response_header`:

```
$ctx = stream_context_create(["http" => ["method" => "GET", "timeout" => 5, "ignore_errors" => true]]);
$texto = file_get_contents("http://localhost:8000/api.php?id=99", false, $ctx);
echo $http_response_header[0], " ", $texto;
```

Muestra `HTTP/1.1 404 Not Found {"error":"No existe"}`. `ignore_errors` hace que los códigos de error no devuelvan `false`. Es práctico para casos mínimos; para el resto, cURL (o una biblioteca como Guzzle, que se instala con Composer y encapsula todo esto) ofrece mucho más control.

Reglas de oro al consumir APIs:
Siempre un tiempo máximo.
Nunca desactives la verificación de certificados (`CURLOPT_SSL_VERIFYPEER => false`) para «arreglar» un error: deja la conexión abierta a espías. Si falla, el problema está en el certificado o en la configuración del servidor
No confíes en la respuesta: valida lo que recibes (puede faltar un campo, venir como `null` o cambiar de formato) igual que lo que recibe tu propio servidor
Respeta los límites del servicio (cuántas peticiones por minuto)
No guardes ni muestres claves en los mensajes de error
Aísla las llamadas en una clase y recibe la «forma de llamar» desde afuera (inyección, lección 46): así se prueba el resto sin internet

Errores comunes:
No comprobar el valor `false` de `curl_exec` (y seguir con un cuerpo que no existe).
Tratar un `404` o un `500` como si fueran éxito, o tratar un fallo de red como si fuera un código.
Reintentar sin tope ni espera.
Olvidar `Content-Type: application/json` al enviar JSON: muchas APIs no leen el cuerpo.
Dejar claves de acceso dentro del código.

Idea clave: separa los fallos de red (excepción) de los códigos de estado (datos); pon siempre un tiempo máximo, autentica con la cabecera `Authorization`, reintenta solo lo pasajero con espera creciente y valida lo que recibes.
''', [
 P("¿Qué se imprime?", r'''
function llamar(callable $transporte, string $ruta): string {
    [$codigo, $datos] = $transporte($ruta);
    return $codigo === 200 ? "ok:" . $datos["n"] : "error " . $codigo;
}
echo llamar(fn($r) => [200, ["n" => 5]], "/x"), " ", llamar(fn($r) => [404, null], "/y");
''', "ok:5 error 404", "ok:5 ok:", "error 200 error 404"),
 F("Arma las opciones de la petición: un tiempo máximo y el token en la cabecera Authorization.", r'''
$opciones = [
    CURLOPT_RETURNTRANSFER => true,
    {{CURLOPT_TIMEOUT}} => 5,
    CURLOPT_HTTPHEADER => ["{{Authorization}}: Bearer secreto"],
];
echo $opciones[CURLOPT_TIMEOUT], " ", $opciones[CURLOPT_HTTPHEADER][0];
''', ["CURLOPT_URL", "Content-Length", "Cookie"], "5 Authorization: Bearer secreto"),
 O("Ordena el programa: pide la respuesta, decodifica el JSON y muestra el campo nombre.", [
   r'''$respuesta = '{"nombre":"Té","precio":3.5}';''', r'$producto = json_decode($respuesta, true);', r'echo $producto["nombre"];'], "Té"),
 X("Este cliente trata cualquier respuesta como correcta, pero debería lanzar una excepción con «No existe» cuando el servidor responde 404. Arréglalo.", r'''
function obtener(callable $transporte, int $id): array {
    [$codigo, $datos] = $transporte($id);
    return $datos;
}
try {
    obtener(fn($id) => [404, ["error" => "No existe"]], 99);
    echo "bien";
} catch (RuntimeException $e) {
    echo $e->getMessage();
}
''', r'''
function obtener(callable $transporte, int $id): array {
    [$codigo, $datos] = $transporte($id);
    if ($codigo === 404) {
        throw new RuntimeException($datos["error"]);
    }
    return $datos;
}
try {
    obtener(fn($id) => [404, ["error" => "No existe"]], 99);
    echo "bien";
} catch (RuntimeException $e) {
    echo $e->getMessage();
}
''', [([], "No existe")], "Hay que mirar el código de estado antes de devolver los datos."),
 W("Reto: cliente con reintentos y transporte simulado. Lee N y después N líneas «código texto» que son las respuestas sucesivas que dará el «servidor» (una por intento). Escribe una función que llame al transporte hasta 3 veces como máximo, reintentando solo con 429 o con códigos 500 o más, y muestra: el último código recibido, su texto y la cantidad de intentos, así: 200 listo (intento 2).", [
   r'''
$n = (int) trim(fgets(STDIN));
$respuestas = [];
for ($i = 0; $i < $n; $i++) {
    [$codigo, $texto] = explode(" ", trim(fgets(STDIN)), 2);
    $respuestas[] = [(int) $codigo, $texto];
}
$posicion = 0;
$transporte = function () use (&$posicion, $respuestas): array {
    return $respuestas[min($posicion++, count($respuestas) - 1)];
};
function conReintentos(callable $transporte, int $maximo = 3): array
{
    for ($intento = 1; ; $intento++) {
        [$codigo, $texto] = $transporte();
        $esperable = $codigo === 429 || $codigo >= 500;
        if (!$esperable || $intento >= $maximo) {
            return [$codigo, $texto, $intento];
        }
    }
}
[$codigo, $texto, $intentos] = conReintentos($transporte);
echo "$codigo $texto (intento $intentos)";
'''],
   [(["2", "429 espera", "200 listo"], "200 listo (intento 2)"), (["1", "404 no existe"], "404 no existe (intento 1)"),
    (["3", "500 a", "503 b", "500 c"], "500 c (intento 3)"), (["4", "500 a", "500 b", "200 listo", "200 otro"], "200 listo (intento 3)")],
   "Con un máximo de intentos, reintenta solo los códigos pasajeros."),
], "cURL (`curl_init`, `curl_setopt_array`, `curl_exec`, `curl_getinfo`), una función de llamada con tiempo máximo, la diferencia entre fallos de red y códigos de estado, autenticación con `Authorization: Bearer`, tiempos agotados y conexiones rechazadas, reintentos con espera creciente, `file_get_contents` con un contexto y `$http_response_header`, y las reglas de oro para consumir APIs.",
   "API JSON (lección 61), excepciones (lección 47), funciones callable e inyección de dependencias (lecciones 21 y 46) y JSON (lección 29).")

# ---------------------------------------------------------------- 63
ROUTER = '''<?php

declare(strict_types=1);

header("Content-Type: application/json; charset=utf-8");

final class Router
{
    private array $rutas = [];

    public function agregar(string $metodo, string $patron, callable $manejador): void
    {
        $regex = preg_replace_callback(
            '#\\{(\\w+)(?::([^}]+))?\\}#',
            fn(array $m) => "(?P<" . $m[1] . ">" . ($m[2] ?? "[^/]+") . ")",
            $patron
        );
        $this->rutas[] = [$metodo, "#^" . $regex . "$#", $manejador];
    }

    public function despachar(string $metodo, string $ruta): array
    {
        $ruta = "/" . trim($ruta, "/");
        $permitidos = [];
        foreach ($this->rutas as [$m, $regex, $manejador]) {
            if (preg_match($regex, $ruta, $coincidencias)) {
                if ($m === $metodo) {
                    $parametros = array_filter($coincidencias, "is_string", ARRAY_FILTER_USE_KEY);
                    return $manejador($parametros);
                }
                $permitidos[] = $m;
            }
        }
        if ($permitidos) {
            return [405, ["error" => "Método no permitido"], ["Allow: " . implode(", ", $permitidos)]];
        }
        return [404, ["error" => "Ruta no encontrada"], []];
    }
}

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

$cuerpo = function (): array {
    $d = json_decode(file_get_contents("php://input"), true);
    return is_array($d) ? $d : [];
};

$router = new Router();
$router->agregar("GET", "/api/v1/productos", function () use ($pdo): array {
    return [200, $pdo->query("SELECT id, nombre, precio, stock FROM productos ORDER BY id")->fetchAll(), []];
});
$router->agregar("GET", "/api/v1/productos/buscar/{texto}", function (array $p) use ($pdo): array {
    $st = $pdo->prepare("SELECT id, nombre FROM productos WHERE nombre LIKE ? ORDER BY id");
    $st->execute(["%" . $p["texto"] . "%"]);
    return [200, $st->fetchAll(), []];
});
$router->agregar("GET", "/api/v1/productos/{id:\\d+}", function (array $p) use ($pdo): array {
    $st = $pdo->prepare("SELECT id, nombre, precio, stock FROM productos WHERE id = ?");
    $st->execute([(int) $p["id"]]);
    $fila = $st->fetch();
    return $fila ? [200, $fila, []] : [404, ["error" => "No existe"], []];
});
$router->agregar("POST", "/api/v1/productos", function () use ($pdo, $cuerpo): array {
    $d = $cuerpo();
    if (!is_string($d["nombre"] ?? null) || trim($d["nombre"]) === "" || !is_numeric($d["precio"] ?? null)) {
        return [422, ["error" => "Datos inválidos"], []];
    }
    $st = $pdo->prepare("INSERT INTO productos (nombre, precio, stock) VALUES (?, ?, ?)");
    $st->execute([trim($d["nombre"]), (float) $d["precio"], (int) ($d["stock"] ?? 0)]);
    $id = (int) $pdo->lastInsertId();
    return [201, ["id" => $id], ["Location: /api/v1/productos/" . $id]];
});
$router->agregar("DELETE", "/api/v1/productos/{id:\\d+}", function (array $p) use ($pdo): array {
    $st = $pdo->prepare("DELETE FROM productos WHERE id = ?");
    $st->execute([(int) $p["id"]]);
    return $st->rowCount() > 0 ? [204, null, []] : [404, ["error" => "No existe"], []];
});

$ruta = parse_url($_SERVER["REQUEST_URI"], PHP_URL_PATH);
[$codigo, $datos, $cabeceras] = $router->despachar($_SERVER["REQUEST_METHOD"], $ruta);
http_response_code($codigo);
foreach ($cabeceras as $cabecera) {
    header($cabecera);
}
if ($datos !== null) {
    echo json_encode($datos, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
}
'''
ARCH_POR_LECCION[63] = {"index.php": ROUTER}
ej_web({"index.php": ROUTER},
       [("GET", "/api/v1/productos"),
        ("POST", "/api/v1/productos", '{"nombre":"Teclado","precio":25.5,"stock":40}', J),
        ("POST", "/api/v1/productos", '{"nombre":"Ratón","precio":12}', J),
        ("POST", "/api/v1/productos", '{"nombre":"","precio":1}', J),
        ("GET", "/api/v1/productos/1"),
        ("GET", "/api/v1/productos/99"),
        ("GET", "/api/v1/productos/abc"),
        ("GET", "/api/v1/productos/buscar/tec"),
        ("GET", "/api/v1/productos/"),
        ("PATCH", "/api/v1/productos/1", "{}", J),
        ("DELETE", "/api/v1/productos/2"),
        ("DELETE", "/api/v1/productos/2"),
        ("GET", "/otra/cosa")],
       [es_json([]),
        lambda r: r.estado == 201 and r.cabeceras["location"] == ["/api/v1/productos/1"] and json.loads(r.cuerpo) == {"id": 1},
        es_json({"id": 2}, 201),
        es_json({"error": "Datos inválidos"}, 422),
        es_json({"id": 1, "nombre": "Teclado", "precio": 25.5, "stock": 40}),
        es_json({"error": "No existe"}, 404),
        es_json({"error": "Ruta no encontrada"}, 404),
        es_json([{"id": 1, "nombre": "Teclado"}]),
        lambda r: r.estado == 200 and len(json.loads(r.cuerpo)) == 2,
        lambda r: r.estado == 405 and set(r.cabeceras["allow"][0].split(", ")) == {"GET", "DELETE"},
        lambda r: r.estado == 204 and r.cuerpo == "",
        es_json({"error": "No existe"}, 404),
        es_json({"error": "Ruta no encontrada"}, 404)],
       router="index.php")
ej(r'''
function patronARegex(string $patron): string {
    return "#^" . preg_replace_callback('#\{(\w+)(?::([^}]+))?\}#', fn($m) => "(?P<" . $m[1] . ">" . ($m[2] ?? "[^/]+") . ")", $patron) . "$#";
}
echo patronARegex("/productos/{id:\d+}"), "\n";
preg_match(patronARegex("/usuarios/{id}/pedidos/{pedido:\d+}"), "/usuarios/ana/pedidos/15", $m);
echo json_encode(array_filter($m, "is_string", ARRAY_FILTER_USE_KEY)), "\n";
var_dump(preg_match(patronARegex("/productos/{id:\d+}"), "/productos/abc"));
echo parse_url("/api/v1/productos/3?x=1#y", PHP_URL_PATH), " ", "/" . trim("/a/b/", "/"), "\n";
''', "#^/productos/(?P<id>\\d+)$#\n{\"id\":\"ana\",\"pedido\":\"15\"}\nint(0)\n/api/v1/productos/3 /a/b")

leccion(63, "Un router y una API REST mínima", r'''
En la lección 61 la API usaba `api.php?id=3`, que funciona, pero las APIs profesionales usan direcciones que se leen como frases: `GET /api/v1/productos/3` («dame el producto 3»), `DELETE /api/v1/productos/3` («borra el producto 3»). Cada dirección representa un **recurso** (productos, usuarios, pedidos) y el método HTTP indica la acción. Ese estilo se llama REST. Para lograrlo necesitas un enrutador (router): una pieza que mira el método y la dirección de la petición, y decide qué código ejecutar.

Los frameworks traen uno, pero escribir uno pequeño es una de las mejores formas de entender cómo funcionan por dentro. Las convenciones REST para una colección `productos`:

```
GET    /api/v1/productos        lista
POST   /api/v1/productos        crea            → 201 + Location
GET    /api/v1/productos/3      uno             → 200 o 404
PUT    /api/v1/productos/3      reemplaza       → 200
DELETE /api/v1/productos/3      borra           → 204 o 404
```

Los nombres van en plural y sin verbos (`/productos`, no `/obtenerProductos`), porque el verbo es el método. El `v1` permite lanzar una `v2` sin romper a quienes usan la primera.

Un front controller. Para que **todas** las direcciones lleguen a un mismo archivo, `index.php`, se le dice al servidor integrado que lo use como enrutador: `php -S localhost:8000 index.php`. (En Apache o Nginx se configura una regla equivalente que envía todo a `index.php`.) Dentro, `$_SERVER["REQUEST_URI"]` trae la dirección completa y `parse_url(..., PHP_URL_PATH)` se queda con la ruta sin los parámetros (`/api/v1/productos/3?x=1#y` queda `/api/v1/productos/3`).

Cómo funciona el enrutador. Cada ruta se registra con un método, un **patrón** y una función. Los patrones llevan partes variables entre llaves: `/productos/{id}` o, con una condición, `/productos/{id:\d+}` (el `id` debe ser solo dígitos). Para comparar, cada patrón se convierte en una expresión regular (lección 26), con grupos con nombre:

```
function patronARegex(string $patron): string {
    return "#^" . preg_replace_callback('#\{(\w+)(?::([^}]+))?\}#', fn($m) => "(?P<" . $m[1] . ">" . ($m[2] ?? "[^/]+") . ")", $patron) . "$#";
}
echo patronARegex("/productos/{id:\d+}");
```

Salida: `#^/productos/(?P<id>\d+)$#`. `{id:\d+}` se volvió el grupo `(?P<id>\d+)`, y `{id}` sin condición queda como `[^/]+` (cualquier cosa menos una barra). Al comparar `/usuarios/ana/pedidos/15` con `/usuarios/{id}/pedidos/{pedido:\d+}`, los grupos con nombre llegan como `{"id":"ana","pedido":"15"}` (`array_filter` con `is_string` sobre las claves se queda solo con los nombres y descarta los índices numéricos). Y `/productos/abc` **no** coincide con `/productos/{id:\d+}`, así que esa dirección responde `404` sin que el código del producto la vea.

La clase completa, con todas las rutas de la API de productos, es la que se probó con un servidor real, y es esta:

```
@@index.php@@
```

Cómo se recorre `despachar`:
Se limpia la ruta (una barra al principio, sin barra al final): `/api/v1/productos/` es lo mismo que `/api/v1/productos`
Se prueba cada ruta registrada, en orden. Si el patrón coincide **y** el método también, se llama a su función con los parámetros y se devuelve su respuesta
Si el patrón coincidió pero con un método distinto, se recuerda ese método. Si al final hubo alguno, la respuesta es `405 Método no permitido` con la cabecera `Allow` listando los que sí existen. Si ningún patrón coincidió, `404 Ruta no encontrada`
Cada función devuelve `[código, datos, cabeceras]`, y un único lugar (al final del archivo) se encarga de escribirlos. Así las funciones no tocan `header()` ni `echo`: son fáciles de leer y de probar

Probado contra el servidor, en este orden:
`GET /api/v1/productos` → `200` y `[]`
`POST` con el teclado → `201`, `Location: /api/v1/productos/1` y `{"id":1}`; otro `POST` con el ratón → `{"id":2}`; un `POST` con el nombre vacío → `422`
`GET /api/v1/productos/1` → `200` con el producto; `/productos/99` → `404 {"error":"No existe"}`; `/productos/abc` → `404 {"error":"Ruta no encontrada"}` (el patrón con `\d+` no coincide)
`GET /api/v1/productos/buscar/tec` → solo el teclado
`GET /api/v1/productos/` (con barra final) → `200`, la lista de 2
`PATCH /api/v1/productos/1` → `405` con `Allow: GET, DELETE`
`DELETE /api/v1/productos/2` → `204` sin cuerpo; repetirlo → `404`
`GET /otra/cosa` → `404 {"error":"Ruta no encontrada"}`

Una trampa del orden: fíjate en que la ruta `/productos/buscar/{texto}` se registró **antes** que `/productos/{id:\d+}`. Si hubiera una ruta general como `/productos/{id}` (sin la condición de dígitos) antes de una específica (como `/productos/nuevo`), la general se «comería» las direcciones de la específica: `nuevo` se tomaría por un `id`. Regla: las rutas más específicas primero, o patrones con condiciones que las distingan.

Para ir más allá, los frameworks agregan sobre esta misma idea: rutas agrupadas con prefijo (`/api/v1`), «middleware» (código que se ejecuta antes de la ruta, para revisar la autenticación, el CSRF o el formato), inyección automática de dependencias y generación de direcciones a partir de nombres. Pero la estructura es la que acabas de ver. Y para un proyecto en producción, es mejor usar un enrutador ya hecho y probado (de un framework o un paquete de Composer) que mantener el tuyo; aquí lo escribiste para entenderlo.

Errores comunes:
Registrar una ruta general antes que una específica.
Olvidar normalizar la barra final: `/productos` y `/productos/` serían rutas distintas.
Devolver `404` cuando la ruta existe pero con otro método (corresponde `405` con `Allow`).
Usar el valor del parámetro de la ruta directamente en una consulta SQL: llega como texto del visitante; hay que usar consultas preparadas, igual que siempre.
Poner verbos en las rutas (`/api/borrarProducto?id=3`) en vez de usar el método HTTP.
Olvidar que `php -S` necesita el archivo enrutador como argumento (`php -S localhost:8000 index.php`); sin él, solo sirve archivos que existan.

Idea clave: un enrutador convierte la dirección y el método en una función a ejecutar, con patrones como `/productos/{id:\d+}` que se transforman en expresiones regulares; REST usa recursos en plural y deja la acción al método HTTP.
''', [
 P("¿Qué se imprime?", r'''
function patronARegex(string $patron): string {
    return "#^" . preg_replace_callback('#\{(\w+)\}#', fn($m) => "(?P<" . $m[1] . ">[^/]+)", $patron) . "$#";
}
preg_match(patronARegex("/usuarios/{id}"), "/usuarios/ana", $m);
echo $m["id"];
''', "ana", "usuarios", "/usuarios/ana"),
 F("Escribe el patrón para que el id solo acepte dígitos y obtén la ruta sin la cadena de consulta.", r'''
$regex = "#^/productos/(?P<id>{{\d+}})$#";
echo preg_match($regex, "/productos/42"), preg_match($regex, "/productos/abc"), " ";
echo {{parse_url}}("/productos/42?x=1", PHP_URL_PATH);
''', ["\\w+", "parse_str", "[^/]+"], "10 /productos/42"),
 O("Ordena la función que decide la respuesta cuando el patrón coincide pero con otro método (405), y la usa para PATCH.", [
   r'function respuestaMetodo(string $metodo, array $permitidos): int {', r'    if (in_array($metodo, $permitidos, true)) {', r'        return 200;',
   r'    }', r'    return 405;'], "200 405",
   despues=r'''}
echo respuestaMetodo("GET", ["GET", "DELETE"]), " ", respuestaMetodo("PATCH", ["GET", "DELETE"]);'''),
 X("Este enrutador envía «/productos/nuevo» a la ruta general de «/productos/{id}», por lo que «nuevo» se toma como un id. Arréglalo cambiando el orden de las rutas (la específica primero).", r'''
$rutas = [
    ["/productos/{id}", "ver producto"],
    ["/productos/nuevo", "formulario nuevo"],
];
$pedido = "/productos/nuevo";
foreach ($rutas as [$patron, $nombre]) {
    $regex = "#^" . preg_replace('#\{\w+\}#', "[^/]+", $patron) . "$#";
    if (preg_match($regex, $pedido)) {
        echo $nombre;
        break;
    }
}
''', r'''
$rutas = [
    ["/productos/nuevo", "formulario nuevo"],
    ["/productos/{id}", "ver producto"],
];
$pedido = "/productos/nuevo";
foreach ($rutas as [$patron, $nombre]) {
    $regex = "#^" . preg_replace('#\{\w+\}#', "[^/]+", $patron) . "$#";
    if (preg_match($regex, $pedido)) {
        echo $nombre;
        break;
    }
}
''', [([], "formulario nuevo")], "Se usa la primera ruta que coincida: pon la más específica primero."),
 W("Reto: mini enrutador. Lee N y después N líneas «MÉTODO patrón nombre» que registran rutas (los patrones pueden tener {parametro} o {parametro:regex}). Después se leen peticiones «MÉTODO ruta» hasta el final de la entrada. Por cada una muestra el nombre de la ruta y los parámetros en JSON (por ejemplo: ver {\"id\":\"7\"}), 405 si la ruta existe con otro método, o 404 si no existe.", [
   r'''
function patronARegex(string $patron): string {
    return "#^" . preg_replace_callback('#\{(\w+)(?::([^}]+))?\}#', fn($m) => "(?P<" . $m[1] . ">" . ($m[2] ?? "[^/]+") . ")", $patron) . "$#";
}
$n = (int) trim(fgets(STDIN));
$rutas = [];
for ($i = 0; $i < $n; $i++) {
    [$metodo, $patron, $nombre] = explode(" ", trim(fgets(STDIN)));
    $rutas[] = [$metodo, patronARegex($patron), $nombre];
}
while (($linea = fgets(STDIN)) !== false) {
    [$metodo, $ruta] = explode(" ", trim($linea));
    $ruta = "/" . trim($ruta, "/");
    $respuesta = "404";
    foreach ($rutas as [$m, $regex, $nombre]) {
        if (preg_match($regex, $ruta, $c)) {
            if ($m === $metodo) {
                $respuesta = $nombre . " " . json_encode(array_filter($c, "is_string", ARRAY_FILTER_USE_KEY));
                break;
            }
            $respuesta = "405";
        }
    }
    echo $respuesta, "\n";
}
'''],
   [(["3", "GET /productos lista", "GET /productos/{id:\\d+} ver", "DELETE /productos/{id:\\d+} borrar",
      "GET /productos/7", "DELETE /productos/7/", "PATCH /productos/7", "GET /productos/abc", "GET /nada"],
     "ver {\"id\":\"7\"}\nborrar {\"id\":\"7\"}\n405\n404\n404"), (["1", "GET /a/{x}/{y} dos", "GET /a/1/2"], "dos {\"x\":\"1\",\"y\":\"2\"}")],
   "Convierte cada patrón a regex con grupos con nombre y recuerda si hubo coincidencia con otro método."),
], "Rutas REST (recursos en plural, método como acción, versiones), el front controller con `php -S localhost:8000 index.php`, `$_SERVER[\"REQUEST_URI\"]` y `parse_url`, convertir patrones `/productos/{id:\\d+}` en expresiones regulares con grupos con nombre, un `Router` que devuelve `404` o `405` con `Allow`, el orden de las rutas y qué agregan los frameworks.",
   "API JSON y códigos de estado (lección 61), expresiones regulares (lección 26), clases y callables (lecciones 39 y 21) y PDO (lección 54).")
