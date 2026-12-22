"""Bloque H (1.ª parte) — Programación orientada a objetos (lecciones 39 a 43)."""
from comun import *

# ---------------------------------------------------------------- 39
ej(r'''
<?php
class Persona {
    public string $nombre = "";
    public int $edad = 0;

    public function saludar(): string {
        return "Hola, soy {$this->nombre} y tengo {$this->edad} años";
    }

    public function cumplirAnios(): void {
        $this->edad++;
    }
}
$ana = new Persona();
$ana->nombre = "Ana";
$ana->edad = 20;
$luis = new Persona();
$luis->nombre = "Luis";
echo $ana->saludar(), "\n";
$ana->cumplirAnios();
echo $ana->edad, " ", $luis->edad, "\n";
var_dump($ana instanceof Persona, $ana instanceof stdClass);
echo get_class($ana), "\n";
''', "Hola, soy Ana y tengo 20 años\n21 0\nbool(true)\nbool(false)\nPersona", etiqueta=False)
ej(r'''
class Punto {
    public int $x = 0;
}
$p = new Punto();
$p->x = 3;
$q = $p;
$q->x = 9;
echo $p->x, " ";
$r = clone $p;
$r->x = 1;
echo $p->x, " ", $r->x, "\n";
$o = new stdClass();
$o->color = "rojo";
echo $o->color, " ", json_encode($o), " ", json_encode((array) $o);
''', "9 9 1\nrojo {\"color\":\"rojo\"} {\"color\":\"rojo\"}")
ej_error('''<?php
class P {
    public string $nombre;
}
$p = new P();
echo $p->nombre;''', "Fatal error: Uncaught Error: Typed property P::$nombre must not be accessed before initialization", etiqueta=False)

leccion(39, "Clases y objetos", r'''
Hasta ahora guardabas datos en variables y arreglos, y las acciones en funciones, todo por separado. Pero muchas cosas del mundo real juntan las dos: una persona tiene nombre y edad (datos) y puede saludar o cumplir años (acciones). La programación orientada a objetos (POO) agrupa los datos y las acciones que van juntos en una sola cosa.

Piensa en el molde de galletas. El molde es la clase: describe la forma, pero no es una galleta. Con él haces cuantas galletas quieras, y cada galleta es un objeto: tiene la forma del molde, pero cada una puede tener su propio color o su propio relleno.

```
<?php
class Persona {
    public string $nombre = "";
    public int $edad = 0;

    public function saludar(): string {
        return "Hola, soy {$this->nombre} y tengo {$this->edad} años";
    }

    public function cumplirAnios(): void {
        $this->edad++;
    }
}
$ana = new Persona();
$ana->nombre = "Ana";
$ana->edad = 20;
$luis = new Persona();
$luis->nombre = "Luis";
echo $ana->saludar(), "\n";
$ana->cumplirAnios();
echo $ana->edad, " ", $luis->edad, "\n";
```

Salida:

```
Hola, soy Ana y tengo 20 años
21 0
```

Paso a paso:
`class Persona { ... }` define la clase (por convención, con mayúscula inicial)
Las variables de la clase se llaman propiedades (`public string $nombre`); las funciones, métodos (`public function saludar()`). `public` significa que se pueden usar desde fuera (en la lección 41 vemos las otras opciones)
`new Persona()` crea un objeto a partir de la clase. `$ana` y `$luis` son dos objetos distintos, cada uno con sus propios datos
La flecha `->` sirve para llegar a lo que hay dentro de un objeto: `$ana->nombre` es la propiedad, `$ana->saludar()` el método
Dentro de un método, `$this` es «este objeto»: el que recibió la llamada. En `$ana->saludar()`, `$this->nombre` es el nombre de Ana. Por eso `$ana->cumplirAnios()` subió la edad de Ana (a 21) y no la de Luis (que sigue en 0)

Para comprobar de qué clase es un objeto: `$ana instanceof Persona` da `true` y `get_class($ana)` devuelve `Persona`.

Una diferencia importante con los arreglos: al asignar un objeto a otra variable no se copia, se comparte. Ambas variables apuntan al mismo objeto (como dos controles remotos del mismo televisor):

```
class Punto {
    public int $x = 0;
}
$p = new Punto();
$p->x = 3;
$q = $p;
$q->x = 9;
echo $p->x, " ";
$r = clone $p;
$r->x = 1;
echo $p->x, " ", $r->x, "\n";
```

Salida: `9 9 1`. Cambiar `$q->x` cambió también `$p->x`, porque son el mismo objeto. Para obtener una copia independiente se usa `clone` (así `$r` es otro objeto y cambiarlo no afecta a `$p`). Los arreglos, en cambio, sí se copian al asignarlos.

Los tipos de las propiedades (`string`, `int`...) funcionan igual que en los parámetros: si intentas guardar algo incompatible, PHP avisa. Y una propiedad con tipo **sin valor inicial** no tiene ningún valor hasta que se le asigne uno; leerla antes da un error:

```
class P {
    public string $nombre;
}
$p = new P();
echo $p->nombre;
```

Resultado: `Fatal error: Uncaught Error: Typed property P::$nombre must not be accessed before initialization`. La solución más limpia es dar el valor al crear el objeto con un constructor, que vemos en la lección siguiente.

Existe también un objeto genérico sin clase, `stdClass`, que sirve para guardar datos sueltos (`$o = new stdClass(); $o->color = "rojo";`), y es el que devuelve `json_decode` cuando no pasas el `true` (lección 29). Pero cuando hay datos y acciones que van juntos, define una clase.

¿Cuándo conviene una clase? Cuando tienes varias cosas del mismo tipo (usuarios, productos, pedidos), cuando los datos y las operaciones sobre ellos van juntos (`Cuenta` con su saldo y sus `depositar` y `retirar`), o cuando quieres que el código se parezca al problema. No hace falta usar clases para todo: un cálculo simple puede quedarse en una función.

Errores comunes:
Olvidar `$this->` dentro de un método: `nombre` o `$nombre` sin `$this` es otra variable local, no la propiedad del objeto.
Escribir `$this->$nombre` (con `$` extra): busca una propiedad cuyo nombre está guardado en `$nombre`. Es `$this->nombre`.
Esperar que `$b = $a` copie un objeto: ambos apuntan al mismo.
Olvidar los paréntesis de `new Persona()` (funcionan sin ellos, pero se escribe con ellos).
Leer una propiedad con tipo que nunca recibió valor.

Idea clave: una clase es el molde (propiedades y métodos), un objeto es una instancia creada con `new`, `->` accede a sus partes, `$this` es el objeto actual, y asignar un objeto no lo copia.
''', [
 P("¿Qué se imprime?", r'''
class Punto {
    public int $x = 0;
}
$p = new Punto();
$p->x = 3;
$q = $p;
$q->x = 9;
echo $p->x;
''', "9", "3", "0"),
 F("Completa la clase: el método debe usar la propiedad del objeto.", r'''
class Persona {
    public string {{$nombre}} = "";
    public function saludar(): string {
        return "Hola, " . {{$this}}->nombre;
    }
}
$p = new Persona();
$p->nombre = "Ana";
echo $p->saludar();
''', ["$this->", "self", "nombre"], "Hola, Ana"),
 O("Ordena el programa que usa un contador: lo crea, lo sube dos veces y muestra su valor.", [
   r'$c = new Contador();', r'$c->subir();', r'$c->subir();', r'echo $c->valor();'], "2",
   antes=r'''class Contador {
    private int $n = 0;
    public function subir(): void { $this->n++; }
    public function valor(): int { return $this->n; }
}'''),
 X("Este programa debería mostrar el nombre, pero da un error de propiedad sin inicializar. Arréglalo.", r'''
class P {
    public string $nombre;
}
$p = new P();
echo $p->nombre;
''', r'''
class P {
    public string $nombre;
}
$p = new P();
$p->nombre = "Ana";
echo $p->nombre;
''', [([], "Ana")], "La propiedad no tiene valor hasta que se le asigna uno."),
 W("Reto: escribe una clase Rectangulo con las propiedades públicas ancho y alto (decimales) y los métodos area(), perimetro() y esCuadrado(). Lee el ancho y el alto y muestra: área, perímetro y sí o no si es cuadrado, separados por un espacio.", [
   r'''
class Rectangulo {
    public float $ancho = 0;
    public float $alto = 0;

    public function area(): float {
        return $this->ancho * $this->alto;
    }

    public function perimetro(): float {
        return 2 * ($this->ancho + $this->alto);
    }

    public function esCuadrado(): bool {
        return $this->ancho == $this->alto;
    }
}
$r = new Rectangulo();
$r->ancho = (float) trim(fgets(STDIN));
$r->alto = (float) trim(fgets(STDIN));
echo $r->area(), " ", $r->perimetro(), " ", $r->esCuadrado() ? "sí" : "no";
'''],
   [(["3", "4"], "12 14 no"), (["5", "5"], "25 20 sí"), (["2.5", "2"], "5 9 no")],
   "Dentro de cada método usa $this->ancho y $this->alto."),
], "Clases y objetos con `class` y `new`, propiedades y métodos, `->`, `$this`, `instanceof` y `get_class`, que los objetos se comparten al asignarlos y se copian con `clone`, `stdClass` y el error de propiedad con tipo sin inicializar.",
   "Funciones, tipos y retornos (lecciones 17 y 18), arreglos asociativos (lección 13) y `json_decode` (lección 29).")

