"""Bloque D — Funciones (lecciones 17 a 23)."""
from comun import *

# ---------------------------------------------------------------- 17
ej(r'''
<?php
function saludar($nombre) {
    return "Hola, $nombre";
}
echo saludar("Ana"), "\n";
function area($base, $altura) {
    return $base * $altura / 2;
}
echo area(6, 4), "\n";
''', "Hola, Ana\n12", etiqueta=False)
ej(r'''
echo doble(4), "\n";
function doble($n) {
    return $n * 2;
}
function mostrar($texto) {
    echo $texto, "\n";
}
$r = mostrar("hola");
var_dump($r);
function signo($n) {
    if ($n < 0) {
        return "negativo";
    }
    if ($n === 0) {
        return "cero";
    }
    return "positivo";
}
echo signo(-3), " ", signo(0), " ", signo(8);
''', "8\nhola\nNULL\nnegativo cero positivo")
ej_error('''<?php
function area($base, $altura) {
    return $base * $altura / 2;
}
echo area(6);''', "Too few arguments to function area(), 1 passed in /ruta/programa.php on line 5 and exactly 2 expected", etiqueta=False)
ej_error('''<?php
echo saludr("Ana");''', "Call to undefined function saludr()", etiqueta=False)
ej_error('''<?php
function f() {
    $x = 1;
}
f();
echo $x;''', "Warning: Undefined variable $x", etiqueta=False)

leccion(17, "Funciones: parámetros y return", r'''
Hasta ahora todo tu código se ejecuta de arriba abajo, una sola vez. Cuando necesitas hacer lo mismo en varios lugares (calcular un precio con IVA, validar un correo, dar formato a una fecha), copiar y pegar es una mala idea: si hay que cambiarlo, hay que acordarse de cambiar todas las copias. Una función es un bloque de código con nombre que escribes una vez y usas cuantas veces quieras.

Piensa en una máquina de café: le entregas ingredientes (agua, café), hace su trabajo por dentro y te devuelve una taza. No necesitas saber cómo funciona por dentro, solo qué le das y qué te devuelve. En una función, lo que le das se llama parámetros, y lo que devuelve se llama valor de retorno.

```
<?php
function saludar($nombre) {
    return "Hola, $nombre";
}
echo saludar("Ana"), "\n";
function area($base, $altura) {
    return $base * $altura / 2;
}
echo area(6, 4), "\n";
```

Salida:

```
Hola, Ana
12
```

Paso a paso:
`function saludar($nombre) { ... }` define la función: `saludar` es su nombre y `$nombre` es el parámetro (una variable que existe solo dentro de la función)
`return "Hola, $nombre";` devuelve ese texto a quien llamó a la función, y la función termina ahí
`saludar("Ana")` llama a la función. El valor `"Ana"` se llama argumento y se guarda en `$nombre`
`echo saludar("Ana")` muestra lo que devolvió. Una llamada a una función con `return` se puede usar donde iría un valor: dentro de un `echo`, de una operación o guardada en una variable
`area(6, 4)` pasa dos argumentos, que se asignan a los parámetros en orden: `$base` es 6 y `$altura` es 4

Cada función debe hacer una sola cosa y tener un nombre que diga qué (`calcularIva`, `esPar`, `saludar`). Usamos `camelCase` en español, igual que con las variables.

Tres cosas que conviene saber:

`return` termina la función de inmediato, así que puedes tener varios `return` en distintos caminos:

```
function signo($n) {
    if ($n < 0) {
        return "negativo";
    }
    if ($n === 0) {
        return "cero";
    }
    return "positivo";
}
echo signo(-3), " ", signo(0), " ", signo(8);
```

Salida: `negativo cero positivo`.

Una función sin `return` devuelve `null`. Es lo que pasa si usas `echo` dentro de la función en vez de `return`: la función muestra el texto, pero no entrega ningún valor:

```
function mostrar($texto) {
    echo $texto, "\n";
}
$r = mostrar("hola");
var_dump($r);
```

Salida:

```
hola
NULL
```

Regla práctica: si el resultado se va a usar después (guardar, sumar, comparar), usa `return`. Si solo se va a mostrar, puedes usar `echo`, pero casi siempre es mejor devolver el valor y mostrarlo afuera, porque así la función se puede reutilizar.

Las funciones se pueden usar antes de la línea donde están escritas: PHP lee primero todo el archivo. Por eso `echo doble(4);` funciona aunque `doble` se escriba más abajo. Aun así, por orden y claridad, escribe las funciones al principio.

Errores comunes:
Olvidar el `return`: la función calcula bien pero devuelve `null`, y el `echo` no muestra nada.
Llamar con menos argumentos de los que pide: `area(6)` da `Fatal error: Uncaught ArgumentCountError: Too few arguments to function area(), 1 passed in ... and exactly 2 expected`.
Escribir mal el nombre: `saludr("Ana")` da `Fatal error: Uncaught Error: Call to undefined function saludr()`.
Usar afuera una variable creada adentro: `$x` creada dentro de la función no existe afuera, y da `Warning: Undefined variable $x`. Lo verás con detalle en la lección 20.

Idea clave: una función agrupa código con nombre; recibe parámetros, devuelve un valor con `return` y puede llamarse todas las veces que haga falta.
''', [
 P("¿Qué se imprime?", r'''
function doble($n) {
    return $n * 2;
}
echo doble(3) + doble(4);
''', "14", "7", "24"),
 F("Escribe una función que devuelva el cuadrado de un número.", r'''
function cuadrado({{$n}}) {
    {{return}} $n * $n;
}
echo cuadrado(5);
''', ["echo", "$cuadrado", "function"], "25"),
 O("Ordena las líneas de la función triple para que triple(5) devuelva 15.", [
   r'function triple($n) {', r'    $r = $n * 3;', r'    return $r;', r'}'], "15", despues="echo triple(5);"),
 X("Esta función debería devolver la suma, pero el programa no muestra nada. Arréglala.", r'''
function suma($a, $b) {
    $a + $b;
}
echo suma(2, 3);
''', r'''
function suma($a, $b) {
    return $a + $b;
}
echo suma(2, 3);
''', [([], "5")], "La función calcula la suma pero no la entrega."),
 W("Reto: escribe una función factorial($n) que devuelva el factorial de n (n! = 1 × 2 × … × n, y 0! = 1). Lee un número y muestra su factorial.", [
   r'''
function factorial($n) {
    $resultado = 1;
    for ($i = 2; $i <= $n; $i++) {
        $resultado *= $i;
    }
    return $resultado;
}
echo factorial((int) trim(fgets(STDIN)));
''', r'''
function factorial($n) {
    $r = 1;
    while ($n > 1) {
        $r *= $n;
        $n--;
    }
    return $r;
}
$n = (int) trim(fgets(STDIN));
echo factorial($n);
'''],
   [(["0"], "1"), (["5"], "120"), (["1"], "1"), (["10"], "3628800")],
   "Multiplica un acumulador por 2, 3, … hasta n y devuélvelo con return."),
], "Definir funciones con `function`, parámetros y argumentos, `return` (y varios `return`), que sin `return` se devuelve `null`, usar funciones antes de definirlas y los errores `ArgumentCountError` y `Call to undefined function`.",
   "Ciclos `for` y `while` (lecciones 8 y 9), condicionales (lección 6) y los patrones acumulador y contador (lección 10).")

