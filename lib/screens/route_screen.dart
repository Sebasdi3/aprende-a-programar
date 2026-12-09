import 'package:flutter/material.dart';

import '../data/courses.dart';
import 'lesson_screen.dart';

/// Pantalla 1: "Mi ruta" con los cursos en el orden elegido.
class RouteScreen extends StatelessWidget {
  const RouteScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Mi ruta'),
        actions: const [
          Padding(
            padding: EdgeInsets.only(right: 16),
            child: Chip(label: Text('🔥 0')), // racha (pendiente)
          ),
        ],
      ),
      body: ListView.builder(
        padding: const EdgeInsets.all(16),
        itemCount: courses.length,
        itemBuilder: (context, i) {
          final course = courses[i];
          final available = course.lessons.isNotEmpty;
          return Card(
            child: ListTile(
              leading: CircleAvatar(child: Text('${i + 1}')),
              title: Text(course.name),
              subtitle: Text(
                available
                    ? '${course.lessons.length} lección(es)'
                    : 'Próximamente',
              ),
              trailing: Icon(
                available ? Icons.play_arrow : Icons.lock_outline,
              ),
              onTap: () {
                if (!available) {
                  ScaffoldMessenger.of(context).showSnackBar(
                    const SnackBar(content: Text('Este curso aún no está listo')),
                  );
                  return;
                }
                Navigator.of(context).push(
                  MaterialPageRoute(
                    builder: (_) => LessonScreen(lesson: course.lessons.first),
                  ),
                );
              },
            ),
          );
        },
      ),
    );
  }
}
