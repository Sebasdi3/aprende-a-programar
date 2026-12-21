"""Bloque F — Archivos y JSON (lecciones 28 a 30)."""
from comun import *

# ---------------------------------------------------------------- 28
ej(r'''
<?php
file_put_contents("notas.txt", "Ana\nLuis\n");
file_put_contents("notas.txt", "Eva\n", FILE_APPEND);
echo file_get_contents("notas.txt");
$lineas = file("notas.txt", FILE_IGNORE_NEW_LINES | FILE_SKIP_EMPTY_LINES);
echo count($lineas), " ", $lineas[2], "\n";
echo file_put_contents("x.txt", "hola"), " ", filesize("x.txt"), "\n";
var_dump(file_exists("x.txt"));
unlink("x.txt");
var_dump(file_exists("x.txt"));
''', "Ana\nLuis\nEva\n3 Eva\n4 4\nbool(true)\nbool(false)", etiqueta=False)
ej(r'''
file_put_contents("n.txt", "Ana\nLuis\nEva\n");
$f = fopen("n.txt", "r");
while (($linea = fgets($f)) !== false) {
    echo strtoupper(trim($linea)), ",";
}
fclose($f);
echo "\n";
$f = fopen("log.txt", "a");
fwrite($f, "uno\n");
fwrite($f, "dos\n");
fclose($f);
$f = fopen("log.txt", "a");
fwrite($f, "tres\n");
fclose($f);
echo str_replace("\n", "|", file_get_contents("log.txt"));
''', "ANA,LUIS,EVA,\nuno|dos|tres|")
ej_error('''<?php
$t = file_get_contents("noexiste.txt");
var_dump($t);''', "Warning: file_get_contents(noexiste.txt): Failed to open stream: No such file or directory", etiqueta=False)

