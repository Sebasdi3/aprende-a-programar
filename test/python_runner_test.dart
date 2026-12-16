import 'package:flutter_test/flutter_test.dart';
import 'package:programapp/runner/python_runner.dart';

void main() {
  group('outputsMatch', () {
    test('ignora espacios al final y líneas vacías en los extremos', () {
      expect(outputsMatch('hola  \n\n', 'hola'), isTrue);
      expect(outputsMatch('\n\na\nb\n', 'a\nb'), isTrue);
      expect(outputsMatch('a\r\nb', 'a\nb'), isTrue);
    });

    test('mayúsculas solo se ignoran si se pide', () {
      expect(outputsMatch('hola mundo', 'Hola mundo', ignoreCase: true), isTrue);
    });

    test('espacios repetidos solo se ignoran si se pide', () {
      expect(outputsMatch('Hola   mundo', 'Hola mundo'), isFalse);
      expect(outputsMatch('Hola   mundo ', 'Hola mundo', ignoreSpaces: true), isTrue);
    });

    test('distingue salidas distintas', () {
      expect(outputsMatch('hola', 'Hola'), isFalse);
      expect(outputsMatch('a\nb', 'a\n\nb'), isFalse);
    });
  });
}
