from comun import *

EMP = 'class Empleado:\n    def __init__(self, nombre, base):\n        self.nombre = nombre\n        self.base = base\n\n    def sueldo(self):\n        return self.base\n\n'

leccion(27, "Herencia", r'''
Un hijo hereda rasgos de sus padres y además tiene los suyos. En programación, una clase hija recibe los atributos y métodos de la clase padre, y puede agregar o cambiar lo que necesite.

```
class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    def comer(self):
        return f"{self.nombre} come"

class Perro(Animal):
    def ladrar(self):
        return "guau"

p = Perro("Toby")
print(p.comer())
print(p.ladrar())
```

`class Perro(Animal)` significa "Perro es un Animal".

Para agregar datos sin repetir código, la hija llama al padre con `super()`:

```
class Gato(Animal):
    def __init__(self, nombre, color):
        super().__init__(nombre)
        self.color = color
```

Traza de `Gato("Misi", "gris")`:
Se crea el objeto y entra a `Gato.__init__`
`super().__init__` ejecuta el de `Animal`, que guarda `nombre`
Se vuelve a `Gato` y se guarda `color`

`isinstance(p, Animal)` es `True`.

Errores comunes:
Olvidar `super().__init__()` da `AttributeError`: el atributo del padre nunca se creó.
Heredar solo para reutilizar una función cuando no hay relación "es un".

Idea clave: la hija es un caso especial del padre; hereda todo y añade lo suyo.
''', [
 P("¿Qué se imprime?", 'class A:\n    def saluda(self):\n        return "A"\n    def nombre(self):\n        return "padre"\n\nclass B(A):\n    def saluda(self):\n        return "B"\n\nb = B()\nprint(b.saluda(), b.nombre())', "B padre", "A padre", "Error"),
 F("Haz que Alumno herede de Persona.", 'class Persona:\n    def __init__(self, n):\n        self.n = n\n\nclass Alumno([[Persona]]):\n    def __init__(self, n, curso):\n        [[super()]].[[__init__]](n)\n        self.curso = curso\n\na = Alumno("Ana", 3)\nprint(a.n, a.curso)', ["Alumno", "self", "__main__"], "Ana 3"),
 X("Falla con AttributeError. La clase hija no inicializa al padre. Corrígelo.",
   'class Vehiculo:\n    def __init__(self, marca):\n        self.marca = marca\n\nclass Moto(Vehiculo):\n    def __init__(self, marca, cc):\n        self.cc = cc\n\nm = Moto(input(), int(input()))\nprint(m.marca, m.cc)',
   'class Vehiculo:\n    def __init__(self, marca):\n        self.marca = marca\n\nclass Moto(Vehiculo):\n    def __init__(self, marca, cc):\n        super().__init__(marca)\n        self.cc = cc\n\nm = Moto(input(), int(input()))\nprint(m.marca, m.cc)',
   [(["Bera", "150"], "Bera 150"), (["Empire", "200"], "Empire 200")], "Llama super().__init__(marca)."),
 W("Gerente hereda de Empleado y su sueldo es la base más 500. Escribe la clase Gerente y muestra su sueldo a partir de nombre y base leídos.",
   EMP + 'class Gerente(Empleado):\n    def sueldo(self):\n        return super().sueldo() + 500\n\ng = Gerente(input(), int(input()))\nprint(g.nombre, g.sueldo())',
   [(["Ana", "1000"], "Ana 1500"), (["Luis", "300"], "Luis 800")], "Redefine sueldo() y usa super().sueldo().", base=EMP),
 W("Reto: Ahorro hereda de Cuenta y agrega interes(), que suma el 10 (saldo // 10). Lee el saldo inicial, aplica el interés y guarda el resultado en saldo.txt; luego léelo y muéstralo.",
   'class Cuenta:\n    def __init__(self, saldo):\n        self.saldo = saldo\n\nclass Ahorro(Cuenta):\n    def interes(self):\n        self.saldo += self.saldo // 10\n\nc = Ahorro(int(input()))\nc.interes()\nwith open("saldo.txt", "w") as f:\n    f.write(str(c.saldo))\nwith open("saldo.txt") as f:\n    print(f.read())',
   [(["100"], "110"), (["2500"], "2750")], "Combina herencia con open()."),
], "Clases hijas, `super().__init__` y redefinir métodos.", "Clases (lección 26) y archivos (lección 18).")

