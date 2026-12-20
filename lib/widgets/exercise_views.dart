import 'dart:math';

import 'package:flutter/material.dart';

import '../data/code_matcher.dart';
import '../data/models.dart';
import '../runner/python_runner.dart';
import '../runner/sql_runner.dart';
import '../theme.dart';
import 'code_block.dart';

/// Une una vista de ejercicio con la barra inferior de la pantalla.
/// La vista le avisa si ya se puede comprobar ([setCanCheck]) y le dice cómo
/// evaluar ([evaluate]); la pantalla llama a [check] al pulsar "Comprobar".
class ExerciseController extends ChangeNotifier {
  ExerciseController({this.canCheck = false});

  bool canCheck;
  bool checked = false;
  bool correct = false;
  Future<bool> Function() evaluate = () async => false;
  bool checking = false; // comprobando (puede tardar si se ejecuta código)

  void setCanCheck(bool value) {
    if (canCheck == value) return;
    canCheck = value;
    notifyListeners();
  }

  Future<void> check() async {
    if (checking || checked) return;
    checking = true;
    notifyListeners();
    try {
      correct = await evaluate();
    } catch (_) {
      correct = false;
    }
    checking = false;
    checked = true;
    notifyListeners();
  }
}

/// Algunos ejercicios se pueden comprobar desde el principio (ordenar líneas,
/// o escribir código con una base ya escrita).
bool exerciseStartsReady(Exercise ex) => switch (ex) {
      OrderLinesExercise() => true,
      WriteCodeExercise(:final starter) => (starter ?? '').trim().isNotEmpty,
      _ => false,
    };

Widget buildExerciseView(Exercise ex, ExerciseController controller) =>
    switch (ex) {
      MultipleChoiceExercise() =>
        MultipleChoiceView(exercise: ex, controller: controller),
      FillBlankExercise() =>
        FillBlankView(exercise: ex, controller: controller),
      OrderLinesExercise() =>
        OrderLinesView(exercise: ex, controller: controller),
      WriteCodeExercise() =>
        WriteCodeView(exercise: ex, controller: controller),
    };

/// Reconstruye la vista cuando cambia el controlador (p. ej. al comprobar).
mixin _ControllerBinding<T extends StatefulWidget> on State<T> {
  ExerciseController get controller;

  void _onControllerChanged() {
    if (mounted) setState(() {});
  }

  void bindController() => controller.addListener(_onControllerChanged);

  void unbindController() => controller.removeListener(_onControllerChanged);
}

Widget _title(BuildContext context, String text) => Text(
      text,
      style: Theme.of(context)
          .textTheme
          .titleLarge
          ?.copyWith(fontWeight: FontWeight.w700),
    );

// ---------------------------------------------------------------------------
// Opción múltiple
// ---------------------------------------------------------------------------

class MultipleChoiceView extends StatefulWidget {
  final MultipleChoiceExercise exercise;
  final ExerciseController controller;

  const MultipleChoiceView({
    super.key,
    required this.exercise,
    required this.controller,
  });

  @override
  State<MultipleChoiceView> createState() => _MultipleChoiceViewState();
}

class _MultipleChoiceViewState extends State<MultipleChoiceView>
    with _ControllerBinding<MultipleChoiceView> {
  int? _selected;

  @override
  ExerciseController get controller => widget.controller;

  @override
  void initState() {
    super.initState();
    bindController();
    controller.evaluate = () async => _selected == widget.exercise.answer;
  }

  @override
  void dispose() {
    unbindController();
    super.dispose();
  }

  OptionState _stateOf(int i) {
    if (controller.checked) {
      if (i == widget.exercise.answer) return OptionState.correct;
      if (i == _selected) return OptionState.wrong;
      return OptionState.idle;
    }
    return i == _selected ? OptionState.selected : OptionState.idle;
  }

  @override
  Widget build(BuildContext context) {
    final ex = widget.exercise;
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        _title(context, ex.question),
        if (ex.code != null) ...[
          const SizedBox(height: 14),
          CodeBlock(ex.code!),
        ],
        const SizedBox(height: 16),
        for (var i = 0; i < ex.options.length; i++) ...[
          OptionTile(
            letter: String.fromCharCode(65 + i),
            text: ex.options[i],
            state: _stateOf(i),
            onTap: controller.checked
                ? null
                : () {
                    setState(() => _selected = i);
                    controller.setCanCheck(true);
                  },
          ),
          const SizedBox(height: 10),
        ],
      ],
    );
  }
}