# ---------------------------------------------------------------- 40
ej(r'''
<?php
class Producto {
    public function __construct(
        public string $nombre,
        public float $precio = 1.5,
        private int $stock = 0,
    ) {
    }

    public function stock(): int {
        return $this->stock;
    }
}
$a = new Producto("Pan");
$b = new Producto("Leche", 3.2, 10);
$c = new Producto(nombre: "Té", stock: 4);
echo $a->nombre, " ", $a->precio, " ", $a->stock(), "\n";
echo $b->nombre, " ", $b->precio, " ", $b->stock(), "\n";
echo $c->nombre, " ", $c->precio, " ", $c->stock(), "\n";
''', "Pan 1.5 0\nLeche 3.2 10\nTé 1.5 4", etiqueta=False)
ej(r'''
class Antes {
    public string $nombre;
    public int $edad;
    public function __construct(string $nombre, int $edad) {
        $this->nombre = $nombre;
        $this->edad = $edad;
    }
}
class Despues {
    public function __construct(public string $nombre, public int $edad) {
    }
}
$x = new Antes("Ana", 20);
$y = new Despues("Ana", 20);
var_dump($x == $y, $x === $y, $x == new Antes("Ana", 20));
class Archivo {
    public function __construct(public string $ruta) {
        echo "abriendo $ruta\n";
    }
    public function __destruct() {
        echo "cerrando {$this->ruta}\n";
    }
}
function usar() {
    $f = new Archivo("a.txt");
    echo "usando\n";
}
usar();
echo "fin";
''', "bool(false)\nbool(false)\nbool(true)\nabriendo a.txt\nusando\ncerrando a.txt\nfin")
ej_error('''<?php
class Producto {
    public function __construct(public string $nombre, public float $precio = 1.5) {
    }
}
$p = new Producto();''', "Too few arguments to function Producto::__construct(), 0 passed in /ruta/programa.php on line 6 and at least 1 expected", etiqueta=False)

