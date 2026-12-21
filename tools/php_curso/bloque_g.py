"""Bloque G — La web (lecciones 31 a 38).

Los ejemplos de la teoría se verifican con `php -S` (servidor integrado) y peticiones HTTP reales.
Los ejercicios simulan la petición con arreglos (`$_GET`, `$_POST`, `$_COOKIE`, `$_SESSION`), porque
la app todavía no tiene navegador interno."""
from comun import *

# ---------------------------------------------------------------- 31
LISTA = r'''<?php
$frutas = ["manzana", "pera", "uva"];
$titulo = "Mis frutas";
?>
<!DOCTYPE html>
<html lang="es">
<head><meta charset="utf-8"><title><?= $titulo ?></title></head>
<body>
  <h1><?= $titulo ?></h1>
  <ul>
  <?php foreach ($frutas as $fruta): ?>
    <li><?= $fruta ?></li>
  <?php endforeach; ?>
  </ul>
  <p>Hay <?= count($frutas) ?> frutas.</p>
</body>
</html>
'''
ej_web({"lista.php": LISTA, "info.php": '<?php\necho $_SERVER["REQUEST_METHOD"], " ", $_SERVER["REQUEST_URI"], " ", PHP_SAPI;'},
       [("GET", "/lista.php"), ("GET", "/info.php?x=1")],
       ['''<!DOCTYPE html>
<html lang="es">
<head><meta charset="utf-8"><title>Mis frutas</title></head>
<body>
  <h1>Mis frutas</h1>
  <ul>
      <li>manzana</li>
      <li>pera</li>
      <li>uva</li>
    </ul>
  <p>Hay 3 frutas.</p>
</body>
</html>''', "GET /info.php?x=1 cli-server"])
ej(r'''
echo PHP_SAPI, "\n";
$etiquetas = ["uno", "dos"];
echo "<ul>\n";
foreach ($etiquetas as $e) {
    echo "  <li>$e</li>\n";
}
echo "</ul>";
''', "cli\n<ul>\n  <li>uno</li>\n  <li>dos</li>\n</ul>")

leccion(31, "PHP dentro de HTML y el servidor integrado", r'''
Hasta aquí tus programas se ejecutaban en la consola y mostraban texto. Ahora damos el paso a la web, que es para lo que PHP nació. Una página web es un archivo HTML que el navegador dibuja. Con PHP, el HTML se puede generar: el servidor ejecuta tu código, y lo que `echo` escribe (más el HTML que haya fuera de las etiquetas PHP) viaja al navegador.

Esta es la idea del restaurante de la lección 1: el navegador pide una página, el servidor ejecuta el `.php` y le devuelve solo el resultado. El visitante nunca ve tu código PHP, solo el HTML que produjo.

Para practicar, PHP trae un servidor de pruebas. En una carpeta con tus archivos escribe en la consola:

```
php -S localhost:8000
```

y abre `http://localhost:8000/lista.php` en el navegador. Cada archivo `.php` de esa carpeta es una página. (Un servidor real, como Apache o Nginx, hace lo mismo, pero para trabajar en tu computadora el integrado es suficiente.)

En un archivo `.php` puedes mezclar HTML y PHP. Lo que está fuera de `<?php ... ?>` se envía tal cual, y `<?= $x ?>` es un atajo para `<?php echo $x; ?>`:

```
<?php
$frutas = ["manzana", "pera", "uva"];
$titulo = "Mis frutas";
?>
<!DOCTYPE html>
<html lang="es">
<head><meta charset="utf-8"><title><?= $titulo ?></title></head>
<body>
  <h1><?= $titulo ?></h1>
  <ul>
  <?php foreach ($frutas as $fruta): ?>
    <li><?= $fruta ?></li>
  <?php endforeach; ?>
  </ul>
  <p>Hay <?= count($frutas) ?> frutas.</p>
</body>
</html>
```

El navegador recibe este HTML (sin rastro de PHP):

```
<!DOCTYPE html>
<html lang="es">
<head><meta charset="utf-8"><title>Mis frutas</title></head>
<body>
  <h1>Mis frutas</h1>
  <ul>
      <li>manzana</li>
      <li>pera</li>
      <li>uva</li>
    </ul>
  <p>Hay 3 frutas.</p>
</body>
</html>
```

Paso a paso:
El primer bloque `<?php ... ?>` prepara los datos y no escribe nada
`<?= $titulo ?>` escribe el título dentro de la etiqueta `<title>` y dentro del `<h1>`
`<?php foreach (...): ?> ... <?php endforeach; ?>` repite el trozo de HTML que hay entre las dos etiquetas, una vez por fruta. Esa es la sintaxis alternativa de las estructuras de control (con dos puntos y `endforeach` en lugar de llaves), que se usa en los archivos con mucho HTML porque es más fácil de leer que `}`. Existen también `if (...): ... elseif: ... else: ... endif;` y `for (...): ... endfor;`, `while (...): ... endwhile;`
La sangría del resultado queda un poco rara; al navegador no le importa, porque el HTML ignora los espacios sobrantes

Dos diferencias importantes con la consola:
En HTML los saltos de línea (`\n`) se ven como un simple espacio. Para un salto visible hay que escribir una etiqueta (`<br>`, `<p>`, `<li>`...). Los `\n` siguen sirviendo para que el código fuente del HTML se lea ordenado.
Hay información sobre la petición en `$_SERVER`: `$_SERVER["REQUEST_METHOD"]` dice si la petición fue `GET` o `POST` y `$_SERVER["REQUEST_URI"]` dice qué dirección se pidió. La constante `PHP_SAPI` dice cómo se está ejecutando PHP: `cli` en la consola y `cli-server` con `php -S`. Al pedir `/info.php?x=1`, una página que escriba esos tres datos muestra: `GET /info.php?x=1 cli-server`.

Cómo practicamos en esta app. El teléfono no tiene un servidor ni un navegador conectados a tu código, así que en los ejercicios de las lecciones de la web **simulamos la petición**: en lugar de que el navegador llene `$_GET` o `$_POST`, el programa los llena con los datos de entrada, y a partir de ahí el código es el mismo que escribirías en una página real. Todo lo que aprendas se traslada tal cual a un servidor de verdad. Los ejemplos de la teoría sí fueron ejecutados con `php -S` y peticiones reales.

Generar HTML desde el código también es muy común (por ejemplo, desde una función). Mira cómo se construye una lista con `echo`:

```
echo "<ul>\n";
foreach ($etiquetas as $e) {
    echo "  <li>$e</li>\n";
}
echo "</ul>";
```

Con `["uno", "dos"]` produce el HTML `<ul>`, `<li>uno</li>`, `<li>dos</li>` y `</ul>` en líneas separadas.

Errores comunes:
Guardar el archivo como `.html` en vez de `.php`: el servidor no ejecuta el PHP y lo muestra como texto.
Abrir el archivo con doble clic (dirección `file://...`) en vez de pasar por el servidor (`http://localhost:8000/...`): el PHP no se ejecuta.
Poner texto o espacios antes de `<?php`: ya salió contenido, y más adelante `header()` dará error (lección 35).
Olvidar `endforeach;` o `endif;` con la sintaxis alternativa: error de sintaxis al final del archivo.
Confundir PHP, que se ejecuta una vez en el servidor, con JavaScript, que reacciona en el navegador cuando el visitante hace clic: PHP ya terminó cuando la página llega.

Idea clave: el servidor ejecuta el `.php` y envía solo el HTML resultante; `<?= ?>` escribe un valor, la sintaxis alternativa (`foreach: ... endforeach;`) mezcla bien con el HTML, y `$_SERVER` informa de la petición.
''', [
 P("¿Qué se imprime?", r'''
$items = ["a", "b"];
foreach ($items as $i) {
    echo "<li>$i</li>";
}
''', "<li>a</li><li>b</li>", "<li>a b</li>", "<ul>a</ul><ul>b</ul>"),
 F("Escribe un párrafo con el texto de la variable.", r'''
$texto = "Hola";
echo {{"<p>"}} . $texto . {{"</p>"}};
''', ["<p/>", "</ p>", "p"], "<p>Hola</p>"),
 O("Ordena el programa que escribe una lista HTML.", [
   r'echo "<ul>\n";', r'foreach (["a", "b"] as $x) {', r'    echo "  <li>$x</li>\n";', r'}', r'echo "</ul>";'],
   "<ul>\n  <li>a</li>\n  <li>b</li>\n</ul>"),
 X("Este programa debería escribir un párrafo bien cerrado (<p>Hola</p>), pero el navegador se confundiría. Arréglalo.", r'''
$texto = trim(fgets(STDIN));
echo "<p>" . $texto . "<p>";
''', r'''
$texto = trim(fgets(STDIN));
echo "<p>" . $texto . "</p>";
''', [(["Hola"], "<p>Hola</p>"), (["Adiós"], "<p>Adiós</p>")], "Mira la etiqueta de cierre."),
 W("Reto: lee N y luego N elementos. Muestra una lista HTML: una línea <ul>, una línea <li>…</li> con dos espacios de sangría por elemento, y una línea </ul>. Si N es 0, muestra solo <p>Sin elementos</p>.", [
   r'''
$n = (int) trim(fgets(STDIN));
if ($n === 0) {
    echo "<p>Sin elementos</p>";
} else {
    echo "<ul>\n";
    for ($i = 0; $i < $n; $i++) {
        echo "  <li>" . trim(fgets(STDIN)) . "</li>\n";
    }
    echo "</ul>";
}
'''],
   [(["2", "pan", "leche"], "<ul>\n  <li>pan</li>\n  <li>leche</li>\n</ul>"), (["0"], "<p>Sin elementos</p>"),
    (["1", "té"], "<ul>\n  <li>té</li>\n</ul>")],
   "Cada <li> lleva dos espacios al principio y termina con un salto de línea."),
], "Cómo se ejecuta PHP en un servidor, `php -S`, mezclar PHP y HTML, `<?= ?>`, la sintaxis alternativa (`foreach:`/`endforeach;`, `if:`/`endif;`), `$_SERVER[\"REQUEST_METHOD\"]` y `REQUEST_URI`, `PHP_SAPI`, y cómo se simulan las peticiones en los ejercicios de esta app.",
   "`echo` y el HTML generado (lecciones 1 y 3), `foreach` (lección 12) y las funciones (lección 17).")

