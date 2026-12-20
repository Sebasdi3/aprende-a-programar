"""Bloque B — Control del flujo (lecciones 6 a 10)."""
from comun import *

# ---------------------------------------------------------------- 6
ej(r'''
<?php
$nota = (int) trim(fgets(STDIN));
if ($nota >= 18) {
    echo "Excelente\n";
} elseif ($nota >= 10) {
    echo "Aprobado\n";
} else {
    echo "Reprobado\n";
}
''', "Aprobado", entradas=["15"], etiqueta=False)
ej(r'''
var_dump((bool) 0, (bool) "", (bool) "0", (bool) null, (bool) "hola", (bool) -1);
''', "bool(false)\nbool(false)\nbool(false)\nbool(false)\nbool(true)\nbool(true)")
ej(r'''
$n = 3;
if ($n = 5) {
    echo "cinco\n";
}
echo $n;
''', "cinco\n5")
ej(r'''
$edad = 20;
echo $edad >= 18 ? "Mayor" : "Menor";
''', "Mayor")

leccion(6, "Condicionales: if, elseif y else", r'''
Un programa que siempre hace lo mismo sirve de poco. Con un condicional el programa decide: «si pasa esto, haz aquello; si no, haz lo otro». Es igual que en Python, con otra forma de escribirlo: la condición va entre paréntesis y el bloque entre llaves `{ }`.

```
<?php
$nota = (int) trim(fgets(STDIN));
if ($nota >= 18) {
    echo "Excelente\n";
} elseif ($nota >= 10) {
    echo "Aprobado\n";
} else {
    echo "Reprobado\n";
}
```

Si se escribe `15`, la salida es:

```
Aprobado
```

Paso a paso (con 15):
`$nota >= 18` es falso, así que se salta ese bloque
`elseif ($nota >= 10)` es verdadero, así que se ejecuta su bloque y se muestra `Aprobado`
El `else` ya no se mira: en cuanto un bloque se ejecuta, se salta el resto de la cadena

Las partes son: `if` (obligatorio, va primero), `elseif` (opcional, puedes poner varios; también se puede escribir `else if`) y `else` (opcional, va al final, sin condición). Siempre se ejecuta como máximo un bloque. Las condiciones se revisan de arriba hacia abajo, por eso el orden importa: si pusieras primero `$nota >= 10`, un 19 mostraría `Aprobado` y no `Excelente`.

Las condiciones usan los operadores de la lección anterior: `===`, `!==`, `<`, `>`, `<=`, `>=`, y para combinar `&&`, `||` y `!`. Por ejemplo `if ($edad >= 18 && $tieneDocumento)`.

Qué cuenta como «verdadero». Cuando una condición no es un `bool`, PHP la convierte. Son falsos: `false`, `0`, `0.0`, el texto vacío `""`, el texto `"0"` y `null`. Todo lo demás es verdadero:

```
var_dump((bool) 0, (bool) "", (bool) "0", (bool) null, (bool) "hola", (bool) -1);
```

Salida:

```
bool(false)
bool(false)
bool(false)
bool(false)
bool(true)
bool(true)
```

Sí, `-1` es verdadero y `"0"` es falso. Por eso, cuando quieras comparar con un valor concreto, escribe la comparación completa en vez de apoyarte en estas reglas.

El operador ternario es un `if`/`else` comprimido en una sola expresión: `condición ? valorSiVerdadero : valorSiFalso`.

```
$edad = 20;
echo $edad >= 18 ? "Mayor" : "Menor";
```

Salida:

```
Mayor
```

Úsalo solo para casos cortos; si hay que pensarlo dos veces, escribe un `if`.

Sobre las llaves: PHP permite omitirlas cuando el bloque tiene una sola instrucción, pero no lo hagas. Al agregar una segunda línea más tarde, solo la primera quedaría dentro del `if` y el error es difícil de ver.

Errores comunes:
Escribir `=` en lugar de `===`. PHP no se queja: guarda el valor y la condición es verdadera casi siempre.

```
$n = 3;
if ($n = 5) {
    echo "cinco\n";
}
echo $n;
```

Salida:

```
cinco
5
```

El `if` no preguntó si `$n` valía 5: le guardó el 5 (y por eso `$n` ya no es 3).
Poner `;` justo después del paréntesis: `if ($x > 3);` termina el `if` con un bloque vacío, y las llaves de abajo se ejecutan siempre.
Escribir `elif` (de Python) o `else if` sin llaves: en PHP es `elseif`.

Idea clave: `if`, `elseif` y `else` con la condición entre paréntesis y el bloque entre llaves; se ejecuta como máximo un bloque, de arriba hacia abajo.
''', [
 P("Si la persona escribe 12, ¿qué se imprime?", r'''
$nota = (int) trim(fgets(STDIN));
if ($nota >= 18) {
    echo "Excelente";
} elseif ($nota >= 10) {
    echo "Aprobado";
} else {
    echo "Reprobado";
}
''', "Aprobado", "Excelente", "Reprobado", entradas=["12"]),
 F("Muestra Mayor si la edad es 18 o más, y Menor en caso contrario.", r'''
$edad = (int) trim(fgets(STDIN));
if ($edad {{>=}} 18) {
    echo "Mayor";
} {{else}} {
    echo "Menor";
}
''', ["=>", "elif", "then"], "Mayor", entradas=["20"]),
 O("Ordena el programa: si el número es par muestra «par » y, en todos los casos, al final muestra «fin».", [
   r'$n = (int) trim(fgets(STDIN));', r'if ($n % 2 === 0) {', r'    echo "par ";',
   r'}', r'echo "fin";'], "par fin", entradas=["4"], mas=[(["3"], "fin")]),
 X("Este programa debería mostrar si el número es 10 o no, pero con el 7 dice «es diez». Arréglalo.", r'''
$n = (int) trim(fgets(STDIN));
if ($n = 10) {
    echo "es diez";
} else {
    echo "no es diez";
}
''', r'''
$n = (int) trim(fgets(STDIN));
if ($n === 10) {
    echo "es diez";
} else {
    echo "no es diez";
}
''', [(["10"], "es diez"), (["7"], "no es diez")],
   "Una sola igualdad guarda; para comparar hacen falta tres."),
 W("Reto: entrada del cine. Menores de 5 años no pagan (0); de 5 a 17 pagan 8; de 18 a 59 pagan 15; de 60 en adelante pagan 10. Lee la edad y muestra: Precio: N", [
   r'''
$edad = (int) trim(fgets(STDIN));
if ($edad < 5) {
    $precio = 0;
} elseif ($edad < 18) {
    $precio = 8;
} elseif ($edad < 60) {
    $precio = 15;
} else {
    $precio = 10;
}
echo "Precio: $precio";
''', r'''
$edad = (int) trim(fgets(STDIN));
if ($edad < 5) {
    echo "Precio: 0";
} elseif ($edad <= 17) {
    echo "Precio: 8";
} elseif ($edad <= 59) {
    echo "Precio: 15";
} else {
    echo "Precio: 10";
}
'''],
   [(["3"], "Precio: 0"), (["5"], "Precio: 8"), (["17"], "Precio: 8"), (["18"], "Precio: 15"),
    (["59"], "Precio: 15"), (["60"], "Precio: 10")],
   "Revisa las edades de menor a mayor y cuida los límites: 5, 18 y 60."),
], "`if`, `elseif`, `else` con paréntesis y llaves, el orden de evaluación, qué valores son «falsos», el operador ternario `? :` y el error de `=` en lugar de `===`.",
   "Comparaciones y operadores lógicos (lección 5), leer y convertir con `fgets`, `trim` y `(int)` (lección 4) y `echo` con variables (lecciones 1 a 3).")

