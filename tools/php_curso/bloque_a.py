"""Bloque A — Primeros pasos (lecciones 1 a 5)."""
from comun import *

# ---------------------------------------------------------------- 1
ej(r'''
<?php
// Mi primer programa
echo "Hola, mundo\n";
echo "Estoy aprendiendo PHP\n";
''', "Hola, mundo\nEstoy aprendiendo PHP", etiqueta=False)
ej(r'''
<?php
echo "Hola"; echo "Mundo";
echo "\n";
echo "Hola", " ", "Mundo";
''', "HolaMundo\nHola Mundo", etiqueta=False)
ej_error('''<?php
echo "Hola"
echo "Mundo";''', 'Parse error: syntax error, unexpected token "echo", expecting "," or ";" in /ruta/programa.php on line 3', etiqueta=False)

leccion(1, "Qué es PHP y cómo se ejecuta", r'''
PHP es un lenguaje de programación pensado para crear páginas y aplicaciones web. Piensa en un restaurante: tú (el navegador) haces un pedido, la cocina (el servidor con PHP) prepara el plato y te lo entrega ya listo (una página HTML). Tú nunca ves la receta, solo el plato. Eso es lo que hace especial a PHP: el código se ejecuta en el servidor, y a quien visita la página solo le llega el resultado.

Si vienes de Python vas a notar tres diferencias desde el principio: cada instrucción termina con `;`, las variables llevan `$` delante y las llaves `{ }` (no la sangría) marcan los bloques. Las ideas de fondo (variables, condicionales, ciclos, funciones) ya las conoces y las vamos a reutilizar.

Un programa PHP vive en un archivo con extensión `.php`, y el código va después de la etiqueta `<?php`:

```
<?php
// Mi primer programa
echo "Hola, mundo\n";
echo "Estoy aprendiendo PHP\n";
```

Salida:

```
Hola, mundo
Estoy aprendiendo PHP
```

Paso a paso:
`<?php` abre el código PHP. Al final de un archivo que solo tiene PHP no hace falta cerrarlo con `?>` (es lo recomendado).
`// Mi primer programa` es un comentario: PHP lo ignora. También valen `# comentario` y `/* varias líneas */`.
`echo` muestra un texto en pantalla.
`"Hola, mundo\n"` es el texto. `\n` es un salto de línea; sin él, todo saldría pegado en una sola línea.
`;` termina cada instrucción.

Cómo ejecutarlo en tu computadora: instalas PHP y, desde la consola, escribes `php hola.php`; el resultado aparece en la misma consola. Para ver una página en el navegador, PHP trae un servidor de pruebas: dentro de la carpeta de tus archivos escribes `php -S localhost:8000` y abres `http://localhost:8000/hola.php`. Esa segunda forma la usaremos cuando lleguemos a los formularios. En los ejercicios de esta app la etiqueta `<?php` ya viene puesta: tú escribes solo lo que va debajo.

Ojo con los saltos de línea. `echo` no agrega ninguno por su cuenta:

```
<?php
echo "Hola"; echo "Mundo";
echo "\n";
echo "Hola", " ", "Mundo";
```

Salida:

```
HolaMundo
Hola Mundo
```

Las dos primeras instrucciones salen pegadas porque nadie pidió el salto. Y con una sola instrucción `echo` puedes mostrar varias cosas separándolas con comas.

Errores comunes:
Olvidar el `;` al final de una instrucción. Este programa:

```
<?php
echo "Hola"
echo "Mundo";
```

da este mensaje:

```
Parse error: syntax error, unexpected token "echo", expecting "," or ";" in /ruta/programa.php on line 3
```

Fíjate en que señala la línea 3, no la 2: PHP se da cuenta de que falta el `;` recién cuando choca con el siguiente `echo`. Cuando un error apunta a una línea, revisa también la anterior.
Un `Parse error` significa que PHP ni siquiera pudo leer el programa (está mal escrito), así que no se ejecuta nada.

Idea clave: PHP se ejecuta en el servidor, cada instrucción termina con `;` y `echo` muestra texto (sin saltos de línea automáticos).
''', [
 C("¿Dónde se ejecuta el código PHP de una página web?",
   "En el servidor: al navegador solo le llega el resultado",
   "En el navegador de quien visita la página",
   "En el teléfono o la computadora de quien la visita, igual que el HTML"),
 P("¿Qué se imprime?", r'''
echo "Hola";
echo "Mundo";
''', "HolaMundo", "Hola Mundo", "Hola, Mundo"),
 F("Escribe un comentario y luego muestra el saludo.", r'''
{{//}} Mi saludo
{{echo}} "Hola, PHP"{{;}}
''', ["--", "println", ":"], "Hola, PHP"),
 O("Ordena la cuenta regresiva.", [
   r'echo "3\n";', r'echo "2\n";', r'echo "1\n";', r'echo "¡Despegue!\n";'],
   "3\n2\n1\n¡Despegue!"),
 W("Escribe un programa que muestre estas dos líneas: Hola, mundo y Soy PHP.", [
   r'echo "Hola, mundo\nSoy PHP\n";',
   r'''echo "Hola, mundo\n";
echo "Soy PHP\n";''',
   r'''echo "Hola, mundo\n";
echo "Soy PHP";''',
   r'echo "Hola, mundo\n", "Soy PHP\n";',
   r'echo "Hola, mundo\nSoy PHP";'],
   [([], "Hola, mundo\nSoy PHP")],
   r'Usa \n entre las dos frases, dentro de comillas dobles.'),
], "Qué es PHP y dónde se ejecuta, la etiqueta `<?php`, `echo`, el `;`, los comentarios y los saltos de línea `\\n`; cómo se ejecuta un archivo (`php archivo.php` y `php -S`).",
   "Nada nuevo que retomar: es la primera lección. Se apoya en lo aprendido de Python (imprimir, comentarios).")

