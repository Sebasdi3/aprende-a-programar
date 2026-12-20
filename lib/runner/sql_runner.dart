import 'dart:async';
import 'dart:convert';

import 'package:flutter_inappwebview/flutter_inappwebview.dart';

import 'python_runner.dart' show LocalAssetServer, RunnerUnavailable;

/// Qué se le pide al ejecutor de SQL. Los campos de [setup] a [columns] salen del
/// ejercicio (ver `SqlExec` en lib/data/models.dart).
class SqlSpec {
  final String user; // lo que escribió la persona
  final String solution; // solución principal del ejercicio
  final String setup;
  final String probe;
  final bool ordered;
  final bool columns;
  final String engine; // 'pg' | 'my'

  const SqlSpec({
    required this.user,
    required this.solution,
    required this.setup,
    required this.probe,
    required this.ordered,
    required this.columns,
    required this.engine,
  });

  String toJsonString() => jsonEncode({
        'usuario': user,
        'solucion': solution,
        'setup': setup,
        'probe': probe,
        'ordenado': ordered,
        'columnas': columns,
        'motor': engine,
      });
}

/// Resultado de calificar una consulta por su resultado.
class SqlCheck {
  final bool correct;

  /// 'ok' | 'distinto' | 'error' | 'bloqueado'
  final String reason;

  /// Mensaje del motor (error de sintaxis, etc.) o motivo del bloqueo.
  final String? error;

  /// Lo que devolvió la consulta de la persona, en forma de tabla de texto.
  final String? table;

  const SqlCheck({
    required this.correct,
    required this.reason,
    this.error,
    this.table,
  });
}

/// Resultado del botón «Probar»: ejecuta la consulta sin calificarla.
class SqlProbe {
  final bool ok;
  final String? error;
  final String? table;

  const SqlProbe({required this.ok, this.error, this.table});
}

/// Ejecuta SQL de verdad (PostgreSQL real en WebAssembly), sin conexión.
/// Lanza [RunnerUnavailable] si no se pudo ejecutar; quien llama debe usar entonces
/// el comparador de soluciones.
abstract class SqlRunner {
  static SqlRunner instance = PgliteRunner();

  /// Empieza a cargar PostgreSQL y la base «tienda» en segundo plano.
  Future<void> warmUp();

  Future<SqlCheck> check(SqlSpec spec);

  Future<SqlProbe> probe(SqlSpec spec);
}

/// PGlite dentro de un WebView sin interfaz. Los archivos están en assets/pglite/ y se
/// sirven desde localhost (los pesados los baja tools/descargar_pglite.sh).
class PgliteRunner implements SqlRunner {
  LocalAssetServer? _server;
  HeadlessInAppWebView? _view;
  Future<InAppWebViewController>? _starting;

  Future<InAppWebViewController> _start() {
    return _starting ??= _doStart().catchError((Object e) {
      _starting = null; // permite reintentar
      throw e;
    });
  }

  Future<InAppWebViewController> _doStart() async {
    final server = _server ??= LocalAssetServer('assets/pglite', 'runner.html');
    final port = await server.start();

    final loaded = Completer<InAppWebViewController>();
    final view = HeadlessInAppWebView(
      initialUrlRequest:
          URLRequest(url: WebUri('http://localhost:$port/runner.html')),
      initialSettings: InAppWebViewSettings(javaScriptEnabled: true),
      onLoadStop: (controller, url) {
        if (!loaded.isCompleted) loaded.complete(controller);
      },
      onReceivedError: (controller, request, error) {
        if ((request.isForMainFrame ?? true) && !loaded.isCompleted) {
          loaded.completeError(RunnerUnavailable(error.description));
        }
      },
    );
    _view = view;
    await view.run();
    return loaded.future.timeout(
      const Duration(seconds: 30),
      onTimeout: () => throw RunnerUnavailable('no cargó el ejecutor de SQL'),
    );
  }

  @override
  Future<void> warmUp() async {
    try {
      final c = await _start();
      await c
          .callAsyncJavaScript(functionBody: 'return await warmUp();')
          .timeout(const Duration(seconds: 100));
    } catch (_) {
      // Si falla, check() lo intentará de nuevo y avisará.
    }
  }

  /// Llama a una función de runner.html y devuelve su respuesta ya decodificada.
  Future<Map<String, dynamic>> _call(String fn, SqlSpec spec) async {
    try {
      final c = await _start();
      final r = await c
          .callAsyncJavaScript(
            functionBody: 'return await $fn(spec);',
            arguments: {'spec': spec.toJsonString()},
          )
          .timeout(const Duration(seconds: 100));
      if (r == null || r.error != null || r.value == null) {
        throw RunnerUnavailable(r?.error ?? 'sin respuesta');
      }
      return jsonDecode(r.value as String) as Map<String, dynamic>;
    } on RunnerUnavailable {
      rethrow;
    } catch (e) {
      throw RunnerUnavailable('$e');
    }
  }

  @override
  Future<SqlCheck> check(SqlSpec spec) async {
    final m = await _call('comprobarSql', spec);
    return SqlCheck(
      correct: m['correcto'] == true,
      reason: (m['motivo'] as String?) ?? 'distinto',
      error: m['error'] as String?,
      table: m['tabla'] as String?,
    );
  }

  @override
  Future<SqlProbe> probe(SqlSpec spec) async {
    final m = await _call('probarSql', spec);
    return SqlProbe(
      ok: m['ok'] == true,
      error: m['error'] as String?,
      table: m['tabla'] as String?,
    );
  }
}
