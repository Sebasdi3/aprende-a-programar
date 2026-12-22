"""Bloque I — Organización del código (lecciones 49 a 51).

Aquí se verifica con herramientas reales: Composer (sin red, con un paquete local) y PHPUnit 9.6."""
from comun import *


def contiene(salida, *fragmentos):
    for f in fragmentos:
        assert f in salida, (f, salida)


# ---------------------------------------------------------------- 49
ARCH49 = {
    "src/Modelo/Usuario.php": '''<?php

namespace App\\Modelo;

class Usuario
{
    public function __construct(public string $nombre)
    {
    }
}
''',
    "src/Servicio/Saludo.php": '''<?php

namespace App\\Servicio;

use App\\Modelo\\Usuario;

class Saludo
{
    public function para(Usuario $u): string
    {
        return "Hola, " . $u->nombre;
    }
}
''',
}
INDEX49 = r'''<?php

use App\Modelo\Usuario;
use App\Servicio\Saludo;

spl_autoload_register(function (string $clase): void {
    $prefijo = "App\\";
    if (!str_starts_with($clase, $prefijo)) {
        return;
    }
    $ruta = __DIR__ . "/src/" . str_replace("\\", "/", substr($clase, strlen($prefijo))) . ".php";
    if (is_file($ruta)) {
        require $ruta;
    }
});

echo (new Saludo())->para(new Usuario("Ana")), "\n";
echo Usuario::class, "\n";
'''
ej(INDEX49, "Hola, Ana\nApp\\Modelo\\Usuario", archivos=ARCH49, etiqueta=False)
ej(r'''
namespace App\Util {
    function doble(int $n): int
    {
        return $n * 2;
    }

    const VERSION = "1.0";

    class Reloj
    {
        public function año(): string
        {
            return (new \DateTime("2026-01-01"))->format("Y") . " " . __NAMESPACE__;
        }
    }
}

namespace {
    use App\Util\Reloj;
    use function App\Util\doble;
    use const App\Util\VERSION;
    use App\Util\Reloj as R;

    echo doble(4), " ", VERSION, " ", (new Reloj())->año(), " ", get_class(new R()), " ", strlen("abc"), "\n";
}
''', "8 1.0 2026 App\\Util App\\Util\\Reloj 3")
ej_error('''<?php
namespace App\\Servicio;

echo strlen("abc"), "\\n";
$f = new DateTime("2026-01-01");''', 'Fatal error: Uncaught Error: Class "App\\Servicio\\DateTime" not found', etiqueta=False)
ej_error('''<?php
namespace App;

new Modelo\\Falta();''', 'Fatal error: Uncaught Error: Class "App\\Modelo\\Falta" not found', etiqueta=False)
ej(r'''
mkdir("src");
file_put_contents("src/Caja.php", '<?php namespace App; class Caja { public function __construct(public int $n) {} }');
file_put_contents("src/Otra.php", '<?php namespace App; class Otra {}');
use App\{Caja, Otra};
spl_autoload_register(fn($c) => require "src/" . basename(str_replace("\\", "/", $c)) . ".php");
echo (new Caja(5))->n, " ", get_class(new Otra());
''', "5 App\\Otra")

