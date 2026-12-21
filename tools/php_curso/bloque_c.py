"""Bloque C — Arreglos (lecciones 11 a 16)."""
from comun import *

# ---------------------------------------------------------------- 11
ej(r'''
<?php
$frutas = ["manzana", "pera", "uva"];
echo $frutas[0], "\n";
$frutas[] = "kiwi";
$frutas[1] = "mango";
echo count($frutas), "\n";
echo implode(", ", $frutas), "\n";
''', "manzana\n4\nmanzana, mango, uva, kiwi", etiqueta=False)
ej(r'''
print_r([10, 20]);
''', "Array\n(\n    [0] => 10\n    [1] => 20\n)")
ej(r'''
$partes = explode(",", "rojo,verde,azul");
echo count($partes), " ", $partes[2], "\n";
echo implode(" - ", $partes), "\n";
echo implode(" ", range(1, 5)), "\n";
echo implode(" ", range(0, 10, 5)), "\n";
$notas = [14, 17, 9];
for ($i = 0; $i < count($notas); $i++) {
    echo "Nota ", $i + 1, ": ", $notas[$i], "\n";
}
echo end($notas);
''', "3 azul\nrojo - verde - azul\n1 2 3 4 5\n0 5 10\nNota 1: 14\nNota 2: 17\nNota 3: 9\n9")
ej_error('''<?php
$frutas = ["manzana", "pera"];
echo $frutas[10];''', "Warning: Undefined array key 10 in /ruta/programa.php on line 3", etiqueta=False)
ej_error('''<?php
$frutas = ["manzana", "pera"];
echo $frutas;''', "Warning: Array to string conversion in /ruta/programa.php on line 3", etiqueta=False)

leccion(11, "Arreglos indexados", r'''
Hasta ahora cada variable guardaba un solo dato. Pero muchas veces tienes una lista: las notas de un curso, los nombres de los invitados, los precios de una tienda. Para eso están los arreglos (arrays): una variable que guarda varios valores en orden. Piensa en un casillero con varias puertas numeradas: el casillero es la variable, y cada puerta guarda un valor. Los números de las puertas empiezan en 0, no en 1.

Si vienes de Python, un arreglo indexado de PHP es parecido a una lista (`list`).

```
<?php
$frutas = ["manzana", "pera", "uva"];
echo $frutas[0], "\n";
$frutas[] = "kiwi";
$frutas[1] = "mango";
echo count($frutas), "\n";
echo implode(", ", $frutas), "\n";
```

Salida:

```
manzana
4
manzana, mango, uva, kiwi
```

Paso a paso:
`["manzana", "pera", "uva"]` crea el arreglo con tres elementos; sus posiciones (índices) son 0, 1 y 2
`$frutas[0]` es el primer elemento: lo que va entre corchetes es el índice
`$frutas[] = "kiwi"` agrega un elemento nuevo al final (los corchetes vacíos significan «el siguiente lugar libre»)
`$frutas[1] = "mango"` reemplaza el elemento que estaba en la posición 1
`count($frutas)` dice cuántos elementos hay (4)
`implode(", ", $frutas)` junta todos los elementos en un solo texto, con el separador que elijas

Para ver el contenido completo de un arreglo mientras programas, usa `print_r` (o `var_dump`, que además muestra los tipos):

```
print_r([10, 20]);
```

Salida:

```
Array
(
    [0] => 10
    [1] => 20
)
```

`echo` no sirve para mostrar un arreglo entero: necesita un texto. Por eso se usa `implode`, `print_r` o `var_dump`.

Otras herramientas muy útiles:
`explode(separador, texto)` hace lo contrario de `implode`: corta un texto en pedazos y devuelve un arreglo. `explode(",", "rojo,verde,azul")` da `["rojo", "verde", "azul"]`.
`range(1, 5)` crea `[1, 2, 3, 4, 5]` y `range(0, 10, 5)` crea `[0, 5, 10]` (el tercer número es el paso).
`end($arreglo)` devuelve el último elemento. También se puede escribir `$arreglo[count($arreglo) - 1]`.

Para recorrer un arreglo con un `for`, el índice va de 0 hasta `count($arreglo) - 1`:

```
$notas = [14, 17, 9];
for ($i = 0; $i < count($notas); $i++) {
    echo "Nota ", $i + 1, ": ", $notas[$i], "\n";
}
```

Salida:

```
Nota 1: 14
Nota 2: 17
Nota 3: 9
```

El `for` usa `<` y no `<=`: el último índice es uno menos que la cantidad de elementos. En la próxima lección verás `foreach`, que es más cómodo para recorrer.

Errores comunes:
Pedir una posición que no existe: `echo $frutas[10];` da `Warning: Undefined array key 10`. El programa sigue, pero muestra una línea vacía. Casi siempre es un error de uno de más o de menos: en un arreglo de 3 elementos, el último índice es 2, no 3.
Mostrar un arreglo con `echo`: da `Warning: Array to string conversion` y escribe la palabra `Array`.
Creer que los índices empiezan en 1: el primer elemento es `$arreglo[0]`.

Idea clave: un arreglo guarda varios valores en orden; se accede con `$a[indice]` empezando en 0, se agrega con `$a[] = valor` y `count` dice cuántos hay.
''', [
 P("¿Qué se imprime?", r'''
$a = [10, 20, 30];
$a[] = 40;
echo count($a), " ", $a[1];
''', "4 20", "4 10", "3 20"),
 F("Crea una lista con dos colores, agrega uno más y muestra cuántos hay.", r'''
$colores = {{[}}"rojo", "verde"{{]}};
$colores{{[]}} = "azul";
echo {{count}}($colores);
''', ["(", "push", "->"], "3"),
 O("Ordena el programa: crea el arreglo, agrega un número y suma los tres.", [
   r'$a = [4, 8];', r'$a[] = 12;', r'$suma = $a[0] + $a[1] + $a[2];', r'echo $suma;'], "24"),
 X("Este programa debería mostrar los tres días, pero también da un aviso al final. Arréglalo.", r'''
$dias = ["lunes", "martes", "miércoles"];
for ($i = 0; $i <= count($dias); $i++) {
    echo $dias[$i], " ";
}
''', r'''
$dias = ["lunes", "martes", "miércoles"];
for ($i = 0; $i < count($dias); $i++) {
    echo $dias[$i], " ";
}
''', [([], "lunes martes miércoles")], "¿Cuál es el último índice de un arreglo de 3 elementos?"),
 W("Reto: lee un número N y después N números. Muestra los números en orden inverso, separados por un espacio.", [
   r'''
$n = (int) trim(fgets(STDIN));
$numeros = [];
for ($i = 0; $i < $n; $i++) {
    $numeros[] = (int) trim(fgets(STDIN));
}
for ($i = count($numeros) - 1; $i >= 0; $i--) {
    echo $numeros[$i], " ";
}
''', r'''
$n = (int) trim(fgets(STDIN));
$numeros = [];
for ($i = 0; $i < $n; $i++) {
    $numeros[] = (int) trim(fgets(STDIN));
}
echo implode(" ", array_reverse($numeros));
'''],
   [(["3", "1", "2", "3"], "3 2 1"), (["1", "7"], "7"), (["4", "10", "20", "30", "40"], "40 30 20 10")],
   "Guarda los números con $numeros[] = ... y recórrelos con un for que vaya de count - 1 hasta 0."),
], "Arreglos indexados: crear con `[ ]`, leer y cambiar con `$a[i]`, agregar con `$a[]`, `count`, `implode`, `explode`, `range`, `end`, `print_r`, recorrerlos con `for` y el aviso `Undefined array key`.",
   "Variables y tipos (lección 2), `for` (lección 9) y leer números con `fgets` y `(int)` (lección 4).")

