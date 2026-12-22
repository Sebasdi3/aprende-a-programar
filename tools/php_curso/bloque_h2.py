"""Bloque H (2.ª parte) — Programación orientada a objetos (lecciones 44 a 48)."""
from comun import *

# ---------------------------------------------------------------- 44
ej(r'''
<?php
trait Saludable {
    public function saludar(): string {
        return "Hola, " . $this->nombre;
    }
}
trait Registro {
    private array $mensajes = [];

    public function registrar(string $m): void {
        $this->mensajes[] = $m;
    }

    public function mensajes(): array {
        return $this->mensajes;
    }
}
class Usuario {
    use Saludable, Registro;

    public function __construct(public string $nombre) {
    }
}
$u = new Usuario("Ana");
echo $u->saludar(), "\n";
$u->registrar("entró");
$u->registrar("salió");
echo implode(",", $u->mensajes()), "\n";
print_r(class_uses($u));
''', "Hola, Ana\nentró,salió\nArray\n(\n    [Saludable] => Saludable\n    [Registro] => Registro\n)", etiqueta=False)
ej(r'''
trait A {
    public function hola(): string { return "A"; }
}
trait B {
    public function hola(): string { return "B"; }
}
class C {
    use A, B {
        A::hola insteadof B;
        B::hola as holaB;
    }
}
$c = new C();
echo $c->hola(), $c->holaB(), "\n";
trait Contador {
    private static int $total = 0;
    public static function sumar(): int { return ++self::$total; }
    abstract public function id(): int;
}
class X { use Contador; public function id(): int { return 1; } }
class Y { use Contador; public function id(): int { return 2; } }
X::sumar();
X::sumar();
echo X::sumar(), Y::sumar(), "\n";
trait Privado {
    private function interno(): string { return "secreto"; }
}
class Z {
    use Privado { interno as public; }
}
echo (new Z())->interno();
''', "AB\n31\nsecreto")
ej_error('''<?php
trait A { public function hola(): string { return "A"; } }
trait B { public function hola(): string { return "B"; } }
class C { use A, B; }''', "Fatal error: Trait method B::hola has not been applied as C::hola, because of collision with A::hola", etiqueta=False)

leccion(44, "Traits", r'''
La herencia tiene un límite: una clase solo puede heredar de **una** clase. Pero a veces tienes un comportamiento que quieres compartir entre clases que no tienen nada que ver entre sí: guardar un registro de lo que ocurre, tener un contador, convertirse en texto. No sería natural hacer que `Usuario` y `Pedido` hereden de una misma clase solo por eso. Para esto existen los traits: paquetes de propiedades y métodos que se «pegan» dentro de una clase con la palabra `use`. Piensa en ellos como piezas de lego que enganchas donde las necesites.

```
<?php
trait Saludable {
    public function saludar(): string {
        return "Hola, " . $this->nombre;
    }
}
trait Registro {
    private array $mensajes = [];

    public function registrar(string $m): void {
        $this->mensajes[] = $m;
    }

    public function mensajes(): array {
        return $this->mensajes;
    }
}
class Usuario {
    use Saludable, Registro;

    public function __construct(public string $nombre) {
    }
}
$u = new Usuario("Ana");
echo $u->saludar(), "\n";
$u->registrar("entró");
$u->registrar("salió");
echo implode(",", $u->mensajes()), "\n";
```

Salida:

```
Hola, Ana
entró,salió
```

Paso a paso:
`trait Saludable { ... }` declara el paquete: puede tener propiedades, métodos (incluso `static` y abstractos) y se escribe como una clase
`use Saludable, Registro;` **dentro** de la clase copia, de forma efectiva, todo el contenido de los traits en la clase, como si lo hubieras escrito ahí. Se pueden usar varios, separados por coma
Los métodos del trait usan `$this` y ven las propiedades de la clase que lo usa. Por eso `saludar()` puede leer `$this->nombre`, que declara `Usuario`
Cada clase que usa el trait obtiene **su propia copia** de las propiedades: dos usuarios con `Registro` tienen cada uno su lista de mensajes
`class_uses($objeto)` devuelve la lista de traits que usa una clase

Un trait no es un tipo: no se puede crear con `new`, ni se puede usar con `instanceof` ni como tipo de un parámetro (para eso están las interfaces). Es solo una forma de **reutilizar código**. Esa es la diferencia clave: la herencia dice «es un», la interfaz dice «promete poder hacer», el trait dice «trae estas funciones ya escritas».

Conflictos de nombres. Si dos traits tienen un método con el mismo nombre y una clase usa los dos, PHP no sabe cuál elegir:

```
trait A { public function hola(): string { return "A"; } }
trait B { public function hola(): string { return "B"; } }
class C { use A, B; }
```

Eso da `Fatal error: Trait method B::hola has not been applied as C::hola, because of collision with A::hola`. Se resuelve diciendo cuál gana (`insteadof`) y, si quieres, dando otro nombre al que pierde (`as`):

```
class C {
    use A, B {
        A::hola insteadof B;
        B::hola as holaB;
    }
}
$c = new C();
echo $c->hola(), $c->holaB(), "\n";
```

Salida: `AB`. `A::hola insteadof B` elige el de `A`, y `B::hola as holaB` conserva el de `B` con otro nombre.

También se puede cambiar la visibilidad al adoptarlo (`use Privado { interno as public; }` convierte un método privado del trait en público). Los traits pueden declarar métodos abstractos, que obligan a la clase que lo usa a escribirlos (`abstract public function id(): int;`), y propiedades `static`: **cada clase que usa el trait tiene su propia propiedad estática**, no se comparte entre ellas:

```
trait Contador {
    private static int $total = 0;
    public static function sumar(): int { return ++self::$total; }
    abstract public function id(): int;
}
class X { use Contador; public function id(): int { return 1; } }
class Y { use Contador; public function id(): int { return 2; } }
X::sumar();
X::sumar();
echo X::sumar(), Y::sumar(), "\n";
```

Salida: `31`. `X` llevó su cuenta hasta 3 y `Y` llevó la suya, que va en 1.

Cuándo usar traits. Pocas veces, y para comportamientos pequeños y claros que se repiten (registros, marcas de tiempo, conversiones). Si abusas, tus clases se vuelven una sopa de piezas difíciles de seguir, y es difícil saber de dónde viene cada método. Si el comportamiento es importante y tiene reglas propias, suele ser mejor un objeto aparte que la clase use (composición, lección 46).

Errores comunes:
Intentar `new Saludable()` o usar un trait como tipo: no es una clase.
Usar un trait que lee `$this->nombre` en una clase que no tiene esa propiedad: falla al ejecutarse. Un trait bien hecho declara lo que necesita con un método abstracto o con su propia propiedad.
Colisiones de nombres entre traits sin resolver.
Esperar que dos clases con el mismo trait compartan sus propiedades `static`: cada una tiene la suya.
Usar `use` fuera de la clase (en la raíz del archivo `use` sirve para otra cosa, que verás con los namespaces en la lección 49).

Idea clave: un trait es un paquete de propiedades y métodos que se pega en una clase con `use`, para reutilizar código entre clases sin relación de herencia; los conflictos de nombres se resuelven con `insteadof` y `as`.
''', [
 P("¿Qué se imprime?", r'''
trait Saludable {
    public function saludar(): string {
        return "Hola, " . $this->nombre;
    }
}
class A {
    use Saludable;
    public function __construct(public string $nombre) {}
}
echo (new A("Ana"))->saludar();
''', "Hola, Ana", "Hola, ", "Saludable"),
 F("Declara el trait y úsalo dentro de la clase.", r'''
{{trait}} Contador {
    private int $n = 0;
    public function subir(): int { return ++$this->n; }
}
class Visitas {
    {{use}} Contador;
}
$v = new Visitas();
$v->subir();
echo $v->subir();
''', ["interface", "extends", "implements"], "2"),
 O("Ordena el programa: crea el servicio, registra «a» y después «b», y muestra los mensajes separados por coma.", [
   r'$s = new Servicio();', r'$s->registrar("a");', r'$s->registrar("b");', r'echo implode(",", $s->mensajes());'],
   "a,b",
   antes=r'''trait Registro {
    private array $mensajes = [];
    public function registrar(string $m): void { $this->mensajes[] = $m; }
    public function mensajes(): array { return $this->mensajes; }
}
class Servicio { use Registro; }'''),
 X("Este programa debería mostrar AB, pero da un error de colisión entre los dos traits. Arréglalo.", r'''
trait A { public function hola(): string { return "A"; } }
trait B { public function hola(): string { return "B"; } }
class C { use A, B; }
$c = new C();
echo $c->hola(), $c->holaB();
''', r'''
trait A { public function hola(): string { return "A"; } }
trait B { public function hola(): string { return "B"; } }
class C {
    use A, B {
        A::hola insteadof B;
        B::hola as holaB;
    }
}
$c = new C();
echo $c->hola(), $c->holaB();
''', [([], "AB")], "Hay que elegir cuál gana y darle otro nombre al otro."),
 W("Reto: escribe un trait ConHistorial (con un arreglo privado de anotaciones, un método protegido anotar(string) y un método público historial(): array) y una clase Calculadora que lo use y tenga sumar(int $a, int $b): int, que anota «a+b» cada vez. Lee N y después N líneas con dos números; muestra cada resultado en su línea y, al final, Historial: seguido de las anotaciones separadas por coma y espacio.", [
   r'''
trait ConHistorial {
    private array $anotaciones = [];

    protected function anotar(string $texto): void {
        $this->anotaciones[] = $texto;
    }

    public function historial(): array {
        return $this->anotaciones;
    }
}
class Calculadora {
    use ConHistorial;

    public function sumar(int $a, int $b): int {
        $this->anotar("$a+$b");
        return $a + $b;
    }
}
$calc = new Calculadora();
$n = (int) trim(fgets(STDIN));
for ($i = 0; $i < $n; $i++) {
    [$a, $b] = explode(" ", trim(fgets(STDIN)));
    echo $calc->sumar((int) $a, (int) $b), "\n";
}
echo "Historial: ", implode(", ", $calc->historial());
'''],
   [(["2", "1 2", "3 4"], "3\n7\nHistorial: 1+2, 3+4"), (["1", "10 -4"], "6\nHistorial: 10+-4"),
    (["0"], "Historial: ")],
   "El trait guarda las anotaciones; la clase las agrega con $this->anotar(...)."),
], "Traits con `trait` y `use`, varios traits por clase, métodos y propiedades en traits (también `static` y abstractos), `class_uses`, la diferencia con herencia e interfaces, y cómo resolver colisiones con `insteadof` y `as` y cambiar la visibilidad.",
   "Herencia (lección 42), interfaces (lección 43), encapsulación (lección 41) y arreglos (lección 11).")

