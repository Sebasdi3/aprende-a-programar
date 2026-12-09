/// Modelos y datos de ejemplo. Más adelante este contenido vendrá del servidor
/// (Supabase) y se descargará por adelantado para uso sin conexión.
class Exercise {
  final String question;
  final List<String> options;
  final int answer; // índice de la opción correcta

  const Exercise({
    required this.question,
    required this.options,
    required this.answer,
  });
}

class Lesson {
  final String title;
  final String theory;
  final List<Exercise> exercises;

  const Lesson({
    required this.title,
    required this.theory,
    required this.exercises,
  });
}

class Course {
  final String id;
  final String name;
  final List<Lesson> lessons;

  const Course({required this.id, required this.name, required this.lessons});
}

/// Orden de cursos elegido: Lógica y estructuras de datos → Python → PHP →
/// SQL → HTML y CSS → JavaScript → Laravel → Java → Fortran.
const List<Course> courses = [
  Course(
    id: 'logica',
    name: 'Lógica y estructuras de datos',
    lessons: [
      Lesson(
        title: 'Qué es un algoritmo',
        theory:
            'Un algoritmo es una lista de pasos ordenados para resolver un '
            'problema. Por ejemplo, para preparar café: hervir agua, poner '
            'café en la taza, verter el agua y esperar.\n\n'
            'Un buen algoritmo es claro, tiene un orden y termina.',
        exercises: [
          Exercise(
            question: '¿Qué es un algoritmo?',
            options: [
              'Un lenguaje de programación',
              'Una lista ordenada de pasos para resolver un problema',
              'Un tipo de computadora',
            ],
            answer: 1,
          ),
          Exercise(
            question: 'Un algoritmo para hacer café, ¿qué debe tener?',
            options: [
              'Pasos en desorden',
              'Pasos claros, ordenados y que terminen',
              'Un solo paso infinito',
            ],
            answer: 1,
          ),
          Exercise(
            question: '¿Cuál paso va primero para hacer café?',
            options: [
              'Beber el café',
              'Verter el agua',
              'Hervir el agua',
            ],
            answer: 2,
          ),
        ],
      ),
    ],
  ),
  Course(
    id: 'python',
    name: 'Python',
    lessons: [
      Lesson(
        title: 'Hola mundo',
        theory:
            'En Python mostramos texto en pantalla con print().\n\n'
            'print("Hola mundo")\n\n'
            'El texto va entre comillas.',
        exercises: [
          Exercise(
            question: '¿Qué función muestra texto en pantalla en Python?',
            options: ['echo()', 'print()', 'console.log()'],
            answer: 1,
          ),
          Exercise(
            question: '¿Qué muestra print("Hola")?',
            options: ['Hola', 'print Hola', 'Nada'],
            answer: 0,
          ),
          Exercise(
            question: '¿Cómo se escribe el texto dentro de print()?',
            options: ['Entre comillas', 'Entre llaves', 'Sin nada'],
            answer: 0,
          ),
        ],
      ),
    ],
  ),
  Course(id: 'php', name: 'PHP', lessons: []),
  Course(id: 'sql', name: 'SQL', lessons: []),
  Course(id: 'html-css', name: 'HTML y CSS', lessons: []),
  Course(id: 'javascript', name: 'JavaScript', lessons: []),
  Course(id: 'laravel', name: 'Laravel', lessons: []),
  Course(id: 'java', name: 'Java', lessons: []),
  Course(id: 'fortran', name: 'Fortran', lessons: []),
];