# ---------------------------------------------------------------- 18
ej(r'''
<?php
function suma(int $a, int $b): int {
    return $a + $b;
}
echo suma(2, 3), " ", suma("5", "3"), " ", suma(2.0, 3), "\n";
function descripcion(?int $edad): string {
    return $edad === null ? "edad desconocida" : "$edad años";
}
echo descripcion(20), ", ", descripcion(null), "\n";
function id(int|string $valor): string {
    return gettype($valor);
}
echo id(5), " ", id("a"), "\n";
function saludar(string $n): void {
    echo "Hola, $n\n";
}
saludar("Ana");
''', "5 8 5\n20 años, edad desconocida\ninteger string\nHola, Ana", etiqueta=False)
ej_error('''<?php
function suma(int $a, int $b): int {
    return $a + $b;
}
echo suma("abc", 1);''', 'Uncaught TypeError: suma(): Argument #1 ($a) must be of type int, string given', etiqueta=False)
ej_error('''<?php
declare(strict_types=1);
function suma(int $a, int $b): int {
    return $a + $b;
}
echo suma("5", 3);''', 'Uncaught TypeError: suma(): Argument #1 ($a) must be of type int, string given', etiqueta=False)
ej_error('''<?php
function mitad(int $n): int {
    return $n / 2;
}
echo mitad(5);''', 'Deprecated: Implicit conversion from float 2.5 to int loses precision', etiqueta=False)
ej_error('''<?php
declare(strict_types=1);
function mitad(int $n): int {
    return $n / 2;
}
echo mitad(5);''', 'mitad(): Return value must be of type int, float returned', etiqueta=False)

leccion(18, "Tipos en funciones: strict_types, null y tipos unión", r'''
En la lección anterior las funciones aceptaban cualquier cosa: `suma("hola", [])` se intentaba ejecutar y fallaba más adelante, en un lugar difícil de rastrear. PHP permite declarar el tipo de cada parámetro y del valor que devuelve la función. Es como poner un cartel en la máquina de café: «solo acepta agua» o «devuelve una taza». Si alguien le da otra cosa, el error aparece al instante y dice exactamente qué pasó.

```
<?php
function suma(int $a, int $b): int {
    return $a + $b;
}
echo suma(2, 3), " ", suma("5", "3"), " ", suma(2.0, 3), "\n";
```

Salida:

```
5 8 5
```

Los tipos van antes del nombre del parámetro (`int $a`), y el tipo de lo que devuelve la función va después de los paréntesis con dos puntos (`: int`). Los tipos disponibles: `int`, `float`, `string`, `bool`, `array`, y también `mixed` (cualquier cosa) y `void` (la función no devuelve nada).

Mira el resultado: `suma("5", "3")` dio 8. Por defecto PHP intenta convertir lo que recibe al tipo pedido (esto se llama modo débil o coercitivo): el texto `"5"` se convirtió en el entero 5. Funciona, pero puede ocultar errores. Si lo que llega no se puede convertir, sí falla:

```
echo suma("abc", 1);
```

Resultado: `Fatal error: Uncaught TypeError: suma(): Argument #1 ($a) must be of type int, string given`.

Para que PHP sea estricto, se escribe al principio del archivo, como primera instrucción:

```
declare(strict_types=1);
```

Con esa línea, `suma("5", 3)` también da `TypeError`, porque `"5"` es un texto y no un entero. Lo recomendable en proyectos nuevos es activarlo siempre. (La única conversión permitida en modo estricto es de entero a decimal: un `int` se acepta donde se pide un `float`.) También el valor devuelto se comprueba: sin `strict_types`, `return $n / 2;` en una función `: int` solo avisa con `Deprecated: Implicit conversion from float 2.5 to int loses precision`; con `strict_types`, da `TypeError: mitad(): Return value must be of type int, float returned`.

Valores que pueden faltar. Un signo `?` delante del tipo significa «este tipo o `null`». Si quieres permitir más de un tipo, se separan con `|` (tipo unión):

```
function descripcion(?int $edad): string {
    return $edad === null ? "edad desconocida" : "$edad años";
}
echo descripcion(20), ", ", descripcion(null), "\n";
function id(int|string $valor): string {
    return gettype($valor);
}
echo id(5), " ", id("a"), "\n";
function saludar(string $n): void {
    echo "Hola, $n\n";
}
saludar("Ana");
```

Salida:

```
20 años, edad desconocida
integer string
Hola, Ana
```

`?int` acepta un entero o `null`. `int|string` acepta cualquiera de los dos. `void` se usa en funciones que solo hacen algo (como mostrar) y no devuelven nada: dentro no se puede escribir `return valor;`.

Ventajas de poner tipos: el error aparece donde está el problema (al llamar a la función) y no tres funciones más allá; el código se explica solo (se ve qué espera y qué devuelve la función); y los editores pueden avisarte de errores antes de ejecutar. En el resto del curso usaremos tipos casi siempre.

Errores comunes:
Poner `declare(strict_types=1);` que no sea la primera instrucción del archivo (después de `<?php`): da un error fatal. Solo puede ir antes que todo lo demás.
Pasar a una función estricta un valor leído con `fgets`: siempre es un texto. Hay que convertir antes con `(int)` o `(float)`.
Declarar `: int` y devolver un decimal (como el resultado de una división).
Olvidar que `?int` obliga a manejar el caso `null` dentro de la función.

Idea clave: los tipos de parámetros y de retorno (`int`, `string`, `?int`, `int|string`, `void`) hacen que los errores aparezcan al instante, y `declare(strict_types=1);` evita las conversiones silenciosas.
''', [
 P("Con el código en modo normal (sin strict_types), ¿qué se imprime?", r'''
function doble(int $n): int {
    return $n * 2;
}
echo doble("4");
''', "8", "44", "Error"),
 F("Declara los tipos: dos enteros que entran y un decimal que sale.", r'''
function dividir({{int}} $a, {{int}} $b): {{float}} {
    return $a / $b;
}
echo dividir(7, 2);
''', ["string", "void", "bool"], "3.5"),
 O("Ordena la función para que doble(4) devuelva 8. Recuerda dónde va declare(strict_types=1);", [
   r'declare(strict_types=1);', r'function doble(int $n): int {', r'    return $n * 2;', r'}'], "8",
   despues="echo doble(4);"),
 X("Este programa usa strict_types y falla con un error de tipo al leer el número. Arréglalo.", r'''
declare(strict_types=1);
function doble(int $n): int {
    return $n * 2;
}
$x = trim(fgets(STDIN));
echo doble($x);
''', r'''
declare(strict_types=1);
function doble(int $n): int {
    return $n * 2;
}
$x = (int) trim(fgets(STDIN));
echo doble($x);
''', [(["4"], "8"), (["10"], "20")], "Lo que se lee con fgets es un texto."),
 W("Reto: escribe una función descripcion(?int $edad): string que devuelva «N años» si hay edad, o «edad desconocida» si es null. Lee una línea: si está vacía, la edad es null; si no, es ese número. Muestra el resultado de la función.", [
   r'''
declare(strict_types=1);
function descripcion(?int $edad): string {
    if ($edad === null) {
        return "edad desconocida";
    }
    return "$edad años";
}
$linea = trim(fgets(STDIN));
$edad = $linea === "" ? null : (int) $linea;
echo descripcion($edad);
''', r'''
function descripcion(?int $edad): string {
    return $edad === null ? "edad desconocida" : $edad . " años";
}
$linea = trim(fgets(STDIN));
echo descripcion($linea === "" ? null : (int) $linea);
'''],
   [(["20"], "20 años"), ([""], "edad desconocida"), (["0"], "0 años")],
   "Convierte la línea a null si está vacía y a (int) si no."),
], "Tipos de parámetros y de retorno (`int`, `float`, `string`, `bool`, `array`, `mixed`, `void`), `?tipo` y tipos unión `a|b`, conversión silenciosa frente a `declare(strict_types=1);` y el error `TypeError`.",
   "Funciones, parámetros y `return` (lección 17), conversión de tipos con `(int)` (lección 4) y el ternario (lección 6).")