# ---------------------------------------------------------------- 32
SALUDO = r'''<?php
$nombre = trim($_GET["nombre"] ?? "");
$edad = (int) ($_GET["edad"] ?? 0);
if ($nombre === "") {
    echo "Escribe tu nombre";
} else {
    echo "Hola, ", $nombre, ". El año que viene tendrás ", $edad + 1, ".";
}
'''
FORM_GET = r'''<form method="get" action="saludo.php">
  <input name="nombre">
  <input name="edad" type="number">
  <button>Saludar</button>
</form>
'''
ej_web({"saludo.php": SALUDO, "buscar.html": FORM_GET},
       [("GET", "/saludo.php?nombre=Ana&edad=20"), ("GET", "/saludo.php"),
        ("GET", "/saludo.php?nombre=Luis%20P%C3%A9rez&edad=x"), ("GET", "/saludo.php?nombre=%20%20&edad=5")],
       ["Hola, Ana. El año que viene tendrás 21.", "Escribe tu nombre",
        "Hola, Luis Pérez. El año que viene tendrás 1.", "Escribe tu nombre"])
ej(r'''
echo http_build_query(["q" => "café con leche", "pag" => 2]), "\n";
echo urlencode("a b&c=d/é"), " ", rawurlencode("a b"), " ", urldecode("a+b%26c"), "\n";
parse_str("nombre=Ana&edad=20&gustos[]=cine&gustos[]=musica", $get);
echo $get["nombre"], " ", $get["edad"] + 1, " ", implode("+", $get["gustos"]), " ", count($get), "\n";
$url = parse_url("https://ejemplo.com:8080/ruta/pagina.php?x=1&y=2#fin");
echo $url["host"], " ", $url["path"], " ", $url["query"], " ", $url["fragment"], "\n";
''', "q=caf%C3%A9+con+leche&pag=2\na+b%26c%3Dd%2F%C3%A9 a%20b a b&c\nAna 21 cine+musica 3\nejemplo.com /ruta/pagina.php x=1&y=2 fin")

leccion(32, "Formularios con GET", r'''
Un formulario es la forma en que una página web recibe datos del visitante: un buscador, un registro, un comentario. Tiene dos partes: el HTML que dibuja los campos, y el PHP que recibe lo que se escribió. Empezamos por el método más simple, GET.

```
<form method="get" action="saludo.php">
  <input name="nombre">
  <input name="edad" type="number">
  <button>Saludar</button>
</form>
```

Cuando el visitante pulsa el botón, el navegador pide la página que indica `action` agregando los datos al final de la dirección, después de un signo `?`:

```
saludo.php?nombre=Ana&edad=20
```

Esa parte (`nombre=Ana&edad=20`) se llama cadena de consulta (query string): pares `campo=valor` separados por `&`. Los campos que cuentan son los que tienen atributo `name`, y ese nombre es la clave con la que PHP los guarda en el arreglo `$_GET`.

```
<?php
$nombre = trim($_GET["nombre"] ?? "");
$edad = (int) ($_GET["edad"] ?? 0);
if ($nombre === "") {
    echo "Escribe tu nombre";
} else {
    echo "Hola, ", $nombre, ". El año que viene tendrás ", $edad + 1, ".";
}
```

Resultados al pedir distintas direcciones (ejecutados con el servidor real):

```
/saludo.php?nombre=Ana&edad=20             →  Hola, Ana. El año que viene tendrás 21.
/saludo.php                                →  Escribe tu nombre
/saludo.php?nombre=Luis%20P%C3%A9rez&edad=x →  Hola, Luis Pérez. El año que viene tendrás 1.
/saludo.php?nombre=%20%20&edad=5           →  Escribe tu nombre
```

Lo que debes aprender de este ejemplo:
`$_GET` es un arreglo asociativo que PHP llena solo (por eso se llama superglobal: existe en cualquier parte, incluso dentro de funciones)
Un dato puede **no existir** (la segunda petición no trae nada). Por eso se lee con `??`, que da un valor por defecto sin avisos
Todo lo que llega es **texto**: la edad `"20"` hay que convertirla con `(int)`. Y un valor que no es número (`x`) se convierte en 0 sin avisar, como vimos en la lección 4
El visitante controla lo que llega: `trim` quita espacios, y jamás se debe confiar en el contenido sin revisarlo (lección 34)
Los caracteres especiales viajan codificados: el espacio se escribe `%20` o `+`, y la `é` es `%C3%A9`. PHP los decodifica solo al llenar `$_GET`

Funciones para direcciones. Para construir direcciones con datos variables, no pegues textos a mano: usa `http_build_query`, que codifica todo bien. Y para el camino inverso hay `parse_str`:

```
echo http_build_query(["q" => "café con leche", "pag" => 2]), "\n";
parse_str("nombre=Ana&edad=20&gustos[]=cine&gustos[]=musica", $get);
echo $get["nombre"], " ", $get["edad"] + 1, " ", implode("+", $get["gustos"]), " ", count($get), "\n";
```

Salida:

```
q=caf%C3%A9+con+leche&pag=2
Ana 21 cine+musica 3
```

`parse_str` es justo lo que PHP hace al recibir la petición: convierte una cadena de consulta en un arreglo (aquí en `$get`). Lo usaremos en los ejercicios para simular peticiones GET. Otras funciones de utilidad: `urlencode` y `urldecode` para codificar y decodificar un texto suelto, y `parse_url` para separar una dirección completa en sus partes (`host`, `path`, `query`, `fragment`).

Cuándo usar GET. Los datos viajan visibles en la dirección: se guardan en el historial, en los marcadores, y se pueden copiar y compartir. Eso es perfecto para búsquedas, filtros y paginación (`?q=gatos&pag=3`), porque el enlace reproduce el resultado. Pero es un mal método para contraseñas, datos personales o acciones que cambian algo (borrar, comprar): para eso se usa POST (lección siguiente). Además la dirección tiene un límite de longitud.

Errores comunes:
Leer `$_GET["x"]` sin comprobar que existe: `Warning: Undefined array key "x"` si alguien entra a la página sin parámetros.
Olvidar el atributo `name` en un campo: no se envía.
Olvidar convertir el número y comparar `"5" === 5`.
Confiar en lo que llega: en `?id=5` puede llegar `?id=abc` o `?id=-1`. Siempre se valida.
Escribir a mano `?q=` + texto del usuario sin codificarlo (se rompe con `&` o `#`): usa `http_build_query`.

Idea clave: `$_GET` contiene los datos de la dirección; siempre llegan como texto y pueden faltar, así que se leen con `??`, se convierten y se validan.
''', [
 P("¿Qué se imprime?", r'''
parse_str("a=1&b=hola", $r);
echo $r["b"], count($r);
''', "hola2", "hola1", "1hola"),
 F("Construye la dirección de búsqueda con sus parámetros.", r'''
echo "?" . {{http_build_query}}(["q" => "pan", "pag" => {{2}}]);
''', ["parse_str", "urlencode", "pag"], "?q=pan&pag=2"),
 O("Ordena el programa: interpreta la cadena de consulta y muestra el nombre y la edad del año siguiente.", [
   r'$consulta = "nombre=Ana&edad=20";', r'parse_str($consulta, $datos);', r'$edad = (int) $datos["edad"];',
   r'echo $datos["nombre"], " ", $edad + 1;'], "Ana 21"),
 X("Este programa debería saludar por el nombre de la cadena de consulta o a «invitado» si no viene, pero da un aviso cuando falta. Arréglalo.", r'''
parse_str(trim(fgets(STDIN)), $get);
echo "Hola, " . $get["nombre"];
''', r'''
parse_str(trim(fgets(STDIN)), $get);
echo "Hola, " . ($get["nombre"] ?? "invitado");
''', [(["nombre=Ana"], "Hola, Ana"), (["edad=5"], "Hola, invitado")], "Un dato de GET puede no existir."),
 W("Reto: simula un buscador. Lee una cadena de consulta (puede estar vacía). Si no hay q o está vacía, muestra: Escribe algo para buscar. Si hay, muestra: Buscando X (página N), donde N sale de pag (por defecto 1, y nunca menor que 1).", [
   r'''
parse_str(trim(fgets(STDIN)), $get);
$q = trim($get["q"] ?? "");
$pagina = max(1, (int) ($get["pag"] ?? 1));
if ($q === "") {
    echo "Escribe algo para buscar";
} else {
    echo "Buscando $q (página $pagina)";
}
'''],
   [(["q=gatos&pag=3"], "Buscando gatos (página 3)"), (["q=gatos"], "Buscando gatos (página 1)"),
    ([""], "Escribe algo para buscar"), (["pag=2"], "Escribe algo para buscar"),
    (["q=a&pag=-5"], "Buscando a (página 1)"), (["q=perros&pag=x"], "Buscando perros (página 1)")],
   "Lee con ?? y limita la página con max(1, ...)."),
], "Formularios HTML con `method=\"get\"` y `action`, la cadena de consulta, `$_GET` y `??`, que todo llega como texto, `http_build_query`, `parse_str`, `urlencode`, `urldecode`, `parse_url`, cuándo usar GET y la regla de no confiar en lo que llega.",
   "PHP dentro de HTML y `$_SERVER` (lección 31), conversión de tipos (lección 4), el operador `??` (lección 5) y arreglos asociativos (lección 13).")

# ---------------------------------------------------------------- 33
REGISTRO = r'''<?php
$mensaje = "";
if ($_SERVER["REQUEST_METHOD"] === "POST") {
    $nombre = trim($_POST["nombre"] ?? "");
    $gustos = $_POST["gustos"] ?? [];
    $lista = count($gustos) > 0 ? implode(", ", $gustos) : "ninguno";
    $mensaje = "Gracias, $nombre. Gustos: $lista";
}
?>
<form method="post">
  <input name="nombre">
  <label><input type="checkbox" name="gustos[]" value="cine"> Cine</label>
  <label><input type="checkbox" name="gustos[]" value="musica"> Música</label>
  <button>Enviar</button>
</form>
<p><?= $mensaje ?></p>
'''
ej_web({"registro.php": REGISTRO},
       [("GET", "/registro.php"),
        ("POST", "/registro.php", [("nombre", " Ana "), ("gustos[]", "cine"), ("gustos[]", "musica")]),
        ("POST", "/registro.php", [("nombre", "Luis")])],
       [lambda r: '<form method="post">' in r.cuerpo and "<p></p>" in r.cuerpo,
        lambda r: "<p>Gracias, Ana. Gustos: cine, musica</p>" in r.cuerpo,
        lambda r: "<p>Gracias, Luis. Gustos: ninguno</p>" in r.cuerpo])