leccion(49, "Namespaces y autoload", r'''
Cuando un proyecto crece, aparecen dos problemas. El primero: ¿qué pasa si dos partes del programa necesitan una clase llamada `Usuario` (la de tu tienda y la de una biblioteca que descargaste)? No pueden llamarse igual. El segundo: tener decenas de archivos, cada uno con una clase, y que cada archivo tenga que empezar con diez `require` para traer lo que usa. Los namespaces y el autoload resuelven ambos.

Un namespace (espacio de nombres) es como una carpeta para los nombres. Igual que puedes tener dos archivos `foto.png` en carpetas distintas, puedes tener dos clases `Usuario` en namespaces distintos: `App\Modelo\Usuario` y `Biblioteca\Usuario`. El nombre completo, con todos sus niveles, se llama nombre completamente calificado (FQN, de «fully qualified name»), y los niveles se separan con barra invertida `\`.

Se declara con `namespace` en la primera línea del archivo, justo después de `<?php`, y desde ahí todo lo que defines pertenece a ese namespace:

```
<?php

namespace App\Modelo;

class Usuario
{
    public function __construct(public string $nombre)
    {
    }
}
```

Este archivo define la clase `App\Modelo\Usuario`. Para usarla desde otro lugar, hay dos formas: escribir el nombre completo (`new \App\Modelo\Usuario("Ana")`), o importarla con `use` al principio del archivo y escribir solo el nombre corto:

```
<?php

namespace App\Servicio;

use App\Modelo\Usuario;

class Saludo
{
    public function para(Usuario $u): string
    {
        return "Hola, " . $u->nombre;
    }
}
```

Cosas que debes saber de `use`:
Solo importa el nombre para este archivo (no carga ningún archivo ni crea nada)
Se puede cambiar el nombre al importar: `use App\Modelo\Usuario as U;`
Se pueden agrupar: `use App\{Caja, Otra};`
También importa funciones (`use function App\Util\doble;`) y constantes (`use const App\Util\VERSION;`)
Una barra inicial (`\DateTime`, `\strlen`) significa «desde la raíz, el espacio global»

Una regla que sorprende a todos: dentro de un namespace, las funciones y constantes globales de PHP se encuentran solas (puedes escribir `strlen()` sin más), pero las **clases** no. Si escribes `new DateTime()` dentro de `namespace App\Servicio;`, PHP busca `App\Servicio\DateTime` y falla:

```
namespace App\Servicio;

echo strlen("abc"), "\n";
$f = new DateTime("2026-01-01");
```

Muestra `3` y luego `Fatal error: Uncaught Error: Class "App\Servicio\DateTime" not found`. La solución: `new \DateTime(...)` o `use DateTime;` al principio. Un error parecido ocurre cuando se escribe mal un nombre: `Class "App\Modelo\Falta" not found`.

La constante `__NAMESPACE__` da el namespace actual, y `Usuario::class` da el nombre completo de la clase como texto (`App\Modelo\Usuario`), lo que sirve para no escribirlo a mano. Un archivo puede tener varios namespaces si los escribes con llaves (`namespace App\Util { ... }`), pero lo normal es un namespace por archivo y una clase por archivo.

Autoload. Para no escribir `require` por cada clase, PHP permite registrar una función que se ejecuta **cuando se usa una clase que todavía no existe**, y su trabajo es encontrar el archivo y cargarlo (`spl_autoload_register`). La convención que todos siguen se llama PSR-4: el namespace refleja la estructura de carpetas. Con la raíz `App\` apuntando a la carpeta `src/`:

```
proyecto/
├── index.php
└── src/
    ├── Modelo/
    │   └── Usuario.php          →  App\Modelo\Usuario
    └── Servicio/
        └── Saludo.php           →  App\Servicio\Saludo
```

Y el `index.php`, con un autoload que aplica esa regla:

```
<?php

use App\Modelo\Usuario;
use App\Servicio\Saludo;

spl_autoload_register(function (string $clase): void {
    $prefijo = "App\\";
    if (!str_starts_with($clase, $prefijo)) {
        return;
    }
    $ruta = __DIR__ . "/src/" . str_replace("\\", "/", substr($clase, strlen($prefijo))) . ".php";
    if (is_file($ruta)) {
        require $ruta;
    }
});

echo (new Saludo())->para(new Usuario("Ana")), "\n";
echo Usuario::class, "\n";
```

Salida:

```
Hola, Ana
App\Modelo\Usuario
```

Paso a paso:
Al ejecutar `new Saludo()`, PHP no conoce la clase `App\Servicio\Saludo` y llama a la función registrada con ese nombre
La función quita el prefijo `App\` (queda `Servicio\Saludo`), cambia las barras invertidas por barras normales (`Servicio/Saludo`) y arma la ruta: `/src/Servicio/Saludo.php`
Si el archivo existe, lo carga con `require`, y ahora la clase ya está definida
Lo mismo ocurre con `Usuario` al usarlo dentro de `Saludo`: nadie escribió ningún `require` a mano

Gracias a esto, mover o agregar una clase es solo crear un archivo en la carpeta correcta con el namespace correcto. Esa regla de «un archivo por clase, con la ruta igual al namespace» es lo que hace el código fácil de encontrar. En la próxima lección, Composer escribirá este autoload por ti.

Errores comunes:
Poner `namespace` después de otras instrucciones: debe ser lo primero (solo se permite antes `declare(strict_types=1);`).
Olvidar la barra invertida en las clases globales (`DateTime`, `Exception`) dentro de un namespace: `Class "App\X\Exception" not found`.
Que el nombre del archivo no coincida con el de la clase, o la carpeta con el namespace: el autoload no la encuentra (mayúsculas incluidas en Linux).
Creer que `use` carga el archivo: solo da un nombre corto; la carga la hace el autoload.
Poner en el mismo archivo varias clases: rompe la regla de una clase por archivo.

Idea clave: un namespace agrupa nombres (`namespace App\Modelo;`), `use` los importa con nombre corto, y el autoload (PSR-4: el namespace es la ruta de carpetas) carga cada clase en el momento en que se usa.
''', [
 P("¿Qué se imprime?", r'''
namespace App\Modelo;

class Usuario {}
echo Usuario::class, " ", \strlen("abc"), " ", __NAMESPACE__;
''', "App\\Modelo\\Usuario 3 App\\Modelo", "Usuario 3 App", "Usuario 3 Modelo"),
 F("Declara un namespace, y desde otro bloque importa la clase con su nombre corto.", r'''
{{namespace}} App\Modelo {
    class Usuario { public string $n = "Ana"; }
}
namespace {
    {{use}} App\Modelo\Usuario;
    echo (new Usuario())->n;
}
''', ["import", "using", "require"], "Ana"),
 O("Ordena la función que arma la ruta del archivo de una clase (con PSR-4), quitando el prefijo del namespace.", [
   r'function rutaDeClase(string $clase, string $prefijo, string $base): string {',
   r'    $relativa = substr($clase, strlen($prefijo));',
   r'    $ruta = str_replace("\\", "/", $relativa);',
   r'    return $base . "/" . $ruta . ".php";', r'}'], "src/Modelo/Usuario.php",
   despues=r'echo rutaDeClase("App\\Modelo\\Usuario", "App\\", "src");'),
 X("Este programa, dentro de un namespace, usa la clase DateTime y falla con «Class not found». Arréglalo (debe mostrar el año 2026).", r'''
namespace App\Servicio;

$f = new DateTime("2026-01-01");
echo $f->format("Y");
''', [r'''
namespace App\Servicio;

$f = new \DateTime("2026-01-01");
echo $f->format("Y");
''', r'''
namespace App\Servicio;

use DateTime;

$f = new DateTime("2026-01-01");
echo $f->format("Y");
'''], [([], "2026")], "Las clases globales de PHP necesitan una barra invertida al principio, o un use."),
 W("Reto: resolutor de clases. La primera línea es N; después van N líneas con el formato prefijo=carpeta (por ejemplo App\\=src/); después, nombres de clases hasta el final de la entrada. Por cada clase muestra el archivo que le corresponde (la carpeta del prefijo más largo que coincida + el resto del nombre con barras normales + .php), o no encontrada si ningún prefijo coincide.", [
   r'''
$n = (int) trim(fgets(STDIN));
$mapa = [];
for ($i = 0; $i < $n; $i++) {
    [$prefijo, $carpeta] = explode("=", trim(fgets(STDIN)), 2);
    $mapa[$prefijo] = $carpeta;
}
while (($linea = fgets(STDIN)) !== false) {
    $clase = trim($linea);
    if ($clase === "") {
        continue;
    }
    $mejor = null;
    foreach ($mapa as $prefijo => $carpeta) {
        if (str_starts_with($clase, $prefijo) && ($mejor === null || strlen($prefijo) > strlen($mejor))) {
            $mejor = $prefijo;
        }
    }
    if ($mejor === null) {
        echo "no encontrada\n";
        continue;
    }
    echo $mapa[$mejor], str_replace("\\", "/", substr($clase, strlen($mejor))), ".php\n";
}
'''],
   [(["2", "App\\=src/", "App\\Modelo\\=src/modelos/", "App\\Servicio\\Saludo", "App\\Modelo\\Usuario", "Otra\\Cosa"],
     "src/Servicio/Saludo.php\nsrc/modelos/Usuario.php\nno encontrada"),
    (["1", "Lib\\=vendor/lib/", "Lib\\A\\B"], "vendor/lib/A/B.php"), (["0", "X"], "no encontrada")],
   "Elige el prefijo más largo que coincida con el inicio del nombre."),
], "Namespaces (`namespace`, nombres completamente calificados), `use` (con `as`, agrupado, para funciones y constantes), la barra inicial para clases globales, `::class` y `__NAMESPACE__`, `spl_autoload_register` y la convención PSR-4 de un archivo por clase.",
   "Clases (lecciones 39 a 43), `require` y `__DIR__` (lección 38) y funciones de texto como `substr` y `str_replace` (lección 24).")

