"""Bloque K — Seguridad (lecciones 58 a 60). Los ataques se demuestran de verdad contra `php -S`."""
import re, subprocess
from comun import *


import comun as _comun
ARCH_POR_LECCION = {}


def leccion(n, titulo, teoria, ejercicios, ensena, retoma):
    _comun.leccion(n, titulo, incrustar(teoria, ARCH_POR_LECCION.get(n, {})), ejercicios, ensena, retoma)


def incrustar(texto, archivos):
    """Reemplaza @@nombre@@ por el contenido real (verificado) de ese archivo, así la teoría y la prueba coinciden."""
    for nombre, contenido in archivos.items():
        texto = texto.replace(f"@@{nombre}@@", contenido.strip("\n"))
    assert "@@" not in texto, re.findall(r"@@[^@]+@@", texto)
    return texto


# ---------------------------------------------------------------- 58
XSS = {
    "mal.php": '<?php\n$q = $_GET["q"] ?? "";\necho "<p>Resultados para: " . $q . "</p>\\n";\necho \'<input value="\' . $q . \'">\';',
    "bien.php": '<?php\n$q = $_GET["q"] ?? "";\necho "<p>Resultados para: " . htmlspecialchars($q) . "</p>\\n";\necho \'<input value="\' . htmlspecialchars($q) . \'">\';',
}
ej_web(XSS, [("GET", "/mal.php?q=%3Cscript%3Ealert(1)%3C%2Fscript%3E"), ("GET", "/bien.php?q=%3Cscript%3Ealert(1)%3C%2Fscript%3E"),
             ("GET", "/mal.php?q=x%22+onfocus%3D%22alert(1)"), ("GET", "/bien.php?q=x%22+onfocus%3D%22alert(1)")],
       ["<p>Resultados para: <script>alert(1)</script></p>\n<input value=\"<script>alert(1)</script>\">",
        "<p>Resultados para: &lt;script&gt;alert(1)&lt;/script&gt;</p>\n<input value=\"&lt;script&gt;alert(1)&lt;/script&gt;\">",
        "<p>Resultados para: x\" onfocus=\"alert(1)</p>\n<input value=\"x\" onfocus=\"alert(1)\">",
        "<p>Resultados para: x&quot; onfocus=&quot;alert(1)</p>\n<input value=\"x&quot; onfocus=&quot;alert(1)\">"])
ej(r'''
$malo = "</script><script>alert(1)";
echo json_encode($malo), "\n";
echo json_encode($malo, JSON_HEX_TAG | JSON_HEX_AMP | JSON_HEX_APOS | JSON_HEX_QUOT), "\n";
function urlSegura(string $u): bool {
    $partes = parse_url($u);
    if ($partes === false) {
        return false;
    }
    return !isset($partes["scheme"]) || in_array(strtolower($partes["scheme"]), ["http", "https"], true);
}
foreach (["https://php.net", "/ruta/pagina", "javascript:alert(1)", "JaVaScRiPt:alert(1)", "data:text/html,x"] as $u) {
    echo $u, " => ", urlSegura($u) ? "sí" : "no", "\n";
}
''', "\"<\\/script><script>alert(1)\"\n\"\\u003C\\/script\\u003E\\u003Cscript\\u003Ealert(1)\"\nhttps://php.net => sí\n/ruta/pagina => sí\njavascript:alert(1) => no\nJaVaScRiPt:alert(1) => no\ndata:text/html,x => no")
ej(r'''
$pdo = new PDO("sqlite::memory:", options: [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION, PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC]);
$pdo->exec("CREATE TABLE usuarios (usuario TEXT, clave TEXT)");
$pdo->exec("INSERT INTO usuarios VALUES ('admin', 'x9!q'), ('ana', 'p4ss')");
function entrarMal(PDO $pdo, string $u, string $c): bool {
    return (bool) $pdo->query("SELECT 1 FROM usuarios WHERE usuario = '$u' AND clave = '$c'")->fetch();
}
function entrarBien(PDO $pdo, string $u, string $c): bool {
    $st = $pdo->prepare("SELECT 1 FROM usuarios WHERE usuario = ? AND clave = ?");
    $st->execute([$u, $c]);
    return (bool) $st->fetch();
}
var_dump(entrarMal($pdo, "admin", "x9!q"), entrarMal($pdo, "admin", "mala"), entrarMal($pdo, "admin' --", "lo que sea"));
var_dump(entrarBien($pdo, "admin' --", "lo que sea"));
''', "bool(true)\nbool(false)\nbool(true)\nbool(false)")
LEER = {
    "docs/ayuda.txt": "Texto público de ayuda",
    "secreto.txt": "CLAVE-SECRETA",
    "mal.php": '<?php\necho file_get_contents(__DIR__ . "/docs/" . ($_GET["f"] ?? ""));',
    "bien.php": '''<?php
$base = realpath(__DIR__ . "/docs");
$ruta = realpath($base . "/" . ($_GET["f"] ?? ""));
if ($ruta === false || !str_starts_with($ruta, $base . DIRECTORY_SEPARATOR)) {
    http_response_code(404);
    exit("No encontrado");
}
echo file_get_contents($ruta);''',
}
ej_web(LEER, [("GET", "/mal.php?f=ayuda.txt"), ("GET", "/mal.php?f=../secreto.txt"), ("GET", "/bien.php?f=ayuda.txt"),
              ("GET", "/bien.php?f=../secreto.txt"), ("GET", "/bien.php?f=nada.txt")],
       ["Texto público de ayuda", "CLAVE-SECRETA", "Texto público de ayuda",
        lambda r: r.estado == 404 and r.cuerpo == "No encontrado", lambda r: r.estado == 404])
ej(r'''
$texto = "hola; echo INYECTADO";
echo shell_exec("echo " . $texto);
echo "--\n";
echo shell_exec("echo " . escapeshellarg($texto));
echo "--\n";
echo escapeshellarg("it's"), "\n";
''', "hola\nINYECTADO\n--\nhola; echo INYECTADO\n--\n'it'\\''s'")
ej(r'''
$png = base64_decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==");
$php = '<?php echo "pwned"; ?>';
$finfo = new finfo(FILEINFO_MIME_TYPE);
echo $finfo->buffer($png), " ", $finfo->buffer($php), " ", $finfo->buffer("Texto normal"), "\n";
echo pathinfo("foto.png.php", PATHINFO_EXTENSION), " ", basename("../../etc/passwd"), " ", strlen(bin2hex(random_bytes(8))) . ".png", "\n";
function destinoSeguro(string $url): string {
    $esLocal = str_starts_with($url, "/") && !str_starts_with($url, "//") && !str_contains($url, "\\");
    return $esLocal ? $url : "/";
}
foreach (["/panel", "https://malo.com", "//malo.com", "/\\malo.com", "javascript:x"] as $u) {
    echo $u, " => ", destinoSeguro($u), "\n";
}
''', "image/png text/x-php text/plain\nphp passwd 16.png\n/panel => /panel\nhttps://malo.com => /\n//malo.com => /\n/\\malo.com => /\njavascript:x => /")