# ---------------------------------------------------------------- 45
ej(r'''
<?php
class Contador {
    public static int $total = 0;

    public function __construct() {
        self::$total++;
    }

    public static function reiniciar(): void {
        self::$total = 0;
    }
}
new Contador();
new Contador();
echo Contador::$total, " ";
Contador::reiniciar();
echo Contador::$total, "\n";
class Calc {
    const IVA = 0.18;
    private const REDONDEO = 2;

    public static function conIva(float $precio): float {
        return round($precio * (1 + self::IVA), self::REDONDEO);
    }
}
echo Calc::conIva(100), " ", Calc::IVA, "\n";
class A {
    public static function crear(): static { return new static(); }
    public static function crearA(): self { return new self(); }
}
class B extends A {}
echo get_class(B::crear()), " ", get_class(B::crearA()), "\n";
''', "2 0\n118 0.18\nB A", etiqueta=False)
ej(r'''
enum Estado: string {
    case Activo = "activo";
    case Inactivo = "inactivo";

    public function etiqueta(): string {
        return match ($this) {
            self::Activo => "Activo ✔",
            self::Inactivo => "Inactivo ✘",
        };
    }

    public static function porDefecto(): self {
        return self::Activo;
    }
}
echo Estado::Activo->value, " ", Estado::from("inactivo")->name, " ", Estado::Inactivo->etiqueta(), "\n";
var_dump(Estado::tryFrom("zzz"));
echo count(Estado::cases()), " ", implode(",", array_map(fn($c) => $c->name, Estado::cases())), " ", Estado::porDefecto()->name, "\n";
var_dump(Estado::Activo === Estado::from("activo"), Estado::Activo instanceof Estado);
enum Palo {
    case Corazones;
    case Picas;
}
$p = Palo::Picas;
echo $p->name, " ", $p === Palo::Picas ? "sí" : "no", "\n";
function activo(Estado $e): bool {
    return $e === Estado::Activo;
}
var_dump(activo(Estado::Inactivo));
''', "activo Inactivo Inactivo ✘\nNULL\n2 Activo,Inactivo Activo\nbool(true)\nbool(true)\nPicas sí\nbool(false)")
ej_error('''<?php
enum Estado: string {
    case Activo = "activo";
}
Estado::from("zzz");''', 'Fatal error: Uncaught ValueError: "zzz" is not a valid backing value for enum Estado', etiqueta=False)