# ---------------------------------------------------------------- 50
COMPOSER = {
    "composer.json": '''{
    "name": "demo/tienda",
    "description": "Tienda de prueba",
    "type": "project",
    "autoload": {"psr-4": {"App\\\\": "src/"}},
    "require": {"php": ">=8.1"},
    "scripts": {"hola": "php -r \\"echo 'hola desde un script';\\""},
    "repositories": {"packagist.org": false, "local": {"type": "path", "url": "paquetes/saludos"}}
}
''',
    "src/Modelo/Usuario.php": "<?php\nnamespace App\\Modelo;\nclass Usuario { public function __construct(public string $nombre) {} }\n",
    "index.php": '<?php\nrequire __DIR__ . "/vendor/autoload.php";\necho (new App\\Modelo\\Usuario("Ana"))->nombre, " ", Demo\\Saludos\\Saludo::para("Eva"), "\\n";\n',
    "paquetes/saludos/composer.json": '{ "name": "demo/saludos", "version": "1.0.0", "autoload": {"psr-4": {"Demo\\\\Saludos\\\\": "src/"}} }\n',
    "paquetes/saludos/src/Saludo.php": '<?php\nnamespace Demo\\Saludos;\nclass Saludo { public static function para(string $n): string { return "Hola, $n"; } }\n',
}
_r = cmd(COMPOSER, [
    "composer validate --no-check-publish",
    "composer require demo/saludos:@dev",
    "php index.php",
    "composer show",
    "ls",
    "rm -rf vendor && composer install",
    "php index.php",
    "composer run-script hola",
    "composer dump-autoload",
    "composer remove demo/saludos",
    "mkdir x && cd x && composer init --name=demo/nuevo --description=Hola --type=project --no-interaction && cat composer.json",
])
contiene(_r[0][1], "./composer.json is valid")
contiene(_r[1][1], "Installing demo/saludos (1.0.0)", "Generating autoload files")
assert _r[2][1] == "Ana Hola, Eva"
assert _r[3][1] == "demo/saludos 1.0.0"
contiene(_r[4][1], "composer.json", "composer.lock", "vendor")
contiene(_r[5][1], "Installing dependencies from lock file", "Installing demo/saludos (1.0.0)")
assert _r[6][1] == "Ana Hola, Eva"
contiene(_r[7][1], "hola desde un script")
contiene(_r[8][1], "Generated autoload files")
contiene(_r[9][1], "Removing demo/saludos (1.0.0)")
contiene(_r[10][1], '"name": "demo/nuevo"', '"type": "project"', '"require": {}')

_sv = mostrar(r'''
require "/usr/share/php/Composer/Semver/autoload.php";
use Composer\Semver\Semver;
$casos = [["1.2.3", "^1.2.3"], ["1.9.0", "^1.2.3"], ["2.0.0", "^1.2.3"], ["1.2.2", "^1.2.3"],
          ["1.2.9", "~1.2.3"], ["1.3.0", "~1.2.3"], ["1.9.0", "~1.2"], ["2.0.0", "~1.2"],
          ["0.3.5", "^0.3"], ["0.4.0", "^0.3"], ["1.5.2", "1.5.*"], ["1.6.0", "1.5.*"], ["1.2.3", ">=1.2 <1.6"], ["1.6.0", ">=1.2 <1.6"]];
foreach ($casos as [$v, $r]) {
    echo $v, " ", $r, " ", Semver::satisfies($v, $r) ? "sí" : "no", "\n";
}
''')
assert _sv.split("\n")[:4] == ["1.2.3 ^1.2.3 sí", "1.9.0 ^1.2.3 sí", "2.0.0 ^1.2.3 no", "1.2.2 ^1.2.3 no"], _sv
assert _sv.split("\n")[4:8] == ["1.2.9 ~1.2.3 sí", "1.3.0 ~1.2.3 no", "1.9.0 ~1.2 sí", "2.0.0 ~1.2 no"], _sv
assert _sv.split("\n")[8:10] == ["0.3.5 ^0.3 sí", "0.4.0 ^0.3 no"], _sv
assert _sv.split("\n")[10:] == ["1.5.2 1.5.* sí", "1.6.0 1.5.* no", "1.2.3 >=1.2 <1.6 sí", "1.6.0 >=1.2 <1.6 no"], _sv
ej(r'''
$json = '{"require": {"php": ">=8.1", "monolog/monolog": "^3.0"}, "require-dev": {"phpunit/phpunit": "^10.0"}}';
$c = json_decode($json, true);
foreach ($c["require"] as $paquete => $version) {
    echo $paquete, " ", $version, "\n";
}
echo count($c["require-dev"]);
''', "php >=8.1\nmonolog/monolog ^3.0\n1")

