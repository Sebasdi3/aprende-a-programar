import 'dart:async';
import 'dart:convert';
import 'dart:io';

import 'package:flutter/services.dart' show rootBundle;
import 'package:flutter_inappwebview/flutter_inappwebview.dart';

/// Resultado de ejecutar un programa de Python.
class RunResult {
  final bool ok; // terminó sin errores
  final String output; // lo que imprimió
  final String? error; // p. ej. "NameError: name 'x' is not defined"
  final int? line; // línea del error en el código de la persona
  final bool timedOut;

  const RunResult({
    required this.ok,
    required this.output,
    this.error,
    this.line,
    this.timedOut = false,
  });
}

/// El ejecutor no está disponible (p. ej. en las pruebas o si falla el
/// WebView). Quien lo llama debe usar el comparador de soluciones.
class RunnerUnavailable implements Exception {
  final String reason;
  RunnerUnavailable(this.reason);
  @override
  String toString() => 'RunnerUnavailable: $reason';
}

/// Ejecuta Python de verdad, sin conexión.
abstract class PythonRunner {
  static PythonRunner instance = PyodideRunner();

  /// Empieza a cargar Python en segundo plano (tarda unos segundos).
  Future<void> warmUp();

  /// Ejecuta [code] dándole [inputs] como respuestas a `input()`.
  /// Lanza [RunnerUnavailable] si no se pudo ejecutar.
  Future<RunResult> run(
    String code,
    List<String> inputs, {
    Duration timeout = const Duration(seconds: 8),
  });
}

/// Compara la salida obtenida con la esperada: ignora espacios al final de
/// cada línea y líneas vacías al principio y al final.
///
/// Con [ignoreCase] también ignora mayúsculas y minúsculas; con
/// [ignoreSpaces], el número de espacios dentro de cada línea.
bool outputsMatch(
  String got,
  String expected, {
  bool ignoreCase = false,
  bool ignoreSpaces = false,
}) {
  String f(String x) {
    var t = _clean(x);
    if (ignoreSpaces) {
      t = t.split('\n').map((l) => l.trim().replaceAll(RegExp(r'[ \t]+'), ' ')).join('\n');
    }
    return ignoreCase ? t.toLowerCase() : t;
  }

  return f(got) == f(expected);
}

String _clean(String s) => s
    .replaceAll('\r\n', '\n')
    .split('\n')
    .map((l) => l.trimRight())
    .join('\n')
    .trim();

/// Servidor mínimo en localhost que entrega los archivos de una carpeta de assets
/// (assets/pyodide/ o assets/pglite/) con el tipo MIME correcto (Pyodide y PGlite lo
/// necesitan para .mjs, .js y .wasm).
class LocalAssetServer {
  final String folder; // p. ej. 'assets/pyodide'
  final String index; // archivo que se entrega en '/' (p. ej. 'runner.html')
  HttpServer? _server;

  LocalAssetServer(this.folder, this.index);

  static String _mime(String name) {
    if (name.endsWith('.html')) return 'text/html; charset=utf-8';
    if (name.endsWith('.js') || name.endsWith('.mjs')) {
      return 'text/javascript; charset=utf-8';
    }
    if (name.endsWith('.wasm')) return 'application/wasm';
    if (name.endsWith('.json')) return 'application/json';
    if (name.endsWith('.sql')) return 'text/plain; charset=utf-8';
    if (name.endsWith('.zip')) return 'application/zip';
    return 'application/octet-stream';
  }

  /// Devuelve el puerto en el que quedó escuchando.
  Future<int> start() async {
    final server = await HttpServer.bind(InternetAddress.loopbackIPv4, 0);
    _server = server;
    server.listen((req) async {
      var name = req.uri.path.replaceFirst('/', '');
      if (name.isEmpty) name = index;
      try {
        if (name.contains('..')) throw ArgumentError(name);
        final data = await rootBundle.load('$folder/$name');
        req.response.headers.contentType = ContentType.parse(_mime(name));
        req.response.headers.set('Access-Control-Allow-Origin', '*');
        req.response.add(
          data.buffer.asUint8List(data.offsetInBytes, data.lengthInBytes),
        );
      } catch (_) {
        req.response.statusCode = HttpStatus.notFound;
      }
      await req.response.close();
    });
    return server.port;
  }
}

/// Pyodide (Python en WebAssembly) dentro de un WebView sin interfaz.
/// Los archivos están en assets/pyodide/ y se sirven desde localhost.
class PyodideRunner implements PythonRunner {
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
    final server = _server ??= LocalAssetServer('assets/pyodide', 'runner.html');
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
      onTimeout: () => throw RunnerUnavailable('no cargó runner.html'),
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
      // Si falla, run() lo intentará de nuevo y avisará.
    }
  }

  @override
  Future<RunResult> run(
    String code,
    List<String> inputs, {
    Duration timeout = const Duration(seconds: 8),
  }) async {
    try {
      final c = await _start();
      final r = await c
          .callAsyncJavaScript(
            functionBody:
                'return JSON.stringify(await runPython(code, inputs, ms));',
            arguments: {
              'code': code,
              'inputs': inputs,
              'ms': timeout.inMilliseconds,
            },
          )
          .timeout(timeout + const Duration(seconds: 100));
      if (r == null || r.error != null || r.value == null) {
        throw RunnerUnavailable(r?.error ?? 'sin respuesta');
      }
      final m = jsonDecode(r.value as String) as Map<String, dynamic>;
      if (m['interno'] == true) {
        // fallo del propio ejecutor (no del programa de la persona)
        throw RunnerUnavailable('${m['error']}');
      }
      return RunResult(
        ok: m['ok'] == true,
        output: (m['out'] as String?) ?? '',
        error: m['error'] as String?,
        line: m['line'] as int?,
        timedOut: m['timedOut'] == true,
      );
    } on RunnerUnavailable {
      rethrow;
    } catch (e) {
      throw RunnerUnavailable('$e');
    }
  }
}
