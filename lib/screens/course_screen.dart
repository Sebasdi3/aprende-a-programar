import 'package:flutter/material.dart';

import '../data/models.dart';
import '../data/progress_store.dart';
import '../theme.dart';
import 'lesson_screen.dart';

/// Ruta de un curso: las lecciones van en orden estricto. Una lección se abre
/// solo si la anterior está aprobada.
class CourseScreen extends StatefulWidget {
  final Course course;

  const CourseScreen({super.key, required this.course});

  @override
  State<CourseScreen> createState() => _CourseScreenState();
}

class _CourseScreenState extends State<CourseScreen> {
  Set<String> _completed = {};

  @override
  void initState() {
    super.initState();
    _refresh();
  }

  Future<void> _refresh() async {
    final done = await ProgressStore().loadCompleted();
    if (!mounted) return;
    setState(() => _completed = done);
  }

  Future<void> _open(Lesson lesson) async {
    await Navigator.of(context).push(
      MaterialPageRoute(builder: (_) => LessonScreen(lesson: lesson)),
    );
    _refresh();
  }

  @override
  Widget build(BuildContext context) {
    final lessons = widget.course.lessons;
    return Scaffold(
      appBar: AppBar(title: Text(widget.course.name)),
      body: ListView.separated(
        padding: const EdgeInsets.all(16),
        itemCount: lessons.length,
        separatorBuilder: (_, __) => const SizedBox(height: 10),
        itemBuilder: (context, i) {
          final lesson = lessons[i];
          final done = _completed.contains(lesson.id);
          final unlocked = i == 0 || _completed.contains(lessons[i - 1].id);
          final current = unlocked && !done;
          return _LessonRow(
            number: i + 1,
            lesson: lesson,
            done: done,
            current: current,
            locked: !unlocked,
            onTap: () {
              if (!unlocked) {
                ScaffoldMessenger.of(context).showSnackBar(
                  const SnackBar(
                    content: Text('Aprueba la lección anterior para abrir esta'),
                  ),
                );
                return;
              }
              _open(lesson);
            },
          );
        },
      ),
    );
  }
}

class _LessonRow extends StatelessWidget {
  final int number;
  final Lesson lesson;
  final bool done;
  final bool current;
  final bool locked;
  final VoidCallback onTap;

  const _LessonRow({
    required this.number,
    required this.lesson,
    required this.done,
    required this.current,
    required this.locked,
    required this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    final Widget badge;
    if (done) {
      badge = const CircleAvatar(
        radius: 16,
        backgroundColor: AppColors.accent,
        child: Icon(Icons.check, size: 18, color: AppColors.onAccent),
      );
    } else if (locked) {
      badge = const SizedBox(
        width: 32,
        height: 32,
        child: Icon(Icons.lock_outline, size: 20, color: AppColors.muted),
      );
    } else {
      badge = Container(
        width: 32,
        height: 32,
        alignment: Alignment.center,
        decoration: BoxDecoration(
          shape: BoxShape.circle,
          border: Border.all(color: AppColors.accent, width: 2),
        ),
        child: Text(
          '$number',
          style: kMono.copyWith(color: AppColors.accent, fontSize: 14),
        ),
      );
    }

    final subtitle = done
        ? '${lesson.exercises.length} ejercicios · aprobada'
        : '${lesson.exercises.length} ejercicios';

    return Opacity(
      opacity: locked ? 0.7 : 1,
      child: Card(
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(12),
          side: BorderSide(
            color: current ? AppColors.accent : AppColors.border,
            width: current ? 2 : 1,
          ),
        ),
        child: InkWell(
          borderRadius: BorderRadius.circular(12),
          onTap: onTap,
          child: Padding(
            padding: const EdgeInsets.all(14),
            child: Row(
              children: [
                badge,
                const SizedBox(width: 14),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        lesson.title,
                        style: const TextStyle(
                          fontWeight: FontWeight.w600,
                          fontSize: 16,
                        ),
                      ),
                      const SizedBox(height: 2),
                      Text(
                        subtitle,
                        style: const TextStyle(
                          color: AppColors.muted,
                          fontSize: 13,
                        ),
                      ),
                    ],
                  ),
                ),
                if (current)
                  Container(
                    padding: const EdgeInsets.symmetric(
                      horizontal: 14,
                      vertical: 8,
                    ),
                    decoration: BoxDecoration(
                      color: AppColors.accent,
                      borderRadius: BorderRadius.circular(8),
                    ),
                    child: const Text(
                      'Empezar',
                      style: TextStyle(
                        color: AppColors.onAccent,
                        fontWeight: FontWeight.w700,
                        fontSize: 14,
                      ),
                    ),
                  ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