enum OptionState { idle, selected, correct, wrong }

class OptionTile extends StatelessWidget {
  final String letter;
  final String text;
  final OptionState state;
  final VoidCallback? onTap;

  const OptionTile({
    super.key,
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
      case OptionState.selected:
      case OptionState.correct:
        border = AppColors.accent;
        fill = AppColors.accentSoft;
        badge = AppColors.accent;
        badgeText = AppColors.onAccent;
      case OptionState.wrong:
        border = AppColors.error;
        fill = AppColors.errorSoft;
        badge = AppColors.error;
        badgeText = AppColors.onAccent;
      case OptionState.idle:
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
          width: state == OptionState.idle ? 1 : 2,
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
                Expanded(
                  child: Text(text, style: const TextStyle(fontSize: 15)),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}

// ---------------------------------------------------------------------------
// Completar el código con fichas
// ---------------------------------------------------------------------------

class FillBlankView extends StatefulWidget {
  final FillBlankExercise exercise;
  final ExerciseController controller;

  const FillBlankView({
    super.key,
    required this.exercise,
    required this.controller,
  });

  @override
  State<FillBlankView> createState() => _FillBlankViewState();
}

class _FillBlankViewState extends State<FillBlankView>
    with _ControllerBinding<FillBlankView> {
  late final List<int?> _filled; // ficha puesta en cada hueco (índice)

  @override
  ExerciseController get controller => widget.controller;

  @override
  void initState() {
    super.initState();
    _filled = List<int?>.filled(widget.exercise.answers.length, null);
    bindController();
    controller.evaluate = () async {
      for (var b = 0; b < _filled.length; b++) {
        final t = _filled[b];
        if (t == null || widget.exercise.tokens[t] != widget.exercise.answers[b]) {
          return false;
        }
      }
      return true;
    };
  }

  @override
  void dispose() {
    unbindController();
    super.dispose();
  }

  void _place(int token) {
    final blank = _filled.indexOf(null);
    if (blank == -1) return;
    setState(() => _filled[blank] = token);
    controller.setCanCheck(!_filled.contains(null));
  }

  void _clear(int blank) {
    setState(() => _filled[blank] = null);
    controller.setCanCheck(false);
  }

  Widget _blank(int b) {
    final ex = widget.exercise;
    final token = _filled[b];
    var border = token == null ? AppColors.muted : AppColors.accent;
    var fill = AppColors.background;
    if (controller.checked && token != null) {
      final ok = ex.tokens[token] == ex.answers[b];
      border = ok ? AppColors.accent : AppColors.error;
      fill = ok ? AppColors.accentSoft : AppColors.errorSoft;
    }
    return Padding(
      padding: const EdgeInsets.symmetric(horizontal: 2, vertical: 3),
      child: InkWell(
        borderRadius: BorderRadius.circular(8),
        onTap: (controller.checked || token == null) ? null : () => _clear(b),
        child: Container(
          constraints: const BoxConstraints(minWidth: 56, minHeight: 32),
          padding: const EdgeInsets.symmetric(horizontal: 10),
          decoration: BoxDecoration(
            color: fill,
            borderRadius: BorderRadius.circular(8),
            border: Border.all(color: border, width: 1.5),
          ),
          child: Center(
            widthFactor: 1,
            child: Text(
              token == null ? '' : ex.tokens[token],
              style: codeStyle(color: AppColors.accent),
            ),
          ),
        ),
      ),
    );
  }

  Widget _codeArea() {
    final lines = widget.exercise.template.split('\n');
    var blank = 0;
    final rows = <Widget>[];
    for (final line in lines) {
      final segments = line.split('___');
      final parts = <Widget>[];
      for (var s = 0; s < segments.length; s++) {
        if (segments[s].isNotEmpty) {
          parts.add(Text(segments[s], style: codeStyle()));
        }
        if (s < segments.length - 1) {
          parts.add(_blank(blank));
          blank++;
        }
      }
      rows.add(
        parts.isEmpty
            ? const SizedBox(height: 24)
            : Wrap(crossAxisAlignment: WrapCrossAlignment.center, children: parts),
      );
    }
    return Container(
      width: double.infinity,
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(
        color: AppColors.panel,
        borderRadius: BorderRadius.circular(12),
        border: Border.all(color: AppColors.border),
      ),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: rows),
    );
  }

  Widget _tokenButton(int t) {
    final used = _filled.contains(t);
    final enabled = !used && !controller.checked;
    return Opacity(
      opacity: used ? 0.3 : 1,
      child: Material(
        color: AppColors.panel,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(8),
          side: const BorderSide(color: AppColors.border),
        ),
        child: InkWell(
          borderRadius: BorderRadius.circular(8),
          onTap: enabled ? () => _place(t) : null,
          child: ConstrainedBox(
            constraints: const BoxConstraints(minHeight: 44),
            child: Padding(
              padding: const EdgeInsets.symmetric(horizontal: 16),
              child: Center(
                widthFactor: 1,
                child: Text(widget.exercise.tokens[t], style: codeStyle()),
              ),
            ),
          ),
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final ex = widget.exercise;
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        _title(context, ex.question),
        const SizedBox(height: 16),
        _codeArea(),
        const SizedBox(height: 24),
        Wrap(
          spacing: 10,
          runSpacing: 10,
          children: [for (var t = 0; t < ex.tokens.length; t++) _tokenButton(t)],
        ),
      ],
    );
  }
}

// ---------------------------------------------------------------------------
// Ordenar líneas
// ---------------------------------------------------------------------------

class OrderLinesView extends StatefulWidget {
  final OrderLinesExercise exercise;
  final ExerciseController controller;

  const OrderLinesView({
    super.key,
    required this.exercise,
    required this.controller,
  });

  @override
  State<OrderLinesView> createState() => _OrderLinesViewState();
}

class _OrderLinesViewState extends State<OrderLinesView>
    with _ControllerBinding<OrderLinesView> {
  late final List<int> _order; // índices de las líneas, en el orden mostrado

  @override
  ExerciseController get controller => widget.controller;

  /// Una línea está bien puesta si su TEXTO coincide con el que va en esa
  /// posición (así dos líneas iguales, como dos `ls`, se pueden intercambiar).
  bool _isRightAt(int pos) =>
      widget.exercise.lines[_order[pos]] == widget.exercise.lines[pos];

  bool get _isSolved {
    for (var i = 0; i < _order.length; i++) {
      if (!_isRightAt(i)) return false;
    }
    return true;
  }

  @override
  void initState() {
    super.initState();
    _order = List.generate(widget.exercise.lines.length, (i) => i);
    final rnd = Random();
    do {
      _order.shuffle(rnd);
    } while (_isSolved && widget.exercise.lines.toSet().length > 1);
    // nunca empieza ya resuelto (salvo que todas las líneas sean iguales)
    bindController();
    controller.evaluate = () async => _isSolved;
  }

  @override
  void dispose() {
    unbindController();
    super.dispose();
  }

  void _onReorder(int oldIndex, int newIndex) {
    if (controller.checked) return;
    if (newIndex > oldIndex) newIndex -= 1;
    setState(() => _order.insert(newIndex, _order.removeAt(oldIndex)));
  }

  @override
  Widget build(BuildContext context) {
    final ex = widget.exercise;
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        _title(context, ex.question),
        const SizedBox(height: 6),
        const Text(
          'Mantén pulsado el asa y arrastra las líneas.',
          style: TextStyle(color: AppColors.muted, fontSize: 14),
        ),
        const SizedBox(height: 16),
        ReorderableListView(
          shrinkWrap: true,
          physics: const NeverScrollableScrollPhysics(),
          buildDefaultDragHandles: false,
          onReorder: _onReorder,
          children: [
            for (var pos = 0; pos < _order.length; pos++)
              _tile(pos, ex.lines[_order[pos]]),
          ],
        ),
      ],
    );
  }