leccion(40, "Constructores y propiedades promovidas", r'''
En la lección anterior creabas un objeto vacío y después le ibas dando valores línea por línea. Eso tiene un riesgo: es fácil olvidar uno, y el objeto queda a medias (como una persona sin nombre). Un constructor es un método especial que se ejecuta automáticamente al crear el objeto con `new`, y sirve para que el objeto nazca completo y válido.

Se llama siempre `__construct`, y los argumentos que le pasas a `new` llegan a él:

```
class Antes {
    public string $nombre;
    public int $edad;
    public function __construct(string $nombre, int $edad) {
        $this->nombre = $nombre;
        $this->edad = $edad;
    }
}
```

Lo creas con `new Antes("Ana", 20)`. Hay que escribir cada dato tres veces (propiedad, parámetro y asignación), lo que es repetitivo. Desde PHP 8.0, el constructor puede declarar las propiedades directamente en sus parámetros, escribiendo la visibilidad delante: se llama promoción de propiedades.

```
<?php
class Producto {
    public function __construct(
        public string $nombre,
        public float $precio = 1.5,
        private int $stock = 0,
    ) {
    }

    public function stock(): int {
        return $this->stock;
    }
}
$a = new Producto("Pan");
$b = new Producto("Leche", 3.2, 10);
$c = new Producto(nombre: "Té", stock: 4);
echo $a->nombre, " ", $a->precio, " ", $a->stock(), "\n";
echo $b->nombre, " ", $b->precio, " ", $b->stock(), "\n";
echo $c->nombre, " ", $c->precio, " ", $c->stock(), "\n";
```

Salida:

```
Pan 1.5 0
Leche 3.2 10
Té 1.5 4
```

Paso a paso:
Cada parámetro con `public`, `private` o `protected` delante se convierte automáticamente en una propiedad de ese nombre, con ese tipo y con el valor recibido. No hace falta declararla ni asignarla; el cuerpo del constructor puede quedar vacío (`{ }`) o usarse para otras cosas
Funcionan igual que en las funciones: valores por defecto (`$precio = 1.5`) y argumentos con nombre (`new Producto(nombre: "Té", stock: 4)`)
`private int $stock` es una propiedad privada: solo se puede leer desde dentro de la clase. Desde fuera se usa el método `stock()`. Lo explicamos en la lección 41
Una coma después del último parámetro (`private int $stock = 0,`) es opcional, pero cómoda para agregar parámetros después

Los dos estilos producen objetos equivalentes. Dos objetos son `==` si son de la misma clase y tienen las mismas propiedades con los mismos valores, y `===` solo si son literalmente el mismo objeto:

```
$x = new Antes("Ana", 20);
$y = new Despues("Ana", 20);
var_dump($x == $y, $x === $y, $x == new Antes("Ana", 20));
```

Salida: `bool(false)`, `bool(false)` y `bool(true)`. El primero da `false` porque son de clases distintas (`Antes` y `Despues`), aunque tengan los mismos datos; el segundo, porque son objetos distintos; y el tercero da `true`: misma clase, mismos valores.

Un constructor es también el lugar para comprobar que los datos son correctos (por ejemplo, que el precio no sea negativo). Cuando algo está mal, la forma correcta de avisar es lanzar una excepción, que verás en la lección 47.

El destructor. El método `__destruct` es el opuesto: se ejecuta automáticamente cuando el objeto deja de existir (porque ya nadie lo usa, o porque el programa termina). Sirve para cerrar lo que el objeto abrió (un archivo, una conexión):

```
class Archivo {
    public function __construct(public string $ruta) {
        echo "abriendo $ruta\n";
    }
    public function __destruct() {
        echo "cerrando {$this->ruta}\n";
    }
}
function usar() {
    $f = new Archivo("a.txt");
    echo "usando\n";
}
usar();
echo "fin";
```

Salida:

```
abriendo a.txt
usando
cerrando a.txt
fin
```

La variable `$f` existía solo dentro de la función `usar`; al terminar la función, el objeto se destruyó y se ejecutó `__destruct`, antes de `fin`. En la práctica se necesita pocas veces.

Errores comunes:
Olvidar un argumento obligatorio: `new Producto()` da `Fatal error: Uncaught ArgumentCountError: Too few arguments to function Producto::__construct(), 0 passed in ... and at least 1 expected`.
Escribir `public` en el parámetro **y** declarar de nuevo la propiedad en la clase: error de propiedad redeclarada.
Dar la visibilidad a un parámetro de una función normal (la promoción solo funciona en `__construct`).
Hacer demasiado en el constructor (consultar bases de datos, leer archivos): debe dejar el objeto listo, nada más.

Idea clave: `__construct` crea el objeto ya completo, y con la promoción (`public string $nombre` dentro de los paréntesis) cada parámetro se vuelve una propiedad sin escribirla tres veces.
''', [
 P("¿Qué se imprime?", r'''
class Producto {
    public function __construct(public string $nombre, public float $precio = 1.5) {
    }
}
$p = new Producto("Pan");
echo $p->nombre, " ", $p->precio;
''', "Pan 1.5", "Pan 0", "1.5 Pan"),
 F("Escribe el constructor con propiedades promovidas.", r'''
class Persona {
    public function {{__construct}}(public string $nombre, {{public}} int $edad = 0) {
    }
}
$p = new Persona("Eva", 30);
echo $p->nombre, " ", $p->edad;
''', ["__init__", "private", "new"], "Eva 30"),
 O("Ordena el programa: crea un producto, duplica su precio, crea otro con ese precio y el nombre con una exclamación, y muéstralo.", [
   r'$a = new Producto("Pan", 2);', r'$a->precio *= 2;', r'$b = new Producto($a->nombre . "!", $a->precio);',
   r'echo $b->nombre, $b->precio;'], "Pan!4",
   antes=r'''class Producto {
    public function __construct(public string $nombre, public float $precio) {
    }
}'''),
 X("Este programa debería crear un producto de nombre Pan, pero da un error por falta de argumentos. Arréglalo.", r'''
class Producto {
    public function __construct(public string $nombre, public float $precio = 1.5) {
    }
}
$p = new Producto();
echo $p->nombre;
''', r'''
class Producto {
    public function __construct(public string $nombre, public float $precio = 1.5) {
    }
}
$p = new Producto("Pan");
echo $p->nombre;
''', [([], "Pan")], "El nombre es obligatorio; el precio no."),
 W("Reto: escribe una clase Libro con constructor promovido (titulo, autor, anio) y dos métodos: descripcion() que devuelve «Título (Autor, año)» y esAntiguo(int $anioActual) que devuelve true si tiene más de 50 años (estrictamente más). Lee título, autor, año y el año actual (una línea cada uno) y muestra la descripción y, en otra línea, antiguo o moderno.", [
   r'''
class Libro {
    public function __construct(public string $titulo, public string $autor, public int $anio) {
    }

    public function descripcion(): string {
        return "{$this->titulo} ({$this->autor}, {$this->anio})";
    }

    public function esAntiguo(int $anioActual): bool {
        return $anioActual - $this->anio > 50;
    }
}
$libro = new Libro(trim(fgets(STDIN)), trim(fgets(STDIN)), (int) trim(fgets(STDIN)));
$actual = (int) trim(fgets(STDIN));
echo $libro->descripcion(), "\n", $libro->esAntiguo($actual) ? "antiguo" : "moderno";
'''],
   [(["Rayuela", "Cortázar", "1963", "2026"], "Rayuela (Cortázar, 1963)\nantiguo"),
    (["Dune", "Herbert", "1976", "2026"], "Dune (Herbert, 1976)\nmoderno"),
    (["Libro", "Autor", "1976", "2027"], "Libro (Autor, 1976)\nantiguo")],
   "Con promoción, el constructor solo lista los parámetros con public delante."),
], "Constructores con `__construct`, propiedades promovidas (visibilidad en los parámetros), valores por defecto y argumentos con nombre al crear objetos, comparar objetos con `==` y `===`, destructores con `__destruct` y el error de argumentos faltantes.",
   "Clases, objetos y `$this` (lección 39), valores por defecto y argumentos con nombre (lección 19) y tipos (lección 18).")

