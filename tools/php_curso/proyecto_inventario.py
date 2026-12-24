"""Archivos del proyecto final «Inventario» (lecciones 64 a 67), en cuatro versiones que van creciendo.

  V64 = núcleo: base de datos, entidad, repositorio y pruebas
  V65 = V64 + capa web (router, vistas, validación, controlador, páginas)
  V66 = V65 + inicio de sesión, roles, CSRF y cabeceras de seguridad
  V67 = V66 + API con token

Estos mismos textos son los que se EJECUTAN al verificar y los que se INCRUSTAN en la teoría."""

# ------------------------------------------------------------------ núcleo (V64)
COMPOSER = '''{
    "name": "demo/inventario",
    "description": "Inventario web con inicio de sesión y API",
    "type": "project",
    "autoload": {
        "psr-4": {"App\\\\": "src/"}
    },
    "require": {
        "php": ">=8.1"
    }
}
'''

BASEDATOS = r'''<?php

declare(strict_types=1);

namespace App;

use PDO;

final class Basedatos
{
    public static function conectar(string $ruta): PDO
    {
        $pdo = new PDO("sqlite:" . $ruta, options: [
            PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
            PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
        ]);
        $pdo->exec("PRAGMA foreign_keys = ON");
        self::crearTablas($pdo);
        return $pdo;
    }

    private static function crearTablas(PDO $pdo): void
    {
        $pdo->exec("CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            correo TEXT NOT NULL UNIQUE,
            nombre TEXT NOT NULL,
            clave_hash TEXT NOT NULL,
            rol TEXT NOT NULL CHECK (rol IN ('admin', 'operador', 'lector')),
            token_hash TEXT
        )");
        $pdo->exec("CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo TEXT NOT NULL UNIQUE,
            nombre TEXT NOT NULL,
            categoria TEXT NOT NULL,
            precio REAL NOT NULL CHECK (precio >= 0),
            stock INTEGER NOT NULL DEFAULT 0 CHECK (stock >= 0)
        )");
        $pdo->exec("CREATE TABLE IF NOT EXISTS movimientos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            producto_id INTEGER NOT NULL REFERENCES productos(id) ON DELETE CASCADE,
            usuario_id INTEGER REFERENCES usuarios(id),
            cantidad INTEGER NOT NULL,
            motivo TEXT NOT NULL,
            fecha TEXT NOT NULL
        )");
    }

    /** Datos de ejemplo para desarrollo. En producción el primer administrador se crea con un script. */
    public static function sembrar(PDO $pdo): void
    {
        if ((int) $pdo->query("SELECT COUNT(*) FROM usuarios")->fetchColumn() === 0) {
            $st = $pdo->prepare("INSERT INTO usuarios (correo, nombre, clave_hash, rol) VALUES (?, ?, ?, ?)");
            foreach ([
                ["ana@tienda.com", "Ana", "Admin#2026x", "admin"],
                ["luis@tienda.com", "Luis", "Operador#2026x", "operador"],
                ["eva@tienda.com", "Eva", "Lector#2026x", "lector"],
            ] as [$correo, $nombre, $clave, $rol]) {
                $st->execute([$correo, $nombre, password_hash($clave, PASSWORD_DEFAULT), $rol]);
            }
        }
        if ((int) $pdo->query("SELECT COUNT(*) FROM productos")->fetchColumn() === 0) {
            $st = $pdo->prepare("INSERT INTO productos (codigo, nombre, categoria, precio, stock) VALUES (?, ?, ?, ?, ?)");
            foreach ([
                ["P001", "Teclado", "Periféricos", 25.5, 40],
                ["P002", "Ratón", "Periféricos", 12, 100],
                ["P003", "Monitor", "Pantallas", 150, 15],
                ["P004", "Cable HDMI", "Accesorios", 5.25, 200],
                ["P005", "Webcam", "Periféricos", 40, 0],
            ] as $fila) {
                $st->execute($fila);
            }
        }
    }
}
'''

EXC_NOENC = '''<?php

declare(strict_types=1);

namespace App\\Excepcion;

use RuntimeException;

final class ProductoNoEncontrado extends RuntimeException
{
}
'''
EXC_STOCK = EXC_NOENC.replace("ProductoNoEncontrado", "StockInsuficiente")
EXC_CODIGO = EXC_NOENC.replace("ProductoNoEncontrado", "CodigoDuplicado")

PRODUCTO = r'''<?php

declare(strict_types=1);

namespace App;

final class Producto
{
    public function __construct(
        public readonly ?int $id,
        public readonly string $codigo,
        public readonly string $nombre,
        public readonly string $categoria,
        public readonly float $precio,
        public readonly int $stock,
    ) {
    }

    public static function desdeFila(array $f): self
    {
        return new self((int) $f["id"], $f["codigo"], $f["nombre"], $f["categoria"], (float) $f["precio"], (int) $f["stock"]);
    }

    public function conStock(int $stock): self
    {
        return new self($this->id, $this->codigo, $this->nombre, $this->categoria, $this->precio, $stock);
    }

    public function aArreglo(): array
    {
        return [
            "id" => $this->id,
            "codigo" => $this->codigo,
            "nombre" => $this->nombre,
            "categoria" => $this->categoria,
            "precio" => $this->precio,
            "stock" => $this->stock,
        ];
    }
}
'''