leccion(50, "Composer y paquetes", r'''
Casi nadie escribe todo desde cero. Para enviar correos, generar PDF, hablar con una API de pagos, guardar registros de lo que pasa o hacer pruebas, ya existe código escrito, probado y gratuito, publicado por otras personas como paquetes (también llamados bibliotecas o librerías). Composer es el administrador de paquetes de PHP: descarga los paquetes que tu proyecto necesita, descarga los que ellos necesitan a su vez (sus dependencias) y escribe el autoload de todo. Es el equivalente de `pip` en Python o `npm` en JavaScript. Los paquetes se publican en un catálogo público llamado Packagist (`packagist.org`).

Todo gira alrededor de un archivo, `composer.json`, que describe tu proyecto:

```
{
    "name": "demo/tienda",
    "description": "Tienda de prueba",
    "type": "project",
    "autoload": {"psr-4": {"App\\": "src/"}},
    "require": {"php": ">=8.1"}
}
```

`name` tiene la forma `vendedor/proyecto`. `require` lista lo que tu programa necesita para funcionar (la versión de PHP, extensiones y paquetes). `autoload` le dice a Composer que el namespace `App\` vive en la carpeta `src/`, la misma regla PSR-4 que escribiste a mano en la lección anterior. Para crear un `composer.json` desde cero: `composer init`.

`composer dump-autoload` genera la carpeta `vendor/` con el autoloader (y muestra `Generating autoload files` y `Generated autoload files`). A partir de ahí, basta una línea al inicio de tu programa para tener todas las clases:

```
<?php
require __DIR__ . "/vendor/autoload.php";

echo (new App\Modelo\Usuario("Ana"))->nombre;
```

Instalar un paquete. El comando es `composer require vendedor/paquete`. Por ejemplo, el popular sistema de registros Monolog se instalaría con:

```
composer require monolog/monolog
```

(Este comando descarga desde Packagist, así que necesita internet.) Composer elige la versión más reciente compatible, la descarga a `vendor/`, la anota en `composer.json` y regenera el autoload. Cualquier clase del paquete ya se puede usar con su namespace, sin ningún `require`.

Para que veas la salida real de estos comandos sin depender de internet, usaremos un paquete local, que Composer trata igual que uno de Packagist (el paquete `demo/saludos` vive en una carpeta `paquetes/saludos` de tu proyecto). Así se ve instalarlo:

```
$ composer require demo/saludos:@dev
...
Package operations: 1 install, 0 updates, 0 removals
  - Installing demo/saludos (1.0.0): Symlinking from paquetes/saludos
Generating autoload files
$ php index.php
Ana Hola, Eva
```

Lo que dejó el comando en tu carpeta:
`vendor/`: el código de los paquetes y el autoload. **No se edita a mano ni se sube al repositorio Git**: se puede regenerar
`composer.lock`: el registro exacto de qué versión de cada paquete quedó instalada. **Sí se sube a Git**, para que todo el equipo (y el servidor) use exactamente las mismas versiones
`composer.json`: ahora con `demo/saludos` dentro de `require`

Los comandos que usarás todo el tiempo:
`composer install`: instala lo que dice `composer.lock` (si no existe, lo crea). Es lo que se ejecuta al clonar un proyecto o en el servidor
`composer update`: busca versiones nuevas dentro de lo permitido por `composer.json` y actualiza `composer.lock`
`composer require paquete`: agrega un paquete nuevo. Con `--dev` lo agrega como dependencia solo de desarrollo (por ejemplo, PHPUnit), dentro de `require-dev`
`composer remove paquete`: lo quita (muestra `Removing demo/saludos (1.0.0)`)
`composer show`: lista los paquetes instalados (`demo/saludos 1.0.0`)
`composer validate`: revisa que `composer.json` esté bien escrito (`./composer.json is valid`)
`composer run-script nombre` (o `composer nombre`): ejecuta un script que definas en `"scripts"`, para atajar tareas largas (por ejemplo `"test": "phpunit"`)

Por eso los equipos hacen lo siguiente: borrar `vendor/` no tiene ninguna importancia, porque `composer install` lo reconstruye idéntico a partir del `composer.lock`:

```
$ rm -rf vendor && composer install
Installing dependencies from lock file (including require-dev)
...
  - Installing demo/saludos (1.0.0): Symlinking from paquetes/saludos
Generating autoload files
```

Versiones y SemVer. Los paquetes numeran sus versiones como `MAYOR.MENOR.PARCHE` (versionado semántico): el PARCHE sube con correcciones, el MENOR con funciones nuevas que no rompen nada, y el MAYOR cuando hay cambios que **rompen** el código que lo usaba. En `composer.json` no pides una versión exacta, sino un rango que expresa en qué cambios confías:

```
Versión  Restricción   ¿Cumple?
1.2.3    ^1.2.3        sí
1.9.0    ^1.2.3        sí
2.0.0    ^1.2.3        no
1.2.2    ^1.2.3        no
1.2.9    ~1.2.3        sí
1.3.0    ~1.2.3        no
1.9.0    ~1.2          sí
2.0.0    ~1.2          no
0.3.5    ^0.3          sí
0.4.0    ^0.3          no
1.5.2    1.5.*         sí
1.6.0    1.5.*         no
```

(Esta tabla se comprobó con la propia biblioteca de versiones de Composer.) Se lee así:
`^1.2.3` (acento circunflejo): «esta versión o una más nueva, sin pasar al siguiente MAYOR»; es la más usada. Equivale a `>=1.2.3 <2.0.0`. Con `0.x` es más estricta: `^0.3` es `>=0.3.0 <0.4.0`
`~1.2.3` (tilde): «esta versión o más nueva, pero solo parches»: `>=1.2.3 <1.3.0`. Con dos números (`~1.2`) permite subir el menor: `>=1.2 <2.0`
`1.5.*`: cualquier versión 1.5
Se pueden combinar: `>=1.2 <1.6`

Un archivo `composer.json` se puede leer con lo que ya sabes, porque es JSON (lección 29):

```
$c = json_decode($json, true);
foreach ($c["require"] as $paquete => $version) {
    echo $paquete, " ", $version, "\n";
}
```

Errores comunes:
Subir `vendor/` a Git (pesa miles de archivos y se regenera). Se agrega a `.gitignore`.
No subir `composer.lock` en un proyecto: cada persona instalaría versiones distintas.
Editar archivos dentro de `vendor/`: se pierden en la siguiente instalación.
Olvidar `require __DIR__ . "/vendor/autoload.php";` y que no se encuentren las clases.
Cambiar `autoload` en `composer.json` (por ejemplo, agregar un namespace nuevo) y no ejecutar `composer dump-autoload`.
Instalar paquetes sin mirar: un paquete es código de otras personas que se ejecuta en tu programa. Revisa su popularidad, su mantenimiento y su licencia.

Idea clave: Composer descarga los paquetes de `composer.json` a `vendor/`, deja las versiones exactas en `composer.lock` y genera `vendor/autoload.php`; las restricciones de versión (`^`, `~`) dicen cuántos cambios aceptas.
''', [
 P("¿Qué se imprime?", r'''
$json = '{"require": {"php": ">=8.1", "monolog/monolog": "^3.0"}}';
$c = json_decode($json, true);
echo count($c["require"]), " ", implode(",", array_keys($c["require"]));
''', "2 php,monolog/monolog", "2 >=8.1,^3.0", "1 monolog/monolog"),
 F("Recorre las dependencias de composer.json y muestra cada paquete con su versión.", r'''
$c = ["require" => ["php" => ">=8.1", "monolog/monolog" => "^3.0"], "autoload" => []];
foreach ({{$c["require"]}} as {{$paquete}} => $version) {
    echo $paquete, " ", $version, "\n";
}
''', ['$c["autoload"]', "$version", "$c"], "php >=8.1\nmonolog/monolog ^3.0"),
 O("Ordena el programa: lee las dependencias, agrega monolog y muestra los nombres en orden alfabético.", [
   r'''$c = json_decode('{"require":{"php":">=8.1"}}', true);''', r'$c["require"]["monolog/monolog"] = "^3.0";',
   r'ksort($c["require"]);', r'echo implode(",", array_keys($c["require"]));'], "monolog/monolog,php"),
 X("Esta función debería decir si una versión cumple la restricción ^X.Y.Z (misma versión mayor, igual o más nueva), pero acepta la 2.0.0 para ^1.2.3. Arréglala.", r'''
function cumpleCaret(string $version, string $base): bool {
    return version_compare($version, $base, ">=");
}
[$version, $base] = explode(" ", trim(fgets(STDIN)));
echo cumpleCaret($version, $base) ? "sí" : "no";
''', r'''
function cumpleCaret(string $version, string $base): bool {
    $mayor = (int) explode(".", $base)[0];
    return version_compare($version, $base, ">=") && version_compare($version, ($mayor + 1) . ".0.0", "<");
}
[$version, $base] = explode(" ", trim(fgets(STDIN)));
echo cumpleCaret($version, $base) ? "sí" : "no";
''', [(["1.9.0 1.2.3"], "sí"), (["2.0.0 1.2.3"], "no"), (["1.2.2 1.2.3"], "no")],
   "Además de «igual o más nueva», debe ser menor que el siguiente número mayor."),
 W("Reto: comprobador de versiones. Lee N y después N líneas con el formato «versión restricción». La restricción puede ser ^X.Y.Z (X mayor que 0: igual o más nueva sin cambiar X), ~X.Y.Z (igual o más nueva sin cambiar X.Y) o una versión exacta. Muestra sí o no para cada una.", [
   r'''
function cumple(string $version, string $restriccion): bool {
    $tipo = $restriccion[0];
    if ($tipo === "^") {
        $base = substr($restriccion, 1);
        $mayor = (int) explode(".", $base)[0];
        return version_compare($version, $base, ">=") && version_compare($version, ($mayor + 1) . ".0.0", "<");
    }
    if ($tipo === "~") {
        $base = substr($restriccion, 1);
        [$mayor, $menor] = explode(".", $base);
        return version_compare($version, $base, ">=") && version_compare($version, $mayor . "." . ($menor + 1) . ".0", "<");
    }
    return version_compare($version, $restriccion, "==");
}
$n = (int) trim(fgets(STDIN));
for ($i = 0; $i < $n; $i++) {
    [$version, $restriccion] = explode(" ", trim(fgets(STDIN)));
    echo cumple($version, $restriccion) ? "sí" : "no", "\n";
}
'''],
   [(["8", "1.2.3 ^1.2.3", "1.9.0 ^1.2.3", "2.0.0 ^1.2.3", "1.2.2 ^1.2.3", "1.2.9 ~1.2.3", "1.3.0 ~1.2.3", "1.2.3 1.2.3", "1.2.4 1.2.3"],
     "sí\nsí\nno\nno\nsí\nno\nsí\nno"), (["1", "3.0.0 ^2.5.0"], "no")],
   "Con ^ el límite es el siguiente número mayor; con ~ es el siguiente número menor."),
], "Qué es Composer y Packagist, `composer.json` (`name`, `require`, `autoload`, `scripts`), `composer init`, `require`, `install`, `update`, `remove`, `show`, `validate`, `dump-autoload` y `run-script`, `vendor/` y `composer.lock` (qué se sube a Git), `vendor/autoload.php` y el versionado semántico con `^`, `~` y `*`.",
   "Namespaces y autoload PSR-4 (lección 49), JSON (lección 29) y `require` (lección 38).")