# ---------------------------------------------------------------- 7
ej(r'''
<?php
$dia = (int) trim(fgets(STDIN));
switch ($dia) {
    case 1:
        echo "Lunes";
        break;
    case 2:
        echo "Martes";
        break;
    default:
        echo "Otro día";
}
''', "Otro día", entradas=["5"], etiqueta=False)
ej(r'''
$dia = (int) trim(fgets(STDIN));
switch ($dia) {
    case 1:
        echo "Lunes";
    case 2:
        echo "Martes";
        break;
    default:
        echo "Otro día";
}
''', "LunesMartes", entradas=["1"])
ej(r'''
$dia = (int) trim(fgets(STDIN));
$nombre = match ($dia) {
    1 => "Lunes",
    2 => "Martes",
    6, 7 => "Fin de semana",
    default => "Entre semana",
};
echo $nombre;
''', "Fin de semana", entradas=["7"])
ej(r'''
$n = (int) trim(fgets(STDIN));
echo match (true) {
    $n < 0 => "negativo",
    $n === 0 => "cero",
    default => "positivo",
};
''', "negativo", entradas=["-4"])
ej_error('''<?php
echo match (9) {
    1 => "uno",
    2 => "dos",
};''', "Fatal error: Uncaught UnhandledMatchError: Unhandled match case 9", etiqueta=False)
ej(r'''
$valor = "1";
echo match ($valor) {
    1 => "entero",
    "1" => "texto",
};
''', "texto")

