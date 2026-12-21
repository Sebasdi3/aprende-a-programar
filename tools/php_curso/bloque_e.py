"""Bloque E — Texto, fechas y formato (lecciones 24 a 27)."""
from comun import *

# ---------------------------------------------------------------- 24
ej(r'''
<?php
$t = "  Programar en PHP es divertido  ";
$t = trim($t);
echo strlen($t), " ", substr($t, 0, 9), " ", substr($t, -9), " ", $t[0], $t[-1], "\n";
echo str_replace("divertido", "genial", $t), "\n";
echo strtolower("ABC"), ucwords("hola mundo feliz"), lcfirst("Casa"), "\n";
var_dump(str_contains($t, "PHP"), str_starts_with($t, "Prog"), str_ends_with($t, "x"));
echo strpos($t, "en"), " ", strrpos($t, "e"), " ", substr_count($t, "r"), "\n";
echo str_pad("7", 3, "0", STR_PAD_LEFT), "|", str_pad("ab", 5, "-", STR_PAD_BOTH), "|", strrev("abc"), "\n";
echo str_word_count("uno dos tres"), " ", ucfirst(strtolower("HOLA")), " ", strcmp("a", "b"), "\n";
''', "29 Programar divertido Po\nProgramar en PHP es genial\nabcHola Mundo Felizcasa\nbool(true)\nbool(true)\nbool(false)\n10 23 4\n007|-ab--|cba\n3 Hola -1", etiqueta=False)
ej(r'''
var_dump(strpos("hola", "h"), strpos("hola", "z"));
var_dump(strpos("hola", "h") !== false);
echo strlen("canción"), " ", mb_strlen("canción"), " ", mb_substr("canción", 0, 3), " ", mb_strtoupper("canción"), "\n";
echo ord("A"), " ", chr(66), " ", chr(ord("a") + 2), "\n";
echo implode("|", str_split("abcdef", 2)), " ", implode("|", explode(",", "a,b,c,d", 2)), "\n";
echo nl2br("a\nb"), " ", strtoupper(substr("hola", 0, 1)) . substr("hola", 1), "\n";
echo wordwrap("una frase larga para cortar", 10, "\n", true);
''', "int(0)\nbool(false)\nbool(true)\n8 7 can CANCIÓN\n65 B c\nab|cd|ef a|b,c,d\na<br />\nb Hola\nuna frase\nlarga para\ncortar")