# ---------------------------------------------------------------- 12
ej(r'''
<?php
$notas = [14, 17, 9];
foreach ($notas as $nota) {
    echo $nota, " ";
}
echo "\n";
foreach ($notas as $i => $nota) {
    echo "[$i]=$nota ";
}
''', "14 17 9\n[0]=14 [1]=17 [2]=9", etiqueta=False)
ej(r'''
$a = [1, 2, 3];
foreach ($a as $x) {
    $x = $x * 2;
}
echo implode(",", $a), " ", $x, "\n";
foreach ($a as $i => $x) {
    $a[$i] = $x * 2;
}
echo implode(",", $a), "\n";
foreach (str_split("PHP") as $letra) {
    echo $letra, "-";
}
''', "1,2,3 6\n2,4,6\nP-H-P-")
ej(r'''
$edades = [15, 22, 17, 30];
$suma = 0;
$mayor = $edades[0];
foreach ($edades as $edad) {
    $suma += $edad;
    if ($edad > $mayor) {
        $mayor = $edad;
    }
}
echo "Suma: $suma, promedio: ", $suma / count($edades), ", mayor: $mayor";
''', "Suma: 84, promedio: 21, mayor: 30")

leccion(12, "foreach: recorrer arreglos", r'''
Recorrer un arreglo con `for` funciona, pero obliga a manejar el índice, y es fácil equivocarse con el `<` y el `<=`. Para el caso más común, recorrer todos los elementos de principio a fin, PHP tiene `foreach` («para cada»). Imagina que repartes cartas a cada jugador de una mesa: no cuentas «jugador 0, jugador 1…», dices «a cada jugador, una carta». Es el equivalente del `for x in lista` de Python.

```
<?php
$notas = [14, 17, 9];
foreach ($notas as $nota) {
    echo $nota, " ";
}
echo "\n";
foreach ($notas as $i => $nota) {
    echo "[$i]=$nota ";
}
```

Salida:

```
14 17 9
[0]=14 [1]=17 [2]=9
```

Se lee así: «para cada elemento de `$notas`, llámalo `$nota` y haz esto». En cada vuelta `$nota` vale el siguiente elemento. La segunda forma, `$i => $nota`, entrega también la posición (la «clave») de cada elemento.

Con `foreach` salen solos los patrones de la lección 10. Por ejemplo, la suma, el promedio y el mayor de una lista:

```
$edades = [15, 22, 17, 30];
$suma = 0;
$mayor = $edades[0];
foreach ($edades as $edad) {
    $suma += $edad;
    if ($edad > $mayor) {
        $mayor = $edad;
    }
}
echo "Suma: $suma, promedio: ", $suma / count($edades), ", mayor: $mayor";
```

Salida:

```
Suma: 84, promedio: 21, mayor: 30
```

`break` y `continue` funcionan igual que en los demás ciclos. Y si el arreglo está vacío, el cuerpo del `foreach` simplemente no se ejecuta ninguna vez.

Una trampa muy importante: la variable del `foreach` es una **copia** del elemento. Cambiarla no cambia el arreglo.

```
$a = [1, 2, 3];
foreach ($a as $x) {
    $x = $x * 2;
}
echo implode(",", $a), " ", $x, "\n";
foreach ($a as $i => $x) {
    $a[$i] = $x * 2;
}
echo implode(",", $a), "\n";
```

Salida:

```
1,2,3 6
2,4,6
```

El primer ciclo duplicó la copia `$x`, pero `$a` quedó igual. Para modificar el arreglo hay que escribir en la posición `$a[$i]`, y por eso en el segundo ciclo se usa `$i => $x`. Fíjate también en que `$x` sigue existiendo después del ciclo (en el ejemplo vale 6, el último valor que tomó): no es un error, pero conviene no reutilizar ese nombre por descuido. (En la lección 20 verás otra forma de modificar el arreglo, con referencias.)

Un texto no se puede recorrer directamente con `foreach`. Para recorrer sus letras, primero conviértelo en arreglo con `str_split`:

```
foreach (str_split("PHP") as $letra) {
    echo $letra, "-";
}
```

Salida: `P-H-P-`. (Con tildes usa `mb_str_split`, igual que `mb_strlen` en la lección 3.)

Cuándo usar cada ciclo: `foreach` para recorrer todo el arreglo; `for` cuando necesitas el índice para otra cosa (comparar con el elemento anterior, recorrer al revés, saltar de dos en dos); `while` cuando no sabes cuántas vueltas hará falta.

Errores comunes:
Esperar que cambiar la variable del `foreach` modifique el arreglo (ver arriba).
Usar `foreach` sobre algo que no es un arreglo (un texto o `null`): da `Warning: foreach() argument must be of type array|object`. Convierte primero con `str_split`, `explode`, etc.
Olvidar el `as`, o escribir `$nota as $notas` al revés: primero va el arreglo y después el nombre de la variable.

Idea clave: `foreach ($arreglo as $elemento)` recorre todos los elementos; la variable es una copia, y para cambiar el arreglo hay que escribir en `$arreglo[$i]`.
''', [
 P("¿Qué se imprime?", r'''
$a = [3, 5];
foreach ($a as $x) {
    echo $x * 2, " ";
}
''', "6 10", "3 5", "6 5"),
 F("Suma los precios de la lista.", r'''
$precios = [10, 20, 5];
$total = 0;
foreach ($precios {{as}} {{$precio}}) {
    $total {{+=}} $precio;
}
echo $total;
''', ["in", "=>", ".="], "35"),
 O("Ordena el programa que suma los números de la lista.", [
   r'$total = 0;', r'foreach ([4, 6, 10] as $n) {', r'    $total += $n;', r'}', r'echo $total;'], "20"),
 X("Este programa debería duplicar cada número del arreglo, pero lo muestra sin cambios. Arréglalo.", r'''
$a = [1, 2, 3];
foreach ($a as $x) {
    $x = $x * 2;
}
echo implode(" ", $a);
''', [r'''
$a = [1, 2, 3];
foreach ($a as $i => $x) {
    $a[$i] = $x * 2;
}
echo implode(" ", $a);
''', r'''
$a = [1, 2, 3];
foreach ($a as $i => $x) {
    $a[$i] *= 2;
}
echo implode(" ", $a);
'''], [([], "2 4 6")], "La variable del foreach es una copia: hay que escribir en el arreglo, y para eso necesitas la posición."),
 W("Reto: lee N y después N números. Muestra cuántos de ellos son mayores que el promedio.", [
   r'''
$n = (int) trim(fgets(STDIN));
$numeros = [];
$suma = 0;
for ($i = 0; $i < $n; $i++) {
    $x = (int) trim(fgets(STDIN));
    $numeros[] = $x;
    $suma += $x;
}
$promedio = $suma / $n;
$cuenta = 0;
foreach ($numeros as $x) {
    if ($x > $promedio) {
        $cuenta++;
    }
}
echo $cuenta;
'''],
   [(["4", "1", "2", "3", "10"], "1"), (["3", "5", "5", "5"], "0"), (["5", "1", "2", "3", "4", "5"], "2")],
   "Necesitas dos pasadas: una para calcular el promedio y otra para contar."),
], "`foreach` con valor y con clave (`$i => $x`), que la variable del `foreach` es una copia, los patrones suma, promedio y máximo con arreglos, `str_split` y cuándo elegir `for`, `foreach` o `while`.",
   "Arreglos indexados (lección 11), los patrones contador, acumulador y máximo (lección 10) y `break`/`continue` (lección 9).")

