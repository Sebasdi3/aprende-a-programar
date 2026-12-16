import 'package:flutter/material.dart';

import '../data/models.dart';
import '../data/progress_store.dart';
import '../theme.dart';
import '../widgets/exercise_views.dart';

/// Ejercicios de la lección (opción múltiple, completar, ordenar y escribir).
/// Los ejercicios fallados vuelven al final de la cola y se repiten hasta
/// acertarlos; la lección se aprueba cuando la cola queda vacía.
class ExerciseScreen extends StatefulWidget {
  final Lesson lesson;

  const ExerciseScreen({super.key, required this.lesson});

  @override
  State<ExerciseScreen> createState() => _ExerciseScreenState();
}

class _ExerciseScreenState extends State<ExerciseScreen> {
  late final List<int> _queue; // índices de ejercicios pendientes
  final Set<int> _failed = {}; // ejercicios que se fallaron alguna vez
  int _attempt = 0; // cambia en cada intento para crear una vista nueva
  late ExerciseController _controller;

  List<Exercise> get _exercises => widget.lesson.exercises;
  bool get _finished => _queue.isEmpty;

  @override
  void initState() {
    super.initState();
    _queue = List.generate(_exercises.length, (i) => i);
    if (_queue.isNotEmpty) _controller = _newController();
  }

  ExerciseController _newController() => ExerciseController(
        canCheck: exerciseStartsReady(_exercises[_queue.first]),
      );

  void _next() {
    final index = _queue.removeAt(0);
    if (!_controller.correct) {
      _failed.add(index);
      _queue.add(index); // se repite al final
    }
    if (_queue.isEmpty) {
      ProgressStore().markCompleted(widget.lesson.id);
    } else {
      _controller = _newController();
      _attempt++;
    }
    setState(() {});
  }

  @override
  Widget build(BuildContext context) {
    if (_finished) return _buildResult(context);

    final total = _exercises.length;
    final solved = total - _queue.length;
    final ex = _exercises[_queue.first];

    return Scaffold(
      appBar: AppBar(
        leading: const CloseButton(),
        title: ClipRRect(
          borderRadius: BorderRadius.circular(4),
          child: LinearProgressIndicator(
            value: solved / total,
            minHeight: 8,
            backgroundColor: AppColors.border,
          ),
        ),
      ),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          KeyedSubtree(
            key: ValueKey(_attempt),
            child: buildExerciseView(ex, _controller),
          ),
        ],
      ),
      bottomNavigationBar: SafeArea(
        child: AnimatedBuilder(
          animation: _controller,
          builder: (context, _) => _buildBottomBar(),
        ),
      ),
    );
  }

  Widget _buildBottomBar() {
    final c = _controller;
    return Container(
      padding: const EdgeInsets.fromLTRB(16, 12, 16, 16),
      decoration: const BoxDecoration(
        color: AppColors.background,
        border: Border(top: BorderSide(color: AppColors.border)),
      ),
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          if (c.checked) ...[
            Align(
              alignment: Alignment.centerLeft,
              child: Text(
                c.correct ? '¡Correcto!' : 'Incorrecto. Lo repetiremos al final.',
                style: TextStyle(
                  fontWeight: FontWeight.w700,
                  fontSize: 16,
                  color: c.correct ? AppColors.accent : AppColors.error,
                ),
              ),
            ),
            const SizedBox(height: 10),
          ],
          FilledButton(
            onPressed: c.checking
                ? null
                : (c.checked ? _next : (c.canCheck ? c.check : null)),
            child: Text(c.checked
                ? 'Siguiente'
                : (c.checking ? 'Comprobando…' : 'Comprobar')),
          ),
        ],
      ),
    );
  }

  Widget _buildResult(BuildContext context) {
    final total = _exercises.length;
    final firstTry = total - _failed.length;
    return Scaffold(
      body: SafeArea(
        child: Padding(
          padding: const EdgeInsets.all(24),
          child: Column(
            children: [
              const Spacer(),
              Container(
                width: 120,
                height: 120,
                decoration: const BoxDecoration(
                  shape: BoxShape.circle,
                  color: AppColors.accent,
                ),
                child: const Icon(
                  Icons.check,
                  size: 64,
                  color: AppColors.onAccent,
                ),
              ),
              const SizedBox(height: 24),
              Text(
                '¡Lección aprobada!',
                style: Theme.of(context)
                    .textTheme
                    .headlineSmall
                    ?.copyWith(fontWeight: FontWeight.w700),
              ),
              const SizedBox(height: 8),
              Text(
                '$firstTry de $total a la primera',
                style: const TextStyle(color: AppColors.muted, fontSize: 16),
              ),
              const Spacer(),
              FilledButton(
                onPressed: () {
                  // Cierra los ejercicios y la teoría: vuelve a la ruta.
                  final nav = Navigator.of(context);
                  nav.pop();
                  nav.pop();
                },
                child: const Text('Continuar'),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