leccion(45, "static, constantes de clase y enums", r'''
Hasta ahora, todo lo que había en una clase pertenecía a cada objeto: el nombre de `$ana` es suyo y no de `$luis`. Pero hay cosas que pertenecen a la clase en conjunto, no a un objeto en particular: cuántos objetos se han creado, el valor del IVA, una función de utilidad que no necesita ningún dato de un objeto. Para eso sirven `static` y las constantes de clase.

Los miembros estáticos se usan con el nombre de la clase y dos puntos dobles (`::`), sin crear ningún objeto. Dentro de la clase, se llega a ellos con `self::`:

```
<?php
class Contador {
    public static int $total = 0;

    public function __construct() {
        self::$total++;
    }

    public static function reiniciar(): void {
        self::$total = 0;
    }
}
new Contador();
new Contador();
echo Contador::$total, " ";
Contador::reiniciar();
echo Contador::$total, "\n";
```

Salida: `2 0`. La propiedad `static $total` existe una sola vez para toda la clase y todos los objetos la comparten. Cada `new Contador()` la sube en 1. Observa que un método `static` **no tiene `$this`**: no pertenece a ningún objeto, así que no puede leer propiedades normales.

Constantes de clase. Un valor que nunca cambia se guarda con `const`, y se lee con `Clase::NOMBRE`. Pueden ser `public` (por defecto), `private` o `protected`:

```
class Calc {
    const IVA = 0.18;
    private const REDONDEO = 2;

    public static function conIva(float $precio): float {
        return round($precio * (1 + self::IVA), self::REDONDEO);
    }
}
echo Calc::conIva(100), " ", Calc::IVA, "\n";
```

Salida: `118 0.18`. Las constantes se escriben en mayúsculas por convención, no llevan `$` y no se pueden modificar.

`self` y `static`. Dentro de una clase, `self` significa «la clase donde está escrito este código», y `static` significa «la clase que se está usando en realidad». La diferencia se nota con la herencia:

```
class A {
    public static function crear(): static { return new static(); }
    public static function crearA(): self { return new self(); }
}
class B extends A {}
echo get_class(B::crear()), " ", get_class(B::crearA()), "\n";
```

Salida: `B A`. Llamado a través de `B`, `new static()` crea una `B`, y `new self()` crea una `A` (porque ese código está escrito en `A`). Casi siempre quieres `static` en estos «métodos de fábrica» heredables.

Úsalo con moderación: los datos estáticos son como variables globales disfrazadas, y vuelven el código difícil de probar, porque cualquier parte puede cambiarlos. Las constantes y las funciones de utilidad sin estado están bien; el estado compartido, mejor evitarlo.

Enums (PHP 8.1). Muchas veces un valor solo puede ser uno de unos pocos: el estado de un pedido (pendiente, pagado, enviado), un palo de la baraja, un rol. Si lo guardas como texto, nada impide escribir `"pagdo"` por error. Un enum (enumeración) define el conjunto cerrado de opciones válidas:

```
enum Estado: string {
    case Activo = "activo";
    case Inactivo = "inactivo";

    public function etiqueta(): string {
        return match ($this) {
            self::Activo => "Activo ✔",
            self::Inactivo => "Inactivo ✘",
        };
    }

    public static function porDefecto(): self {
        return self::Activo;
    }
}
echo Estado::Activo->value, " ", Estado::from("inactivo")->name, " ", Estado::Inactivo->etiqueta(), "\n";
var_dump(Estado::tryFrom("zzz"));
echo count(Estado::cases()), " ", Estado::porDefecto()->name, "\n";
```

Salida:

```
activo Inactivo Inactivo ✘
NULL
2 Activo
```

Lo esencial de un enum:
Cada opción se declara con `case` y se usa como `Estado::Activo`. Es un objeto único: `Estado::Activo === Estado::Activo` es siempre `true`
Un enum con tipo (`: string` o `: int`) se llama «respaldado»: cada opción tiene un valor asociado, que se lee con `->value`. El nombre del caso se lee con `->name`
`Estado::from("activo")` busca la opción por su valor y falla con `ValueError` si no existe; `Estado::tryFrom("zzz")` devuelve `null` en ese caso
`Estado::cases()` devuelve todas las opciones en un arreglo
Un enum puede tener métodos (incluso estáticos), constantes e implementar interfaces. No puede tener propiedades ni crearse con `new`
Un enum sin tipo (`enum Palo { case Corazones; case Picas; }`) solo tiene nombres, sin valores asociados
Se pueden usar como tipo de un parámetro (`function activo(Estado $e)`): así nadie puede pasar un valor inválido

El paso típico entre texto y enum: lees un valor de fuera (formulario, base de datos) con `tryFrom` y manejas el caso de que no exista. Dentro del programa, usas el enum.

Errores comunes:
Intentar usar `$this` dentro de un método `static`.
Escribir `$this->constante` o `$this::CONST` por costumbre: las constantes se leen con `self::CONST` o `Clase::CONST`.
Usar `Estado::from($valorDelUsuario)` sin pensar: si el valor no existe, lanza `Fatal error: Uncaught ValueError: "zzz" is not a valid backing value for enum Estado`. Con datos de fuera usa `tryFrom`.
Usar enums para cosas que cambian a menudo (una lista de países que crece): son para conjuntos pequeños y fijos.
Guardar estado compartido en `static` sin necesidad.

Idea clave: `static` y `const` pertenecen a la clase y se usan con `::`; `self` es la clase donde está el código y `static` la que se usa; un enum define un conjunto cerrado de opciones, con `from`, `tryFrom` y `cases`.
''', [
 P("¿Qué se imprime?", r'''
class Contador {
    public static int $total = 0;
    public function __construct() { self::$total++; }
}
new Contador();
new Contador();
new Contador();
echo Contador::$total;
''', "3", "1", "0"),
 F("Usa la constante de la clase dentro del método estático.", r'''
class Calc {
    const IVA = 0.18;
    public static function conIva(float $p): float {
        return $p * (1 + {{self}}::IVA);
    }
}
echo {{Calc}}::conIva(100);
''', ["this", "static", "IVA"], "118"),
 O("Ordena el programa: lee un texto y conviértelo a Estado (si no es válido da null), usa Activo por defecto en ese caso y muestra el valor.", [
   r'$e = Estado::tryFrom(trim(fgets(STDIN)));', r'$e ??= Estado::Activo;', r'echo $e->value;'], "activo",
   entradas=["zzz"], mas=[(["inactivo"], "inactivo")],
   antes=r'''enum Estado: string {
    case Activo = "activo";
    case Inactivo = "inactivo";
}'''),
 X("Este programa debería mostrar la etiqueta del estado, o «desconocido» si el texto no es un estado válido, pero se detiene con un ValueError con «zzz». Arréglalo.", r'''
enum Estado: string {
    case Activo = "activo";
    case Inactivo = "inactivo";

    public function etiqueta(): string {
        return ucfirst($this->value);
    }
}
$e = Estado::from(trim(fgets(STDIN)));
echo $e->etiqueta();
''', r'''
enum Estado: string {
    case Activo = "activo";
    case Inactivo = "inactivo";

    public function etiqueta(): string {
        return ucfirst($this->value);
    }
}
$e = Estado::tryFrom(trim(fgets(STDIN)));
echo $e === null ? "desconocido" : $e->etiqueta();
''', [(["activo"], "Activo"), (["zzz"], "desconocido")], "Hay una forma de convertir que devuelve null en vez de fallar."),
 W("Reto: escribe un enum Talla respaldado por texto con los casos S (valor «s»), M («m») y L («l») y un método precio() que devuelva 10, 12.5 y 15. Lee N y después N tallas en texto. Muestra por cada una: talla: precio (con la talla en mayúsculas) o talla: inválida (tal cual se escribió), y al final Total: suma de los precios válidos.", [
   r'''
enum Talla: string {
    case S = "s";
    case M = "m";
    case L = "l";

    public function precio(): float {
        return match ($this) {
            self::S => 10,
            self::M => 12.5,
            self::L => 15,
        };
    }
}
$n = (int) trim(fgets(STDIN));
$total = 0;
for ($i = 0; $i < $n; $i++) {
    $texto = trim(fgets(STDIN));
    $talla = Talla::tryFrom($texto);
    if ($talla === null) {
        echo "$texto: inválida\n";
        continue;
    }
    echo strtoupper($texto), ": ", $talla->precio(), "\n";
    $total += $talla->precio();
}
echo "Total: ", $total;
'''],
   [(["3", "s", "l", "xl"], "S: 10\nL: 15\nxl: inválida\nTotal: 25"), (["1", "m"], "M: 12.5\nTotal: 12.5"),
    (["0"], "Total: 0")],
   "tryFrom devuelve null cuando el texto no es una talla."),
], "Propiedades y métodos `static`, el operador `::`, constantes de clase (con visibilidad), `self` frente a `static`, y enums respaldados y puros con `case`, `->value`, `->name`, `from`, `tryFrom`, `cases()`, métodos en enums y su uso como tipos.",
   "Clases y herencia (lecciones 39 y 42), `match` (lección 7) y tipos de parámetros (lección 18).")