# ---------------------------------------------------------------- 2
ej(r'''
<?php
$nombre = "Ana";
$edad = 20;
$precio = 9.99;
$activo = true;
$apodo = null;
var_dump($nombre, $edad, $precio, $activo, $apodo);
''', 'string(3) "Ana"\nint(20)\nfloat(9.99)\nbool(true)\nNULL', etiqueta=False)
ej(r'''
echo "[", true, "][", false, "][", null, "]\n";
echo 0.1 + 0.2, "\n";
var_dump(0.1 + 0.2);
echo gettype(9.99), " ", gettype(20), "\n";
const IVA = 0.18;
echo IVA * 100;
''', "[1][][]\n0.3\nfloat(0.30000000000000004)\ndouble integer\n18")
ej_error('''<?php
$nombre = "Ana";
echo nombre;''', 'Fatal error: Uncaught Error: Undefined constant "nombre"', etiqueta=False)
ej_error('''<?php
echo $x;''', 'Warning: Undefined variable $x in /ruta/programa.php on line 2', etiqueta=False)
ej_error('''<?php
nombre = "Ana";''', 'Parse error: syntax error, unexpected token "="', etiqueta=False)

leccion(2, "Variables y tipos", r'''
Una variable es una cajita con nombre donde guardas un dato para usarlo después. En PHP el nombre de una variable siempre empieza con `$`:

```
<?php
$nombre = "Ana";
$edad = 20;
$precio = 9.99;
$activo = true;
$apodo = null;
var_dump($nombre, $edad, $precio, $activo, $apodo);
```

Salida:

```
string(3) "Ana"
int(20)
float(9.99)
bool(true)
NULL
```

El signo `=` no significa «es igual» como en matemáticas: significa «guarda lo de la derecha en la caja de la izquierda».

Cada dato tiene un tipo. Estos son los cinco con los que empezamos:
`string`: texto, siempre entre comillas.
`int`: números enteros (`20`, `-3`).
`float`: números con decimales, escritos con punto y no con coma (`9.99`).
`bool`: solo dos valores, `true` y `false`.
`null`: «no hay valor», la caja está vacía.

`var_dump` muestra el tipo y el valor de lo que le pases; es tu mejor herramienta para ver qué hay dentro de una variable. En `string(3) "Ana"`, el 3 es la cantidad de caracteres. Si solo quieres el nombre del tipo usa `gettype($x)`, que responde `string`, `integer`, `double` (así llama PHP a los float, por razones históricas), `boolean` o `NULL`.

PHP no te obliga a declarar el tipo, y una variable puede cambiar de tipo cuando le guardas otra cosa: `$a = 5;` y luego `$a = "cinco";` es válido. Es cómodo, pero obliga a estar atento a qué hay dentro.

Reglas para el nombre: empieza con `$` y luego una letra o `_`; después puede llevar letras, números y `_`; y distingue mayúsculas, así que `$edad` y `$Edad` son variables distintas. En este curso usaremos la forma `$precioFinal` (minúscula inicial y mayúscula en cada palabra siguiente) y nombres en español.

Mostrar con `echo` no es lo mismo que con `var_dump`:

```
echo "[", true, "][", false, "][", null, "]\n";
echo 0.1 + 0.2, "\n";
var_dump(0.1 + 0.2);
```

Salida:

```
[1][][]
0.3
float(0.30000000000000004)
```

`echo` muestra `true` como `1`, y `false` y `null` como nada. Y `var_dump` revela algo que `echo` esconde: la computadora guarda los decimales en binario y `0.1 + 0.2` no es exactamente `0.3` (en Python pasa igual). `echo` lo redondea al mostrarlo; `var_dump` muestra el valor real.

Constantes: un valor que no cambia nunca se guarda con `const` y se escribe sin `$`, por costumbre en mayúsculas:

```
const IVA = 0.18;
echo IVA * 100;
```

Salida:

```
18
```

Errores comunes:
Olvidar el `$` al usar una variable: `echo nombre;` da `Fatal error: Uncaught Error: Undefined constant "nombre"`, porque sin `$` PHP cree que buscas una constante.
Usar una variable que nunca se creó: `echo $x;` da `Warning: Undefined variable $x`. Un Warning no detiene el programa, pero casi siempre es un error de escritura en el nombre (`$nmbre`).
Olvidar el `$` al guardar: `nombre = "Ana";` da `Parse error: syntax error, unexpected token "="`.

Idea clave: las variables llevan `$`, guardan datos de distintos tipos y `var_dump` te muestra el tipo y el valor reales.
''', [
 P("¿Qué muestra este programa?", r'''
$a = 5;
$a = "cinco";
var_dump($a);
''', 'string(5) "cinco"', 'int(5)', 'string(4) "cinco"'),
 F("Guarda la edad en una variable y muestra su tipo y valor.", r'''
{{$edad}} = 20;
{{var_dump}}($edad);
''', ["edad", "echo", "type"], "int(20)"),
 O("Ordena el cálculo: cada línea usa la anterior.", [
   r'$a = 5;', r'$b = $a + 1;', r'$c = $b * 2;', r'echo $c;'], "12"),
 X("Este programa debería guardar el nombre y mostrarlo, pero da un error. Arréglalo.", r'''
nombre = "Ana";
echo $nombre;
''', r'''
$nombre = "Ana";
echo $nombre;
''', [([], "Ana")], "A toda variable le falta algo al principio del nombre."),
 W("Reto: guarda $producto con el texto Lápiz, $precio con 1.5 y $cantidad con 4. Muestra el producto en una línea y, con var_dump, el precio y la cantidad.", [
   r'''
$producto = "Lápiz";
$precio = 1.5;
$cantidad = 4;
echo $producto, "\n";
var_dump($precio);
var_dump($cantidad);
''', r'''
$producto = "Lápiz";
$precio = 1.5;
$cantidad = 4;
echo $producto . "\n";
var_dump($precio, $cantidad);
''', r'''
$producto = "Lápiz";
$precio = 1.5;
$cantidad = 4;
echo "$producto\n";
var_dump($precio, $cantidad);
'''],
   [([], "Lápiz\nfloat(1.5)\nint(4)")],
   "var_dump acepta varios valores separados por comas."),
], "Variables con `$`, los tipos `string`, `int`, `float`, `bool` y `null`, `var_dump` y `gettype`, nombres válidos (camelCase), constantes con `const` y los errores `Undefined variable` y `Undefined constant`.",
   "`echo`, el `;` y los saltos de línea (lección 1). Variables y tipos de Python, que aquí se comparan.")