leccion(24, "Cadenas a fondo", r'''
Los textos son el material de casi todo en la web: nombres, correos, mensajes, direcciones. PHP incluye muchísimas funciones para trabajar con ellos. Las más importantes caben en una lección; el resto las buscas en la documentación cuando las necesites. Lo valioso es conocer los nombres para saber qué buscar.

Un texto se puede ver como una fila de letras numeradas desde 0, igual que un arreglo, y se puede leer una letra con corchetes: `$t[0]` es la primera y `$t[-1]` la última.

```
<?php
$t = "  Programar en PHP es divertido  ";
$t = trim($t);
echo strlen($t), " ", substr($t, 0, 9), " ", substr($t, -9), " ", $t[0], $t[-1], "\n";
echo str_replace("divertido", "genial", $t), "\n";
echo strtolower("ABC"), ucwords("hola mundo feliz"), lcfirst("Casa"), "\n";
```

Salida:

```
29 Programar divertido Po
Programar en PHP es genial
abcHola Mundo Felizcasa
```

Las funciones de esta tanda:
`trim($t)` quita espacios de ambos extremos (`ltrim` solo del inicio y `rtrim` solo del final)
`strlen($t)` cuenta la longitud en bytes
`substr($t, inicio, cantidad)` corta un pedazo; con inicio negativo cuenta desde el final
`str_replace(buscar, reemplazo, texto)` reemplaza todas las apariciones
`strtolower`, `strtoupper`, `ucfirst` (primera letra en mayúscula), `ucwords` (primera letra de cada palabra) y `lcfirst` cambian mayúsculas

Buscar dentro de un texto. Desde PHP 8 hay tres funciones muy legibles que responden `true` o `false`: `str_contains($t, "PHP")`, `str_starts_with($t, "Prog")` y `str_ends_with($t, "x")`. Para saber en qué posición está algo existen `strpos` (la primera aparición), `strrpos` (la última) y `substr_count` (cuántas veces aparece):

```
var_dump(str_contains($t, "PHP"), str_starts_with($t, "Prog"), str_ends_with($t, "x"));
echo strpos($t, "en"), " ", strrpos($t, "e"), " ", substr_count($t, "r"), "\n";
```

Salida:

```
bool(true)
bool(true)
bool(false)
10 23 4
```

Atención con `strpos`: devuelve `false` si no encuentra, y `0` si lo encuentra al principio. Es la misma trampa que `array_search` en la lección 15:

```
var_dump(strpos("hola", "h"), strpos("hola", "z"));
var_dump(strpos("hola", "h") !== false);
```

Salida:

```
int(0)
bool(false)
bool(true)
```

Para saber solo si está, usa `str_contains`; para la posición, compara con `!== false`.

Rellenar, invertir y comparar. `str_pad($t, 3, "0", STR_PAD_LEFT)` rellena hasta un largo (`007`), con `STR_PAD_BOTH` centra; `strrev` invierte; `str_word_count` cuenta palabras; `strcmp($a, $b)` compara y devuelve -1, 0 o 1.

Tildes y la letra ñ. Las letras con tilde ocupan más de un byte, por lo que `strlen("canción")` da 8 y no 7. Para textos en español, usa las versiones con prefijo `mb_` (multibyte): `mb_strlen`, `mb_substr`, `mb_strtoupper`, `mb_str_split`:

```
echo strlen("canción"), " ", mb_strlen("canción"), " ", mb_substr("canción", 0, 3), " ", mb_strtoupper("canción"), "\n";
```

Salida: `8 7 can CANCIÓN`.

Letras y números. `ord("A")` da el código de la letra (65) y `chr(66)` la letra de un código (`B`). Con eso se pueden hacer cifrados, como el de César, que desplaza cada letra una cantidad fija: `chr(ord("a") + 2)` da `c`.

Cortar y unir: `str_split("abcdef", 2)` parte en pedazos de 2 letras (`ab`, `cd`, `ef`); `explode(",", "a,b,c,d", 2)` con un tercer argumento limita los pedazos (el último conserva lo que sobra); `implode` junta; `wordwrap($t, 10, "\n", true)` corta un texto largo en líneas de a lo más 10 letras.

Errores comunes:
Usar `strpos` en un `if` sin comparar con `false`: no detecta una coincidencia en la posición 0.
Usar `strlen`, `substr` o `strtoupper` en textos con tildes y ñ: da resultados cortados o letras rotas. Usa `mb_`.
Creer que las funciones cambian el texto original: `str_replace`, `trim`, `strtoupper`… devuelven un texto nuevo; hay que guardarlo (`$t = trim($t);`).
Confundir el orden de `str_replace` (buscar, reemplazo, texto) con el de `str_contains` (texto, buscar).

Idea clave: PHP tiene funciones para recortar, buscar, reemplazar y comparar textos; usa `mb_` si hay tildes, `str_contains` para saber si algo está y cuidado con el `0` de `strpos`.
''', [
 P("¿Qué se imprime?", r'''
$t = "Hola Mundo";
echo substr($t, 5), "-", strlen($t), "-", strtoupper(substr($t, 0, 4));
''', "Mundo-10-HOLA", "Hola-10-HOLA", "Mundo-9-Hola"),
 F("Muestra sí si el texto contiene la palabra PHP.", r'''
$t = "Aprendo PHP";
if ({{str_contains}}($t, {{"PHP"}})) {
    echo "sí";
}
''', ["strpos", "str_replace", "substr"], "sí"),
 O("Ordena el programa: quita los espacios, se queda con las dos primeras letras y las muestra en mayúsculas junto con su cantidad.", [
   r'$t = "  hola  ";', r'$t = trim($t);', r'$t = substr($t, 0, 2);', r'echo strtoupper($t), " ", strlen($t);'], "HO 2"),
 X("Este programa debería decir «está» si el texto empieza con la letra h, pero dice «no está». Arréglalo.", r'''
$t = "hola";
if (strpos($t, "h")) {
    echo "está";
} else {
    echo "no está";
}
''', [r'''
$t = "hola";
if (strpos($t, "h") !== false) {
    echo "está";
} else {
    echo "no está";
}
''', r'''
$t = "hola";
if (str_contains($t, "h")) {
    echo "está";
} else {
    echo "no está";
}
'''], [([], "está")], "La letra está en la posición 0, y 0 cuenta como falso."),
 W("Reto: cifrado César. Lee un número N (el desplazamiento) y una palabra en minúsculas sin tildes ni espacios. Muestra la palabra con cada letra desplazada N lugares en el abecedario (después de la z vuelve a la a).", [
   r'''
$n = (int) trim(fgets(STDIN));
$palabra = trim(fgets(STDIN));
$resultado = "";
for ($i = 0; $i < strlen($palabra); $i++) {
    $posicion = ord($palabra[$i]) - ord("a");
    $resultado .= chr(ord("a") + ($posicion + $n) % 26);
}
echo $resultado;
''', r'''
$n = (int) trim(fgets(STDIN));
$palabra = trim(fgets(STDIN));
$resultado = "";
foreach (str_split($palabra) as $letra) {
    $resultado .= chr((ord($letra) - 97 + $n) % 26 + 97);
}
echo $resultado;
'''],
   [(["3", "hola"], "krod"), (["1", "xyz"], "yza"), (["0", "php"], "php"), (["13", "abc"], "nop")],
   "Convierte cada letra a número con ord, súmale N, vuelve al inicio con % 26 y conviértela de nuevo con chr."),
], "`trim`, `substr`, `str_replace`, cambio de mayúsculas, `str_contains`/`str_starts_with`/`str_ends_with`, `strpos` y su trampa con el 0, `str_pad`, `strrev`, las funciones `mb_` para tildes, `ord`/`chr`, `str_split`, `explode` con límite y `wordwrap`.",
   "Texto, comillas y concatenación (lección 3), `explode`/`implode` (lección 11) y la trampa del 0 con `array_search` (lección 15).")