# ---------------------------------------------------------------- 41
ej(r'''
<?php
class Cuenta {
    private float $saldo = 0;

    public function __construct(private string $titular, float $inicial = 0) {
        if ($inicial > 0) {
            $this->saldo = $inicial;
        }
    }

    public function depositar(float $monto): bool {
        if ($monto <= 0) {
            return false;
        }
        $this->saldo += $monto;
        return true;
    }

    public function retirar(float $monto): bool {
        if ($monto <= 0 || $monto > $this->saldo) {
            return false;
        }
        $this->saldo -= $monto;
        return true;
    }

    public function saldo(): float {
        return $this->saldo;
    }
}
$c = new Cuenta("Ana", 100);
var_dump($c->depositar(50), $c->retirar(500), $c->depositar(-5));
echo $c->saldo(), "\n";
''', "bool(true)\nbool(false)\nbool(false)\n150", etiqueta=False)
ej(r'''
class Usuario {
    public function __construct(public readonly int $id, public string $nombre) {
    }
}
$u = new Usuario(7, "Ana");
$u->nombre = "Anita";
echo $u->id, " ", $u->nombre, "\n";
class Base {
    public $a = "pública";
    protected $b = "protegida";
    private $c = "privada";
    public function leer(): string {
        return "$this->a $this->b $this->c";
    }
}
class Hija extends Base {
    public function ver(): string {
        return $this->a . " " . $this->b;
    }
}
echo (new Base())->leer(), " | ", (new Hija())->ver(), "\n";
''', "7 Anita\npública protegida privada | pública protegida")
ej_error('''<?php
class Cuenta {
    private float $saldo = 5;
}
$c = new Cuenta();
echo $c->saldo;''', "Fatal error: Uncaught Error: Cannot access private property Cuenta::$saldo", etiqueta=False)
ej_error('''<?php
class Usuario {
    public function __construct(public readonly int $id) {
    }
}
$u = new Usuario(7);
$u->id = 8;''', "Fatal error: Uncaught Error: Cannot modify readonly property Usuario::$id", etiqueta=False)
ej_error('''<?php
class Base {
    protected $b = 1;
}
$x = new Base();
echo $x->b;''', "Fatal error: Uncaught Error: Cannot access protected property Base::$b", etiqueta=False)

leccion(41, "Visibilidad, encapsulación y readonly", r'''
Imagina un cajero automático. Tú puedes depositar, retirar y consultar el saldo, pero no puedes abrir la máquina y cambiar el número del saldo con la mano. Hay botones (la parte pública) y un mecanismo interno protegido (la parte privada). Esa separación es la encapsulación: la clase oculta sus datos internos y solo ofrece operaciones controladas para usarlos.

¿Por qué? Porque si cualquiera puede escribir `$cuenta->saldo = 1000000;` desde fuera, la clase no puede garantizar nunca que sus datos sean válidos. Si el saldo solo cambia a través de `depositar` y `retirar`, esos métodos pueden comprobar las reglas (no depositar montos negativos, no retirar más de lo que hay) en un solo lugar.

La visibilidad se declara antes de cada propiedad o método:
`public`: se puede usar desde cualquier parte
`private`: solo se puede usar dentro de la misma clase
`protected`: dentro de la clase y de las clases que heredan de ella (lección 42)

```
<?php
class Cuenta {
    private float $saldo = 0;

    public function __construct(private string $titular, float $inicial = 0) {
        if ($inicial > 0) {
            $this->saldo = $inicial;
        }
    }

    public function depositar(float $monto): bool {
        if ($monto <= 0) {
            return false;
        }
        $this->saldo += $monto;
        return true;
    }

    public function retirar(float $monto): bool {
        if ($monto <= 0 || $monto > $this->saldo) {
            return false;
        }
        $this->saldo -= $monto;
        return true;
    }

    public function saldo(): float {
        return $this->saldo;
    }
}
$c = new Cuenta("Ana", 100);
var_dump($c->depositar(50), $c->retirar(500), $c->depositar(-5));
echo $c->saldo(), "\n";
```

Salida:

```
bool(true)
bool(false)
bool(false)
150
```

El saldo es privado: solo `depositar` y `retirar` lo cambian, y ambos rechazan lo inválido (devuelven `false`; en la lección 47 veremos que lo ideal es lanzar una excepción). Para consultarlo se ofrece un método de lectura, `saldo()`, llamado getter. Si el código de afuera intenta saltarse las reglas, PHP lo impide:

```
echo $c->saldo;
```

da `Fatal error: Uncaught Error: Cannot access private property Cuenta::$saldo`. Con una propiedad `protected`, el mensaje equivalente es `Cannot access protected property`.

Getters y setters. Un getter lee y un setter cambia una propiedad privada, **con control**. La clave está en no escribir setters automáticos para todo: solo agrega un método de escritura si tiene sentido y si valida. A menudo es mejor un método con nombre de acción (`depositar`, `cambiarCorreo`, `marcarComoPagado`) que un genérico `setSaldo`.

Propiedades readonly. A veces un dato no debe cambiar nunca después de crear el objeto: el identificador de un usuario, la fecha de un pedido. Desde PHP 8.1, `readonly` lo garantiza:

```
class Usuario {
    public function __construct(public readonly int $id, public string $nombre) {
    }
}
$u = new Usuario(7, "Ana");
$u->nombre = "Anita";
echo $u->id, " ", $u->nombre, "\n";
```

Salida: `7 Anita`. El nombre se pudo cambiar, pero intentar `$u->id = 8;` da `Fatal error: Uncaught Error: Cannot modify readonly property Usuario::$id`. Una propiedad `readonly` es pública y de solo lectura: se puede leer desde fuera sin getter, y solo se puede dar valor una vez (normalmente en el constructor). Es una forma muy cómoda de tener objetos que no cambian (objetos de valor). Una propiedad `readonly` siempre debe tener tipo.

Y `protected` frente a `private`. Los hijos de una clase pueden usar lo `protected` del padre, pero no lo `private`:

```
class Base {
    public $a = "pública";
    protected $b = "protegida";
    private $c = "privada";
    public function leer(): string {
        return "$this->a $this->b $this->c";
    }
}
class Hija extends Base {
    public function ver(): string {
        return $this->a . " " . $this->b;
    }
}
echo (new Base())->leer(), " | ", (new Hija())->ver(), "\n";
```

Salida: `pública protegida privada | pública protegida`. `Base` ve sus tres propiedades; `Hija` solo ve la pública y la protegida. Como regla práctica: empieza con todo `private` y abre solo lo necesario.

Errores comunes:
Dejar todas las propiedades `public` «por comodidad»: pierdes la garantía de que los datos sean válidos.
Escribir un getter y un setter para cada propiedad sin pensarlo: es lo mismo que hacerlas públicas, solo que con más código.
Intentar modificar una propiedad `readonly` fuera del constructor.
Olvidar que `private` es por clase, no por objeto: un método de `Cuenta` puede leer el saldo privado de **otra** cuenta del mismo tipo.

Idea clave: oculta los datos con `private` y ofrece métodos que los usen con reglas; `protected` es para los hijos, y `readonly` fija un valor después de crearlo.
''', [
 P("¿Qué se imprime?", r'''
class Cuenta {
    private float $saldo = 100;
    public function retirar(float $m): bool {
        if ($m > $this->saldo) {
            return false;
        }
        $this->saldo -= $m;
        return true;
    }
    public function saldo(): float {
        return $this->saldo;
    }
}
$c = new Cuenta();
$c->retirar(30);
$c->retirar(500);
echo $c->saldo();
''', "70", "100", "-430"),
 F("Haz que el saldo solo se pueda leer con el método.", r'''
class Cuenta {
    {{private}} float $saldo = 50;
    public function saldo(): float {
        return $this->{{saldo}};
    }
}
echo (new Cuenta())->saldo();
''', ["public", "$saldo", "static"], "50"),
 O("Ordena el programa: crea la cuenta con 100, deposita 50, retira 130 y muestra el saldo.", [
   r'$c = new Cuenta(100);', r'$c->depositar(50);', r'$c->retirar(130);', r'echo $c->saldo();'],
   "20",
   antes=r'''class Cuenta {
    public function __construct(private float $saldo) {}
    public function depositar(float $m): void { $this->saldo += $m; }
    public function retirar(float $m): void { if ($m <= $this->saldo) { $this->saldo -= $m; } }
    public function saldo(): float { return $this->saldo; }
}'''),
 X("Este programa intenta leer el saldo privado directamente y da un error. Arréglalo usando el método de lectura.", r'''
class Cuenta {
    private float $saldo = 5;
    public function saldo(): float {
        return $this->saldo;
    }
}
$c = new Cuenta();
echo $c->saldo;
''', r'''
class Cuenta {
    private float $saldo = 5;
    public function saldo(): float {
        return $this->saldo;
    }
}
$c = new Cuenta();
echo $c->saldo();
''', [([], "5")], "Desde afuera no se ve la propiedad, pero sí el método público."),
 W("Reto: escribe una clase Termostato con una temperatura privada (empieza en 20). Su método ajustar(int $grados) suma o resta grados, pero la temperatura nunca baja de 10 ni sube de 30 (se queda en el límite). Un método temperatura() la devuelve. Lee N y después N ajustes (pueden ser negativos) y muestra la temperatura final.", [
   r'''
class Termostato {
    private int $temperatura = 20;

    public function ajustar(int $grados): void {
        $this->temperatura = max(10, min(30, $this->temperatura + $grados));
    }

    public function temperatura(): int {
        return $this->temperatura;
    }
}
$t = new Termostato();
$n = (int) trim(fgets(STDIN));
for ($i = 0; $i < $n; $i++) {
    $t->ajustar((int) trim(fgets(STDIN)));
}
echo $t->temperatura();
'''],
   [(["3", "5", "5", "5"], "30"), (["2", "-4", "-10"], "10"), (["0"], "20"), (["3", "4", "-2", "1"], "23")],
   "Limita el valor con max() y min() dentro de ajustar."),
], "Encapsulación, `public`, `private` y `protected`, getters y métodos con nombre de acción en lugar de setters automáticos, propiedades `readonly`, y los errores `Cannot access private property` y `Cannot modify readonly property`.",
   "Clases y constructores (lecciones 39 y 40), `max` y `min` (lección 15) y condiciones con `&&` y `||` (lección 6).")