leccion(7, "match y switch: elegir entre muchas opciones", r'''
Cuando comparas la misma variable con muchos valores, una cadena larga de `elseif` se vuelve incómoda. Para eso existen `switch` y, en PHP 8, el más moderno `match`.

`switch` es el clásico:

```
<?php
$dia = (int) trim(fgets(STDIN));
switch ($dia) {
    case 1:
        echo "Lunes";
        break;
    case 2:
        echo "Martes";
        break;
    default:
        echo "Otro día";
}
```

Con `5` la salida es `Otro día`. PHP compara `$dia` con cada `case`, de arriba hacia abajo; cuando uno coincide ejecuta desde ahí. El `default` es lo que pasa si ninguno coincide (como el `else`).

El detalle importante es `break`. Sin él, PHP sigue ejecutando los `case` de abajo aunque no coincidan (se llama «caída», fall-through):

```
switch ($dia) {
    case 1:
        echo "Lunes";
    case 2:
        echo "Martes";
        break;
    default:
        echo "Otro día";
}
```

Con `1`, la salida es `LunesMartes`: entró en el primer `case`, no encontró `break` y siguió con el segundo. Es la causa de errores más frecuente de `switch`. Además, `switch` compara con `==` (flexible), así que `"1"` y `1` se consideran iguales.

`match` (desde PHP 8.0) resuelve esos dos problemas: devuelve un valor, no necesita `break` y compara con `===` (estricto).

```
$dia = (int) trim(fgets(STDIN));
$nombre = match ($dia) {
    1 => "Lunes",
    2 => "Martes",
    6, 7 => "Fin de semana",
    default => "Entre semana",
};
echo $nombre;
```

Con `7` la salida es `Fin de semana`. Cada línea tiene la forma `valor => resultado`, y varios valores que den el mismo resultado se separan con coma (`6, 7`). Todo el `match` es una expresión: se puede guardar en una variable o mostrar directamente con `echo match (...) { ... };`. Fíjate en el `;` final después de la llave de cierre.

También sirve para rangos, usando `match (true)`: se queda con la primera línea cuya condición sea verdadera.

```
$n = (int) trim(fgets(STDIN));
echo match (true) {
    $n < 0 => "negativo",
    $n === 0 => "cero",
    default => "positivo",
};
```

Con `-4` la salida es `negativo`.

La comparación estricta del `match` se nota con tipos distintos:

```
$valor = "1";
echo match ($valor) {
    1 => "entero",
    "1" => "texto",
};
```

Salida: `texto`. El texto `"1"` no es igual (`===`) al entero `1`; con `switch` habría entrado en el primer `case`.

Cuándo usar cada uno: `match` casi siempre (es más corto y seguro). `switch` cuando cada opción ejecuta varias instrucciones y no solo calcula un valor, o cuando leas código antiguo.

Errores comunes:
Olvidar el `break` en un `switch` (cae al siguiente caso).
Un `match` sin `default` que recibe un valor que no está: no devuelve `null`, falla con `Fatal error: Uncaught UnhandledMatchError: Unhandled match case 9`. Es a propósito, para que no pase desapercibido: si el valor puede ser cualquiera, pon `default`.
Olvidar la coma o el `;` final: `match` usa `,` entre líneas y `;` al terminar.

Idea clave: `match` elige un valor entre varias opciones, sin `break` y con comparación estricta; `switch` ejecuta bloques y necesita `break`.
''', [
 P("¿Qué se imprime?", r'''
$n = 1;
switch ($n) {
    case 1:
        echo "A";
    case 2:
        echo "B";
        break;
    default:
        echo "C";
}
''', "AB", "A", "ABC"),
 F("Devuelve un mensaje según el color del semáforo.", r'''
$color = trim(fgets(STDIN));
$mensaje = {{match}} ($color) {
    "verde" {{=>}} "Avanza",
    "amarillo" => "Precaución",
    {{default}} => "Detente",
};
echo $mensaje;
''', ["switch", "case", "->"], "Avanza", entradas=["verde"]),
 O("Ordena el programa: lee un número y escribe el día con un switch.", [
   r'$d = (int) trim(fgets(STDIN));', r'switch ($d) {', r'    case 1:',
   r'        echo "Lunes";', r'        break;', r'}'], "Lunes", entradas=["1"], mas=[(["2"], "")]),
 X("Este programa debería mostrar solo Lunes cuando se escribe 1, pero muestra más. Arréglalo.", r'''
$d = (int) trim(fgets(STDIN));
switch ($d) {
    case 1:
        echo "Lunes";
    case 2:
        echo "Martes";
        break;
    default:
        echo "Otro día";
}
''', r'''
$d = (int) trim(fgets(STDIN));
switch ($d) {
    case 1:
        echo "Lunes";
        break;
    case 2:
        echo "Martes";
        break;
    default:
        echo "Otro día";
}
''', [(["1"], "Lunes"), (["2"], "Martes"), (["5"], "Otro día")],
   "Falta algo que detenga la caída al caso siguiente."),
 W("Reto: calculadora. Lee un número, una operación (+, -, * o /) y otro número, y muestra el resultado. Si se divide entre cero muestra: No se puede dividir entre cero. Si la operación no es una de las cuatro muestra: Operación inválida", [
   r'''
$a = (float) trim(fgets(STDIN));
$op = trim(fgets(STDIN));
$b = (float) trim(fgets(STDIN));
echo match ($op) {
    "+" => $a + $b,
    "-" => $a - $b,
    "*" => $a * $b,
    "/" => $b == 0 ? "No se puede dividir entre cero" : $a / $b,
    default => "Operación inválida",
};
''', r'''
$a = (float) trim(fgets(STDIN));
$op = trim(fgets(STDIN));
$b = (float) trim(fgets(STDIN));
switch ($op) {
    case "+":
        echo $a + $b;
        break;
    case "-":
        echo $a - $b;
        break;
    case "*":
        echo $a * $b;
        break;
    case "/":
        if ($b == 0) {
            echo "No se puede dividir entre cero";
        } else {
            echo $a / $b;
        }
        break;
    default:
        echo "Operación inválida";
}
'''],
   [(["8", "+", "2"], "10"), (["9", "/", "3"], "3"), (["7", "/", "2"], "3.5"),
    (["5", "/", "0"], "No se puede dividir entre cero"), (["4", "^", "2"], "Operación inválida"),
    (["6", "*", "1.5"], "9"), (["3", "-", "5"], "-2")],
   "Convierte los números con (float), lee la operación como texto y elige con match."),
], "`switch` con `case`, `default` y `break` (y la caída al caso siguiente), `match` como expresión con comparación estricta, `match (true)` para rangos y `UnhandledMatchError`.",
   "Condicionales y el ternario (lección 6), comparación `==` frente a `===` (lección 5) y lectura de datos (lección 4).")