leccion(58, "XSS, inyección SQL y otros ataques comunes", r'''
Una página web es un programa que cualquier persona del mundo puede probar con datos hechos a propósito para romperlo. La seguridad no es un tema aparte que se agrega al final: es una forma de escribir cada línea que recibe algo de afuera. En las lecciones anteriores aprendiste las defensas básicas; aquí las juntas, ves los ataques funcionando contra un servidor real y conoces los que todavía no habías visto.

La regla que lo explica casi todo: **los datos del visitante no son confiables y nunca deben ser interpretados como código**. Casi cada ataque es una forma de lograr que tu programa interprete como código (HTML, JavaScript, SQL, un comando, una ruta) algo que debía ser solo un dato.

1. XSS (cross-site scripting). Si pegas lo que escribió el visitante dentro de una página, puede incluir etiquetas y JavaScript que se ejecutan en el navegador de **cualquiera que vea esa página** (robar sesiones, cambiar la página, redirigir). Dos páginas de búsqueda, una sin proteger (`mal.php`) y otra con `htmlspecialchars` (`bien.php`):

```
// mal.php
$q = $_GET["q"] ?? "";
echo "<p>Resultados para: " . $q . "</p>\n";
echo '<input value="' . $q . '">';
```

Con `?q=<script>alert(1)</script>`, `mal.php` devuelve `<p>Resultados para: <script>alert(1)</script></p>` y el navegador ejecutaría ese script. `bien.php`, que escapa con `htmlspecialchars`, devuelve `<p>Resultados para: &lt;script&gt;alert(1)&lt;/script&gt;</p>`, que solo se **ve** como texto. Con `?q=x" onfocus="alert(1)`, la versión mala produce `<input value="x" onfocus="alert(1)">` (el visitante cerró la comilla y agregó un atributo que ejecuta código) y la buena `<input value="x&quot; onfocus=&quot;alert(1)">`.

La defensa cambia según **dónde** va el dato:
En HTML y en atributos: `htmlspecialchars($dato)` (desde PHP 8.1 también escapa las comillas simples)
Dentro de JavaScript: `json_encode($dato, JSON_HEX_TAG | JSON_HEX_AMP | JSON_HEX_APOS | JSON_HEX_QUOT)`. Con el texto `</script><script>alert(1)` el `json_encode` simple da `"<\/script><script>alert(1)"` y con las banderas `HEX` da `"\u003C\/script\u003E\u003Cscript\u003Ealert(1)"`, que ya no puede cerrar la etiqueta
En enlaces (`href`, `src`): el problema es el esquema (`javascript:alert(1)`), no las comillas. Se acepta solo `http`, `https` o una ruta relativa:

```
function urlSegura(string $u): bool {
    $partes = parse_url($u);
    if ($partes === false) {
        return false;
    }
    return !isset($partes["scheme"]) || in_array(strtolower($partes["scheme"]), ["http", "https"], true);
}
```

Esta función acepta `https://php.net` y `/ruta/pagina`, y rechaza `javascript:alert(1)`, `JaVaScRiPt:alert(1)` (mayúsculas mezcladas para esquivar filtros ingenuos) y `data:text/html,x`.

2. Inyección SQL (lección 53). Se ve de forma muy clara en un inicio de sesión. Con una consulta armada por concatenación, el «usuario» `admin' --` convierte el resto de la línea en un comentario SQL y **elimina la comprobación de la clave**:

```
function entrarMal(PDO $pdo, string $u, string $c): bool {
    return (bool) $pdo->query("SELECT 1 FROM usuarios WHERE usuario = '$u' AND clave = '$c'")->fetch();
}
```

`entrarMal($pdo, "admin", "mala")` da `false` (bien), pero `entrarMal($pdo, "admin' --", "lo que sea")` da `true`: entró como administrador sin saber la clave. Con una consulta preparada (`entrarBien`), el mismo texto es solo un nombre de usuario raro, y da `false`.

3. Recorrido de rutas (path traversal). Una página que lee archivos según un parámetro (`?f=ayuda.txt`) puede ser engañada con `../` para salir de la carpeta y leer cualquier archivo del servidor (claves, configuración, código fuente):

```
// mal.php
echo file_get_contents(__DIR__ . "/docs/" . ($_GET["f"] ?? ""));
```

Con `?f=ayuda.txt` devuelve el texto público, pero con `?f=../secreto.txt` devuelve `CLAVE-SECRETA`. La versión segura resuelve la ruta real con `realpath` y comprueba que **siga dentro** de la carpeta permitida:

```
// bien.php
$base = realpath(__DIR__ . "/docs");
$ruta = realpath($base . "/" . ($_GET["f"] ?? ""));
if ($ruta === false || !str_starts_with($ruta, $base . DIRECTORY_SEPARATOR)) {
    http_response_code(404);
    exit("No encontrado");
}
echo file_get_contents($ruta);
```

`ayuda.txt` se sirve; `../secreto.txt` y `nada.txt` dan `404`. Aun mejor: no aceptar nombres, sino identificadores de una lista conocida (`?doc=ayuda`).

4. Inyección de comandos. Ejecutar comandos del sistema con datos del visitante es peligrosísimo. Con `shell_exec("echo " . $texto)` y `$texto = "hola; echo INYECTADO"`, el `;` separa un segundo comando, y la salida es `hola` seguido de `INYECTADO`. Con `escapeshellarg($texto)` se trata como un único argumento y se muestra literal: `hola; echo INYECTADO`. (`escapeshellarg("it's")` produce `'it'\''s'`.) La mejor defensa es **no usar el shell**: casi todo lo que querías hacer tiene una función de PHP.

5. Subida de archivos. Nunca confíes en el nombre ni en la extensión que declara el visitante (`foto.png.php` tiene extensión `php`). Comprueba el contenido real con `finfo`: un PNG verdadero da `image/png`, un script PHP disfrazado da `text/x-php` y un texto da `text/plain`. Además: guarda con un nombre generado por ti (`bin2hex(random_bytes(8)) . ".png"`, que son 16 letras y números), limita el tamaño y guarda **fuera** de la carpeta pública del servidor, o sin permiso de ejecución. `basename("../../etc/passwd")` solo deja `passwd`: sirve para quitar las rutas de un nombre.

6. Redirecciones abiertas. Una página que redirige a donde diga un parámetro (`?volver=...`) sirve para disfrazar enlaces de estafa. Solo se aceptan rutas locales: empiezan con una sola `/` (no `//`, que significa «otro sitio») y sin barras invertidas:

```
function destinoSeguro(string $url): string {
    $esLocal = str_starts_with($url, "/") && !str_starts_with($url, "//") && !str_contains($url, "\\");
    return $esLocal ? $url : "/";
}
```

`/panel` se acepta; `https://malo.com`, `//malo.com`, `/\malo.com` y `javascript:x` vuelven a `/`.

7. Otros descuidos frecuentes: `include` de una ruta que viene del visitante (lección 38); `extract($_POST)` (crea variables con nombre elegido por el atacante); `unserialize` de datos de fuera (usa JSON); `eval` (nunca); y `display_errors` activado en un sitio real (muestra rutas y consultas a los atacantes: en producción, los errores van a un registro, no a la pantalla).

El método de trabajo: por cada dato que entra, pregúntate «¿dónde termina?» y aplica la defensa de ese destino. HTML: escapar. SQL: preparar. Archivo: ruta real dentro de una carpeta permitida. Comando: no usarlo. URL: lista de esquemas. Contraseña: hash. Además: ten el PHP y los paquetes actualizados, usa HTTPS, da a cada pieza solo los permisos que necesita y no guardes lo que no necesitas.

Errores comunes:
Defender solo con el navegador (`required`, `maxlength`): se salta con una petición a mano.
Escapar con la función equivocada para el lugar (HTML en JavaScript, o `addslashes` para SQL).
Filtrar con una lista de cosas prohibidas (quitar `<script>`): siempre hay otra forma. Mejor listas de lo permitido y escapar al final.
Guardar archivos subidos con el nombre original.
Mostrar mensajes de error internos al visitante.

Idea clave: cada ataque convierte un dato en código; la defensa depende del destino (HTML, SQL, ruta, comando, URL): escapar, preparar, resolver la ruta real, no usar el shell y aceptar solo lo permitido.
''', [
 P("¿Qué se imprime?", r'''
$q = 'x" onfocus="alert(1)';
echo '<input value="' . htmlspecialchars($q) . '">';
''', '<input value="x&quot; onfocus=&quot;alert(1)">', '<input value="x" onfocus="alert(1)">', '<input value="">'),
 F("Pasa el nombre de archivo por una función que quita cualquier ruta y úsalo dentro de la carpeta permitida.", r'''
$pedido = "../../etc/passwd";
$nombre = {{basename}}($pedido);
echo "docs/" . {{$nombre}};
''', ["dirname", "realpath", "$pedido"], "docs/passwd"),
 O("Ordena la función que decide si una redirección es segura (solo rutas locales).", [
   r'function destinoSeguro(string $url): string {',
   r'    $esLocal = str_starts_with($url, "/") && !str_starts_with($url, "//");',
   r'    return $esLocal ? $url : "/";', r'}'], "/panel / /",
   despues=r'echo destinoSeguro("/panel"), " ", destinoSeguro("https://malo.com"), " ", destinoSeguro("//malo.com");'),
 X("Este programa debería leer solo archivos de la carpeta docs, pero con «../secreto.txt» entrega el secreto. Arréglalo con basename (así «../secreto.txt» busca docs/secreto.txt, que no existe, y se responde «no encontrado»).", r'''
mkdir("docs");
file_put_contents("docs/ayuda.txt", "ayuda");
file_put_contents("secreto.txt", "CLAVE");
$f = trim(fgets(STDIN));
$ruta = "docs/" . $f;
echo file_exists($ruta) ? file_get_contents($ruta) : "no encontrado";
''', r'''
mkdir("docs");
file_put_contents("docs/ayuda.txt", "ayuda");
file_put_contents("secreto.txt", "CLAVE");
$f = basename(trim(fgets(STDIN)));
$ruta = "docs/" . $f;
echo file_exists($ruta) ? file_get_contents($ruta) : "no encontrado";
''', [(["ayuda.txt"], "ayuda"), (["../secreto.txt"], "no encontrado")], "Quédate solo con el nombre del archivo, sin ninguna ruta."),
 W("Reto: resolutor de rutas seguras, sin usar el sistema de archivos. La primera línea es la carpeta base (por ejemplo docs); después, rutas pedidas hasta el final de la entrada. Resuelve cada ruta contra la base interpretando «.» y «..» (que «..» retroceda un nivel) y muestra la ruta resultante, o rechazada si es absoluta (empieza con /) o si sale de la carpeta base.", [
   r'''
$base = trim(fgets(STDIN));
function resolver(string $base, string $pedida): ?string {
    if ($pedida === "" || $pedida[0] === "/") {
        return null;
    }
    $partes = [];
    foreach (explode("/", $pedida) as $parte) {
        if ($parte === "" || $parte === ".") {
            continue;
        }
        if ($parte === "..") {
            if ($partes === []) {
                return null;
            }
            array_pop($partes);
            continue;
        }
        $partes[] = $parte;
    }
    return $base . "/" . implode("/", $partes);
}
while (($linea = fgets(STDIN)) !== false) {
    $pedida = trim($linea);
    echo resolver($base, $pedida) ?? "rechazada", "\n";
}
'''],
   [(["docs", "ayuda.txt", "../secreto.txt", "a/../b.txt", "/etc/passwd", "a/./b", "a/../../x"],
     "docs/ayuda.txt\nrechazada\ndocs/b.txt\nrechazada\ndocs/a/b\nrechazada"), (["web", "x"], "web/x")],
   "Recorre los tramos; con «..» saca el último tramo, y si no hay ninguno, la ruta intenta salir."),
], "XSS y la defensa según el contexto (HTML, atributo, JavaScript, enlace), inyección SQL en un inicio de sesión, recorrido de rutas con `realpath`, inyección de comandos y `escapeshellarg`, subida de archivos con `finfo`, redirecciones abiertas, otros descuidos y el método «¿dónde termina este dato?».",
   "Validar y escapar (lección 34), consultas preparadas (lección 53), archivos y rutas (lección 30), `include` (lección 38) y redirecciones (lección 35).")