# ---------------------------------------------------------------- 25
ej(r'''
<?php
$nombre = "Ana";
$edad = 20;
$precio = 1234.5;
echo sprintf("%s tiene %d años", $nombre, $edad), "\n";
echo sprintf("%.2f|%8.2f|%08.2f|%5d|%-5d|", 3.14159, 3.14159, 3.14159, 42, 42), "\n";
echo sprintf("%05d %x %b %o %c %%", 42, 255, 5, 8, 65), "\n";
echo sprintf("%2\$s %1\$s", "mundo", "hola"), "\n";
echo number_format($precio), " ", number_format($precio, 2), " ", number_format($precio, 2, ",", "."), "\n";
printf("%-10s|%6.1f|\n", "Pan", 2.5);
echo round(3.14159, 2), " ", round(2.5), " ", round(-2.5), " ", floor(2.9), " ", ceil(2.1), " ", intdiv(7, 2), "\n";
var_dump(round(5.0), floor(2.9));
''', "Ana tiene 20 años\n3.14|    3.14|00003.14|   42|42   |\n00042 ff 101 10 A %\nhola mundo\n1,235 1,234.50 1.234,50\nPan       |   2.5|\n3.14 3 -3 2 3 3\nfloat(5)\nfloat(2)", etiqueta=False)
ej_error('''<?php
printf("%d y %d", 5);''', "Fatal error: Uncaught ArgumentCountError: 3 arguments are required, 2 given", etiqueta=False)