# ---------------------------------------------------------------- 3
ej(r'''
<?php
$nombre = "Ana";
echo "Hola $nombre\n";
echo 'Hola $nombre\n';
echo "\n";
''', "Hola Ana\nHola $nombre\\n", etiqueta=False)
ej(r'''
$fruta = "mango";
echo "Dos {$fruta}s\n";
$texto = "PHP";
$texto .= " es";
$texto .= " genial";
echo $texto, "\n";
echo strlen("año"), " ", mb_strlen("año"), "\n";
echo strtoupper("sol"), " ", mb_strtoupper("café"), " ", ucfirst("ana"), " ", str_repeat("ab", 3);
''', "Dos mangos\nPHP es genial\n4 3\nSOL CAFÉ Ana ababab")
ej(r'''
<?php
$n = "Ana";
echo <<<TXT
Hola $n
  Bienvenida
TXT;
''', "Hola Ana\n  Bienvenida", etiqueta=False)
ej_error('''<?php
$nombre = "Eva";
echo "Hola " + $nombre;''', 'Fatal error: Uncaught TypeError: Unsupported operand types: string + string', etiqueta=False)

leccion(3, "Texto: comillas, interpolación y concatenación", r'''
Los textos (strings) son lo que más vas a manejar en la web: nombres, mensajes, correos. En PHP se escriben con comillas dobles o simples, y la diferencia importa:

```
<?php
$nombre = "Ana";
echo "Hola $nombre\n";
echo 'Hola $nombre\n';
echo "\n";
```

Salida:

```
Hola Ana
Hola $nombre\n
```

Con comillas dobles PHP hace dos cosas: reemplaza las variables que encuentra dentro (`$nombre` se vuelve `Ana`, esto se llama interpolación) e interpreta los caracteres especiales como `\n`. Con comillas simples el texto sale tal cual está escrito, sin cambiar nada. Regla práctica: usa comillas dobles cuando necesites variables o saltos de línea, y simples cuando el texto sea fijo.

Caracteres especiales dentro de comillas dobles:
`\n` salto de línea
`\t` tabulador
`\"` una comilla doble dentro del texto
`\\` una barra invertida
`\$` un signo de dólar que no es una variable
Dentro de comillas simples solo se interpretan `\'` y `\\`.

Cuando la variable queda pegada a más letras, PHP no sabe dónde termina su nombre. Se resuelve con llaves:

```
$fruta = "mango";
echo "Dos {$fruta}s\n";
```

Salida:

```
Dos mangos
```

Sin las llaves, PHP buscaría una variable llamada `$frutas`, que no existe, y daría `Warning: Undefined variable`.

Para unir textos se usa el punto `.` (no el `+`, que es solo para sumar números). Y `.=` agrega al final de lo que ya hay:

```
$texto = "PHP";
$texto .= " es";
$texto .= " genial";
echo $texto, "\n";
```

Salida:

```
PHP es genial
```

Funciones de texto básicas:
`strlen($t)` cuenta los caracteres… en realidad los bytes. Con tildes cuenta de más: `strlen("año")` da 4, porque la ñ ocupa 2 bytes.
`mb_strlen($t)` cuenta los caracteres de verdad: `mb_strlen("año")` da 3.
`strtoupper($t)` y `strtolower($t)` cambian a mayúsculas o minúsculas, pero solo letras sin tilde; para textos en español usa `mb_strtoupper("café")`, que da `CAFÉ`.
`ucfirst($t)` pone en mayúscula la primera letra: `ucfirst("ana")` da `Ana`.
`str_repeat($t, 3)` repite el texto: `str_repeat("ab", 3)` da `ababab`.

Para textos largos de varias líneas existe el heredoc: empieza con `<<<NOMBRE`, termina con `NOMBRE;` en una línea aparte, y funciona como unas comillas dobles que permiten varias líneas:

```
<?php
$n = "Ana";
echo <<<TXT
Hola $n
  Bienvenida
TXT;
```

Salida:

```
Hola Ana
  Bienvenida
```

Errores comunes:
Usar `+` para unir textos. `echo "Hola " + $nombre;` da `Fatal error: Uncaught TypeError: Unsupported operand types: string + string`. En PHP se une con `.`.
Esperar que `'Hola $nombre'` (comillas simples) muestre el nombre: mostrará `$nombre` literal.
Olvidar las comillas de cierre: el programa «se come» el resto del archivo y da un `Parse error` lejos del verdadero problema.

Idea clave: comillas dobles interpretan variables y `\n`, las simples no; para unir textos se usa `.`.
''', [
 P("¿Qué se imprime?", r'''
$n = "Ana";
echo 'Hola $n';
''', 'Hola $n', "Hola Ana", "Hola"),
 F("Une el saludo, un espacio y el nombre para mostrar Hola Eva.", r'''
$saludo = "Hola";
$nombre = "Eva";
echo {{$saludo}} {{.}} " " . {{$nombre}};
''', ["+", "&", "saludo"], "Hola Eva"),
 O("Arma la frase paso a paso y muéstrala.", [
   r'$texto = "PHP";', r'$texto .= " es";', r'$texto .= " genial";', r'echo $texto;'],
   "PHP es genial"),
 X("Este programa debería mostrar Hola Eva, pero da un error. Arréglalo.", r'''
$nombre = "Eva";
echo "Hola " + $nombre;
''', r'''
$nombre = "Eva";
echo "Hola " . $nombre;
''', [([], "Hola Eva")], "En PHP los textos no se unen con +."),
 W("Reto: con $palabra = \"programar\", muestra la palabra en mayúsculas y cuántas letras tiene, así: PROGRAMAR tiene 9 letras", [
   r'''
$palabra = "programar";
echo strtoupper($palabra) . " tiene " . strlen($palabra) . " letras";
''', r'''
$palabra = "programar";
echo strtoupper($palabra), " tiene ", strlen($palabra), " letras";
''', r'''
$palabra = "programar";
$mayusculas = strtoupper($palabra);
$cantidad = strlen($palabra);
echo "$mayusculas tiene $cantidad letras";
'''],
   [([], "PROGRAMAR tiene 9 letras")],
   "Usa strtoupper() y strlen() y une las partes con punto o con comas."),
], "Comillas dobles y simples, interpolación (`$x` y `{$x}`), caracteres especiales, concatenación con `.` y `.=`, `strlen`, `mb_strlen`, `strtoupper`, `mb_strtoupper`, `ucfirst`, `str_repeat` y heredoc.",
   "Variables y tipos (lección 2) y `echo` con saltos de línea (lección 1).")

