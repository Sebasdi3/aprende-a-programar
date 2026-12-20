/// Compara el código que escribe la persona con las soluciones válidas.
///
/// La app no ejecuta este código (Git, consola, SQL y PHP; Python sí se ejecuta):
/// ambos textos se normalizan y se comparan. La normalización ignora diferencias que
/// no cambian el programa: líneas en blanco, comentarios, espacios alrededor de
/// operadores y signos, y comillas simples/dobles. NO ignora la sangría (en
/// Python importa) ni los nombres de variables.

final _strings = RegExp(r'"[^"\n]*"' r"|'[^'\n]*'");
final _spaces = RegExp(r'\s+');
final _aroundPunct = RegExp(r'\s*([=+\-*/%<>!,:()\[\]{}.])\s*');

String normalizeCode(String code) {
  final out = <String>[];
  final lines = code.replaceAll('\r', '').replaceAll('\t', '    ').split('\n');
  for (final raw in lines) {
    final line = raw.trimRight();
    final body = line.trimLeft();
    // Comentarios de una línea: `# ...` (Python, consola, PHP) y `// ...` (PHP).
    if (body.isEmpty || body.startsWith('#') || body.startsWith('//')) continue;
    final indent = line.length - body.length;
    out.add('${' ' * indent}${_normalizeLine(body)}');
  }
  return out.join('\n');
}

String _normalizeLine(String body) {
  final buf = StringBuffer();
  var last = 0;
  for (final m in _strings.allMatches(body)) {
    buf.write(_normalizeCodePart(body.substring(last, m.start)));
    final literal = m.group(0)!;
    // 'texto' -> "texto" (si no contiene comillas dobles dentro).
    if (literal.startsWith("'") && !literal.contains('"')) {
      buf.write('"${literal.substring(1, literal.length - 1)}"');
    } else {
      buf.write(literal);
    }
    last = m.end;
  }
  buf.write(_normalizeCodePart(body.substring(last)));
  return buf.toString();
}

String _normalizeCodePart(String part) => part
    .replaceAll(_spaces, ' ')
    .replaceAllMapped(_aroundPunct, (m) => m[1]!);

// --- SQL -----------------------------------------------------------------
// Textos entre comillas simples, identificadores entre comillas dobles o
// acentos graves y comentarios (`-- ...` y `/* ... */`).
final _sqlTokens = RegExp(r"'(?:[^']|'')*'" r'|"[^"]*"' r'|`[^`]*`' r'|--[^\n]*' r'|/\*[\s\S]*?\*/');
final _sqlPunct = RegExp(r'\s*([=<>!,()+\-*/%;.|])\s*');
final _sqlTrailingSemicolons = RegExp(r';+$');

/// Normaliza una consulta SQL. Ignora mayúsculas y minúsculas (salvo dentro de
/// los textos entre comillas, que se conservan tal cual), saltos de línea y
/// espacios repetidos, comentarios, espacios alrededor de operadores y signos,
/// el `;` final y la diferencia entre `!=` y `<>`.
///
/// OJO: debe dar siempre el mismo resultado que `norm_sql` de
/// `tools/sql_curso/comun.py`, que es el que usan los generadores del curso.
String normalizeSql(String code) {
  final literals = <String>[];
  var s = code.replaceAll('\r', '').replaceAllMapped(_sqlTokens, (m) {
    final t = m[0]!;
    if (t.startsWith('--') || t.startsWith('/*')) return ' ';
    literals.add(t);
    return '\uE000${literals.length - 1}\uE001';
  });
  s = s
      .toLowerCase()
      .replaceAll(_spaces, ' ')
      .replaceAllMapped(_sqlPunct, (m) => m[1]!)
      .replaceAll('!=', '<>')
      .trim();
  s = s.replaceAll(_sqlTrailingSemicolons, '').trim();
  return s.replaceAllMapped(
    RegExp('\uE000(\\d+)\uE001'),
    (m) => literals[int.parse(m[1]!)],
  );
}

/// ¿El código escrito equivale a alguna de las soluciones? Con
/// `language: 'sql'` se usa [normalizeSql]; en los demás casos, [normalizeCode].
bool matchesSolution(String code, List<String> solutions,
    {String language = 'python'}) {
  final norm = language == 'sql' ? normalizeSql : normalizeCode;
  final normalized = norm(code);
  return solutions.any((s) => norm(s) == normalized);
}