leccion(25, "Dar formato: sprintf, printf y number_format", r'''
Los números sin formato se ven mal: `3.14159265`, `1234.5`, `7` donde querías `07`. Para mostrar datos de forma ordenada (precios con dos decimales, columnas alineadas, números con ceros a la izquierda) PHP ofrece `sprintf` y `printf`.

`sprintf($formato, valores...)` devuelve un texto armado a partir de un formato con huecos. `printf` hace lo mismo pero lo muestra directamente. Cada hueco empieza con `%` y termina con una letra que indica el tipo:

```
<?php
$nombre = "Ana";
$edad = 20;
echo sprintf("%s tiene %d años", $nombre, $edad), "\n";
echo sprintf("%.2f|%8.2f|%08.2f|%5d|%-5d|", 3.14159, 3.14159, 3.14159, 42, 42), "\n";
echo sprintf("%05d %x %b %o %c %%", 42, 255, 5, 8, 65), "\n";
echo sprintf("%2\$s %1\$s", "mundo", "hola"), "\n";
```

Salida:

```
Ana tiene 20 años
3.14|    3.14|00003.14|   42|42   |
00042 ff 101 10 A %
hola mundo
```

Las letras más usadas: `%s` texto, `%d` entero, `%f` decimal, `%x` hexadecimal, `%b` binario, `%o` octal, `%c` el carácter de un código y `%%` un signo de porcentaje.

Entre el `%` y la letra se pueden poner ajustes, en este orden:
`-` alinea a la izquierda (por defecto se alinea a la derecha)
`0` rellena con ceros en vez de espacios
un número es el ancho mínimo total: `%5d` ocupa al menos 5 posiciones
`.2` (solo con `%f`) es la cantidad de decimales: `%.2f` muestra 3.14
`%8.2f` es ancho 8 y 2 decimales; `%08.2f` lo rellena con ceros (`00003.14`)

`%2$s %1$s` usa los valores por su posición, útil para repetir o reordenar. Dentro de comillas dobles hay que escribir `\$` para que PHP no lo tome por una variable.

`printf` es ideal para tablas alineadas:

```
printf("%-10s|%6.1f|\n", "Pan", 2.5);
```

Salida: `Pan       |   2.5|` (el texto a la izquierda en 10 posiciones y el número a la derecha en 6).

Dinero y miles. Para mostrar números con separador de miles, usa `number_format($n, decimales, separador_decimal, separador_miles)`:

```
$precio = 1234.5;
echo number_format($precio), " ", number_format($precio, 2), " ", number_format($precio, 2, ",", "."), "\n";
```

Salida:

```
1,235 1,234.50 1.234,50
```

Sin más argumentos redondea a entero y usa coma para los miles y punto para los decimales (formato inglés). Para el formato español, se pasan los separadores. Importante: `number_format` devuelve un **texto**, así que se usa solo para mostrar, nunca para seguir calculando.

Redondear. `round($n, decimales)` redondea al más cercano (el .5 sube, en valor absoluto), `floor` redondea hacia abajo y `ceil` hacia arriba:

```
echo round(3.14159, 2), " ", round(2.5), " ", round(-2.5), " ", floor(2.9), " ", ceil(2.1), " ", intdiv(7, 2), "\n";
var_dump(round(5.0), floor(2.9));
```

Salida:

```
3.14 3 -3 2 3 3
float(5)
float(2)
```

Fíjate en que `round`, `floor` y `ceil` devuelven `float` (aunque el valor sea entero); si necesitas un `int`, convierte con `(int)`. `intdiv` divide y devuelve un entero.

Para dinero, usa siempre dos decimales al mostrar: `number_format($total, 2)` o `sprintf("%.2f", $total)`. (Para cálculos monetarios serios se trabaja en centavos con enteros, porque los decimales no son exactos, como vimos en la lección 5.)

Errores comunes:
Dar menos valores de los que pide el formato: `printf("%d y %d", 5)` da `Fatal error: Uncaught ArgumentCountError: 3 arguments are required, 2 given`.
Usar `%d` con un número con decimales: los corta, no los redondea (`%d` de 3.9 da 3).
Seguir calculando con el resultado de `number_format` (es un texto con comas).
Escribir `%2$s` sin escapar el signo de dólar en comillas dobles.

Idea clave: `sprintf` y `printf` arman textos con huecos (`%s`, `%d`, `%.2f`), con ancho, relleno y alineación; `number_format` pone miles y decimales; `round`, `floor` y `ceil` redondean.
''', [
 P("¿Qué se imprime?", r'''
echo sprintf("%05.1f|%-4s|%3d", 3.14159, "ab", 7);
''', "003.1|ab  |  7", "3.14|ab|7", "003.1|  ab|7  "),
 F("Muestra el precio con dos decimales y separador de miles en formato español.", r'''
$precio = 1234.5;
echo {{number_format}}($precio, {{2}}, ",", ".");
''', ["sprintf", "3", "round"], "1.234,50"),
 O("Ordena el programa: se compran 3 unidades, se suma un recargo de 0.03 y se muestra el total con dos decimales.", [
   r'$precio = 9.99;', r'$total = $precio * 3;', r'$total += 0.03;', r'echo sprintf("%.2f", $total);'],
   "30.00"),
 X("Este programa debería mostrar el número con ceros a la izquierda hasta 4 cifras (0042), pero muestra 42. Arréglalo.", r'''
$n = 42;
echo sprintf("%d", $n);
''', r'''
$n = 42;
echo sprintf("%04d", $n);
''', [([], "0042")], "Hay que pedir un ancho de 4 y que se rellene con ceros."),
 W("Reto: recibo. Lee N y después N líneas con el formato producto cantidad precio (por ejemplo: Pan 3 1.5). Muestra cada línea como el producto alineado a la izquierda en 10 posiciones, la cantidad en 3 posiciones y el subtotal con 2 decimales en 8 posiciones, y al final una línea TOTAL con el total con 2 decimales en 8 posiciones, así: Pan         3    4.50", [
   r'''
$n = (int) trim(fgets(STDIN));
$total = 0;
for ($i = 0; $i < $n; $i++) {
    [$producto, $cantidad, $precio] = explode(" ", trim(fgets(STDIN)));
    $subtotal = $cantidad * $precio;
    $total += $subtotal;
    printf("%-10s%3d%8.2f\n", $producto, $cantidad, $subtotal);
}
printf("%-10s%3s%8.2f\n", "TOTAL", "", $total);
'''],
   [(["2", "Pan 3 1.5", "Leche 2 3.25"], "Pan         3    4.50\nLeche       2    6.50\nTOTAL           11.00"),
    (["1", "Cafe 1 2"], "Cafe        1    2.00\nTOTAL            2.00")],
   "Usa printf con %-10s para el nombre, %3d para la cantidad y %8.2f para los importes."),
], "`sprintf`, `printf` y sus marcas (`%s`, `%d`, `%f`, `%x`, `%b`, ancho, relleno, alineación y posiciones `%1$s`), `number_format`, `round`, `floor`, `ceil` y el error de argumentos insuficientes.",
   "Cadenas (lección 24), decimales y su imprecisión (lecciones 2 y 5) y leer listas de registros con `explode` (lecciones 11 y 14).")

