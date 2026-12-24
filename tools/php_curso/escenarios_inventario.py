"""Verifica el proyecto Inventario con peticiones HTTP reales a `php -S public/index.php`."""
import json, os, re, subprocess, tempfile
from comun import *
import proyecto_inventario as P

_VENDOR = {}


def con_vendor(archivos):
    """Devuelve `archivos` + la carpeta vendor/ que genera `composer dump-autoload` (así web() puede usarla)."""
    clave = hash(tuple(sorted(archivos)))
    if clave in _VENDOR:
        return {**archivos, **_VENDOR[clave]}
    with tempfile.TemporaryDirectory() as tmp:
        for nombre, contenido in archivos.items():
            ruta = os.path.join(tmp, nombre)
            os.makedirs(os.path.dirname(ruta), exist_ok=True)
            with open(ruta, "w", encoding="utf-8") as f:
                f.write(contenido)
        env = dict(os.environ, COMPOSER_ALLOW_SUPERUSER="1", COMPOSER_NO_INTERACTION="1", COMPOSER_HOME="/tmp/composer-home")
        subprocess.run(["composer", "dump-autoload"], cwd=tmp, env=env, capture_output=True, check=True)
        vendor = {}
        for raiz, _, nombres in os.walk(os.path.join(tmp, "vendor")):
            for n in nombres:
                ruta = os.path.join(raiz, n)
                with open(ruta, encoding="utf-8") as f:
                    vendor[os.path.relpath(ruta, tmp)] = f.read()
    _VENDOR[clave] = vendor
    return {**archivos, **vendor}


def correr(archivos, peticiones, esperado):
    ej_web(con_vendor(archivos), peticiones, esperado, router="public/index.php", docroot="public")


def csrf_de(prev):
    m = re.search(r'name="csrf" value="([0-9a-f]+)"', prev[-1].cuerpo)
    assert m, prev[-1].cuerpo[:300]
    return m.group(1)


def con_csrf(**datos):
    return lambda prev: {"csrf": csrf_de(prev), **datos}


def redirige_a(destino, codigo=303):
    return lambda r: r.estado == codigo and r.cabeceras.get("location") == [destino]


def contiene(*textos, estado=200, sin=()):
    return lambda r: r.estado == estado and all(t in r.cuerpo for t in textos) and not any(t in r.cuerpo for t in sin)


def escenario65():
    correr(P.V65, [
        ("GET", "/"),                                                                    # 0
        ("GET", "/productos"),                                                           # 1
        ("GET", "/productos?pagina=2"),                                                  # 2
        ("GET", "/productos?q=rat%C3%B3n"),                                              # 3
        ("GET", "/productos?categoria=Pantallas"),                                       # 4
        ("GET", "/productos/nuevo"),                                                     # 5
        ("POST", "/productos", {"codigo": "p006", "nombre": "Alfombrilla <b>", "categoria": "Accesorios", "precio": "7,9", "stock": "30"}),  # 6
        ("GET", "/productos?pagina=2"),                                                  # 7
        ("GET", "/productos?pagina=2"),                                                  # 8
        ("POST", "/productos", {"codigo": "x", "nombre": "", "categoria": "Y", "precio": "abc", "stock": "-1"}),  # 9
        ("POST", "/productos", {"codigo": "P001", "nombre": "Repetido", "categoria": "Z", "precio": "1", "stock": "1"}),  # 10
        ("POST", "/productos/1/stock", {"cantidad": "-5", "motivo": "Venta"}),           # 11
        ("GET", "/productos/1/editar"),                                                  # 12
        ("POST", "/productos/1/stock", {"cantidad": "-999", "motivo": "Error"}),         # 13
        ("GET", "/productos"),                                                           # 14
        ("POST", "/productos/1", {"codigo": "P001", "nombre": "Teclado mecánico", "categoria": "Periféricos", "precio": "30"}),  # 15
        ("POST", "/productos/1/borrar", {}),                                             # 16
        ("GET", "/productos/1/editar"),                                                  # 17
        ("GET", "/nada"),                                                                # 18
        ("PUT", "/productos"),                                                           # 19
    ], [
        redirige_a("/productos"),
        contiene("Teclado", "Ratón", "Monitor", "Página 1 de 2 (5 productos)", "Siguiente", sin=("Webcam", "Anterior")),
        contiene("Cable HDMI", "Webcam", "Página 2 de 2", "Anterior", sin=("Teclado", "Siguiente")),
        contiene("Ratón", "P002", "(1 productos)", sin=("Teclado", "Monitor")),
        contiene("Monitor", "selected", sin=("Teclado", "Ratón")),
        contiene("<h2>Nuevo producto</h2>", 'name="codigo"', "Stock inicial"),
        redirige_a("/productos"),
        contiene("Producto creado", "P006", "Alfombrilla &lt;b&gt;", "7.90", sin=("<b>",)),
        contiene("Cable HDMI", sin=("Producto creado",)),
        contiene("Entre 2 y 12 letras", "Obligatorio, hasta 80", "Debe ser un número", "Debe ser un entero", estado=422),
        contiene("Ya existe un producto con ese código", 'value="P001"', 'value="Repetido"', estado=422),
        redirige_a("/productos"),
        contiene("-5 (Venta)", "Teclado", 'value="P001"', 'name="stock"' if False else "Movimientos", sin=('name="stock"',)),
        redirige_a("/productos"),
        contiene("Stock insuficiente: hay 35 y se piden 999", "35"),
        redirige_a("/productos"),
        redirige_a("/productos"),
        contiene("El producto no existe", estado=404),
        lambda r: r.estado == 404 and "Ruta no encontrada" in r.cuerpo,
        lambda r: r.estado == 405 and "Allow" not in r.cuerpo and r.cabeceras["allow"][0].replace(" ", "").split(",") == ["GET", "POST"],
    ])