# ---------------------------------------------------------------- 13
ej(r'''
<?php
$persona = ["nombre" => "Ana", "edad" => 20];
echo $persona["nombre"], "\n";
$persona["ciudad"] = "Lima";
$persona["edad"] = 21;
foreach ($persona as $clave => $valor) {
    echo "$clave: $valor\n";
}
''', "Ana\nnombre: Ana\nedad: 21\nciudad: Lima", etiqueta=False)
ej(r'''
$p = ["nombre" => "Ana", "nota" => null];
echo "Hola {$p['nombre']}\n";
var_dump(isset($p["nota"]), array_key_exists("nota", $p), isset($p["otra"]));
echo $p["otra"] ?? "sin dato", "\n";
echo implode(",", array_keys($p)), " ", count($p), "\n";
unset($p["nombre"]);
echo implode(",", array_keys($p));
''', "Hola Ana\nbool(false)\nbool(true)\nbool(false)\nsin dato\nnombre,nota 2\nnota")
ej(r'''
$palabras = explode(" ", "a b a c b a");
$conteo = [];
foreach ($palabras as $p) {
    $conteo[$p] = ($conteo[$p] ?? 0) + 1;
}
foreach ($conteo as $palabra => $veces) {
    echo "$palabra: $veces\n";
}
$a = ["1" => "x", "2" => "y"];
var_dump(array_keys($a)[0]);
''', "a: 3\nb: 2\nc: 1\nint(1)")
ej_error('''<?php
$p = ["nombre" => "Ana"];
echo $p["edad"];''', 'Warning: Undefined array key "edad" in /ruta/programa.php on line 3', etiqueta=False)

