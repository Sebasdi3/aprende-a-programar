import 'package:shared_preferences/shared_preferences.dart';

/// Guarda en el teléfono qué lecciones se completaron.
/// Más adelante este progreso también se sincronizará con el servidor.
class ProgressStore {
  static const _key = 'completed_lessons';

  Future<Set<String>> loadCompleted() async {
    final prefs = await SharedPreferences.getInstance();
    return (prefs.getStringList(_key) ?? <String>[]).toSet();
  }

  Future<void> markCompleted(String lessonId) async {
    final prefs = await SharedPreferences.getInstance();
    final done = (prefs.getStringList(_key) ?? <String>[]).toSet()
      ..add(lessonId);
    await prefs.setStringList(_key, done.toList());
  }
}