# ---------------------------------------------------------------- 19
ej(r'''
<?php
function saludar(string $nombre, string $saludo = "Hola"): string {
    return "$saludo, $nombre";
}
echo saludar("Ana"), "\n";
echo saludar("Luis", "Buenas"), "\n";
echo saludar(saludo: "Qué tal", nombre: "Eva"), "\n";
function precioFinal(float $base, float $iva = 0.18, float $descuento = 0): float {
    return $base * (1 + $iva) - $descuento;
}
echo precioFinal(100), " ", precioFinal(100, descuento: 8), "\n";
''', "Hola, Ana\nBuenas, Luis\nQué tal, Eva\n118 110", etiqueta=False)
ej(r'''
function sumar(int ...$numeros): int {
    $total = 0;
    foreach ($numeros as $n) {
        $total += $n;
    }
    return $total;
}
echo sumar(), " ", sumar(5), " ", sumar(1, 2, 3), " ";
$lista = [4, 5, 6];
echo sumar(...$lista), "\n";
function minMax(array $a): array {
    return [min($a), max($a)];
}
[$menor, $mayor] = minMax([7, 2, 9]);
echo "$menor $mayor\n";
['x' => $x, 'y' => $y] = ['x' => 1, 'y' => 2];
echo $x + $y;
''', "0 5 6 15\n2 9\n3")
ej_error('''<?php
function f($a = 1, $b) {
    return $a + $b;
}
echo f(1, 2);''', "Deprecated: Optional parameter $a declared before required parameter $b is implicitly treated as a required parameter", etiqueta=False)

leccion(19, "Valores por defecto, argumentos con nombre y variádicas", r'''
A veces un parámetro casi siempre vale lo mismo: el saludo es «Hola», el IVA es 18 %. En vez de obligar a escribirlo en cada llamada, la función puede traer un valor por defecto.

```
<?php
function saludar(string $nombre, string $saludo = "Hola"): string {
    return "$saludo, $nombre";
}
echo saludar("Ana"), "\n";
echo saludar("Luis", "Buenas"), "\n";
echo saludar(saludo: "Qué tal", nombre: "Eva"), "\n";
```

Salida:

```
Hola, Ana
Buenas, Luis
Qué tal, Eva
```

Con `$saludo = "Hola"` el parámetro se vuelve opcional: si no lo pasas, vale `"Hola"`. Los parámetros opcionales siempre van al final, después de los obligatorios.

La tercera llamada usa argumentos con nombre (desde PHP 8.0): `saludo: "Qué tal"` indica a qué parámetro va cada valor, así que el orden ya no importa. Es muy útil cuando una función tiene varios opcionales y solo quieres cambiar uno:

```
function precioFinal(float $base, float $iva = 0.18, float $descuento = 0): float {
    return $base * (1 + $iva) - $descuento;
}
echo precioFinal(100), " ", precioFinal(100, descuento: 8), "\n";
```

Salida:

```
118 110
```

En la segunda llamada, el IVA queda con su valor por defecto y solo se cambia el descuento. Sin los nombres habría que escribir `precioFinal(100, 0.18, 8)`, repitiendo un valor que no querías tocar y que además es fácil de confundir con el siguiente. Las llamadas con nombres se leen solas, así que úsalas cuando haya dudas de qué significa cada número.

Funciones variádicas. Si no sabes cuántos argumentos van a llegar, el último parámetro puede llevar tres puntos: recoge todos los que sobren en un arreglo.

```
function sumar(int ...$numeros): int {
    $total = 0;
    foreach ($numeros as $n) {
        $total += $n;
    }
    return $total;
}
echo sumar(), " ", sumar(5), " ", sumar(1, 2, 3), " ";
$lista = [4, 5, 6];
echo sumar(...$lista), "\n";
```

Salida:

```
0 5 6 15
```

Dentro de la función, `$numeros` es un arreglo normal (puede estar vacío). Y al llamar, los tres puntos delante de un arreglo (`...$lista`) hacen lo contrario: «desparraman» el arreglo en argumentos separados. Es el mismo operador de propagación que viste en la lección 16.

Devolver varios valores. Una función solo puede devolver una cosa, pero esa cosa puede ser un arreglo. Y se puede «desarmar» el resultado de golpe (desestructurar):

```
function minMax(array $a): array {
    return [min($a), max($a)];
}
[$menor, $mayor] = minMax([7, 2, 9]);
echo "$menor $mayor\n";
['x' => $x, 'y' => $y] = ['x' => 1, 'y' => 2];
echo $x + $y;
```

Salida:

```
2 9
3
```

`[$menor, $mayor] = ...` reparte los elementos del arreglo en variables, por posición. Con claves de texto se desarma por nombre, como en la última línea.

Errores comunes:
Poner un parámetro opcional antes de uno obligatorio: `function f($a = 1, $b)` da `Deprecated: Optional parameter $a declared before required parameter $b is implicitly treated as a required parameter`. El valor por defecto no sirve de nada ahí, así que acomoda los opcionales al final.
Escribir mal el nombre de un argumento con nombre (`saludos:` en vez de `saludo:`): da `Unknown named parameter`.
Mezclar argumentos con nombre y sin nombre en mal orden: los de posición van primero y los de nombre después.
Usar un valor por defecto que se calcula (`$x = date(...)`): solo se permiten valores fijos (números, textos, `null`, arreglos).

Idea clave: los valores por defecto hacen opcional un parámetro, los argumentos con nombre eligen cuál cambiar sin importar el orden, `...$args` recoge un número variable de argumentos y un arreglo permite devolver varios valores.
''', [
 P("¿Qué se imprime?", r'''
function precio(float $base, float $iva = 0.18): float {
    return $base * (1 + $iva);
}
echo precio(100, 0), " ", precio(50);
''', "100 59", "100 50", "118 59"),
 F("Haz que el saludo sea opcional y llámalo con el nombre del parámetro.", r'''
function saludar(string $nombre, string $saludo {{=}} "Hola"): string {
    return "$saludo, $nombre";
}
echo saludar(nombre: "Eva", {{saludo}}: "Buenas");
''', ["=>", "saludos", "->"], "Buenas, Eva"),
 O("Ordena la función precio para que precio(100) devuelva 118.", [
   r'function precio($base, $iva = 0.18) {', r'    $total = $base * (1 + $iva);', r'    return $total;', r'}'],
   "118", despues="echo precio(100);"),
 X("Esta función debería sumar todos los números que reciba, pero da un error con tres argumentos. Arréglala.", r'''
function sumar($numeros) {
    $total = 0;
    foreach ($numeros as $n) {
        $total += $n;
    }
    return $total;
}
echo sumar(1, 2, 3);
''', r'''
function sumar(...$numeros) {
    $total = 0;
    foreach ($numeros as $n) {
        $total += $n;
    }
    return $total;
}
echo sumar(1, 2, 3);
''', [([], "6")], "El parámetro debe recoger todos los argumentos que sobren."),
 W("Reto: escribe una función promedio(float ...$notas): float y úsala con las notas que se lean. La primera línea de la entrada es N y luego vienen N notas. Muestra el promedio redondeado a 1 decimal con round(…, 1).", [
   r'''
function promedio(float ...$notas): float {
    return array_sum($notas) / count($notas);
}
$n = (int) trim(fgets(STDIN));
$notas = [];
for ($i = 0; $i < $n; $i++) {
    $notas[] = (float) trim(fgets(STDIN));
}
echo round(promedio(...$notas), 1);
''', r'''
function promedio(float ...$notas): float {
    $suma = 0;
    foreach ($notas as $nota) {
        $suma += $nota;
    }
    return $suma / count($notas);
}
$n = (int) trim(fgets(STDIN));
$notas = [];
for ($i = 0; $i < $n; $i++) {
    $notas[] = (float) trim(fgets(STDIN));
}
echo round(promedio(...$notas), 1);
'''],
   [(["3", "14", "15", "18"], "15.7"), (["1", "10"], "10"), (["2", "7.5", "8"], "7.8")],
   "Desparrama el arreglo de notas con ... al llamar a la función."),
], "Valores por defecto, argumentos con nombre, funciones variádicas (`...$args`), el operador `...` al llamar, devolver varios valores con un arreglo y desestructurar con `[$a, $b] = ...`.",
   "Funciones y tipos (lecciones 17 y 18), el operador `...` con arreglos (lección 16) y `array_sum`, `min` y `max` (lección 15).")