# ---------------------------------------------------------------- 46
ej(r'''
<?php
interface Pago {
    public function comision(float $monto): float;
}
class Efectivo implements Pago {
    public function comision(float $monto): float { return 0; }
}
class Tarjeta implements Pago {
    public function __construct(private float $tasa = 0.03) {}
    public function comision(float $monto): float { return $monto * $this->tasa; }
}
class Transferencia implements Pago {
    public function comision(float $monto): float { return 1.5; }
}
function totalConComision(array $pagos, float $monto): float {
    return array_sum(array_map(fn(Pago $p) => $p->comision($monto), $pagos));
}
$metodos = [new Efectivo(), new Tarjeta(), new Transferencia(), new Tarjeta(0.05)];
foreach ($metodos as $m) {
    echo get_class($m), ": ", $m->comision(200), "\n";
}
echo totalConComision($metodos, 200), "\n";
''', "Efectivo: 0\nTarjeta: 6\nTransferencia: 1.5\nTarjeta: 10\n17.5", etiqueta=False)
ej(r'''
interface Canal {
    public function enviar(string $mensaje): string;
}
class Email implements Canal {
    public function enviar(string $mensaje): string { return "email: $mensaje"; }
}
class Sms implements Canal {
    public function enviar(string $mensaje): string { return "sms: $mensaje"; }
}
class Aviso {
    public function __construct(private Canal $canal) {
    }
    public function avisar(string $texto): string {
        return $this->canal->enviar(strtoupper($texto));
    }
}
echo (new Aviso(new Email()))->avisar("hola"), " | ", (new Aviso(new Sms()))->avisar("hola"), "\n";
class Motor {
    public function __construct(public int $caballos) {}
    public function describir(): string { return "motor de {$this->caballos} cv"; }
}
class Coche {
    private Motor $motor;
    public function __construct(int $caballos) {
        $this->motor = new Motor($caballos);
    }
    public function describir(): string { return "Coche con " . $this->motor->describir(); }
}
echo (new Coche(90))->describir(), "\n";
''', "email: HOLA | sms: HOLA\nCoche con motor de 90 cv")
ej_error('''<?php
interface Canal {
    public function enviar(string $m): string;
    public function nombre(): string;
}
class Sms implements Canal {
    public function enviar(string $m): string { return $m; }
}''', "Fatal error: Class Sms contains 1 abstract method and must therefore be declared abstract or implement the remaining methods (Canal::nombre)", etiqueta=False)

leccion(46, "Polimorfismo y composición", r'''
Polimorfismo significa «muchas formas». En programación es la capacidad de tratar a objetos de clases distintas de la misma manera, porque todos cumplen el mismo contrato, y que cada uno responda a su manera. Ya lo viste sin darle nombre: el arreglo de animales de la lección 42 mezclaba perros y gatos, y `presentarse()` se comportaba distinto en cada uno.

Aquí está el valor práctico. Imagina una tienda que acepta varios métodos de pago, cada uno con su propia comisión. Sin polimorfismo, el código que cobra tendría un `if` o un `match` para cada método, y agregar uno nuevo obligaría a tocar todo ese código. Con polimorfismo, defines un contrato y cada método de pago lo cumple:

```
<?php
interface Pago {
    public function comision(float $monto): float;
}
class Efectivo implements Pago {
    public function comision(float $monto): float { return 0; }
}
class Tarjeta implements Pago {
    public function __construct(private float $tasa = 0.03) {}
    public function comision(float $monto): float { return $monto * $this->tasa; }
}
class Transferencia implements Pago {
    public function comision(float $monto): float { return 1.5; }
}
function totalConComision(array $pagos, float $monto): float {
    return array_sum(array_map(fn(Pago $p) => $p->comision($monto), $pagos));
}
$metodos = [new Efectivo(), new Tarjeta(), new Transferencia(), new Tarjeta(0.05)];
foreach ($metodos as $m) {
    echo get_class($m), ": ", $m->comision(200), "\n";
}
echo totalConComision($metodos, 200), "\n";
```

Salida:

```
Efectivo: 0
Tarjeta: 6
Transferencia: 1.5
Tarjeta: 10
17.5
```

Observa que `totalConComision` solo sabe de la interfaz `Pago`: no le importa si es efectivo, tarjeta o algo que todavía no existe. Si mañana agregas `Criptomoneda implements Pago`, esa función sigue funcionando sin cambiar una sola línea. Esa es la gran ventaja: el código se abre a nuevas variantes sin modificar el que ya funciona. Cuando veas un `match` o una cadena de `if` que pregunta «¿de qué tipo es esto?» para decidir qué hacer, piensa si no se resolvería mejor con polimorfismo.

Composición. La herencia dice «es un». La composición dice «tiene un»: un objeto contiene a otros y les delega parte del trabajo. Un coche tiene un motor (no es un motor). Un aviso tiene un canal de envío (no es un canal).

```
interface Canal {
    public function enviar(string $mensaje): string;
}
class Email implements Canal {
    public function enviar(string $mensaje): string { return "email: $mensaje"; }
}
class Sms implements Canal {
    public function enviar(string $mensaje): string { return "sms: $mensaje"; }
}
class Aviso {
    public function __construct(private Canal $canal) {
    }
    public function avisar(string $texto): string {
        return $this->canal->enviar(strtoupper($texto));
    }
}
echo (new Aviso(new Email()))->avisar("hola"), " | ", (new Aviso(new Sms()))->avisar("hola"), "\n";
```

Salida: `email: HOLA | sms: HOLA`. `Aviso` no sabe cómo se envía nada: recibe un `Canal` por el constructor y le pide que envíe. Esto se llama inyección de dependencias: en vez de que `Aviso` cree internamente su canal (`new Email()` adentro, y quedaría atado a él para siempre), se lo entregan desde afuera. Así, cambiar de email a SMS es cambiar una línea, y para probar `Aviso` puedes darle un canal falso.

Hay dos formas de componer: que el objeto reciba a su colaborador de fuera (inyección, lo que acabas de ver), o que lo cree él mismo cuando es un detalle interno que nadie más debe conocer (un `Coche` que crea su propio `Motor` en el constructor).

```
class Coche {
    private Motor $motor;
    public function __construct(int $caballos) {
        $this->motor = new Motor($caballos);
    }
    public function describir(): string { return "Coche con " . $this->motor->describir(); }
}
```

`(new Coche(90))->describir()` da `Coche con motor de 90 cv`.

Una regla muy repetida en programación: prefiere composición sobre herencia. La herencia ata a las clases hijas al padre de forma muy rígida, y las jerarquías crecen y se enredan. Con composición juntas piezas pequeñas e intercambiables. Cuando dudes entre las dos, pregunta: ¿la relación es realmente «es un»? Si solo quieres reutilizar código, usa composición.

Las dos ideas trabajan juntas: componer objetos que cumplen interfaces. Ese es el estilo de casi todo el código PHP moderno.

Errores comunes:
Crear con `new` dentro de una clase todas sus dependencias: queda imposible de cambiar y de probar.
Heredar solo para reutilizar código, aunque no haya relación «es un».
Declarar el tipo del parámetro con la clase concreta (`Email $canal`) en vez de la interfaz (`Canal $canal`): pierdes el polimorfismo.
Preguntar el tipo con `instanceof` por todas partes para decidir qué hacer: señal de que falta polimorfismo.
Olvidar un método de la interfaz en una clase nueva: `Fatal error: Class Sms contains 1 abstract method and must therefore be declared abstract or implement the remaining methods (Canal::nombre)`.

Idea clave: el polimorfismo trata objetos distintos igual porque cumplen el mismo contrato (interfaz); la composición arma objetos con piezas (que recibe por el constructor), y casi siempre es mejor que la herencia para reutilizar.
''', [
 P("¿Qué se imprime?", r'''
interface Pago { public function comision(float $m): float; }
class Efectivo implements Pago { public function comision(float $m): float { return 0; } }
class Tarjeta implements Pago { public function comision(float $m): float { return $m * 0.1; } }
$ms = [new Efectivo(), new Tarjeta()];
$t = 0;
foreach ($ms as $m) {
    $t += $m->comision(100);
}
echo $t;
''', "10", "0", "110"),
 F("Haz que Aviso reciba cualquier canal a través de la interfaz.", r'''
interface Canal { public function enviar(string $m): string; }
class Email implements Canal {
    public function enviar(string $m): string { return "email: $m"; }
}
class Aviso {
    public function __construct(private {{Canal}} $canal) {}
    public function avisar(string $t): string { return $this->canal->{{enviar}}($t); }
}
echo (new Aviso(new Email()))->avisar("hola");
''', ["Email", "send", "interface"], "email: hola"),
 O("Ordena el programa: crea el canal, entrégaselo al aviso, pide que envíe «hola» y muestra lo que devolvió.", [
   r'$canal = new Email();', r'$aviso = new Aviso($canal);', r'$texto = $aviso->enviar("hola");', r'echo $texto;'],
   "email: hola",
   antes=r'''interface Canal { public function enviar(string $m): string; }
class Email implements Canal { public function enviar(string $m): string { return "email: $m"; } }
class Aviso {
    public function __construct(private Canal $canal) {}
    public function enviar(string $t): string { return $this->canal->enviar($t); }
}'''),
 X("Esta clase dice implementar la interfaz Canal pero le falta un método, y el programa no arranca. Arréglalo agregando nombre() que devuelva «sms».", r'''
interface Canal {
    public function enviar(string $m): string;
    public function nombre(): string;
}
class Sms implements Canal {
    public function enviar(string $m): string { return $m; }
}
echo (new Sms())->nombre();
''', r'''
interface Canal {
    public function enviar(string $m): string;
    public function nombre(): string;
}
class Sms implements Canal {
    public function enviar(string $m): string { return $m; }
    public function nombre(): string { return "sms"; }
}
echo (new Sms())->nombre();
''', [([], "sms")], "Toda clase que implementa una interfaz debe escribir todos sus métodos."),
 W("Reto: tienda. Escribe la interfaz Descuento (aplicar(float $subtotal): float), las clases Ninguno, Porcentaje (recibe el porcentaje) y Fijo (recibe el monto, sin bajar el total de 0), y una clase Carrito que reciba un Descuento por el constructor, guarde productos (agregar(string $nombre, float $precio, int $cantidad)) y tenga subtotal(), descuento() y total(). Lee el descuento (ninguno, porcentaje o fijo y su valor, una línea cada uno) y luego N con N líneas «nombre precio cantidad». Muestra tres líneas: Subtotal: X, Descuento: Y y Total: Z.", [
   r'''
interface Descuento {
    public function aplicar(float $subtotal): float;
}
class Ninguno implements Descuento {
    public function aplicar(float $subtotal): float {
        return $subtotal;
    }
}
class Porcentaje implements Descuento {
    public function __construct(private float $porcentaje) {
    }

    public function aplicar(float $subtotal): float {
        return $subtotal * (1 - $this->porcentaje / 100);
    }
}
class Fijo implements Descuento {
    public function __construct(private float $monto) {
    }

    public function aplicar(float $subtotal): float {
        return max(0, $subtotal - $this->monto);
    }
}
class Carrito {
    private array $lineas = [];

    public function __construct(private Descuento $descuento) {
    }

    public function agregar(string $nombre, float $precio, int $cantidad): void {
        $this->lineas[] = ["nombre" => $nombre, "precio" => $precio, "cantidad" => $cantidad];
    }

    public function subtotal(): float {
        $suma = 0;
        foreach ($this->lineas as $linea) {
            $suma += $linea["precio"] * $linea["cantidad"];
        }
        return $suma;
    }

    public function total(): float {
        return $this->descuento->aplicar($this->subtotal());
    }

    public function descuento(): float {
        return $this->subtotal() - $this->total();
    }
}
$tipo = trim(fgets(STDIN));
$valor = (float) trim(fgets(STDIN));
$d = match ($tipo) {
    "porcentaje" => new Porcentaje($valor),
    "fijo" => new Fijo($valor),
    default => new Ninguno(),
};
$carrito = new Carrito($d);
$n = (int) trim(fgets(STDIN));
for ($i = 0; $i < $n; $i++) {
    [$nombre, $precio, $cantidad] = explode(" ", trim(fgets(STDIN)));
    $carrito->agregar($nombre, (float) $precio, (int) $cantidad);
}
echo "Subtotal: ", $carrito->subtotal(), "\n";
echo "Descuento: ", $carrito->descuento(), "\n";
echo "Total: ", $carrito->total();
'''],
   [(["porcentaje", "10", "2", "pan 2 5", "leche 3.5 2"], "Subtotal: 17\nDescuento: 1.7\nTotal: 15.3"),
    (["fijo", "20", "1", "libro 15 1"], "Subtotal: 15\nDescuento: 15\nTotal: 0"),
    (["ninguno", "0", "1", "te 4 3"], "Subtotal: 12\nDescuento: 0\nTotal: 12")],
   "Carrito no sabe qué tipo de descuento recibe: solo le pide aplicar()."),
], "Polimorfismo (tratar objetos distintos por su interfaz común), composición («tiene un») frente a herencia («es un»), inyección de dependencias por el constructor, objetos que contienen a otros y la regla de preferir composición.",
   "Herencia (lección 42), interfaces (lección 43), encapsulación (lección 41) y listas de registros (lección 14).")