# ---------------------------------------------------------------- 51
PRUEBAS = {
    "composer.json": '{"autoload":{"psr-4":{"App\\\\":"src/"}},"autoload-dev":{"psr-4":{"Tests\\\\":"tests/"}}}',
    "src/Calculadora.php": '''<?php

declare(strict_types=1);

namespace App;

use InvalidArgumentException;

class Calculadora
{
    public function sumar(int $a, int $b): int
    {
        return $a + $b;
    }

    public function dividir(float $a, float $b): float
    {
        if ($b === 0.0) {
            throw new InvalidArgumentException("No se puede dividir entre cero");
        }
        return $a / $b;
    }
}
''',
    "tests/CalculadoraTest.php": '''<?php

declare(strict_types=1);

namespace Tests;

use App\\Calculadora;
use InvalidArgumentException;
use PHPUnit\\Framework\\TestCase;

class CalculadoraTest extends TestCase
{
    public function testSumaDosNumeros(): void
    {
        $calc = new Calculadora();
        $this->assertSame(5, $calc->sumar(2, 3));
    }

    public function testDividirEntreCeroLanzaExcepcion(): void
    {
        $this->expectException(InvalidArgumentException::class);
        (new Calculadora())->dividir(1, 0);
    }

    /**
     * @dataProvider casosDeDivision
     */
    public function testDivision(float $a, float $b, float $esperado): void
    {
        $this->assertEqualsWithDelta($esperado, (new Calculadora())->dividir($a, $b), 0.0001);
    }

    public static function casosDeDivision(): array
    {
        return [
            "exacta" => [10, 2, 5],
            "decimal" => [1, 3, 0.3333],
        ];
    }
}
''',
    "phpunit.xml": '''<?xml version="1.0" encoding="UTF-8"?>
<phpunit bootstrap="vendor/autoload.php" colors="false">
    <testsuites>
        <testsuite name="tienda">
            <directory>tests</directory>
        </testsuite>
    </testsuites>
</phpunit>
''',
    "tests/FallaTest.php": '''<?php

namespace Tests;

use PHPUnit\\Framework\\TestCase;

class FallaTest extends TestCase
{
    public function testQueFalla(): void
    {
        $this->assertSame(4, 2 + 1);
    }
}
''',
}
_p = cmd(PRUEBAS, ["composer dump-autoload", "phpunit --filter CalculadoraTest", "phpunit --testdox --filter CalculadoraTest",
                   "phpunit --filter FallaTest", "php -l src/Calculadora.php"])
