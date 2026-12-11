import 'package:flutter/material.dart';

import '../data/content_repository.dart';
import '../data/models.dart';
import '../data/progress_store.dart';
import '../theme.dart';
import 'course_screen.dart';

class _RouteData {
  final List<Course> courses;
  final Set<String> completed;

  const _RouteData(this.courses, this.completed);
}

/// Símbolo corto que se dibuja en el icono de cada curso.
const _symbols = {
  'logica': '{ }',
  'git-github': '>_',
  'python': 'Py',
  'php': 'PHP',
  'sql': 'SQL',
  'html-css': '</>',
  'javascript': 'JS',
  'laravel': 'Lv',
  'java': 'Java',
  'cobol': 'COB',
  'fortran': 'F90',
};

/// Pantalla 1: lista de cursos. Son libres: se puede abrir cualquiera.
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
        title: const Text('Cursos'),
        actions: const [
          Padding(
            padding: EdgeInsets.only(right: 16),
            child: _StreakChip(days: 0), // racha (pendiente)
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
          return ListView.separated(
            padding: const EdgeInsets.all(16),
            itemCount: data.courses.length,
            separatorBuilder: (_, __) => const SizedBox(height: 10),
            itemBuilder: (context, i) {
              final course = data.courses[i];
              final total = course.lessons.length;
              final done = course.lessons
                  .where((l) => data.completed.contains(l.id))
                  .length;
              return _CourseCard(
                course: course,
                done: done,
                total: total,
                onTap: () {
                  if (total == 0) {
                    ScaffoldMessenger.of(context).showSnackBar(
                      const SnackBar(
                        content: Text('Este curso aún no está listo'),
                      ),
                    );
                    return;
                  }
                  _openCourse(course);
                },
              );
            },
          );
        },
      ),
    );
  }
}

class _StreakChip extends StatelessWidget {
  final int days;

  const _StreakChip({required this.days});

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 6),
      decoration: BoxDecoration(
        border: Border.all(color: AppColors.border),
        borderRadius: BorderRadius.circular(8),
      ),
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          const Icon(
            Icons.local_fire_department,
            size: 18,
            color: AppColors.streak,
          ),
          const SizedBox(width: 4),
          Text(
            '$days',
            style: const TextStyle(
              color: AppColors.streak,
              fontWeight: FontWeight.w600,
            ),
          ),
        ],
      ),
    );
  }
}

class _CourseCard extends StatelessWidget {
  final Course course;
  final int done;
  final int total;
  final VoidCallback onTap;

  const _CourseCard({
    required this.course,
    required this.done,
    required this.total,
    required this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    final available = total > 0;
    final started = done > 0;
    final accent = started ? AppColors.accent : AppColors.muted;
    return Opacity(
      opacity: available ? 1 : 0.7,
      child: Card(
        child: InkWell(
          borderRadius: BorderRadius.circular(12),
          onTap: onTap,
          child: Padding(
            padding: const EdgeInsets.all(14),
            child: Row(
              children: [
                Container(
                  width: 44,
                  height: 44,
                  alignment: Alignment.center,
                  decoration: BoxDecoration(
                    color: AppColors.background,
                    borderRadius: BorderRadius.circular(10),
                    border: Border.all(
                      color: started ? AppColors.accent : AppColors.border,
                    ),
                  ),
                  child: Text(
                    _symbols[course.id] ?? course.name.substring(0, 2),
                    style: kMono.copyWith(color: accent, fontSize: 14),
                  ),
                ),
                const SizedBox(width: 14),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        course.name,
                        style: const TextStyle(
                          fontWeight: FontWeight.w600,
                          fontSize: 16,
                        ),
                      ),
                      const SizedBox(height: 4),
                      if (!available)
                        const Text(
                          'Próximamente',
                          style: TextStyle(
                            color: AppColors.muted,
                            fontSize: 13,
                          ),
                        )
                      else
                        ClipRRect(
                          borderRadius: BorderRadius.circular(3),
                          child: LinearProgressIndicator(
                            value: done / total,
                            minHeight: 6,
                            backgroundColor: AppColors.border,
                          ),
                        ),
                    ],
                  ),
                ),
                const SizedBox(width: 12),
                if (available)
                  Text(
                    '$done/$total',
                    style: const TextStyle(
                      color: AppColors.muted,
                      fontSize: 13,
                    ),
                  )
                else
                  const Icon(Icons.lock_outline, color: AppColors.muted),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