# ---------------------------------------------------------------- 4
ej(r'''
<?php
echo "¿Cómo te llamas? ";
$nombre = trim(fgets(STDIN));
echo "Hola, $nombre\n";
''', "¿Cómo te llamas? Hola, Ana", entradas=["Ana"], etiqueta=False)
ej(r'''
var_dump((int) "12abc", (int) "abc", (float) "3.5", (int) 7.9, (bool) "0", (bool) "0.0", (bool) "a");
var_dump(is_numeric("12"), is_numeric("3.5"), is_numeric("abc"), is_numeric(""));
''', "int(12)\nint(0)\nfloat(3.5)\nint(7)\nbool(false)\nbool(true)\nbool(true)\nbool(true)\nbool(true)\nbool(false)\nbool(false)")
ej(r'''
$linea = fgets(STDIN);
var_dump($linea);
var_dump(fgets(STDIN));
''', 'string(7) "  Ana \n"\nbool(false)', entradas=["  Ana "])
ej(r'''
$a = (int) trim(fgets(STDIN));
$b = (int) trim(fgets(STDIN));
echo "La suma es " . ($a + $b) . "\n";
''', "La suma es 9", entradas=["4", "5"])

leccion(4, "Pedir datos y convertir tipos", r'''
Un programa se vuelve útil cuando reacciona a lo que escribe la persona. En la consola, PHP lee una línea con `fgets(STDIN)` (STDIN es «la entrada estándar», el teclado):

```
<?php
echo "¿Cómo te llamas? ";
$nombre = trim(fgets(STDIN));
echo "Hola, $nombre\n";
```

Si ejecutas esto y escribes `Ana`, en tu consola verás:

```
¿Cómo te llamas? Ana
Hola, Ana
```

En los ejercicios de esta app lo que «escribe» la persona lo pone cada ejemplo de prueba, y en el resultado solo aparece lo que imprime tu programa: `¿Cómo te llamas? Hola, Ana`.

Hay dos detalles de `fgets` que debes conocer:
Devuelve la línea completa incluyendo el salto de línea del final: si se escribió `Ana`, recibes `"Ana\n"`. Por eso se usa `trim()`, que quita los espacios y saltos de las puntas (el equivalente de `strip()` en Python). Sin `trim`, el nombre arrastraría un salto de línea invisible.
Cuando ya no hay más líneas devuelve `false`, no un texto vacío.

```
$linea = fgets(STDIN);
var_dump($linea);
var_dump(fgets(STDIN));
```

Si la persona escribe `  Ana ` (con espacios), la salida es:

```
string(7) "  Ana \n"
bool(false)
```

El primer `var_dump` muestra los 7 caracteres: 2 espacios, `Ana`, 1 espacio y el `\n`. El segundo da `false` porque no hay una segunda línea.

Todo lo que lees llega como texto, aunque la persona haya escrito `20`. Para trabajar con números hay que convertir, con un «cast» (poner el tipo entre paréntesis delante):

```
$a = (int) trim(fgets(STDIN));
$b = (int) trim(fgets(STDIN));
echo "La suma es " . ($a + $b) . "\n";
```

Si se escriben `4` y `5`, la salida es:

```
La suma es 9
```

Las conversiones disponibles: `(int)` para enteros, `(float)` para decimales, `(string)` para texto y `(bool)` para verdadero o falso. También existen `intval()` y `floatval()`. Mira cómo se comportan:

```
var_dump((int) "12abc", (int) "abc", (float) "3.5", (int) 7.9, (bool) "0", (bool) "0.0", (bool) "a");
```

Salida:

```
int(12)
int(0)
float(3.5)
int(7)
bool(false)
bool(true)
bool(true)
```

Tres cosas para recordar. Un texto que empieza con números se convierte hasta donde puede (`"12abc"` es 12); uno que no empieza con número se convierte en `0` sin avisar. Convertir un decimal a `int` corta la parte decimal, no redondea (`7.9` pasa a 7). Y el texto `"0"` cuenta como `false`, pero `"0.0"` como `true`.

Como `(int) "abc"` da 0 sin avisar, conviene comprobar antes con `is_numeric()`, que dice si un texto representa un número: `is_numeric("12")` y `is_numeric("3.5")` dan `true`; `is_numeric("abc")` y `is_numeric("")` dan `false`.

Errores comunes:
Olvidar `trim()`: `"Hola, " . $n . "!"` saldría con el salto de línea en medio.
Olvidar el cast: `$edad` sería un texto. Para sumar en PHP funciona igual (convierte solo), pero comparar y mostrar tipos con `var_dump` te mostraría `string`. Es mejor convertir siempre al leer.
Confiar en que `(int)` avisa de un error: no avisa, devuelve 0.

Idea clave: `fgets(STDIN)` lee una línea con su salto final, `trim()` lo quita y `(int)` o `(float)` convierten el texto al tipo que necesitas.
''', [
 P("Si la persona escribe «  Ana » (con dos espacios antes y uno después), ¿qué se imprime?", r'''
$n = trim(fgets(STDIN));
echo strlen($n);
''', "3", "6", "7", entradas=["  Ana "]),
 F("Lee la edad, conviértela a entero y muéstrala en una frase.", r'''
$edad = {{(int)}} {{trim}}({{fgets}}(STDIN));
echo "Tienes " . $edad . " años";
''', ["readline", "input", "(string)"], "Tienes 20 años", entradas=["20"]),
 O("Ordena el programa que lee dos números y muestra su resta.", [
   r'$a = (int) trim(fgets(STDIN));', r'$b = (int) trim(fgets(STDIN));',
   r'$resta = $a - $b;', r'echo $resta;'], "7", entradas=["10", "3"]),
 X("Este programa debería mostrar Hola, Ana! en una sola línea, pero el signo de cierre sale en otra. Arréglalo.", r'''
$n = fgets(STDIN);
echo "Hola, " . $n . "!";
''', r'''
$n = trim(fgets(STDIN));
echo "Hola, " . $n . "!";
''', [(["Ana"], "Hola, Ana!"), (["Luis"], "Hola, Luis!")],
   "fgets() devuelve la línea con su salto final."),
 W("Reto: lee dos notas (pueden tener decimales) y muestra su promedio.", [
   r'''
$a = (float) trim(fgets(STDIN));
$b = (float) trim(fgets(STDIN));
echo ($a + $b) / 2;
''', r'''
$a = (float) trim(fgets(STDIN));
$b = (float) trim(fgets(STDIN));
$promedio = ($a + $b) / 2;
echo $promedio;
'''],
   [(["8", "9"], "8.5"), (["10", "10"], "10"), (["3", "4"], "3.5")],
   "Convierte cada línea con (float) y suma las dos antes de dividir."),
], "`fgets(STDIN)` y `trim()`, que lo leído llega como texto, casts `(int)`, `(float)`, `(string)`, `(bool)`, `is_numeric()` y los casos raros de la conversión.",
   "Variables y tipos (lección 2), concatenación con `.` (lección 3) y mostrar con `echo` (lección 1).")