# ---------------------------------------------------------------- 42
ej(r'''
<?php
class Animal {
    public function __construct(protected string $nombre) {
    }

    public function sonido(): string {
        return "...";
    }

    public function presentarse(): string {
        return "{$this->nombre} dice " . $this->sonido();
    }
}
class Perro extends Animal {
    public function sonido(): string {
        return "guau";
    }
}
class Gato extends Animal {
    public function __construct(string $nombre, private int $vidas = 7) {
        parent::__construct($nombre);
    }

    public function sonido(): string {
        return parent::sonido() . "miau";
    }

    public function vidas(): int {
        return $this->vidas;
    }
}
$animales = [new Animal("Bicho"), new Perro("Rex"), new Gato("Misi")];
foreach ($animales as $a) {
    echo $a->presentarse(), "\n";
}
$g = $animales[2];
var_dump($g instanceof Gato, $g instanceof Animal, $animales[1] instanceof Gato);
echo $g->vidas(), " ", get_parent_class($g), " ", implode(",", class_parents($g)), "\n";
''', "Bicho dice ...\nRex dice guau\nMisi dice ...miau\nbool(true)\nbool(true)\nbool(false)\n7 Animal Animal", etiqueta=False)
ej(r'''
class A {
    final public function fijo(): string { return "no se puede cambiar"; }
    public function f(): string { return "A"; }
}
echo (new A())->fijo(), "\n";
class Vehiculo {
    public function __construct(protected string $marca) {
    }
    public function marca(): string {
        return $this->marca;
    }
}
class Coche extends Vehiculo {
    public function __construct(string $marca, private int $puertas) {
        parent::__construct($marca);
    }
}
echo (new Coche("Fiat", 4))->marca(), "\n";
''', "no se puede cambiar\nFiat")
ej_error('''<?php
class Vehiculo {
    public function __construct(protected string $marca) {
    }
    public function marca(): string {
        return $this->marca;
    }
}
class Coche extends Vehiculo {
    public function __construct(private int $puertas) {
    }
}
$c = new Coche(4);
echo $c->marca();''', "Fatal error: Uncaught Error: Typed property Vehiculo::$marca must not be accessed before initialization", etiqueta=False)
ej_error('''<?php
class A {
    final public function f(): void {}
}
class B extends A {
    public function f(): void {}
}''', "Fatal error: Cannot override final method A::f()", etiqueta=False)