# ---------------------------------------------------------------- 26
ej(r'''
<?php
echo preg_match('/\d+/', "Pedido 4521 listo", $m), " ", $m[0], "\n";
echo preg_match('/^\d{4}-\d{2}-\d{2}$/', "2026-12-20"), preg_match('/^\d{4}-\d{2}-\d{2}$/', "20/12/2026"), "\n";
echo preg_match_all('/\d+/', "a1 b22 c333", $todos), " ", implode(",", $todos[0]), "\n";
echo preg_replace('/\s+/', " ", "mucho    espacio\n aquí"), "\n";
echo preg_replace('/(\w+) (\w+)/', '$2 $1', "hola mundo"), "\n";
echo implode("|", preg_split('/[,;]\s*/', "a, b;c,  d")), "\n";
echo preg_match('/(?<anio>\d{4})-(?<mes>\d{2})/', "fecha 2026-12", $f), " ", $f["anio"], "/", $f["mes"], "\n";
echo preg_match('/hola/i', "HOLA mundo"), preg_match('/^[a-z]+$/', "abc1"), preg_match('/colou?r/', "color"), "\n";
var_dump(filter_var("ana@correo.com", FILTER_VALIDATE_EMAIL), filter_var("ana@", FILTER_VALIDATE_EMAIL), filter_var("42", FILTER_VALIDATE_INT));
''', "1 4521\n10\n3 1,22,333\nmucho espacio aquí\nmundo hola\na|b|c|d\n1 2026/12\n101\nstring(14) \"ana@correo.com\"\nbool(false)\nint(42)", etiqueta=False)