leccion(28, "Archivos de texto", r'''
Las variables viven mientras el programa corre: al terminar, todo desaparece. Para que los datos sobrevivan (una lista de tareas, un contador de visitas, un registro de lo ocurrido) hay que guardarlos en un archivo. PHP lo hace con pocas líneas.

Las tres funciones básicas, que bastan para casi todo:
`file_put_contents($archivo, $texto)` escribe un texto en un archivo (lo crea, y si existía, lo reemplaza); devuelve cuántos bytes escribió
`file_put_contents($archivo, $texto, FILE_APPEND)` agrega el texto al final, sin borrar lo que había
`file_get_contents($archivo)` lee todo el archivo como un texto

```
<?php
file_put_contents("notas.txt", "Ana\nLuis\n");
file_put_contents("notas.txt", "Eva\n", FILE_APPEND);
echo file_get_contents("notas.txt");
$lineas = file("notas.txt", FILE_IGNORE_NEW_LINES | FILE_SKIP_EMPTY_LINES);
echo count($lineas), " ", $lineas[2], "\n";
```

Salida:

```
Ana
Luis
Eva
3 Eva
```

Paso a paso:
La primera línea crea `notas.txt` con dos nombres (cada uno termina en `\n`, para que queden en líneas separadas)
La segunda agrega un tercer nombre al final (sin `FILE_APPEND` habría reemplazado todo)
`file_get_contents` devuelve los tres nombres, y `echo` los muestra
`file($archivo, banderas)` lee el archivo y devuelve un arreglo con una línea por elemento. Las banderas `FILE_IGNORE_NEW_LINES` (quita el `\n` del final de cada línea) y `FILE_SKIP_EMPTY_LINES` (descarta las vacías) casi siempre se usan juntas, unidas con `|`

Otras funciones útiles: `file_exists($ruta)` dice si algo existe, `filesize($archivo)` da su tamaño en bytes y `unlink($archivo)` lo borra:

```
echo file_put_contents("x.txt", "hola"), " ", filesize("x.txt"), "\n";
var_dump(file_exists("x.txt"));
unlink("x.txt");
var_dump(file_exists("x.txt"));
```

Salida:

```
4 4
bool(true)
bool(false)
```

Leer o escribir línea por línea. Cuando el archivo es enorme no conviene cargarlo entero en la memoria. Entonces se abre con `fopen($archivo, $modo)`, se trabaja y se cierra con `fclose`. Los modos más comunes: `"r"` leer, `"w"` escribir (borra lo que había), `"a"` agregar al final.

```
$f = fopen("n.txt", "r");
while (($linea = fgets($f)) !== false) {
    echo strtoupper(trim($linea)), ",";
}
fclose($f);
```

Con las líneas `Ana`, `Luis` y `Eva`, muestra `ANA,LUIS,EVA,`. `fgets` lee una línea (con su `\n`, por eso el `trim`) y devuelve `false` cuando se acaba el archivo. Es exactamente lo mismo que `fgets(STDIN)`: la entrada del teclado también es un «archivo» que se lee línea por línea. Para escribir, se usa `fwrite($f, "texto")`. Al abrir con `"a"` varias veces, lo nuevo se suma al final:

```
$f = fopen("log.txt", "a");
fwrite($f, "uno\n");
fwrite($f, "dos\n");
fclose($f);
```

Rutas. Un nombre como `"notas.txt"` se busca en la carpeta desde donde se ejecuta el programa, que puede cambiar. Para apuntar siempre a la carpeta donde está el archivo PHP se usa la constante `__DIR__`: `__DIR__ . "/notas.txt"`. En el servidor web esto evita muchos errores de «no encuentro el archivo».

Qué puede salir mal. Los archivos fallan por motivos ajenos al programa (no existe, no hay permiso, el disco está lleno), así que las funciones avisan con un `Warning` y devuelven `false`:

```
$t = file_get_contents("noexiste.txt");
var_dump($t);
```

Muestra `Warning: file_get_contents(noexiste.txt): Failed to open stream: No such file or directory` y luego `bool(false)`. Antes de leer, comprueba con `file_exists`, o revisa si el resultado es `false`.

Errores comunes:
Abrir con `"w"` cuando querías agregar: borra todo el contenido anterior.
Olvidar el `\n` al final de cada línea que escribes: todo queda en una sola línea.
Olvidar `fclose` en el modo de líneas (se cierra solo al terminar el programa, pero es mala costumbre).
Comparar `fgets(...) != false` en lugar de `!== false`: una línea que fuera `"0"` se tomaría por falsa y cortaría el ciclo.
Dejar archivos de datos dentro de una carpeta pública del servidor web: cualquiera podría descargarlos.

Idea clave: `file_put_contents` escribe (o agrega con `FILE_APPEND`), `file_get_contents` y `file` leen, `fopen`/`fgets`/`fwrite` trabajan línea por línea, y hay que prever que el archivo puede no existir.
''', [
 P("¿Qué se imprime?", r'''
file_put_contents("a.txt", "uno\n");
file_put_contents("a.txt", "dos\n", FILE_APPEND);
echo count(file("a.txt"));
''', "2", "1", "0"),
 F("Agrega una línea al final del archivo sin borrar lo anterior.", r'''
file_put_contents("lista.txt", "pan\n");
file_put_contents("lista.txt", "leche\n", {{FILE_APPEND}});
echo {{file_get_contents}}("lista.txt");
''', ["LOCK_EX", "file_put_contents", "fopen"], "pan\nleche"),
 O("Ordena el programa: crea el archivo con «uno», agrega «dos» y muestra el contenido.", [
   r'file_put_contents("a.txt", "uno\n");', r'file_put_contents("a.txt", "dos\n", FILE_APPEND);',
   r'echo file_get_contents("a.txt");'], "uno\ndos"),
 X("Este programa debería guardar las dos líneas a y b, pero el archivo solo tiene b. Arréglalo.", r'''
$f = fopen("log.txt", "w");
fwrite($f, "a\n");
fclose($f);
$f = fopen("log.txt", "w");
fwrite($f, "b\n");
fclose($f);
echo file_get_contents("log.txt");
''', r'''
$f = fopen("log.txt", "w");
fwrite($f, "a\n");
fclose($f);
$f = fopen("log.txt", "a");
fwrite($f, "b\n");
fclose($f);
echo file_get_contents("log.txt");
''', [([], "a\nb")], "El modo «w» borra lo que había; hay otro modo que agrega al final."),
 W("Reto: lee N y luego N nombres. Guárdalos en un archivo (uno por línea), léelos de vuelta del archivo y muestra cuántos hay y cuál es el más largo (si hay empate, el primero), así: 3 Eva", [
   r'''
$n = (int) trim(fgets(STDIN));
$texto = "";
for ($i = 0; $i < $n; $i++) {
    $texto .= trim(fgets(STDIN)) . "\n";
}
file_put_contents("nombres.txt", $texto);
$nombres = file("nombres.txt", FILE_IGNORE_NEW_LINES | FILE_SKIP_EMPTY_LINES);
$masLargo = $nombres[0];
foreach ($nombres as $nombre) {
    if (strlen($nombre) > strlen($masLargo)) {
        $masLargo = $nombre;
    }
}
echo count($nombres), " ", $masLargo;
'''],
   [(["3", "Ana", "Luis", "Eva"], "3 Luis"), (["1", "Sol"], "1 Sol"), (["2", "Ana", "Eva"], "2 Ana")],
   "Escribe con file_put_contents, lee con file y recorre las líneas buscando la de mayor strlen."),
], "`file_put_contents` (con `FILE_APPEND`), `file_get_contents`, `file` con `FILE_IGNORE_NEW_LINES`, `file_exists`, `filesize`, `unlink`, `fopen`/`fgets`/`fwrite`/`fclose` y sus modos, `__DIR__` y el aviso `Failed to open stream`.",
   "Leer con `fgets(STDIN)` (lección 4), `while` (lección 8), arreglos y `count` (lección 11) y la comparación estricta `!== false` (lecciones 15 y 24).")