leccion(13, "Arreglos asociativos", r'''
En un arreglo indexado cada elemento se identifica con un número: ¿cuál es el «elemento 3»? Para datos con significado eso es incómodo. En una ficha de persona queremos pedir el `nombre` o la `edad`, no «la posición 0» y «la posición 1». Un arreglo asociativo identifica cada valor con un nombre (una clave) en lugar de un número. Es como una agenda: buscas por nombre, no por número de página. Es el equivalente del diccionario (`dict`) de Python.

```
<?php
$persona = ["nombre" => "Ana", "edad" => 20];
echo $persona["nombre"], "\n";
$persona["ciudad"] = "Lima";
$persona["edad"] = 21;
foreach ($persona as $clave => $valor) {
    echo "$clave: $valor\n";
}
```

Salida:

```
Ana
nombre: Ana
edad: 21
ciudad: Lima
```

Cada elemento se escribe `clave => valor` (la flecha `=>`). Se lee con `$persona["nombre"]`, se cambia o se agrega con la misma forma (`$persona["ciudad"] = "Lima"` agrega, `$persona["edad"] = 21` reemplaza), y se recorre con `foreach ($arreglo as $clave => $valor)`. El orden en que agregaste los elementos se conserva.

Dentro de un texto con comillas dobles, para usar un elemento hay que ponerlo entre llaves: `"Hola {$persona['nombre']}"` (con comillas simples por dentro, para no cerrar las dobles).

Para preguntar si una clave existe, antes de leerla:

```
$p = ["nombre" => "Ana", "nota" => null];
var_dump(isset($p["nota"]), array_key_exists("nota", $p), isset($p["otra"]));
echo $p["otra"] ?? "sin dato", "\n";
```

Salida:

```
bool(false)
bool(true)
bool(false)
sin dato
```

`isset($p["nota"])` es `false` aunque la clave exista, porque su valor es `null`: `isset` pregunta «¿existe y no es null?». `array_key_exists("nota", $p)` pregunta solo «¿existe la clave?». En la práctica lo más cómodo es el operador `??` de la lección 5: da el valor si existe y, si no, el valor por defecto, sin avisos.

Más herramientas: `count($p)` cuenta los elementos, `array_keys($p)` devuelve las claves, `array_values($p)` los valores y `unset($p["nombre"])` borra un elemento.

Un uso clásico es contar cuántas veces aparece cada cosa:

```
$palabras = explode(" ", "a b a c b a");
$conteo = [];
foreach ($palabras as $p) {
    $conteo[$p] = ($conteo[$p] ?? 0) + 1;
}
foreach ($conteo as $palabra => $veces) {
    echo "$palabra: $veces\n";
}
```

Salida:

```
a: 3
b: 2
c: 1
```

La primera vez que aparece una palabra, `$conteo[$p]` no existe: `?? 0` evita el aviso y empieza el conteo en 0.

Dos detalles de las claves: pueden ser textos o enteros, y un texto como `"1"` se convierte en el entero `1` (por eso `["1" => "x"]` tiene la clave `int(1)`). Y las claves no se repiten: guardar con una clave que ya existe reemplaza el valor anterior.

Errores comunes:
Leer una clave que no existe: `$p["edad"]` da `Warning: Undefined array key "edad"`. Usa `$p["edad"] ?? valor` o `isset`.
Equivocarse de mayúsculas: `"Nombre"` y `"nombre"` son claves distintas.
Poner `=>` donde va `=`, o al revés: `=>` solo se usa dentro de `[ ]` y en el `foreach`.

Idea clave: un arreglo asociativo guarda valores con nombre (`clave => valor`); se lee con `$a["clave"]`, se recorre con `$clave => $valor` y `??` evita los avisos por claves ausentes.
''', [
 P("¿Qué se imprime?", r'''
$p = ["a" => 1, "b" => 2];
$p["a"] = 10;
$p["c"] = 3;
echo count($p), " ", $p["a"];
''', "3 10", "3 1", "2 10"),
 F("Muestra cada persona con su edad.", r'''
$edades = ["Ana" => 20, "Luis" => 25];
foreach ($edades {{as}} {{$nombre}} {{=>}} $edad) {
    echo "$nombre tiene $edad\n";
}
''', ["in", "->", "=="], "Ana tiene 20\nLuis tiene 25"),
 O("Ordena el programa del inventario: se venden 2 panes, y se compra leche en doble cantidad que el pan que queda. Muestra el total de unidades.", [
   r'$stock = ["pan" => 5];', r'$stock["pan"] -= 2;', r'$stock["leche"] = $stock["pan"] * 2;',
   r'echo $stock["pan"] + $stock["leche"];'], "9"),
 X("Este programa debería decir el precio de un producto, o «no existe» si no está en la lista, pero da un aviso con «queso». Arréglalo.", r'''
$precios = ["pan" => 2, "leche" => 3];
$producto = trim(fgets(STDIN));
echo $precios[$producto];
''', r'''
$precios = ["pan" => 2, "leche" => 3];
$producto = trim(fgets(STDIN));
echo $precios[$producto] ?? "no existe";
''', [(["pan"], "2"), (["queso"], "no existe")], "Hay un operador que da un valor por defecto cuando la clave falta."),
 W("Reto: lee una línea de palabras separadas por espacios y muestra cuántas veces aparece cada una, en el orden en que aparecen por primera vez, con el formato palabra: veces (una por línea).", [
   r'''
$palabras = explode(" ", trim(fgets(STDIN)));
$conteo = [];
foreach ($palabras as $p) {
    $conteo[$p] = ($conteo[$p] ?? 0) + 1;
}
foreach ($conteo as $palabra => $veces) {
    echo "$palabra: $veces\n";
}
''', r'''
$palabras = explode(" ", trim(fgets(STDIN)));
$conteo = [];
foreach ($palabras as $p) {
    if (isset($conteo[$p])) {
        $conteo[$p]++;
    } else {
        $conteo[$p] = 1;
    }
}
foreach ($conteo as $palabra => $veces) {
    echo $palabra . ": " . $veces . "\n";
}
'''],
   [(["a b a c b a"], "a: 3\nb: 2\nc: 1"), (["hola"], "hola: 1"), (["si no si si"], "si: 3\nno: 1")],
   "Corta la línea con explode y usa cada palabra como clave de un arreglo que cuenta."),
], "Arreglos asociativos (`clave => valor`), leer y cambiar con `$a[\"clave\"]`, `foreach` con `$clave => $valor`, `isset`, `array_key_exists`, `??`, `array_keys`, `array_values`, `unset`, el patrón de contar frecuencias y el aviso `Undefined array key`.",
   "Arreglos indexados y `explode` (lección 11), `foreach` (lección 12) y el operador `??` (lección 5).")