# ---------------------------------------------------------------- 59
ARCH59 = {
    "db.php": '''<?php
function db(): PDO
{
    static $pdo = null;
    if ($pdo === null) {
        $pdo = new PDO("sqlite:" . __DIR__ . "/usuarios.db", options: [
            PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
            PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
        ]);
        $pdo->exec("CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            correo TEXT NOT NULL UNIQUE,
            clave_hash TEXT NOT NULL,
            intentos INTEGER NOT NULL DEFAULT 0
        )");
    }
    return $pdo;
}
''',
    "registro.php": '''<?php
require __DIR__ . "/db.php";

$correo = trim($_POST["correo"] ?? "");
$clave = $_POST["clave"] ?? "";

if (!filter_var($correo, FILTER_VALIDATE_EMAIL) || strlen($clave) < 8) {
    http_response_code(422);
    exit("Correo inválido o contraseña de menos de 8 caracteres");
}
try {
    $st = db()->prepare("INSERT INTO usuarios (correo, clave_hash) VALUES (?, ?)");
    $st->execute([$correo, password_hash($clave, PASSWORD_DEFAULT)]);
} catch (PDOException $e) {
    http_response_code(409);
    exit("Ese correo ya está registrado");
}
http_response_code(201);
echo "Registrado";
''',
    "login.php": '''<?php
require __DIR__ . "/db.php";
session_start();

const MAX_INTENTOS = 3;
$correo = trim($_POST["correo"] ?? "");
$clave = $_POST["clave"] ?? "";

$st = db()->prepare("SELECT id, clave_hash, intentos FROM usuarios WHERE correo = ?");
$st->execute([$correo]);
$usuario = $st->fetch();

if ($usuario !== false && $usuario["intentos"] >= MAX_INTENTOS) {
    http_response_code(429);
    exit("Cuenta bloqueada temporalmente");
}
$hash = $usuario["clave_hash"] ?? password_hash("relleno", PASSWORD_DEFAULT);
$correcta = password_verify($clave, $hash) && $usuario !== false;

if (!$correcta) {
    if ($usuario !== false) {
        db()->prepare("UPDATE usuarios SET intentos = intentos + 1 WHERE id = ?")->execute([$usuario["id"]]);
    }
    http_response_code(401);
    exit("Credenciales inválidas");
}
db()->prepare("UPDATE usuarios SET intentos = 0 WHERE id = ?")->execute([$usuario["id"]]);
session_regenerate_id(true);
$_SESSION["usuario_id"] = $usuario["id"];
$_SESSION["correo"] = $correo;
header("Location: panel.php", true, 303);
exit;
''',
    "panel.php": '''<?php
session_start();
if (!isset($_SESSION["usuario_id"])) {
    header("Location: login.php");
    exit;
}
echo "Hola, ", htmlspecialchars($_SESSION["correo"]);
''',
    "logout.php": '''<?php
session_start();
$_SESSION = [];
session_destroy();
header("Location: login.php", true, 303);
exit;
''',
    "debug.php": '''<?php
require __DIR__ . "/db.php";
$h = db()->query("SELECT clave_hash FROM usuarios WHERE correo = 'ana@correo.com'")->fetchColumn();
echo substr($h, 0, 4), " ", strlen($h), " ", var_export(str_contains($h, "clave-larga-1"), true);
''',
}
ARCH_POR_LECCION[59] = ARCH59
_p = lambda c, k: {"correo": c, "clave": k}
ej_web(ARCH59,
       [("POST", "/registro.php", _p("ana@correo.com", "clave-larga-1")),
        ("POST", "/registro.php", _p("ana@correo.com", "otra-clave-2")),
        ("POST", "/registro.php", _p("luis@correo.com", "corta")),
        ("POST", "/login.php", _p("ana@correo.com", "equivocada")),
        ("GET", "/panel.php"),
        ("POST", "/login.php", _p("ana@correo.com", "clave-larga-1")),
        ("GET", "/panel.php"),
        ("GET", "/debug.php"),
        ("GET", "/logout.php"),
        ("POST", "/login.php", _p("ana@correo.com", "mala1")),
        ("POST", "/login.php", _p("ana@correo.com", "mala2")),
        ("POST", "/login.php", _p("ana@correo.com", "mala3")),
        ("POST", "/login.php", _p("ana@correo.com", "clave-larga-1")),
        ("POST", "/login.php", _p("nadie@correo.com", "lo-que-sea"))],
       [lambda r: r.estado == 201 and r.cuerpo == "Registrado",
        lambda r: r.estado == 409,
        lambda r: r.estado == 422,
        lambda r: r.estado == 401 and r.cuerpo == "Credenciales inválidas",
        lambda r: r.estado == 302 and r.cabeceras["location"] == ["login.php"],
        lambda r: r.estado == 303 and r.cabeceras["location"] == ["panel.php"],
        "Hola, ana@correo.com",
        "$2y$ 60 false",
        lambda r: r.estado == 303,
        lambda r: r.estado == 401, lambda r: r.estado == 401, lambda r: r.estado == 401,
        lambda r: r.estado == 429 and r.cuerpo == "Cuenta bloqueada temporalmente",
        lambda r: r.estado == 401 and r.cuerpo == "Credenciales inválidas"])