leccion(28, "Herencia múltiple, super() y MRO", r'''
Una persona puede ser a la vez nadador y ciclista. En Python una clase puede heredar de varias.

```
class Nadador:
    def moverse(self):
        return "nada"

class Ciclista:
    def moverse(self):
        return "pedalea"

class Triatleta(Nadador, Ciclista):
    pass

print(Triatleta().moverse())
print([c.__name__ for c in Triatleta.__mro__])
```

Salida:

```
nada
['Triatleta', 'Nadador', 'Ciclista', 'object']
```

El MRO (orden de resolución de métodos) es la fila en la que Python busca: primero la clase, luego los padres de izquierda a derecha, y al final `object`.

`super()` no significa "mi padre", sino "el siguiente en el MRO":

```
class A:
    def quien(self):
        return "A"

class B(A):
    def quien(self):
        return "B" + super().quien()

class C(A):
    def quien(self):
        return "C" + super().quien()

class D(B, C):
    pass

print(D().quien())
```

Muestra `BCA`. Traza: el MRO es D, B, C, A. `B` llama al siguiente, que es `C` y no `A`; `C` llama a `A`.

Errores comunes:
`TypeError: Cannot create a consistent method resolution order`: pusiste los padres en un orden imposible.
Cambiar el orden de los padres cambia el resultado.

Idea clave: ante la duda, mira `Clase.__mro__`.
''', [
 P("¿Qué se imprime?", 'class A:\n    x = "a"\nclass B:\n    x = "b"\nclass C(B, A):\n    pass\nprint(C.x)', "b", "a", "ab"),
 P("¿Qué se imprime?", 'class A:\n    def f(self):\n        return "A"\nclass B(A):\n    def f(self):\n        return "B" + super().f()\nclass C(A):\n    def f(self):\n        return "C" + super().f()\nclass D(C, B):\n    pass\nprint(D().f())', "CBA", "CA", "BCA"),
 F("La clase debe buscar primero en Volador.", 'class Nadador:\n    def m(self):\n        return "nada"\nclass Volador:\n    def m(self):\n        return "vuela"\nclass Pato([[Volador]], [[Nadador]]):\n    pass\nprint(Pato().m())\nprint(Pato.[[__mro__]][1].__name__)', ["super", "__name__"], "vuela\nVolador"),
 X("Solo se muestra un saludo: falta encadenar con super(). Debe salir Hola desde B y luego desde A.",
   'class A:\n    def saluda(self):\n        print("A", input())\n\nclass B(A):\n    def saluda(self):\n        print("B")\n\nB().saluda()',
   'class A:\n    def saluda(self):\n        print("A", input())\n\nclass B(A):\n    def saluda(self):\n        print("B")\n        super().saluda()\n\nB().saluda()',
   [(["hola"], "B\nA hola"), (["chao"], "B\nA chao")], "Agrega super().saluda() después del print."),
 W("Reto: crea las clases Camara (foto() devuelve foto) y Telefono (llamar() devuelve llamando), y Celular que herede de ambas. Lee foto o llamar y muestra el resultado.",
   'class Camara:\n    def foto(self):\n        return "foto"\n\nclass Telefono:\n    def llamar(self):\n        return "llamando"\n\nclass Celular(Camara, Telefono):\n    pass\n\nc = Celular()\nif input() == "foto":\n    print(c.foto())\nelse:\n    print(c.llamar())',
   [(["foto"], "foto"), (["llamar"], "llamando")], "class Celular(Camara, Telefono): pass"),
], "Varios padres, MRO y cómo `super()` sigue la fila.", "Herencia (lección 27).")

