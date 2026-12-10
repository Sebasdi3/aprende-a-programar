import 'package:flutter_test/flutter_test.dart';
import 'package:programapp/main.dart';
import 'package:shared_preferences/shared_preferences.dart';

void main() {
  testWidgets('Muestra Mi ruta con los cursos del JSON', (tester) async {
    SharedPreferences.setMockInitialValues({});
    await tester.pumpWidget(const ProgramApp());
    await tester.pumpAndSettle();
    expect(find.text('Mi ruta'), findsOneWidget);
    expect(find.text('Lógica y estructuras de datos'), findsOneWidget);
    expect(find.text('Python'), findsOneWidget);
  });

  testWidgets('Abre un curso y muestra sus lecciones', (tester) async {
    SharedPreferences.setMockInitialValues({});
    await tester.pumpWidget(const ProgramApp());
    await tester.pumpAndSettle();
    await tester.tap(find.text('Python'));
    await tester.pumpAndSettle();
    expect(find.text('Hola mundo'), findsOneWidget);
  });
}