# ---------------------------------------------------------------- 47
ej(r'''
<?php
function dividir(float $a, float $b): float {
    if ($b == 0) {
        throw new InvalidArgumentException("No se puede dividir entre cero");
    }
    return $a / $b;
}
try {
    echo dividir(10, 2), "\n";
    echo dividir(1, 0), "\n";
    echo "no llega\n";
} catch (InvalidArgumentException $e) {
    echo "Error: ", $e->getMessage(), "\n";
} finally {
    echo "fin\n";
}
''', "5\nError: No se puede dividir entre cero\nfin", etiqueta=False)
ej(r'''
class SaldoInsuficiente extends Exception {
    public function __construct(public readonly float $faltante) {
        parent::__construct("Faltan $faltante");
    }
}
class Cuenta {
    private float $saldo = 100;
    public function retirar(float $m): void {
        if ($m <= 0) {
            throw new InvalidArgumentException("Monto inválido", 10);
        }
        if ($m > $this->saldo) {
            throw new SaldoInsuficiente($m - $this->saldo);
        }
        $this->saldo -= $m;
    }
}
$c = new Cuenta();
foreach ([30, 500, -1] as $monto) {
    try {
        $c->retirar($monto);
        echo "retiró $monto\n";
    } catch (SaldoInsuficiente $e) {
        echo $e->getMessage(), " (", $e->faltante, ")\n";
    } catch (InvalidArgumentException | TypeError $e) {
        echo get_class($e), " ", $e->getCode(), " ", $e->getMessage(), "\n";
    }
}
try {
    echo intdiv(1, 0);
} catch (DivisionByZeroError $e) {
    echo $e->getMessage(), "\n";
}
try {
    echo json_decode("{mal", false, 512, JSON_THROW_ON_ERROR);
} catch (JsonException $e) {
    echo "JSON: ", $e->getMessage(), "\n";
}
try {
    try {
        throw new RuntimeException("interno");
    } catch (RuntimeException $e) {
        throw new LogicException("externo", 0, $e);
    }
} catch (Exception $e) {
    echo $e->getMessage(), " <- ", $e->getPrevious()->getMessage(), "\n";
}
function probar(): string {
    try {
        return "try";
    } finally {
        echo "[finally] ";
    }
}
echo probar();
''', "retiró 30\nFaltan 430 (430)\nInvalidArgumentException 10 Monto inválido\nDivision by zero\nJSON: Syntax error\nexterno <- interno\n[finally] try")
ej_error('''<?php
function f() {
    throw new RuntimeException("falló");
}
f();''', "Fatal error: Uncaught RuntimeException: falló in /ruta/programa.php:3", etiqueta=False)

