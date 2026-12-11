import 'package:flutter/material.dart';

import '../data/models.dart';
import '../data/progress_store.dart';
import '../theme.dart';

/// Ejercicios de la lección (por ahora, opción múltiple).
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
  int? _selected;
  bool _checked = false;
  bool _wasCorrect = false;

  List<Exercise> get _exercises => widget.lesson.exercises;
  bool get _finished => _queue.isEmpty;

  @override
  void initState() {
    super.initState();
    _queue = List.generate(_exercises.length, (i) => i);
  }

  void _check() {
    final index = _queue.first;
    final correct = _selected == _exercises[index].answer;
    setState(() {
      _checked = true;
      _wasCorrect = correct;
      if (!correct) _failed.add(index);
    });
  }

  void _next() {
    setState(() {
      final index = _queue.removeAt(0);
      if (!_wasCorrect) _queue.add(index); // se repite al final
      _selected = null;
      _checked = false;
    });
    if (_queue.isEmpty) {
      ProgressStore().markCompleted(widget.lesson.id);
    }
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
          Text(
            ex.question,
            style: Theme.of(context)
                .textTheme
                .titleLarge
                ?.copyWith(fontWeight: FontWeight.w700),
          ),
          const SizedBox(height: 16),
          for (var i = 0; i < ex.options.length; i++) ...[
            _OptionTile(
              letter: String.fromCharCode(65 + i),
              text: ex.options[i],
              state: _stateOf(i, ex),
              onTap: _checked ? null : () => setState(() => _selected = i),
            ),
            const SizedBox(height: 10),
          ],
        ],
      ),
      bottomNavigationBar: SafeArea(
        child: Container(
          padding: const EdgeInsets.fromLTRB(16, 12, 16, 16),
          decoration: const BoxDecoration(
            border: Border(top: BorderSide(color: AppColors.border)),
          ),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              if (_checked) ...[
                Align(
                  alignment: Alignment.centerLeft,
                  child: Text(
                    _wasCorrect
                        ? '¡Correcto!'
                        : 'Incorrecto. Lo repetiremos al final.',
                    style: TextStyle(
                      fontWeight: FontWeight.w700,
                      fontSize: 16,
                      color: _wasCorrect ? AppColors.accent : AppColors.error,
                    ),
                  ),
                ),
                const SizedBox(height: 10),
              ],
              FilledButton(
                onPressed:
                    _checked ? _next : (_selected == null ? null : _check),
                child: Text(_checked ? 'Siguiente' : 'Comprobar'),
              ),
            ],
          ),
        ),
      ),
    );
  }

  _OptionState _stateOf(int i, Exercise ex) {
    if (_checked) {
      if (i == ex.answer) return _OptionState.correct;
      if (i == _selected) return _OptionState.wrong;
      return _OptionState.idle;
    }
    return i == _selected ? _OptionState.selected : _OptionState.idle;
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

enum _OptionState { idle, selected, correct, wrong }

class _OptionTile extends StatelessWidget {
  final String letter;
  final String text;
  final _OptionState state;
  final VoidCallback? onTap;

  const _OptionTile({
    required this.letter,
    required this.text,
    required this.state,
    required this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    final Color border;
    final Color fill;
    final Color badge;
    final Color badgeText;
    switch (state) {
      case _OptionState.selected:
      case _OptionState.correct:
        border = AppColors.accent;
        fill = AppColors.accentSoft;
        badge = AppColors.accent;
        badgeText = AppColors.onAccent;
      case _OptionState.wrong:
        border = AppColors.error;
        fill = AppColors.errorSoft;
        badge = AppColors.error;
        badgeText = AppColors.onAccent;
      case _OptionState.idle:
        border = AppColors.border;
        fill = AppColors.panel;
        badge = AppColors.background;
        badgeText = AppColors.muted;
    }
    return Material(
      color: fill,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(10),
        side: BorderSide(
          color: border,
          width: state == _OptionState.idle ? 1 : 2,
        ),
      ),
      child: InkWell(
        borderRadius: BorderRadius.circular(10),
        onTap: onTap,
        child: ConstrainedBox(
          constraints: const BoxConstraints(minHeight: 56),
          child: Padding(
            padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
            child: Row(
              children: [
                Container(
                  width: 28,
                  height: 28,
                  alignment: Alignment.center,
                  decoration: BoxDecoration(
                    color: badge,
                    borderRadius: BorderRadius.circular(6),
                    border: Border.all(color: AppColors.border),
                  ),
                  child: Text(
                    letter,
                    style: kMono.copyWith(color: badgeText, fontSize: 13),
                  ),
                ),
                const SizedBox(width: 14),
                Expanded(child: Text(text, style: const TextStyle(fontSize: 15))),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