REPOSITORIO = r'''<?php

declare(strict_types=1);

namespace App;

use App\Excepcion\CodigoDuplicado;
use App\Excepcion\ProductoNoEncontrado;
use App\Excepcion\StockInsuficiente;
use PDO;
use PDOException;
use Throwable;

final class ProductoRepositorio
{
    public function __construct(private PDO $pdo)
    {
    }

    /** @return array{items: Producto[], total: int, pagina: int, paginas: int} */
    public function buscar(string $texto = "", string $categoria = "", int $pagina = 1, int $porPagina = 3): array
    {
        $condiciones = [];
        $valores = [];
        if ($texto !== "") {
            $condiciones[] = "(nombre LIKE ? OR codigo LIKE ?)";
            $valores[] = "%" . $texto . "%";
            $valores[] = "%" . $texto . "%";
        }
        if ($categoria !== "") {
            $condiciones[] = "categoria = ?";
            $valores[] = $categoria;
        }
        $donde = $condiciones ? " WHERE " . implode(" AND ", $condiciones) : "";

        $st = $this->pdo->prepare("SELECT COUNT(*) FROM productos" . $donde);
        $st->execute($valores);
        $total = (int) $st->fetchColumn();
        $paginas = max(1, (int) ceil($total / $porPagina));
        $pagina = min(max(1, $pagina), $paginas);

        $st = $this->pdo->prepare("SELECT * FROM productos" . $donde . " ORDER BY id LIMIT ? OFFSET ?");
        foreach ($valores as $i => $valor) {
            $st->bindValue($i + 1, $valor);
        }
        $st->bindValue(count($valores) + 1, $porPagina, PDO::PARAM_INT);
        $st->bindValue(count($valores) + 2, ($pagina - 1) * $porPagina, PDO::PARAM_INT);
        $st->execute();

        return [
            "items" => array_map([Producto::class, "desdeFila"], $st->fetchAll()),
            "total" => $total,
            "pagina" => $pagina,
            "paginas" => $paginas,
        ];
    }

    /** @return string[] */
    public function categorias(): array
    {
        return $this->pdo->query("SELECT DISTINCT categoria FROM productos ORDER BY categoria")->fetchAll(PDO::FETCH_COLUMN);
    }

    public function encontrar(int $id): ?Producto
    {
        $st = $this->pdo->prepare("SELECT * FROM productos WHERE id = ?");
        $st->execute([$id]);
        $fila = $st->fetch();
        return $fila === false ? null : Producto::desdeFila($fila);
    }

    public function guardar(Producto $p): Producto
    {
        try {
            if ($p->id === null) {
                $st = $this->pdo->prepare("INSERT INTO productos (codigo, nombre, categoria, precio, stock) VALUES (?, ?, ?, ?, ?)");
                $st->execute([$p->codigo, $p->nombre, $p->categoria, $p->precio, $p->stock]);
                return $this->encontrar((int) $this->pdo->lastInsertId());
            }
            $st = $this->pdo->prepare("UPDATE productos SET codigo = ?, nombre = ?, categoria = ?, precio = ? WHERE id = ?");
            $st->execute([$p->codigo, $p->nombre, $p->categoria, $p->precio, $p->id]);
            return $this->encontrar($p->id) ?? throw new ProductoNoEncontrado("No existe el producto " . $p->id);
        } catch (PDOException $e) {
            if (str_contains($e->getMessage(), "UNIQUE constraint failed: productos.codigo")) {
                throw new CodigoDuplicado("Ya existe un producto con el código " . $p->codigo, 0, $e);
            }
            throw $e;
        }
    }

    public function borrar(int $id): bool
    {
        $st = $this->pdo->prepare("DELETE FROM productos WHERE id = ?");
        $st->execute([$id]);
        return $st->rowCount() > 0;
    }

    /** El stock solo cambia con un movimiento registrado, todo dentro de una transacción. */
    public function ajustarStock(int $id, int $cantidad, string $motivo, ?int $usuarioId): Producto
    {
        $this->pdo->beginTransaction();
        try {
            $producto = $this->encontrar($id);
            if ($producto === null) {
                throw new ProductoNoEncontrado("No existe el producto " . $id);
            }
            $nuevo = $producto->stock + $cantidad;
            if ($nuevo < 0) {
                throw new StockInsuficiente("Stock insuficiente: hay " . $producto->stock . " y se piden " . abs($cantidad));
            }
            $this->pdo->prepare("UPDATE productos SET stock = ? WHERE id = ?")->execute([$nuevo, $id]);
            $this->pdo->prepare("INSERT INTO movimientos (producto_id, usuario_id, cantidad, motivo, fecha) VALUES (?, ?, ?, ?, ?)")
                ->execute([$id, $usuarioId, $cantidad, $motivo, date("Y-m-d H:i:s")]);
            $this->pdo->commit();
            return $producto->conStock($nuevo);
        } catch (Throwable $e) {
            $this->pdo->rollBack();
            throw $e;
        }
    }

    /** @return array<int, array{cantidad: int, motivo: string, fecha: string}> */
    public function movimientos(int $id): array
    {
        $st = $this->pdo->prepare("SELECT cantidad, motivo, fecha FROM movimientos WHERE producto_id = ? ORDER BY id DESC");
        $st->execute([$id]);
        return $st->fetchAll();
    }
}
'''

