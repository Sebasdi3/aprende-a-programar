"""Bloque M — Proyecto final «Inventario» (lecciones 64 a 67).

El proyecto vive en proyecto_inventario.py (cuatro versiones) y se verifica de verdad:
  - V64: Composer + pruebas.php
  - V65, V66, V67: peticiones HTTP reales a `php -S public/index.php` (escenarios_inventario.py)
La teoría incrusta (@@ruta@@) los mismos archivos que se ejecutaron."""
import hashlib, re
import comun as _comun
from comun import *
import proyecto_inventario as PI
import escenarios_inventario as E

ARCH_POR_LECCION = {}


def incrustar(texto, archivos):
    for nombre, contenido in archivos.items():
        texto = texto.replace(f"@@{nombre}@@", contenido.strip("\n"))
    assert "@@" not in texto, re.findall(r"@@[^@]+@@", texto)
    return texto


def leccion(n, titulo, teoria, ejercicios, ensena, retoma):
    _comun.leccion(n, titulo, incrustar(teoria, ARCH_POR_LECCION.get(n, {})), ejercicios, ensena, retoma)


# ---------------------------------------------------------------- 64
_r = cmd(PI.V64, ["composer dump-autoload", "php pruebas.php", "php -l src/ProductoRepositorio.php"])
assert _r[0][1].endswith("Generated autoload files"), _r[0]
SALIDA_PRUEBAS = _r[1][1]
assert SALIDA_PRUEBAS.count("OK ") == 9 and "FALLÓ" not in SALIDA_PRUEBAS, SALIDA_PRUEBAS
assert "No syntax errors detected" in _r[2][1]
ARCH_POR_LECCION[64] = {k: v for k, v in PI.V64.items()} | {"SALIDA": SALIDA_PRUEBAS}
ARCH_POR_LECCION[64]["src/Excepcion/StockInsuficiente.php"] = PI.EXC_STOCK