# ---------------------------------------------------------------- 20
ej(r'''
<?php
$contador = 10;
function sumarUno() {
    $contador = 1;
    $contador++;
    return $contador;
}
echo sumarUno(), " ", $contador, "\n";
function llamadas() {
    static $veces = 0;
    $veces++;
    return $veces;
}
echo llamadas(), llamadas(), llamadas(), "\n";
function intercambiar(&$a, &$b) {
    $tmp = $a;
    $a = $b;
    $b = $tmp;
}
$x = 1;
$y = 2;
intercambiar($x, $y);
echo "$x $y\n";
function duplicar(array &$lista) {
    foreach ($lista as $i => $v) {
        $lista[$i] = $v * 2;
    }
}
$datos = [1, 2, 3];
duplicar($datos);
echo implode(",", $datos), "\n";
''', "2 10\n123\n2 1\n2,4,6", etiqueta=False)
ej(r'''
$a = [1, 2, 3];
foreach ($a as &$x) {
    $x *= 2;
}
unset($x);
echo implode(",", $a), "\n";
$b = [1, 2, 3];
foreach ($b as &$y) {
}
foreach ($b as $y) {
}
echo implode(",", $b), "\n";
$total = 100;
function mostrar() {
    global $total;
    return $total;
}
echo mostrar(), " ", $GLOBALS["total"];
''', "2,4,6\n1,2,2\n100 100")
ej_error('''<?php
$limite = 5;
function superaLimite($n) {
    return $n > $limite;
}
var_dump(superaLimite(9));''', "Warning: Undefined variable $limite", etiqueta=False)

leccion(20, "Alcance de las variables, static y referencias", r'''
Las variables de una función son privadas: existen solo mientras la función se ejecuta y nadie de afuera puede verlas. A eso se le llama alcance (scope). Imagina que cada función es una habitación con la puerta cerrada: lo que está adentro no se ve desde el pasillo, y viceversa.

```
<?php
$contador = 10;
function sumarUno() {
    $contador = 1;
    $contador++;
    return $contador;
}
echo sumarUno(), " ", $contador, "\n";
```

Salida:

```
2 10
```

La `$contador` de la función no es la misma que la de afuera: son dos variables distintas con el mismo nombre. La de afuera sigue valiendo 10. Esto es una ventaja: puedes usar nombres cortos adentro sin pisar nada. Pero también significa que una función no puede leer una variable de afuera si no se la pasas:

```
$limite = 5;
function superaLimite($n) {
    return $n > $limite;
}
```

Aquí `$limite` dentro de la función no existe, y da `Warning: Undefined variable $limite`. La solución limpia es pasarla como parámetro: `function superaLimite($n, $limite)`. PHP tiene `global $limite;` para saltarse la regla (y `$GLOBALS["limite"]`), pero se desaconseja: las funciones que leen variables ocultas son difíciles de probar y de entender. Pasa siempre lo que la función necesita como parámetro.

Variables static. Normalmente una variable local se destruye al terminar la función. Con `static` se conserva entre llamadas:

```
function llamadas() {
    static $veces = 0;
    $veces++;
    return $veces;
}
echo llamadas(), llamadas(), llamadas(), "\n";
```

Salida: `123`. La línea `static $veces = 0;` solo se ejecuta la primera vez; después `$veces` conserva el valor que tenía. Sirve para contadores y para guardar resultados ya calculados (caché) sin usar variables globales.

Paso de parámetros por valor y por referencia. Normalmente una función recibe una copia del valor: si la cambia, el original queda igual. Si antepones `&` al parámetro, la función recibe la variable misma (una referencia) y los cambios sí afectan al original:

```
function intercambiar(&$a, &$b) {
    $tmp = $a;
    $a = $b;
    $b = $tmp;
}
$x = 1;
$y = 2;
intercambiar($x, $y);
echo "$x $y\n";
function duplicar(array &$lista) {
    foreach ($lista as $i => $v) {
        $lista[$i] = $v * 2;
    }
}
$datos = [1, 2, 3];
duplicar($datos);
echo implode(",", $datos), "\n";
```

Salida:

```
2 1
2,4,6
```

Las referencias son útiles, pero hacen que una función tenga efectos «a escondidas», así que úsalas solo cuando el nombre de la función lo deje claro (`intercambiar`, `agregarElemento`). En general es más claro devolver el valor nuevo con `return` y que quien llama lo guarde: `$datos = duplicar($datos);`.

Una referencia también existe en el `foreach`, y tiene una trampa famosa:

```
$a = [1, 2, 3];
foreach ($a as &$x) {
    $x *= 2;
}
unset($x);
echo implode(",", $a), "\n";
```

Salida: `2,4,6`. Con `&$x` el elemento no es una copia (como vimos en la lección 12) sino el elemento mismo, así que sí se modifica el arreglo. Y `unset($x)` después es obligatorio: `$x` queda enlazada al último elemento, y si luego se reutiliza el nombre `$x` en otro `foreach`, ese último elemento se sobrescribe:

```
$b = [1, 2, 3];
foreach ($b as &$y) {
}
foreach ($b as $y) {
}
echo implode(",", $b);
```

Salida: `1,2,2`. El segundo ciclo, sin querer, copió valores sobre el último elemento. Por eso se recomienda evitar `&` en `foreach`: usa `$a[$i] = ...` como en la lección 12.

Errores comunes:
Leer afuera una variable creada adentro (o al revés): da `Warning: Undefined variable`.
Esperar que una función cambie un argumento sin haber declarado `&`.
Olvidar `unset($x)` después de un `foreach` por referencia.
Abusar de `global`: dificulta saber quién cambia qué.

Idea clave: cada función tiene sus propias variables (alcance local); lo que necesita lo recibe por parámetro; `static` conserva un valor entre llamadas y `&` pasa la variable original en vez de una copia.
''', [
 P("¿Qué se imprime?", r'''
function contar() {
    static $n = 0;
    $n++;
    return $n;
}
contar();
contar();
echo contar();
''', "3", "1", "0"),
 F("Haz que la función cambie la variable original, no una copia.", r'''
function agregarUno({{&}}$n) {
    $n++;
}
$x = 5;
agregarUno({{$x}});
echo $x;
''', ["*", "$n", "global"], "6"),
 O("Ordena la función para que el contador recuerde su valor entre llamadas. Después se llama tres veces y se muestra la última.", [
   r'function siguiente() {', r'    static $n = 0;', r'    $n++;', r'    return $n;', r'}'],
   "3", despues="siguiente();\nsiguiente();\necho siguiente();"),
 X("Esta función debería decir si un número supera el límite, pero da un aviso de variable no definida. Arréglala pasando el límite como parámetro.", r'''
$limite = 5;
function superaLimite($n) {
    return $n > $limite;
}
var_dump(superaLimite(9));
''', r'''
$limite = 5;
function superaLimite($n, $limite) {
    return $n > $limite;
}
var_dump(superaLimite(9, $limite));
''', [([], "bool(true)")], "Lo que la función necesita debe llegarle como argumento."),
 W("Reto: escribe una función intercambiar(&$a, &$b) que cambie los valores de dos variables. Lee dos números, intercámbialos y muestra: primero segundo (con un espacio).", [
   r'''
function intercambiar(&$a, &$b) {
    $tmp = $a;
    $a = $b;
    $b = $tmp;
}
$x = trim(fgets(STDIN));
$y = trim(fgets(STDIN));
intercambiar($x, $y);
echo "$x $y";
''', r'''
function intercambiar(&$a, &$b) {
    [$a, $b] = [$b, $a];
}
$x = trim(fgets(STDIN));
$y = trim(fgets(STDIN));
intercambiar($x, $y);
echo $x . " " . $y;
'''],
   [(["1", "2"], "2 1"), (["hola", "adios"], "adios hola"), (["7", "7"], "7 7")],
   "Los parámetros deben ir con & para modificar las variables de afuera."),
], "Alcance local de las variables, por qué no se ve afuera lo de adentro, pasar lo necesario por parámetro, `global` (y por qué evitarlo), `static`, paso por referencia con `&` y la trampa del `foreach` por referencia.",
   "Funciones, parámetros y `return` (lecciones 17 a 19), que el `foreach` trabaja con copias (lección 12) y los arreglos (lecciones 11 a 16).")