# ---------------------------------------------------------------- 5
ej(r'''
var_dump(7 / 2, 6 / 3, 7 % 2, -7 % 3, intdiv(7, 2), 2 ** 3, 2 ** -1);
var_dump("5" == 5, "5" === 5, 0 == "a", 5 <=> 3, 0.1 + 0.2 == 0.3, round(0.1 + 0.2, 2) == 0.3);
''', "float(3.5)\nint(2)\nint(1)\nint(-1)\nint(3)\nint(8)\nfloat(0.5)\nbool(true)\nbool(false)\nbool(false)\nint(1)\nbool(false)\nbool(true)")
ej(r'''
$apodo = null;
echo $apodo ?? "sin apodo", "\n";
echo $noExiste ?? "no existe", "\n";
$n = 5;
$n += 3;
$n *= 2;
$n++;
echo $n, "\n";
echo 14 + 17 / 2, " ", (14 + 17) / 2;
''', "sin apodo\nno existe\n17\n22.5 15.5")
ej_error('''<?php
echo 1 / 0;''', "Fatal error: Uncaught DivisionByZeroError: Division by zero", etiqueta=False)
ej_error('''<?php
echo 1 % 0;''', "Fatal error: Uncaught DivisionByZeroError: Modulo by zero", etiqueta=False)