leccion(42, "Herencia", r'''
Un perro, un gato y un pájaro son animales: todos tienen nombre y emiten un sonido, aunque cada uno suene distinto. Escribir tres clases desde cero repitiendo lo común sería un desperdicio. La herencia permite crear una clase nueva a partir de otra, aprovechando todo lo que ya tiene y agregando o cambiando solo lo que es distinto.

```
<?php
class Animal {
    public function __construct(protected string $nombre) {
    }

    public function sonido(): string {
        return "...";
    }

    public function presentarse(): string {
        return "{$this->nombre} dice " . $this->sonido();
    }
}
class Perro extends Animal {
    public function sonido(): string {
        return "guau";
    }
}
class Gato extends Animal {
    public function __construct(string $nombre, private int $vidas = 7) {
        parent::__construct($nombre);
    }

    public function sonido(): string {
        return parent::sonido() . "miau";
    }

    public function vidas(): int {
        return $this->vidas;
    }
}
$animales = [new Animal("Bicho"), new Perro("Rex"), new Gato("Misi")];
foreach ($animales as $a) {
    echo $a->presentarse(), "\n";
}
```

Salida:

```
Bicho dice ...
Rex dice guau
Misi dice ...miau
```

Paso a paso:
`class Perro extends Animal` significa «Perro es un Animal». `Animal` se llama clase padre (o base) y `Perro` clase hija (o derivada). La hija recibe todas las propiedades y métodos públicos y protegidos del padre: `Perro` puede usar `presentarse()` sin escribirlo
Si la hija define un método con el mismo nombre (`sonido`), lo reemplaza: se llama sobrescribir (override). Fíjate en lo que pasa con `presentarse()`: está escrito **una sola vez**, en `Animal`, y llama a `$this->sonido()`; cuando el objeto es un `Perro`, `$this->sonido()` ejecuta la versión de `Perro`. Cada objeto usa su propia versión
`parent::` llama a la versión del padre. En `Gato`, `parent::sonido()` da `"..."` y se le agrega `"miau"`; así se extiende un comportamiento en vez de reemplazarlo
El constructor de la hija **reemplaza** al del padre, así que si la hija define uno, debe llamar al del padre con `parent::__construct(...)`. `Gato` agrega `$vidas` y le pasa el nombre a `Animal`
`protected string $nombre` permite que las clases hijas lean `$this->nombre` (con `private` no podrían)

Para preguntar por las relaciones:

```
$g = $animales[2];
var_dump($g instanceof Gato, $g instanceof Animal, $animales[1] instanceof Gato);
echo $g->vidas(), " ", get_parent_class($g), " ", implode(",", class_parents($g)), "\n";
```

Salida: `bool(true)`, `bool(true)`, `bool(false)` y `7 Animal Animal`. Un `Gato` es un `Gato` y también es un `Animal`; un `Perro` no es un `Gato`. Esta propiedad (poder usar una hija donde se espera un padre) es la base del polimorfismo que verás en la lección 46: el arreglo de arriba mezcla tres clases y el `foreach` los trata a todos como animales.

Cuándo usar herencia. La prueba es la frase «X **es un** Y»: un perro es un animal, un cuadrado es una figura, un administrador es un usuario. Si la frase suena rara («un carrito es un producto»), no es herencia. Y si solo quieres reutilizar código, suele ser mejor la composición (que un objeto tenga otro dentro), que veremos en la lección 46. La herencia crea una relación muy fuerte: un cambio en el padre afecta a todos los hijos. Además, las jerarquías profundas se vuelven difíciles de entender: casi nunca hace falta pasar de dos o tres niveles.

`final` evita que algo se pueda sobrescribir. Un método `final` no se puede cambiar en las hijas, y una clase `final` no se puede heredar:

```
class A {
    final public function fijo(): string { return "no se puede cambiar"; }
}
```

Intentar sobrescribirlo da `Fatal error: Cannot override final method A::f()` (con el nombre del método). Se usa para proteger partes críticas, y en las clases que no están pensadas para heredarse.

Errores comunes:
Olvidar llamar a `parent::__construct()` en el constructor de la hija: las propiedades del padre quedan sin valor y da `Typed property Vehiculo::$marca must not be accessed before initialization`.
Heredar cuando la relación no es «es un».
Usar `private` en el padre y esperar que la hija lo vea (necesita `protected`).
Cambiar la firma de un método al sobrescribirlo (otros parámetros o tipos): PHP lo prohíbe si no es compatible con el original.
Crear jerarquías enormes «por si acaso».

Idea clave: `extends` crea una clase que hereda lo del padre; se sobrescriben métodos, se extiende con `parent::`, el constructor hijo debe llamar a `parent::__construct`, y se hereda solo cuando se cumple «es un».
''', [
 P("¿Qué se imprime?", r'''
class Animal {
    public function sonido(): string { return "..."; }
    public function presentarse(): string { return "Hago " . $this->sonido(); }
}
class Perro extends Animal {
    public function sonido(): string { return "guau"; }
}
echo (new Perro())->presentarse();
''', "Hago guau", "Hago ...", "Hago guauguau"),
 F("Haz que Gato herede de Animal y que agregue «miau» al sonido del padre.", r'''
class Animal {
    public function sonido(): string { return "..."; }
}
class Gato {{extends}} Animal {
    public function sonido(): string {
        return {{parent}}::sonido() . "miau";
    }
}
echo (new Gato())->sonido();
''', ["implements", "self", "super"], "...miau"),
 O("Ordena el programa: crea el perro, guarda lo que dice, ponlo en mayúsculas y muéstralo.", [
   r'$p = new Perro("Rex");', r'$texto = $p->hablar();', r'$texto = strtoupper($texto);', r'echo $texto;'],
   "REX HACE RUIDO Y LADRA",
   antes=r'''class Animal {
    public function __construct(protected string $nombre) {}
    public function hablar(): string { return "{$this->nombre} hace ruido"; }
}
class Perro extends Animal {
    public function hablar(): string { return parent::hablar() . " y ladra"; }
}'''),
 X("Este programa debería mostrar la marca del coche, pero da un error de propiedad sin inicializar. Arréglalo (el coche es un Fiat de 4 puertas).", r'''
class Vehiculo {
    public function __construct(protected string $marca) {
    }
    public function marca(): string {
        return $this->marca;
    }
}
class Coche extends Vehiculo {
    public function __construct(private int $puertas) {
    }
}
$c = new Coche(4);
echo $c->marca();
''', r'''
class Vehiculo {
    public function __construct(protected string $marca) {
    }
    public function marca(): string {
        return $this->marca;
    }
}
class Coche extends Vehiculo {
    public function __construct(string $marca, private int $puertas) {
        parent::__construct($marca);
    }
}
$c = new Coche("Fiat", 4);
echo $c->marca();
''', [([], "Fiat")], "El constructor de la hija debe pasarle la marca al del padre."),
 W("Reto: nómina. Escribe la clase Empleado (nombre y sueldo base, con método sueldo() que devuelve el sueldo base) y dos hijas: Programador, cuyo sueldo suma 200 de bono, y Gerente, cuyo sueldo es el base multiplicado por 1.5. Lee N y después N líneas con el formato tipo nombre base (tipo: empleado, programador o gerente). Muestra por cada uno: nombre: sueldo, y al final: Total: suma.", [
   r'''
class Empleado {
    public function __construct(protected string $nombre, protected float $base) {
    }

    public function nombre(): string {
        return $this->nombre;
    }

    public function sueldo(): float {
        return $this->base;
    }
}
class Programador extends Empleado {
    public function sueldo(): float {
        return parent::sueldo() + 200;
    }
}
class Gerente extends Empleado {
    public function sueldo(): float {
        return $this->base * 1.5;
    }
}
$n = (int) trim(fgets(STDIN));
$total = 0;
for ($i = 0; $i < $n; $i++) {
    [$tipo, $nombre, $base] = explode(" ", trim(fgets(STDIN)));
    $empleado = match ($tipo) {
        "programador" => new Programador($nombre, (float) $base),
        "gerente" => new Gerente($nombre, (float) $base),
        default => new Empleado($nombre, (float) $base),
    };
    echo $empleado->nombre(), ": ", $empleado->sueldo(), "\n";
    $total += $empleado->sueldo();
}
echo "Total: ", $total;
'''],
   [(["3", "empleado Ana 1000", "programador Luis 1500", "gerente Eva 2000"], "Ana: 1000\nLuis: 1700\nEva: 3000\nTotal: 5700"),
    (["1", "gerente Sol 1000"], "Sol: 1500\nTotal: 1500"), (["0"], "Total: 0")],
   "Las hijas sobrescriben sueldo(); crea cada objeto con match según el tipo."),
], "Herencia con `extends`, sobrescribir métodos, `parent::` y `parent::__construct`, `protected`, `instanceof`, `get_parent_class`, `class_parents`, `final`, la prueba «es un» y los peligros de las jerarquías profundas.",
   "Clases, constructores y encapsulación (lecciones 39 a 41), `match` (lección 7) y listas de objetos con `foreach` (lección 12).")

