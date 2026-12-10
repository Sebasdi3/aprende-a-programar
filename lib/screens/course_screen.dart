import 'package:flutter/material.dart';

import '../data/models.dart';
import '../data/progress_store.dart';
import 'lesson_screen.dart';

/// Lista de lecciones de un curso, con las completadas marcadas.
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

  @override
  Widget build(BuildContext context) {
    final lessons = widget.course.lessons;
    return Scaffold(
      appBar: AppBar(title: Text(widget.course.name)),
      body: ListView.builder(
        padding: const EdgeInsets.all(16),
        itemCount: lessons.length,
        itemBuilder: (context, i) {
          final lesson = lessons[i];
          final done = _completed.contains(lesson.id);
          return Card(
            child: ListTile(
              leading: CircleAvatar(child: Text('${i + 1}')),
              title: Text(lesson.title),
              subtitle: Text('${lesson.exercises.length} ejercicios'),
              trailing: Icon(
                done ? Icons.check_circle : Icons.play_arrow,
                color: done ? Colors.green : null,
              ),
              onTap: () async {
                await Navigator.of(context).push(
                  MaterialPageRoute(
                    builder: (_) => LessonScreen(lesson: lesson),
                  ),
                );
                _refresh();
              },
            ),
          );
        },
      ),
    );
  }
}
