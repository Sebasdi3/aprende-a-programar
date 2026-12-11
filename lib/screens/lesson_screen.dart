import 'package:flutter/material.dart';

import '../data/models.dart';
import '../widgets/theory_view.dart';
import 'exercise_screen.dart';

/// Teoría de la lección.
class LessonScreen extends StatelessWidget {
  final Lesson lesson;

  const LessonScreen({super.key, required this.lesson});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text(lesson.title)),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(16),
        child: TheoryView(lesson.theory),
      ),
      bottomNavigationBar: SafeArea(
        child: Padding(
          padding: const EdgeInsets.fromLTRB(16, 12, 16, 16),
          child: FilledButton(
            onPressed: () {
              Navigator.of(context).push(
                MaterialPageRoute(
                  builder: (_) => ExerciseScreen(lesson: lesson),
                ),
              );
            },
            child: const Text('Hacer ejercicios'),
          ),
        ),
      ),
    );
  }
}