# ---------------------------------------------------------------- 21
ej(r'''
<?php
$doble = function (int $n): int {
    return $n * 2;
};
echo $doble(5), "\n";
$iva = 0.18;
$conIva = function (float $precio) use ($iva): float {
    return $precio * (1 + $iva);
};
echo $conIva(100), "\n";
$triple = fn($n) => $n * 3;
echo $triple(4), " ", (fn($a, $b) => $a + $b)(2, 3), "\n";
$descuento = 10;
$restar = fn($n) => $n - $descuento;
$descuento = 99;
echo $restar(50), "\n";
''', "10\n118\n12 5\n40", etiqueta=False)
ej(r'''
function aplicar(array $lista, callable $f): array {
    $resultado = [];
    foreach ($lista as $x) {
        $resultado[] = $f($x);
    }
    return $resultado;
}
echo implode(",", aplicar([1, 2, 3], fn($x) => $x * $x)), " ";
echo implode(",", aplicar(["a", "b"], "strtoupper")), " ";
$largo = strlen(...);
echo $largo("hola"), "\n";
function multiplicador(int $factor): callable {
    return fn($n) => $n * $factor;
}
$porCinco = multiplicador(5);
echo $porCinco(3), " ", multiplicador(2)(8), " ";
echo call_user_func("strtoupper", "x"), call_user_func_array("max", [3, 9, 4]);
''', "1,4,9 A,B 4\n15 16 X9")
ej_error('''<?php
$iva = 0.18;
$conIva = function ($p) {
    return $p * (1 + $iva);
};
echo $conIva(100);''', "Warning: Undefined variable $iva", etiqueta=False)

leccion(21, "Funciones anónimas, funciones flecha y callbacks", r'''
Hasta ahora, toda función tenía nombre. Pero a veces necesitas una función pequeña y pasajera, para usarla una sola vez o para entregársela a otra función. Para eso existen las funciones anónimas (también llamadas closures o cierres): funciones sin nombre que se guardan en una variable.

```
<?php
$doble = function (int $n): int {
    return $n * 2;
};
echo $doble(5), "\n";
```

Salida: `10`. Se escribe `function (...) { ... }` sin nombre, se guarda en una variable (con `;` al final, porque es una asignación) y se llama como cualquier función: `$doble(5)`. En Python equivale a `lambda`.

Una función anónima, igual que cualquier función, no ve las variables de afuera. Para que las use hay que declararlo con `use`:

```
$iva = 0.18;
$conIva = function (float $precio) use ($iva): float {
    return $precio * (1 + $iva);
};
echo $conIva(100), "\n";
```

Salida: `118`. Con `use ($iva)` la función se queda con una copia del valor que tenía `$iva` en el momento de crearla. Sin el `use` da `Warning: Undefined variable $iva`.

Cuando la función es de una sola expresión, hay una forma más corta, la función flecha (arrow function, PHP 7.4):

```
$triple = fn($n) => $n * 3;
echo $triple(4), " ", (fn($a, $b) => $a + $b)(2, 3), "\n";
```

Salida: `12 5`. `fn(parámetros) => expresión`: devuelve el resultado de la expresión, sin `return` ni llaves. Y a diferencia de las anónimas normales, la flecha captura automáticamente las variables de afuera (por valor, sin `use`):

```
$descuento = 10;
$restar = fn($n) => $n - $descuento;
$descuento = 99;
echo $restar(50), "\n";
```

Salida: `40`. Tomó el valor de `$descuento` (10) cuando se creó, y no le afectó el cambio posterior. Si necesitas varias instrucciones, usa la forma larga con `function` y `use`.

Para qué sirven: para pasar comportamiento a otra función, lo que se llama callback. Una función que recibe otra como parámetro se declara con el tipo `callable`:

```
function aplicar(array $lista, callable $f): array {
    $resultado = [];
    foreach ($lista as $x) {
        $resultado[] = $f($x);
    }
    return $resultado;
}
echo implode(",", aplicar([1, 2, 3], fn($x) => $x * $x)), " ";
echo implode(",", aplicar(["a", "b"], "strtoupper")), " ";
$largo = strlen(...);
echo $largo("hola"), "\n";
```

Salida:

```
1,4,9 A,B 4
```

`aplicar` no sabe qué hace con cada elemento: lo decide quien la llama. Un callable puede ser una función anónima, una flecha, o el nombre de una función existente escrito como texto (`"strtoupper"`). Con los tres puntos (`strlen(...)`, desde PHP 8.1) obtienes una función ya existente como valor, sin usar texto.

También puede ser al revés: una función puede devolver otra función.

```
function multiplicador(int $factor): callable {
    return fn($n) => $n * $factor;
}
$porCinco = multiplicador(5);
echo $porCinco(3), " ", multiplicador(2)(8), " ";
echo call_user_func("strtoupper", "x"), call_user_func_array("max", [3, 9, 4]);
```

Salida:

```
15 16 X9
```

`multiplicador(5)` devuelve una función que multiplica por 5, y se puede llamar directamente: `multiplicador(2)(8)`. `call_user_func` y `call_user_func_array` llaman a un callable pasándole argumentos sueltos o un arreglo.

Errores comunes:
Olvidar el `;` después de la llave de cierre cuando una función anónima se guarda en una variable.
Olvidar `use` en una función anónima normal que usa una variable de afuera (con `fn` no hace falta).
Usar `fn` con varias instrucciones: solo admite una expresión.
Esperar que una variable capturada se actualice si cambia después: la función guardó una copia.

Idea clave: una función anónima (`function () use ($x) {}`) o flecha (`fn($x) => ...`) es un valor que se guarda, se pasa y se devuelve; con `callable` una función puede recibir comportamiento.
''', [
 P("¿Qué se imprime?", r'''
$n = 10;
$suma = fn($x) => $x + $n;
$n = 100;
echo $suma(1);
''', "11", "101", "1"),
 F("Crea una función flecha que sume 5 y úsala.", r'''
$masCinco = {{fn}}($n) {{=>}} $n + 5;
echo {{$masCinco}}(10);
''', ["function", "->", "masCinco"], "15"),
 O("Ordena la función multiplicador para que multiplicador(3) devuelva una función que multiplica por 3 (con ella, el 4 da 12).", [
   r'function multiplicador(int $f): callable {', r'    $m = fn($n) => $n * $f;', r'    return $m;', r'}'],
   "12", despues="$porTres = multiplicador(3);\necho $porTres(4);"),
 X("Esta función anónima debería sumar el IVA, pero da un aviso de variable no definida. Arréglala.", r'''
$iva = 0.18;
$conIva = function ($p) {
    return $p * (1 + $iva);
};
echo $conIva(100);
''', [r'''
$iva = 0.18;
$conIva = function ($p) use ($iva) {
    return $p * (1 + $iva);
};
echo $conIva(100);
''', r'''
$iva = 0.18;
$conIva = fn($p) => $p * (1 + $iva);
echo $conIva(100);
'''], [([], "118")], "Una función anónima normal necesita decir qué variables de afuera va a usar."),
 W("Reto: escribe una función aplicarDosVeces(callable $f, int $x): int que aplique f dos veces (f(f(x))). Lee x y muestra el resultado de aplicarle la función «multiplicar por 3» dos veces.", [
   r'''
function aplicarDosVeces(callable $f, int $x): int {
    return $f($f($x));
}
$x = (int) trim(fgets(STDIN));
echo aplicarDosVeces(fn($n) => $n * 3, $x);
''', r'''
function aplicarDosVeces(callable $f, int $x): int {
    $primero = $f($x);
    return $f($primero);
}
$x = (int) trim(fgets(STDIN));
echo aplicarDosVeces(function ($n) {
    return $n * 3;
}, $x);
'''],
   [(["2"], "18"), (["0"], "0"), (["5"], "45")],
   "La función recibe otra función y la llama dos veces."),
], "Funciones anónimas, `use`, funciones flecha `fn`, `callable`, callbacks con nombre de función como texto y con `strlen(...)`, funciones que devuelven funciones, `call_user_func` y `call_user_func_array`.",
   "Funciones, tipos y argumentos (lecciones 17 a 19), alcance de las variables (lección 20) y arreglos (lecciones 11 a 16).")

