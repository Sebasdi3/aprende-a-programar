/// Modelos del contenido. Se construyen a partir de los JSON de assets/content.
class Exercise {
  final String question;
  final List<String> options;
  final int answer; // índice de la opción correcta

  const Exercise({
    required this.question,
    required this.options,
    required this.answer,
  });

  factory Exercise.fromJson(Map<String, dynamic> json) => Exercise(
        question: json['question'] as String,
        options: (json['options'] as List).cast<String>(),
        answer: json['answer'] as int,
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
        // Por ahora solo hay ejercicios de opción múltiple; los demás tipos
        // se ignoran hasta que la app los soporte.
        exercises: (json['exercises'] as List)
            .cast<Map<String, dynamic>>()
            .where((e) => (e['type'] ?? 'multiple_choice') == 'multiple_choice')
            .map(Exercise.fromJson)
            .toList(),
      );
}

class Course {
  final String id;
  final String name;
  final List<Lesson> lessons;

  const Course({required this.id, required this.name, required this.lessons});
}