# ---------------------------------------------------------------- 29
ej(r'''
<?php
$persona = ["nombre" => "Ana", "edad" => 20, "activa" => true, "notas" => [15, 18], "apodo" => null, "altura" => 1.65];
echo json_encode($persona), "\n";
echo json_encode(["a", "b"]), json_encode([]), json_encode(new stdClass), json_encode([1 => "x"]), "\n";
$c = ["ciudad" => "Lima/Perú ñ"];
echo json_encode($c), "\n";
echo json_encode($c, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES), "\n";
echo json_encode(["a" => 1, "b" => [1, 2]], JSON_PRETTY_PRINT), "\n";
''', '{"nombre":"Ana","edad":20,"activa":true,"notas":[15,18],"apodo":null,"altura":1.65}\n["a","b"][]{}{"1":"x"}\n{"ciudad":"Lima\\/Per\\u00fa \\u00f1"}\n{"ciudad":"Lima/Perú ñ"}\n{\n    "a": 1,\n    "b": [\n        1,\n        2\n    ]\n}', etiqueta=False)
ej(r'''
$datos = json_decode('{"nombre":"Luis","edad":30,"notas":[1,2],"dir":{"ciudad":"Cusco"}}', true);
echo $datos["nombre"], $datos["notas"][1], $datos["dir"]["ciudad"], "\n";
$obj = json_decode('{"nombre":"Luis","dir":{"ciudad":"Cusco"}}');
echo $obj->nombre, " ", $obj->dir->ciudad, "\n";
var_dump(json_decode("[1,2,3]"), json_decode("5"), json_decode("true"));
var_dump(json_decode("{mal"));
echo json_last_error_msg(), "\n";
json_decode("[1]");
echo json_last_error_msg(), "\n";
file_put_contents("tareas.json", json_encode([["id" => 1, "hecha" => false]]));
$tareas = json_decode(file_get_contents("tareas.json"), true);
$tareas[] = ["id" => 2, "hecha" => true];
file_put_contents("tareas.json", json_encode($tareas));
echo file_get_contents("tareas.json");
''', 'Luis2Cusco\nLuis Cusco\narray(3) {\n  [0]=>\n  int(1)\n  [1]=>\n  int(2)\n  [2]=>\n  int(3)\n}\nint(5)\nbool(true)\nNULL\nSyntax error\nNo error\n[{"id":1,"hecha":false},{"id":2,"hecha":true}]')