leccion(47, "Excepciones", r'''
Un programa puede fallar de muchas maneras: dividir entre cero, abrir un archivo que no existe, recibir un dato inválido, perder la conexión con la base de datos. Hasta ahora devolvías `false` o un mensaje para avisar del problema, pero eso tiene dos defectos: quien llama puede olvidarse de comprobar el resultado y seguir como si nada, y a veces el error ocurre muy adentro, y habría que ir pasando el aviso por cada nivel. Una excepción es la forma moderna de avisar de un fallo: se lanza (`throw`) y, o alguien la atrapa (`catch`), o el programa se detiene con un error.

Imagina una alarma de incendio: en cuanto suena, todos dejan lo que hacen y alguien con la responsabilidad adecuada se encarga.

```
<?php
function dividir(float $a, float $b): float {
    if ($b == 0) {
        throw new InvalidArgumentException("No se puede dividir entre cero");
    }
    return $a / $b;
}
try {
    echo dividir(10, 2), "\n";
    echo dividir(1, 0), "\n";
    echo "no llega\n";
} catch (InvalidArgumentException $e) {
    echo "Error: ", $e->getMessage(), "\n";
} finally {
    echo "fin\n";
}
```

Salida:

```
5
Error: No se puede dividir entre cero
fin
```

Paso a paso:
`throw new InvalidArgumentException("mensaje")` crea un objeto excepción y lo lanza: la función se interrumpe en ese punto
Dentro de `try { ... }` se escribe el código que puede fallar. En cuanto algo lanza una excepción, el resto del bloque se salta (por eso nunca se escribe `no llega`)
`catch (InvalidArgumentException $e) { ... }` atrapa las excepciones de ese tipo; `$e` es el objeto, y con `$e->getMessage()` se lee su mensaje
`finally { ... }` se ejecuta **siempre**, con o sin error: sirve para limpiar (cerrar un archivo, soltar una conexión)

Fíjate en que la excepción «saltó» desde dentro de `dividir` hasta el `catch`, sin que `dividir` ni quien la llama tuvieran que ir pasando ningún aviso: viaja hacia arriba por la cadena de llamadas hasta que alguien la atrapa. Si nadie la atrapa, el programa termina con `Fatal error: Uncaught RuntimeException: falló in ...` y la lista de llamadas que llevó hasta ahí.

Tipos de excepciones. Las excepciones son clases, organizadas por herencia. Las más usadas son `Exception` (la base), `InvalidArgumentException` (argumento inválido), `RuntimeException` (error al ejecutar), `LogicException` y `DomainException`. Puedes crear las tuyas heredando de ellas, con los datos extra que necesites:

```
class SaldoInsuficiente extends Exception {
    public function __construct(public readonly float $faltante) {
        parent::__construct("Faltan $faltante");
    }
}
```

Y se pueden poner varios `catch` seguidos para tratar cada tipo de forma distinta (PHP elige el primero que coincide), o unir tipos con `|`:

```
try {
    $c->retirar($monto);
    echo "retiró $monto\n";
} catch (SaldoInsuficiente $e) {
    echo $e->getMessage(), " (", $e->faltante, ")\n";
} catch (InvalidArgumentException | TypeError $e) {
    echo get_class($e), " ", $e->getCode(), " ", $e->getMessage(), "\n";
}
```

Con una cuenta de 100 y los montos 30, 500 y −1 se ve: `retiró 30`, `Faltan 430 (430)` y `InvalidArgumentException 10 Monto inválido` (el 10 es el código que se pasó como segundo argumento al crearla; se lee con `getCode()`). Pon siempre los `catch` más específicos primero y los más generales después.

Exception y Error. PHP tiene dos ramas de «cosas lanzables», que comparten la interfaz `Throwable`: `Exception` (los errores que tú lanzas y esperas manejar) y `Error` (los errores del propio lenguaje, como `TypeError` o `DivisionByZeroError`). Un `catch (Exception $e)` **no** atrapa un `Error`; para atrapar ambos, `catch (Throwable $e)`.

```
try {
    echo intdiv(1, 0);
} catch (DivisionByZeroError $e) {
    echo $e->getMessage();
}
```

Muestra `Division by zero`. Algunas funciones de PHP pueden lanzar excepciones si se lo pides: `json_decode($texto, false, 512, JSON_THROW_ON_ERROR)` lanza `JsonException` (con el mensaje `Syntax error`) en vez de devolver `null`, lo que evita el error silencioso de la lección 29.

Encadenar excepciones. Cuando atrapas una excepción de bajo nivel y lanzas otra más significativa para quien la reciba, conserva la original pasándola como tercer argumento; se lee con `getPrevious()`:

```
try {
    try {
        throw new RuntimeException("interno");
    } catch (RuntimeException $e) {
        throw new LogicException("externo", 0, $e);
    }
} catch (Exception $e) {
    echo $e->getMessage(), " <- ", $e->getPrevious()->getMessage(), "\n";
}
```

Muestra `externo <- interno`.

Sobre `finally`: se ejecuta incluso si el `try` termina con `return`. En una función cuyo `try` hace `return "try";`, el `finally` imprime su texto antes de que la función devuelva el valor.

Buenas prácticas:
Lanza excepciones para situaciones **excepcionales** (algo salió mal), no para controlar el flujo normal («si no hay resultados» no es una excepción).
Atrapa solo lo que sabes manejar. Un `catch` vacío (que se traga el error) es de las peores cosas que puedes escribir: oculta fallos y los vuelve imposibles de encontrar.
Escribe mensajes que expliquen el problema y con qué dato ocurrió.
Atrapa en el nivel donde puedas hacer algo útil (mostrar un mensaje, reintentar), no en cada función.
Aplica esto a lo que dejaste pendiente: los métodos `retirar` y `depositar` de la lección 41 devolvían `false`; con excepciones, quien los use no puede ignorar el fallo por descuido.

Errores comunes:
Atrapar `Exception` esperando atrapar un `TypeError` (es un `Error`).
Poner un `catch` general antes que uno específico: el específico nunca se ejecuta.
Un `catch` que no hace nada.
Olvidar que `finally` se ejecuta también cuando hay `return` o `throw`.
Lanzar `Exception` para todo, en vez de usar tipos con significado.

Idea clave: `throw` lanza una excepción, `try`/`catch` la atrapa y `finally` se ejecuta siempre; se organizan en clases que puedes extender, y no se debe atrapar lo que no se sabe manejar.
''', [
 P("¿Qué se imprime?", r'''
try {
    echo "a";
    throw new Exception("x");
    echo "b";
} catch (Exception $e) {
    echo "c";
} finally {
    echo "d";
}
''', "acd", "abcd", "ac"),
 F("Atrapa el error de división entre cero.", r'''
try {
    echo intdiv(10, 0);
} {{catch}} ({{DivisionByZeroError}} $e) {
    echo "no se puede";
}
''', ["Exception", "except", "finally"], "no se puede"),
 O("Ordena el bloque: intenta dividir entre cero, atrapa el error mostrando su mensaje y siempre muestra «fin».", [
   r'try {', r'    echo intdiv(10, 0);', r'} catch (DivisionByZeroError $e) {', r'    echo $e->getMessage();',
   r'} finally { echo " fin"; }'], "Division by zero fin"),
 X("Esta función lanza una excepción con una edad inválida y el programa termina con un error fatal. Arréglalo atrapándola y mostrando «Error: » seguido del mensaje.", r'''
function validarEdad(int $e): int {
    if ($e < 0) {
        throw new InvalidArgumentException("Edad inválida");
    }
    return $e;
}
echo validarEdad(-5);
''', r'''
function validarEdad(int $e): int {
    if ($e < 0) {
        throw new InvalidArgumentException("Edad inválida");
    }
    return $e;
}
try {
    echo validarEdad(-5);
} catch (InvalidArgumentException $e) {
    echo "Error: " . $e->getMessage();
}
''', [([], "Error: Edad inválida")], "Rodea la llamada con try y catch."),
 W("Reto: cuenta bancaria con excepciones. Escribe la excepción SaldoInsuficiente (con el monto que falta) y la clase Cuenta (saldo inicial 0) con depositar(float) y retirar(float): ambos lanzan InvalidArgumentException con «Monto inválido» si el monto no es mayor que 0, y retirar lanza SaldoInsuficiente («Saldo insuficiente: faltan X») si no alcanza. Lee comandos hasta el final de la entrada («depositar 100», «retirar 30»). Muestra una línea Error: mensaje por cada fallo, y al final Saldo: N.", [
   r'''
class SaldoInsuficiente extends Exception {
    public function __construct(public readonly float $faltante) {
        parent::__construct("Saldo insuficiente: faltan $faltante");
    }
}
class Cuenta {
    private float $saldo = 0;

    public function depositar(float $monto): void {
        if ($monto <= 0) {
            throw new InvalidArgumentException("Monto inválido");
        }
        $this->saldo += $monto;
    }

    public function retirar(float $monto): void {
        if ($monto <= 0) {
            throw new InvalidArgumentException("Monto inválido");
        }
        if ($monto > $this->saldo) {
            throw new SaldoInsuficiente($monto - $this->saldo);
        }
        $this->saldo -= $monto;
    }

    public function saldo(): float {
        return $this->saldo;
    }
}
$cuenta = new Cuenta();
while (($linea = fgets(STDIN)) !== false) {
    [$orden, $monto] = explode(" ", trim($linea));
    try {
        if ($orden === "depositar") {
            $cuenta->depositar((float) $monto);
        } else {
            $cuenta->retirar((float) $monto);
        }
    } catch (SaldoInsuficiente | InvalidArgumentException $e) {
        echo "Error: ", $e->getMessage(), "\n";
    }
}
echo "Saldo: ", $cuenta->saldo();
'''],
   [(["depositar 100", "retirar 30", "retirar 500", "depositar -5"], "Error: Saldo insuficiente: faltan 430\nError: Monto inválido\nSaldo: 70"),
    (["retirar 10"], "Error: Saldo insuficiente: faltan 10\nSaldo: 0"), (["depositar 50.5"], "Saldo: 50.5")],
   "Cada método lanza su excepción; el bucle principal las atrapa y sigue con el siguiente comando."),
], "Excepciones con `throw`, `try`, `catch` y `finally`, `getMessage`, `getCode` y `getPrevious`, la jerarquía `Exception` y `Error` con `Throwable`, excepciones propias con `extends`, varios `catch` y uniones con `|`, `JSON_THROW_ON_ERROR`, encadenar excepciones y las buenas prácticas.",
   "Herencia (lección 42), clases y encapsulación (lecciones 39 a 41), ciclos de lectura de entrada (lección 30) y errores de PHP (lecciones 17 a 19).")