leccion(26, "Expresiones regulares básicas", r'''
¿Cómo compruebas que un texto «parece un teléfono»? ¿O que una fecha tiene el formato `2026-12-20`? ¿O sacas todos los números de una frase? Con `strpos` y `substr` sería un enredo. Una expresión regular (regex) es un patrón que describe la forma que debe tener un texto, y PHP lo compara con el texto. Es un mini-lenguaje, algo difícil de leer al principio, pero muy potente. Aquí vemos lo esencial.

Un patrón en PHP se escribe como un texto con delimitadores (casi siempre `/`) y entre comillas simples, para que `\d` no se confunda con un escape de PHP: `'/\d+/'`.

```
<?php
echo preg_match('/\d+/', "Pedido 4521 listo", $m), " ", $m[0], "\n";
```

Salida: `1 4521`. `preg_match` devuelve 1 si el patrón aparece y 0 si no; el tercer argumento (`$m`) recibe lo que coincidió (`$m[0]` es todo el trozo encontrado).

Piezas del patrón:
`\d` un dígito, `\w` una letra, un número o `_`, `\s` un espacio (o tabulador o salto de línea), `.` cualquier carácter
`[abc]` una de esas letras, `[a-z]` una letra minúscula, `[^0-9]` cualquier cosa menos un dígito
`+` una o más veces, `*` cero o más, `?` cero o una (opcional), `{4}` exactamente 4 veces, `{2,5}` de 2 a 5
`^` inicio del texto y `$` final del texto: sirven para exigir que **todo** el texto cumpla el patrón
`( )` agrupa y captura, `|` significa «o», y `\` quita el significado especial (`\.` es un punto de verdad)

```
echo preg_match('/^\d{4}-\d{2}-\d{2}$/', "2026-12-20"), preg_match('/^\d{4}-\d{2}-\d{2}$/', "20/12/2026"), "\n";
```

Salida: `10`. El primer texto tiene la forma año-mes-día (1), el segundo no (0). Sin `^` y `$`, el patrón se aceptaría si apareciera en cualquier parte del texto.

Las funciones principales:
`preg_match` ¿hay una coincidencia? (y qué es)
`preg_match_all` encuentra todas; devuelve la cantidad
`preg_replace` reemplaza lo que coincide
`preg_split` corta el texto donde coincida el patrón

```
echo preg_match_all('/\d+/', "a1 b22 c333", $todos), " ", implode(",", $todos[0]), "\n";
echo preg_replace('/\s+/', " ", "mucho    espacio\n aquí"), "\n";
echo preg_replace('/(\w+) (\w+)/', '$2 $1', "hola mundo"), "\n";
echo implode("|", preg_split('/[,;]\s*/', "a, b;c,  d")), "\n";
```

Salida:

```
3 1,22,333
mucho espacio aquí
mundo hola
a|b|c|d
```

En la segunda línea, `\s+` reemplaza cualquier cantidad de espacios (o saltos de línea) por uno solo. En la tercera, los paréntesis capturan dos palabras y `$2 $1` las devuelve en orden inverso. En la cuarta, el patrón `[,;]\s*` corta en cada coma o punto y coma, junto con los espacios que le sigan.

Grupos con nombre y opciones. Un grupo `(?<nombre>...)` se lee luego por su nombre; la opción `i` al final del patrón ignora mayúsculas:

```
echo preg_match('/(?<anio>\d{4})-(?<mes>\d{2})/', "fecha 2026-12", $f), " ", $f["anio"], "/", $f["mes"], "\n";
echo preg_match('/hola/i', "HOLA mundo"), preg_match('/^[a-z]+$/', "abc1"), preg_match('/colou?r/', "color"), "\n";
```

Salida:

```
1 2026/12
101
```

Para validar datos comunes no inventes tu propio patrón: PHP tiene `filter_var`, que ya sabe validar correos, enteros, direcciones web:

```
var_dump(filter_var("ana@correo.com", FILTER_VALIDATE_EMAIL), filter_var("ana@", FILTER_VALIDATE_EMAIL), filter_var("42", FILTER_VALIDATE_INT));
```

Salida:

```
string(14) "ana@correo.com"
bool(false)
int(42)
```

Devuelve el valor (ya convertido) si es válido y `false` si no. Lo usaremos mucho en los formularios.

Errores comunes:
Olvidar los delimitadores `/ /`, o usar comillas dobles: el `\d` se mezcla con los escapes de PHP.
Olvidar `^` y `$` al validar: `'/\d{4}/'` acepta `"abc12345xyz"`.
Intentar validar un correo con una regex casera: usa `filter_var`.
Escribir un patrón enorme de una vez: constrúyelo por partes y pruébalo con ejemplos.
Confundir `preg_match` (devuelve 0 o 1) con el texto encontrado, que queda en el tercer argumento.

Idea clave: una expresión regular describe la forma de un texto; `preg_match`, `preg_match_all`, `preg_replace` y `preg_split` la usan, y `filter_var` ya valida los casos comunes.
''', [
 P("¿Qué se imprime?", r'''
echo preg_match('/^\d{3}$/', "123"), preg_match('/^\d{3}$/', "1234"), preg_match('/^\d{3}$/', "12a");
''', "100", "111", "110"),
 F("Comprueba que el texto sean exactamente 5 dígitos.", r'''
$cp = "15001";
echo preg_match('{{/^\d{5}$/}}', $cp) {{?}} "válido" : "inválido";
''', ["/\\d{5}/", "!", "&&"], "válido"),
 O("Ordena el programa: cuenta los números de la frase y muestra su suma.", [
   r'$texto = "tengo 3 gatos y 12 peces";', r"preg_match_all('/\d+/', $texto, $m);",
   r'$suma = array_sum($m[0]);', r'echo $suma;'], "15"),
 X("Este programa debería rechazar «ab12cd» como código de 2 dígitos, pero lo acepta. Arréglalo.", r'''
$c = "ab12cd";
echo preg_match('/\d{2}/', $c) ? "ok" : "no";
''', r'''
$c = "ab12cd";
echo preg_match('/^\d{2}$/', $c) ? "ok" : "no";
''', [([], "no")], "El patrón debe cubrir todo el texto, de principio a fin."),
 W("Reto: lee una línea de texto y muestra la suma de todos los números enteros que aparezcan en ella (0 si no hay ninguno).", [
   r'''
$texto = trim(fgets(STDIN));
preg_match_all('/\d+/', $texto, $m);
echo array_sum($m[0]);
''', r'''
$texto = trim(fgets(STDIN));
$cantidad = preg_match_all('/\d+/', $texto, $encontrados);
$suma = 0;
foreach ($encontrados[0] as $numero) {
    $suma += (int) $numero;
}
echo $suma;
'''],
   [(["tengo 3 gatos y 12 peces"], "15"), (["sin numeros"], "0"), (["a1b2c3"], "6"), (["100"], "100")],
   "preg_match_all deja todos los números encontrados en $m[0]."),
], "Expresiones regulares: delimitadores, `\\d`, `\\w`, `\\s`, clases `[ ]`, cuantificadores, `^` y `$`, grupos y grupos con nombre, la opción `i`, `preg_match`, `preg_match_all`, `preg_replace`, `preg_split` y `filter_var` para validar correos y enteros.",
   "Funciones de texto (lección 24), arreglos y `array_sum` (lecciones 11 y 15) y condicionales y ternario (lección 6).")