contiene(_p[1][1], "PHPUnit 9.6", "OK (4 tests, 4 assertions)")
contiene(_p[2][1], "✔ Suma dos numeros", "✔ Dividir entre cero lanza excepcion", 'Division with data set "exacta"')
assert _p[3][0] == 1
contiene(_p[3][1], "There was 1 failure:", "Tests\\FallaTest::testQueFalla", "Failed asserting that 3 is identical to 4.", "FAILURES!", "Tests: 1, Assertions: 1, Failures: 1.")
contiene(_p[4][1], "No syntax errors detected in src/Calculadora.php")
ej(r'''
function probar(string $nombre, callable $prueba): bool {
    try {
        $prueba();
        echo "OK $nombre\n";
        return true;
    } catch (Exception $e) {
        echo "FALLÓ $nombre: ", $e->getMessage(), "\n";
        return false;
    }
}
function afirmarIgual(mixed $esperado, mixed $actual): void {
    if ($esperado !== $actual) {
        throw new Exception("esperaba " . var_export($esperado, true) . " y fue " . var_export($actual, true));
    }
}
$resultados = [
    probar("suma", fn() => afirmarIgual(5, 2 + 3)),
    probar("tipos", fn() => afirmarIgual(5, "5")),
    probar("texto", fn() => afirmarIgual("HOLA", strtoupper("hola"))),
];
echo count(array_filter($resultados)), " de ", count($resultados), " pasaron\n";
echo lcfirst(str_replace(" ", "", ucwords(str_replace("_", " ", "obtener_nombre_usuario")))), "\n";
''', "OK suma\nFALLÓ tipos: esperaba 5 y fue '5'\nOK texto\n2 de 3 pasaron\nobtenerNombreUsuario")