# ---------------------------------------------------------------- 22
ej(r'''
<?php
$numeros = [1, 2, 3, 4, 5, 6];
$dobles = array_map(fn($n) => $n * 2, $numeros);
echo implode(",", $dobles), "\n";
$pares = array_filter($numeros, fn($n) => $n % 2 === 0);
echo implode(",", $pares), " | claves: ", implode(",", array_keys($pares)), "\n";
$pares = array_values($pares);
echo implode(",", $pares), "\n";
$suma = array_reduce($numeros, fn($acumulado, $n) => $acumulado + $n, 0);
echo $suma, "\n";
echo implode(" ", array_map("strtoupper", ["ana", "luis"])), "\n";
''', "2,4,6,8,10,12\n2,4,6 | claves: 1,3,5\n2,4,6\n21\nANA LUIS", etiqueta=False)
ej(r'''
$alumnos = [
    ["nombre" => "Luis", "nota" => 12],
    ["nombre" => "Ana", "nota" => 15],
    ["nombre" => "Eva", "nota" => 18],
];
usort($alumnos, fn($a, $b) => $b["nota"] <=> $a["nota"]);
echo implode(",", array_column($alumnos, "nombre")), "\n";
usort($alumnos, fn($a, $b) => strcmp($a["nombre"], $b["nombre"]));
echo implode(",", array_column($alumnos, "nombre")), "\n";
$aprobados = array_filter($alumnos, fn($a) => $a["nota"] >= 14);
echo count($aprobados), " ", array_sum(array_column($alumnos, "nota")) / count($alumnos), "\n";
$conteo = array_reduce(["a", "b", "a"], function ($acum, $x) {
    $acum[$x] = ($acum[$x] ?? 0) + 1;
    return $acum;
}, []);
echo json_encode($conteo), "\n";
$edades = ["Ana" => 20, "Luis" => 15];
echo implode(",", array_keys(array_filter($edades, fn($e) => $e >= 18))), " ";
echo implode(",", array_map(fn($e) => $e + 1, $edades)), " ";
echo implode(",", array_keys(array_map(fn($e) => $e + 1, $edades)));
''', "Eva,Ana,Luis\nAna,Eva,Luis\n2 15\n{\"a\":2,\"b\":1}\nAna 21,16 Ana,Luis")