# ---------------------------------------------------------------- 14
ej(r'''
<?php
$alumnos = [
    ["nombre" => "Ana", "nota" => 15],
    ["nombre" => "Luis", "nota" => 12],
];
echo $alumnos[1]["nombre"], "\n";
$alumnos[] = ["nombre" => "Eva", "nota" => 18];
foreach ($alumnos as $a) {
    echo "{$a['nombre']}: {$a['nota']}\n";
}
echo implode(",", array_column($alumnos, "nota"));
''', "Luis\nAna: 15\nLuis: 12\nEva: 18\n15,12,18", etiqueta=False)
ej(r'''
$m = [[1, 2, 3], [4, 5, 6]];
echo $m[1][2], " ", count($m), " ", count($m[0]), "\n";
foreach ($m as $fila) {
    echo implode(" ", $fila), " | suma ", array_sum($fila), "\n";
}
for ($f = 0; $f < count($m); $f++) {
    for ($c = 0; $c < count($m[$f]); $c++) {
        echo $m[$f][$c] * 10, " ";
    }
}
''', "6 2 3\n1 2 3 | suma 6\n4 5 6 | suma 15\n10 20 30 40 50 60")
ej_error('''<?php
$m = [[1, 2, 3], [4, 5, 6]];
echo $m[2][1];''', "Warning: Undefined array key 2 in /ruta/programa.php on line 3", etiqueta=False)

leccion(14, "Arreglos de arreglos", r'''
Los elementos de un arreglo pueden ser cualquier cosa, incluso otros arreglos. Eso permite representar dos cosas muy comunes:
Una tabla o matriz: filas y columnas de números (un tablero, una hoja de cálculo).
Una lista de registros: varias fichas con los mismos campos (una lista de alumnos, productos, pedidos).

La lista de registros es la que más usarás en la web, porque así es como se ven los datos que vienen de una base de datos: cada fila de la tabla es un arreglo asociativo, y el resultado completo es un arreglo de filas.

```
<?php
$alumnos = [
    ["nombre" => "Ana", "nota" => 15],
    ["nombre" => "Luis", "nota" => 12],
];
echo $alumnos[1]["nombre"], "\n";
$alumnos[] = ["nombre" => "Eva", "nota" => 18];
foreach ($alumnos as $a) {
    echo "{$a['nombre']}: {$a['nota']}\n";
}
echo implode(",", array_column($alumnos, "nota"));
```

Salida:

```
Luis
Ana: 15
Luis: 12
Eva: 18
15,12,18
```

Paso a paso:
`$alumnos[1]["nombre"]` se lee de izquierda a derecha: del arreglo `$alumnos` toma el elemento 1 (la ficha de Luis) y de esa ficha toma `"nombre"`
`$alumnos[] = [...]` agrega una ficha nueva al final de la lista
En el `foreach`, cada `$a` es una ficha completa (un arreglo asociativo), y se usa con `$a['nombre']`
`array_column($alumnos, "nota")` saca de todas las fichas solo el campo `nota` y los junta en un arreglo (`[15, 12, 18]`)

Una matriz es lo mismo pero con arreglos indexados: para llegar a un número hacen falta dos índices, primero la fila y luego la columna.

```
$m = [[1, 2, 3], [4, 5, 6]];
echo $m[1][2], " ", count($m), " ", count($m[0]), "\n";
foreach ($m as $fila) {
    echo implode(" ", $fila), " | suma ", array_sum($fila), "\n";
}
```

Salida:

```
6 2 3
1 2 3 | suma 6
4 5 6 | suma 15
```

`$m[1][2]` es la fila 1 (la segunda), columna 2 (la tercera): el 6. `count($m)` cuenta las filas (2) y `count($m[0])` las columnas de la primera fila (3). `array_sum` suma todos los valores de un arreglo (la veremos con más calma más adelante).

Para recorrer todos los elementos de una matriz se anidan dos ciclos, como en la lección 10: el de afuera recorre las filas y el de adentro, las columnas de esa fila. Con `foreach` queda más corto:

```
foreach ($m as $fila) {
    foreach ($fila as $valor) {
        echo $valor * 10, " ";
    }
}
```

Muestra `10 20 30 40 50 60`. Si necesitas saber en qué fila y columna estás (por ejemplo, para recorrer la diagonal), usa dos `for` con los índices `$m[$f][$c]`.

Errores comunes:
Confundir el orden de los índices: es `$m[fila][columna]`, no al revés. Y recuerda que empiezan en 0.
Pedir una fila que no existe: `$m[2][1]` en una matriz de 2 filas da `Warning: Undefined array key 2`.
Olvidar las llaves al interpolar: `"$a['nombre']"` es un error de sintaxis; usa `"{$a['nombre']}"`.
Mezclar fichas con campos distintos: si una ficha no tiene `"nota"`, al leerla da `Undefined array key "nota"`. Usa `??` si los campos pueden faltar.

Idea clave: un arreglo puede contener arreglos; una matriz se lee con `$m[fila][columna]` y una lista de registros con `$lista[i]["campo"]`; se recorren con `foreach` anidados.
''', [
 P("¿Qué se imprime?", r'''
$m = [[1, 2], [3, 4]];
echo $m[1][0] + $m[0][1];
''', "5", "3", "4"),
 F("Muestra el nombre de cada alumno.", r'''
$alumnos = [["nombre" => "Ana"], ["nombre" => "Luis"]];
foreach ($alumnos as {{$alumno}}) {
    echo $alumno[{{"nombre"}}], " ";
}
''', ["$alumnos", "nombre", "[0]"], "Ana Luis"),
 O("Ordena el programa que suma todos los números de la matriz.", [
   r'$suma = 0;', r'foreach ([[1, 2], [3, 4]] as $fila) {',
   r'    foreach ($fila as $x) { $suma += $x; }', r'}', r'echo $suma;'], "10"),
 X("Este programa debería mostrar el número de la segunda fila y tercera columna, pero da un aviso. Arréglalo.", r'''
$m = [[1, 2, 3], [4, 5, 6]];
echo $m[2][1];
''', r'''
$m = [[1, 2, 3], [4, 5, 6]];
echo $m[1][2];
''', [([], "6")], "Las filas y las columnas empiezan en 0 y primero va la fila."),
 W("Reto: lee N y después N líneas con el formato nombre nota (por ejemplo: Ana 15). Muestra el nombre y la nota de quien tiene la nota más alta, como: Ana (15). No habrá empates.", [
   r'''
$n = (int) trim(fgets(STDIN));
$alumnos = [];
for ($i = 0; $i < $n; $i++) {
    $partes = explode(" ", trim(fgets(STDIN)));
    $alumnos[] = ["nombre" => $partes[0], "nota" => (int) $partes[1]];
}
$mejor = $alumnos[0];
foreach ($alumnos as $a) {
    if ($a["nota"] > $mejor["nota"]) {
        $mejor = $a;
    }
}
echo "{$mejor['nombre']} ({$mejor['nota']})";
'''],
   [(["3", "Ana 15", "Luis 12", "Eva 18"], "Eva (18)"), (["1", "Pedro 10"], "Pedro (10)"),
    (["2", "Sol 20", "Dani 9"], "Sol (20)")],
   "Guarda cada línea como una ficha ['nombre' => ..., 'nota' => ...] y busca la mayor como en la lección 10."),
], "Arreglos dentro de arreglos: matrices (`$m[fila][columna]`), listas de registros (`$lista[i][\"campo\"]`), `foreach` anidados, `array_column`, `array_sum` (adelanto) y la interpolación `{$a['campo']}`.",
   "Arreglos asociativos (lección 13), `foreach` (lección 12), ciclos anidados (lección 10) y `explode` (lección 11).")

