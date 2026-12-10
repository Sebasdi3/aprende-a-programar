import 'package:flutter/material.dart';

import '../data/models.dart';
import '../data/progress_store.dart';

/// Pantalla 3: ejercicios de la lección (por ahora, opción múltiple).
class ExerciseScreen extends StatefulWidget {
  final Lesson lesson;

  const ExerciseScreen({super.key, required this.lesson});

  @override
  State<ExerciseScreen> createState() => _ExerciseScreenState();
}

class _ExerciseScreenState extends State<ExerciseScreen> {
  int _index = 0;
  int _correct = 0;
  int? _selected;
  bool _checked = false;

  List<Exercise> get _exercises => widget.lesson.exercises;
  bool get _finished => _index >= _exercises.length;

  void _check() {
    setState(() {
      _checked = true;
      if (_selected == _exercises[_index].answer) _correct++;
    });
  }

  void _next() {
    setState(() {
      _index++;
      _selected = null;
      _checked = false;
    });
    if (_index >= _exercises.length) {
      ProgressStore().markCompleted(widget.lesson.id);
    }
  }

  @override
  Widget build(BuildContext context) {
    if (_finished) {
      return Scaffold(
        appBar: AppBar(title: const Text('Resultado')),
        body: Center(
          child: Padding(
            padding: const EdgeInsets.all(24),
            child: Column(
              mainAxisSize: MainAxisSize.min,
              children: [
                Text(
                  '$_correct de ${_exercises.length} correctas',
                  style: Theme.of(context).textTheme.headlineMedium,
                ),
                const SizedBox(height: 24),
                FilledButton(
                  onPressed: () =>
                      Navigator.of(context).popUntil((r) => r.isFirst),
                  child: const Text('Volver a Mi ruta'),
                ),
              ],
            ),
          ),
        ),
      );
    }

    final ex = _exercises[_index];
    return Scaffold(
      appBar: AppBar(
        title: Text('Ejercicio ${_index + 1} de ${_exercises.length}'),
      ),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          Text(ex.question, style: Theme.of(context).textTheme.titleLarge),
          const SizedBox(height: 16),
          for (var i = 0; i < ex.options.length; i++)
            Card(
              color: _checked
                  ? (i == ex.answer
                      ? Colors.green.withValues(alpha: 0.25)
                      : (i == _selected
                          ? Colors.red.withValues(alpha: 0.25)
                          : null))
                  : (i == _selected
                      ? Theme.of(context).colorScheme.primaryContainer
                      : null),
              child: ListTile(
                title: Text(ex.options[i]),
                onTap: _checked ? null : () => setState(() => _selected = i),
              ),
            ),
        ],
      ),
      bottomNavigationBar: SafeArea(
        child: Padding(
          padding: const EdgeInsets.all(16),
          child: FilledButton(
            onPressed: _checked ? _next : (_selected == null ? null : _check),
            child: Text(_checked ? 'Siguiente' : 'Comprobar'),
          ),
        ),
      ),
    );
  }
}