ej(r'''
$_SERVER["REQUEST_METHOD"] = "POST";
$_POST = ["nombre" => "Ana", "gustos" => ["cine", "musica"]];
if ($_SERVER["REQUEST_METHOD"] === "POST") {
    echo count($_POST["gustos"]), " ", $_POST["nombre"], " ", isset($_POST["boletin"]) ? "sí" : "no";
}
''', "2 Ana no")

leccion(33, "Formularios con POST", r'''
GET deja los datos a la vista en la dirección. Cuando el formulario lleva contraseñas, datos personales, mensajes largos o cualquier acción que cambia algo (registrar, comprar, borrar), se usa POST: los datos viajan dentro del cuerpo de la petición, no en la dirección. El HTML cambia en una sola palabra:

```
<form method="post">
  <input name="nombre">
  <label><input type="checkbox" name="gustos[]" value="cine"> Cine</label>
  <label><input type="checkbox" name="gustos[]" value="musica"> Música</label>
  <button>Enviar</button>
</form>
```

Sin `action`, el formulario se envía a la misma página. Y en PHP, los datos llegan en `$_POST`, que funciona igual que `$_GET`. La pregunta ahora es: ¿cómo sabe una misma página si debe mostrar el formulario vacío (primera visita) o procesar lo enviado? Mirando el método de la petición:

```
<?php
$mensaje = "";
if ($_SERVER["REQUEST_METHOD"] === "POST") {
    $nombre = trim($_POST["nombre"] ?? "");
    $gustos = $_POST["gustos"] ?? [];
    $lista = count($gustos) > 0 ? implode(", ", $gustos) : "ninguno";
    $mensaje = "Gracias, $nombre. Gustos: $lista";
}
?>
<form method="post"> ... </form>
<p><?= $mensaje ?></p>
```

Este es el patrón de casi toda página con formulario:
Si el método es `GET`, el visitante acaba de llegar: se muestra el formulario vacío
Si es `POST`, el visitante envió algo: se procesa, y se vuelve a mostrar el formulario (con un mensaje, con errores, o con otra página)

Con el servidor real, estas fueron las respuestas. Primera visita (GET): el formulario y un `<p></p>` vacío. Al enviar `nombre=" Ana "` con los gustos `cine` y `musica`: `<p>Gracias, Ana. Gustos: cine, musica</p>` (el `trim` quitó los espacios). Al enviar solo el nombre `Luis`: `<p>Gracias, Luis. Gustos: ninguno</p>`.

Tipos de campos y qué llega:
Texto (`<input name="nombre">`, `<textarea>`, `type="email"`, `type="number"`): llega un texto, aunque esté vacío (`""`).
Casillas (`type="checkbox"`): si está marcada, llega con su `value` (o `on` si no tiene); si **no** está marcada, el campo **no llega**. Por eso se comprueba con `isset($_POST["boletin"])`, no leyendo el valor.
Varias casillas con el mismo nombre terminado en `[]` (`name="gustos[]"`): PHP las junta en un arreglo (`$_POST["gustos"]`). Si no marcan ninguna, la clave no existe: por eso `?? []`.
Opciones (`<input type="radio">` y `<select>`): llega el valor de la elegida. Un radio sin elegir tampoco llega.
Botones: si el botón tiene `name` y `value`, llega el de quien se pulsó (sirve para distinguir «guardar» de «borrar»).

Las mismas reglas de GET valen aquí: todo llega como texto, puede faltar y el visitante puede mandar lo que quiera. POST **no** es más seguro por esconder los datos: cualquiera puede construir una petición POST a mano. Solo evita que los datos aparezcan en la dirección y en el historial.

Para practicar sin servidor, en los ejercicios se asigna el arreglo directamente. En PHP los superglobales se pueden escribir como cualquier arreglo:

```
$_SERVER["REQUEST_METHOD"] = "POST";
$_POST = ["nombre" => "Ana", "gustos" => ["cine", "musica"]];
if ($_SERVER["REQUEST_METHOD"] === "POST") {
    echo count($_POST["gustos"]), " ", $_POST["nombre"], " ", isset($_POST["boletin"]) ? "sí" : "no";
}
```

Salida: `2 Ana no`. La casilla `boletin` no vino porque «no estaba marcada».

Errores comunes:
Procesar el formulario sin comprobar el método: una visita normal ejecuta el código de procesamiento con datos vacíos.
Leer `$_POST["casilla"]` directamente: `Warning: Undefined array key` cuando no está marcada. Usa `isset`.
Que el visitante recargue la página después de enviar y el navegador repita el envío (compras duplicadas): se soluciona con redirigir después de procesar (lección 35).
Olvidar `name` en los campos, o que el `name` del HTML y la clave de `$_POST` no coincidan por una mayúscula.
Usar `method="get"` por descuido en un formulario con contraseña.

Idea clave: POST envía los datos dentro de la petición; una misma página decide con `$_SERVER["REQUEST_METHOD"]` si muestra el formulario o procesa lo enviado, y las casillas no marcadas simplemente no llegan.
''', [
 P("¿Qué se imprime?", r'''
$_POST = ["nombre" => "Ana", "gustos" => ["cine", "musica"]];
echo count($_POST["gustos"]), " ", $_POST["nombre"];
''', "2 Ana", "1 Ana", "2 cine"),
 F("Procesa el formulario solo si el método es POST y limpia el nombre.", r'''
$_SERVER["REQUEST_METHOD"] = "POST";
$_POST = ["nombre" => " Eva "];
if ($_SERVER["REQUEST_METHOD"] === {{"POST"}}) {
    $nombre = {{trim}}($_POST["nombre"] ?? "");
    echo "Hola, $nombre";
}
''', ['"GET"', "strlen", "isset"], "Hola, Eva"),
 O("Ordena el programa: toma el valor enviado (por defecto 0), súmale 1 y muéstralo.", [
   r'$_POST = ["a" => "1"];', r'$envio = $_POST["a"] ?? "0";', r'$envio = (int) $envio + 1;', r'echo $envio;'], "2"),
 X("Este programa debería mostrar si la persona marcó el boletín, pero da un aviso cuando no lo marcó. Arréglalo.", r'''
$_POST = ["nombre" => "Ana"];
echo $_POST["nombre"], ": ", $_POST["boletin"] ? "sí" : "no";
''', r'''
$_POST = ["nombre" => "Ana"];
echo $_POST["nombre"], ": ", isset($_POST["boletin"]) ? "sí" : "no";
''', [([], "Ana: no")], "Una casilla no marcada no se envía."),
 W("Reto: simula el formulario de registro. Lee tres líneas: nombre, edad y boletín (la línea del boletín vale si cuando la casilla está marcada y viene vacía cuando no lo está: en ese caso el campo no se envía). Construye $_POST y muestra: Nombre: X | Edad: N | Boletín: sí/no, limpiando espacios del nombre y convirtiendo la edad.", [
   r'''
$_POST = ["nombre" => trim(fgets(STDIN)), "edad" => trim(fgets(STDIN))];
$marca = trim(fgets(STDIN));
if ($marca !== "") {
    $_POST["boletin"] = $marca;
}
$nombre = trim($_POST["nombre"]);
$edad = (int) $_POST["edad"];
$boletin = isset($_POST["boletin"]) ? "sí" : "no";
echo "Nombre: $nombre | Edad: $edad | Boletín: $boletin";
'''],
   [(["  Ana ", "20", "si"], "Nombre: Ana | Edad: 20 | Boletín: sí"), (["Luis", "x", ""], "Nombre: Luis | Edad: 0 | Boletín: no"),
    (["Eva", " 31", "si"], "Nombre: Eva | Edad: 31 | Boletín: sí")],
   "Una casilla no marcada no existe en $_POST: usa isset."),
], "Formularios con `method=\"post\"`, `$_POST`, el patrón mostrar o procesar con `$_SERVER[\"REQUEST_METHOD\"]`, qué llega con campos de texto, casillas (`name=\"x[]\"`), radios y selects, y por qué POST no es «más seguro» por sí solo.",
   "`$_GET`, `??` y los datos como texto (lección 32), `isset` (lección 13), arreglos (lecciones 11 a 13) y `trim` (lección 4).")

# ---------------------------------------------------------------- 34
CONTACTO = r'''<?php
function validar(array $d): array {
    $errores = [];
    if (trim($d["nombre"] ?? "") === "") {
        $errores["nombre"] = "El nombre es obligatorio";
    }
    if (!filter_var($d["correo"] ?? "", FILTER_VALIDATE_EMAIL)) {
        $errores["correo"] = "Escribe un correo válido";
    }
    return $errores;
}
function e(string $t): string {
    return htmlspecialchars($t);
}
$errores = [];
$enviado = $_SERVER["REQUEST_METHOD"] === "POST";
if ($enviado) {
    $errores = validar($_POST);
}
?>
<form method="post">
  <input name="nombre" value="<?= e($_POST["nombre"] ?? "") ?>">
  <?php if (isset($errores["nombre"])): ?><span class="error"><?= e($errores["nombre"]) ?></span><?php endif; ?>
  <input name="correo" value="<?= e($_POST["correo"] ?? "") ?>">
  <?php if (isset($errores["correo"])): ?><span class="error"><?= e($errores["correo"]) ?></span><?php endif; ?>
  <button>Enviar</button>
</form>
<?php if ($enviado && !$errores): ?><p>¡Recibido!</p><?php endif; ?>
'''
ej_web({"contacto.php": CONTACTO},
       [("GET", "/contacto.php"),
        ("POST", "/contacto.php", [("nombre", ""), ("correo", "ana@")]),
        ("POST", "/contacto.php", [("nombre", '<b>"Ana"'), ("correo", "ana@correo.com")])],
       [lambda r: "error" not in r.cuerpo and "¡Recibido!" not in r.cuerpo,
        lambda r: "El nombre es obligatorio" in r.cuerpo and "Escribe un correo válido" in r.cuerpo and "¡Recibido!" not in r.cuerpo and 'value="ana@"' in r.cuerpo,
        lambda r: 'value="&lt;b&gt;&quot;Ana&quot;"' in r.cuerpo and "¡Recibido!" in r.cuerpo and '<b>"Ana"' not in r.cuerpo])