# ---------------------------------------------------------------- 8
ej(r'''
<?php
$suma = 0;
$n = (int) trim(fgets(STDIN));
while ($n !== 0) {
    $suma += $n;
    $n = (int) trim(fgets(STDIN));
}
echo "Suma: $suma\n";
''', "Suma: 8", entradas=["5", "3", "0"], etiqueta=False)
ej(r'''
$i = 1;
while ($i < 3) {
    echo $i, " ";
    $i++;
}
echo "\n";
$i = 10;
do {
    echo "pasó por aquí\n";
    $i++;
} while ($i < 5);
''', "1 2\npasó por aquí")
ej(r'''
$n = (int) trim(fgets(STDIN));
$cuenta = 0;
do {
    $n = intdiv($n, 10);
    $cuenta++;
} while ($n > 0);
echo $cuenta;
''', "4", entradas=["1234"])

leccion(8, "Ciclos while y do-while", r'''
Un ciclo repite un bloque de código mientras una condición sea verdadera. Es la herramienta para no escribir lo mismo cien veces. El más simple es `while` («mientras»), que ya conoces de Python: cambian las llaves y los paréntesis.

```
<?php
$suma = 0;
$n = (int) trim(fgets(STDIN));
while ($n !== 0) {
    $suma += $n;
    $n = (int) trim(fgets(STDIN));
}
echo "Suma: $suma\n";
```

Este programa suma los números que escribe la persona hasta que escribe `0`. Con `5`, `3` y `0` la salida es:

```
Suma: 8
```

Paso a paso:
Antes del ciclo se prepara todo: `$suma` empieza en 0 y se lee el primer número
`while ($n !== 0)` pregunta antes de cada vuelta: ¿`$n` es distinto de 0?
Con 5 entra: suma 5 y lee el siguiente número (3)
Con 3 entra: suma 3, queda en 8, y lee el siguiente (0)
Con 0 la condición es falsa: el ciclo termina y se muestra `Suma: 8`

Ese `0` que indica «ya no hay más» se llama centinela. Fíjate en el patrón que se repite en casi todo ciclo `while`:
Algo se prepara antes (el valor inicial)
Una condición decide si se entra
Dentro del ciclo hay algo que cambia lo que la condición mira. Si no cambiara, el ciclo nunca terminaría (ciclo infinito)

Dos variables aparecen sin parar en estos ciclos: el contador (`$i++`, cuenta cuántas veces) y el acumulador (`$suma += $n`, va juntando un total).

`while` revisa la condición antes de la primera vuelta, así que puede no ejecutarse nunca. Si necesitas que el bloque se haga al menos una vez, usa `do-while`: revisa la condición al final.

```
$i = 1;
while ($i < 3) {
    echo $i, " ";
    $i++;
}
echo "\n";
$i = 10;
do {
    echo "pasó por aquí\n";
    $i++;
} while ($i < 5);
```

Salida:

```
1 2
pasó por aquí
```

El primer ciclo cuenta 1 y 2 (con `$i < 3`, el 3 ya no entra). El segundo tiene la condición falsa desde el inicio (`10 < 5`), y aun así el bloque se ejecutó una vez. Fíjate en el `;` después del `while (...)` del `do-while`: aquí sí va.

Un uso típico del `do-while` es contar los dígitos de un número: aun el 0 tiene un dígito, así que se divide y se cuenta al menos una vez.

```
$n = (int) trim(fgets(STDIN));
$cuenta = 0;
do {
    $n = intdiv($n, 10);
    $cuenta++;
} while ($n > 0);
echo $cuenta;
```

Con `1234` la salida es `4`: cada vuelta quita el último dígito (1234, 123, 12, 1, 0) y cuenta una.

Errores comunes:
Olvidar actualizar la variable de la condición: `while ($i < 3)` sin `$i++` no termina nunca. Si tu programa «se cuelga», revisa esto primero (en la consola se corta con Ctrl + C).
El error de «uno de más o de menos» (off-by-one): `$i < 3` cuenta 1 y 2, mientras que `$i <= 3` cuenta 1, 2 y 3. Decide primero cuál de los dos quieres.
Poner `;` justo después del `while (...)` de un `while` normal: `while ($i < 3);` repite un bloque vacío para siempre.

Idea clave: `while` repite mientras la condición sea verdadera y la revisa antes de cada vuelta; `do-while` la revisa al final y por eso siempre se ejecuta al menos una vez. Algo dentro del ciclo debe acercarlo a terminar.
''', [
 P("¿Qué se imprime?", r'''
$i = 1;
while ($i < 4) {
    echo $i;
    $i++;
}
''', "123", "1234", "12"),
 F("Haz una cuenta regresiva: 3 2 1.", r'''
$n = 3;
while ($n {{>}} 0) {
    echo $n, " ";
    $n{{--}};
}
''', ["<", "++", ">="], "3 2 1"),
 O("Ordena la cuenta regresiva: debe terminar con ¡Fin!", [
   r'$i = 3;', r'while ($i > 0) {', r'    echo $i;', r'    $i--;', r'}', r'echo "¡Fin!";'],
   "321¡Fin!"),
 X("Este programa debería mostrar 1 2 3 4 5, pero se detiene en 4. Arréglalo.", r'''
$i = 1;
while ($i < 5) {
    echo $i, " ";
    $i++;
}
''', r'''
$i = 1;
while ($i <= 5) {
    echo $i, " ";
    $i++;
}
''', [([], "1 2 3 4 5")], "Piensa si el 5 debe entrar al ciclo."),
 W("Reto: lee un número entero (0 o mayor) y muestra cuántos dígitos tiene. El 0 tiene 1 dígito.", [
   r'''
$n = (int) trim(fgets(STDIN));
$cuenta = 0;
do {
    $n = intdiv($n, 10);
    $cuenta++;
} while ($n > 0);
echo $cuenta;
''', r'''
$n = (int) trim(fgets(STDIN));
$cuenta = 1;
while ($n >= 10) {
    $n = intdiv($n, 10);
    $cuenta++;
}
echo $cuenta;
'''],
   [(["7"], "1"), (["1234"], "4"), (["0"], "1"), (["100000"], "6"), (["99"], "2")],
   "Quita el último dígito con intdiv($n, 10) y cuenta cada vez que lo hagas."),
], "`while` y `do-while`, el patrón preparar, condición y actualizar, contadores y acumuladores, el centinela, los ciclos infinitos y los errores de «uno de más o de menos».",
   "Condiciones con comparaciones y `&&`/`||` (lecciones 5 y 6), `intdiv` (lección 5) y lectura con `fgets` (lección 4).")