# ---------------------------------------------------------------- 43
ej(r'''
<?php
abstract class Figura {
    abstract public function area(): float;

    public function describir(): string {
        return static::class . ": " . round($this->area(), 2);
    }
}
class Cuadrado extends Figura {
    public function __construct(private float $lado) {
    }

    public function area(): float {
        return $this->lado ** 2;
    }
}
class Circulo extends Figura {
    public function __construct(private float $radio) {
    }

    public function area(): float {
        return M_PI * $this->radio ** 2;
    }
}
echo (new Cuadrado(3))->describir(), "\n", (new Circulo(2))->describir(), "\n";
interface Imprimible {
    public function imprimir(): string;
}
interface Contable {
    const MAXIMO = 100;
    public function contar(): int;
}
class Lista implements Imprimible, Contable {
    public function __construct(private array $items) {
    }

    public function imprimir(): string {
        return implode(", ", $this->items);
    }

    public function contar(): int {
        return count($this->items);
    }
}
$l = new Lista(["a", "b"]);
echo $l->imprimir(), " (", $l->contar(), ") ", Contable::MAXIMO, "\n";
var_dump($l instanceof Imprimible, $l instanceof Figura);
function mostrar(Imprimible $x): void {
    echo "> ", $x->imprimir(), "\n";
}
mostrar($l);
''', "Cuadrado: 9\nCirculo: 12.57\na, b (2) 100\nbool(true)\nbool(false)\n> a, b", etiqueta=False)
ej_error('''<?php
abstract class Figura {
    abstract public function area(): float;
}
$f = new Figura();''', "Fatal error: Uncaught Error: Cannot instantiate abstract class Figura", etiqueta=False)
ej_error('''<?php
interface Figura {
    public function area(): float;
}
class Cuadrado implements Figura {
}''', "Fatal error: Class Cuadrado contains 1 abstract method and must therefore be declared abstract or implement the remaining methods (Figura::area)", etiqueta=False)