def escenario66():
    ana = {"correo": "ana@tienda.com", "clave": "Admin#2026x"}
    luis = {"correo": "luis@tienda.com", "clave": "Operador#2026x"}
    eva = {"correo": "eva@tienda.com", "clave": "Lector#2026x"}
    crear = {"codigo": "P010", "nombre": "Auriculares", "categoria": "Periféricos", "precio": "20", "stock": "5"}
    correr(P.V66, [
        ("GET", "/productos"),                                                           # 0 sin sesión
        ("GET", "/login"),                                                               # 1
        ("POST", "/login", eva),                                                         # 2 sin token csrf
        ("GET", "/login"),                                                               # 2b
        ("POST", "/login", con_csrf(correo="eva@tienda.com", clave="mala")),             # 3
        ("GET", "/login"),                                                               # 4
        ("POST", "/login", con_csrf(**eva)),                                             # 5 lector entra
        ("GET", "/productos"),                                                           # 6
        ("GET", "/productos/nuevo"),                                                     # 7 lector: 403
        ("POST", "/productos", con_csrf(**crear)),                                       # 8 lector: 403 (rol)
        ("POST", "/productos", lambda prev: crear),                                      # 9 sin token: 403 CSRF
        ("POST", "/logout", con_csrf()),                                                 # 10
        ("GET", "/login"),                                                               # 11
        ("POST", "/login", con_csrf(**luis)),                                            # 12 operador
        ("GET", "/productos"),                                                           # 13
        ("POST", "/productos", con_csrf(**crear)),                                       # 14 crea
        ("GET", "/productos?q=Auricul"),                                                 # 15
        ("POST", "/productos/1/borrar", con_csrf()),                                     # 16 operador no borra: 403
        ("POST", "/logout", con_csrf()),                                                 # 17
        ("GET", "/login"),                                                               # 18
        ("POST", "/login", con_csrf(**ana)),                                             # 19 admin
        ("GET", "/productos?q=Auricul"),                                                 # 20
        ("POST", "/productos/6/borrar", con_csrf()),                                     # 21 admin borra
        ("GET", "/productos/6/editar"),                                                  # 22
        ("GET", "/productos/1/editar"),                                                  # 23 cabeceras de seguridad
    ], [
        redirige_a("/login"),
        contiene("Iniciar sesión", 'name="csrf"'),
        contiene("Falta o no coincide el token", estado=403),
        contiene('name="csrf"'),
        contiene("Credenciales inválidas", 'value="eva@tienda.com"', estado=401),
        contiene('name="csrf"'),
        redirige_a("/productos"),
        contiene("Sesión: Eva (lector)", "Teclado", sin=("Nuevo producto", ">Editar<", ">Ajustar<", ">Borrar<")),
        contiene("Tu rol no puede hacer esto", estado=403),
        contiene("Tu rol no puede hacer esto", estado=403),
        contiene("Falta o no coincide el token", estado=403),
        redirige_a("/login"),
        contiene("Sesión cerrada", "Iniciar sesión"),
        redirige_a("/productos"),
        contiene("Sesión: Luis (operador)", "Nuevo producto", ">Editar<", ">Ajustar<", sin=(">Borrar<",)),
        redirige_a("/productos"),
        contiene("Auriculares", "P010"),
        contiene("Tu rol no puede hacer esto", estado=403),
        redirige_a("/login"),
        contiene('name="csrf"'),
        redirige_a("/productos"),
        contiene("Sesión: Ana (admin)", "Auriculares", ">Borrar<"),
        redirige_a("/productos"),
        contiene("El producto no existe", estado=404),
        lambda r: (r.estado == 200 and r.cabeceras["x-frame-options"] == ["DENY"] and r.cabeceras["x-content-type-options"] == ["nosniff"]
                   and "default-src 'self'" in r.cabeceras["content-security-policy"][0]),
    ])