ej(r'''
echo htmlspecialchars('<script>alert("x")</script>'), "\n";
echo htmlspecialchars("O'Neil & Co"), " ", htmlspecialchars("a < b"), "\n";
var_dump(filter_var("120", FILTER_VALIDATE_INT, ["options" => ["min_range" => 0, "max_range" => 120]]));
var_dump(filter_var("121", FILTER_VALIDATE_INT, ["options" => ["min_range" => 0, "max_range" => 120]]));
var_dump(filter_var("3.5", FILTER_VALIDATE_FLOAT), filter_var("yes", FILTER_VALIDATE_BOOLEAN, FILTER_NULL_ON_FAILURE), filter_var("https://php.net", FILTER_VALIDATE_URL));
echo strip_tags("<b>Hola</b> mundo"), " ", mb_strlen(trim("  ñandú ")), "\n";
''', '&lt;script&gt;alert(&quot;x&quot;)&lt;/script&gt;\nO&#039;Neil &amp; Co a &lt; b\nint(120)\nbool(false)\nfloat(3.5)\nbool(true)\nstring(15) "https://php.net"\nHola mundo 5')

leccion(34, "Validar datos y escapar la salida", r'''
Esta es una de las lecciones más importantes del curso. Regla de oro de la programación web: **nunca confíes en lo que llega del visitante**. Cualquiera puede escribir lo que quiera en un campo, o saltarse el formulario y enviar la petición a mano. Si tu programa supone que «la edad será un número» o «el nombre será un nombre normal», tarde o temprano alguien te demostrará lo contrario.

Hay dos defensas, y se necesitan las dos:
Validar la entrada: comprobar que lo que llega tiene la forma esperada, antes de usarlo
Escapar la salida: convertir los caracteres especiales antes de mostrarlos en una página, para que no se interpreten como HTML

Validar. El HTML también puede validar (`required`, `type="email"`), pero eso es solo una comodidad: se puede saltar. La validación que cuenta es la del servidor. PHP ya trae `filter_var`, que valida y convierte según el tipo:

```
var_dump(filter_var("120", FILTER_VALIDATE_INT, ["options" => ["min_range" => 0, "max_range" => 120]]));
var_dump(filter_var("121", FILTER_VALIDATE_INT, ["options" => ["min_range" => 0, "max_range" => 120]]));
var_dump(filter_var("3.5", FILTER_VALIDATE_FLOAT), filter_var("https://php.net", FILTER_VALIDATE_URL));
```

Salida:

```
int(120)
bool(false)
float(3.5)
string(15) "https://php.net"
```

`filter_var` devuelve el valor ya convertido (un `int`, un `float`...) si es válido, y `false` si no. Además de `FILTER_VALIDATE_INT` (con rangos mínimo y máximo), tienes `FILTER_VALIDATE_EMAIL`, `FILTER_VALIDATE_FLOAT` y `FILTER_VALIDATE_URL`. Para un booleano (`FILTER_VALIDATE_BOOLEAN`) se agrega `FILTER_NULL_ON_FAILURE` para distinguir «falso» de «inválido». Como `0` también es un entero válido, hay que comparar con `=== false`.

El patrón para validar un formulario es juntar todos los errores en un arreglo, uno por campo, y decidir al final:

```
function validar(array $d): array {
    $errores = [];
    if (trim($d["nombre"] ?? "") === "") {
        $errores["nombre"] = "El nombre es obligatorio";
    }
    if (!filter_var($d["correo"] ?? "", FILTER_VALIDATE_EMAIL)) {
        $errores["correo"] = "Escribe un correo válido";
    }
    return $errores;
}
```

Si el arreglo vuelve vacío, los datos están bien. Si no, se muestra el formulario de nuevo, **conservando lo que la persona escribió** (para que no tenga que repetirlo) y con cada mensaje junto a su campo.

Escapar. Si muestras lo que alguien escribió sin escapar, esa persona puede incluir código HTML o JavaScript que se ejecutará en el navegador de otros visitantes. Se llama XSS (cross-site scripting) y es uno de los fallos más comunes. La defensa es `htmlspecialchars`, que convierte `<`, `>`, `&` y las comillas en entidades que se ven como texto pero no se interpretan:

```
echo htmlspecialchars('<script>alert("x")</script>'), "\n";
echo htmlspecialchars("O'Neil & Co"), " ", htmlspecialchars("a < b"), "\n";
```

Salida:

```
&lt;script&gt;alert(&quot;x&quot;)&lt;/script&gt;
O&#039;Neil &amp; Co a &lt; b
```

(Desde PHP 8.1 también convierte las comillas simples por defecto.) La página mostrará el texto `<script>alert("x")</script>` tal cual, sin ejecutarlo. Escapar es lo último que se hace, justo al imprimir, y se debe hacer **todo** valor que venga de fuera: el nombre que se muestra en un saludo, el valor que se devuelve al formulario dentro de `value="..."`, los mensajes de error que incluyan datos del usuario. Para no olvidarlo, se suele definir una función corta (`e()`) y usarla en cada `<?= ?>`.

Con el servidor real, el formulario completo da estas respuestas. Con un nombre vacío y el correo `ana@`: los dos mensajes de error y el correo `ana@` conservado en su campo. Con el nombre `<b>"Ana"` y un correo válido: el campo vuelve con `value="&lt;b&gt;&quot;Ana&quot;"` (escapado, sin romper el HTML) y aparece `¡Recibido!`.

Otras funciones que ayudan: `trim` (limpiar espacios), `strip_tags` (quitar etiquetas HTML) y `mb_strlen` (medir el largo de un texto con tildes). Pero ojo: `strip_tags` **no** reemplaza a `htmlspecialchars`; para mostrar, siempre escapa.

Errores comunes:
Validar solo con atributos HTML (`required`): el servidor debe volver a comprobar todo.
Mostrar datos del visitante con `echo $_POST["x"]` sin `htmlspecialchars`.
Escapar al guardar en lugar de al mostrar: los datos quedan «ensuciados» y se escapan dos veces. Guarda el dato limpio y escápalo cuando lo muestres (en una página HTML; en JSON o en un archivo CSV el escape es otro).
Comprobar `if (filter_var(...))` con un entero válido igual a 0: `0` cuenta como falso. Compara con `=== false`.
Dar mensajes de error vagos («datos incorrectos»): di qué campo y qué hacer.

Idea clave: valida todo lo que llega (con `filter_var` y un arreglo de errores) y escapa todo lo que muestras (con `htmlspecialchars`); nunca confíes en el visitante.
''', [
 P("¿Qué se imprime?", r'''
echo htmlspecialchars("<b>Hola & chau</b>");
''', "&lt;b&gt;Hola &amp; chau&lt;/b&gt;", "<b>Hola & chau</b>", "Hola & chau"),
 F("Comprueba si el correo es válido.", r'''
$correo = trim(fgets(STDIN));
if (!{{filter_var}}($correo, {{FILTER_VALIDATE_EMAIL}})) {
    echo "inválido";
} else {
    echo "válido";
}
''', ["htmlspecialchars", "FILTER_VALIDATE_INT", "trim"], "inválido", entradas=["ana@"]),
 O("Ordena la función que valida una edad entre 0 y 120 (devuelve true o false).", [
   r'function validarEdad(string $e): bool {', r'    $n = filter_var($e, FILTER_VALIDATE_INT);',
   r'    return $n !== false && $n >= 0 && $n <= 120;', r'}'], "bool(true)\nbool(false)\nbool(false)\nbool(true)",
   despues='var_dump(validarEdad("30"), validarEdad("abc"), validarEdad("121"), validarEdad("0"));'),
 X("Este programa muestra un comentario escrito por el visitante, pero un comentario con etiquetas se interpretaría como HTML. Arréglalo.", r'''
$comentario = trim(fgets(STDIN));
echo "<p>" . $comentario . "</p>";
''', r'''
$comentario = trim(fgets(STDIN));
echo "<p>" . htmlspecialchars($comentario) . "</p>";
''', [(["<script>x</script>"], "<p>&lt;script&gt;x&lt;/script&gt;</p>"), (["hola"], "<p>hola</p>")],
   "Todo lo que viene de fuera se escapa al mostrarlo."),
 W("Reto: lee tres líneas (nombre, correo, edad). Valida: el nombre no puede estar vacío (mensaje: nombre: obligatorio), el correo debe ser válido (correo: inválido) y la edad debe ser un entero entre 0 y 120 (edad: fuera de rango). Muestra un error por línea en ese orden, o ok si no hay ninguno.", [
   r'''
function validar(array $d): array {
    $errores = [];
    if (trim($d["nombre"]) === "") {
        $errores[] = "nombre: obligatorio";
    }
    if (!filter_var($d["correo"], FILTER_VALIDATE_EMAIL)) {
        $errores[] = "correo: inválido";
    }
    $edad = filter_var($d["edad"], FILTER_VALIDATE_INT, ["options" => ["min_range" => 0, "max_range" => 120]]);
    if ($edad === false) {
        $errores[] = "edad: fuera de rango";
    }
    return $errores;
}
$datos = ["nombre" => fgets(STDIN), "correo" => trim(fgets(STDIN)), "edad" => trim(fgets(STDIN))];
$errores = validar($datos);
echo $errores ? implode("\n", $errores) : "ok";
'''],
   [(["Ana", "ana@correo.com", "30"], "ok"), ([" ", "ana@", "30"], "nombre: obligatorio\ncorreo: inválido"),
    (["Luis", "luis@correo.com", "200"], "edad: fuera de rango"), (["Eva", "eva@correo.com", "abc"], "edad: fuera de rango"),
    (["", "x", "-1"], "nombre: obligatorio\ncorreo: inválido\nedad: fuera de rango")],
   "Junta los mensajes en un arreglo y decide al final con implode."),
], "La regla de no confiar en el visitante, validar con `filter_var` (enteros con rango, correos, decimales, URL, booleanos), el patrón del arreglo de errores, conservar los valores del formulario, escapar la salida con `htmlspecialchars` (XSS), la función `e()` y `strip_tags`.",
   "Formularios GET y POST (lecciones 32 y 33), `filter_var` (lección 26), funciones con tipos (lecciones 17 y 18) y arreglos asociativos (lección 13).")