leccion(64, "Inventario web: diseño y base de datos", r'''
Llegó el momento de juntar todo lo que aprendiste en un proyecto de verdad. Vas a construir, en cuatro lecciones, un **sistema de inventario web**: una aplicación donde un negocio registra sus productos, busca, controla el stock y deja constancia de cada entrada y salida, con inicio de sesión, permisos por rol y una API para que otros programas la usen. Cada pieza ya la conoces; el reto nuevo es **organizarlas** para que el proyecto sea claro y se pueda hacer crecer.

Primero, qué debe hacer (los requisitos). Escríbelos antes de programar:
Listar productos con búsqueda por nombre o código, filtro por categoría y paginación
Crear, editar y borrar productos
Cambiar el stock **solo mediante movimientos** (entradas y salidas con un motivo) para saber siempre quién cambió qué y cuándo. El stock nunca puede quedar negativo
Usuarios con inicio de sesión y tres roles: `lector` (solo mira), `operador` (crea, edita y ajusta el stock) y `admin` (además, borra)
Una API JSON con token para consultar y modificar desde otros programas
Seguridad: contraseñas con hash, consultas preparadas, escapar la salida, protección CSRF

Segundo, los datos (el diseño). Tres tablas, relacionadas como aprendiste en la lección 55:
`usuarios`: `id`, `correo` (único), `nombre`, `clave_hash`, `rol` (solo uno de los tres valores permitidos) y `token_hash` (para la API)
`productos`: `id`, `codigo` (único), `nombre`, `categoria`, `precio` (nunca negativo) y `stock` (nunca negativo)
`movimientos`: `id`, `producto_id`, `usuario_id`, `cantidad` (positiva si entra, negativa si sale), `motivo` y `fecha`

Fíjate en una decisión de diseño importante: **las reglas de los datos viven en la base de datos**, con `CHECK`, `UNIQUE` y claves foráneas, y no solo en el código PHP. Si algún día otro programa escribe en la misma base, o un descuido deja pasar un valor, la base lo rechaza igualmente. Es una red de seguridad.

Tercero, la estructura del proyecto. Lo que se ve desde internet es solo la carpeta `public/`; todo lo demás (el código, la base de datos) queda fuera de su alcance. Esta es la estructura final (hoy creamos la mitad; el resto llega en las próximas lecciones):

```
inventario/
├── composer.json            # autoload: el namespace App\ vive en src/
├── pruebas.php              # pruebas del núcleo
├── datos/                   # aquí se guarda la base de datos SQLite
├── public/index.php         # (lección 65) la única puerta de entrada
├── plantillas/              # (lección 65) el HTML
└── src/
    ├── Basedatos.php        # conexión, tablas y datos de ejemplo
    ├── Producto.php         # el objeto «producto»
    ├── ProductoRepositorio.php   # todo el SQL de los productos
    ├── Excepcion/           # errores con significado propio
    └── ...                  # (lecciones 65 a 67) router, vistas, controladores, seguridad, API
```

Se separa en capas (lecciones 46 y 57): la base de datos y el repositorio no saben nada de HTML ni de HTTP, así se pueden probar solos. Empezamos por ahí, por el núcleo. Primero, `composer.json`, que declara que las clases del namespace `App\` están en `src/` (lección 50):

```
@@composer.json@@
```

`src/Basedatos.php` abre la conexión, activa las claves foráneas y crea las tablas si no existen. También tiene `sembrar`, que pone datos de ejemplo la primera vez (tres usuarios, uno por rol, y cinco productos). Esas contraseñas de ejemplo solo sirven para desarrollar: en un sitio real, el primer administrador se crea con un script, con una clave elegida por la persona, y nunca queda escrita en el código.

```
@@src/Basedatos.php@@
```

`src/Producto.php` es el objeto que representa un producto. Es inmutable (`readonly`, lección 41): para «cambiar» el stock se crea uno nuevo con `conStock`. `desdeFila` convierte una fila de la base (con textos) en un `Producto` con los tipos correctos, y `aArreglo` hace lo contrario, para mostrar o enviar como JSON:

```
@@src/Producto.php@@
```

Los errores del negocio tienen su propia clase (lección 47), para que quien llama pueda distinguirlos. Son tres archivos, de una línea útil cada uno; este es uno de ellos (los otros dos son `ProductoNoEncontrado` y `CodigoDuplicado`):

```
@@src/Excepcion/StockInsuficiente.php@@
```

`src/ProductoRepositorio.php` concentra **todo** el SQL de productos. Tiene `buscar` (con filtros opcionales y paginación, armando el `WHERE` solo con lo que se pide y usando marcadores), `encontrar`, `guardar` (inserta si no hay `id`, actualiza si lo hay, y convierte la violación de `UNIQUE` en una `CodigoDuplicado`), `borrar` y, la pieza más cuidadosa, `ajustarStock`:

```
@@src/ProductoRepositorio.php@@
```

Dos cosas para mirar con atención. En `buscar`, la página pedida se corrige para que esté dentro del rango (`min(max(1, $pagina), $paginas)`), así que pedir la página 99 de 2 muestra la 2. Y en `ajustarStock`, todo ocurre dentro de una transacción (lección 56): se lee el producto, se calcula el nuevo stock, si fuera negativo se lanza `StockInsuficiente`, y solo si todo va bien se actualiza el stock **y** se registra el movimiento. Si algo falla, el `catch` deshace todo y vuelve a lanzar la excepción. Nunca queda un movimiento sin su cambio de stock, ni al revés.

Para saber que el núcleo funciona **antes** de construir encima, escribimos pruebas (lección 51). Aquí se usa el probador de juguete de esa lección (`probar` y `esperar`), con una base en memoria nueva para cada prueba, de modo que no dependen unas de otras:

```
@@pruebas.php@@
```

Se ejecuta con `composer dump-autoload` (genera el autoload) y luego `php pruebas.php`. Esta es la salida real:

```
@@SALIDA@@
```

Las nueve pruebas pasan, y cada nombre dice qué garantiza el núcleo: que la semilla tiene 5 productos en 2 páginas, que se busca por texto y categoría, que una página fuera de rango se corrige, que guardar asigna un id, que un código repetido se rechaza con su excepción, que ajustar el stock deja un movimiento, que **nunca** deja el stock negativo (y no registra nada cuando falla), que ajustar un producto inexistente da error, y que al borrar un producto desaparecen también sus movimientos (por el `ON DELETE CASCADE`).

Este núcleo no sabe nada de la web. Esa es su virtud: en la lección siguiente le pondremos páginas encima sin tocarlo, y más adelante una API, reutilizando exactamente el mismo repositorio.

Errores comunes al empezar un proyecto:
Empezar por el HTML y dejar la base de datos «para después»: acabas con SQL repartido por todas las páginas.
Poner las reglas solo en el formulario: la base de datos debe rechazar lo inválido también.
Cambiar el stock con un `UPDATE` suelto en cualquier parte: se pierde el historial. Aquí solo `ajustarStock` lo toca.
Dejar la base de datos dentro de `public/`: cualquiera podría descargarla.
Saltarse las pruebas del núcleo y descubrir los errores a través de la interfaz web, que es mucho más lenta.

Idea clave: un proyecto se construye por capas, empezando por el núcleo (datos, objetos y reglas) con pruebas propias; la base de datos protege sus propias reglas, y el stock solo cambia a través de movimientos dentro de una transacción.
''', [
 P("¿Qué se imprime?", r'''
$total = 5;
$porPagina = 3;
$pagina = 99;
$paginas = max(1, (int) ceil($total / $porPagina));
$pagina = min(max(1, $pagina), $paginas);
echo $paginas, " ", $pagina;
''', "2 2", "2 99", "1 1"),
 F("Haz que la base de datos rechace por sí misma un stock negativo.", r'''
$pdo = new PDO("sqlite::memory:", options: [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION]);
$pdo->exec("CREATE TABLE productos (stock INTEGER NOT NULL {{CHECK}} (stock >= 0))");
try {
    $pdo->exec("INSERT INTO productos VALUES (-1)");
    echo "guardado";
} catch ({{PDOException}} $e) {
    echo "rechazado";
}
''', ["UNIQUE", "DEFAULT", "TypeError"], "rechazado"),
 O("Ordena la función que ajusta el stock en memoria: calcula el nuevo valor, rechaza si fuera negativo y solo entonces lo guarda. (Se prueba restando 50 a un stock de 10, y luego 4.)", [
   r'function ajustar(array &$stock, int $id, int $cantidad): void {', r'    $nuevo = $stock[$id] + $cantidad;',
   r'    if ($nuevo < 0) {', r'        throw new RuntimeException("Stock insuficiente");', r'    }', r'    $stock[$id] = $nuevo;'],
   "Stock insuficiente 6",
   despues=r'''}
$s = [1 => 10];
try {
    ajustar($s, 1, -50);
} catch (RuntimeException $e) {
    echo $e->getMessage(), " ";
}
ajustar($s, 1, -4);
echo $s[1];'''),
 X("Este producto es inmutable (readonly), pero el programa intenta cambiarle el stock directamente y da un error. Arréglalo creando uno nuevo con conStock.", r'''
final class Producto {
    public function __construct(public readonly string $nombre, public readonly int $stock) {}
    public function conStock(int $stock): self {
        return new self($this->nombre, $stock);
    }
}
$p = new Producto("Teclado", 40);
$p->stock = 5;
echo $p->stock;
''', r'''
final class Producto {
    public function __construct(public readonly string $nombre, public readonly int $stock) {}
    public function conStock(int $stock): self {
        return new self($this->nombre, $stock);
    }
}
$p = new Producto("Teclado", 40);
$p = $p->conStock(5);
echo $p->stock;
''', [([], "5")], "Una propiedad readonly no se modifica; se crea un objeto nuevo."),
 W("Reto: movimientos de stock en memoria. La primera línea es N; después N líneas «id stock» con los productos iniciales; después, comandos hasta el final de la entrada con el formato «ajustar id cantidad motivo». Por cada comando muestra OK id stock-nuevo, o ERROR No existe el producto ID, o ERROR Stock insuficiente: hay S y se piden C (C en positivo). Un comando fallido no cambia nada ni cuenta. Al final muestra Movimientos: K (los que sí se hicieron).", [
   r'''
$n = (int) trim(fgets(STDIN));
$stock = [];
for ($i = 0; $i < $n; $i++) {
    [$id, $cantidad] = explode(" ", trim(fgets(STDIN)));
    $stock[(int) $id] = (int) $cantidad;
}
$movimientos = [];
while (($linea = fgets(STDIN)) !== false) {
    [$orden, $id, $cantidad, $motivo] = explode(" ", trim($linea), 4);
    $id = (int) $id;
    $cantidad = (int) $cantidad;
    if (!isset($stock[$id])) {
        echo "ERROR No existe el producto $id\n";
        continue;
    }
    $nuevo = $stock[$id] + $cantidad;
    if ($nuevo < 0) {
        echo "ERROR Stock insuficiente: hay {$stock[$id]} y se piden " . abs($cantidad) . "\n";
        continue;
    }
    $stock[$id] = $nuevo;
    $movimientos[] = [$id, $cantidad, $motivo];
    echo "OK $id $nuevo\n";
}
echo "Movimientos: ", count($movimientos);
'''],
   [(["2", "1 40", "2 100", "ajustar 1 -5 Venta", "ajustar 1 -999 Error", "ajustar 9 1 Compra", "ajustar 2 25 Compra grande"],
     "OK 1 35\nERROR Stock insuficiente: hay 35 y se piden 999\nERROR No existe el producto 9\nOK 2 125\nMovimientos: 2"),
    (["1", "1 0", "ajustar 1 -1 x"], "ERROR Stock insuficiente: hay 0 y se piden 1\nMovimientos: 0"), (["0"], "Movimientos: 0")],
   "Calcula el stock nuevo y solo si no es negativo guárdalo y anota el movimiento."),
], "Cómo se empieza un proyecto: requisitos, diseño de tablas (con `CHECK`, `UNIQUE` y claves foráneas), estructura de carpetas con solo `public/` visible, `composer.json` con autoload PSR-4, una clase `Basedatos`, un objeto `Producto` inmutable, un repositorio con búsqueda, paginación y `ajustarStock` dentro de una transacción, excepciones propias y pruebas del núcleo antes de construir la web.",
   "PDO, repositorio y transacciones (lecciones 52 a 57), Composer y pruebas (lecciones 50 y 51), excepciones (lección 47) y objetos inmutables (lección 41).")