  Widget _tile(int pos, String line) {
    var border = AppColors.border;
    var fill = AppColors.panel;
    if (controller.checked) {
      final ok = _isRightAt(pos);
      border = ok ? AppColors.accent : AppColors.error;
      fill = ok ? AppColors.accentSoft : AppColors.errorSoft;
    }
    return Container(
      key: ValueKey(_order[pos]),
      margin: const EdgeInsets.only(bottom: 10),
      padding: const EdgeInsets.only(left: 14),
      constraints: const BoxConstraints(minHeight: 56),
      decoration: BoxDecoration(
        color: fill,
        borderRadius: BorderRadius.circular(10),
        border: Border.all(color: border, width: controller.checked ? 2 : 1),
      ),
      child: Row(
        children: [
          Expanded(child: Text(line, style: codeStyle(size: 13))),
          ReorderableDragStartListener(
            index: pos,
            child: const SizedBox(
              width: 48,
              height: 48,
              child: Icon(Icons.drag_handle, color: AppColors.muted),
            ),
          ),
        ],
      ),
    );
  }
}

// ---------------------------------------------------------------------------
// Escribir código
// ---------------------------------------------------------------------------

class WriteCodeView extends StatefulWidget {
  final WriteCodeExercise exercise;
  final ExerciseController controller;

