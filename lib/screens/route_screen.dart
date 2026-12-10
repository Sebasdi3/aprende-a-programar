import 'package:flutter/material.dart';

import '../data/content_repository.dart';
import '../data/models.dart';
import '../data/progress_store.dart';
import 'course_screen.dart';

class _RouteData {
  final List<Course> courses;
  final Set<String> completed;

  const _RouteData(this.courses, this.completed);
}

/// Pantalla 1: "Mi ruta" con los cursos en el orden elegido.
class RouteScreen extends StatefulWidget {
  const RouteScreen({super.key});

  @override
  State<RouteScreen> createState() => _RouteScreenState();
}

class _RouteScreenState extends State<RouteScreen> {
  late Future<_RouteData> _future;

  @override
  void initState() {
    super.initState();
    _future = _load();
  }

  Future<_RouteData> _load() async {
    final courses = await ContentRepository().loadCourses();
    final completed = await ProgressStore().loadCompleted();
    return _RouteData(courses, completed);
  }

  Future<void> _openCourse(Course course) async {
    await Navigator.of(context).push(
      MaterialPageRoute(builder: (_) => CourseScreen(course: course)),
    );
    if (!mounted) return;
    setState(() => _future = _load()); // refresca el progreso al volver
  }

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
      body: FutureBuilder<_RouteData>(
        future: _future,
        builder: (context, snapshot) {
          if (snapshot.hasError) {
            return Center(
              child: Text('No se pudo cargar el contenido:\n${snapshot.error}'),
            );
          }
          if (!snapshot.hasData) {
            return const Center(child: CircularProgressIndicator());
          }
          final data = snapshot.data!;
          return ListView.builder(
            padding: const EdgeInsets.all(16),
            itemCount: data.courses.length,
            itemBuilder: (context, i) {
              final course = data.courses[i];
              final total = course.lessons.length;
              final done = course.lessons
                  .where((l) => data.completed.contains(l.id))
                  .length;
              final available = total > 0;
              return Card(
                child: ListTile(
                  leading: CircleAvatar(child: Text('${i + 1}')),
                  title: Text(course.name),
                  subtitle: Text(
                    available
                        ? '$done de $total lección(es) completadas'
                        : 'Próximamente',
                  ),
                  trailing: Icon(
                    available ? Icons.chevron_right : Icons.lock_outline,
                  ),
                  onTap: () {
                    if (!available) {
                      ScaffoldMessenger.of(context).showSnackBar(
                        const SnackBar(
                          content: Text('Este curso aún no está listo'),
                        ),
                      );
                      return;
                    }
                    _openCourse(course);
                  },
                ),
              );
            },
          );
        },
      ),
    );
  }
}