# ---------------------------------------------------------------- 65
E.escenario65()
ARCH_POR_LECCION[65] = dict(PI.WEB)

leccion(65, "Inventario: páginas, búsqueda y paginación", r'''
Con el núcleo probado, le ponemos la cara web: páginas para listar, buscar, crear, editar y ajustar el stock de los productos. La idea es **no tocar** nada de lo anterior: la capa web solo usa el repositorio. Las piezas nuevas:

`public/index.php`: la única puerta de entrada (front controller, lección 63). Todo lo que pide el navegador pasa por aquí
`src/Router.php`: el enrutador de la lección 63, con los mismos patrones `{id:\d+}`; ahora lo usan las páginas y, más adelante, la API
`src/Vista.php` y las plantillas: arman el HTML escapando todo (lecciones 38 y 34)
`src/Validador.php`: valida los datos de los formularios
`src/Controlador/ProductoControlador.php`: une todo: recibe la petición, usa el repositorio y devuelve una respuesta

El enrutador es el que ya conoces. Devuelve siempre `[código, cuerpo, cabeceras]`: el cuerpo es un texto (una página) o un arreglo (que se convierte en JSON, útil para la API de la lección 67):

```
@@src/Router.php@@
```

La vista guarda las variables compartidas (el usuario, la función `puede`, el campo del token CSRF; hoy valen valores neutros y en la lección 66 cobrarán vida). `render` ejecuta una plantilla con `extract` y el buffer de salida (lección 38) y le da la función `$e` para escapar. `pagina` envuelve el resultado en el `layout`, y de paso saca el **mensaje flash** de la sesión: un aviso que se muestra una sola vez (por ejemplo «Producto creado») y se borra al mostrarse:

```
@@src/Vista.php@@
```

El validador devuelve los errores por campo y, a la vez, un `Producto` ya limpio. Observa los detalles: el código se pasa a mayúsculas y se comprueba con una expresión regular; el precio acepta la coma decimal (`7,9`) convirtiéndola a punto antes de validar; y el stock solo se pide al crear, porque después **solo** cambia con movimientos:

```
@@src/Validador.php@@
```

El controlador. Cada método corresponde a una acción y devuelve la respuesta. Mira estos patrones, que son los de casi toda aplicación web:
`crear` y `actualizar` validan; si hay errores, vuelven a mostrar el formulario con **código 422**, los errores junto a cada campo y lo que la persona escribió (`datos => $_POST`); si todo está bien, guardan y **redirigen con 303** (Post/Redirect/Get, lección 35) dejando un mensaje flash
Un código de producto repetido, que el repositorio avisa con `CodigoDuplicado`, se convierte en un error del campo `codigo`
`ajustar` valida, y los errores de negocio (`StockInsuficiente`, `ProductoNoEncontrado`) se muestran como un aviso rojo, sin romper nada
Para el usuario que hace el movimiento recibe una función (`$usuarioId`), de modo que no depende de cómo se identifique la persona (hoy devuelve `null`)

```
@@src/Controlador/ProductoControlador.php@@
```

Las plantillas son HTML casi puro, con `<?= $e(...) ?>` en cada dato que viene de fuera. El `layout` envuelve todas las páginas:

```
@@plantillas/layout.phtml@@
```

La lista tiene el buscador (que conserva lo escrito y la categoría elegida), la tabla, los botones que dependen del permiso (`$puede("editar")`; hoy siempre verdadero) y la paginación. Los enlaces «Anterior» y «Siguiente» se arman con `http_build_query`, para conservar la búsqueda al cambiar de página:

```
@@plantillas/lista.phtml@@
```

```
@@plantillas/formulario.phtml@@
```

```
@@plantillas/mensaje.phtml@@
```

Y el punto de entrada. Crea la base de datos (y la siembra), arma los objetos, registra las rutas y escribe la respuesta. Fíjate en que las rutas más específicas (`/productos/nuevo`) van **antes** que las generales con parámetro (lección 63):

```
@@public/index.php@@
```

Para probarlo en tu computadora, desde la carpeta del proyecto: `composer dump-autoload` y luego `php -S localhost:8000 -t public public/index.php`, y abre `http://localhost:8000` en el navegador.

Qué se comprobó con un servidor real, petición por petición:
`GET /` redirige (303) a `/productos`
`/productos` muestra `Página 1 de 2 (5 productos)` con Teclado, Ratón y Monitor, y el enlace «Siguiente»; `?pagina=2` muestra Cable HDMI y Webcam con el enlace «Anterior»
`?q=ratón` muestra solo el Ratón (`P002`); `?categoria=Pantallas` solo el Monitor, con la categoría seleccionada en la lista
Crear un producto con el código en minúsculas `p006`, el nombre `Alfombrilla <b>` y el precio `7,9` responde 303; al seguir la redirección aparece el aviso `Producto creado`, el código `P006`, el nombre **escapado** (`Alfombrilla &lt;b&gt;`) y el precio `7.90`; al recargar, el aviso ya no está
Un formulario con todo mal responde `422` con los cuatro mensajes de error; un código repetido responde `422` con `Ya existe un producto con ese código` y los datos escritos siguen en los campos
Ajustar el stock del producto 1 en −5 responde 303 y la página de edición muestra el movimiento `-5 (Venta)`; pedir −999 responde con el aviso `Stock insuficiente: hay 35 y se piden 999` y el stock queda igual
Editar y borrar funcionan, y un producto borrado da `404`; una ruta que no existe da `404` y un método no permitido (`PUT /productos`) da `405` con la cabecera `Allow`

Observa cómo se juntan las defensas que ya conoces: **validar** al recibir, **consultas preparadas** en el repositorio, **escapar** en las plantillas (el nombre con `<b>` se ve como texto), **redirigir** tras cada POST y mensajes **flash** que no se repiten al recargar. Todavía hay un hueco enorme: cualquiera puede entrar y borrar. De eso se ocupa la próxima lección.

Errores comunes:
Poner SQL o HTML dentro del controlador: el SQL va en el repositorio, el HTML en las plantillas.
Olvidar `$e(...)` en una sola variable de una plantilla: basta una para abrir un XSS.
Responder `200` cuando el formulario tiene errores (el código correcto es `422`).
Mostrar de nuevo el formulario vacío tras un error, en vez de conservar lo escrito.
Redirigir después de un POST olvidando el `exit` (aquí se evita porque el controlador **devuelve** la redirección y solo el punto de entrada escribe la respuesta).

Idea clave: la capa web solo orquesta: el router elige un controlador, el controlador valida y usa el repositorio, y la plantilla escapa y muestra; los errores se muestran con 422 conservando lo escrito, y tras cada acción exitosa se redirige con un mensaje flash.
''', [
 P("¿Qué se imprime?", r'''
echo http_build_query(["q" => "ratón", "categoria" => "", "pagina" => 2]);
''', "q=rat%C3%B3n&categoria=&pagina=2", "q=ratón&pagina=2", "q=rat%C3%B3n&pagina=2"),
 F("Lee el mensaje flash de la sesión y bórralo para que se muestre una sola vez.", r'''
$_SESSION["flash"] = ["ok", "Producto creado"];
$flash = $_SESSION["flash"] {{??}} null;
{{unset}}($_SESSION["flash"]);
echo $flash[1], " | ", isset($_SESSION["flash"]) ? "sigue" : "ya no está";
''', ["isset", "?:", "empty"], "Producto creado | ya no está"),
 O("Ordena el programa que valida la cantidad de un ajuste de stock: limpia el texto, lo convierte a entero, decide si hay error y muestra el resultado.", [
   r'$_POST = ["cantidad" => " -5 ", "motivo" => "Venta"];', r'$cantidad = filter_var(trim($_POST["cantidad"]), FILTER_VALIDATE_INT);',
   r'$errores = $cantidad === false || $cantidad === 0 ? ["cantidad" => "inválida"] : [];',
   r'echo $errores ? "error" : "ok " . $cantidad;'], "ok -5"),
 X("Este programa debería aceptar el precio «7,9» (con coma decimal) y mostrar 7.9, pero lo rechaza como inválido. Arréglalo.", r'''
$texto = trim(fgets(STDIN));
$precio = filter_var($texto, FILTER_VALIDATE_FLOAT);
echo $precio === false || $precio < 0 ? "inválido" : $precio;
''', r'''
$texto = trim(fgets(STDIN));
$precio = filter_var(str_replace(",", ".", $texto), FILTER_VALIDATE_FLOAT);
echo $precio === false || $precio < 0 ? "inválido" : $precio;
''', [(["7,9"], "7.9"), (["12"], "12"), (["abc"], "inválido"), (["-3"], "inválido")], "Antes de validar, la coma decimal debe convertirse en punto."),
 W("Reto: la ventana de páginas de una paginación. Lee líneas «actual total» hasta el final de la entrada. Muestra, separados por un espacio, la primera y la última página, la actual y las dos vecinas, con la actual entre corchetes. Si entre dos números mostrados faltan varias páginas, escribe … ; si falta una sola, muestra esa página. Ejemplos: 5 de 10 → 1 … 4 [5] 6 … 10; 1 de 5 → [1] 2 … 5.", [
   r'''
while (($linea = fgets(STDIN)) !== false) {
    [$actual, $total] = array_map("intval", explode(" ", trim($linea)));
    $paginas = array_unique(array_filter([1, $actual - 1, $actual, $actual + 1, $total], fn($p) => $p >= 1 && $p <= $total));
    sort($paginas);
    $salida = [];
    $anterior = 0;
    foreach ($paginas as $pagina) {
        if ($anterior !== 0 && $pagina - $anterior === 2) {
            $salida[] = (string) ($anterior + 1);
        } elseif ($anterior !== 0 && $pagina - $anterior > 2) {
            $salida[] = "…";
        }
        $salida[] = $pagina === $actual ? "[" . $pagina . "]" : (string) $pagina;
        $anterior = $pagina;
    }
    echo implode(" ", $salida), "\n";
}
'''],
   [(["1 1", "1 5", "3 5", "5 10", "10 10", "4 6", "2 3"], "[1]\n[1] 2 … 5\n1 2 [3] 4 5\n1 … 4 [5] 6 … 10\n1 … 9 [10]\n1 2 3 [4] 5 6\n1 [2] 3")],
   "Junta las páginas a mostrar, ordénalas y entre cada par decide si falta una página (se muestra) o varias (se escribe …)."),
], "La capa web del proyecto: front controller, `Router` que devuelve `[código, cuerpo, cabeceras]`, `Vista` con plantillas y mensajes flash, `Validador` con errores por campo, un controlador que usa el repositorio, respuestas `422` que conservan lo escrito, Post/Redirect/Get, búsqueda y paginación con `http_build_query`, y cómo ejecutar el proyecto con `php -S`.",
   "El núcleo del proyecto (lección 64), router y REST (lección 63), plantillas (lección 38), validación y escape (lección 34) y Post/Redirect/Get (lección 35).")