  const WriteCodeView({
    super.key,
    required this.exercise,
    required this.controller,
  });

  @override
  State<WriteCodeView> createState() => _WriteCodeViewState();
}

class _WriteCodeViewState extends State<WriteCodeView>
    with _ControllerBinding<WriteCodeView> {
  late final TextEditingController _text;
  List<_Outcome>? _outcomes; // resultado de cada ejemplo (si se ejecutó)
  bool _running = false; // ejecutando con "Probar"
  String? _unavailable; // por qué no se pudo ejecutar (se usa el comparador)
  String? _sqlTable; // SQL: lo que devolvió la consulta (si se ejecutó)
  String? _sqlError; // SQL: error o motivo por el que no se ejecutó

  @override
  ExerciseController get controller => widget.controller;

  /// Ejercicios sobre mayúsculas (upper, lower…): ahí sí se exige exacto.
  bool get _caseMatters => widget.exercise.solutions.any((s) => RegExp(
          r'\.(upper|lower|title|capitalize|swapcase|casefold)\(')
      .hasMatch(s));

  /// Ejercicios sobre espaciado (sep, end, ljust…): ahí sí se exige exacto.
  bool get _spacingMatters => widget.exercise.solutions.any((s) => RegExp(
          r'sep\s*=|end\s*=|ljust|rjust|center|zfill|expandtabs|\\t')
      .hasMatch(s));

  bool get _executes =>
      widget.exercise.language == 'python' && widget.exercise.tests.isNotEmpty;

  /// SQL que se puede ejecutar de verdad (PGlite) y calificar por su resultado.
  bool get _executesSql =>
      widget.exercise.language == 'sql' && widget.exercise.sqlExec != null;

  SqlSpec _sqlSpec() {
    final x = widget.exercise.sqlExec!;
    return SqlSpec(
      user: _text.text,
      solution: widget.exercise.solutions.first,
      setup: x.setup,
      probe: x.probe,
      ordered: x.ordered,
      columns: x.columns,
      engine: x.engine,
    );
  }

  @override
  void initState() {
    super.initState();
    _text = TextEditingController(text: widget.exercise.starter ?? '');
    bindController();
    controller.evaluate = _evaluate;
    if (_executes) PythonRunner.instance.warmUp();
    if (_executesSql) SqlRunner.instance.warmUp();
  }

  /// Ejecuta el código con cada ejemplo. Lanza [RunnerUnavailable] si no puede.
  Future<List<_Outcome>> _runTests() async {
    final out = <_Outcome>[];
    for (final t in widget.exercise.tests) {
      final r = await PythonRunner.instance.run(_text.text, t.inputs);
      final good = !r.timedOut && r.ok;
      final exact = good && outputsMatch(r.output, t.output);
      // Mayúsculas y espacios repetidos no cuentan, salvo que el ejercicio
      // trate de eso: lo importante es que el código sea correcto.
      final loose = good &&
          outputsMatch(r.output, t.output,
              ignoreCase: !_caseMatters, ignoreSpaces: !_spacingMatters);
      out.add(_Outcome(t, r, exact || loose, almost: loose && !exact));
    }
    return out;
  }

  Future<bool> _evaluate() async {
    if (_executes) {
      try {
        final res = await _runTests();
        if (mounted) setState(() => _outcomes = res);
        return res.every((o) => o.passed);
      } on RunnerUnavailable catch (e) {
        if (mounted) setState(() => _unavailable = e.reason);
        // sin ejecutor: se compara con las soluciones listadas
      }
    }
    if (matchesSolution(_text.text, widget.exercise.solutions,
        language: widget.exercise.language)) {
      return true;
    }
    // SQL: si no coincide con ninguna solución listada, se ejecuta y se compara el
    // RESULTADO (así vale cualquier forma correcta de escribir la consulta).
    if (_executesSql) {
      try {
        final r = await SqlRunner.instance.check(_sqlSpec());
        if (mounted) {
          setState(() {
            _sqlTable = r.table;
            _sqlError = r.error;
          });
        }
        return r.correct;
      } on RunnerUnavailable catch (e) {
        if (mounted) setState(() => _unavailable = e.reason);
      }
    }
    return false;
  }

  Future<void> _probar() async {
    if (_running || controller.checked || _text.text.trim().isEmpty) return;
    setState(() {
      _running = true;
      _unavailable = null;
    });
    try {
      if (_executesSql) {
        final r = await SqlRunner.instance.probe(_sqlSpec());
        if (mounted) {
          setState(() {
            _sqlTable = r.table;
            _sqlError = r.error;
          });
        }
      } else {
        final res = await _runTests();
        if (mounted) setState(() => _outcomes = res);
      }
    } on RunnerUnavailable catch (e) {
      if (mounted) setState(() => _unavailable = e.reason);
    }
    if (mounted) setState(() => _running = false);
  }

  @override
  void dispose() {
    unbindController();
    _text.dispose();
    super.dispose();
  }

  /// Inserta [s] donde está el cursor; [back] mueve el cursor hacia atrás
  /// (para quedar dentro de los paréntesis o las comillas).
  void _insert(String s, {int back = 0}) {
    final v = _text.value;
    final start = v.selection.isValid ? v.selection.start : v.text.length;
    final end = v.selection.isValid ? v.selection.end : v.text.length;
    final text = v.text.replaceRange(start, end, s);
    _text.value = TextEditingValue(
      text: text,
      selection: TextSelection.collapsed(offset: start + s.length - back),
    );
    controller.setCanCheck(text.trim().isNotEmpty);
    setState(() {});
  }

  Widget _symbolKey(String label, String insert, {int back = 0}) {
    return Expanded(
      child: Padding(
        padding: const EdgeInsets.symmetric(horizontal: 3),
        child: Material(
          color: AppColors.panel,
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(8),
            side: const BorderSide(color: AppColors.border),
          ),
          child: InkWell(
            borderRadius: BorderRadius.circular(8),
            onTap: () => _insert(insert, back: back),
            child: SizedBox(
              height: 44,
              child: Center(child: Text(label, style: codeStyle(size: 16))),
            ),
          ),
        ),
      ),
    );
  }

  Widget _examples() {
    final tests = widget.exercise.tests;
    if (tests.isEmpty) return const SizedBox.shrink();
    return Container(
      width: double.infinity,
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(
        color: AppColors.background,
        borderRadius: BorderRadius.circular(12),
        border: Border.all(color: AppColors.border),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            widget.exercise.language == 'sql' ? 'RESULTADO ESPERADO' : 'EJEMPLOS',
            style: TextStyle(
              color: AppColors.muted,
              fontSize: 12,
              fontWeight: FontWeight.w600,
            ),
          ),
          for (final t in tests) ...[
            const SizedBox(height: 10),
            if (t.inputs.isNotEmpty)
              Text('Se escribe: ${t.inputs.join(' · ')}',
                  style: const TextStyle(color: AppColors.muted, fontSize: 13)),
            if (widget.exercise.language != 'sql')
              Text('Muestra:',
                  style: codeStyle(color: AppColors.muted, size: 13)),
            Text(t.output, style: codeStyle(size: 13)),
          ],
        ],
      ),
    );
  }

  Widget _probarButton() {
    return Align(
      alignment: Alignment.centerLeft,
      child: OutlinedButton.icon(
        onPressed: (_running || controller.checking || _text.text.trim().isEmpty)
            ? null
            : _probar,
        icon: _running
            ? const SizedBox(
                width: 16,
                height: 16,
                child: CircularProgressIndicator(strokeWidth: 2),
              )
            : const Icon(Icons.play_arrow, size: 20),
        label: Text(_running ? 'Ejecutando…' : 'Probar'),
      ),
    );
  }

  Widget _console() {
    final outcomes = _outcomes;
    if (outcomes == null &&
        _unavailable == null &&
        _sqlTable == null &&
        _sqlError == null) {
      return const SizedBox.shrink();
    }
    return Container(
      width: double.infinity,
      margin: const EdgeInsets.only(top: 14),
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(
        color: AppColors.background,
        borderRadius: BorderRadius.circular(12),
        border: Border.all(color: AppColors.border),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          const Text(
            'CONSOLA',
            style: TextStyle(
              color: AppColors.muted,
              fontSize: 12,
              fontWeight: FontWeight.w600,
            ),
          ),
          if (_unavailable != null) ...[
            const SizedBox(height: 8),
            const Text(
              'No se pudo ejecutar el código en este dispositivo; se '
              'comparará con las soluciones conocidas.',
              style: TextStyle(color: AppColors.muted, fontSize: 13),
            ),
          ],
          if (_sqlError != null) ...[
            const SizedBox(height: 8),
            Text(_sqlError!, style: codeStyle(color: AppColors.error, size: 13)),
          ],
          if (_sqlTable != null) ...[
            const SizedBox(height: 8),
            SingleChildScrollView(
              scrollDirection: Axis.horizontal,
              child: Text(_sqlTable!, style: codeStyle(size: 13)),
            ),
          ],
          if (outcomes != null)
            for (var i = 0; i < outcomes.length; i++)
              _outcomeView(i, outcomes[i]),
        ],
      ),
    );
  }

  Widget _outcomeView(int i, _Outcome o) {
    final r = o.result;
    final color = o.passed ? AppColors.accent : AppColors.error;
    return Padding(
      padding: const EdgeInsets.only(top: 10),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            '${o.passed ? '✓' : '✗'} Ejemplo ${i + 1}'
            '${o.almost ? ' (aceptado; la salida difiere en mayúsculas o espacios)' : ''}',
            style: TextStyle(color: color, fontWeight: FontWeight.w700),
          ),
          if (r.timedOut)
            Text('El programa tardó demasiado (¿un bucle infinito?).',
                style: codeStyle(color: AppColors.error, size: 13))
          else ...[
            if (!o.passed || r.output.trim().isNotEmpty)
              Text(
                r.output.trim().isEmpty ? '(no mostró nada)' : r.output.trimRight(),
                style: codeStyle(size: 13),
              ),
            if (!r.ok && r.error != null)
              Text(
                r.line != null ? '${r.error} (línea ${r.line})' : r.error!,
                style: codeStyle(color: AppColors.error, size: 13),
              ),
            if (!o.passed && r.ok) ...[
              const SizedBox(height: 2),
              Text('Se esperaba:', style: codeStyle(color: AppColors.muted, size: 13)),
              Text(o.test.output, style: codeStyle(size: 13)),
            ],
          ],
        ],
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final ex = widget.exercise;
    final checked = controller.checked;
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        _title(context, ex.question),
        const SizedBox(height: 14),
        _examples(),
        const SizedBox(height: 14),
        TextField(
          controller: _text,
          enabled: !checked,
          minLines: 6,
          maxLines: null,
          keyboardType: TextInputType.multiline,
          autocorrect: false,
          enableSuggestions: false,
          textCapitalization: TextCapitalization.none,
          style: codeStyle(),
          onChanged: (v) {
            controller.setCanCheck(v.trim().isNotEmpty);
            setState(() {});
          },
          decoration: InputDecoration(
            filled: true,
            fillColor: checked
                ? (controller.correct
                    ? AppColors.accentSoft
                    : AppColors.errorSoft)
                : AppColors.panel,
            hintText: widget.exercise.language == 'sql'
                ? '-- Escribe tu consulta aquí'
                : '# Escribe tu código aquí',
            hintStyle: codeStyle(color: AppColors.muted),
            contentPadding: const EdgeInsets.all(14),
            border: OutlineInputBorder(
              borderRadius: BorderRadius.circular(12),
              borderSide: const BorderSide(color: AppColors.border),
            ),
            enabledBorder: OutlineInputBorder(
              borderRadius: BorderRadius.circular(12),
              borderSide: const BorderSide(color: AppColors.border),
            ),
            disabledBorder: OutlineInputBorder(
              borderRadius: BorderRadius.circular(12),
              borderSide: BorderSide(
                color: controller.correct ? AppColors.accent : AppColors.error,
                width: 2,
              ),
            ),
            focusedBorder: OutlineInputBorder(
              borderRadius: BorderRadius.circular(12),
              borderSide: const BorderSide(color: AppColors.accent, width: 2),
            ),
          ),
        ),
        if (!checked && (_executes || _executesSql)) ...[
          const SizedBox(height: 10),
          _probarButton(),
        ],
        _console(),
        if (!checked) ...[
          const SizedBox(height: 10),
          Row(
            children: widget.exercise.language == 'sql'
                ? [
                    _symbolKey('( )', '()', back: 1),
                    _symbolKey("' '", "''", back: 1),
                    _symbolKey(',', ', '),
                    _symbolKey(';', ';'),
                    _symbolKey('*', '*'),
                    _symbolKey('=', ' = '),
                  ]
                : [
                    _symbolKey('( )', '()', back: 1),
                    _symbolKey('" "', '""', back: 1),
                    _symbolKey(':', ':'),
                    _symbolKey('=', ' = '),
                    _symbolKey('[ ]', '[]', back: 1),
                    _symbolKey('⇥', '    '),
                  ],
          ),
        ],
        if (checked && !controller.correct) ...[
          const SizedBox(height: 14),
          if (ex.hint != null)
            Text(
              'Pista: ${ex.hint}',
              style: const TextStyle(color: AppColors.muted, fontSize: 14),
            ),
          const SizedBox(height: 10),
          const Text(
            'UNA SOLUCIÓN',
            style: TextStyle(
              color: AppColors.muted,
              fontSize: 12,
              fontWeight: FontWeight.w600,
            ),
          ),
          const SizedBox(height: 6),
          CodeBlock(ex.solutions.first),
        ],
      ],
    );
  }
}

/// Resultado de ejecutar el código con un ejemplo.
class _Outcome {
  final CodeTest test;
  final RunResult result;
  final bool passed;
  final bool almost; // pasó ignorando mayúsculas
  const _Outcome(this.test, this.result, this.passed, {this.almost = false});
}