PRUEBAS = r'''<?php

declare(strict_types=1);

require __DIR__ . "/vendor/autoload.php";

use App\Basedatos;
use App\Excepcion\CodigoDuplicado;
use App\Excepcion\ProductoNoEncontrado;
use App\Excepcion\StockInsuficiente;
use App\Producto;
use App\ProductoRepositorio;

function probar(string $nombre, callable $prueba): void
{
    try {
        $prueba();
        echo "OK $nombre\n";
    } catch (Throwable $e) {
        echo "FALLÓ $nombre: ", $e->getMessage(), "\n";
    }
}

function esperar(mixed $esperado, mixed $actual): void
{
    if ($esperado !== $actual) {
        throw new Exception("esperaba " . var_export($esperado, true) . " y fue " . var_export($actual, true));
    }
}

function esperarExcepcion(string $clase, callable $codigo): void
{
    try {
        $codigo();
    } catch (Throwable $e) {
        esperar($clase, $e::class);
        return;
    }
    throw new Exception("no lanzó $clase");
}

function nuevoRepositorio(): array
{
    $pdo = Basedatos::conectar(":memory:");
    Basedatos::sembrar($pdo);
    return [new ProductoRepositorio($pdo), $pdo];
}

probar("la semilla trae 5 productos en 2 páginas", function () {
    [$repo] = nuevoRepositorio();
    $r = $repo->buscar();
    esperar(5, $r["total"]);
    esperar(2, $r["paginas"]);
    esperar(3, count($r["items"]));
});
probar("buscar por texto y por categoría", function () {
    [$repo] = nuevoRepositorio();
    esperar(["Ratón"], array_map(fn(Producto $p) => $p->nombre, $repo->buscar("ratón")["items"]));
    esperar(3, $repo->buscar("", "Periféricos")["total"]);
    esperar(0, $repo->buscar("zzz")["total"]);
});
probar("una página fuera de rango se corrige", function () {
    [$repo] = nuevoRepositorio();
    esperar(2, $repo->buscar("", "", 99)["pagina"]);
    esperar(1, $repo->buscar("", "", -4)["pagina"]);
});
probar("guardar un producto nuevo le asigna id", function () {
    [$repo] = nuevoRepositorio();
    $nuevo = $repo->guardar(new Producto(null, "P006", "Alfombrilla", "Accesorios", 7.9, 30));
    esperar(6, $nuevo->id);
    esperar("Alfombrilla", $repo->encontrar(6)->nombre);
});
probar("un código repetido lanza CodigoDuplicado", function () {
    [$repo] = nuevoRepositorio();
    esperarExcepcion(CodigoDuplicado::class, fn() => $repo->guardar(new Producto(null, "P001", "Otro", "X", 1, 1)));
});
probar("ajustarStock cambia el stock y deja un movimiento", function () {
    [$repo] = nuevoRepositorio();
    esperar(35, $repo->ajustarStock(1, -5, "Venta", null)->stock);
    esperar([["cantidad" => -5, "motivo" => "Venta"]], array_map(fn($m) => ["cantidad" => $m["cantidad"], "motivo" => $m["motivo"]], $repo->movimientos(1)));
});
probar("ajustarStock nunca deja el stock negativo y no registra nada", function () {
    [$repo] = nuevoRepositorio();
    esperarExcepcion(StockInsuficiente::class, fn() => $repo->ajustarStock(1, -999, "Error", null));
    esperar(40, $repo->encontrar(1)->stock);
    esperar([], $repo->movimientos(1));
});
probar("ajustarStock de un producto que no existe", function () {
    [$repo] = nuevoRepositorio();
    esperarExcepcion(ProductoNoEncontrado::class, fn() => $repo->ajustarStock(99, 1, "x", null));
});
probar("borrar elimina también sus movimientos", function () {
    [$repo, $pdo] = nuevoRepositorio();
    $repo->ajustarStock(2, 10, "Compra", null);
    esperar(true, $repo->borrar(2));
    esperar(false, $repo->borrar(2));
    esperar(0, (int) $pdo->query("SELECT COUNT(*) FROM movimientos")->fetchColumn());
});
'''

BASE = {
    "composer.json": COMPOSER,
    "src/Basedatos.php": BASEDATOS,
    "src/Producto.php": PRODUCTO,
    "src/ProductoRepositorio.php": REPOSITORIO,
    "src/Excepcion/ProductoNoEncontrado.php": EXC_NOENC,
    "src/Excepcion/StockInsuficiente.php": EXC_STOCK,
    "src/Excepcion/CodigoDuplicado.php": EXC_CODIGO,
    "datos/.gitkeep": "",
    "pruebas.php": PRUEBAS,
}

# ------------------------------------------------------------------ capa web (V65)
ROUTER = r'''<?php

declare(strict_types=1);

namespace App;

final class Router
{
    private array $rutas = [];

    public function agregar(string $metodo, string $patron, callable $manejador): void
    {
        $regex = preg_replace_callback(
            '#\{(\w+)(?::([^}]+))?\}#',
            fn(array $m) => "(?P<" . $m[1] . ">" . ($m[2] ?? "[^/]+") . ")",
            $patron
        );
        $this->rutas[] = [$metodo, "#^" . $regex . "$#", $manejador];
    }

    /** @return array{0: int, 1: string|array|null, 2: string[]} código, cuerpo y cabeceras */
    public function despachar(string $metodo, string $ruta): array
    {
        $ruta = "/" . trim($ruta, "/");
        $permitidos = [];
        foreach ($this->rutas as [$m, $regex, $manejador]) {
            if (preg_match($regex, $ruta, $coincidencias)) {
                if ($m === $metodo) {
                    return $manejador(array_filter($coincidencias, "is_string", ARRAY_FILTER_USE_KEY));
                }
                $permitidos[] = $m;
            }
        }
        if ($permitidos !== []) {
            return [405, ["error" => "Método no permitido"], ["Allow: " . implode(", ", array_unique($permitidos))]];
        }
        return [404, ["error" => "Ruta no encontrada"], []];
    }
}
'''

VISTA = r'''<?php

declare(strict_types=1);

namespace App;

final class Vista
{
    private static array $compartidas = [];

    public function __construct(private string $carpeta)
    {
    }

    public static function compartir(string $nombre, mixed $valor): void
    {
        self::$compartidas[$nombre] = $valor;
    }

    public function render(string $plantilla, array $datos = []): string
    {
        $e = fn(mixed $valor): string => htmlspecialchars((string) $valor);
        extract(self::$compartidas);
        extract($datos);
        ob_start();
        require $this->carpeta . "/" . $plantilla . ".phtml";
        return (string) ob_get_clean();
    }

    public function pagina(string $plantilla, array $datos = []): string
    {
        $contenido = $this->render($plantilla, $datos);
        $flash = $_SESSION["flash"] ?? null;
        unset($_SESSION["flash"]);
        return $this->render("layout", [
            "contenido" => $contenido,
            "flash" => $flash,
            "titulo" => $datos["titulo"] ?? "Inventario",
        ]);
    }
}
'''

