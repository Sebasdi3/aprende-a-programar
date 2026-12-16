/// Compara el código que escribe la persona con las soluciones válidas.
///
/// La app no ejecuta el código (eso queda para una versión futura): ambos
/// textos se normalizan y se comparan. La normalización ignora diferencias que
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
    if (body.isEmpty || body.startsWith('#')) continue;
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

/// ¿El código escrito equivale a alguna de las soluciones?
bool matchesSolution(String code, List<String> solutions) {
  final normalized = normalizeCode(code);
  return solutions.any((s) => normalizeCode(s) == normalized);
}