def escenario67():
    sesion = lambda r: json.loads(r.cuerpo)
    ana = '{"correo":"ana@tienda.com","clave":"Admin#2026x"}'
    luis = '{"correo":"luis@tienda.com","clave":"Operador#2026x"}'
    eva = '{"correo":"eva@tienda.com","clave":"Lector#2026x"}'
    J = {"Content-Type": "application/json"}

    def token(i):
        return lambda prev: {**J, "Authorization": "Bearer " + json.loads(prev[i].cuerpo)["token"]}

    def es_json(esperado, estado=200):
        return lambda r: r.estado == estado and json.loads(r.cuerpo) == esperado

    nuevo = '{"codigo":"p007","nombre":"Micrófono","categoria":"Periféricos","precio":55.5,"stock":8}'
    correr(P.V67, [
        ("POST", "/api/v1/token", '{"correo":"ana@tienda.com","clave":"mala"}', J),       # 0
        ("POST", "/api/v1/token", eva, J),                                                 # 1 lector
        ("POST", "/api/v1/token", luis, J),                                                # 2 operador
        ("POST", "/api/v1/token", "{mal", J),                                              # 3
        ("GET", "/api/v1/productos"),                                                      # 4 sin token
        ("GET", "/api/v1/productos", None, {"Authorization": "Bearer inventado"}),         # 5 token falso
        ("GET", "/api/v1/productos", None, token(1)),                                      # 6
        ("GET", "/api/v1/productos?q=rat%C3%B3n", None, token(1)),                         # 7
        ("GET", "/api/v1/productos/1", None, token(1)),                                    # 8
        ("GET", "/api/v1/productos/999", None, token(1)),                                  # 9
        ("POST", "/api/v1/productos", nuevo, token(1)),                                    # 10 lector: 403
        ("POST", "/api/v1/productos", nuevo, token(2)),                                    # 11 operador crea
        ("POST", "/api/v1/productos", nuevo, token(2)),                                    # 12 duplicado
        ("POST", "/api/v1/productos", '{"codigo":"x","precio":-1}', token(2)),             # 13 inválido
        ("POST", "/api/v1/productos/1/stock", '{"cantidad":-5,"motivo":"Venta"}', token(2)),   # 14
        ("POST", "/api/v1/productos/1/stock", '{"cantidad":-999,"motivo":"Error"}', token(2)), # 15
        ("POST", "/api/v1/productos/1/stock", '{"cantidad":0}', token(2)),                 # 16
        ("POST", "/api/v1/productos/1/stock", '{"cantidad":1,"motivo":"x"}', token(1)),    # 17 lector 403
        ("GET", "/api/v1/productos/1", None, token(2)),                                    # 18
        ("PATCH", "/api/v1/productos/1", "{}", token(2)),                                  # 19
        ("POST", "/api/v1/token", ana, J),                                                 # 20
        ("GET", "/api/v1/productos?pagina=2", None, token(20)),                            # 21
        ("GET", "/productos"),                                                             # 22 la web sigue pidiendo sesión
    ], [
        es_json({"error": "Credenciales inválidas"}, 401),
        lambda r: r.estado == 200 and sesion(r)["rol"] == "lector" and len(sesion(r)["token"]) == 64,
        lambda r: r.estado == 200 and sesion(r)["rol"] == "operador",
        es_json({"error": "JSON inválido"}, 400),
        lambda r: r.estado == 401 and r.cabeceras["www-authenticate"] == ["Bearer"],
        es_json({"error": "Token ausente o inválido"}, 401),
        lambda r: r.estado == 200 and sesion(r)["total"] == 5 and len(sesion(r)["datos"]) == 3 and sesion(r)["paginas"] == 2,
        lambda r: r.estado == 200 and [x["nombre"] for x in sesion(r)["datos"]] == ["Ratón"],
        es_json({"id": 1, "codigo": "P001", "nombre": "Teclado", "categoria": "Periféricos", "precio": 25.5, "stock": 40}),
        es_json({"error": "No existe"}, 404),
        es_json({"error": "Tu rol no puede hacer esto"}, 403),
        lambda r: r.estado == 201 and r.cabeceras["location"] == ["/api/v1/productos/6"] and sesion(r)["codigo"] == "P007" and sesion(r)["stock"] == 8,
        lambda r: r.estado == 409 and "P007" in sesion(r)["error"],
        lambda r: r.estado == 422 and set(sesion(r)["campos"]) == {"codigo", "nombre", "categoria", "precio"},
        lambda r: r.estado == 200 and sesion(r)["stock"] == 35,
        es_json({"error": "Stock insuficiente: hay 35 y se piden 999"}, 409),
        lambda r: r.estado == 422 and set(sesion(r)["campos"]) == {"cantidad", "motivo"},
        es_json({"error": "Tu rol no puede hacer esto"}, 403),
        lambda r: r.estado == 200 and sesion(r)["stock"] == 35,
        lambda r: r.estado == 405 and r.cabeceras["allow"] == ["GET"],
        lambda r: r.estado == 200 and sesion(r)["rol"] == "admin",
        lambda r: r.estado == 200 and sesion(r)["pagina"] == 2 and [x["codigo"] for x in sesion(r)["datos"]] == ["P004", "P005", "P007"],
        redirige_a("/login"),
    ])


if __name__ == "__main__":
    import sys
    for n in sys.argv[1:] or ["65", "66", "67"]:
        globals()["escenario" + n]()
        print("escenario", n, "OK")