VALIDADOR = r'''<?php

declare(strict_types=1);

namespace App;

final class Validador
{
    /** @return array{0: array<string, string>, 1: Producto} */
    public static function producto(array $d, ?int $id = null, bool $conStock = false): array
    {
        $errores = [];
        $codigo = strtoupper(trim((string) ($d["codigo"] ?? "")));
        if (!preg_match('/^[A-Z0-9-]{2,12}$/', $codigo)) {
            $errores["codigo"] = "Entre 2 y 12 letras, números o guiones";
        }
        $nombre = trim((string) ($d["nombre"] ?? ""));
        if ($nombre === "" || mb_strlen($nombre) > 80) {
            $errores["nombre"] = "Obligatorio, hasta 80 caracteres";
        }
        $categoria = trim((string) ($d["categoria"] ?? ""));
        if ($categoria === "" || mb_strlen($categoria) > 40) {
            $errores["categoria"] = "Obligatoria, hasta 40 caracteres";
        }
        $precio = filter_var(str_replace(",", ".", trim((string) ($d["precio"] ?? ""))), FILTER_VALIDATE_FLOAT);
        if ($precio === false || $precio < 0) {
            $errores["precio"] = "Debe ser un número mayor o igual a 0";
            $precio = 0.0;
        }
        $stock = 0;
        if ($conStock) {
            $stock = filter_var(trim((string) ($d["stock"] ?? "0")), FILTER_VALIDATE_INT);
            if ($stock === false || $stock < 0) {
                $errores["stock"] = "Debe ser un entero mayor o igual a 0";
                $stock = 0;
            }
        }
        return [$errores, new Producto($id, $codigo, $nombre, $categoria, (float) $precio, $stock)];
    }

    /** @return array{0: array<string, string>, 1: int, 2: string} */
    public static function ajuste(array $d): array
    {
        $errores = [];
        $cantidad = filter_var(trim((string) ($d["cantidad"] ?? "")), FILTER_VALIDATE_INT);
        if ($cantidad === false || $cantidad === 0) {
            $errores["cantidad"] = "La cantidad debe ser un entero distinto de 0 (negativo para salidas)";
            $cantidad = 0;
        }
        $motivo = trim((string) ($d["motivo"] ?? ""));
        if ($motivo === "" || mb_strlen($motivo) > 80) {
            $errores["motivo"] = "El motivo es obligatorio (hasta 80 caracteres)";
        }
        return [$errores, $cantidad, $motivo];
    }
}
'''

CONTROLADOR = r'''<?php

declare(strict_types=1);

namespace App\Controlador;

use App\Excepcion\CodigoDuplicado;
use App\Excepcion\ProductoNoEncontrado;
use App\Excepcion\StockInsuficiente;
use App\ProductoRepositorio;
use App\Validador;
use App\Vista;

final class ProductoControlador
{
    /** @param callable(): ?int $usuarioId quién hace los cambios, para el registro de movimientos */
    public function __construct(
        private ProductoRepositorio $repo,
        private Vista $vista,
        private $usuarioId,
    ) {
    }

    public function listar(array $p): array
    {
        $q = trim((string) ($_GET["q"] ?? ""));
        $categoria = trim((string) ($_GET["categoria"] ?? ""));
        return $this->html(200, "lista", [
            "titulo" => "Productos",
            "resultado" => $this->repo->buscar($q, $categoria, (int) ($_GET["pagina"] ?? 1)),
            "categorias" => $this->repo->categorias(),
            "q" => $q,
            "categoria" => $categoria,
        ]);
    }

    public function nuevo(array $p): array
    {
        return $this->html(200, "formulario", ["titulo" => "Nuevo producto", "producto" => null, "datos" => [], "errores" => []]);
    }

    public function crear(array $p): array
    {
        [$errores, $producto] = Validador::producto($_POST, null, true);
        if ($errores === []) {
            try {
                $this->repo->guardar($producto);
                return $this->redirigir("/productos", "Producto creado");
            } catch (CodigoDuplicado) {
                $errores["codigo"] = "Ya existe un producto con ese código";
            }
        }
        return $this->html(422, "formulario", ["titulo" => "Nuevo producto", "producto" => null, "datos" => $_POST, "errores" => $errores]);
    }

    public function editar(array $p): array
    {
        $producto = $this->repo->encontrar((int) $p["id"]);
        if ($producto === null) {
            return $this->noEncontrado();
        }
        return $this->html(200, "formulario", [
            "titulo" => "Editar producto",
            "producto" => $producto,
            "datos" => $producto->aArreglo(),
            "errores" => [],
            "movimientos" => $this->repo->movimientos($producto->id),
        ]);
    }

    public function actualizar(array $p): array
    {
        $id = (int) $p["id"];
        $actual = $this->repo->encontrar($id);
        if ($actual === null) {
            return $this->noEncontrado();
        }
        [$errores, $producto] = Validador::producto($_POST, $id);
        if ($errores === []) {
            try {
                $this->repo->guardar($producto);
                return $this->redirigir("/productos", "Producto actualizado");
            } catch (CodigoDuplicado) {
                $errores["codigo"] = "Ya existe un producto con ese código";
            }
        }
        return $this->html(422, "formulario", [
            "titulo" => "Editar producto",
            "producto" => $actual,
            "datos" => $_POST,
            "errores" => $errores,
            "movimientos" => $this->repo->movimientos($id),
        ]);
    }

    public function borrar(array $p): array
    {
        if (!$this->repo->borrar((int) $p["id"])) {
            return $this->noEncontrado();
        }
        return $this->redirigir("/productos", "Producto borrado");
    }

    public function ajustar(array $p): array
    {
        [$errores, $cantidad, $motivo] = Validador::ajuste($_POST);
        if ($errores !== []) {
            return $this->redirigir("/productos", implode(". ", $errores), "error");
        }
        try {
            $producto = $this->repo->ajustarStock((int) $p["id"], $cantidad, $motivo, ($this->usuarioId)());
            return $this->redirigir("/productos", "Stock de " . $producto->nombre . ": " . $producto->stock);
        } catch (StockInsuficiente | ProductoNoEncontrado $e) {
            return $this->redirigir("/productos", $e->getMessage(), "error");
        }
    }

    private function html(int $codigo, string $plantilla, array $datos): array
    {
        return [$codigo, $this->vista->pagina($plantilla, $datos), []];
    }

    private function redirigir(string $destino, string $mensaje, string $tipo = "ok"): array
    {
        $_SESSION["flash"] = [$tipo, $mensaje];
        return [303, "", ["Location: " . $destino]];
    }

    private function noEncontrado(): array
    {
        return [404, $this->vista->pagina("mensaje", ["titulo" => "No encontrado", "mensaje" => "El producto no existe"]), []];
    }
}
'''

