import 'package:flutter_test/flutter_test.dart';
import 'package:programapp/main.dart';
import 'package:shared_preferences/shared_preferences.dart';

/// Espera (con tiempo real) a que la carga de assets termine y aparezca
/// [finder]. `pumpAndSettle` no sirve aquí: el indicador de carga anima sin fin.
Future<void> pumpUntilFound(WidgetTester tester, Finder finder) async {
  for (var i = 0; i < 100; i++) {
    await tester.runAsync(
      () => Future<void>.delayed(const Duration(milliseconds: 50)),
    );
    await tester.pump();
    if (finder.evaluate().isNotEmpty) return;
  }
  fail('No apareció: ${finder.description}');
}

void main() {
  testWidgets('Muestra Mi ruta con los cursos del JSON', (tester) async {
    SharedPreferences.setMockInitialValues({});
    await tester.pumpWidget(const ProgramApp());
    await pumpUntilFound(tester, find.text('Python'));
    expect(find.text('Mi ruta'), findsOneWidget);
    expect(find.text('Lógica y estructuras de datos'), findsOneWidget);
    expect(find.text('Git, GitHub y consola'), findsOneWidget);
  });

  testWidgets('Abre un curso y muestra sus lecciones', (tester) async {
    SharedPreferences.setMockInitialValues({});
    await tester.pumpWidget(const ProgramApp());
    await pumpUntilFound(tester, find.text('Python'));
    await tester.tap(find.text('Python'));
    await pumpUntilFound(tester, find.text('Hola mundo'));
    expect(find.text('Hola mundo'), findsOneWidget);
  });
}