ej(r'''
$h1 = password_hash("secreta", PASSWORD_DEFAULT);
$h2 = password_hash("secreta", PASSWORD_DEFAULT);
echo substr($h1, 0, 4), " ", strlen($h1), " ", var_export($h1 === $h2, true), "\n";
var_dump(password_verify("secreta", $h1), password_verify("secreta", $h2), password_verify("Secreta", $h1));
echo password_get_info($h1)["algoName"], " ", var_export(password_needs_rehash($h1, PASSWORD_DEFAULT), true), " ", var_export(password_needs_rehash($h1, PASSWORD_BCRYPT, ["cost" => 14]), true), "\n";
echo strlen(md5("secreta")), " ", md5("secreta") === md5("secreta") ? "md5 siempre igual" : "distinto", "\n";
echo strlen(bin2hex(random_bytes(16))), " ", var_export(hash_equals("abc", "abc"), true), " ", var_export(hash_equals("abc", "abd"), true), "\n";
$larga = str_repeat("a", 72);
var_dump(password_verify($larga . "XYZ", password_hash($larga, PASSWORD_BCRYPT)));
''', "$2y$ 60 false\nbool(true)\nbool(true)\nbool(false)\nbcrypt false true\n32 md5 siempre igual\n32 true false\nbool(true)")