leccion(29, "JSON", r'''
JSON (JavaScript Object Notation) es el formato de texto que usan casi todas las aplicaciones y servicios web para intercambiar datos: una API de clima, una app móvil que habla con su servidor, un archivo de configuración. Es parecido a los arreglos de PHP, pero escrito como texto, de modo que se pueda enviar por internet o guardar en un archivo.

Se ve así: `{"nombre":"Ana","edad":20,"notas":[15,18]}`. Las llaves `{ }` encierran un objeto (como un arreglo asociativo), los corchetes `[ ]` una lista, los textos van con comillas dobles y los valores pueden ser números, textos, `true`, `false` y `null`.

`json_encode($valor)` convierte un arreglo de PHP en un texto JSON. `json_decode($texto, true)` hace lo contrario:

```
<?php
$persona = ["nombre" => "Ana", "edad" => 20, "activa" => true, "notas" => [15, 18], "apodo" => null, "altura" => 1.65];
echo json_encode($persona), "\n";
echo json_encode(["a", "b"]), json_encode([]), json_encode(new stdClass), json_encode([1 => "x"]), "\n";
```

Salida:

```
{"nombre":"Ana","edad":20,"activa":true,"notas":[15,18],"apodo":null,"altura":1.65}
["a","b"][]{}{"1":"x"}
```

Observa cómo PHP decide entre lista y objeto: un arreglo con índices 0, 1, 2… seguidos se convierte en lista `[ ]`; uno con claves de texto, o con números que no empiezan en 0 o tienen huecos, se convierte en objeto `{ }`. `json_encode(["a", "b"])` da la lista `["a","b"]`. Un arreglo vacío es `[]` (para obtener un objeto vacío `{}` se necesita `new stdClass`).

Tildes, la ñ y las barras. Por defecto `json_encode` convierte las letras no ASCII en secuencias `\uXXXX` y escapa las barras (`\/`). Es válido, pero ilegible. Dos banderas lo arreglan:

```
$c = ["ciudad" => "Lima/Perú ñ"];
echo json_encode($c), "\n";
echo json_encode($c, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES), "\n";
echo json_encode(["a" => 1, "b" => [1, 2]], JSON_PRETTY_PRINT), "\n";
```

Salida:

```
{"ciudad":"Lima\/Per\u00fa \u00f1"}
{"ciudad":"Lima/Perú ñ"}
{
    "a": 1,
    "b": [
        1,
        2
    ]
}
```

`JSON_PRETTY_PRINT` agrega sangría para que un humano lo lea (útil en archivos de configuración; para enviar datos por internet es mejor sin él, porque ocupa menos).

Leer JSON. `json_decode($texto, true)` con el segundo argumento `true` devuelve arreglos asociativos, que es lo que manejas con soltura:

```
$datos = json_decode('{"nombre":"Luis","edad":30,"notas":[1,2],"dir":{"ciudad":"Cusco"}}', true);
echo $datos["nombre"], $datos["notas"][1], $datos["dir"]["ciudad"], "\n";
```

Salida: `Luis2Cusco`. Sin el `true`, devuelve objetos (se leen con flechas: `$obj->nombre`, `$obj->dir->ciudad`, que verás en la lección 39). En este curso usaremos casi siempre `true`.

Cuando el texto está mal formado, `json_decode` no lanza error: devuelve `null`. Para saber qué pasó se usa `json_last_error_msg()`:

```
var_dump(json_decode("{mal"));
echo json_last_error_msg(), "\n";
```

Salida: `NULL` y luego `Syntax error`. Cuidado: `null` también es un JSON válido (`json_decode("null")` da `null` sin error), así que para distinguir hay que mirar `json_last_error_msg()`: dice `No error` cuando todo salió bien.

Guardar y recuperar datos. Con lo que ya sabes se puede hacer una mini base de datos en un archivo: leer, modificar y volver a guardar:

```
file_put_contents("tareas.json", json_encode([["id" => 1, "hecha" => false]]));
$tareas = json_decode(file_get_contents("tareas.json"), true);
$tareas[] = ["id" => 2, "hecha" => true];
file_put_contents("tareas.json", json_encode($tareas));
echo file_get_contents("tareas.json");
```

Salida: `[{"id":1,"hecha":false},{"id":2,"hecha":true}]`. (Para datos importantes se usa una base de datos de verdad, como verás desde la lección 52: dos personas escribiendo a la vez en el mismo archivo pueden pisarse.)

Errores comunes:
Usar comillas simples en un JSON escrito a mano: `{'a': 1}` no es válido; JSON solo admite comillas dobles.
Olvidar el `true` en `json_decode` y luego usar `$datos["nombre"]` sobre un objeto (da error).
Esperar que los números salgan como números cuando venían entre comillas (`"20"` queda como texto).
Perder las tildes al guardar con `json_encode` sin `JSON_UNESCAPED_UNICODE`: no se pierden, pero quedan escapadas.
No revisar si `json_decode` devolvió `null` antes de usar el resultado.

Idea clave: `json_encode` convierte arreglos en texto JSON y `json_decode($t, true)` lo devuelve a arreglos; `JSON_UNESCAPED_UNICODE` y `JSON_PRETTY_PRINT` mejoran la lectura, y un `null` puede significar un JSON inválido.
''', [
 P("¿Qué se imprime?", r'''
echo json_encode(["a" => 1, "b" => [true, null]]);
''', '{"a":1,"b":[true,null]}', '{"a":1,"b":{true,null}}', '["a":1,"b":[true,null]]'),
 F("Convierte el texto JSON en un arreglo y muestra el nombre.", r'''
$json = '{"nombre":"Eva","edad":25}';
$datos = {{json_decode}}($json, {{true}});
echo $datos[{{"nombre"}}];
''', ["json_encode", "false", "nombre"], "Eva"),
 O("Ordena el programa: crea la lista, conviértela a JSON, léela de vuelta y muestra el segundo elemento.", [
   r'$lista = ["rojo", "verde", "azul"];', r'$json = json_encode($lista);',
   r'$otra = json_decode($json, true);', r'echo $otra[1];'], "verde"),
 X("Este programa debería mostrar el nombre del JSON, pero da un error al usarlo como arreglo. Arréglalo.", r'''
$json = '{"nombre":"Sol"}';
$datos = json_decode($json);
echo $datos["nombre"];
''', r'''
$json = '{"nombre":"Sol"}';
$datos = json_decode($json, true);
echo $datos["nombre"];
''', [([], "Sol")], "Sin el segundo argumento, json_decode devuelve objetos y no arreglos."),
 W("Reto: lee N y luego N líneas con el formato nombre edad. Muestra la lista como JSON: un arreglo de objetos con las claves nombre (texto) y edad (número), en una sola línea y sin escapar las tildes.", [
   r'''
$n = (int) trim(fgets(STDIN));
$personas = [];
for ($i = 0; $i < $n; $i++) {
    [$nombre, $edad] = explode(" ", trim(fgets(STDIN)));
    $personas[] = ["nombre" => $nombre, "edad" => (int) $edad];
}
echo json_encode($personas, JSON_UNESCAPED_UNICODE);
'''],
   [(["2", "Ana 20", "Luis 31"], '[{"nombre":"Ana","edad":20},{"nombre":"Luis","edad":31}]'),
    (["1", "José 5"], '[{"nombre":"José","edad":5}]'), (["0"], "[]")],
   "Convierte la edad con (int) para que salga como número y no como texto."),
], "Qué es JSON, `json_encode` y `json_decode` (con y sin `true`), cuándo sale lista y cuándo objeto, `JSON_UNESCAPED_UNICODE`, `JSON_UNESCAPED_SLASHES`, `JSON_PRETTY_PRINT`, `json_last_error_msg` y guardar datos en un archivo `.json`.",
   "Arreglos asociativos y de arreglos (lecciones 13 y 14), archivos de texto (lección 28) y leer listas de registros con `explode` (lección 14).")