LAYOUT = r'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <title><?= $e($titulo) ?> · Inventario</title>
</head>
<body>
  <h1>Inventario</h1>
<?php if ($usuario): ?>
  <div>Sesión: <?= $e($usuario["nombre"]) ?> (<?= $e($usuario["rol"]) ?>)
    <form method="post" action="/logout"><?= $campoCsrf ?><button>Salir</button></form>
  </div>
<?php endif; ?>
<?php if ($flash): ?>
  <p class="aviso <?= $e($flash[0]) ?>"><?= $e($flash[1]) ?></p>
<?php endif; ?>
<?= $contenido ?>
</body>
</html>
'''

LISTA = r'''<h2>Productos</h2>
<form method="get" action="/productos">
  <input name="q" value="<?= $e($q) ?>" placeholder="Buscar">
  <select name="categoria">
    <option value="">Todas</option>
<?php foreach ($categorias as $c): ?>
    <option value="<?= $e($c) ?>"<?= $c === $categoria ? " selected" : "" ?>><?= $e($c) ?></option>
<?php endforeach; ?>
  </select>
  <button>Buscar</button>
</form>
<?php if ($puede("crear")): ?>
<p><a href="/productos/nuevo">Nuevo producto</a></p>
<?php endif; ?>
<table>
  <tr><th>Código</th><th>Nombre</th><th>Categoría</th><th>Precio</th><th>Stock</th><th></th></tr>
<?php foreach ($resultado["items"] as $p): ?>
  <tr>
    <td><?= $e($p->codigo) ?></td>
    <td><?= $e($p->nombre) ?></td>
    <td><?= $e($p->categoria) ?></td>
    <td><?= number_format($p->precio, 2) ?></td>
    <td><?= $p->stock ?></td>
    <td>
<?php if ($puede("editar")): ?>
      <a href="/productos/<?= $p->id ?>/editar">Editar</a>
<?php endif; ?>
<?php if ($puede("ajustar")): ?>
      <form method="post" action="/productos/<?= $p->id ?>/stock">
        <?= $campoCsrf ?>
        <input name="cantidad" size="4"><input name="motivo" placeholder="Motivo"><button>Ajustar</button>
      </form>
<?php endif; ?>
<?php if ($puede("borrar")): ?>
      <form method="post" action="/productos/<?= $p->id ?>/borrar">
        <?= $campoCsrf ?>
        <button>Borrar</button>
      </form>
<?php endif; ?>
    </td>
  </tr>
<?php endforeach; ?>
</table>
<p>Página <?= $resultado["pagina"] ?> de <?= $resultado["paginas"] ?> (<?= $resultado["total"] ?> productos)</p>
<?php if ($resultado["pagina"] > 1): ?>
<a href="/productos?<?= $e(http_build_query(["q" => $q, "categoria" => $categoria, "pagina" => $resultado["pagina"] - 1])) ?>">Anterior</a>
<?php endif; ?>
<?php if ($resultado["pagina"] < $resultado["paginas"]): ?>
<a href="/productos?<?= $e(http_build_query(["q" => $q, "categoria" => $categoria, "pagina" => $resultado["pagina"] + 1])) ?>">Siguiente</a>
<?php endif; ?>
'''

FORMULARIO = r'''<h2><?= $e($titulo) ?></h2>
<form method="post" action="<?= $producto ? "/productos/" . $producto->id : "/productos" ?>">
  <?= $campoCsrf ?>
<?php foreach (["codigo" => "Código", "nombre" => "Nombre", "categoria" => "Categoría", "precio" => "Precio"] as $campo => $etiqueta): ?>
  <p>
    <label><?= $etiqueta ?> <input name="<?= $campo ?>" value="<?= $e($datos[$campo] ?? "") ?>"></label>
<?php if (isset($errores[$campo])): ?>
    <span class="error"><?= $e($errores[$campo]) ?></span>
<?php endif; ?>
  </p>
<?php endforeach; ?>
<?php if (!$producto): ?>
  <p>
    <label>Stock inicial <input name="stock" value="<?= $e($datos["stock"] ?? "0") ?>"></label>
<?php if (isset($errores["stock"])): ?>
    <span class="error"><?= $e($errores["stock"]) ?></span>
<?php endif; ?>
  </p>
<?php endif; ?>
  <button>Guardar</button>
</form>
<?php if (!empty($movimientos)): ?>
<h3>Movimientos</h3>
<ul>
<?php foreach ($movimientos as $m): ?>
  <li><?= $e($m["fecha"]) ?>: <?= $m["cantidad"] > 0 ? "+" : "" ?><?= $m["cantidad"] ?> (<?= $e($m["motivo"]) ?>)</li>