leccion(29, "Polimorfismo", r'''
El mismo botón "reproducir" funciona con una canción, un video o un pódcast: cada uno hace lo suyo. Polimorfismo es usar la misma llamada con objetos distintos.

```
class Perro:
    def voz(self):
        return "guau"

class Gato:
    def voz(self):
        return "miau"

for animal in [Perro(), Gato()]:
    print(animal.voz())
```

El ciclo no pregunta qué animal es; solo llama `voz()`. Para agregar una vaca no hay que tocar el ciclo.

No hace falta herencia: a Python le basta con que el objeto tenga el método. Se llama "duck typing": si grazna como pato, lo tratamos como pato.

Con herencia puedes exigir el método en el padre:

```
class Figura:
    def area(self):
        raise NotImplementedError
```

Traza del ciclo: la primera vuelta `animal` es un `Perro`, Python busca `voz` en esa clase; la segunda es un `Gato` y busca en la suya.

Ya conoces ejemplos: `len()` sirve para textos, listas y diccionarios.

Errores comunes:
`AttributeError: object has no attribute 'voz'`: algún objeto no tiene el método.
Llenar el código de `if isinstance(...)` en lugar de dar a cada clase su método.

Idea clave: pide la acción y deja que cada objeto decida cómo hacerla.
''', [
 P("¿Qué se imprime?", 'print(len("sol"), len([1, 2]), len({"a": 1}))', "3 2 1", "3 2 2", "Error"),
 F("Completa para que cada figura calcule su área.", 'class Cuadrado:\n    def __init__(self, l):\n        self.l = l\n    def [[area]](self):\n        return self.l * self.l\n\nclass Triangulo:\n    def area(self):\n        return 6\n\nfor f in [Cuadrado(3), Triangulo()]:\n    print([[f]].[[area()]])', ["l", "Cuadrado"], "9\n6"),
 X("El ciclo falla porque una clase nombró distinto su método. Corrígelo.",
   'class Pdf:\n    def abrir(self):\n        return "pdf"\n\nclass Foto:\n    def mostrar(self):\n        return "foto"\n\nfor a in [Pdf(), Foto()]:\n    print(a.abrir(), input())',
   'class Pdf:\n    def abrir(self):\n        return "pdf"\n\nclass Foto:\n    def abrir(self):\n        return "foto"\n\nfor a in [Pdf(), Foto()]:\n    print(a.abrir(), input())',
   [(["1", "2"], "pdf 1\nfoto 2"), (["a", "b"], "pdf a\nfoto b")], "Las dos clases necesitan abrir()."),
 W("Vendedor cobra base más 5 por cada venta y Gerente base más 300. Escribe ambas clases y muestra los dos sueldos con un mismo ciclo, leyendo base y ventas.",
   EMP + 'class Vendedor(Empleado):\n    def __init__(self, base, ventas):\n        super().__init__("Vendedor", base)\n        self.ventas = ventas\n\n    def sueldo(self):\n        return self.base + self.ventas * 5\n\nclass Gerente(Empleado):\n    def sueldo(self):\n        return self.base + 300\n\nbase = int(input())\nventas = int(input())\nfor e in [Vendedor(base, ventas), Gerente("Gerente", base)]:\n    print(e.nombre, e.sueldo())',
   [(["100", "4"], "Vendedor 120\nGerente 400"), (["200", "0"], "Vendedor 200\nGerente 500")], "Cada clase redefine sueldo().", base=EMP),
 W("Reto: crea Circulo(r) (área 3 * r * r) y Rect(a, b). Lee 2 líneas como \"c 2\" o \"r 3 4\", guarda los objetos en una lista y muestra el área total.",
   'class Circulo:\n    def __init__(self, r):\n        self.r = r\n    def area(self):\n        return 3 * self.r * self.r\n\nclass Rect:\n    def __init__(self, a, b):\n        self.a = a\n        self.b = b\n    def area(self):\n        return self.a * self.b\n\nfiguras = []\nfor i in range(2):\n    p = input().split()\n    if p[0] == "c":\n        figuras.append(Circulo(int(p[1])))\n    else:\n        figuras.append(Rect(int(p[1]), int(p[2])))\nprint(sum(f.area() for f in figuras))',
   [(["c 2", "r 3 4"], "24"), (["r 1 1", "r 2 2"], "5")], "Después de crearlos, todos responden a area()."),
], "Misma llamada, comportamientos distintos; duck typing.", "Herencia (lecciones 27 y 28).")

leccion(30, "Encapsulamiento", r'''
Encapsular es proteger los datos de un objeto y dar puertas controladas para usarlos.

En Python es una convención: un guion bajo (`_saldo`) significa "no lo toques desde fuera". Con dos (`__saldo`) Python le cambia el nombre por dentro para evitar choques.

```
class Cuenta:
    def __init__(self):
        self.__saldo = 0

    def depositar(self, monto):
        if monto > 0:
            self.__saldo += monto

    def saldo(self):
        return self.__saldo

c = Cuenta()
c.depositar(50)
c.depositar(-10)
print(c.saldo())
```

Muestra `50`: el método rechaza montos inválidos.

`c.__saldo` desde fuera da `AttributeError`. La ventaja es que las reglas viven en un solo lugar.
''', [
 P("¿Qué se imprime?", 'class A:\n    def __init__(self):\n        self.__x = 1\n\na = A()\ntry:\n    print(a.__x)\nexcept AttributeError:\n    print("oculto")', "oculto", "1", "None"),
 F("Guarda la edad como atributo privado.", 'class P:\n    def __init__(self, e):\n        self.[[__edad]] = e\n    def edad(self):\n        [[return]] self.__edad\n\nprint(P(20).[[edad()]])', ["print", "__edad()"], "20"),
 O("Ordena la clase con su contador protegido.", 'class Contador:\n    def __init__(self):\n        self._n = 7\nc = Contador()\nprint(c._n)', "7"),
 W("Crea Termometro con temperatura privada, poner(t) que solo acepte entre -50 y 60, y ver(). Empieza en 0. Lee un valor y muestra la temperatura.",
   'class Termometro:\n    def __init__(self):\n        self.__t = 0\n\n    def poner(self, t):\n        if -50 <= t <= 60:\n            self.__t = t\n\n    def ver(self):\n        return self.__t\n\nx = Termometro()\nx.poner(int(input()))\nprint(x.ver())', [(["25"], "25"), (["100"], "0"), (["-10"], "-10")], "Python permite -50 <= t <= 60."),
 W("Reto: crea Caja con una lista privada, agregar(precio) que rechace precios negativos lanzando ValueError, y total(). Lee 3 precios; por cada inválido muestra Inválido y al final el total.",
   'class Caja:\n    def __init__(self):\n        self.__precios = []\n\n    def agregar(self, p):\n        if p < 0:\n            raise ValueError\n        self.__precios.append(p)\n\n    def total(self):\n        return sum(self.__precios)\n\nc = Caja()\nfor i in range(3):\n    try:\n        c.agregar(int(input()))\n    except ValueError:\n        print("Inválido")\nprint(c.total())', [(["5", "-1", "3"], "Inválido\n8"), (["1", "2", "3"], "6")], "raise dentro, try fuera."),
], "Atributos con `_` y `__`, y métodos como puerta de acceso.", "Clases (lección 26) y excepciones (lección 17).")