# ---------------------------------------------------------------- 9
ej(r'''
<?php
for ($i = 1; $i <= 5; $i++) {
    echo $i * 7, " ";
}
''', "7 14 21 28 35", etiqueta=False)
ej(r'''
for ($i = 1; $i <= 10; $i++) {
    if ($i % 2 === 0) {
        continue;
    }
    if ($i > 7) {
        break;
    }
    echo $i, " ";
}
''', "1 3 5 7")
ej(r'''
$n = (int) trim(fgets(STDIN));
$esPrimo = $n >= 2;
for ($i = 2; $i * $i <= $n; $i++) {
    if ($n % $i === 0) {
        $esPrimo = false;
        break;
    }
}
echo $esPrimo ? "primo" : "no primo";
''', "primo", entradas=["97"])

leccion(9, "El ciclo for, break y continue", r'''
Cuando sabes cuántas veces quieres repetir algo (o desde dónde y hasta dónde contar), `for` es más cómodo que `while`, porque junta en una sola línea las tres partes que en un `while` van separadas: el inicio, la condición y el cambio.

```
<?php
for ($i = 1; $i <= 5; $i++) {
    echo $i * 7, " ";
}
```

Salida:

```
7 14 21 28 35
```

Entre los paréntesis hay tres partes separadas por `;`:
`$i = 1` se ejecuta una vez, antes de empezar (el valor inicial)
`$i <= 5` se revisa antes de cada vuelta; mientras sea verdadera, se repite
`$i++` se ejecuta al final de cada vuelta (el cambio)

Es exactamente el mismo ciclo que escribirías con `while`:

```
$i = 1;
while ($i <= 5) {
    // lo que haga el cuerpo
    $i++;
}
```

Si vienes de Python, `for ($i = 1; $i <= 5; $i++)` equivale a `for i in range(1, 6)`. Observa que PHP necesita el 5 incluido (`<=`), mientras que `range` termina antes del último número.

Dos instrucciones permiten controlar un ciclo desde adentro:
`break` sale del ciclo completo, de inmediato.
`continue` salta lo que queda de esta vuelta y pasa a la siguiente.

```
for ($i = 1; $i <= 10; $i++) {
    if ($i % 2 === 0) {
        continue;
    }
    if ($i > 7) {
        break;
    }
    echo $i, " ";
}
```

Salida:

```
1 3 5 7
```

Paso a paso: con `$i` par (2, 4, 6…), `continue` salta el `echo` y pasa a la siguiente vuelta; por eso solo salen los impares. Cuando `$i` llega a 9 (impar y mayor que 7), `break` termina el ciclo. El 8 se saltó con `continue` y el 10 nunca se llegó a mirar.

Un uso muy común de `break` es buscar algo y parar en cuanto se encuentra. Por ejemplo, saber si un número es primo: se prueba dividirlo entre 2, 3, 4… y, si alguno lo divide exacto, ya no hace falta seguir.

```
$n = (int) trim(fgets(STDIN));
$esPrimo = $n >= 2;
for ($i = 2; $i * $i <= $n; $i++) {
    if ($n % $i === 0) {
        $esPrimo = false;
        break;
    }
}
echo $esPrimo ? "primo" : "no primo";
```

Con `97` la salida es `primo`. La variable `$esPrimo` funciona como una bandera: empieza en verdadero (si $n es 2 o más) y el ciclo la baja si encuentra un divisor. Basta probar hasta que `$i * $i` pase de `$n`, porque si un número tiene un divisor mayor, también tiene uno menor.

Cuál usar: `for` cuando cuentas (de 1 a N, de 10 a 0); `while` cuando repites hasta que algo pase (hasta que se escriba 0, hasta encontrar algo).

Errores comunes:
Equivocarse de `<` y `<=`: `for ($i = 1; $i < 5; ...)` llega hasta 4.
Separar las tres partes con comas en lugar de `;`.
Cambiar `$i` dentro del cuerpo sin querer, lo que altera cuántas vueltas se hacen.
Escribir `continue` antes de actualizar una variable en un `while`: salta también la actualización y el ciclo no termina (en `for` no pasa, porque el cambio está en la cabecera, otra ventaja).

Idea clave: `for` agrupa inicio, condición y cambio; `break` sale del ciclo y `continue` salta a la vuelta siguiente.
''', [
 P("¿Qué se imprime?", r'''
for ($i = 0; $i < 3; $i++) {
    echo $i;
}
''', "012", "123", "0123"),
 F("Muestra los cuadrados de 1 a 5.", r'''
for ($i = {{1}}; $i {{<=}} 5; $i{{++}}) {
    echo $i * $i, " ";
}
''', ["0", "<", "--"], "1 4 9 16 25"),
 O("Ordena el programa que suma los números del 1 al 4.", [
   r'$suma = 0;', r'for ($i = 1; $i <= 4; $i++) {', r'    $suma += $i;', r'}', r'echo $suma;'], "10"),
 X("Este programa debería mostrar los números del 1 al 10 salvo los múltiplos de 3, pero se detiene en el 2. Arréglalo.", r'''
for ($i = 1; $i <= 10; $i++) {
    if ($i % 3 === 0) {
        break;
    }
    echo $i, " ";
}
''', r'''
for ($i = 1; $i <= 10; $i++) {
    if ($i % 3 === 0) {
        continue;
    }
    echo $i, " ";
}
''', [([], "1 2 4 5 7 8 10")], "¿Quieres terminar todo el ciclo o solo saltar esa vuelta?"),
 W("Reto: lee un número y muestra primo si lo es, o no primo si no lo es. Recuerda que el 1 y los menores no son primos.", [
   r'''
$n = (int) trim(fgets(STDIN));
$esPrimo = $n >= 2;
for ($i = 2; $i * $i <= $n; $i++) {
    if ($n % $i === 0) {
        $esPrimo = false;
        break;
    }
}
echo $esPrimo ? "primo" : "no primo";
''', r'''
$n = (int) trim(fgets(STDIN));
$divisores = 0;
for ($i = 1; $i <= $n; $i++) {
    if ($n % $i === 0) {
        $divisores++;
    }
}
echo $divisores === 2 ? "primo" : "no primo";
'''],
   [(["2"], "primo"), (["9"], "no primo"), (["13"], "primo"), (["1"], "no primo"),
    (["25"], "no primo"), (["97"], "primo"), (["0"], "no primo")],
   "Prueba divisores con un for; si encuentras uno, ya no es primo."),
], "`for` (inicio, condición y cambio), equivalencia con `while` y con `range` de Python, `break`, `continue`, las banderas booleanas y la prueba de números primos.",
   "`while` y los patrones contador y acumulador (lección 8), el ternario (lección 6) y el resto `%` (lección 5).")

