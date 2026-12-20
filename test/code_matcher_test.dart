import 'package:flutter_test/flutter_test.dart';
import 'package:programapp/data/code_matcher.dart';

void main() {
  const solution = 'edad = input()\nprint("Tienes", edad, "años")';

  test('ignora espacios, comillas simples, líneas en blanco y comentarios', () {
    const typed = "# mi programa\nedad=input()\n\nprint('Tienes',edad , 'años')";
    expect(matchesSolution(typed, [solution]), isTrue);
  });

  test('distingue nombres de variables y textos distintos', () {
    expect(
      matchesSolution('x = input()\nprint("Tienes", x, "años")', [solution]),
      isFalse,
    );
    expect(
      matchesSolution('edad = input()\nprint("Tienes", edad)', [solution]),
      isFalse,
    );
  });

  test('PHP: ignora comentarios // y # y las comillas simples o dobles', () {
    const solution = r'$n = trim(fgets(STDIN));' '\n' r'echo "Hola, " . $n;';
    const typed = '// saludo\n' r"$n=trim(fgets(STDIN));" '\n# mostrar\n' r"echo 'Hola, '.$n;";
    expect(matchesSolution(typed, [solution], language: 'php'), isTrue);
    expect(matchesSolution(r'echo "Hola, " . $x;', [solution], language: 'php'), isFalse);
  });

  test('los espacios dentro de un texto sí cuentan', () {
    expect(matchesSolution('print("Hola, Ana")', ['print("Hola,Ana")']), isFalse);
  });

  test('acepta cualquiera de varias soluciones', () {
    const a = 'print(n * 2)';
    const b = 'print(n + n)';
    expect(matchesSolution('print(n+n)', [a, b]), isTrue);
  });

  group('SQL', () {
    const q = "SELECT nombre, precio FROM productos WHERE categoria = 'Muebles';";

    test('ignora mayúsculas, saltos de línea, espacios, comentarios y el ; final', () {
      const typed =
          "-- muebles\nselect nombre,precio\nfrom   productos\nwhere categoria='Muebles'";
      expect(matchesSolution(typed, [q], language: 'sql'), isTrue);
    });

    test('dentro de un texto sí distingue mayúsculas y espacios', () {
      expect(
          matchesSolution(
              "select nombre, precio from productos where categoria = 'muebles'",
              [q],
              language: 'sql'),
          isFalse);
    });

    test('!= y <> son lo mismo, y los operadores no necesitan espacios', () {
      expect(
          matchesSolution('SELECT * FROM t WHERE a<>1 AND b>=2;',
              ['select * from t where a != 1 and b >= 2'],
              language: 'sql'),
          isTrue);
    });

    test('distingue columnas, tablas y condiciones distintas', () {
      expect(
          matchesSolution("SELECT nombre FROM productos WHERE categoria = 'Muebles'",
              [q],
              language: 'sql'),
          isFalse);
      expect(
          matchesSolution(
              "SELECT nombre, precio FROM productos WHERE categoria <> 'Muebles'",
              [q],
              language: 'sql'),
          isFalse);
    });

    test('un -- dentro de un texto no es un comentario', () {
      expect(
          matchesSolution("SELECT 'a--b' AS x; -- fin", ["select 'a--b' as x"],
              language: 'sql'),
          isTrue);
    });
  });
}