leccion(31, "Métodos especiales y propiedades", r'''
Los métodos con doble guion bajo hacen que tus objetos funcionen como los de Python.

`__str__` decide qué muestra `print`, `__len__` qué responde `len`, `__eq__` cuándo son iguales y `__add__` qué hace `+`.

```
class Carrito:
    def __init__(self, items):
        self.items = items

    def __len__(self):
        return len(self.items)

    def __str__(self):
        return f"Carrito con {len(self)} cosas"

print(Carrito(["pan", "sal"]))
```

Muestra `Carrito con 2 cosas`.

Una propiedad es un método que se usa como atributo, sin paréntesis:

```
class Cuadrado:
    def __init__(self, lado):
        self.lado = lado

    @property
    def area(self):
        return self.lado ** 2

print(Cuadrado(3).area)
```

Con `@area.setter` puedes validar al asignar.
''', [
 P("¿Qué se imprime?", 'class P:\n    def __init__(self, x):\n        self.x = x\n    def __add__(self, o):\n        return P(self.x + o.x)\n    def __str__(self):\n        return f"P({self.x})"\n\nprint(P(2) + P(3))', "P(5)", "5", "P(23)"),
 F("Haz que total se use sin paréntesis.", 'class V:\n    def __init__(self, a):\n        self.a = a\n    [[@property]]\n    def total(self):\n        return self.a * 2\n    def [[__len__]](self):\n        return self.a\n\nv = V(4)\nprint(v.[[total]], len(v))', ["total()", "@staticmethod", "__size__"], "8 4"),
 O("Ordena la clase para que print muestre Libro: Ana.", 'class Libro:\n    def __str__(self):\n        return "Libro: Ana"\nb = Libro()\nprint(b)', "Libro: Ana"),
 W("Crea Punto(x, y) con __eq__. Lee cuatro enteros (dos puntos) y muestra True o False.",
   'class Punto:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n\n    def __eq__(self, o):\n        return self.x == o.x and self.y == o.y\n\na = Punto(int(input()), int(input()))\nb = Punto(int(input()), int(input()))\nprint(a == b)', [(["1", "2", "1", "2"], "True"), (["1", "2", "2", "1"], "False")], "__eq__(self, otro) compara x e y."),
 W("Reto: crea Producto(nombre, precio) con __str__ (nombre: precio) y __lt__ por precio. Lee 2 productos como \"pan 3\" y muéstralos del más barato al más caro con sorted().",
   'class Producto:\n    def __init__(self, nombre, precio):\n        self.nombre = nombre\n        self.precio = precio\n\n    def __str__(self):\n        return f"{self.nombre}: {self.precio}"\n\n    def __lt__(self, o):\n        return self.precio < o.precio\n\nlista = []\nfor i in range(2):\n    n, p = input().split()\n    lista.append(Producto(n, int(p)))\nfor p in sorted(lista):\n    print(p)', [(["queso 8", "pan 3"], "pan: 3\nqueso: 8"), (["a 1", "b 2"], "a: 1\nb: 2")], "sorted usa __lt__."),
], "`__str__`, `__len__`, `__eq__`, `__add__`, `__lt__` y `@property`.", "Clases, herencia y encapsulamiento (lecciones 26 a 30).")