leccion(22, "array_map, array_filter, array_reduce y usort", r'''
En la lección anterior viste que una función puede recibir otra función. PHP aprovecha eso en cuatro funciones de arreglos que reemplazan casi todos los ciclos `foreach` que escribiste hasta ahora, con un código más corto y que dice qué quieres lograr en vez de cómo hacerlo.

`array_map($función, $arreglo)` transforma cada elemento y devuelve un arreglo nuevo del mismo tamaño. `array_filter($arreglo, $función)` se queda con los elementos para los que la función devuelve verdadero. `array_reduce($arreglo, $función, $inicial)` reduce todo el arreglo a un solo valor.

```
<?php
$numeros = [1, 2, 3, 4, 5, 6];
$dobles = array_map(fn($n) => $n * 2, $numeros);
echo implode(",", $dobles), "\n";
$pares = array_filter($numeros, fn($n) => $n % 2 === 0);
echo implode(",", $pares), " | claves: ", implode(",", array_keys($pares)), "\n";
$pares = array_values($pares);
echo implode(",", $pares), "\n";
$suma = array_reduce($numeros, fn($acumulado, $n) => $acumulado + $n, 0);
echo $suma, "\n";
echo implode(" ", array_map("strtoupper", ["ana", "luis"])), "\n";
```

Salida:

```
2,4,6,8,10,12
2,4,6 | claves: 1,3,5
2,4,6
21
ANA LUIS
```

Paso a paso:
`array_map` aplica `fn($n) => $n * 2` a cada elemento: `[2, 4, 6, 8, 10, 12]`. Observa que el arreglo va **segundo** en `array_map` y **primero** en `array_filter` (un descuido histórico de PHP; hay que fijarse)
`array_filter` conserva los pares, y **mantiene sus claves originales** (1, 3 y 5). Si necesitas claves 0, 1, 2…, se aplica `array_values`
`array_reduce` recibe una función de dos parámetros: lo acumulado hasta ahora y el elemento actual. Devuelve el nuevo acumulado. El tercer argumento (0) es el valor inicial
En `array_map("strtoupper", ...)` la función puede ser el nombre de una existente

El patrón de `array_reduce` es el del acumulador de la lección 10: `$total = 0; foreach (...) { $total += ...; }`.

Ordenar con tu propia regla. `sort` solo sabe ordenar números y textos simples. Para ordenar registros por un campo se usa `usort($arreglo, $comparar)`. La función recibe dos elementos y devuelve un número negativo, cero o positivo, según el primero deba ir antes, igual o después del segundo. El operador `<=>` (lección 5) hace justo eso:

```
$alumnos = [
    ["nombre" => "Luis", "nota" => 12],
    ["nombre" => "Ana", "nota" => 15],
    ["nombre" => "Eva", "nota" => 18],
];
usort($alumnos, fn($a, $b) => $b["nota"] <=> $a["nota"]);
echo implode(",", array_column($alumnos, "nombre")), "\n";
usort($alumnos, fn($a, $b) => strcmp($a["nombre"], $b["nombre"]));
echo implode(",", array_column($alumnos, "nombre")), "\n";
```

Salida:

```
Eva,Ana,Luis
Ana,Eva,Luis
```

Para ordenar de mayor a menor se invierten los operandos (`$b <=> $a`). Para textos se usa `strcmp($a, $b)`, que da lo mismo que `<=>` para textos. Igual que `sort`, `usort` cambia el arreglo original y devuelve `true`. Existen también `uasort` (conserva las claves) y `uksort` (ordena por clave con tu regla).

Combinar varias de estas funciones permite expresar una idea completa en pocas líneas:

```
$aprobados = array_filter($alumnos, fn($a) => $a["nota"] >= 14);
echo count($aprobados), " ", array_sum(array_column($alumnos, "nota")) / count($alumnos);
```

Salida: `2 15`: dos aprobados y un promedio de 15.

Con `array_map` y `array_filter` sobre arreglos asociativos, el comportamiento con las claves es distinto: `array_filter` mantiene las claves, y `array_map` con un solo arreglo también las mantiene:

```
$edades = ["Ana" => 20, "Luis" => 15];
echo implode(",", array_keys(array_filter($edades, fn($e) => $e >= 18))), " ";
echo implode(",", array_map(fn($e) => $e + 1, $edades)), " ";
echo implode(",", array_keys(array_map(fn($e) => $e + 1, $edades)));
```

Salida: `Ana 21,16 Ana,Luis`.

¿`foreach` o estas funciones? Si solo transformas, filtras o resumes, las funciones son más claras. Si necesitas `break`, varios resultados a la vez o lógica complicada, un `foreach` es mejor. Ninguna es «la correcta»: busca la que se lea más fácil.

Errores comunes:
Cambiar el orden de los argumentos (en `array_map` va primero la función; en `array_filter`, el arreglo).
Olvidar que `array_filter` conserva las claves: un `for` con `$i` sobre el resultado puede fallar. Usa `array_values`.
Esperar que `usort` devuelva el arreglo ordenado: devuelve `true`, y cambia el original.
Que la función de `array_reduce` olvide devolver el acumulado: el siguiente paso recibe `null`.

Idea clave: `array_map` transforma, `array_filter` filtra, `array_reduce` resume y `usort` ordena con una regla propia; todas reciben una función como argumento.
''', [
 P("¿Qué se imprime?", r'''
$a = [1, 2, 3, 4];
$r = array_filter($a, fn($n) => $n > 2);
echo implode(",", $r), " ", implode(",", array_keys($r));
''', "3,4 2,3", "3,4 0,1", "1,2 0,1"),
 F("Calcula la suma de los cuadrados.", r'''
$n = [1, 2, 3];
$cuadrados = {{array_map}}(fn($x) => $x * $x, $n);
echo {{array_sum}}($cuadrados);
''', ["array_filter", "array_reduce", "implode"], "14"),
 O("Ordena el programa: filtra los mayores de 10, duplícalos y muestra el resultado.", [
   r'$a = [5, 12, 8, 20];', r'$grandes = array_filter($a, fn($n) => $n > 10);',
   r'$dobles = array_map(fn($n) => $n * 2, $grandes);', r'echo implode(",", $dobles);'], "24,40"),
 X("Este programa debería ordenar los números de mayor a menor con usort, pero salen de menor a mayor. Arréglalo.", r'''
$a = [3, 9, 1];
usort($a, fn($x, $y) => $x <=> $y);
echo implode(" ", $a);
''', r'''
$a = [3, 9, 1];
usort($a, fn($x, $y) => $y <=> $x);
echo implode(" ", $a);
''', [([], "9 3 1")], "Para invertir el orden se cambian los operandos."),
 W("Reto: lee N y luego N líneas con el formato nombre nota. Muestra los nombres de los alumnos con nota 14 o más, ordenados por nota de mayor a menor, separados por coma. Si nadie aprueba, muestra: nadie", [
   r'''
$n = (int) trim(fgets(STDIN));
$alumnos = [];
for ($i = 0; $i < $n; $i++) {
    [$nombre, $nota] = explode(" ", trim(fgets(STDIN)));
    $alumnos[] = ["nombre" => $nombre, "nota" => (int) $nota];
}
$aprobados = array_filter($alumnos, fn($a) => $a["nota"] >= 14);
usort($aprobados, fn($a, $b) => $b["nota"] <=> $a["nota"]);
echo $aprobados ? implode(",", array_column($aprobados, "nombre")) : "nadie";
'''],
   [(["3", "Luis 12", "Ana 15", "Eva 18"], "Eva,Ana"), (["2", "Sol 10", "Dani 9"], "nadie"),
    (["1", "Pedro 14"], "Pedro")],
   "Filtra con array_filter, ordena con usort y saca los nombres con array_column."),
], "`array_map`, `array_filter` (y que conserva las claves), `array_reduce`, `usort` con `<=>` y `strcmp`, `array_column` y cuándo conviene un `foreach` en lugar de estas funciones.",
   "Funciones anónimas y flecha (lección 21), listas de registros (lección 14) y `sort`, `array_values` y `array_sum` (lecciones 15 y 16).")

# ---------------------------------------------------------------- 23
ej(r'''
<?php
function factorial(int $n): int {
    if ($n <= 1) {
        return 1;
    }
    return $n * factorial($n - 1);
}
echo factorial(5), " ", factorial(0), "\n";
function sumaDigitos(int $n): int {
    if ($n < 10) {
        return $n;
    }
    return $n % 10 + sumaDigitos(intdiv($n, 10));
}
echo sumaDigitos(1234), "\n";
function invertir(string $t): string {
    if (strlen($t) <= 1) {
        return $t;
    }
    return invertir(substr($t, 1)) . $t[0];
}
echo invertir("PHP8"), " ", invertir("hola"), "\n";
function fibonacci(int $n): int {
    return $n < 2 ? $n : fibonacci($n - 1) + fibonacci($n - 2);
}
echo implode(" ", array_map("fibonacci", range(0, 10))), "\n";
''', "120 1\n10\n8PHP aloh\n0 1 1 2 3 5 8 13 21 34 55", etiqueta=False)
ej(r'''
function aplanar(array $a): array {
    $resultado = [];
    foreach ($a as $elemento) {
        if (is_array($elemento)) {
            $resultado = array_merge($resultado, aplanar($elemento));
        } else {
            $resultado[] = $elemento;
        }
    }
    return $resultado;
}
echo implode(",", aplanar([1, [2, [3, 4]], 5, [[6]]])), "\n";
function cuenta(int $n): void {
    if ($n === 0) {
        echo "¡Fin!\n";
        return;
    }
    echo $n, " ";
    cuenta($n - 1);
}
cuenta(3);
function potencia(int $base, int $exp): int {
    if ($exp === 0) {
        return 1;
    }
    return $base * potencia($base, $exp - 1);
}
echo potencia(2, 10);
''', "1,2,3,4,5,6\n3 2 1 ¡Fin!\n1024")