leccion(43, "Clases abstractas e interfaces", r'''
A veces quieres decir «todas las figuras tienen un área», sin saber todavía cómo se calcula en cada caso: depende de si es un cuadrado o un círculo. O quieres garantizar que cualquier cosa que se pueda imprimir tenga un método `imprimir()`, sin importar qué clase sea. Para eso existen las clases abstractas y las interfaces: son contratos que obligan a las demás clases a ofrecer ciertos métodos.

Una clase abstracta es una clase incompleta: puede tener métodos con código y también métodos abstractos, que solo se anuncian (nombre, parámetros, tipo) y que cada hija debe escribir. No se puede crear un objeto directamente de una clase abstracta: solo sirve para heredar de ella.

```
<?php
abstract class Figura {
    abstract public function area(): float;

    public function describir(): string {
        return static::class . ": " . round($this->area(), 2);
    }
}
class Cuadrado extends Figura {
    public function __construct(private float $lado) {
    }

    public function area(): float {
        return $this->lado ** 2;
    }
}
class Circulo extends Figura {
    public function __construct(private float $radio) {
    }

    public function area(): float {
        return M_PI * $this->radio ** 2;
    }
}
echo (new Cuadrado(3))->describir(), "\n", (new Circulo(2))->describir(), "\n";
```

Salida:

```
Cuadrado: 9
Circulo: 12.57
```

`describir()` está escrito una vez en `Figura` y funciona para todas las hijas, porque llama a `$this->area()`, que cada hija define a su manera. `static::class` da el nombre de la clase real del objeto (`Cuadrado`, `Circulo`) y `M_PI` es la constante pi. Si una hija olvida escribir `area()`, PHP no la deja existir.

Una interfaz es todavía más pura: solo declara qué métodos debe tener una clase, sin escribir nada de código. Se usa la palabra `interface`, y las clases la adoptan con `implements`. Una clase puede implementar varias interfaces (pero solo puede heredar de una clase):

```
interface Imprimible {
    public function imprimir(): string;
}
interface Contable {
    const MAXIMO = 100;
    public function contar(): int;
}
class Lista implements Imprimible, Contable {
    public function __construct(private array $items) {
    }

    public function imprimir(): string {
        return implode(", ", $this->items);
    }

    public function contar(): int {
        return count($this->items);
    }
}
$l = new Lista(["a", "b"]);
echo $l->imprimir(), " (", $l->contar(), ") ", Contable::MAXIMO, "\n";
var_dump($l instanceof Imprimible, $l instanceof Figura);
function mostrar(Imprimible $x): void {
    echo "> ", $x->imprimir(), "\n";
}
mostrar($l);
```

Salida:

```
a, b (2) 100
bool(true)
bool(false)
> a, b
```

Una interfaz puede tener constantes (`Contable::MAXIMO`) y todos sus métodos son públicos. Lo más valioso: puedes usar la interfaz **como tipo** de un parámetro (`function mostrar(Imprimible $x)`). Esa función acepta cualquier objeto que cumpla el contrato, de cualquier clase, y solo le importa lo que promete (`imprimir()`), no cómo está hecho por dentro.

¿Abstracta o interfaz?
Clase abstracta: cuando las hijas comparten código real (propiedades, métodos ya escritos) y hay una relación «es un». Solo se hereda de una
Interfaz: cuando solo quieres exigir un comportamiento, sin importar de qué familia sea la clase («puede imprimirse», «puede contarse», «puede guardarse»). Una clase puede cumplir muchas
Se pueden combinar: una clase abstracta puede implementar una interfaz y dejar partes sin escribir.

Los nombres de interfaces suelen describir una capacidad (`Imprimible`, `Contable`, `JsonSerializable`) y a veces se escriben con el prefijo `I` o el sufijo `Interface` en proyectos grandes; en este curso usaremos solo el nombre.

Errores comunes:
Crear un objeto de una clase abstracta o de una interfaz: `new Figura()` da `Fatal error: Uncaught Error: Cannot instantiate abstract class Figura`.
Implementar una interfaz y olvidar un método: `Fatal error: Class Cuadrado contains 1 abstract method and must therefore be declared abstract or implement the remaining methods (Figura::area)`.
Cambiar el tipo de retorno o los parámetros del método respecto al contrato: debe ser compatible.
Escribir código dentro de los métodos de una interfaz: no se puede; solo se declaran.
Crear una interfaz para cada clase «por si acaso»: úsalas cuando de verdad haya, o vaya a haber, varias implementaciones.

Idea clave: una clase abstracta es una base incompleta que obliga a sus hijas a escribir ciertos métodos; una interfaz es un contrato de métodos que cualquier clase puede cumplir, y sirve como tipo para aceptar objetos distintos.
''', [
 P("¿Qué se imprime?", r'''
abstract class Figura {
    abstract public function area(): float;
    public function describir(): string {
        return "Área: " . $this->area();
    }
}
class Cuadrado extends Figura {
    public function __construct(private float $lado) {}
    public function area(): float { return $this->lado * $this->lado; }
}
echo (new Cuadrado(4))->describir();
''', "Área: 16", "Área: 4", "Área: 8"),
 F("Declara la interfaz y haz que la clase la cumpla.", r'''
{{interface}} Volador {
    public function volar(): string;
}
class Pajaro {{implements}} Volador {
    public function volar(): string { return "vuelo"; }
}
echo (new Pajaro())->volar();
''', ["abstract", "extends", "trait"], "vuelo"),
 O("Ordena el programa: crea la lista, agrégale un elemento, y muestra la cantidad antes y después usando el método de la interfaz.", [
   r'$l = new Lista(["a"]);', r'echo $l->contar(), " ";', r'$l->agregar("b");', r'echo $l->contar();'], "1 2",
   antes=r'''interface Contable { public function contar(): int; }
class Lista implements Contable {
    public function __construct(private array $items) {}
    public function agregar(string $x): void { $this->items[] = $x; }
    public function contar(): int { return count($this->items); }
}'''),
 X("Este programa intenta crear una Figura directamente y da un error. Arréglalo creando un Cuadrado de lado 2 (la clase Cuadrado ya existe).", r'''
abstract class Figura {
    abstract public function area(): float;
}
class Cuadrado extends Figura {
    public function __construct(private float $lado) {}
    public function area(): float { return $this->lado ** 2; }
}
$f = new Figura();
echo $f->area();
''', r'''
abstract class Figura {
    abstract public function area(): float;
}
class Cuadrado extends Figura {
    public function __construct(private float $lado) {}
    public function area(): float { return $this->lado ** 2; }
}
$f = new Cuadrado(2);
echo $f->area();
''', [([], "4")], "Una clase abstracta no se puede instanciar; hay que usar una hija."),
 W("Reto: descuentos. Declara la interfaz Descuento con el método aplicar(float $precio): float y tres clases que la cumplan: SinDescuento (devuelve el precio igual), Porcentaje (recibe un porcentaje y lo descuenta) y Fijo (recibe un monto y lo resta, sin bajar de 0). Escribe una función total(float $precio, Descuento $d): float. Lee el precio, el tipo (ninguno, porcentaje o fijo) y el valor, y muestra el precio final.", [
   r'''
interface Descuento {
    public function aplicar(float $precio): float;
}
class SinDescuento implements Descuento {
    public function aplicar(float $precio): float {
        return $precio;
    }
}
class Porcentaje implements Descuento {
    public function __construct(private float $porcentaje) {
    }

    public function aplicar(float $precio): float {
        return $precio * (1 - $this->porcentaje / 100);
    }
}
class Fijo implements Descuento {
    public function __construct(private float $monto) {
    }

    public function aplicar(float $precio): float {
        return max(0, $precio - $this->monto);
    }
}
function total(float $precio, Descuento $d): float {
    return $d->aplicar($precio);
}
$precio = (float) trim(fgets(STDIN));
$tipo = trim(fgets(STDIN));
$valor = (float) trim(fgets(STDIN));
$descuento = match ($tipo) {
    "porcentaje" => new Porcentaje($valor),
    "fijo" => new Fijo($valor),
    default => new SinDescuento(),
};
echo total($precio, $descuento);
'''],
   [(["200", "porcentaje", "25"], "150"), (["100", "fijo", "30"], "70"), (["50", "fijo", "80"], "0"),
    (["80", "ninguno", "0"], "80")],
   "Las tres clases cumplen la misma interfaz, así que total() las acepta a todas."),
], "Clases abstractas y métodos abstractos, interfaces con `interface` e `implements`, varias interfaces por clase, constantes de interfaz, usar la interfaz como tipo de parámetro, `static::class`, cuándo elegir cada una y los errores de instanciar una abstracta o de no implementar un método.",
   "Herencia y `parent` (lección 42), encapsulación (lección 41), constructores promovidos (lección 40) y `match` (lección 7).")