# ---------------------------------------------------------------- 10
ej(r'''
<?php
for ($fila = 1; $fila <= 3; $fila++) {
    for ($col = 1; $col <= 4; $col++) {
        echo $fila * $col, " ";
    }
    echo "\n";
}
''', "1 2 3 4\n2 4 6 8\n3 6 9 12", etiqueta=False)
ej(r'''
for ($i = 1; $i <= 4; $i++) {
    echo str_repeat("*", $i), "\n";
}
''', "*\n**\n***\n****")
ej(r'''
$n = (int) trim(fgets(STDIN));
$mayor = null;
for ($i = 0; $i < $n; $i++) {
    $x = (int) trim(fgets(STDIN));
    if ($mayor === null || $x > $mayor) {
        $mayor = $x;
    }
}
echo "Mayor: $mayor\n";
''', "Mayor: 9", entradas=["3", "4", "9", "2"])
ej(r'''
for ($a = 1; $a <= 5; $a++) {
    for ($b = 1; $b <= 5; $b++) {
        if ($a * $b === 12) {
            echo "$a x $b\n";
            break 2;
        }
    }
}
''', "3 x 4")
ej(r'''
$n = 30;
$cuenta = 0;
for ($i = 1; $i <= $n; $i++) {
    $x = $i;
    while ($x > 0) {
        if ($x % 10 === 7) {
            $cuenta++;
            break;
        }
        $x = intdiv($x, 10);
    }
}
echo $cuenta;
''', "3")