# ---------------------------------------------------------------- 35
ej_web({"redirigir.php": '<?php\nheader("Location: destino.php");\nexit;',
        "noexiste.php": '<?php\nhttp_response_code(404);\necho "Página no encontrada";',
        "api.php": '<?php\nheader("Content-Type: application/json; charset=utf-8");\necho json_encode(["ok" => true]);',
        "tarde.php": '<?php\necho "Hola";\nheader("Location: x.php");',
        "form.php": '<?php\nif ($_SERVER["REQUEST_METHOD"] === "POST") {\n    $n = trim($_POST["nombre"] ?? "");\n    header("Location: gracias.php?nombre=" . urlencode($n), true, 303);\n    exit;\n}\necho "formulario";',
        "gracias.php": '<?php\necho "Gracias, ", htmlspecialchars($_GET["nombre"] ?? "");'},
       [("GET", "/redirigir.php"), ("GET", "/noexiste.php"), ("GET", "/api.php"), ("GET", "/tarde.php"),
        ("POST", "/form.php", [("nombre", "Ana Pérez")]), ("GET", "/gracias.php?nombre=Ana+P%C3%A9rez")],
       [lambda r: r.estado == 302 and r.cabeceras["location"] == ["destino.php"] and r.cuerpo == "",
        lambda r: r.estado == 404 and r.cuerpo == "Página no encontrada",
        lambda r: r.estado == 200 and r.cabeceras["content-type"] == ["application/json; charset=utf-8"] and r.cuerpo == '{"ok":true}',
        lambda r: "Cannot modify header information - headers already sent by" in r.cuerpo and "location" not in r.cabeceras,
        lambda r: r.estado == 303 and r.cabeceras["location"] == ["gracias.php?nombre=Ana+P%C3%A9rez"],
        "Gracias, Ana Pérez"])
ej(r'''
$c = 404;
echo match (true) {
    $c >= 500 => "error del servidor",
    $c >= 400 => "error del cliente",
    $c >= 300 => "redirección",
    $c >= 200 => "éxito",
    default => "informativo",
};
''', "error del cliente")

leccion(35, "Redirecciones, cabeceras y códigos HTTP", r'''
Cuando el navegador pide una página, la respuesta no es solo el HTML. Antes del contenido viajan unas líneas llamadas cabeceras (headers): un código de estado («todo bien», «no existe», «ve a otra página»), el tipo de contenido, las cookies. PHP escribe lo básico solo, pero tú puedes cambiarlo con `header()` y `http_response_code()`.

Los códigos de estado se agrupan por la primera cifra:
`2xx` éxito (`200 OK` es el normal)
`3xx` redirección (`301` movida para siempre, `302` movida temporalmente, `303` «ve a ver otra página»)
`4xx` error del cliente (`400` petición mal hecha, `401` falta identificarse, `403` prohibido, `404` no existe)
`5xx` error del servidor (`500` falló algo en el programa)

Redirigir. Un caso típico: la persona entra a una página a la que no puede acceder y la mandas al inicio de sesión. Se envía la cabecera `Location` y se **detiene el programa** con `exit`:

```
<?php
header("Location: destino.php");
exit;
```

Con el servidor real, pedir `/redirigir.php` da el código `302` con la cabecera `Location: destino.php` y un cuerpo vacío. El navegador sigue solo hasta `destino.php`. El `exit;` es obligatorio: sin él, el resto del programa seguiría ejecutándose (y haciendo lo que no debería) aunque el visitante ya se haya ido.

Elegir el código de estado:

```
<?php
http_response_code(404);
echo "Página no encontrada";
```

Devuelve el código `404` con ese texto. También puedes enviar el contenido de otro tipo, por ejemplo JSON para una API:

```
<?php
header("Content-Type: application/json; charset=utf-8");
echo json_encode(["ok" => true]);
```

La respuesta lleva `Content-Type: application/json; charset=utf-8` y el cuerpo `{"ok":true}`. (Las APIs las construiremos en la lección 61.)

Orden obligatorio: las cabeceras van **antes** de que se escriba cualquier contenido. En cuanto sale el primer carácter de la página, las cabeceras ya se enviaron, y cambiarlas es imposible:

```
<?php
echo "Hola";
header("Location: x.php");
```

Este programa da `Warning: Cannot modify header information - headers already sent by (output started at ...)` y la redirección no ocurre. Causas típicas: un `echo` anterior, un espacio o línea en blanco antes de `<?php`, o un archivo incluido que escribe algo. Por eso se escribe `header()` y `exit` lo primero, y la salida HTML después.

Una advertencia sobre este aviso: depende de la configuración del servidor. PHP trae por defecto `output_buffering = 0` (el contenido sale en cuanto se escribe), y así se hicieron estas pruebas. Pero muchos servidores usan la configuración de producción, que activa `output_buffering = 4096`: PHP guarda en memoria los primeros 4096 bytes de la página antes de enviarlos, así que una página pequeña **sí** puede cambiar sus cabeceras después de un `echo`, y el mismo programa funciona en un servidor y falla en otro (o falla solo cuando la página crece). No cuentes con ese colchón: escribe siempre las cabeceras antes del contenido.

Redirigir después de procesar un formulario (PRG). Si una página procesa un POST y muestra el resultado directamente, al recargar la página el navegador pregunta si vuelve a enviar el formulario, y si se acepta, se repite la acción (¡dos compras!). La solución estándar se llama Post/Redirect/Get: al terminar de procesar el POST, se redirige a otra página que se muestra con un GET inocuo. Se usa el código `303`:

```
<?php
if ($_SERVER["REQUEST_METHOD"] === "POST") {
    $n = trim($_POST["nombre"] ?? "");
    header("Location: gracias.php?nombre=" . urlencode($n), true, 303);
    exit;
}
echo "formulario";
```

Al enviar `Ana Pérez`, la respuesta es `303` con `Location: gracias.php?nombre=Ana+P%C3%A9rez`, y `gracias.php` muestra `Gracias, Ana Pérez`. Fíjate en tres cosas: el nombre va codificado con `urlencode` (lección 32); el segundo argumento `true` de `header` indica que reemplace una cabecera previa del mismo tipo; y el tercero es el código de estado. En `gracias.php` el nombre se escapa con `htmlspecialchars` al mostrarlo (lección 34). Y como la dirección es pública, no sirve para pasar datos importantes: para eso están las sesiones (lección 37).

Errores comunes:
Olvidar `exit` después de `header("Location: ...")`: el programa sigue ejecutándose.
Enviar cabeceras después de haber escrito contenido (`headers already sent`).
Redirigir a una dirección escrita por el visitante sin comprobarla (`?volver=http://sitio-malo.com`): se llama redirección abierta, y se usa en estafas. Redirige solo a destinos que tú controles.
Devolver código `200` en una página que no existe: los buscadores y las APIs se confunden. Usa `404`.

Idea clave: las cabeceras viajan antes del contenido; `header("Location: ...")` seguido de `exit` redirige, `http_response_code()` cambia el estado, y tras procesar un POST se redirige con 303 para que recargar no repita la acción.
''', [
 P("¿Qué se imprime?", r'''
$c = 301;
echo match (true) {
    $c >= 500 => "servidor",
    $c >= 400 => "cliente",
    $c >= 300 => "redirección",
    default => "ok",
};
''', "redirección", "cliente", "ok"),
 F("Completa el texto que corresponde a cada código.", r'''
function textoEstado(int $c): string {
    return match ($c) {
        200 => "OK",
        301 => "Movido",
        {{404}} => "No encontrado",
        default => "Otro",
    };
}
echo textoEstado(404);
''', ["403", "500", "200"], "No encontrado"),
 O("Ordena la función salir: debe mostrar el mensaje que recibe y después detener el programa. (Se la llama con salir(\"fin\") y a continuación hay otro echo que no debe verse.)", [
   r'function salir(string $mensaje) {', r'    echo $mensaje;', r'    exit;', r'}'], "fin",
   despues='salir("fin");\necho "esto no debería verse";'),
 X("Este programa debería enviar la cabecera de tipo de contenido y luego el texto, pero da un aviso de cabeceras ya enviadas. Arréglalo.", r'''
echo "Hola";
header("Content-Type: text/plain; charset=utf-8");
''', r'''
header("Content-Type: text/plain; charset=utf-8");
echo "Hola";
''', [([], "Hola")], "Las cabeceras van antes que cualquier contenido."),
 W("Reto: lee N códigos de estado HTTP (uno por línea) y muestra por cada uno el código y su nombre: 200 OK, 301 Movido, 302 Encontrado, 403 Prohibido, 404 No encontrado, 500 Error del servidor, y desconocido para cualquier otro. Formato: 404 No encontrado", [
   r'''
function nombreEstado(int $c): string {
    return match ($c) {
        200 => "OK",
        301 => "Movido",
        302 => "Encontrado",
        403 => "Prohibido",
        404 => "No encontrado",
        500 => "Error del servidor",
        default => "desconocido",
    };
}
$n = (int) trim(fgets(STDIN));
for ($i = 0; $i < $n; $i++) {
    $c = (int) trim(fgets(STDIN));
    echo $c, " ", nombreEstado($c), "\n";
}
'''],
   [(["3", "200", "404", "418"], "200 OK\n404 No encontrado\n418 desconocido"), (["1", "500"], "500 Error del servidor"),
    (["2", "301", "302"], "301 Movido\n302 Encontrado")],
   "Usa un match con un caso por código y un default."),
], "Códigos de estado HTTP (2xx, 3xx, 4xx, 5xx), `header(\"Location: ...\")` con `exit`, `http_response_code`, `Content-Type`, el aviso `headers already sent`, el patrón Post/Redirect/Get con el código 303 y las redirecciones abiertas.",
   "Formularios POST (lección 33), `urlencode` (lección 32), `htmlspecialchars` (lección 34) y `match` (lección 7).")