# ---------------------------------------------------------------- 48
ej(r'''
<?php
class Punto {
    public function __construct(public int $x, public int $y) {
    }

    public function __toString(): string {
        return "({$this->x}, {$this->y})";
    }
}
$p = new Punto(1, 2);
echo $p, " ", "Punto: " . new Punto(3, 4), " ", strlen((string) $p), "\n";
var_dump($p instanceof Stringable);
class Suma {
    public function __construct(private int $n) {
    }

    public function __invoke(int $x): int {
        return $x + $this->n;
    }
}
$f = new Suma(5);
echo $f(10), " ", implode(",", array_map($f, [1, 2, 3])), " ", is_callable($f) ? "callable" : "no", "\n";
class Config {
    private array $datos = ["nombre" => "App", "version" => 2];

    public function __get(string $clave): mixed {
        return $this->datos[$clave] ?? null;
    }

    public function __isset(string $clave): bool {
        return isset($this->datos[$clave]);
    }
}
$c = new Config();
echo $c->nombre, $c->version, " ", var_export($c->nada, true), " ", isset($c->nombre) ? "sí" : "no", "\n";
''', "(1, 2) Punto: (3, 4) 6\nbool(true)\n15 6,7,8 callable\nApp2 NULL sí", etiqueta=False)
ej(r'''
class Direccion {
    public function __construct(public string $ciudad) {
    }
}
class Pedido {
    public function __construct(public Direccion $dir) {
    }
}
$a = new Pedido(new Direccion("Lima"));
$b = clone $a;
$b->dir->ciudad = "Cusco";
echo $a->dir->ciudad, "\n";
class PedidoSeguro {
    public function __construct(public Direccion $dir) {
    }

    public function __clone() {
        $this->dir = clone $this->dir;
    }
}
$c = new PedidoSeguro(new Direccion("Lima"));
$d = clone $c;
$d->dir->ciudad = "Cusco";
echo $c->dir->ciudad, " ", $d->dir->ciudad, "\n";
class Caja {
    public function __construct(public int $valor) {}
}
var_dump(new Caja(1) == new Caja(1), new Caja(1) === new Caja(1), new Caja(1) == new Caja(2));
$x = new Caja(1);
$y = $x;
var_dump($x === $y);
class Usuario implements JsonSerializable {
    public function __construct(public string $nombre, private string $clave) {
    }

    public function jsonSerialize(): array {
        return ["nombre" => $this->nombre];
    }
}
class Simple {
    public string $a = "x";
    protected string $b = "y";
    private string $c = "z";
}
echo json_encode(new Usuario("Ana", "secreta")), " ", json_encode(new Simple()), "\n";
''', "Cusco\nLima Cusco\nbool(true)\nbool(false)\nbool(false)\nbool(true)\n{\"nombre\":\"Ana\"} {\"a\":\"x\"}")

