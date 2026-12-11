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

  test('los espacios dentro de un texto sí cuentan', () {
    expect(matchesSolution('print("Hola, Ana")', ['print("Hola,Ana")']), isFalse);
  });

  test('acepta cualquiera de varias soluciones', () {
    const a = 'print(n * 2)';
    const b = 'print(n + n)';
    expect(matchesSolution('print(n+n)', [a, b]), isTrue);
  });
}