leccion(10, "Ciclos anidados y patrones comunes", r'''
Un ciclo puede contener otro ciclo. Piensa en un reloj: por cada vuelta de la aguja de las horas, la de los minutos da 60 vueltas más. Eso se llama ciclos anidados: el de adentro se ejecuta completo por cada vuelta del de afuera.

```
<?php
for ($fila = 1; $fila <= 3; $fila++) {
    for ($col = 1; $col <= 4; $col++) {
        echo $fila * $col, " ";
    }
    echo "\n";
}
```

Salida:

```
1 2 3 4
2 4 6 8
3 6 9 12
```

Paso a paso:
Empieza la fila 1: el ciclo de adentro recorre las columnas 1 a 4 y escribe 1, 2, 3, 4 (todo en la misma línea, porque `echo` no salta de línea)
Al terminar las columnas, `echo "\n"` baja de línea
Vuelve el ciclo de afuera: fila 2, y el de adentro empieza otra vez desde 1
Total: 3 filas × 4 columnas = 12 números

Para saber cuántas veces se ejecuta lo de adentro, multiplica las vueltas de cada ciclo (3 × 4 = 12). Cuando los ciclos son grandes, esa cuenta importa: anidar tres ciclos de 1000 vueltas son mil millones de pasos.

Muchos dibujos se resuelven con un solo ciclo y `str_repeat`, que repite un texto:

```
for ($i = 1; $i <= 4; $i++) {
    echo str_repeat("*", $i), "\n";
}
```

Salida:

```
*
**
***
****
```

Con el tiempo reconocerás patrones que se repiten en casi todos los programas, y los vamos a usar siempre:
Contador: una variable que sube de uno en uno cuando pasa algo (`$cuenta++`)
Acumulador: una variable que va juntando un total (`$suma += $x`)
Máximo o mínimo: una variable que guarda el mejor valor visto hasta ahora
Bandera: una variable `true` o `false` que recuerda si algo ocurrió (como `$esPrimo`)
Centinela: un valor especial que significa «terminé» (como el 0 de la lección 8)

Ejemplo del máximo: la primera línea dice cuántos números vienen, y después se leen uno por uno.

```
$n = (int) trim(fgets(STDIN));
$mayor = null;
for ($i = 0; $i < $n; $i++) {
    $x = (int) trim(fgets(STDIN));
    if ($mayor === null || $x > $mayor) {
        $mayor = $x;
    }
}
echo "Mayor: $mayor\n";
```

Con `3`, `4`, `9` y `2` la salida es `Mayor: 9`. Empezamos `$mayor` en `null` («todavía no vi ninguno») para que funcione también con números negativos: empezar en 0 daría un resultado equivocado si todos fueran negativos.

Un `break` solo sale del ciclo más interno. Para salir de los dos a la vez se escribe `break 2` (y `continue 2` salta a la vuelta siguiente del ciclo de afuera):

```
for ($a = 1; $a <= 5; $a++) {
    for ($b = 1; $b <= 5; $b++) {
        if ($a * $b === 12) {
            echo "$a x $b\n";
            break 2;
        }
    }
}
```

Salida: `3 x 4`. Con un solo `break` se saldría del ciclo de `$b`, pero el de `$a` seguiría y mostraría también `4 x 3`.

Errores comunes:
Usar la misma variable en los dos ciclos (`$i` y `$i`): el de adentro cambia el valor del de afuera y todo se descontrola. Usa nombres distintos (`$fila` y `$col`).
Poner el salto de línea `echo "\n"` dentro del ciclo de adentro, en lugar de después: cada número saldría en su propia línea.
Reiniciar el contador por error dentro del ciclo de afuera (o no reiniciarlo cuando sí hace falta): revisa dónde inicializas cada variable.

Idea clave: en ciclos anidados, el de adentro se repite completo por cada vuelta del de afuera; reconoce los patrones de contador, acumulador, máximo, bandera y centinela.
''', [
 P("¿Qué se imprime?", r'''
for ($i = 1; $i <= 2; $i++) {
    for ($j = 1; $j <= 3; $j++) {
        echo "*";
    }
    echo "\n";
}
''', "***\n***", "******", "**\n**\n**"),
 F("Dibuja un triángulo de # con tres filas.", r'''
for ($i = 1; $i <= 3; $i++) {
    echo {{str_repeat}}("#", {{$i}}), "\n";
}
''', ["strlen", "3", "$n"], "#\n##\n###"),
 O("Ordena el programa que lee tres números y muestra el mayor.", [
   r'$mayor = 0;', r'for ($i = 0; $i < 3; $i++) {', r'    $x = (int) trim(fgets(STDIN));',
   r'    if ($x > $mayor) { $mayor = $x; }', r'}', r'echo $mayor;'], "9", entradas=["4", "9", "2"]),
 X("Este programa debería mostrar una tabla de multiplicar de 3 filas y 3 columnas, pero todo sale en una sola línea. Arréglalo.", r'''
for ($i = 1; $i <= 3; $i++) {
    for ($j = 1; $j <= 3; $j++) {
        echo $i * $j, " ";
    }
}
''', r'''
for ($i = 1; $i <= 3; $i++) {
    for ($j = 1; $j <= 3; $j++) {
        echo $i * $j, " ";
    }
    echo "\n";
}
''', [([], "1 2 3\n2 4 6\n3 6 9")], "¿Cuándo hay que bajar de línea: después de cada número o después de cada fila?"),
 W("Reto: lee un número N y muestra cuántos números de 1 a N contienen al menos un dígito 7 (por ejemplo 7, 17, 70 o 77).", [
   r'''
$n = (int) trim(fgets(STDIN));
$cuenta = 0;
for ($i = 1; $i <= $n; $i++) {
    $x = $i;
    while ($x > 0) {
        if ($x % 10 === 7) {
            $cuenta++;
            break;
        }
        $x = intdiv($x, 10);
    }
}
echo $cuenta;
''', r'''
$n = (int) trim(fgets(STDIN));
$cuenta = 0;
for ($i = 1; $i <= $n; $i++) {
    $x = $i;
    $tiene = false;
    while ($x > 0) {
        if ($x % 10 == 7) {
            $tiene = true;
        }
        $x = intdiv($x, 10);
    }
    if ($tiene) {
        $cuenta++;
    }
}
echo $cuenta;
'''],
   [(["6"], "0"), (["10"], "1"), (["30"], "3"), (["100"], "19"), (["77"], "15")],
   "Un for recorre los números; dentro, un while mira cada dígito con % 10 e intdiv."),
], "Ciclos anidados (y cuántas veces se ejecuta el de adentro), dibujos con `str_repeat`, los patrones contador, acumulador, máximo, bandera y centinela, y `break 2`.",
   "`for` con `break` y `continue` (lección 9), `while` e `intdiv` (lección 8) y las condiciones con `&&` y `||` (lecciones 5 y 6).")