# ---------------------------------------------------------------- 36
VISITAS = r'''<?php
$visitas = (int) ($_COOKIE["visitas"] ?? 0) + 1;
setcookie("visitas", (string) $visitas, [
    "expires" => time() + 3600,
    "path" => "/",
    "httponly" => true,
    "samesite" => "Lax",
]);
echo "Visita número $visitas";
'''
BORRAR = '<?php\nsetcookie("visitas", "", ["expires" => time() - 3600, "path" => "/"]);\necho "borrada";'
ej_web({"visitas.php": VISITAS, "borrar.php": BORRAR},
       [("GET", "/visitas.php"), ("GET", "/visitas.php"), ("GET", "/visitas.php"), ("GET", "/borrar.php"), ("GET", "/visitas.php")],
       [lambda r: r.cuerpo == "Visita número 1" and "visitas=1" in r.cabeceras["set-cookie"][0] and "HttpOnly" in r.cabeceras["set-cookie"][0] and "SameSite=Lax" in r.cabeceras["set-cookie"][0],
        "Visita número 2", "Visita número 3",
        lambda r: "Max-Age=0" in r.cabeceras["set-cookie"][0],
        "Visita número 1"])
ej(r'''
$cabecera = "tema=oscuro; idioma=es; visitas=3";
$cookies = [];
foreach (explode("; ", $cabecera) as $par) {
    [$clave, $valor] = explode("=", $par, 2);
    $cookies[$clave] = urldecode($valor);
}
echo json_encode($cookies), " ", ($cookies["visitas"] ?? 0) + 1, "\n";
echo 60 * 60 * 24 * 7, " ", urlencode("a b;c"), "\n";
''', '{"tema":"oscuro","idioma":"es","visitas":"3"} 4\n604800 a+b%3Bc')

leccion(36, "Cookies", r'''
HTTP, el protocolo de la web, no tiene memoria: cada petición es independiente y el servidor no recuerda quién eres entre una página y la siguiente. Pero una tienda necesita saber que sigues siendo la misma persona con tu carrito, y un sitio puede querer recordar que prefieres el tema oscuro. Una cookie es un pequeño dato que el servidor le pide al navegador que guarde y que el navegador devuelve en cada petición siguiente al mismo sitio.

El camino es el siguiente: PHP envía una cabecera `Set-Cookie`, el navegador la guarda, y en las siguientes peticiones envía una cabecera `Cookie` con todo lo guardado. PHP la convierte en el arreglo `$_COOKIE`.

```
<?php
$visitas = (int) ($_COOKIE["visitas"] ?? 0) + 1;
setcookie("visitas", (string) $visitas, [
    "expires" => time() + 3600,
    "path" => "/",
    "httponly" => true,
    "samesite" => "Lax",
]);
echo "Visita número $visitas";
```

Con el servidor real y un cliente que guarda cookies, tres visitas seguidas a esta página responden `Visita número 1`, `Visita número 2` y `Visita número 3`. La primera respuesta incluye la cabecera `Set-Cookie: visitas=1; expires=...; path=/; HttpOnly; SameSite=Lax`.

Paso a paso:
`$_COOKIE["visitas"] ?? 0` lee la cookie si el navegador la envió; la primera vez no existe, y vale 0 por defecto
Se le suma 1 y se envía de vuelta con `setcookie(nombre, valor, opciones)`
`expires` es el momento exacto (un número de segundos desde 1970, como el de `time()`) en que la cookie caduca: `time() + 3600` es dentro de una hora. Sin `expires`, la cookie dura hasta que se cierra el navegador (cookie de sesión). Una semana son `60 * 60 * 24 * 7` = 604800 segundos
`path` es la parte del sitio donde vale la cookie: con `"/"` vale en todo el sitio
`httponly` impide que el JavaScript de la página lea la cookie; reduce el daño de un fallo XSS (lección 34)
`samesite` controla si la cookie se envía en peticiones que vienen de otros sitios: `Lax` es un buen valor por defecto, y ayuda a frenar ataques de tipo CSRF (lección 60). También existe `secure`, para que solo viaje por HTTPS: actívalo siempre en producción

Un detalle que confunde a todos: `$_COOKIE` contiene lo que el navegador **envió en esta petición**, no lo que acabas de pedirle guardar. Si llamas a `setcookie("x", "1")` y luego lees `$_COOKIE["x"]` en el mismo archivo, no estará: aparecerá en la **siguiente** petición.

Para borrar una cookie, se vuelve a enviar con una fecha de caducidad en el pasado. El navegador la elimina:

```
<?php
setcookie("visitas", "", ["expires" => time() - 3600, "path" => "/"]);
```

La respuesta lleva `Set-Cookie: visitas=deleted; expires=Thu, 01 Jan 1970 ...; Max-Age=0; path=/`; la visita siguiente a `visitas.php` vuelve a empezar en 1. Observa que `path` debe coincidir con el que usaste al crearla.

Cómo es una cookie por dentro. La cabecera `Cookie` que envía el navegador es un solo texto con los pares `nombre=valor` separados por `; `. PHP la convierte en un arreglo, igual que hace con `parse_str` para las direcciones. Para entender el formato, puedes hacerlo a mano:

```
$cabecera = "tema=oscuro; idioma=es; visitas=3";
$cookies = [];
foreach (explode("; ", $cabecera) as $par) {
    [$clave, $valor] = explode("=", $par, 2);
    $cookies[$clave] = urldecode($valor);
}
echo json_encode($cookies), " ", ($cookies["visitas"] ?? 0) + 1, "\n";
```

Salida: `{"tema":"oscuro","idioma":"es","visitas":"3"} 4`. (El tercer argumento `2` de `explode` evita partir valores que contienen un `=`.) Los valores van codificados (`urlencode`) para poder llevar espacios o `;`: `urlencode("a b;c")` da `a+b%3Bc`.

La regla de oro de las cookies: **viven en el navegador del visitante, y el visitante las puede ver y modificar**. Quien quiera, puede abrir las herramientas del navegador y cambiar `visitas=3` por `visitas=300`, o `admin=0` por `admin=1`. Por eso:
Nunca guardes en una cookie datos sensibles (contraseñas) ni cosas que den permisos (`es_admin=1`)
Úsalas para preferencias y para guardar un identificador de sesión (la lección siguiente)
Tienen un límite de unos 4 KB cada una

Errores comunes:
Llamar a `setcookie` después de escribir contenido: `headers already sent` (como cualquier cabecera, lección 35).
Esperar leer la cookie recién creada en la misma petición.
Olvidar el `path` y que la cookie solo valga en una carpeta del sitio.
Confiar en el valor de una cookie sin validarlo, como en un formulario.
Guardar muchos datos en cookies: se envían con **cada** petición y vuelven la página más lenta.

Idea clave: una cookie es un dato que el navegador guarda y devuelve; se crea con `setcookie`, se lee en `$_COOKIE` en la petición siguiente, se configura con `expires`, `httponly`, `samesite` y `secure`, y jamás se debe confiar en su contenido.
''', [
 P("¿Qué se imprime?", r'''
$_COOKIE = ["visitas" => "4"];
$v = (int) ($_COOKIE["visitas"] ?? 0) + 1;
echo $v;
''', "5", "41", "4"),
 F("Convierte la cabecera Cookie en pares clave y valor.", r'''
$cabecera = "a=1; b=2";
foreach ({{explode}}("; ", $cabecera) as $par) {
    [$k, $v] = explode("{{=}}", $par);
    echo $k, ":", $v, " ";
}
''', ["implode", ";", "str_split"], "a:1 b:2"),
 O("Ordena el programa: lee el contador de la cookie, súmale uno y muestra el nuevo valor.", [
   r'$_COOKIE = ["n" => "2"];', r'$n = (int) $_COOKIE["n"];', r'$n++;', r'echo $n;'], "3"),
 X("Este programa debería mostrar 1 en la primera visita (cuando la cookie todavía no existe), pero da un aviso. Arréglalo.", r'''
$_COOKIE = [];
echo (int) $_COOKIE["visitas"] + 1;
''', r'''
$_COOKIE = [];
echo (int) ($_COOKIE["visitas"] ?? 0) + 1;
''', [([], "1")], "Una cookie puede no haber llegado."),
 W("Reto: lee una cabecera Cookie en una línea (puede estar vacía), con pares como tema=oscuro; idioma=es; visitas=3. Muestra el idioma (por defecto es) y el número de visitas ya incrementado (por defecto empieza en 1), así: idioma=es visitas=4", [
   r'''
$cabecera = trim(fgets(STDIN));
$cookies = [];
if ($cabecera !== "") {
    foreach (explode("; ", $cabecera) as $par) {
        [$clave, $valor] = explode("=", $par, 2);
        $cookies[$clave] = $valor;
    }
}
$idioma = $cookies["idioma"] ?? "es";
$visitas = (int) ($cookies["visitas"] ?? 0) + 1;
echo "idioma=$idioma visitas=$visitas";
'''],
   [(["tema=oscuro; idioma=en; visitas=3"], "idioma=en visitas=4"), (["tema=claro"], "idioma=es visitas=1"),
    ([""], "idioma=es visitas=1"), (["visitas=9"], "idioma=es visitas=10")],
   "Parte la cabecera por '; ' y cada par por '=', y usa ?? para los valores por defecto."),
], "Qué es una cookie y por qué HTTP necesita cookies, `setcookie` con `expires`, `path`, `httponly`, `samesite` y `secure`, `$_COOKIE` (y que refleja la petición anterior), borrar una cookie, el formato de la cabecera `Cookie`, y que jamás se confía en ellas.",
   "Cabeceras (lección 35), `$_GET`/`$_POST` y `??` (lecciones 32 y 33), `explode` y `urlencode` (lecciones 11 y 32) y arreglos asociativos (lección 13).")

