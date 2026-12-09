import 'package:flutter_test/flutter_test.dart';
import 'package:programapp/main.dart';

void main() {
  testWidgets('Muestra la pantalla Mi ruta con los cursos', (tester) async {
    await tester.pumpWidget(const ProgramApp());
    expect(find.text('Mi ruta'), findsOneWidget);
    expect(find.text('Lógica y estructuras de datos'), findsOneWidget);
    expect(find.text('Python'), findsOneWidget);
  });
}
