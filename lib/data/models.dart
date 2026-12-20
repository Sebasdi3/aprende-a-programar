/// Modelos del contenido. Se construyen a partir de los JSON de assets/content.
/// El formato completo está descrito en docs/FORMATO-LECCIONES.md.

/// Un ejercicio. Hay cuatro tipos; los tipos desconocidos se ignoran para que
/// una app vieja no se rompa si el servidor manda un tipo nuevo.
sealed class Exercise {
  final String question;

  const Exercise(this.question);

  /// Devuelve null si el tipo no se conoce o el ejercicio está mal formado.
  static Exercise? tryParse(Map<String, dynamic> json) {
    final question = json['question'] as String;
    switch (json['type'] ?? 'multiple_choice') {
      case 'multiple_choice':
        return MultipleChoiceExercise(
          question: question,
          code: json['code'] as String?,
          options: (json['options'] as List).cast<String>(),
          answer: json['answer'] as int,
        );
      case 'fill_blank':
        final template = json['template'] as String;
        final answers = (json['answers'] as List).cast<String>();
        // Cada "___" de la plantilla es un hueco: deben coincidir con las
        // respuestas.
        if ('___'.allMatches(template).length != answers.length) return null;
        return FillBlankExercise(
          question: question,
          template: template,
          tokens: (json['tokens'] as List).cast<String>(),
          answers: answers,
        );
      case 'order_lines':
        final lines = (json['lines'] as List).cast<String>();
        if (lines.length < 2) return null;
        return OrderLinesExercise(question: question, lines: lines);
      case 'write_code':
        return WriteCodeExercise(
          question: question,
          language: (json['language'] as String?) ?? 'python',
          starter: json['starter'] as String?,
          hint: json['hint'] as String?,
          solutions: (json['solutions'] as List).cast<String>(),
          tests: (json['tests'] as List? ?? const [])
              .cast<Map<String, dynamic>>()
              .map(CodeTest.fromJson)
              .toList(),
          sqlExec: json['exec'] == null
              ? null
              : SqlExec.fromJson(json['exec'] as Map<String, dynamic>),
        );
      default:
        return null;
    }
  }
}

/// Opción múltiple, con un bloque de código opcional encima de las opciones.
class MultipleChoiceExercise extends Exercise {
  final String? code;
  final List<String> options;
  final int answer; // índice de la opción correcta

  const MultipleChoiceExercise({
    required String question,
    this.code,
    required this.options,
    required this.answer,
  }) : super(question);
}

/// Completar el código tocando fichas. En [template] cada hueco es "___".
class FillBlankExercise extends Exercise {
  final String template;
  final List<String> tokens; // fichas disponibles (correctas y distractores)
  final List<String> answers; // ficha correcta de cada hueco, en orden

  const FillBlankExercise({
    required String question,
    required this.template,
    required this.tokens,
    required this.answers,
  }) : super(question);
}

/// Ordenar líneas. [lines] está en el orden CORRECTO; la app las baraja.
/// El orden correcto debe ser único.
class OrderLinesExercise extends Exercise {
  final List<String> lines;

  const OrderLinesExercise({required String question, required this.lines})
      : super(question);
}

/// Un ejemplo de entrada y salida de un ejercicio de escribir código.
class CodeTest {
  final List<String> inputs; // lo que escribe la persona con input()
  final String output; // lo que debe imprimir el programa

  const CodeTest({required this.inputs, required this.output});

  factory CodeTest.fromJson(Map<String, dynamic> json) => CodeTest(
        inputs: (json['input'] as List? ?? const []).cast<String>(),
        output: json['output'] as String,
      );
}

/// Escribir el código completo. Si [language] es 'python' y hay [tests], la app
/// EJECUTA el código (lib/runner/python_runner.dart) y comprueba cada ejemplo.
/// En los demás casos (p. ej. 'shell') lo compara con las [solutions] válidas
/// (lib/data/code_matcher.dart). Es lo que pasa hoy con 'php': todavía no hay
/// ejecutor de PHP en la app; las soluciones se verificaron con PHP real al generar
/// la lección (tools/php_curso/). El código de PHP va SIN la etiqueta `<?php`.
/// Si [language] es 'sql' y hay [sqlExec], además de comparar con las [solutions] se
/// ejecuta la consulta (lib/runner/sql_runner.dart) y se compara su resultado.
class WriteCodeExercise extends Exercise {
  final String language; // 'python' | 'shell' | 'sql' | 'php'
  final String? starter;
  final String? hint;
  final List<String> solutions;
  final List<CodeTest> tests;

  /// Solo en SQL: cómo ejecutar el ejercicio en la app (PGlite). Si es null, se
  /// compara únicamente con las [solutions].
  final SqlExec? sqlExec;

  const WriteCodeExercise({
    required String question,
    this.language = 'python',
    this.starter,
    this.hint,
    required this.solutions,
    required this.tests,
    this.sqlExec,
  }) : super(question);
}

/// Datos para calificar por RESULTADO un ejercicio de SQL con PGlite (PostgreSQL real
/// en WebAssembly; ver lib/runner/sql_runner.dart y assets/pglite/sql_check.js).
class SqlExec {
  /// Motor con el que practica la lección: 'pg' o 'my'. En 'my' no se aceptan por
  /// resultado las consultas con sintaxis exclusiva de PostgreSQL.
  final String engine;

  /// Sentencias que se ejecutan antes de la consulta (por ejemplo, tablas del proyecto).
  final String setup;

  /// Consulta que se ejecuta después y cuyo resultado se compara (vacía si se compara
  /// el resultado de la propia consulta).
  final String probe;

  /// ¿Importa el orden de las filas?
  final bool ordered;

  /// ¿Importan los nombres de las columnas (alias)?
  final bool columns;

  const SqlExec({
    required this.engine,
    this.setup = '',
    this.probe = '',
    this.ordered = false,
    this.columns = false,
  });

  factory SqlExec.fromJson(Map<String, dynamic> json) => SqlExec(
        engine: (json['engine'] as String?) ?? 'pg',
        setup: (json['setup'] as String?) ?? '',
        probe: (json['probe'] as String?) ?? '',
        ordered: json['ordered'] == true,
        columns: json['columns'] == true,
      );
}

class Lesson {
  final String id;
  final String title;
  final String theory;
  final List<Exercise> exercises;

  const Lesson({
    required this.id,
    required this.title,
    required this.theory,
    required this.exercises,
  });

  factory Lesson.fromJson(Map<String, dynamic> json) => Lesson(
        id: json['id'] as String,
        title: json['title'] as String,
        theory: json['theory'] as String,
        exercises: (json['exercises'] as List)
            .cast<Map<String, dynamic>>()
            .map(Exercise.tryParse)
            .whereType<Exercise>()
            .toList(),
      );
}

class Course {
  final String id;
  final String name;
  final List<Lesson> lessons;

  /// Títulos de bloque: índice (desde 0) de la primera lección del bloque.
  final Map<int, String> sections;

  const Course({
    required this.id,
    required this.name,
    required this.lessons,
    this.sections = const {},
  });
}