# ---------------------------------------------------------------- 15
ej(r'''
<?php
$cola = ["Ana", "Luis"];
array_push($cola, "Eva");
$primero = array_shift($cola);
$ultimo = array_pop($cola);
array_unshift($cola, "Zoe");
echo "$primero $ultimo ", implode(",", $cola), "\n";
$a = [10, 20, 30];
unset($a[1]);
echo implode(",", array_keys($a)), " ";
$a = array_values($a);
echo implode(",", array_keys($a));
''', "Ana Eva Zoe,Luis\n0,2 0,1", etiqueta=False)
ej(r'''
var_dump(in_array("5", [5]), in_array("5", [5], true));
$n = ["Ana", "Luis"];
var_dump(array_search("Luis", $n), array_search("Ana", $n), array_search("Zoe", $n));
echo array_sum([1, 2, 3]), " ", max([4, 9, 2]), " ", min(4, 9, 2), " ", implode(",", array_unique([1, 2, 2, 3, 1]));
''', "bool(true)\nbool(false)\nint(1)\nint(0)\nbool(false)\n6 9 2 1,2,3")

leccion(15, "Agregar, quitar y buscar en arreglos", r'''
PHP trae decenas de funciones para trabajar con arreglos. Las dividimos en dos lecciones: aquí agregar, quitar, buscar y resumir, y en la siguiente ordenar, cortar y unir. No hay que memorizarlas: lo importante es saber que existen y qué hacen, para no reinventarlas con un ciclo.

Agregar y quitar. Un arreglo se puede usar como una pila o como una cola:

```
<?php
$cola = ["Ana", "Luis"];
array_push($cola, "Eva");
$primero = array_shift($cola);
$ultimo = array_pop($cola);
array_unshift($cola, "Zoe");
echo "$primero $ultimo ", implode(",", $cola), "\n";
```

Salida:

```
Ana Eva Zoe,Luis
```

Paso a paso (el arreglo `$cola` va cambiando):
`array_push($cola, "Eva")` agrega al final: `[Ana, Luis, Eva]` (es lo mismo que `$cola[] = "Eva"`)
`array_shift($cola)` saca y devuelve el primero (`Ana`): queda `[Luis, Eva]`
`array_pop($cola)` saca y devuelve el último (`Eva`): queda `[Luis]`
`array_unshift($cola, "Zoe")` agrega al principio: `[Zoe, Luis]`

Estas funciones modifican el arreglo original (no devuelven uno nuevo). Para borrar un elemento concreto se usa `unset`, con un detalle: no reacomoda los índices.

```
$a = [10, 20, 30];
unset($a[1]);
echo implode(",", array_keys($a)), " ";
$a = array_values($a);
echo implode(",", array_keys($a));
```

Salida: `0,2 0,1`. Después del `unset` quedó un hueco (los índices son 0 y 2); `array_values` vuelve a numerar desde 0.

Buscar:
`in_array($valor, $arreglo)` responde `true` o `false`: ¿está el valor? Con un tercer argumento `true` compara también el tipo (como `===`).
`array_search($valor, $arreglo)` devuelve la posición (la clave) donde lo encontró, o `false` si no está.

```
var_dump(in_array("5", [5]), in_array("5", [5], true));
$n = ["Ana", "Luis"];
var_dump(array_search("Luis", $n), array_search("Ana", $n), array_search("Zoe", $n));
```

Salida:

```
bool(true)
bool(false)
int(1)
int(0)
bool(false)
```

Observa la trampa de `array_search`: «Ana» está en la posición 0, y `0` en una condición cuenta como falso. Por eso nunca se escribe `if (array_search(...))`, sino `if (array_search(...) !== false)`. Para solo saber si está, `in_array` es más simple. Y conviene pasar `true` para comparar con `===`, como recomendamos en la lección 5.

Resumir:
`array_sum($a)` suma todos los valores. `array_sum([1, 2, 3])` es 6.
`max($a)` y `min($a)` dan el mayor y el menor (también aceptan varios valores sueltos: `min(4, 9, 2)`).
`array_unique($a)` quita los valores repetidos: `array_unique([1, 2, 2, 3, 1])` da `[1, 2, 3]`.

Con esto, la suma, el promedio y el máximo de la lección 12 se escriben en una línea cada uno: `array_sum($a)`, `array_sum($a) / count($a)` y `max($a)`.

Errores comunes:
Usar `array_search` en un `if` sin comparar con `false` (falla cuando el valor está en la posición 0).
Esperar que `array_pop` o `array_shift` devuelvan el arreglo sin ese elemento: devuelven el elemento sacado, y el arreglo cambia por dentro.
Llamar a `max` o `min` con un arreglo vacío: da un error (`ValueError`). Comprueba antes con `count`.
Creer que después de un `unset` los índices se acomodan solos.

Idea clave: `array_push`/`array_pop`/`array_shift`/`array_unshift` agregan y quitan por los extremos; `in_array` y `array_search` buscan (cuidado con el 0); `array_sum`, `max` y `min` resumen.
''', [
 P("¿Qué se imprime?", r'''
$a = [1, 2, 3];
$x = array_pop($a);
array_unshift($a, 9);
echo $x, " ", implode(",", $a);
''', "3 9,1,2", "1 9,2,3", "3 1,2,9"),
 F("Muestra si el pan está en la lista de compras.", r'''
$lista = ["leche", "pan", "huevos"];
if ({{in_array}}("pan", {{$lista}}, {{true}})) {
    echo "sí";
} else {
    echo "no";
}
''', ["array_search", "false", "$pan"], "sí"),
 O("Ordena el programa: primero sale el primero de la cola y después Eva se pone al principio. Muestra la cola.", [
   r'$cola = ["Ana", "Luis"];', r'array_shift($cola);', r'array_unshift($cola, "Eva");',
   r'echo implode(",", $cola);'], "Eva,Luis"),
 X("Este programa debería decir si Ana está en la lista, pero dice «no está» aunque es el primer nombre. Arréglalo.", r'''
$nombres = ["Ana", "Luis", "Eva"];
if (array_search("Ana", $nombres)) {
    echo "está";
} else {
    echo "no está";
}
''', [r'''
$nombres = ["Ana", "Luis", "Eva"];
if (array_search("Ana", $nombres) !== false) {
    echo "está";
} else {
    echo "no está";
}
''', r'''
$nombres = ["Ana", "Luis", "Eva"];
if (in_array("Ana", $nombres)) {
    echo "está";
} else {
    echo "no está";
}
'''], [([], "está")], "El primer elemento está en la posición 0, y 0 cuenta como falso."),
 W("Reto: lee N, después N nombres (uno por línea) y por último el nombre a buscar. Muestra su posición contando desde 1, o no está si no aparece.", [
   r'''
$n = (int) trim(fgets(STDIN));
$nombres = [];
for ($i = 0; $i < $n; $i++) {
    $nombres[] = trim(fgets(STDIN));
}
$buscado = trim(fgets(STDIN));
$posicion = array_search($buscado, $nombres);
if ($posicion !== false) {
    echo $posicion + 1;
} else {
    echo "no está";
}
''', r'''
$n = (int) trim(fgets(STDIN));
$nombres = [];
for ($i = 0; $i < $n; $i++) {
    $nombres[] = trim(fgets(STDIN));
}
$buscado = trim(fgets(STDIN));
if (in_array($buscado, $nombres, true)) {
    echo array_search($buscado, $nombres) + 1;
} else {
    echo "no está";
}
'''],
   [(["3", "Ana", "Luis", "Eva", "Luis"], "2"), (["2", "Ana", "Luis", "Zoe"], "no está"),
    (["1", "Pedro", "Pedro"], "1")],
   "array_search da la posición desde 0 (o false): suma 1 y compara con !== false."),
], "`array_push`, `array_pop`, `array_shift`, `array_unshift`, `unset` y `array_values`, `in_array` (con `true`), `array_search` y su trampa con la posición 0, `array_sum`, `max`, `min` y `array_unique`.",
   "Arreglos indexados y asociativos (lecciones 11 y 13), `foreach` (lección 12), la comparación estricta `===` (lección 5) y el ternario/`if` (lección 6).")