leccion(51, "Estilo (PSR-12) y pruebas con PHPUnit", r'''
Escribir un programa que funcione es la mitad del trabajo. La otra mitad es que otras personas (y tú mismo dentro de seis meses) puedan leerlo, y que puedas cambiarlo sin romper lo que ya funcionaba. Dos herramientas lo logran: un estilo de código común y las pruebas automáticas.

Estilo: PSR-12. En PHP existe un acuerdo de la comunidad sobre cómo escribir el código, llamado PSR-12. Sus reglas más importantes:
Sangría de 4 espacios (nunca tabuladores), una instrucción por línea, y sin la etiqueta de cierre `?>` en archivos que solo tienen PHP
Un archivo, una clase; el archivo empieza con `<?php`, una línea en blanco, `declare(strict_types=1);` si lo usas, `namespace`, los `use`, y luego la clase
Nombres: clases en `StudlyCaps` (`UsuarioAdmin`), métodos y variables en `camelCase` (`obtenerNombre`, `$precioFinal`), constantes en `MAYUSCULAS_CON_GUION` (`MAX_INTENTOS`)
Espacio después de las comas y alrededor de los operadores, y una línea en blanco entre métodos
La llave de apertura de las **clases y los métodos** va en una línea aparte; la de `if`, `foreach`, `while`, etc., va en la misma línea
Líneas de hasta unos 120 caracteres

Una nota honesta sobre este curso: para ahorrar espacio, en las lecciones de objetos escribimos `class Persona {` y `public function saludar(): string {` con la llave en la misma línea. Eso **no** es PSR-12 para clases ni métodos: en tus proyectos sigue la regla. Fíjate en los archivos de la lección 49 y en los de esta lección, que sí lo respetan:

```
class Calculadora
{
    public function sumar(int $a, int $b): int
    {
        return $a + $b;
    }
}
```

No hace falta memorizarlo ni revisarlo a mano: existen herramientas que arreglan el estilo automáticamente (como PHP CS Fixer o PHP_CodeSniffer, que se instalan con Composer) y que se ejecutan al guardar. Y PHP incluye una comprobación básica de sintaxis sin ejecutar el programa: `php -l archivo.php` responde `No syntax errors detected in src/Calculadora.php`.

Pruebas automáticas. Cada vez que cambias algo en un programa, ¿cómo sabes que no rompiste otra cosa? Probando a mano todo de nuevo, es lento y se olvidan casos. Una prueba automática es un pequeño programa que llama a tu código con datos conocidos y comprueba que el resultado es el esperado. Se escriben una vez y se ejecutan en segundos, todas las veces que haga falta.

La herramienta estándar de PHP se llama PHPUnit. Se instala como dependencia de desarrollo (`composer require --dev phpunit/phpunit`) y se ejecuta con `vendor/bin/phpunit`. Veamos un ejemplo con esta clase:

```
<?php

declare(strict_types=1);

namespace App;

use InvalidArgumentException;

class Calculadora
{
    public function sumar(int $a, int $b): int
    {
        return $a + $b;
    }

    public function dividir(float $a, float $b): float
    {
        if ($b === 0.0) {
            throw new InvalidArgumentException("No se puede dividir entre cero");
        }
        return $a / $b;
    }
}
```

Y su archivo de pruebas, en `tests/CalculadoraTest.php`:

```
<?php

declare(strict_types=1);

namespace Tests;

use App\Calculadora;
use InvalidArgumentException;
use PHPUnit\Framework\TestCase;

class CalculadoraTest extends TestCase
{
    public function testSumaDosNumeros(): void
    {
        $calc = new Calculadora();
        $this->assertSame(5, $calc->sumar(2, 3));
    }

    public function testDividirEntreCeroLanzaExcepcion(): void
    {
        $this->expectException(InvalidArgumentException::class);
        (new Calculadora())->dividir(1, 0);
    }

    /**
     * @dataProvider casosDeDivision
     */
    public function testDivision(float $a, float $b, float $esperado): void
    {
        $this->assertEqualsWithDelta($esperado, (new Calculadora())->dividir($a, $b), 0.0001);
    }

    public static function casosDeDivision(): array
    {
        return [
            "exacta" => [10, 2, 5],
            "decimal" => [1, 3, 0.3333],
        ];
    }
}
```

Las reglas: una clase que termina en `Test` y extiende `TestCase`; cada método que empieza con `test` es una prueba; dentro, se prepara algo, se ejecuta, y se afirma lo esperado con métodos `assert...`. Los más usados: `assertSame($esperado, $actual)` (igual y del mismo tipo, como `===`), `assertTrue`, `assertCount`, `assertEqualsWithDelta` (decimales con tolerancia, por lo que vimos de la imprecisión en la lección 5) y `expectException` (se espera que el código lance esa excepción). Con un proveedor de datos (`@dataProvider`) la misma prueba se repite con varios conjuntos de valores.

Al ejecutarlo, con la versión 9.6 de PHPUnit:

```
PHPUnit 9.6.17 by Sebastian Bergmann and contributors.

....                                                                4 / 4 (100%)

Time: 00:00.003, Memory: 6.00 MB

OK (4 tests, 4 assertions)
```

Cada punto es una prueba que pasó (los tiempos cambian de un equipo a otro). Con `--testdox` se ve en forma de lista legible: `✔ Suma dos numeros`, `✔ Dividir entre cero lanza excepcion`, `✔ Division with data set "exacta"`. Y cuando una prueba falla, PHPUnit dice cuál y por qué:

```
There was 1 failure:

1) Tests\FallaTest::testQueFalla
Failed asserting that 3 is identical to 4.

/proyecto/tests/FallaTest.php:11

FAILURES!
Tests: 1, Assertions: 1, Failures: 1.
```

(En PHPUnit 10 y posteriores la presentación cambia un poco, y los comentarios `@dataProvider` se escriben como atributos de PHP: `#[DataProvider('casosDeDivision')]`. La idea es la misma.)

Cómo pensar las pruebas. Prueba el camino normal, los casos límite (cero, vacío, el mayor y el menor valor) y los errores (que lance la excepción esperada). Una buena prueba es pequeña, comprueba una cosa y tiene un nombre que dice qué se espera. Y cuando encuentres un fallo en tu programa, escribe primero una prueba que lo reproduzca; así no volverá a aparecer sin que lo notes. El código que se escribe en clases pequeñas, con dependencias recibidas por el constructor (lección 46), es el más fácil de probar.

Para entender cómo funciona por dentro, es muy instructivo escribir un probador de juguete con lo que ya sabes: funciones, callables y excepciones.

```
function probar(string $nombre, callable $prueba): bool {
    try {
        $prueba();
        echo "OK $nombre\n";
        return true;
    } catch (Exception $e) {
        echo "FALLÓ $nombre: ", $e->getMessage(), "\n";
        return false;
    }
}
function afirmarIgual(mixed $esperado, mixed $actual): void {
    if ($esperado !== $actual) {
        throw new Exception("esperaba " . var_export($esperado, true) . " y fue " . var_export($actual, true));
    }
}
$resultados = [
    probar("suma", fn() => afirmarIgual(5, 2 + 3)),
    probar("tipos", fn() => afirmarIgual(5, "5")),
    probar("texto", fn() => afirmarIgual("HOLA", strtoupper("hola"))),
];
echo count(array_filter($resultados)), " de ", count($resultados), " pasaron\n";
```

Salida:

```
OK suma
FALLÓ tipos: esperaba 5 y fue '5'
OK texto
2 de 3 pasaron
```

Una aserción es solo una comparación que lanza una excepción si no se cumple, y el probador es un ciclo que las atrapa. PHPUnit hace exactamente eso, con muchas más funciones.

Errores comunes:
Escribir pruebas que dependen unas de otras o del orden: cada prueba debe valerse por sí sola.
Probar demasiado en una sola prueba: cuando falla, no se sabe qué falló.
Comparar decimales con `assertSame`: usa `assertEqualsWithDelta`.
No ejecutar las pruebas nunca: sirven si se ejecutan siempre (antes de cada cambio importante, y en cada subida de código).
Perseguir el 100 % de cobertura: es mejor probar bien lo importante que probar todo de cualquier manera.

Idea clave: PSR-12 da un estilo común (4 espacios, camelCase, llaves de clases y métodos en su línea) y PHPUnit ejecuta pruebas automáticas (`assertSame`, `expectException`, `--testdox`); una prueba es una comparación que lanza una excepción cuando no se cumple.
''', [
 P("¿Qué se imprime?", r'''
function afirmarIgual($esperado, $actual): string {
    return $esperado === $actual ? "OK" : "FALLA";
}
echo afirmarIgual(5, 5), afirmarIgual("5", 5);
''', "OKFALLA", "OKOK", "FALLAFALLA"),
 F("Convierte un nombre de snake_case a camelCase.", r'''
$nombre = "obtener_nombre_usuario";
echo {{lcfirst}}(str_replace(" ", "", {{ucwords}}(str_replace("_", " ", $nombre))));
''', ["ucfirst", "strtolower", "strtoupper"], "obtenerNombreUsuario"),
 O("Ordena el programa que convierte «obtener_nombre_usuario» a camelCase paso a paso.", [
   r'$partes = explode("_", "obtener_nombre_usuario");', r'$partes = array_map("ucfirst", $partes);',
   r'$texto = lcfirst(implode("", $partes));', r'echo $texto;'], "obtenerNombreUsuario"),
 X("Este probador debería mostrar «FALLÓ suma: esperaba 3» cuando una prueba falla, pero no muestra nada. Arréglalo.", r'''
function probar(string $nombre, callable $prueba): void {
    try {
        $prueba();
        echo "OK $nombre\n";
    } catch (Exception $e) {
    }
}
probar("suma", fn() => throw new Exception("esperaba 3"));
''', r'''
function probar(string $nombre, callable $prueba): void {
    try {
        $prueba();
        echo "OK $nombre\n";
    } catch (Exception $e) {
        echo "FALLÓ $nombre: " . $e->getMessage() . "\n";
    }
}
probar("suma", fn() => throw new Exception("esperaba 3"));
''', [([], "FALLÓ suma: esperaba 3")], "Un catch vacío esconde los fallos."),
 W("Reto: probador de juguete. Lee N y después N líneas con el formato nombre esperado actual (números enteros). Por cada una, ejecuta una prueba que compare con === (convierte a entero) y muestra OK nombre o FALLÓ nombre: esperaba X y fue Y. Al final muestra N pruebas, F fallos.", [
   r'''
function probar(string $nombre, callable $prueba): bool {
    try {
        $prueba();
        echo "OK $nombre\n";
        return true;
    } catch (Exception $e) {
        echo "FALLÓ $nombre: ", $e->getMessage(), "\n";
        return false;
    }
}
$n = (int) trim(fgets(STDIN));
$fallos = 0;
for ($i = 0; $i < $n; $i++) {
    [$nombre, $esperado, $actual] = explode(" ", trim(fgets(STDIN)));
    $esperado = (int) $esperado;
    $actual = (int) $actual;
    $paso = probar($nombre, function () use ($esperado, $actual) {
        if ($esperado !== $actual) {
            throw new Exception("esperaba $esperado y fue $actual");
        }
    });
    if (!$paso) {
        $fallos++;
    }
}
echo "$n pruebas, $fallos fallos";
'''],
   [(["3", "suma 5 5", "resta 3 4", "doble 10 10"], "OK suma\nFALLÓ resta: esperaba 3 y fue 4\nOK doble\n3 pruebas, 1 fallos"),
    (["1", "a 1 1"], "OK a\n1 pruebas, 0 fallos"), (["0"], "0 pruebas, 0 fallos")],
   "Cada prueba es un callable que lanza una excepción si esperado y actual no coinciden."),
], "El estilo PSR-12 (sangría, nombres, llaves de clases y métodos, orden del archivo), `php -l`, qué son las pruebas automáticas, PHPUnit (`TestCase`, métodos `test...`, `assertSame`, `assertEqualsWithDelta`, `expectException`, `@dataProvider`, `--testdox`), cómo leer un fallo y un probador de juguete con callables y excepciones.",
   "Excepciones (lección 47), callables y funciones flecha (lección 21), Composer y `require-dev` (lección 50) y clases con dependencias inyectadas (lección 46).")
