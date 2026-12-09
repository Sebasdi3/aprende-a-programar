import 'package:flutter/material.dart';

import '../data/courses.dart';
import 'exercise_screen.dart';

/// Pantalla 2: teoría de la lección.
class LessonScreen extends StatelessWidget {
  final Lesson lesson;

  const LessonScreen({super.key, required this.lesson});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text(lesson.title)),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(16),
        child: Text(
          lesson.theory,
          style: Theme.of(context).textTheme.bodyLarge,
        ),
      ),
      bottomNavigationBar: SafeArea(
        child: Padding(
          padding: const EdgeInsets.all(16),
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