leccion(59, "Contraseñas con hash y inicio de sesión", r'''
Guardar las contraseñas de los usuarios es una responsabilidad enorme. Si tu base de datos se filtra (y le ha pasado a empresas muy grandes), cada contraseña guardada en texto normal queda a la vista, y como la gente repite las claves en muchos sitios, el daño se extiende a otras cuentas. La regla es simple: **nunca guardes una contraseña, guarda su huella (hash)**.

Un hash es el resultado de pasar el texto por una función matemática de un solo sentido: es fácil calcular el hash de una contraseña, pero prácticamente imposible volver del hash a la contraseña. Para comprobar una clave, no «desencriptas» nada: calculas el hash de lo que escribió la persona y lo comparas con el guardado.

Pero no sirve cualquier función de hash. `md5` y `sha1` son muy rápidas (una tarjeta gráfica prueba miles de millones por segundo) y siempre dan el mismo resultado para el mismo texto, así que los atacantes tienen tablas enormes ya calculadas. Para contraseñas se usan funciones diseñadas para ser **lentas** y que agregan un valor aleatorio propio de cada contraseña (la sal, salt). PHP lo resuelve con dos funciones:

```
$h1 = password_hash("secreta", PASSWORD_DEFAULT);
$h2 = password_hash("secreta", PASSWORD_DEFAULT);
echo substr($h1, 0, 4), " ", strlen($h1), " ", var_export($h1 === $h2, true), "\n";
var_dump(password_verify("secreta", $h1), password_verify("secreta", $h2), password_verify("Secreta", $h1));
```

Salida:

```
$2y$ 60 false
bool(true)
bool(true)
bool(false)
```

Paso a paso:
`password_hash($clave, PASSWORD_DEFAULT)` devuelve un texto de 60 caracteres que empieza con `$2y$` (el algoritmo bcrypt). El texto contiene todo lo que hace falta: el algoritmo, el costo y la sal, además del hash
La misma contraseña dio **dos hashes distintos** (`$h1 === $h2` es falso) porque cada vez se usa una sal aleatoria distinta. Eso impide las tablas precalculadas
`password_verify($clave, $hash)` lee la sal del propio hash y comprueba si esa contraseña lo produce. Por eso las dos huellas distintas validan la misma clave, y `Secreta` con mayúscula no
`PASSWORD_DEFAULT` elige el mejor algoritmo disponible en esa versión de PHP: úsalo siempre y deja que PHP lo actualice con el tiempo. La columna de la base de datos debe poder guardar más de 60 caracteres (el valor por defecto puede crecer: se recomienda un campo de 255)

Para que un hash viejo se actualice cuando las recomendaciones cambian, existe `password_needs_rehash`. La idea: cada vez que alguien inicia sesión con éxito, si el hash guardado ya no cumple lo que hoy se recomienda, se vuelve a calcular y se guarda:

```
echo password_get_info($h1)["algoName"], " ", var_export(password_needs_rehash($h1, PASSWORD_DEFAULT), true), " ", var_export(password_needs_rehash($h1, PASSWORD_BCRYPT, ["cost" => 14]), true);
```

Muestra `bcrypt false true`: el hash es bcrypt y está al día con lo predeterminado, pero sería «viejo» si pidieras un costo mayor.

Para comparaciones de valores secretos que no son contraseñas (tokens, claves de API), se usa `hash_equals($conocido, $recibido)`, que tarda lo mismo aunque la diferencia esté al principio o al final (así no filtra información por el tiempo de respuesta). Y para generar valores aleatorios seguros (tokens, claves), `random_bytes()`; `bin2hex(random_bytes(16))` da 32 caracteres. Nunca uses `rand()` ni `mt_rand()` para algo de seguridad: son predecibles.

Dos detalles de bcrypt para saber: solo considera los primeros 72 bytes de la contraseña (una clave de 72 letras seguida de otras da el mismo hash que sin ellas), así que no tiene sentido pedir contraseñas larguísimas en este algoritmo; y no se debe limitar los caracteres permitidos: acepta espacios, tildes y símbolos.

Un sistema de inicio de sesión completo. Se junta todo lo aprendido: validar (lección 34), consultas preparadas (53), hash, sesiones (37) y cabeceras (35). Cinco archivos, probados con el servidor real:

`db.php` abre la conexión (una sola vez) y crea la tabla:

```
@@db.php@@
```

`registro.php` valida los datos, guarda el hash y responde con el código HTTP adecuado: 201 si se creó, 409 si el correo ya existía (la columna es `UNIQUE`), 422 si los datos no cumplen:

```
@@registro.php@@
```

`login.php` es el corazón:

```
@@login.php@@
```

`panel.php` (página privada) y `logout.php`:

```
@@panel.php@@
```

```
@@logout.php@@
```

Probado en el siguiente orden contra un servidor real: registrar `ana@correo.com` responde `201`; volver a registrarlo, `409`; un correo con contraseña de 5 letras, `422`; entrar con la clave equivocada, `401 Credenciales inválidas`; entrar a `panel.php` sin sesión, `302` al login; entrar con la clave correcta, `303` al panel; el panel muestra `Hola, ana@correo.com`; y al cerrar sesión, el panel vuelve a pedir el login. Revisando directamente la base de datos, lo que se guardó empieza con `$2y$`, mide 60 caracteres y **no** contiene la contraseña.

Las decisiones de seguridad de `login.php`, una por una:
Mensaje único: tanto si el correo no existe como si la clave es incorrecta, se responde lo mismo, `Credenciales inválidas`. Si dijeras «ese correo no existe», un atacante podría descubrir qué correos tienen cuenta (enumeración de usuarios)
Tiempo parecido: cuando el usuario no existe, se hace igualmente un `password_verify` contra un hash de relleno, para que responder tarde lo mismo y no delate si existe
Límite de intentos: cada fallo suma al contador del usuario, y al tercero la cuenta responde `429 Cuenta bloqueada temporalmente` incluso si la siguiente clave fuera correcta (en el ejemplo, tras tres claves malas, un intento con la clave correcta recibe `429`). Un bloqueo real suele durar unos minutos y se combina con un límite por dirección IP; si no, este diseño permitiría bloquear la cuenta de otra persona a propósito. Aquí queda simple para entender la idea
Un inicio de sesión correcto pone el contador en cero, **cambia el identificador de la sesión** (`session_regenerate_id(true)`, lección 37) y guarda solo el id y el correo (nunca el hash)
Redirige con `303` después de iniciar sesión, y cada página privada empieza revisando la sesión y termina con `exit` (lección 35)

Otras prácticas importantes: usa HTTPS siempre (sin él, la contraseña viaja a la vista de cualquiera en la red); no pongas reglas absurdas de contraseñas (la longitud importa más que exigir símbolos); ofrece restablecer la contraseña con un enlace de un solo uso y que caduca (`random_bytes`, guardando su hash), nunca enviando la contraseña por correo; y avisa por correo cuando cambie.

Errores comunes:
Guardar la contraseña en texto normal, con `md5`, `sha1` o con un hash «casero».
Comparar contraseñas con `===` o con `==`: usa `password_verify`.
Distinguir en el mensaje entre «usuario no existe» y «clave incorrecta».
No cambiar el id de sesión al iniciar sesión.
Poner un campo de 60 caracteres para el hash (se cortará si el algoritmo cambia).
Mandar la contraseña en la dirección (GET) o escribirla en un registro de errores.

Idea clave: guarda siempre `password_hash(...)` y comprueba con `password_verify(...)`; el inicio de sesión responde con un mensaje único, limita los intentos, regenera la sesión y protege cada página privada.
''', [
 P("¿Qué se imprime?", r'''
$h = password_hash("clave123", PASSWORD_DEFAULT);
var_dump(password_verify("clave123", $h), password_verify("clave124", $h), $h === "clave123");
''', "bool(true)\nbool(false)\nbool(false)", "bool(true)\nbool(true)\nbool(false)", "bool(false)\nbool(false)\nbool(false)"),
 F("Guarda la huella de la contraseña y comprueba un intento.", r'''
$hash = {{password_hash}}("miClave99", PASSWORD_DEFAULT);
echo {{password_verify}}("miClave99", $hash) ? "entra" : "no entra";
''', ["md5", "sha1", "hash_equals"], "entra"),
 O("Ordena la función que comprueba un inicio de sesión: obtiene el hash guardado del usuario (o vacío) y verifica la clave solo si hay hash.", [
   r'function entrar(array $usuarios, string $correo, string $clave): bool {', r'    $hash = $usuarios[$correo] ?? "";',
   r'    return $hash !== "" && password_verify($clave, $hash);', r'}'], "bool(true)\nbool(false)\nbool(false)",
   despues=r'''$usuarios = ["ana@correo.com" => password_hash("secreta1", PASSWORD_DEFAULT)];
var_dump(entrar($usuarios, "ana@correo.com", "secreta1"), entrar($usuarios, "ana@correo.com", "otra"), entrar($usuarios, "luis@correo.com", "secreta1"));'''),
 X("Este programa tiene guardado el hash de la contraseña «secreta», pero compara la clave escrita con el hash directamente y nunca deja entrar. Arréglalo.", f'''$hash = {subprocess.run(["php", "-r", 'echo password_hash("secreta", PASSWORD_DEFAULT);'], capture_output=True, text=True).stdout!r};
$clave = trim(fgets(STDIN));
echo $clave === $hash ? "entra" : "no entra";
''', f'''$hash = {subprocess.run(["php", "-r", 'echo password_hash("secreta", PASSWORD_DEFAULT);'], capture_output=True, text=True).stdout!r};
$clave = trim(fgets(STDIN));
echo password_verify($clave, $hash) ? "entra" : "no entra";
''', [(["secreta"], "entra"), (["otra"], "no entra")], "Para comprobar un hash hay una función hecha a propósito."),
 W("Reto: simulador de cuentas. Lee comandos hasta el final de la entrada: «registrar correo clave» (si la clave tiene menos de 8 caracteres muestra contraseña débil; si el correo ya existe, ya existe; si no, registrado) y «entrar correo clave» (muestra ok si es correcta; credenciales inválidas si el correo no existe o la clave es mala; y después de 3 fallos seguidos de ese correo, bloqueada para ese y los siguientes intentos, aunque la clave sea correcta). Guarda solo hashes y reinicia los fallos tras un ok.", [
   r'''
$usuarios = [];
$fallos = [];
while (($linea = fgets(STDIN)) !== false) {
    [$orden, $correo, $clave] = explode(" ", trim($linea));
    if ($orden === "registrar") {
        if (strlen($clave) < 8) {
            echo "contraseña débil\n";
        } elseif (isset($usuarios[$correo])) {
            echo "ya existe\n";
        } else {
            $usuarios[$correo] = password_hash($clave, PASSWORD_DEFAULT);
            $fallos[$correo] = 0;
            echo "registrado\n";
        }
        continue;
    }
    if (isset($fallos[$correo]) && $fallos[$correo] >= 3) {
        echo "bloqueada\n";
        continue;
    }
    if (isset($usuarios[$correo]) && password_verify($clave, $usuarios[$correo])) {
        $fallos[$correo] = 0;
        echo "ok\n";
    } else {
        if (isset($fallos[$correo])) {
            $fallos[$correo]++;
        }
        echo "credenciales inválidas\n";
    }
}
'''],
   [(["registrar ana@x.com corta", "registrar ana@x.com clave-larga", "registrar ana@x.com otra-larga-1", "entrar ana@x.com mala", "entrar ana@x.com clave-larga",
      "entrar ana@x.com m1", "entrar ana@x.com m2", "entrar ana@x.com m3", "entrar ana@x.com clave-larga", "entrar zoe@x.com lo-que-sea"],
     "contraseña débil\nregistrado\nya existe\ncredenciales inválidas\nok\ncredenciales inválidas\ncredenciales inválidas\ncredenciales inválidas\nbloqueada\ncredenciales inválidas"),
    (["entrar a@x.com x"], "credenciales inválidas")],
   "Guarda password_hash en un arreglo por correo y cuenta los fallos por correo."),
], "Por qué no se guardan contraseñas en texto ni con `md5`/`sha1`, `password_hash` (sal automática y `$2y$`), `password_verify`, `password_needs_rehash`, `hash_equals`, `random_bytes`, el límite de 72 bytes de bcrypt, y el flujo completo de registro, inicio de sesión (mensaje único, tiempo parecido, límite de intentos, `session_regenerate_id`), panel y cierre.",
   "Sesiones y cabeceras (lecciones 35 a 37), validación (lección 34), consultas preparadas y PDO (lecciones 52 y 53) y seguridad general (lección 58).")