# ---------------------------------------------------------------- 66
E.escenario66()
ARCH_POR_LECCION[66] = dict(PI.SEGURIDAD)

leccion(66, "Inventario: inicio de sesión, roles y seguridad", r'''
Ahora cerramos el hueco más grande: la aplicación funciona, pero cualquier persona puede entrar y borrar todo. Esta lección agrega la identidad (quién eres), la autorización (qué puedes hacer) y las defensas de las lecciones 58 a 60, **sin cambiar** los controladores de productos de la lección anterior. Eso es posible por cómo los armamos: las rutas se registran con `$proteger("accion", ...)`, que hasta ahora no hacía nada, y la vista recibe la función `$puede` y el campo del token CSRF. Solo hay que darles vida desde el punto de entrada, y agregar cuatro archivos nuevos.

Los tres roles y sus permisos (la matriz de autorización) están en `Auth`:

```
Acción     lector   operador   admin
ver          sí        sí        sí
crear        no        sí        sí
editar       no        sí        sí
ajustar      no        sí        sí
borrar       no        no        sí
api          sí        sí        sí
```

La clase `Auth` guarda esa matriz y ofrece lo necesario: `puede($rol, $accion)` (una función estática, fácil de probar sola), `intentar` (comprueba correo y clave con `password_verify`, devolviendo el usuario o `null`), `iniciar` (cambia el id de la sesión y guarda los datos mínimos del usuario) y `cerrar`. Fíjate en las decisiones que aprendiste en la lección 59: un solo mensaje para cualquier fallo, un hash de relleno cuando el correo no existe (para que tarde parecido), y que en la sesión solo se guardan el id, el nombre, el correo y el rol, **nunca** el hash:

```
@@src/Auth.php@@
```

`Csrf` genera el token (en la sesión), lo entrega como un campo oculto ya armado y lo verifica con `hash_equals`, rechazando un token vacío o ausente (el error típico de la lección 60):

```
@@src/Csrf.php@@
```

`AuthControlador` y la plantilla de entrada. Para entrar, el formulario trae su propio token. Un fallo da `401` con el mismo mensaje siempre, y conserva el correo escrito:

```
@@src/Controlador/AuthControlador.php@@
```

```
@@plantillas/login.phtml@@
```

Y el punto de entrada, que ahora arma todo: sesión endurecida (modo estricto, cookie `HttpOnly` y `SameSite`), cabeceras de seguridad, las funciones compartidas con las plantillas y el protector de rutas. Lo importante, por orden:
`$proteger("accion", $manejador)` devuelve un manejador que primero pregunta `Auth::puede($auth->rol(), $accion)` y, si no, responde `403` en vez de ejecutar el controlador
La **guardia** que se aplica a toda petición, en este orden: primero, si es un `POST` sin un token CSRF válido, `403`; después, si no hay sesión (y no se pide `/login`), redirige al login; y solo si pasa las dos, se despacha la ruta
Las plantillas muestran solo los botones que el rol permite (`$puede("borrar")`), pero **eso es comodidad, no seguridad**: la seguridad real está en el protector de cada ruta. Un botón escondido no impide que alguien envíe la petición a mano

```
@@public/index.php@@
```

Probado con un servidor real y una sola persona iniciando sesión con distintos roles, en este orden:
Sin sesión, `/productos` redirige al login (303). El formulario de entrada trae un token CSRF
Un `POST /login` **sin** token responde `403 Falta o no coincide el token de seguridad`
Con token pero clave equivocada responde `401 Credenciales inválidas` y conserva el correo escrito
Eva (lector) entra con su clave y es redirigida; ve la lista con `Sesión: Eva (lector)` pero **sin** los enlaces de nuevo, editar, ajustar ni borrar
`/productos/nuevo` y un `POST /productos` con token válido responden `403 Tu rol no puede hacer esto`; el mismo `POST` sin token responde `403` por el CSRF
Eva cierra sesión (`POST /logout` con token) y la página de entrada muestra `Sesión cerrada`
Luis (operador) entra y ve nuevo, editar y ajustar pero no borrar; crea el producto `P010 Auriculares` (303) y aparece en la búsqueda; pero intentar borrar el producto 1 da `403`
Ana (admin) entra, ve el botón de borrar, elimina el producto 6 (los Auriculares) y después pedir su edición da `404`
La respuesta de una página lleva las cabeceras `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff` y `Content-Security-Policy: default-src 'self'`

Con eso, esta es la lista de lo que la aplicación **ya** hace bien: las contraseñas se guardan con hash; todas las consultas son preparadas; todo lo que se muestra se escapa; cada formulario lleva token CSRF; la sesión cambia de id al entrar y se destruye al salir; y cada acción comprueba el permiso del rol en el servidor.

Y esto es lo que **todavía** le falta para un sitio de verdad, para que lo tengas presente:
Límite de intentos de acceso por cuenta y por dirección IP (lección 59)
Restablecer la contraseña con un enlace de un solo uso
HTTPS y la cookie `secure` (en desarrollo local no se usan)
Un registro de auditoría más completo (quién hizo qué en cada pantalla, no solo en el stock)
Expiración de la sesión por inactividad (lección 60)
Un mecanismo para crear el primer administrador sin contraseñas escritas en el código

Errores comunes:
Esconder botones y creer que eso protege: se debe comprobar el permiso en el servidor, en cada acción.
Olvidar el protector en una ruta nueva: por eso conviene que registrar una ruta sin él sea la excepción visible. En este diseño, todo pasa por `$proteger("accion", ...)`.
Comprobar el rol leyendo algo que el visitante puede cambiar (una cookie o un campo del formulario) en lugar de la sesión del servidor.
Verificar el CSRF solo en algunos formularios.
Guardar en la sesión datos de más (el hash de la contraseña) o fiarse de datos viejos: el rol de la sesión es el que tenía la persona al entrar.
Confundir `401` (no sabemos quién eres) con `403` (sé quién eres, pero no puedes hacer esto).

Idea clave: la seguridad se agrega por capas sin tocar la lógica: un protector por ruta que comprueba el permiso del rol, una guardia que revisa el token CSRF y la sesión antes de despachar, y sesiones y cabeceras endurecidas; los botones escondidos son comodidad, la comprobación del servidor es la defensa.
''', [
 P("¿Qué se imprime?", r'''
function puede(?string $rol, string $accion): bool {
    $permisos = ["admin" => ["ver", "borrar"], "lector" => ["ver"]];
    return $rol !== null && in_array($accion, $permisos[$rol] ?? [], true);
}
var_dump(puede("lector", "borrar"), puede("admin", "borrar"), puede(null, "ver"), puede("jefe", "ver"));
''', "bool(false)\nbool(true)\nbool(false)\nbool(false)", "bool(true)\nbool(true)\nbool(false)\nbool(false)", "bool(false)\nbool(true)\nbool(true)\nbool(true)"),
 F("Comprueba el token CSRF recibido contra el de la sesión, rechazando un token vacío.", r'''
$esperado = "a1b2c3";
$recibido = "a1b2c3";
echo $esperado !== "" && {{hash_equals}}($esperado, {{$recibido}}) ? "aceptado" : "rechazado";
''', ["md5", "strcmp", "$esperado"], "aceptado"),
 O("Ordena la guardia de la aplicación: primero el token CSRF de los POST, después la sesión, y al final se despacha la ruta.", [
   r'    if ($metodo === "POST" && !$csrfOk) { return "403"; }', r'    if (!$logueado) { return "303 /login"; }', r'    return "200";'],
   "403 303 /login 200",
   antes=r'function guardia(string $metodo, bool $csrfOk, bool $logueado): string {',
   despues=r'''}
echo guardia("POST", false, false), " ", guardia("GET", false, false), " ", guardia("GET", false, true);'''),
 X("Esta función debería permitir borrar solo al administrador, pero deja borrar a cualquiera que haya iniciado sesión. Arréglala comprobando el rol.", r'''
function borrar(?string $rol): string {
    if ($rol === null) {
        return "al login";
    }
    return "borrado";
}
$rol = trim(fgets(STDIN));
echo borrar($rol === "" ? null : $rol);
''', r'''
function borrar(?string $rol): string {
    if ($rol === null) {
        return "al login";
    }
    if ($rol !== "admin") {
        return "prohibido";
    }
    return "borrado";
}
$rol = trim(fgets(STDIN));
echo borrar($rol === "" ? null : $rol);
''', [(["admin"], "borrado"), (["operador"], "prohibido"), ([""], "al login"), (["lector"], "prohibido")], "Estar identificado no basta: hay que comprobar qué rol tiene."),
 W("Reto: matriz de permisos. La primera línea es N; después N líneas con el formato «rol:accion1,accion2,…»; después, consultas «rol accion» hasta el final de la entrada. Por cada consulta muestra permitido o prohibido (un rol que no existe siempre es prohibido; la palabra «ninguno» como rol significa que no hay sesión y siempre es prohibido).", [
   r'''
$n = (int) trim(fgets(STDIN));
$permisos = [];
for ($i = 0; $i < $n; $i++) {
    [$rol, $acciones] = explode(":", trim(fgets(STDIN)), 2);
    $permisos[$rol] = $acciones === "" ? [] : explode(",", $acciones);
}
while (($linea = fgets(STDIN)) !== false) {
    [$rol, $accion] = explode(" ", trim($linea));
    echo $rol !== "ninguno" && in_array($accion, $permisos[$rol] ?? [], true) ? "permitido" : "prohibido", "\n";
}
'''],
   [(["3", "lector:ver", "operador:ver,crear,ajustar", "admin:ver,crear,ajustar,borrar",
      "lector ver", "lector borrar", "operador ajustar", "operador borrar", "admin borrar", "jefe ver", "ninguno ver"],
     "permitido\nprohibido\npermitido\nprohibido\npermitido\nprohibido\nprohibido"), (["1", "ayudante:", "ayudante ver"], "prohibido")],
   "Guarda un arreglo de acciones por rol y consulta con in_array y ?? para los roles que no existan."),
], "Autenticación y autorización en el proyecto: la matriz de permisos por rol, una clase `Auth` (`intentar`, `iniciar`, `cerrar`, `puede`), `Csrf`, el protector por ruta `$proteger`, la guardia que revisa CSRF y sesión antes de despachar, sesiones y cabeceras endurecidas, botones según el permiso (comodidad, no seguridad), y la lista de lo que aún falta para producción.",
   "Contraseñas con hash y login (lección 59), CSRF y sesiones seguras (lección 60), roles y permisos con funciones (lecciones 17 y 21) y el proyecto de las lecciones 64 y 65.")