# ---------------------------------------------------------------- 37
ARCH = {
    "contador.php": '<?php\nsession_start();\n$_SESSION["n"] = ($_SESSION["n"] ?? 0) + 1;\necho $_SESSION["n"];',
    "login.php": '<?php\nsession_start();\nif (($_POST["usuario"] ?? "") === "ana" && ($_POST["clave"] ?? "") === "1234") {\n    session_regenerate_id(true);\n    $_SESSION["usuario"] = "ana";\n    header("Location: panel.php");\n    exit;\n}\nhttp_response_code(401);\necho "Datos incorrectos";',
    "panel.php": '<?php\nsession_start();\nif (!isset($_SESSION["usuario"])) {\n    header("Location: login.php");\n    exit;\n}\necho "Bienvenida, ", htmlspecialchars($_SESSION["usuario"]);',
    "logout.php": '<?php\nsession_start();\n$_SESSION = [];\nsession_destroy();\nheader("Location: login.php");\nexit;',
}
ej_web(ARCH,
       [("GET", "/contador.php"), ("GET", "/contador.php"), ("GET", "/contador.php"),
        ("GET", "/panel.php"), ("POST", "/login.php", {"usuario": "ana", "clave": "mala"}),
        ("POST", "/login.php", {"usuario": "ana", "clave": "1234"}), ("GET", "/panel.php"),
        ("GET", "/logout.php"), ("GET", "/panel.php")],
       ["1", "2", "3",
        lambda r: r.estado == 302 and r.cabeceras["location"] == ["login.php"],
        lambda r: r.estado == 401 and r.cuerpo == "Datos incorrectos",
        lambda r: r.estado == 302 and r.cabeceras["location"] == ["panel.php"],
        "Bienvenida, ana",
        lambda r: r.estado == 302 and r.cabeceras["location"] == ["login.php"],
        lambda r: r.estado == 302 and r.cabeceras["location"] == ["login.php"]])
ej(r'''
$_SESSION = [];
$_SESSION["carrito"][] = "pan";
$_SESSION["carrito"][] = "leche";
$_SESSION["total"] = ($_SESSION["total"] ?? 0) + 2;
echo count($_SESSION["carrito"]), " ", implode(",", $_SESSION["carrito"]), " ", $_SESSION["total"], "\n";
unset($_SESSION["carrito"][0]);
echo implode(",", $_SESSION["carrito"]), " ", isset($_SESSION["usuario"]) ? "con sesión" : "sin sesión";
''', "2 pan,leche 2\nleche sin sesión")

leccion(37, "Sesiones", r'''
En la lección anterior viste que las cookies viven en el navegador y el visitante puede modificarlas. Entonces, ¿cómo recuerda una tienda quién eres y qué hay en tu carrito sin que puedas hacer trampa? Con una sesión: los datos se guardan en el servidor, y al navegador solo se le da una cookie con un número de identificación largo e imposible de adivinar (una especie de ticket del guardarropa). Cuando vuelves, el navegador muestra el ticket y el servidor te devuelve tu abrigo.

PHP maneja todo esto con tres piezas: `session_start()` abre (o reanuda) la sesión, `$_SESSION` es un arreglo donde guardas lo que quieras recordar, y la cookie `PHPSESSID` lleva el ticket, sin que tengas que tocarla.

```
<?php
session_start();
$_SESSION["n"] = ($_SESSION["n"] ?? 0) + 1;
echo $_SESSION["n"];
```

Con el servidor real, tres visitas seguidas muestran `1`, `2` y `3`. La primera respuesta incluye `Set-Cookie: PHPSESSID=...; path=/`, y cada visita siguiente devuelve ese ticket. Los datos (`n`) están en el servidor: el visitante solo ve el ticket.

Reglas del uso:
`session_start()` va **antes** de escribir cualquier contenido (envía cabeceras, como `setcookie`) y en **cada** página que use `$_SESSION`
`$_SESSION` se usa como cualquier arreglo asociativo: lees, escribes, agregas elementos y haces `unset`. Los arreglos anidados se crean solos: `$_SESSION["carrito"][] = "pan"` crea el carrito la primera vez
Se mantiene mientras el visitante navegue y su cookie de sesión siga viva; cuando pasa un rato sin actividad (configurable), el servidor la descarta

El uso más típico es el inicio de sesión (login). Un resumen del flujo con cuatro archivos, probado con el servidor real:

```
// login.php
session_start();
if (($_POST["usuario"] ?? "") === "ana" && ($_POST["clave"] ?? "") === "1234") {
    session_regenerate_id(true);
    $_SESSION["usuario"] = "ana";
    header("Location: panel.php");
    exit;
}
http_response_code(401);
echo "Datos incorrectos";
```

```
// panel.php
session_start();
if (!isset($_SESSION["usuario"])) {
    header("Location: login.php");
    exit;
}
echo "Bienvenida, ", htmlspecialchars($_SESSION["usuario"]);
```

```
// logout.php
session_start();
$_SESSION = [];
session_destroy();
header("Location: login.php");
exit;
```

Qué pasa, paso a paso:
Alguien entra a `panel.php` sin haber iniciado sesión: no hay `usuario` en `$_SESSION`, así que se redirige a `login.php` (código 302)
Envía mal la clave: `login.php` responde 401 y `Datos incorrectos`
Envía bien los datos: se guarda `$_SESSION["usuario"] = "ana"` y se redirige a `panel.php` (302)
Ahora `panel.php` encuentra al usuario y muestra `Bienvenida, ana`
`logout.php` vacía el arreglo, destruye la sesión y redirige al login; si entra otra vez a `panel.php`, lo manda al login de nuevo

Todo sitio con «zona privada» sigue este mismo molde: cada página privada empieza comprobando la sesión. (Aquí la clave está escrita en el código solo para el ejemplo; en un sitio real se guarda un hash y se compara con `password_verify`, como verás en la lección 59.)

`session_regenerate_id(true)` cambia el número del ticket justo después de iniciar sesión. Evita un ataque llamado fijación de sesión, en el que alguien te hace usar un ticket que él ya conoce. Hazlo siempre al iniciar sesión (y al subir de privilegios).

Para practicar sin servidor, en los ejercicios simulamos `$_SESSION` como un arreglo normal (así es: sigue siendo un arreglo):

```
$_SESSION = [];
$_SESSION["carrito"][] = "pan";
$_SESSION["carrito"][] = "leche";
$_SESSION["total"] = ($_SESSION["total"] ?? 0) + 2;
echo count($_SESSION["carrito"]), " ", implode(",", $_SESSION["carrito"]), " ", $_SESSION["total"], "\n";
```

Salida: `2 pan,leche 2`.

Errores comunes:
Olvidar `session_start()` en una página: `$_SESSION` aparece vacío y el usuario parece «desconectado».
Llamar a `session_start()` después de haber escrito contenido (`headers already sent`).
Guardar objetos enormes o datos que cambian mucho en la sesión: se guardan en el servidor en cada petición.
Proteger una página con `if (!isset($_SESSION["usuario"])) { header(...); }` sin el `exit`: el contenido privado se genera igual (lección 35).
Decidir el rol de una persona leyendo una cookie en vez de `$_SESSION`: la cookie la puede cambiar el visitante.

Idea clave: la sesión guarda los datos en el servidor y le da al navegador solo un identificador (cookie `PHPSESSID`); con `session_start()` y `$_SESSION` se recuerda al visitante, y cada página privada comprueba la sesión y redirige con `exit`.
''', [
 P("¿Qué se imprime?", r'''
$_SESSION = [];
$_SESSION["carrito"][] = "pan";
$_SESSION["carrito"][] = "leche";
echo count($_SESSION["carrito"]);
''', "2", "1", "0"),
 F("Escribe una función que agregue un producto al carrito de la sesión (recibida por referencia).", r'''
function agregar(array {{&}}$sesion, string $item): void {
    $sesion["carrito"][] = {{$item}};
}
$s = [];
agregar($s, "pan");
agregar($s, "té");
echo count($s["carrito"]);
''', ["*", "$sesion", "global"], "2"),
 O("Ordena el programa: guarda «ab» como usuario en la sesión, agrégale una c al final, dale la vuelta al texto y muéstralo.", [
   r'$_SESSION["usuario"] = "ab";', r'$_SESSION["usuario"] .= "c";',
   r'$_SESSION["usuario"] = strrev($_SESSION["usuario"]);', r'echo $_SESSION["usuario"];'], "cba"),
 X("Este programa debería saludar al usuario de la sesión o a «invitado» si no inició sesión, pero da un aviso. Arréglalo.", r'''
$_SESSION = [];
echo "Hola, " . $_SESSION["usuario"];
''', r'''
$_SESSION = [];
echo "Hola, " . ($_SESSION["usuario"] ?? "invitado");
''', [([], "Hola, invitado")], "Un dato de la sesión puede no existir todavía."),
 W("Reto: simula un carrito de compras en la sesión. Lee comandos hasta el final de la entrada: «agregar X» añade X al carrito, «quitar X» lo quita (si está) y «ver» muestra los productos separados por coma, o vacío si no hay ninguno. Muestra una línea por cada «ver».", [
   r'''
$_SESSION = ["carrito" => []];
while (($linea = fgets(STDIN)) !== false) {
    $linea = trim($linea);
    if ($linea === "ver") {
        echo $_SESSION["carrito"] ? implode(",", $_SESSION["carrito"]) : "vacío", "\n";
        continue;
    }
    [$orden, $producto] = explode(" ", $linea, 2);
    if ($orden === "agregar") {
        $_SESSION["carrito"][] = $producto;
    } elseif ($orden === "quitar") {
        $posicion = array_search($producto, $_SESSION["carrito"]);
        if ($posicion !== false) {
            unset($_SESSION["carrito"][$posicion]);
        }
    }
}
'''],
   [(["agregar pan", "agregar leche", "ver", "quitar pan", "ver", "quitar leche", "ver"], "pan,leche\nleche\nvacío"),
    (["ver"], "vacío"), (["agregar té", "quitar café", "ver"], "té")],
   "El carrito es un arreglo en $_SESSION: agrega con [], quita con array_search y unset."),
], "Por qué existen las sesiones, `session_start()`, `$_SESSION`, la cookie `PHPSESSID`, el flujo de login, panel y logout, proteger páginas con redirección y `exit`, `session_regenerate_id` y la fijación de sesión, y cómo simular `$_SESSION` en los ejercicios.",
   "Cookies (lección 36), cabeceras y redirecciones (lección 35), formularios POST (lección 33) y arreglos anidados (lección 14).")