# ---------------------------------------------------------------- 30
ej(r'''
<?php
$filas = [["nombre", "edad"], ["Ana", 20], ["Luis, el grande", 30]];
$f = fopen("datos.csv", "w");
foreach ($filas as $fila) {
    fputcsv($f, $fila);
}
fclose($f);
echo file_get_contents("datos.csv");
$f = fopen("datos.csv", "r");
$cabecera = fgetcsv($f);
while (($fila = fgetcsv($f)) !== false) {
    $registro = array_combine($cabecera, $fila);
    echo $registro["nombre"], "=", $registro["edad"], ";";
}
fclose($f);
echo "\n", count(str_getcsv('a,"b,c",d')), " ", count(explode(",", 'a,"b,c",d')), "\n";
''', 'nombre,edad\nAna,20\n"Luis, el grande",30\nAna=20;Luis, el grande=30;\n3 4', etiqueta=False)
ej(r'''
mkdir("carpeta");
file_put_contents("carpeta/a.txt", "1");
file_put_contents("carpeta/b.txt", "22");
file_put_contents("carpeta/nota.md", "x");
echo implode(",", scandir("carpeta")), "\n";
echo implode(",", array_diff(scandir("carpeta"), [".", ".."])), "\n";
echo implode(",", array_map("basename", glob("carpeta/*.txt"))), "\n";
var_dump(is_dir("carpeta"), is_file("carpeta"), is_file("carpeta/a.txt"));
echo basename("/x/y/foto.png"), " ", dirname("/x/y/foto.png"), " ", pathinfo("/x/y/foto.png", PATHINFO_EXTENSION), " ", pathinfo("foto.png", PATHINFO_FILENAME), "\n";
rename("carpeta/a.txt", "carpeta/z.txt");
copy("carpeta/b.txt", "carpeta/c.txt");
echo implode(",", array_diff(scandir("carpeta"), [".", ".."])), "\n";
foreach (glob("carpeta/*") as $archivo) {
    unlink($archivo);
}
rmdir("carpeta");
var_dump(file_exists("carpeta"));
''', ".,..,a.txt,b.txt,nota.md\na.txt,b.txt,nota.md\na.txt,b.txt\nbool(true)\nbool(false)\nbool(true)\nfoto.png /x/y png foto\nb.txt,c.txt,nota.md,z.txt\nbool(false)")