<?php endforeach; ?>
</ul>
<?php endif; ?>
<p><a href="/productos">Volver</a></p>
'''

MENSAJE = r'''<h2><?= $e($titulo) ?></h2>
<p><?= $e($mensaje) ?></p>
<p><a href="/productos">Volver</a></p>
'''

RUTAS_WEB = r'''$router = new Router();
$router->agregar("GET", "/", fn(): array => [303, "", ["Location: /productos"]]);
$router->agregar("GET", "/productos", $proteger("ver", [$productos, "listar"]));
$router->agregar("GET", "/productos/nuevo", $proteger("crear", [$productos, "nuevo"]));
$router->agregar("POST", "/productos", $proteger("crear", [$productos, "crear"]));
$router->agregar("GET", "/productos/{id:\d+}/editar", $proteger("editar", [$productos, "editar"]));
$router->agregar("POST", "/productos/{id:\d+}", $proteger("editar", [$productos, "actualizar"]));
$router->agregar("POST", "/productos/{id:\d+}/stock", $proteger("ajustar", [$productos, "ajustar"]));
$router->agregar("POST", "/productos/{id:\d+}/borrar", $proteger("borrar", [$productos, "borrar"]));'''

SALIDA = r'''http_response_code($codigo);
foreach ($cabeceras as $cabecera) {
    header($cabecera);
}
if (is_array($cuerpo)) {
    if (str_starts_with($ruta, "/api/")) {
        header("Content-Type: application/json; charset=utf-8");
        echo json_encode($cuerpo, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    } else {
        echo $vista->pagina("mensaje", ["titulo" => "Error " . $codigo, "mensaje" => $cuerpo["error"] ?? "Error"]);
    }
} elseif ($cuerpo !== null) {
    echo $cuerpo;
}'''

INDEX65 = r'''<?php

declare(strict_types=1);

require __DIR__ . "/../vendor/autoload.php";

use App\Basedatos;
use App\Controlador\ProductoControlador;
use App\ProductoRepositorio;
use App\Router;
use App\Vista;

session_start();

$pdo = Basedatos::conectar(__DIR__ . "/../datos/inventario.db");
Basedatos::sembrar($pdo);
$vista = new Vista(__DIR__ . "/../plantillas");
$productos = new ProductoControlador(new ProductoRepositorio($pdo), $vista, fn(): ?int => null);

// Hasta la lección 66 no hay usuarios: todo está permitido.
Vista::compartir("usuario", null);
Vista::compartir("puede", fn(string $accion): bool => true);
Vista::compartir("campoCsrf", "");
$proteger = fn(string $accion, callable $manejador): callable => $manejador;

@@RUTAS@@

$ruta = parse_url($_SERVER["REQUEST_URI"], PHP_URL_PATH);
[$codigo, $cuerpo, $cabeceras] = $router->despachar($_SERVER["REQUEST_METHOD"], $ruta);

@@SALIDA@@
'''.replace("@@RUTAS@@", RUTAS_WEB).replace("@@SALIDA@@", SALIDA)

WEB = {
    "src/Router.php": ROUTER,
    "src/Vista.php": VISTA,
    "src/Validador.php": VALIDADOR,
    "src/Controlador/ProductoControlador.php": CONTROLADOR,
    "plantillas/layout.phtml": LAYOUT,
    "plantillas/lista.phtml": LISTA,
    "plantillas/formulario.phtml": FORMULARIO,
    "plantillas/mensaje.phtml": MENSAJE,
    "public/index.php": INDEX65,
}

# ------------------------------------------------------------------ seguridad (V66)
AUTH = r'''<?php

declare(strict_types=1);

namespace App;

use PDO;

final class Auth
{
    private const PERMISOS = [
        "admin" => ["ver", "crear", "editar", "ajustar", "borrar", "api"],
        "operador" => ["ver", "crear", "editar", "ajustar", "api"],
        "lector" => ["ver", "api"],
    ];

    public function __construct(private PDO $pdo)
    {
    }

    public static function puede(?string $rol, string $accion): bool
    {
        return $rol !== null && in_array($accion, self::PERMISOS[$rol] ?? [], true);
    }

    /** @return array{id: int, nombre: string, correo: string, rol: string}|null */
    public function intentar(string $correo, string $clave): ?array
    {
        $st = $this->pdo->prepare("SELECT id, nombre, correo, rol, clave_hash FROM usuarios WHERE correo = ?");
        $st->execute([$correo]);
        $usuario = $st->fetch();
        $hash = $usuario["clave_hash"] ?? password_hash("relleno", PASSWORD_DEFAULT);
        $correcta = password_verify($clave, $hash) && $usuario !== false;
        if (!$correcta) {
            return null;
        }
        return ["id" => (int) $usuario["id"], "nombre" => $usuario["nombre"], "correo" => $usuario["correo"], "rol" => $usuario["rol"]];
    }

    public function iniciar(array $usuario): void
    {
        session_regenerate_id(true);
        $_SESSION["usuario"] = $usuario;
    }

    public function usuario(): ?array
    {
        return $_SESSION["usuario"] ?? null;
    }

    public function rol(): ?string
    {
        return $this->usuario()["rol"] ?? null;
    }

    public function cerrar(): void
    {
        $_SESSION = [];
        session_regenerate_id(true);
    }
}
'''

CSRF = r'''<?php

declare(strict_types=1);

namespace App;

final class Csrf
{
    public function token(): string
    {
        if (empty($_SESSION["csrf"])) {
            $_SESSION["csrf"] = bin2hex(random_bytes(32));
        }
        return $_SESSION["csrf"];
    }

    public function campo(): string
    {
        return '<input type="hidden" name="csrf" value="' . htmlspecialchars($this->token()) . '">';
    }

    public function verificar(mixed $recibido): bool
    {
        $esperado = $_SESSION["csrf"] ?? "";
        return is_string($recibido) && $esperado !== "" && hash_equals($esperado, $recibido);
    }
}
'''

AUTHCONTROL = r'''<?php

declare(strict_types=1);

namespace App\Controlador;

use App\Auth;
use App\Vista;

final class AuthControlador
{
    public function __construct(private Auth $auth, private Vista $vista)
    {
    }

    public function formulario(array $p): array
    {
        return [200, $this->vista->pagina("login", ["titulo" => "Entrar"]), []];
    }

    public function entrar(array $p): array
    {
        $correo = trim((string) ($_POST["correo"] ?? ""));
        $usuario = $this->auth->intentar($correo, (string) ($_POST["clave"] ?? ""));
        if ($usuario === null) {
            return [401, $this->vista->pagina("login", ["titulo" => "Entrar", "correo" => $correo, "error" => "Credenciales inválidas"]), []];
        }
        $this->auth->iniciar($usuario);
        return [303, "", ["Location: /productos"]];
    }

    public function salir(array $p): array
    {
        $this->auth->cerrar();
        $_SESSION["flash"] = ["ok", "Sesión cerrada"];
        return [303, "", ["Location: /login"]];
    }
}
'''

LOGIN = r'''<h2>Iniciar sesión</h2>
<form method="post" action="/login">
  <?= $campoCsrf ?>
  <p><label>Correo <input name="correo" type="email" value="<?= $e($correo ?? "") ?>"></label></p>
  <p><label>Contraseña <input name="clave" type="password"></label></p>
  <button>Entrar</button>
</form>
<?php if (!empty($error)): ?>
<p class="error"><?= $e($error) ?></p>
<?php endif; ?>
'''

RUTAS_SESION = r'''$router->agregar("GET", "/login", [$sesion, "formulario"]);
$router->agregar("POST", "/login", [$sesion, "entrar"]);
$router->agregar("POST", "/logout", [$sesion, "salir"]);'''

CABECERA_SEG = r'''ini_set("session.use_strict_mode", "1");
session_set_cookie_params(["httponly" => true, "samesite" => "Lax"]);
session_start();
header("X-Frame-Options: DENY");
header("X-Content-Type-Options: nosniff");
header("Content-Security-Policy: default-src 'self'");'''

PROTEGER66 = r'''$proteger = function (string $accion, callable $manejador) use ($auth, $vista): callable {
    return function (array $p) use ($accion, $manejador, $auth, $vista): array {
        if (!Auth::puede($auth->rol(), $accion)) {
            return [403, $vista->pagina("mensaje", ["titulo" => "Sin permiso", "mensaje" => "Tu rol no puede hacer esto"]), []];
        }
        return $manejador($p);
    };
};'''

GUARDIA66 = r'''$ruta = parse_url($_SERVER["REQUEST_URI"], PHP_URL_PATH);
$metodo = $_SERVER["REQUEST_METHOD"];

if ($metodo === "POST" && !$csrf->verificar($_POST["csrf"] ?? null)) {
    [$codigo, $cuerpo, $cabeceras] = [403, $vista->pagina("mensaje", ["titulo" => "Petición no válida", "mensaje" => "Falta o no coincide el token de seguridad"]), []];
} elseif ($auth->usuario() === null && $ruta !== "/login") {
    [$codigo, $cuerpo, $cabeceras] = [303, "", ["Location: /login"]];
} else {
    [$codigo, $cuerpo, $cabeceras] = $router->despachar($metodo, $ruta);
}'''

INDEX66 = r'''<?php

declare(strict_types=1);

require __DIR__ . "/../vendor/autoload.php";

use App\Auth;
use App\Basedatos;
use App\Controlador\AuthControlador;
use App\Controlador\ProductoControlador;
use App\Csrf;
use App\ProductoRepositorio;
use App\Router;
use App\Vista;

@@CABECERA@@

$pdo = Basedatos::conectar(__DIR__ . "/../datos/inventario.db");
Basedatos::sembrar($pdo);
$vista = new Vista(__DIR__ . "/../plantillas");
$auth = new Auth($pdo);
$csrf = new Csrf();

Vista::compartir("usuario", $auth->usuario());
Vista::compartir("puede", fn(string $accion): bool => Auth::puede($auth->rol(), $accion));
Vista::compartir("campoCsrf", $csrf->campo());

$productos = new ProductoControlador(new ProductoRepositorio($pdo), $vista, fn(): ?int => $auth->usuario()["id"] ?? null);
$sesion = new AuthControlador($auth, $vista);

@@PROTEGER@@

@@RUTAS@@
@@SESION@@

@@GUARDIA@@

@@SALIDA@@
'''.replace("@@CABECERA@@", CABECERA_SEG).replace("@@PROTEGER@@", PROTEGER66).replace("@@RUTAS@@", RUTAS_WEB).replace("@@SESION@@", RUTAS_SESION).replace("@@GUARDIA@@", GUARDIA66).replace("@@SALIDA@@", SALIDA)

SEGURIDAD = {
    "src/Auth.php": AUTH,
    "src/Csrf.php": CSRF,
    "src/Controlador/AuthControlador.php": AUTHCONTROL,
    "plantillas/login.phtml": LOGIN,
    "public/index.php": INDEX66,
}

# ------------------------------------------------------------------ API (V67)
TOKENAPI = r'''<?php

declare(strict_types=1);

namespace App;

use PDO;

final class TokenApi
{
    public function __construct(private PDO $pdo)
    {
    }

    /** Crea un token nuevo (reemplaza al anterior). Solo se guarda su huella: el token en claro se entrega una vez. */
    public function emitir(int $usuarioId): string
    {
        $token = bin2hex(random_bytes(32));
        $this->pdo->prepare("UPDATE usuarios SET token_hash = ? WHERE id = ?")->execute([hash("sha256", $token), $usuarioId]);
        return $token;
    }

    /** @return array{id: int, nombre: string, correo: string, rol: string}|null */
    public function usuarioDe(string $token): ?array
    {
        if ($token === "") {
            return null;
        }
        $st = $this->pdo->prepare("SELECT id, nombre, correo, rol FROM usuarios WHERE token_hash = ?");
        $st->execute([hash("sha256", $token)]);
        $u = $st->fetch();
        return $u === false ? null : ["id" => (int) $u["id"], "nombre" => $u["nombre"], "correo" => $u["correo"], "rol" => $u["rol"]];
    }
}
'''

APICONTROL = r'''<?php

declare(strict_types=1);

namespace App\Controlador;

use App\Auth;
use App\Excepcion\ProductoNoEncontrado;
use App\Excepcion\CodigoDuplicado;
use App\Excepcion\StockInsuficiente;
use App\Producto;
use App\ProductoRepositorio;
use App\TokenApi;
use App\Validador;
use JsonException;

final class ApiControlador
{
    public function __construct(private ProductoRepositorio $repo, private Auth $auth, private TokenApi $tokens)
    {
    }

    public function token(array $p): array
    {
        $d = $this->cuerpo();
        if ($d === null) {
            return [400, ["error" => "JSON inválido"], []];
        }
        $usuario = $this->auth->intentar((string) ($d["correo"] ?? ""), (string) ($d["clave"] ?? ""));
        if ($usuario === null) {
            return [401, ["error" => "Credenciales inválidas"], []];
        }
        return [200, ["token" => $this->tokens->emitir($usuario["id"]), "rol" => $usuario["rol"]], []];
    }

    public function listar(array $p): array
    {
        $r = $this->repo->buscar(trim((string) ($_GET["q"] ?? "")), trim((string) ($_GET["categoria"] ?? "")), (int) ($_GET["pagina"] ?? 1));
        return [200, [
            "datos" => array_map(fn(Producto $x) => $x->aArreglo(), $r["items"]),
            "total" => $r["total"],
            "pagina" => $r["pagina"],
            "paginas" => $r["paginas"],
        ], []];
    }

    public function ver(array $p): array
    {
        $producto = $this->repo->encontrar((int) $p["id"]);
        return $producto === null ? [404, ["error" => "No existe"], []] : [200, $producto->aArreglo(), []];
    }

    public function crear(array $p): array
    {
        $d = $this->cuerpo();
        if ($d === null) {
            return [400, ["error" => "JSON inválido"], []];
        }
        [$errores, $producto] = Validador::producto($d, null, true);
        if ($errores !== []) {
            return [422, ["error" => "Datos inválidos", "campos" => $errores], []];
        }
        try {
            $nuevo = $this->repo->guardar($producto);
        } catch (CodigoDuplicado $e) {
            return [409, ["error" => $e->getMessage()], []];
        }
        return [201, $nuevo->aArreglo(), ["Location: /api/v1/productos/" . $nuevo->id]];
    }

    public function ajustar(array $p): array
    {
        $d = $this->cuerpo();
        if ($d === null) {
            return [400, ["error" => "JSON inválido"], []];
        }
        [$errores, $cantidad, $motivo] = Validador::ajuste($d);
        if ($errores !== []) {
            return [422, ["error" => "Datos inválidos", "campos" => $errores], []];
        }
        try {
            $producto = $this->repo->ajustarStock((int) $p["id"], $cantidad, $motivo, $p["_usuario"]["id"] ?? null);
        } catch (ProductoNoEncontrado $e) {
            return [404, ["error" => $e->getMessage()], []];
        } catch (StockInsuficiente $e) {
            return [409, ["error" => $e->getMessage()], []];
        }
        return [200, $producto->aArreglo(), []];
    }

    private function cuerpo(): ?array
    {
        try {
            $d = json_decode(file_get_contents("php://input"), true, 512, JSON_THROW_ON_ERROR);
        } catch (JsonException) {
            return null;
        }
        return is_array($d) ? $d : null;
    }
}
'''

RUTAS_API = r'''$api = new ApiControlador($repositorio, $auth, $tokens);
$apiProtegida = function (string $accion, callable $manejador) use ($tokens): callable {
    return function (array $p) use ($accion, $manejador, $tokens): array {
        $cabecera = $_SERVER["HTTP_AUTHORIZATION"] ?? "";
        $token = str_starts_with($cabecera, "Bearer ") ? substr($cabecera, 7) : "";
        $usuario = $tokens->usuarioDe($token);
        if ($usuario === null) {
            return [401, ["error" => "Token ausente o inválido"], ["WWW-Authenticate: Bearer"]];
        }
        if (!Auth::puede($usuario["rol"], $accion)) {
            return [403, ["error" => "Tu rol no puede hacer esto"], []];
        }
        return $manejador($p + ["_usuario" => $usuario]);
    };
};
$router->agregar("POST", "/api/v1/token", [$api, "token"]);
$router->agregar("GET", "/api/v1/productos", $apiProtegida("ver", [$api, "listar"]));
$router->agregar("POST", "/api/v1/productos", $apiProtegida("crear", [$api, "crear"]));
$router->agregar("GET", "/api/v1/productos/{id:\d+}", $apiProtegida("ver", [$api, "ver"]));
$router->agregar("POST", "/api/v1/productos/{id:\d+}/stock", $apiProtegida("ajustar", [$api, "ajustar"]));'''

GUARDIA67 = r'''$ruta = parse_url($_SERVER["REQUEST_URI"], PHP_URL_PATH);
$metodo = $_SERVER["REQUEST_METHOD"];
$esApi = str_starts_with($ruta, "/api/");

if ($metodo === "POST" && !$esApi && !$csrf->verificar($_POST["csrf"] ?? null)) {
    [$codigo, $cuerpo, $cabeceras] = [403, $vista->pagina("mensaje", ["titulo" => "Petición no válida", "mensaje" => "Falta o no coincide el token de seguridad"]), []];
} elseif (!$esApi && $auth->usuario() === null && $ruta !== "/login") {
    [$codigo, $cuerpo, $cabeceras] = [303, "", ["Location: /login"]];
} else {
    [$codigo, $cuerpo, $cabeceras] = $router->despachar($metodo, $ruta);
}'''

INDEX67 = (INDEX66
           .replace("use App\\Controlador\\AuthControlador;", "use App\\Controlador\\ApiControlador;\nuse App\\Controlador\\AuthControlador;")
           .replace("use App\\Router;", "use App\\Router;\nuse App\\TokenApi;")
           .replace('$productos = new ProductoControlador(new ProductoRepositorio($pdo), $vista,', '$repositorio = new ProductoRepositorio($pdo);\n$tokens = new TokenApi($pdo);\n$productos = new ProductoControlador($repositorio, $vista,')
           .replace(RUTAS_SESION, RUTAS_SESION + "\n\n" + RUTAS_API)
           .replace(GUARDIA66, GUARDIA67))

API = {
    "src/TokenApi.php": TOKENAPI,
    "src/Controlador/ApiControlador.php": APICONTROL,
    "public/index.php": INDEX67,
}

V64 = dict(BASE)
V65 = {**V64, **WEB}
V66 = {**V65, **SEGURIDAD}
V67 = {**V66, **API}