# ---------------------------------------------------------------- 38
ej(r'''
file_put_contents("encabezado.php", "<header><h1><?= \$titulo ?></h1></header>\n");
file_put_contents("pie.php", "<footer>© 2026</footer>\n");
$titulo = "Inicio";
require __DIR__ . "/encabezado.php";
echo "<p>Contenido</p>\n";
require __DIR__ . "/pie.php";
''', "<header><h1>Inicio</h1></header>\n<p>Contenido</p>\n<footer>© 2026</footer>")
ej(r'''
file_put_contents("config.php", '<?php return ["app" => "Tienda", "iva" => 0.18];');
$config = require "config.php";
echo $config["app"], " ", $config["iva"], "\n";
file_put_contents("lib.php", '<?php function doble($n) { return $n * 2; }');
include_once "lib.php";
include_once "lib.php";
echo doble(4), "\n";
function render(string $archivo, array $datos): string {
    extract($datos);
    ob_start();
    require $archivo;
    return ob_get_clean();
}
file_put_contents("saludo.phtml", '<p>Hola, <?= htmlspecialchars($nombre) ?> (<?= $edad ?>)</p>');
echo render("saludo.phtml", ["nombre" => "<Ana>", "edad" => 20]);
''', "Tienda 0.18\n8\n<p>Hola, &lt;Ana&gt; (20)</p>")
ej_error('''<?php
echo "a";
include "falta.php";
echo "b";''', "Warning: include(falta.php): Failed to open stream: No such file or directory", etiqueta=False)
ej_error('''<?php
require "falta.php";
echo "b";''', "Fatal error: Uncaught Error: Failed opening required 'falta.php'", etiqueta=False)
ej_error('''<?php
file_put_contents("lib.php", '<?php function doble($n) { return $n * 2; }');
include "lib.php";
include "lib.php";''', "Fatal error: Cannot redeclare doble() (previously declared in", etiqueta=False)

leccion(38, "include, require y plantillas", r'''
Un sitio web tiene muchas páginas, y casi todas comparten partes: el encabezado, el menú, el pie. Si copias ese HTML en cada archivo, un cambio en el menú obliga a editar cincuenta páginas. La solución es escribir cada parte una sola vez en su propio archivo y traerla donde haga falta con `include` o `require`.

Imagina que `encabezado.php` contiene `<header><h1><?= $titulo ?></h1></header>` y `pie.php` contiene `<footer>© 2026</footer>`. Una página los usa así:

```
<?php
$titulo = "Inicio";
require __DIR__ . "/encabezado.php";
echo "<p>Contenido</p>\n";
require __DIR__ . "/pie.php";
```

El resultado es el HTML completo, armado con las tres piezas:

```
<header><h1>Inicio</h1></header>
<p>Contenido</p>
<footer>© 2026</footer>
```

Lo que hace `require` es copiar el contenido del archivo en ese punto y ejecutarlo como si estuviera escrito ahí. Por eso el archivo incluido ve las variables que ya existen (`$titulo`) y puede usar `<?= ?>`. Al principio de un archivo incluido hay que abrir otra vez con `<?php` si lo que tiene es código.

Cuatro formas de traer un archivo:
`include`: si el archivo no existe, da un `Warning` y el programa **sigue**
`require`: si no existe, es un error fatal y el programa **se detiene**
`include_once` y `require_once`: como las anteriores, pero no cargan el mismo archivo dos veces

```
echo "a";
include "falta.php";
echo "b";
```

Con `include`: `Warning: include(falta.php): Failed to open stream: No such file or directory`, y el programa sigue y escribe `b`. Con `require`: `Fatal error: Uncaught Error: Failed opening required 'falta.php'` y se detiene. Usa `require` para lo que el programa no puede vivir sin (configuración, funciones) e `include` para partes opcionales.

El `_once` evita un error muy común. Si dos archivos traen el mismo archivo de funciones y no usas `_once`, la segunda carga intenta definir de nuevo las mismas funciones:

```
include "lib.php";
include "lib.php";
```

da `Fatal error: Cannot redeclare doble() (previously declared in ...)`. Con `include_once "lib.php";` repetido, el archivo solo se carga una vez y todo funciona. Para archivos de funciones y de clases, usa siempre `require_once`.

Rutas. Una ruta como `"encabezado.php"` se busca relativa a donde se ejecutó el programa, no a donde está el archivo que hace el `require`. Cuando un archivo incluido incluye otro, eso se vuelve un lío. La solución es construir la ruta desde `__DIR__` (la carpeta del archivo actual, lección 28): `require __DIR__ . "/encabezado.php";`.

Archivos que devuelven datos. Un archivo incluido puede terminar con `return`, y entonces `require` vale ese valor. Es la forma habitual de guardar la configuración:

```
// config.php
<?php return ["app" => "Tienda", "iva" => 0.18];

// en otro archivo
$config = require "config.php";
echo $config["app"], " ", $config["iva"];
```

Salida: `Tienda 0.18`.

Plantillas. Para separar la lógica (calcular, consultar) del HTML (mostrar), se escribe una función que carga una plantilla pasándole datos. Usa dos herramientas nuevas: `extract($datos)` convierte las claves de un arreglo en variables (`["nombre" => "Ana"]` crea `$nombre`), y el buffer de salida (`ob_start()` empieza a guardar todo lo que se escribe en vez de enviarlo, y `ob_get_clean()` entrega lo guardado como un texto y lo borra):

```
function render(string $archivo, array $datos): string {
    extract($datos);
    ob_start();
    require $archivo;
    return ob_get_clean();
}
```

Con una plantilla `saludo.phtml` que contenga `<p>Hola, <?= htmlspecialchars($nombre) ?> (<?= $edad ?>)</p>`, la llamada `echo render("saludo.phtml", ["nombre" => "<Ana>", "edad" => 20]);` produce:

```
<p>Hola, &lt;Ana&gt; (20)</p>
```

Las plantillas se suelen guardar con extensión `.phtml` o `.php` y contienen casi solo HTML con `<?= ?>`, ciclos y condicionales con la sintaxis alternativa (lección 31). Fíjate en que **la plantilla es la que escapa** lo que muestra (`htmlspecialchars`). Así lo harán después los frameworks como Laravel, que usan su propio sistema de plantillas.

Errores comunes:
Usar `include` para algo imprescindible: el programa sigue con la configuración o las funciones sin cargar.
Cargar dos veces un archivo de funciones sin `_once`.
Rutas relativas que dejan de funcionar al mover el archivo: usa `__DIR__`.
Armar el nombre del archivo con un dato del visitante (`require $_GET["pagina"] . ".php"`): permite ejecutar archivos no previstos (lección 58). Usa siempre una lista de páginas permitidas.
Que el archivo incluido escriba contenido antes de que se envíen las cabeceras (lección 35), o que tenga un espacio antes del `<?php`.

Idea clave: `require` (y `require_once`) trae un archivo y lo ejecuta ahí; sirve para repetir encabezados y pies, cargar funciones y configuración, y con `extract`, `ob_start` y `ob_get_clean` se construye un sistema simple de plantillas.
''', [
 P("¿Qué se imprime?", r'''
file_put_contents("saludo.php", '<?php return "Hola";');
echo include "saludo.php";
''', "Hola", "1", "saludo.php"),
 F("Carga el archivo de funciones una sola vez y úsalo.", r'''
file_put_contents("lib.php", '<?php function doble($n) { return $n * 2; }');
{{require_once}} {{__DIR__}} . "/lib.php";
echo doble(4);
''', ["include", "__FILE__", "load"], "8"),
 O("Ordena el programa: crea el archivo con la función, cárgalo y úsala.", [
   r'''file_put_contents("lib.php", '<?php function triple($n) { return $n * 3; }');''',
   r'require "lib.php";', r'echo triple(5);'], "15"),
 X("Este programa debería avisar de que falta la configuración y seguir, pero se detiene con un error fatal. Arréglalo.", r'''
require "config.php";
echo "ok";
''', r'''
if (file_exists("config.php")) {
    require "config.php";
}
echo "ok";
''', [([], "ok")], "Comprueba que el archivo existe antes de cargarlo."),
 W("Reto: escribe una función render(string $plantilla, array $datos): string que reemplace cada {{clave}} de la plantilla por su valor. Lee la plantilla en la primera línea y después líneas con el formato clave=valor hasta el final de la entrada. Muestra el resultado. Las claves que no tengan valor se quedan igual.", [
   r'''
function render(string $plantilla, array $datos): string {
    foreach ($datos as $clave => $valor) {
        $plantilla = str_replace("{{" . $clave . "}}", $valor, $plantilla);
    }
    return $plantilla;
}
$plantilla = trim(fgets(STDIN));
$datos = [];
while (($linea = fgets(STDIN)) !== false) {
    $linea = trim($linea);
    if ($linea === "") {
        continue;
    }
    [$clave, $valor] = explode("=", $linea, 2);
    $datos[$clave] = $valor;
}
echo render($plantilla, $datos);
''', r'''
function render(string $plantilla, array $datos): string {
    return preg_replace_callback('/\{\{(\w+)\}\}/', fn($m) => $datos[$m[1]] ?? $m[0], $plantilla);
}
$plantilla = trim(fgets(STDIN));
$datos = [];
while (($linea = fgets(STDIN)) !== false) {
    if (trim($linea) !== "") {
        [$k, $v] = explode("=", trim($linea), 2);
        $datos[$k] = $v;
    }
}
echo render($plantilla, $datos);
'''],
   [(["Hola {{nombre}}, tienes {{edad}} años", "nombre=Ana", "edad=20"], "Hola Ana, tienes 20 años"),
    (["{{a}} y {{b}}", "a=1"], "1 y {{b}}"), (["sin marcas"], "sin marcas"),
    (["{{x}}{{x}}", "x=ab"], "abab")],
   "Recorre los datos y reemplaza cada {{clave}} con str_replace."),
], "`include`, `require`, `include_once` y `require_once` y su diferencia, `__DIR__` para las rutas, archivos que devuelven datos con `return`, plantillas con `extract`, `ob_start` y `ob_get_clean`, y los errores de redeclarar funciones y de rutas.",
   "PHP dentro de HTML y sintaxis alternativa (lección 31), `htmlspecialchars` (lección 34), archivos y `__DIR__` (lección 28) y funciones (lecciones 17 a 19).")