# ---------------------------------------------------------------- 60
CSRF = {
    "transferir.php": '''<?php
session_start();
if (empty($_SESSION["csrf"])) {
    $_SESSION["csrf"] = bin2hex(random_bytes(32));
}
if ($_SERVER["REQUEST_METHOD"] === "POST") {
    $enviado = $_POST["csrf"] ?? "";
    if (!is_string($enviado) || !hash_equals($_SESSION["csrf"], $enviado)) {
        http_response_code(403);
        exit("Petición no válida");
    }
    exit("Transferido: " . (int) ($_POST["monto"] ?? 0));
}
?>
<form method="post">
  <input type="hidden" name="csrf" value="<?= htmlspecialchars($_SESSION["csrf"]) ?>">
  <input name="monto">
  <button>Transferir</button>
</form>
''',
    "seguridad.php": '''<?php
ini_set("session.use_strict_mode", "1");
session_set_cookie_params([
    "lifetime" => 0,
    "path" => "/",
    "httponly" => true,
    "samesite" => "Lax",
]);
session_start();
header("X-Frame-Options: DENY");
header("X-Content-Type-Options: nosniff");
header("Referrer-Policy: same-origin");
header("Content-Security-Policy: default-src 'self'");

const INACTIVIDAD_MAXIMA = 1800;
$ahora = time();
if (isset($_SESSION["ultimo"]) && $ahora - $_SESSION["ultimo"] > INACTIVIDAD_MAXIMA) {
    $_SESSION = [];
    session_regenerate_id(true);
}
$_SESSION["ultimo"] = $ahora;
echo "ok";
''',
    "vieja.php": '''<?php
session_start();
$_SESSION["usuario"] = "ana";
$_SESSION["ultimo"] = time() - 5000;
echo "marcada";
''',
    "reciente.php": '''<?php
session_start();
$_SESSION["usuario"] = "ana";
$_SESSION["ultimo"] = time();
echo "marcada";
''',
    "nueva.php": '''<?php
require __DIR__ . "/seguridad.php";
echo isset($_SESSION["usuario"]) ? " sigue ana" : " sesión vaciada";
''',
}
ARCH_POR_LECCION[60] = CSRF
_tok = lambda prev: {"csrf": re.search(r'name="csrf" value="([0-9a-f]+)"', prev[0].cuerpo).group(1), "monto": "50"}
ej_web(CSRF,
       [("GET", "/transferir.php"),
        ("POST", "/transferir.php", _tok),
        ("POST", "/transferir.php", {"monto": "50"}),
        ("POST", "/transferir.php", {"csrf": "falso", "monto": "50"}),
        ("POST", "/transferir.php", [("csrf[]", "x"), ("monto", "50")])],
       [lambda r: re.search(r'name="csrf" value="[0-9a-f]{64}"', r.cuerpo) is not None,
        "Transferido: 50",
        lambda r: r.estado == 403 and r.cuerpo == "Petición no válida",
        lambda r: r.estado == 403,
        lambda r: r.estado == 403])