leccion(30, "CSV y carpetas", r'''
JSON es ideal para datos con estructura. Pero hay otro formato mucho más antiguo y todavía muy usado: el CSV (valores separados por comas), el que producen Excel y Google Sheets al exportar una tabla. Cada línea es una fila y cada valor se separa con una coma:

```
nombre,edad
Ana,20
"Luis, el grande",30
```

Fíjate en la última línea: el nombre contiene una coma, así que va entre comillas. Esa es la razón por la que no se debe leer un CSV con `explode(",", $linea)`: partiría ese nombre en dos. PHP tiene funciones que entienden las comillas.

`fputcsv($archivo, $fila)` escribe una fila (agrega comillas cuando hace falta) y `fgetcsv($archivo)` lee la siguiente y la devuelve como arreglo (o `false` si ya no hay más):

```
<?php
$filas = [["nombre", "edad"], ["Ana", 20], ["Luis, el grande", 30]];
$f = fopen("datos.csv", "w");
foreach ($filas as $fila) {
    fputcsv($f, $fila);
}
fclose($f);
echo file_get_contents("datos.csv");
$f = fopen("datos.csv", "r");
$cabecera = fgetcsv($f);
while (($fila = fgetcsv($f)) !== false) {
    $registro = array_combine($cabecera, $fila);
    echo $registro["nombre"], "=", $registro["edad"], ";";
}
fclose($f);
```

Salida:

```
nombre,edad
Ana,20
"Luis, el grande",30
Ana=20;Luis, el grande=30;
```

Paso a paso: la primera fila leída es la cabecera (`["nombre", "edad"]`). Por cada fila siguiente, `array_combine($cabecera, $fila)` arma un arreglo asociativo usando la cabecera como claves (`["nombre" => "Ana", "edad" => "20"]`). Así recorres la tabla como una lista de registros, igual que en la lección 14. Un detalle: todo lo que sale de un CSV es texto, aun los números; convierte con `(int)` o `(float)` antes de calcular.

Para un texto que ya tienes en memoria (una línea que leíste), existe `str_getcsv($linea)`. Compara con `explode`:

```
echo count(str_getcsv('a,"b,c",d')), " ", count(explode(",", 'a,"b,c",d')), "\n";
```

Salida: `3 4`. `str_getcsv` entiende que `"b,c"` es un solo valor; `explode` lo parte en dos. Otro separador distinto de la coma (el punto y coma es común cuando el Excel está en español) se indica con un argumento: `str_getcsv($linea, ";")`.

Carpetas. Un programa que maneja archivos casi siempre necesita también moverse entre carpetas:

```
mkdir("carpeta");
file_put_contents("carpeta/a.txt", "1");
file_put_contents("carpeta/b.txt", "22");
file_put_contents("carpeta/nota.md", "x");
echo implode(",", scandir("carpeta")), "\n";
echo implode(",", array_diff(scandir("carpeta"), [".", ".."])), "\n";
echo implode(",", array_map("basename", glob("carpeta/*.txt"))), "\n";
```

Salida:

```
.,..,a.txt,b.txt,nota.md
a.txt,b.txt,nota.md
a.txt,b.txt
```

`mkdir` crea una carpeta. `scandir` lista lo que hay dentro (siempre incluye `.` y `..`, la carpeta actual y la de arriba; se quitan con `array_diff`). `glob("carpeta/*.txt")` busca por patrón (`*` es «cualquier cosa») y devuelve las rutas completas. `basename` se queda solo con el nombre.

Preguntar y manipular rutas:

```
var_dump(is_dir("carpeta"), is_file("carpeta"), is_file("carpeta/a.txt"));
echo basename("/x/y/foto.png"), " ", dirname("/x/y/foto.png"), " ", pathinfo("/x/y/foto.png", PATHINFO_EXTENSION), " ", pathinfo("foto.png", PATHINFO_FILENAME), "\n";
```

Salida:

```
bool(true)
bool(false)
bool(true)
foto.png /x/y png foto
```

`is_dir` e `is_file` distinguen carpetas de archivos. `basename` da el nombre con extensión, `dirname` la carpeta que lo contiene y `pathinfo` separa extensión (`PATHINFO_EXTENSION`) y nombre sin extensión (`PATHINFO_FILENAME`). Para renombrar o mover se usa `rename($viejo, $nuevo)`, para duplicar `copy($origen, $destino)`, y para borrar `unlink` (archivos) y `rmdir` (carpetas, que deben estar vacías).

Errores comunes:
Leer un CSV con `explode(",")` cuando algún valor puede contener comas.
Olvidar que `fgetcsv` entrega textos y sumar sin convertir (aunque PHP convierte solo, comparar con `===` fallaría).
Intentar `rmdir` en una carpeta con archivos dentro: falla con un `Warning`. Hay que borrar primero su contenido.
Procesar `scandir` sin quitar `.` y `..`: el ciclo trata de abrirlos como archivos.
Construir rutas pegando textos a mano con barras equivocadas: usa `__DIR__ . "/carpeta/archivo.txt"`.
Aceptar nombres de archivo escritos por un usuario sin comprobar: alguien podría escribir `../../clave.txt` para salir de la carpeta (lo veremos en la lección de seguridad).

Idea clave: usa `fputcsv`, `fgetcsv` y `str_getcsv` (no `explode`) para CSV, `array_combine` para convertir filas en registros, y `scandir`, `glob`, `mkdir`, `rename`, `copy` y `unlink` para manejar carpetas.
''', [
 P("¿Qué se imprime?", r'''
echo count(str_getcsv('x,"y,z",w')), " ", count(explode(",", 'x,"y,z",w'));
''', "3 4", "4 4", "3 3"),
 F("Convierte cada fila del CSV en un registro con la cabecera como claves.", r'''
$cabecera = ["producto", "precio"];
$fila = ["Pan", "1.5"];
$registro = {{array_combine}}($cabecera, {{$fila}});
echo $registro["{{precio}}"];
''', ["array_merge", "$registro", "producto"], "1.5"),
 O("Ordena el programa: crea una carpeta, guarda un archivo y muestra su nombre con el comando que lista la carpeta.", [
   r'mkdir("docs");', r'file_put_contents("docs/uno.txt", "hola");',
   r'$lista = array_diff(scandir("docs"), [".", ".."]);', r'echo implode(",", $lista);'], "uno.txt"),
 X("Este programa debería leer la línea CSV y mostrar el nombre completo (Luis, el grande), pero lo parte. Arréglalo.", r'''
$linea = '"Luis, el grande",30';
$partes = explode(",", $linea);
echo $partes[0];
''', r'''
$linea = '"Luis, el grande",30';
$partes = str_getcsv($linea);
echo $partes[0];
''', [([], "Luis, el grande")], "Hay una función que entiende las comillas de un CSV."),
 W("Reto: lee líneas de entrada hasta el final, con el formato categoria,monto (la primera línea es la cabecera). Muestra el total de cada categoría, en el orden en que aparecen por primera vez, con el formato categoria: total.", [
   r'''
$totales = [];
fgets(STDIN);
while (($linea = fgets(STDIN)) !== false) {
    [$categoria, $monto] = str_getcsv(trim($linea));
    $totales[$categoria] = ($totales[$categoria] ?? 0) + (float) $monto;
}
foreach ($totales as $categoria => $total) {
    echo "$categoria: $total\n";
}
''', r'''
$lineas = file("php://stdin", FILE_IGNORE_NEW_LINES | FILE_SKIP_EMPTY_LINES);
array_shift($lineas);
$totales = [];
foreach ($lineas as $linea) {
    $fila = str_getcsv($linea);
    $totales[$fila[0]] = ($totales[$fila[0]] ?? 0) + $fila[1];
}
foreach ($totales as $c => $t) {
    echo "$c: $t\n";
}
'''],
   [(["categoria,monto", "comida,10", "ocio,5", "comida,2.5"], "comida: 12.5\nocio: 5"),
    (["categoria,monto", "a,1"], "a: 1"), (["categoria,monto", "x,3", "y,4", "x,7"], "x: 10\ny: 4")],
   "Salta la cabecera y lee con fgets hasta que devuelva false; acumula con un arreglo asociativo."),
], "El formato CSV y sus comillas, `fputcsv`, `fgetcsv`, `str_getcsv`, `array_combine`, y manejo de carpetas y rutas con `mkdir`, `scandir`, `glob`, `is_dir`, `is_file`, `basename`, `dirname`, `pathinfo`, `rename`, `copy`, `unlink` y `rmdir`.",
   "Archivos de texto y `fopen`/`fgets` (lección 28), JSON y arreglos de registros (lecciones 14 y 29) y arreglos asociativos para sumar por categoría (lección 13).")