# ---------------------------------------------------------------- 16
ej(r'''
<?php
$a = [3, 1, 2];
sort($a);
echo implode(" ", $a), " | ";
rsort($a);
echo implode(" ", $a), " | ";
$r = sort($a);
var_dump($r);
''', "1 2 3 | 3 2 1 | bool(true)", etiqueta=False)
ej(r'''
$notas = ["Ana" => 15, "Luis" => 12, "Eva" => 18];
asort($notas);
echo implode(",", array_keys($notas)), " ";
arsort($notas);
echo implode(",", array_keys($notas)), " ";
ksort($notas);
echo implode(",", array_keys($notas)), "\n";
$a = [10, 20, 30, 40, 50];
echo implode(",", array_slice($a, 1, 2)), " ", implode(",", array_slice($a, -2)), " ", implode(",", array_slice($a, 3)), "\n";
echo implode(",", array_reverse($a)), "\n";
echo implode(",", array_merge([1, 2], [3, 4])), " ", implode(",", [...[1, 2], ...[5]]), "\n";
$top = $a;
rsort($top);
echo implode(" ", array_slice($top, 0, 3));
''', "Luis,Ana,Eva Eva,Ana,Luis Ana,Eva,Luis\n20,30 40,50 40,50\n50,40,30,20,10\n1,2,3,4 1,2,5\n50 40 30")