# ---------------------------------------------------------------- 27
ej(r'''
<?php
date_default_timezone_set("UTC");
$f = new DateTime("2026-12-20 15:30:00");
echo $f->format("Y-m-d"), " ", $f->format("d/m/Y H:i"), " ", $f->format("N"), " ", $f->format("l, j F Y"), "\n";
$f->modify("+10 days");
echo $f->format("Y-m-d"), " ", (new DateTime("2026-01-31"))->modify("+1 month")->format("Y-m-d"), "\n";
$a = new DateTime("2026-01-01");
$b = new DateTime("2026-03-01");
$d = $a->diff($b);
echo $d->days, " ", $d->m, " ", $d->invert, " ", $b->diff($a)->invert, "\n";
$nac = new DateTime("2000-06-15");
echo $nac->diff(new DateTime("2026-12-20"))->y, "\n";
var_dump(checkdate(2, 29, 2024), checkdate(2, 29, 2026));
echo date("Y-m-d", 86400 * 365), " ", strtotime("1970-01-02"), " ", mktime(0, 0, 0, 1, 1, 1971), "\n";
$i = new DateTimeImmutable("2026-12-20");
$j = $i->add(new DateInterval("P1M2D"));
echo $i->format("Y-m-d"), " ", $j->format("Y-m-d"), "\n";
echo $a < $b ? "antes" : "después", " ", max($a, $b)->format("Y-m-d"), "\n";
''', "2026-12-20 20/12/2026 15:30 7 Sunday, 20 December 2026\n2026-12-30 2026-03-03\n59 2 0 1\n26\nbool(true)\nbool(false)\n1971-01-01 86400 31536000\n2026-12-20 2027-01-22\nantes 2026-03-01", etiqueta=False)
ej_error('''<?php
new DateTime("esto no es una fecha");''', "Fatal error: Uncaught DateMalformedStringException: Failed to parse time string (esto no es una fecha) at position 0 (e)", etiqueta=False)