leccion(48, "Métodos mágicos, comparar y clonar objetos", r'''
PHP reserva unos métodos cuyo nombre empieza con dos guiones bajos (`__`). Se llaman métodos mágicos, y PHP los llama solo cuando ocurre algo concreto con el objeto. Ya conoces `__construct` y `__destruct`. Aquí vemos los más útiles, y cómo se comparan y se copian los objetos.

`__toString` se ejecuta cuando el objeto se usa donde se esperaba un texto (un `echo`, una concatenación):

```
<?php
class Punto {
    public function __construct(public int $x, public int $y) {
    }

    public function __toString(): string {
        return "({$this->x}, {$this->y})";
    }
}
$p = new Punto(1, 2);
echo $p, " ", "Punto: " . new Punto(3, 4), " ", strlen((string) $p), "\n";
var_dump($p instanceof Stringable);
```

Salida:

```
(1, 2) Punto: (3, 4) 6
bool(true)
```

Sin `__toString`, hacer `echo $p` daría un error. Al definirlo, el objeto sabe cómo «mostrarse». Y PHP además marca automáticamente la clase como `Stringable` (una interfaz que existe en el lenguaje).

`__invoke` permite usar un objeto como si fuera una función: `$f(10)`. Eso lo hace un callable que puede pasarse a `array_map` y compañía, y además guarda datos propios (estado):

```
class Suma {
    public function __construct(private int $n) {
    }

    public function __invoke(int $x): int {
        return $x + $this->n;
    }
}
$f = new Suma(5);
echo $f(10), " ", implode(",", array_map($f, [1, 2, 3])), "\n";
```

Salida: `15 6,7,8`.

`__get`, `__set` e `__isset` se ejecutan cuando se lee, se escribe o se pregunta por una propiedad que **no existe** o que no es accesible. Permiten comportamientos «dinámicos»:

```
class Config {
    private array $datos = ["nombre" => "App", "version" => 2];

    public function __get(string $clave): mixed {
        return $this->datos[$clave] ?? null;
    }

    public function __isset(string $clave): bool {
        return isset($this->datos[$clave]);
    }
}
$c = new Config();
echo $c->nombre, $c->version, " ", isset($c->nombre) ? "sí" : "no", "\n";
```

Salida: `App2 sí`. Son poderosos pero **muy fáciles de abusar**: esconden de dónde viene cada dato, desorientan a los editores y dificultan encontrar errores (un error de escritura en `$c->nmbre` ya no avisa, devuelve `null`). Úsalos con moderación; casi siempre son mejores los métodos explícitos y las propiedades declaradas. Existe también `__call` (para llamadas a métodos que no existen), con los mismos riesgos.

Comparar objetos. Ya viste que `==` compara clase y valores, y `===` compara si es literalmente el mismo objeto:

```
class Caja {
    public function __construct(public int $valor) {}
}
var_dump(new Caja(1) == new Caja(1), new Caja(1) === new Caja(1), new Caja(1) == new Caja(2));
$x = new Caja(1);
$y = $x;
var_dump($x === $y);
```

Salida: `true`, `false`, `false` y `true`. Dos cajas con el mismo valor son «iguales» (`==`) pero no «la misma» (`===`); `$x` e `$y` sí son la misma, porque apuntan al mismo objeto.

Clonar objetos. Ya viste que `clone` crea un objeto nuevo con las mismas propiedades. Pero la copia es superficial (shallow): si una propiedad es **otro objeto**, la copia comparte ese objeto interno con el original. Es una trampa muy común:

```
$a = new Pedido(new Direccion("Lima"));
$b = clone $a;
$b->dir->ciudad = "Cusco";
echo $a->dir->ciudad, "\n";
```

Muestra `Cusco`: al cambiar la dirección del pedido copiado se cambió también la del original, porque ambos pedidos apuntan a la misma `Direccion`. Se arregla con el método mágico `__clone`, que PHP llama sobre la copia recién creada, para que clone también lo que haga falta (copia profunda):

```
class PedidoSeguro {
    public function __construct(public Direccion $dir) {
    }

    public function __clone() {
        $this->dir = clone $this->dir;
    }
}
```

Con esa clase, `$c = new PedidoSeguro(new Direccion("Lima")); $d = clone $c; $d->dir->ciudad = "Cusco";` deja `$c` en `Lima` y `$d` en `Cusco`.

Objetos y JSON. `json_encode` sobre un objeto incluye solo sus propiedades **públicas**. Si quieres decidir qué se exporta (por ejemplo, ocultar una contraseña), implementa la interfaz `JsonSerializable` con el método `jsonSerialize()`, que devuelve el arreglo que se convertirá:

```
class Usuario implements JsonSerializable {
    public function __construct(public string $nombre, private string $clave) {
    }

    public function jsonSerialize(): array {
        return ["nombre" => $this->nombre];
    }
}
echo json_encode(new Usuario("Ana", "secreta"));
```

Muestra `{"nombre":"Ana"}`; la clave nunca sale. (Sin la interfaz, una clase con una propiedad pública `a` y otras protegidas o privadas exporta solo `{"a":"x"}`.)

Errores comunes:
Usar `echo $objeto` sin definir `__toString`.
Hacer demasiado en `__get` y `__set`: el código se vuelve un misterio.
Olvidar que `clone` es superficial: los objetos dentro del objeto se comparten.
Comparar objetos con `==` cuando querías saber si son el mismo (usa `===`), o con `===` cuando querías saber si tienen los mismos datos (usa `==`).
Exportar un objeto con `json_encode` sin revisar qué propiedades públicas se van a filtrar.

Idea clave: los métodos mágicos (`__toString`, `__invoke`, `__get`, `__clone`) personalizan cómo se comporta un objeto en situaciones concretas; `==` compara valores y `===` identidad, `clone` copia solo la primera capa (usa `__clone` para copiar a fondo), y `JsonSerializable` controla el JSON.
''', [
 P("¿Qué se imprime?", r'''
class Punto {
    public function __construct(public int $x, public int $y) {}
    public function __toString(): string { return "($this->x,$this->y)"; }
}
echo "P=" . new Punto(1, 2);
''', "P=(1,2)", "P=Punto", "P="),
 F("Haz que el objeto se pueda mostrar como texto.", r'''
class Etiqueta {
    public function __construct(private string $t) {}
    public function {{__toString}}(): string { return "[" . $this->t . "]"; }
}
$e = new Etiqueta("hola");
echo "Etiqueta: " . {{$e}};
''', ["__invoke", "__get", "$this"], "Etiqueta: [hola]"),
 O("Ordena el programa: crea una caja, clónala, cambia el valor de la copia y muestra los dos valores (original y copia).", [
   r'$a = new Caja(5);', r'$b = clone $a;', r'$b->valor = 9;', r'echo $a->valor, $b->valor;'], "59",
   antes=r'''class Caja {
    public function __construct(public int $valor) {}
}'''),
 X("Este programa debería dejar el pedido original en Lima al cambiar la ciudad de la copia, pero el original cambia también. Arréglalo con __clone.", r'''
class Direccion {
    public function __construct(public string $ciudad) {}
}
class Pedido {
    public function __construct(public Direccion $dir) {}
}
$a = new Pedido(new Direccion("Lima"));
$b = clone $a;
$b->dir->ciudad = "Cusco";
echo $a->dir->ciudad;
''', r'''
class Direccion {
    public function __construct(public string $ciudad) {}
}
class Pedido {
    public function __construct(public Direccion $dir) {}
    public function __clone() {
        $this->dir = clone $this->dir;
    }
}
$a = new Pedido(new Direccion("Lima"));
$b = clone $a;
$b->dir->ciudad = "Cusco";
echo $a->dir->ciudad;
''', [([], "Lima")], "La copia comparte el objeto interno con el original."),
 W("Reto: fracciones. Escribe una clase Fraccion (numerador y denominador, siempre simplificada con el máximo común divisor) con el método sumar(Fraccion): Fraccion que devuelva una fracción nueva y __toString que muestre «n/d» (o solo «n» si el denominador es 1). Lee dos fracciones con el formato n/d y muestra su suma.", [
   r'''
class Fraccion {
    public readonly int $n;
    public readonly int $d;

    public function __construct(int $n, int $d) {
        $mcd = self::mcd(abs($n), abs($d));
        $this->n = intdiv($n, $mcd);
        $this->d = intdiv($d, $mcd);
    }

    private static function mcd(int $a, int $b): int {
        while ($b !== 0) {
            [$a, $b] = [$b, $a % $b];
        }
        return $a === 0 ? 1 : $a;
    }

    public function sumar(Fraccion $otra): Fraccion {
        return new Fraccion($this->n * $otra->d + $otra->n * $this->d, $this->d * $otra->d);
    }

    public function __toString(): string {
        return $this->d === 1 ? (string) $this->n : "{$this->n}/{$this->d}";
    }
}
[$n1, $d1] = explode("/", trim(fgets(STDIN)));
[$n2, $d2] = explode("/", trim(fgets(STDIN)));
echo (new Fraccion((int) $n1, (int) $d1))->sumar(new Fraccion((int) $n2, (int) $d2));
'''],
   [(["1/2", "1/3"], "5/6"), (["1/2", "1/2"], "1"), (["2/4", "1/4"], "3/4"), (["1/6", "1/3"], "1/2"),
    (["3/4", "5/4"], "2")],
   "Simplifica en el constructor dividiendo entre el máximo común divisor (algoritmo de Euclides)."),
], "`__toString` y `Stringable`, `__invoke`, `__get`/`__isset` (y por qué usarlos poco), comparar objetos con `==` y `===`, copia superficial y profunda con `clone` y `__clone`, y `JsonSerializable`.",
   "Clases y constructores (lecciones 39 y 40), interfaces (lección 43), funciones callable (lección 21) y JSON (lección 29).")
