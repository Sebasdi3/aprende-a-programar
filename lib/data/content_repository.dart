import 'dart:convert';

import 'package:flutter/services.dart' show rootBundle;

import 'models.dart';

/// Lee los cursos y lecciones desde assets/content (funciona sin internet).
/// Más adelante la misma carga podrá leer lecciones descargadas del servidor.
class ContentRepository {
  static const _base = 'assets/content/';

  Future<List<Course>> loadCourses() async {
    final index = jsonDecode(await rootBundle.loadString('${_base}index.json'))
        as Map<String, dynamic>;

    final result = <Course>[];
    for (final c in (index['courses'] as List).cast<Map<String, dynamic>>()) {
      final lessons = <Lesson>[];
      for (final path in (c['lessons'] as List).cast<String>()) {
        final raw = await rootBundle.loadString('$_base$path');
        lessons.add(Lesson.fromJson(jsonDecode(raw) as Map<String, dynamic>));
      }
      result.add(
        Course(
          id: c['id'] as String,
          name: c['name'] as String,
          lessons: lessons,
          sections: {
            for (final s in ((c['sections'] as List?) ?? const [])
                .cast<Map<String, dynamic>>())
              (s['from'] as int) - 1: s['title'] as String,
          },
        ),
      );
    }
    return result;
  }
}