# ---------------------------------------------------------------- 67
E.escenario67()
ARCH_POR_LECCION[67] = dict(PI.API)

leccion(67, "Inventario: la API, pruebas y puesta en producción", r'''
Última lección del curso. El inventario ya tiene su cara web; ahora le agregamos una **API JSON** para que otros programas (una aplicación móvil, una hoja de cálculo, el sistema de la contabilidad) lo usen, y cerramos con lo que falta para llevarlo a un servidor de verdad. Lo mejor es que la API **reutiliza todo**: el mismo repositorio, el mismo validador, el mismo router y los mismos permisos. Solo hay dos archivos nuevos y unas líneas en el punto de entrada.

Autenticación de la API. Las páginas usan sesiones con cookies, pero un programa que llama a una API no tiene un navegador que guarde cookies. Lo habitual es un token: una clave larga que el programa envía en cada petición en la cabecera `Authorization: Bearer <token>`. El flujo:
El programa pide un token con su correo y su clave (`POST /api/v1/token`); si son correctos, el servidor crea un token **aleatorio** de 64 caracteres (`bin2hex(random_bytes(32))`) y lo entrega **una sola vez**
En la base de datos se guarda solo su **huella** (`hash("sha256", $token)`), como con las contraseñas: si alguien roba la base, no puede usar los tokens. Para un valor tan aleatorio y largo basta un hash rápido como SHA-256 (las contraseñas necesitan `password_hash` porque las personas eligen claves cortas y predecibles)
En cada petición siguiente, el servidor calcula la huella del token recibido y busca al usuario que la tenga
Pedir un token nuevo reemplaza al anterior (se puede «cerrar la sesión» de la API generando otro)

```
@@src/TokenApi.php@@
```

El controlador de la API. Cada método devuelve `[código, datos, cabeceras]`, igual que las páginas; el punto de entrada se encarga de escribir el JSON. Fíjate en cuánto del código ya lo conocías:

```
@@src/Controlador/ApiControlador.php@@
```

Los códigos de estado siguen la lección 61: `400` JSON roto, `401` credenciales o token inválidos, `403` rol sin permiso, `404` no existe, `409` conflicto (código repetido o stock insuficiente: la petición es válida pero choca con el estado actual), `422` datos inválidos con los campos.

El punto de entrada final suma el manejo de tokens y las rutas de la API. Hay un envoltorio, `$apiProtegida`, parecido a `$proteger`, pero que identifica con el token y responde en JSON: `401` con `WWW-Authenticate: Bearer` si el token falta o no existe, y `403` si el rol no tiene permiso. Las rutas de `/api/` **no usan CSRF ni sesión**, porque el navegador no envía solo la cabecera `Authorization` (lección 60); la guardia las deja pasar para que las proteja el token:

```
@@public/index.php@@
```

Probado con un servidor real, con tres personas (lector, operador y admin) usando la API, en este orden:
`POST /api/v1/token` con la clave equivocada → `401 Credenciales inválidas`; con JSON roto → `400`
El lector y el operador piden su token (cada uno de 64 caracteres; se devuelve también el rol)
Sin token, o con uno inventado, `GET /api/v1/productos` → `401`
Con el token del lector: la lista (`"total":5` y tres productos por página, `"paginas":2`), la búsqueda `?q=ratón` (solo el Ratón), un producto por id (`P001 Teclado`) y `404 {"error":"No existe"}` si no existe
El lector intenta crear un producto → `403 Tu rol no puede hacer esto`
El operador crea `P007 Micrófono` (código en minúsculas, normalizado a `P007`) → `201` con `Location: /api/v1/productos/6`; repetirlo → `409` (el código ya existe); con datos inválidos → `422` con los campos con error
El operador ajusta el stock del producto 1 en −5 → `200` y el stock queda en 35; en −999 → `409 Stock insuficiente: hay 35 y se piden 999`; con una cantidad 0 y sin motivo → `422`; el lector intenta ajustarlo → `403`
`PATCH /api/v1/productos/1` → `405` con `Allow: GET`
El admin pide su token y consulta la página 2: aparecen `P004`, `P005` y el nuevo `P007`
Y la parte web sigue igual: `GET /productos` sin sesión redirige al login

Pruebas y mantenimiento. El núcleo tiene `pruebas.php` (lección 64). En un proyecto real, esas pruebas pasarían a PHPUnit (lección 51) y se agregarían pruebas de la API y de los permisos, de modo que cada cambio se compruebe en segundos. Una regla útil: cada vez que encuentres un error, primero escribe la prueba que lo reproduce.

Puesta en producción. Esta es la lista de comprobación antes de publicar el sistema, reuniendo todo el curso:

Código y dependencias
`composer install --no-dev --optimize-autoloader` en el servidor (sin paquetes de desarrollo y con un autoload más rápido); `vendor/` no se sube a Git, pero sí `composer.lock`
Todas las contraseñas y rutas sensibles fuera del código, en variables de entorno o un archivo fuera de `public/`

Servidor
Solo `public/` accesible desde internet; el servidor web (Apache o Nginx) envía todas las peticiones a `public/index.php`. `php -S` es solo para desarrollar
HTTPS obligatorio, con la cookie de sesión `secure` y la cabecera `Strict-Transport-Security`
`display_errors` apagado y los errores en un archivo de registro; PHP actualizado
Permisos de archivos mínimos: la carpeta `datos/` escribible por el servidor y nada más

Datos
Copias de seguridad automáticas y **probadas** (restaurar al menos una vez para comprobar que sirven)
Para más usuarios simultáneos, pasar de SQLite a MySQL o PostgreSQL: solo cambia la clase `Basedatos` (el DSN) y los pequeños detalles del SQL, porque el resto trabaja con el repositorio
Crear el primer administrador con un script y una clave elegida; eliminar los usuarios de ejemplo

Seguridad (las lecciones 58 a 60)
Límite de intentos de acceso, restablecer contraseña con enlace de un solo uso, expiración de sesión, y revisar el código buscando los siete destinos de un dato: HTML, SQL, ruta, comando, URL, sesión y contraseña

Operación
Registro de lo que ocurre, para entender los fallos; avisos si algo se rompe
Un proceso para actualizar sin perder datos (migraciones de la base de datos, en lugar de modificarla a mano)

Qué sigue. Con lo que sabes, estás listo para dar el salto a un framework como Laravel o Symfony. Verás que todo te resulta familiar: enrutadores, controladores, plantillas, validación, middleware, repositorios, Composer, PDO, sesiones, pruebas. Los frameworks no te quitan el trabajo, te lo dan hecho y probado, y tú ahora sabes qué hay debajo. Otras direcciones para seguir: probar más a fondo con PHPUnit, automatizar las pruebas en cada subida a GitHub, empaquetar con Docker, o aprender JavaScript para páginas más interactivas que usen tu API.

El camino que recorriste, en un mapa:
Fundamentos (lecciones 1 a 10): variables, tipos, operadores, condicionales y ciclos
Datos (11 a 16): arreglos indexados, asociativos y anidados, y sus funciones
Funciones (17 a 23): tipos, argumentos, alcance, callbacks y recursión
Texto, fechas y archivos (24 a 30): cadenas, formato, expresiones regulares, fechas, archivos, JSON y CSV
La web (31 a 38): HTML, formularios, validación, cabeceras, cookies, sesiones y plantillas
Objetos (39 a 48): clases, herencia, interfaces, traits, enums, excepciones y métodos mágicos
Organización (49 a 51): namespaces, Composer, estilo y pruebas
Bases de datos (52 a 57): PDO, consultas preparadas, CRUD, relaciones, transacciones y repositorios
Seguridad (58 a 60): los ataques comunes y sus defensas
APIs (61 a 63): servir y consumir JSON, y un router REST
Proyecto (64 a 67): un sistema completo que junta todo lo anterior

Errores comunes en esta etapa:
Guardar el token en claro en la base de datos (guarda solo su huella).
Aceptar el token en la dirección (`?token=...`): queda en los registros y en el historial; va en una cabecera.
Dejar la API sin permisos porque «la usan solo programas»: los permisos se comprueban igual que en la web.
Responder `401` cuando falta permiso (corresponde `403`) o `200` con un error en el cuerpo.
Publicar sin haber probado cómo se restaura una copia de seguridad.
Considerar «terminado» un sistema que nadie ha revisado con ojos de atacante.

Idea clave: la API reutiliza el repositorio, el validador, el router y los permisos del proyecto; se identifica con un token aleatorio del que solo se guarda la huella, responde con los códigos de estado correctos, y antes de publicar se repasa una lista de comprobación de código, servidor, datos, seguridad y operación.
''', [
 P("¿Qué se imprime?", r'''
$huella = hash("sha256", "abc");
echo substr($huella, 0, 8), " ", strlen($huella);
''', "ba7816bf 64", "ba7816bf 32", "a9993e36 40"),
 F("Extrae el token de la cabecera Authorization si empieza con «Bearer ».", r'''
$cabecera = "Bearer abc123";
$token = {{str_starts_with}}($cabecera, "Bearer ") ? {{substr}}($cabecera, 7) : "";
echo $token;
''', ["strpos", "explode", "trim"], "abc123"),
 O("Ordena el programa: quita «Bearer » de la cabecera, calcula la huella del token y muestra sus primeros 6 caracteres.", [
   r'$cabecera = "Bearer secreto";', r'$token = substr($cabecera, 7);', r'$huella = hash("sha256", $token);', r'echo substr($huella, 0, 6);'],
   hashlib.sha256(b"secreto").hexdigest()[:6]),
 X("Esta función debería responder 403 cuando el rol no tiene permiso para crear (401 significa «no sé quién eres»), pero responde 401. Arréglala.", r'''
function respuestaCrear(?string $rol): int {
    if ($rol === null) {
        return 401;
    }
    if (!in_array($rol, ["operador", "admin"], true)) {
        return 401;
    }
    return 201;
}
$rol = trim(fgets(STDIN));
echo respuestaCrear($rol === "" ? null : $rol);
''', r'''
function respuestaCrear(?string $rol): int {
    if ($rol === null) {
        return 401;
    }
    if (!in_array($rol, ["operador", "admin"], true)) {
        return 403;
    }
    return 201;
}
$rol = trim(fgets(STDIN));
echo respuestaCrear($rol === "" ? null : $rol);
''', [(["operador"], "201"), (["lector"], "403"), ([""], "401"), (["admin"], "201")], "Estar identificado y no tener permiso es otro caso."),
 W("Reto: simulador de la API del inventario. La primera línea es N; después N líneas «token rol» con los tokens válidos; después, peticiones «MÉTODO ruta token» (el token puede ser «-» si no se envía) hasta el final de la entrada. Muestra el código de estado: 404 si la ruta no existe; 405 si existe con otro método; 401 si el token falta o no es válido; 403 si el rol no tiene permiso; y si todo va bien, 200 (o 201 al crear). Rutas: GET /productos (permiso ver: todos los roles); POST /productos (crear: operador y admin; responde 201); GET /productos/{id numérico} (ver); POST /productos/{id numérico}/stock (ajustar: operador y admin).", [
   r'''
$n = (int) trim(fgets(STDIN));
$tokens = [];
for ($i = 0; $i < $n; $i++) {
    [$token, $rol] = explode(" ", trim(fgets(STDIN)));
    $tokens[$token] = $rol;
}
$rutas = [
    ["GET", '#^/productos$#', "ver", 200],
    ["POST", '#^/productos$#', "crear", 201],
    ["GET", '#^/productos/\d+$#', "ver", 200],
    ["POST", '#^/productos/\d+/stock$#', "ajustar", 200],
];
$permisos = ["lector" => ["ver"], "operador" => ["ver", "crear", "ajustar"], "admin" => ["ver", "crear", "ajustar", "borrar"]];
while (($linea = fgets(STDIN)) !== false) {
    [$metodo, $ruta, $token] = explode(" ", trim($linea));
    $coincide = false;
    $resultado = null;
    foreach ($rutas as [$m, $regex, $accion, $codigoOk]) {
        if (preg_match($regex, $ruta)) {
            $coincide = true;
            if ($m === $metodo) {
                $resultado = [$accion, $codigoOk];
                break;
            }
        }
    }
    if (!$coincide) {
        echo "404\n";
    } elseif ($resultado === null) {
        echo "405\n";
    } elseif (!isset($tokens[$token])) {
        echo "401\n";
    } elseif (!in_array($resultado[0], $permisos[$tokens[$token]], true)) {
        echo "403\n";
    } else {
        echo $resultado[1], "\n";
    }
}
'''],
   [(["2", "tl lector", "to operador", "GET /productos tl", "GET /productos -", "GET /productos zz", "POST /productos tl", "POST /productos to",
      "GET /productos/7 tl", "GET /productos/abc tl", "POST /productos/7/stock to", "POST /productos/7/stock tl", "DELETE /productos to", "PUT /otra to"],
     "200\n401\n401\n403\n201\n200\n404\n200\n403\n405\n404")],
   "Primero decide si la ruta existe (404) y con qué método (405); después el token (401) y por último el permiso (403)."),
], "La API del proyecto: tokens aleatorios de los que solo se guarda la huella SHA-256, `Authorization: Bearer`, un envoltorio de rutas para la API, códigos `400`, `401`, `403`, `404`, `409`, `422` y `405` con `Allow`, reutilizar repositorio, validador, router y permisos, las pruebas, la lista de comprobación para producción, qué estudiar después y el mapa de todo el curso.",
   "Todo el curso: PDO y repositorio (lecciones 52 a 57), seguridad (lecciones 58 a 60), API y router (lecciones 61 a 63) y las tres lecciones anteriores del proyecto.")