leccion(5, "Operadores", r'''
Los operadores son los símbolos que combinan valores para producir otro valor. Ya usaste `=`, `.` y los básicos; ahora los conocemos todos, con sus detalles.

Aritméticos:

```
var_dump(7 / 2, 6 / 3, 7 % 2, intdiv(7, 2), 2 ** 3);
```

Salida:

```
float(3.5)
int(2)
int(1)
int(3)
int(8)
```

`+ - *` son los de siempre. `/` divide y da `float` si el resultado no es exacto (3.5), o `int` si lo es (6 / 3 da 2). `%` da el resto de la división entera (7 % 2 es 1; con negativos el signo sigue al primer número: `-7 % 3` da -1). `intdiv(a, b)` da el cociente entero (3). `**` es la potencia (2 ** 3 es 8; con exponente negativo da un decimal).

Atajos para cambiar una variable: `$n += 3` es `$n = $n + 3`; igual con `-=`, `*=`, `/=`, `%=` y `.=`. Y `$n++` o `$n--` suman o restan 1.

```
$n = 5;
$n += 3;
$n *= 2;
$n++;
echo $n;
```

Paso a paso: 5, luego 8, luego 16, luego 17. Salida: `17`.

Comparación (el resultado es `true` o `false`; usa `var_dump` para verlo, porque `echo false` no muestra nada):

```
var_dump("5" == 5, "5" === 5, 5 <=> 3);
```

Salida:

```
bool(true)
bool(false)
int(1)
```

`==` compara solo el valor y convierte los tipos si hace falta, así que `"5" == 5` es `true`. `===` compara valor y tipo: `"5" === 5` es `false`. Su contrario es `!==`. Usa `===` por defecto: te ahorra sorpresas. El operador `<=>` (la «nave espacial») da -1, 0 o 1 según el primer valor sea menor, igual o mayor que el segundo. Los demás: `< > <= >=` y `!=`.

Una trampa de PHP 8: `0 == "a"` ahora es `false`. En PHP 7 y antes era `true`, así que si lees tutoriales viejos desconfía de lo que dicen de `==`.

Otra trampa, compartida con Python y casi todos los lenguajes: los decimales no son exactos.

```
var_dump(0.1 + 0.2 == 0.3, round(0.1 + 0.2, 2) == 0.3);
```

Salida:

```
bool(false)
bool(true)
```

Para comparar decimales, redondea con `round($x, 2)` antes.

Lógicos: `&&` («y»), `||` («o») y `!` («no»). `$a && $b` es verdadero solo si ambos lo son; `$a || $b` si al menos uno. Se evalúan de izquierda a derecha y se detienen apenas saben la respuesta. PHP también tiene `and` y `or`, pero con otra prioridad que lleva a errores: usa siempre `&&` y `||`.

Valor por defecto con `??` (null coalescing): usa lo de la izquierda si existe y no es `null`, y si no lo de la derecha. No da aviso aunque la variable no exista.

```
$apodo = null;
echo $apodo ?? "sin apodo", "\n";
echo $noExiste ?? "no existe";
```

Salida:

```
sin apodo
no existe
```

Prioridad: `*`, `/` y `%` se hacen antes que `+` y `-`, igual que en matemáticas. `14 + 17 / 2` da 22.5, no 15.5. En caso de duda, usa paréntesis: `(14 + 17) / 2` da 15.5.

Errores comunes:
Dividir entre cero: `1 / 0` da `Fatal error: Uncaught DivisionByZeroError: Division by zero`, y `1 % 0` da `Modulo by zero`.
Confundir `=` (guardar) con `==` o `===` (comparar). `$a = 5` guarda un 5; `$a === 5` pregunta si vale 5.
Olvidar los paréntesis al promediar: `$a + $b / 2` no es el promedio.

Idea clave: usa `===` para comparar, `&&` y `||` para combinar condiciones, `??` para valores por defecto y paréntesis cuando dudes de la prioridad.
''', [
 P("¿Qué se imprime?", r'''
echo 7 / 2, " ", 7 % 2, " ", intdiv(7, 2), " ", 2 ** 3;
''', "3.5 1 3 8", "3 1 3 8", "3.5 1 3.5 6"),
 F("Calcula el promedio de dos números enteros.", r'''
$a = (int) trim(fgets(STDIN));
$b = (int) trim(fgets(STDIN));
$promedio = ($a {{+}} $b) {{/}} 2;
echo $promedio;
''', ["%", "**", "-"], "15.5", entradas=["14", "17"]),
 O("Reparte caramelos: ordena el programa. Lee el total y cuántas personas son, y muestra cuánto toca a cada una y cuántos sobran.", [
   r'$total = (int) trim(fgets(STDIN));', r'$personas = (int) trim(fgets(STDIN));',
   r'$cada = intdiv($total, $personas);', r'$sobra = $total - $cada * $personas;',
   r'echo "$cada y sobran $sobra";'], "3 y sobran 2", entradas=["17", "5"]),
 X("Este programa debería mostrar el promedio de dos números, pero el resultado es otro. Arréglalo.", r'''
$a = (int) trim(fgets(STDIN));
$b = (int) trim(fgets(STDIN));
echo $a + $b / 2;
''', r'''
$a = (int) trim(fgets(STDIN));
$b = (int) trim(fgets(STDIN));
echo ($a + $b) / 2;
''', [(["14", "17"], "15.5"), (["10", "20"], "15")],
   "La división se hace antes que la suma, salvo que uses paréntesis."),
 W("Reto: lee un año y muestra con var_dump si es bisiesto. Un año es bisiesto si es divisible entre 4 y, además, no lo es entre 100, salvo que sí lo sea entre 400.", [
   r'''
$anio = (int) trim(fgets(STDIN));
var_dump($anio % 4 == 0 && ($anio % 100 != 0 || $anio % 400 == 0));
''', r'''
$anio = (int) trim(fgets(STDIN));
var_dump($anio % 4 === 0 && ($anio % 100 !== 0 || $anio % 400 === 0));
''', r'''
$anio = (int) trim(fgets(STDIN));
var_dump(($anio % 400 == 0) || ($anio % 4 == 0 && $anio % 100 != 0));
'''],
   [(["2024"], "bool(true)"), (["1900"], "bool(false)"), (["2000"], "bool(true)"), (["2023"], "bool(false)")],
   "Combina tres comparaciones con % usando && y ||, y cuida los paréntesis."),
], "Operadores aritméticos (`+ - * / % **`, `intdiv`), atajos (`+=`, `++`), comparación (`==` frente a `===`, `<=>`), lógicos (`&& || !`), `??`, la prioridad y los errores de división entre cero.",
   "Leer con `fgets` y convertir con `(int)` y `(float)` (lección 4), variables (2) y concatenación (3).")