leccion(27, "Fechas y horas con DateTime", r'''
Las fechas parecen fáciles hasta que las programas: meses de 28, 30 y 31 días, años bisiestos, husos horarios. Por eso PHP trae herramientas que ya resuelven todo eso. No calcules fechas «a mano» con números.

La clase `DateTime` representa un instante. Se crea con un texto de fecha y se muestra con `format`, donde cada letra es una parte de la fecha:

```
<?php
date_default_timezone_set("UTC");
$f = new DateTime("2026-12-20 15:30:00");
echo $f->format("Y-m-d"), " ", $f->format("d/m/Y H:i"), " ", $f->format("N"), " ", $f->format("l, j F Y"), "\n";
```

Salida:

```
2026-12-20 20/12/2026 15:30 7 Sunday, 20 December 2026
```

(Todavía no hemos visto qué es una clase ni qué significa la flecha `->`: por ahora lee `$f->format("Y-m-d")` como «pídele a `$f` que se muestre con este formato». Lo verás con calma en la lección 39.)

Las letras de `format` más usadas: `Y` año de 4 cifras, `y` de 2, `m` mes con dos cifras, `n` mes sin cero, `d` día con dos cifras, `j` sin cero, `H` hora (00-23), `i` minutos, `s` segundos, `N` día de la semana (1 = lunes … 7 = domingo), `l` nombre del día y `F` nombre del mes (ambos en inglés).

La zona horaria influye en la hora; para que tu programa no dependa de la configuración, fíjala al inicio con `date_default_timezone_set("UTC")` o la de tu país (por ejemplo `"America/Lima"`).

Calcular con fechas. `modify` mueve la fecha con frases como `"+10 days"` o `"-1 month"`; `diff` calcula la diferencia entre dos fechas:

```
$f->modify("+10 days");
echo $f->format("Y-m-d"), " ", (new DateTime("2026-01-31"))->modify("+1 month")->format("Y-m-d"), "\n";
$a = new DateTime("2026-01-01");
$b = new DateTime("2026-03-01");
$d = $a->diff($b);
echo $d->days, " ", $d->m, " ", $d->invert, " ", $b->diff($a)->invert, "\n";
$nac = new DateTime("2000-06-15");
echo $nac->diff(new DateTime("2026-12-20"))->y, "\n";
```

Salida:

```
2026-12-30 2026-03-03
59 2 0 1
26
```

Hay detalles que sorprenden: `31 de enero + 1 mes` da 3 de marzo, porque febrero no tiene día 31 y PHP «se pasa» a marzo. La diferencia entre dos fechas tiene varias partes: `days` es el total de días (59), `m` los meses completos (2), `y` los años completos, y `invert` vale 1 si la segunda fecha es anterior a la primera. Con `diff` calculas edades: los años completos entre la fecha de nacimiento y hoy (en el ejemplo, 26).

Las fechas se pueden comparar directamente con `<`, `>` y `==`, y ordenar con `usort` y `<=>`.

Validar y convertir. `checkdate(mes, día, año)` dice si una fecha existe (el 29 de febrero de 2024 sí, el de 2026 no). `strtotime("1970-01-02")` convierte un texto a «timestamp» (los segundos desde el 1 de enero de 1970, la época Unix), `mktime(h, i, s, mes, día, año)` crea uno, y `date("Y-m-d", $timestamp)` lo vuelve a texto. Los timestamps son cómodos para guardar y comparar, pero para el resto de operaciones, usa `DateTime`.

```
var_dump(checkdate(2, 29, 2024), checkdate(2, 29, 2026));
echo date("Y-m-d", 86400 * 365), " ", strtotime("1970-01-02"), " ", mktime(0, 0, 0, 1, 1, 1971), "\n";
```

Salida:

```
bool(true)
bool(false)
1971-01-01 86400 31536000
```

`DateTime` tiene un primo, `DateTimeImmutable`, que **no cambia**: sus métodos devuelven una fecha nueva en vez de modificar la original. Evita errores por modificar una fecha sin querer, así que es la que se recomienda:

```
$i = new DateTimeImmutable("2026-12-20");
$j = $i->add(new DateInterval("P1M2D"));
echo $i->format("Y-m-d"), " ", $j->format("Y-m-d"), "\n";
```

Salida: `2026-12-20 2027-01-22`. El texto `"P1M2D"` es un intervalo: un período (P) de 1 mes (M) y 2 días (D).

Errores comunes:
Calcular días con restas de números en vez de `diff`.
Mostrar nombres de días y meses y esperar español: `format("l")` da `Sunday`. Para español, arma un arreglo con los nombres y búscalos por el número (por ejemplo `$dias[$f->format("N")]`).
Pasar un texto que PHP no entiende: `new DateTime("esto no es una fecha")` da `Fatal error: Uncaught DateMalformedStringException: Failed to parse time string (esto no es una fecha) at position 0 (e)` (en versiones anteriores a PHP 8.3 la excepción se llama simplemente `Exception`). Valida antes con `checkdate` o `DateTime::createFromFormat`.
Olvidar la zona horaria y obtener horas distintas en cada computadora.
Cambiar una fecha con `modify` creyendo que se creó una copia.

Idea clave: usa `DateTime` (o `DateTimeImmutable`) para crear, mostrar con `format`, mover con `modify` y comparar con `diff`; `checkdate` valida y los timestamps se usan para guardar.
''', [
 P("¿Qué se imprime?", r'''
$f = new DateTime("2026-03-15");
$f->modify("+20 days");
echo $f->format("d/m/Y");
''', "04/04/2026", "04/03/2026", "35/03/2026"),
 F("Muestra la fecha en el formato día/mes/año.", r'''
$f = new DateTime("2026-12-20");
echo $f->{{format}}("{{d/m/Y}}");
''', ["modify", "Y-m-d", "diff"], "20/12/2026"),
 O("Ordena el programa: crea una fecha, calcula otra 30 días después y muestra cuántos días hay entre las dos.", [
   r'$a = new DateTimeImmutable("2026-01-01");', r'$b = $a->modify("+30 days");', r'$d = $a->diff($b);',
   r'echo $d->days;'], "30"),
 X("Este programa debería decir si el 29 de febrero de 2026 existe, pero lanza un error. Arréglalo usando checkdate.", r'''
$f = new DateTime("2026-02-30 de febrero");
echo "existe";
''', r'''
echo checkdate(2, 29, 2026) ? "existe" : "no existe";
''', [([], "no existe")], "Valida con checkdate(mes, día, año) en vez de crear la fecha a ciegas."),
 W("Reto: edad. Lee la fecha de nacimiento y la fecha de hoy (las dos con el formato AAAA-MM-DD) y muestra la edad en años cumplidos.", [
   r'''
$nacimiento = new DateTime(trim(fgets(STDIN)));
$hoy = new DateTime(trim(fgets(STDIN)));
echo $nacimiento->diff($hoy)->y;
''', r'''
$nac = new DateTimeImmutable(trim(fgets(STDIN)));
$hoy = new DateTimeImmutable(trim(fgets(STDIN)));
$edad = $nac->diff($hoy);
echo $edad->y;
'''],
   [(["2000-06-15", "2026-12-20"], "26"), (["2000-12-20", "2026-12-20"], "26"), (["2000-12-21", "2026-12-20"], "25"),
    (["2026-01-01", "2026-12-20"], "0")],
   "diff entre las dos fechas tiene la propiedad y con los años completos."),
], "`DateTime` y `DateTimeImmutable`, `format` y sus letras, `modify`, `add` con `DateInterval`, `diff` (`days`, `y`, `m`, `invert`), comparar fechas, `checkdate`, timestamps con `strtotime`, `mktime` y `date`, la zona horaria y los errores de fechas mal escritas.",
   "Funciones y retornos (lecciones 17 a 19), `printf`/`sprintf` y formatos (lección 25) y ordenar con `usort` (lección 22).")