leccion(23, "Recursión", r'''
Una función recursiva es una función que se llama a sí misma. Suena raro, pero lo has visto en la vida diaria: las muñecas rusas. Para saber si una muñeca está vacía, abres la muñeca y miras la de adentro, que es otra muñeca más pequeña, y repites lo mismo. Llegas a una muñeca sólida que ya no se abre: ahí se acaba.

Todo problema recursivo tiene dos partes:
El caso base: la situación más pequeña, que se resuelve directamente y no necesita llamarse a sí misma (la muñeca sólida)
El caso recursivo: reduce el problema a uno más pequeño del mismo tipo y se llama a sí misma con él

Si falta el caso base, o el problema no se achica en cada llamada, la función se llamaría para siempre. El factorial es el ejemplo clásico: 5! es 5 × 4!, y 4! es 4 × 3!, y así hasta llegar a 1.

```
<?php
function factorial(int $n): int {
    if ($n <= 1) {
        return 1;
    }
    return $n * factorial($n - 1);
}
echo factorial(5), " ", factorial(0), "\n";
```

Salida:

```
120 1
```

Paso a paso con `factorial(3)`:
`factorial(3)` necesita `3 * factorial(2)`, así que queda esperando el resultado
`factorial(2)` necesita `2 * factorial(1)` y también espera
`factorial(1)` cae en el caso base y devuelve 1
`factorial(2)` ya puede calcular 2 × 1 = 2 y lo devuelve
`factorial(3)` calcula 3 × 2 = 6

Primero «bajan» las llamadas hasta el caso base y luego «suben» los resultados. Cada llamada pendiente se guarda en la pila de llamadas.

Más ejemplos con el mismo molde:

```
function sumaDigitos(int $n): int {
    if ($n < 10) {
        return $n;
    }
    return $n % 10 + sumaDigitos(intdiv($n, 10));
}
echo sumaDigitos(1234), "\n";
function invertir(string $t): string {
    if (strlen($t) <= 1) {
        return $t;
    }
    return invertir(substr($t, 1)) . $t[0];
}
echo invertir("PHP8"), " ", invertir("hola"), "\n";
```

Salida:

```
10
8PHP aloh
```

`sumaDigitos(1234)` es 4 + `sumaDigitos(123)`, y así hasta el caso base de un solo dígito. `invertir("hola")` es `invertir("ola")` más la primera letra al final (`substr($t, 1)` es el texto sin la primera letra, `$t[0]` es la primera). Y la serie de Fibonacci, donde cada número es la suma de los dos anteriores, se escribe casi igual que su definición:

```
function fibonacci(int $n): int {
    return $n < 2 ? $n : fibonacci($n - 1) + fibonacci($n - 2);
}
echo implode(" ", array_map("fibonacci", range(0, 10)));
```

Salida: `0 1 1 2 3 5 8 13 21 34 55`. Esta versión es clara pero lenta para números grandes, porque repite los mismos cálculos muchísimas veces (`fibonacci(30)` ya hace más de un millón de llamadas). Es un buen ejemplo de que recursivo no siempre significa eficiente.

La recursión brilla con datos que tienen forma de árbol o están anidados, donde un ciclo simple no alcanza porque no sabes cuántos niveles hay. Por ejemplo, aplanar un arreglo de arreglos de arreglos:

```
function aplanar(array $a): array {
    $resultado = [];
    foreach ($a as $elemento) {
        if (is_array($elemento)) {
            $resultado = array_merge($resultado, aplanar($elemento));
        } else {
            $resultado[] = $elemento;
        }
    }
    return $resultado;
}
echo implode(",", aplanar([1, [2, [3, 4]], 5, [[6]]]));
```

Salida: `1,2,3,4,5,6`. Cada vez que aparece un arreglo dentro de otro, la función se llama a sí misma para procesarlo. (Las carpetas dentro de carpetas, los comentarios con respuestas y los menús con submenús tienen esa misma forma.)

Cualquier función recursiva se puede escribir con un ciclo, y viceversa. Elige la recursiva cuando el problema se describe naturalmente así; elige el ciclo cuando es igual de simple, porque es más rápido y no consume la pila.

Errores comunes:
Olvidar el caso base: la función se llama sin fin hasta que PHP la detiene por falta de memoria o tiempo.
Caso base que nunca se alcanza: `factorial($n)` llamando a `factorial($n + 1)`.
Olvidar el `return` en la llamada recursiva: `$n * factorial($n - 1)` sin `return` no devuelve nada.
Usar recursión para repetir miles de veces algo simple, cuando un ciclo bastaba.

Idea clave: una función recursiva se llama a sí misma con un problema más pequeño y se detiene en el caso base; si falta cualquiera de las dos cosas, no funciona.
''', [
 P("¿Qué se imprime?", r'''
function f(int $n): int {
    if ($n === 0) {
        return 0;
    }
    return $n + f($n - 1);
}
echo f(4);
''', "10", "4", "24"),
 F("Escribe la potencia de forma recursiva: base elevada a exp.", r'''
function potencia(int $base, int $exp): int {
    if ($exp === {{0}}) {
        return 1;
    }
    return $base * potencia($base, {{$exp - 1}});
}
echo potencia(2, 5);
''', ["1", "$exp + 1", "$base"], "32"),
 O("Ordena la cuenta regresiva recursiva. Llámala con 3 para que muestre 3 2 1.", [
   r'function cuenta(int $n): void {', r'    if ($n === 0) { return; }', r'    echo $n, " ";',
   r'    cuenta($n - 1);', r'}'], "3 2 1", despues="cuenta(3);"),
 X("Esta función debería calcular la suma de 1 a n de forma recursiva, pero nunca termina. Arréglala.", r'''
function sumaHasta(int $n): int {
    return $n + sumaHasta($n - 1);
}
echo sumaHasta(4);
''', r'''
function sumaHasta(int $n): int {
    if ($n === 0) {
        return 0;
    }
    return $n + sumaHasta($n - 1);
}
echo sumaHasta(4);
''', [([], "10")], "¿Cuándo debe dejar de llamarse a sí misma?"),
 W("Reto: escribe una función recursiva esPalindromo(string $t): bool que diga si un texto se lee igual al derecho y al revés (sin usar strrev). Lee una palabra (en minúsculas y sin espacios) y muestra sí o no.", [
   r'''
function esPalindromo(string $t): bool {
    if (strlen($t) <= 1) {
        return true;
    }
    if ($t[0] !== $t[strlen($t) - 1]) {
        return false;
    }
    return esPalindromo(substr($t, 1, -1));
}
echo esPalindromo(trim(fgets(STDIN))) ? "sí" : "no";
''', r'''
function esPalindromo(string $t): bool {
    if (strlen($t) < 2) {
        return true;
    }
    return $t[0] === substr($t, -1) && esPalindromo(substr($t, 1, -1));
}
$palabra = trim(fgets(STDIN));
echo esPalindromo($palabra) ? "sí" : "no";
'''],
   [(["reconocer"], "sí"), (["hola"], "no"), (["a"], "sí"), (["abba"], "sí"), (["abca"], "no")],
   "Compara la primera y la última letra; si coinciden, pregunta lo mismo por lo que queda en el medio."),
], "Recursión: caso base y caso recursivo, la pila de llamadas, factorial, suma de dígitos, invertir un texto, Fibonacci (y por qué es lento), aplanar arreglos anidados y cuándo preferir un ciclo.",
   "Funciones con tipos y `return` (lecciones 17 y 18), `substr` y los índices de un texto (lección 3), condicionales (lección 6) y arreglos anidados (lección 14).")