leccion(16, "Ordenar, cortar y unir arreglos", r'''
Seguimos con las funciones de arreglos: ahora las que reorganizan los datos. Ordenar una lista, quedarte con un pedazo, darla vuelta o unir dos listas son tareas de todos los días.

Ordenar. `sort` ordena de menor a mayor y `rsort` de mayor a menor. Ambas cambian el arreglo original y reasignan los índices (0, 1, 2…).

```
<?php
$a = [3, 1, 2];
sort($a);
echo implode(" ", $a), " | ";
rsort($a);
echo implode(" ", $a), " | ";
$r = sort($a);
var_dump($r);
```

Salida:

```
1 2 3 | 3 2 1 | bool(true)
```

Fíjate en el último caso: `sort` **no devuelve el arreglo ordenado**, devuelve `true` (para decir que funcionó). Escribir `$ordenado = sort($a)` es un error muy frecuente: `$ordenado` valdría `true`. Se escribe `sort($a);` y se sigue usando `$a`.

En un arreglo asociativo, `sort` perdería las claves. Para conservarlas hay otras:
`asort` / `arsort`: ordenan por valor (de menor a mayor / de mayor a menor) y mantienen la clave
`ksort` / `krsort`: ordenan por clave

```
$notas = ["Ana" => 15, "Luis" => 12, "Eva" => 18];
asort($notas);
echo implode(",", array_keys($notas)), " ";
arsort($notas);
echo implode(",", array_keys($notas)), " ";
ksort($notas);
echo implode(",", array_keys($notas));
```

Salida:

```
Luis,Ana,Eva Eva,Ana,Luis Ana,Eva,Luis
```

Primero se ordenó por nota creciente (Luis 12, Ana 15, Eva 18), luego por nota decreciente y por último por nombre en orden alfabético. (Más adelante verás `usort`, que permite ordenar con tu propia regla, por ejemplo los registros de la lección 14 por un campo.)

Cortar y dar vuelta:
`array_slice($a, desde, cantidad)` devuelve un pedazo, sin tocar el original. Con `desde` negativo cuenta desde el final; sin `cantidad`, llega hasta el final.
`array_reverse($a)` devuelve una copia en orden inverso.

```
$a = [10, 20, 30, 40, 50];
echo implode(",", array_slice($a, 1, 2)), " ";
echo implode(",", array_slice($a, -2)), " ";
echo implode(",", array_reverse($a));
```

Salida: `20,30 40,50 50,40,30,20,10`. `array_slice($a, 1, 2)` empieza en la posición 1 y toma 2 elementos; `array_slice($a, -2)` toma los 2 últimos.

Unir. `array_merge($a, $b)` junta varios arreglos en uno nuevo. Desde PHP 7.4 también se pueden «desplegar» con tres puntos dentro de otro arreglo (el operador de propagación o spread):

```
echo implode(",", array_merge([1, 2], [3, 4])), " ";
echo implode(",", [...[1, 2], ...[5]]);
```

Salida: `1,2,3,4 1,2,5`. Con `array_merge`, los índices numéricos se renumeran; si hay claves de texto repetidas, gana la última.

Combinando funciones salen soluciones cortas. Los tres mayores de una lista: se ordena de mayor a menor y se corta lo primero.

```
$top = [10, 20, 30, 40, 50];
rsort($top);
echo implode(" ", array_slice($top, 0, 3));
```

Salida: `50 40 30`. Si la lista tuviera menos de 3 elementos, `array_slice` devolvería solo los que haya, sin error.

Errores comunes:
Escribir `$ordenado = sort($a);` (guarda `true`).
Usar `sort` en un arreglo asociativo y perder las claves: usa `asort` o `ksort`.
Esperar que `array_slice` o `array_reverse` cambien el arreglo original: devuelven uno nuevo y el original queda igual. (En cambio `sort` sí cambia el original.)
Olvidar que `sort` ordena textos con mayúsculas antes que minúsculas (`"Zoe"` antes que `"ana"`); para textos con tildes o mayúsculas mezcladas hay que ordenar con más cuidado (lo veremos en la lección 22 con `usort`).

Idea clave: `sort`/`rsort`/`asort`/`arsort`/`ksort` cambian el arreglo y devuelven `true`; `array_slice`, `array_reverse` y `array_merge` devuelven uno nuevo.
''', [
 P("¿Qué se imprime?", r'''
$a = [3, 1, 2];
sort($a);
echo $a[0], $a[2];
''', "13", "12", "31"),
 F("Muestra los números de mayor a menor.", r'''
$a = [4, 9, 2];
{{rsort}}($a);
echo {{implode}}(" ", $a);
''', ["sort", "explode", "array_reverse"], "9 4 2"),
 O("Ordena el programa que muestra los dos primeros de la lista ya ordenada de menor a mayor.", [
   r'$a = [5, 3, 8, 1];', r'sort($a);', r'$dos = array_slice($a, 0, 2);', r'echo implode(" ", $dos);'], "1 3"),
 X("Este programa debería mostrar los números ordenados, pero muestra 1. Arréglalo.", r'''
$a = [3, 1, 2];
$ordenado = sort($a);
echo implode(" ", $ordenado);
''', r'''
$a = [3, 1, 2];
sort($a);
echo implode(" ", $a);
''', [([], "1 2 3")], "sort cambia el arreglo por dentro y devuelve true."),
 W("Reto: lee N y después N notas. Muestra las 3 mejores, de mayor a menor, separadas por un espacio. Si hay menos de 3 notas, muestra todas.", [
   r'''
$n = (int) trim(fgets(STDIN));
$notas = [];
for ($i = 0; $i < $n; $i++) {
    $notas[] = (int) trim(fgets(STDIN));
}
rsort($notas);
echo implode(" ", array_slice($notas, 0, 3));
'''],
   [(["5", "10", "18", "7", "15", "12"], "18 15 12"), (["2", "9", "14"], "14 9"),
    (["3", "5", "5", "6"], "6 5 5")],
   "Ordena de mayor a menor con rsort y quédate con los 3 primeros con array_slice."),
], "Ordenar con `sort`, `rsort`, `asort`, `arsort`, `ksort` (y que devuelven `true`), cortar con `array_slice`, `array_reverse`, unir con `array_merge` y con `...`, y combinar funciones para obtener los tres mayores.",
   "Arreglos y sus funciones de búsqueda y resumen (lección 15), asociativos (lección 13) y `implode`/`explode` (lección 11).")