ej_web(CSRF, [("GET", "/seguridad.php", None, {"Cookie": "PHPSESSID=abcdefghijklmnopqrstuvwxyz123456"})],
       [lambda r: (r.cuerpo == "ok" and r.cabeceras["x-frame-options"] == ["DENY"] and r.cabeceras["x-content-type-options"] == ["nosniff"]
                   and r.cabeceras["referrer-policy"] == ["same-origin"] and "default-src 'self'" in r.cabeceras["content-security-policy"][0]
                   and "HttpOnly" in r.cabeceras["set-cookie"][0] and "SameSite=Lax" in r.cabeceras["set-cookie"][0]
                   and "abcdefghijklmnopqrstuvwxyz123456" not in r.cabeceras["set-cookie"][0])])
ej_web(CSRF, [("GET", "/vieja.php"), ("GET", "/nueva.php")], ["marcada", "ok sesión vaciada"])
ej_web(CSRF, [("GET", "/reciente.php"), ("GET", "/nueva.php")], ["marcada", "ok sigue ana"])
ej(r'''
function nuevoToken(): string {
    return bin2hex(random_bytes(32));
}
function tokenValido(array $sesion, mixed $recibido): bool {
    return isset($sesion["csrf"]) && is_string($recibido) && $sesion["csrf"] !== "" && hash_equals($sesion["csrf"], $recibido);
}
$sesion = ["csrf" => nuevoToken()];
echo strlen($sesion["csrf"]), " ", var_export(nuevoToken() === nuevoToken(), true), "\n";
var_dump(tokenValido($sesion, $sesion["csrf"]), tokenValido($sesion, "falso"), tokenValido($sesion, ""), tokenValido([], ""), tokenValido($sesion, ["x"]));
''', "64 false\nbool(true)\nbool(false)\nbool(false)\nbool(false)\nbool(false)")

leccion(60, "CSRF y sesiones seguras", r'''
Tu banco tiene una página que transfiere dinero con un formulario enviado por POST. Tú iniciaste sesión, y tu navegador guarda la cookie de sesión. Ahora visitas otra página, de otra persona, que contiene en secreto un formulario hacia el banco con el destino y el monto escogidos por el atacante, y que se envía solo al cargar. Tu navegador, obediente, envía la petición **con tu cookie de sesión**, porque va dirigida al banco. El banco ve una sesión válida y ejecuta la transferencia. Ese ataque se llama CSRF (cross-site request forgery, «falsificación de petición entre sitios»), y funciona porque el servidor no puede distinguir una petición que **tú quisiste** hacer de una que el navegador hizo **por ti** sin que lo supieras.

La defensa clásica es un token CSRF: un valor aleatorio, secreto e impredecible, que el servidor entrega **dentro del formulario legítimo** y que exige de vuelta al recibirlo. Una página maliciosa de otro sitio no puede leerlo (el navegador no se lo permite) y por lo tanto no puede incluirlo.

```
@@transferir.php@@
```

Cómo funciona:
La primera vez que se pide la página, se crea el token en la sesión: `bin2hex(random_bytes(32))`, que son 64 caracteres hexadecimales impredecibles
El token viaja en un campo oculto del formulario (`<input type="hidden" name="csrf" ...>`), escapado con `htmlspecialchars` por costumbre
Al llegar un POST, se compara el token enviado con el de la sesión usando `hash_equals` (comparación de tiempo constante). Si no coinciden, se responde `403 Petición no válida` y no se hace nada
También se comprueba que el valor sea un texto (`is_string`): si alguien enviara `csrf[]=x`, llegaría un arreglo y `hash_equals` daría un error

Probado con un servidor real: la primera visita muestra el formulario con un campo oculto de 64 caracteres hexadecimales; enviarlo con ese token responde `Transferido: 50`; enviar el mismo POST **sin** token, con un token falso o con un arreglo en vez de texto responde `403`.

Detalles que importan:
El token debe ser distinto para cada sesión, y se verifica en **todo** formulario que cambie algo (POST, y también `PUT`, `DELETE`, `PATCH` si los usas). Por eso nunca se cambia nada con un `GET` (si un enlace borra cosas, una imagen en otra página puede dispararlo)
Un error típico es aceptar la petición cuando **no hay** token en ninguno de los dos lados: si comparas `$_POST["csrf"] ?? ""` con `$_SESSION["csrf"] ?? ""`, dos textos vacíos son iguales y se acepta. Un token ausente o vacío debe rechazarse
Muchos frameworks lo hacen automáticamente (Laravel agrega y revisa el token por ti), pero ahora sabes qué hay detrás
Las páginas con **API y JSON** protegidas por `Authorization: Bearer ...` (en vez de cookies) no sufren CSRF, porque el navegador no envía esa cabecera solo

Una segunda defensa, aportada por el propio navegador, es la cookie `SameSite`. Con `SameSite=Lax` el navegador no envía la cookie de sesión en peticiones POST que se originan desde otro sitio, lo que corta la mayoría de estos ataques. Se combinan las dos: no dependas de una sola defensa.

Endurecer las sesiones. El resto de buenas prácticas, juntas en un archivo `seguridad.php` que cada página incluiría antes de usar la sesión:

```
@@seguridad.php@@
```

Qué hace cada cosa, comprobado con el servidor real:
`session.use_strict_mode` hace que PHP **ignore** un identificador de sesión que el visitante invente. Si alguien envía `PHPSESSID=abcdefghijklmnopqrstuvwxyz123456`, PHP no lo adopta: crea otro y lo entrega en `Set-Cookie`. Esto evita la fijación de sesión (lección 37)
`session_set_cookie_params` fija la cookie: `httponly` (JavaScript no puede leerla, así un XSS no la roba), `samesite => Lax` y, en un sitio con HTTPS, `"secure" => true` (solo viaja cifrada; no se activa en estos ejemplos porque se probaron sin HTTPS). `lifetime => 0` es una cookie que desaparece al cerrar el navegador
Las cabeceras de seguridad: `X-Frame-Options: DENY` (impide que otro sitio te muestre dentro de un marco para engañar con clics, el clickjacking), `X-Content-Type-Options: nosniff` (el navegador no adivina el tipo de los archivos), `Referrer-Policy: same-origin` (no filtra tus direcciones a otros sitios) y `Content-Security-Policy` (le dice al navegador de dónde puede cargar scripts, estilos e imágenes; con `default-src 'self'` solo de tu propio sitio, lo que reduce mucho el daño de un XSS)
La caducidad por inactividad: se guarda la hora de la última visita en la sesión y, si pasó más de media hora, se vacía la sesión y se cambia su id. Una sesión con el usuario `ana` marcada como vieja (`ultimo` 5000 segundos atrás), al abrirse con `seguridad.php`, ya **no** tiene al usuario: se descartó; una sesión reciente sí lo conserva. Las sesiones abandonadas no deben vivir para siempre
Al cerrar sesión (lección 59): vacía `$_SESSION`, `session_destroy()` y redirige. Al iniciar sesión o subir de privilegios: `session_regenerate_id(true)`

Una checklist de producción para cerrar el tema de seguridad:
HTTPS en todo el sitio, con la cookie `secure` y la cabecera `Strict-Transport-Security`
`display_errors` apagado y los errores a un archivo de registro; `expose_php` apagado
PHP y los paquetes actualizados (`composer update` periódicamente; Composer avisa de paquetes con fallos conocidos)
Credenciales fuera del código y fuera del repositorio
Copias de seguridad probadas
Permisos mínimos: el usuario de la base de datos de la aplicación no debería poder borrar tablas

Todo esto es una base, no un final: la seguridad es un trabajo continuo, y conviene que alguien más revise tu código. Los 10 riesgos más frecuentes están reunidos en la lista pública de OWASP, que puedes consultar para seguir aprendiendo.

Errores comunes:
Un token CSRF fijo para todos o que se puede predecir (`md5(time())`).
No exigir el token cuando viene vacío o falta.
Cambiar datos con peticiones GET.
Guardar el token en una cookie legible por el atacante en vez de en la sesión del servidor.
Activar `secure` en la cookie y probar sin HTTPS: la cookie nunca se envía y «no funciona el login».
Pensar que con una sola defensa (solo `SameSite`, solo el token) basta.

Idea clave: un token CSRF secreto en la sesión y en cada formulario (comparado con `hash_equals`) impide que otro sitio actúe en tu nombre; endurece las sesiones con modo estricto, cookies `HttpOnly` y `SameSite`, cabeceras de seguridad y caducidad por inactividad.
''', [
 P("¿Qué se imprime?", r'''
$t = bin2hex(random_bytes(32));
echo strlen($t), " ", var_export($t === bin2hex(random_bytes(32)), true);
''', "64 false", "32 false", "64 true"),
 F("Compara el token recibido con el de la sesión de forma segura.", r'''
$sesion = ["csrf" => "abc123"];
$recibido = "abc123";
echo {{hash_equals}}($sesion["csrf"], {{$recibido}}) ? "aceptado" : "rechazado";
''', ["md5", "$sesion", "strcmp"], "aceptado"),
 O("Ordena la función que valida el token: debe existir en la sesión, ser un texto no vacío y coincidir.", [
   r'function tokenValido(array $sesion, mixed $recibido): bool {',
   r'    if (!isset($sesion["csrf"]) || !is_string($recibido)) {', r'        return false;', r'    }',
   r'    return $recibido !== "" && hash_equals($sesion["csrf"], $recibido);'], "bool(true)\nbool(false)\nbool(false)",
   despues=r'''}
$s = ["csrf" => "t0k3n"];
var_dump(tokenValido($s, "t0k3n"), tokenValido($s, "otro"), tokenValido([], "x"));'''),
 X("Este programa debería rechazar la petición cuando no hay ningún token (ni en la sesión ni en el formulario), pero la acepta porque compara dos textos vacíos. Arréglalo.", r'''
$_SESSION = [];
$_POST = [];
$esperado = $_SESSION["csrf"] ?? "";
$recibido = $_POST["csrf"] ?? "";
echo $esperado === $recibido ? "aceptado" : "rechazado";
''', r'''
$_SESSION = [];
$_POST = [];
$esperado = $_SESSION["csrf"] ?? "";
$recibido = $_POST["csrf"] ?? "";
echo $esperado !== "" && hash_equals($esperado, $recibido) ? "aceptado" : "rechazado";
''', [([], "rechazado")], "Un token ausente o vacío nunca debe contar como válido."),
 W("Reto: formulario con token de un solo uso. Lee comandos hasta el final de la entrada: «formulario» genera un token nuevo (muestra token generado); «enviar bueno» usa el token actual; «enviar viejo» usa el último token ya aceptado (si no hay, uno vacío); «enviar malo» usa un valor falso. Cada envío muestra aceptado o rechazado. Un token aceptado se consume: después hay que pedir otro formulario y el consumido queda como «viejo». Un envío sin haber pedido formulario antes se rechaza.", [
   r'''
$actual = null;
$ultimoUsado = "";
while (($linea = fgets(STDIN)) !== false) {
    $partes = explode(" ", trim($linea));
    if ($partes[0] === "formulario") {
        $actual = bin2hex(random_bytes(16));
        echo "token generado\n";
        continue;
    }
    $recibido = match ($partes[1]) {
        "bueno" => $actual ?? "",
        "viejo" => $ultimoUsado,
        default => "falso",
    };
    if ($actual !== null && $recibido !== "" && hash_equals($actual, $recibido)) {
        $ultimoUsado = $actual;
        $actual = null;
        echo "aceptado\n";
    } else {
        echo "rechazado\n";
    }
}
'''],
   [(["enviar bueno", "formulario", "enviar malo", "enviar bueno", "enviar bueno", "enviar viejo", "formulario", "enviar viejo", "enviar bueno"],
     "rechazado\ntoken generado\nrechazado\naceptado\nrechazado\nrechazado\ntoken generado\nrechazado\naceptado"),
    (["formulario", "enviar viejo"], "token generado\nrechazado")],
   "Guarda el token actual y el último consumido; compara con hash_equals y exige que no esté vacío."),
], "El ataque CSRF, tokens CSRF con `random_bytes` y `hash_equals`, la cookie `SameSite`, el modo estricto de sesiones, `session_set_cookie_params` (`httponly`, `samesite`, `secure`), cabeceras de seguridad (`X-Frame-Options`, `nosniff`, `Referrer-Policy`, `Content-Security-Policy`), caducidad por inactividad y una checklist de producción.",
   "Sesiones y cabeceras (lecciones 35 a 37), inicio de sesión y `hash_equals` (lección 59) y XSS (lección 58).")
