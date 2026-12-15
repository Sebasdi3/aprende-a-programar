// Worker que ejecuta Python (Pyodide) sin conexión.
// Mensajes:  {id, codigo, entradas}  ->  {id, ok, out, error, line}
//            {tipo:'init'}            ->  {tipo:'listo'} | {tipo:'fallo', error}
import { loadPyodide } from './pyodide.mjs';

const PRELUDIO = `
import sys, io, json, contextlib, traceback

class _Tope(io.StringIO):
    LIMITE = 50000
    def write(self, s):
        if self.tell() + len(s) > self.LIMITE:
            raise RuntimeError('La salida es demasiado larga')
        return super().write(s)

def __ejecutar(codigo, entradas):
    salida = _Tope()
    cola = list(entradas)
    def _input(prompt=''):
        salida.write(str(prompt))
        if not cola:
            raise EOFError('El programa pidió más datos de los que hay')
        return cola.pop(0)
    entorno = {'__name__': '__main__', 'input': _input}
    resultado = {'ok': True, 'out': '', 'error': None, 'line': None}
    try:
        compilado = compile(codigo, '<programa>', 'exec')
        with contextlib.redirect_stdout(salida):
            exec(compilado, entorno)
    except SyntaxError as e:
        resultado['ok'] = False
        resultado['error'] = 'SyntaxError: ' + str(e.msg)
        resultado['line'] = e.lineno
    except BaseException as e:
        resultado['ok'] = False
        resultado['error'] = type(e).__name__ + ': ' + str(e)
        linea = None
        for f in traceback.extract_tb(e.__traceback__):
            if f.filename == '<programa>':
                linea = f.lineno
        resultado['line'] = linea
    resultado['out'] = salida.getvalue()
    return json.dumps(resultado)
`;

let py = null;
let iniciando = null;

async function iniciar() {
  if (py) return py;
  if (!iniciando) {
    iniciando = (async () => {
      py = await loadPyodide({ indexURL: './' });
      py.runPython(PRELUDIO);
      return py;
    })();
  }
  return iniciando;
}

onmessage = async (ev) => {
  const m = ev.data;
  try {
    const p = await iniciar();
    if (m.tipo === 'init') {
      postMessage({ tipo: 'listo' });
      return;
    }
    // Carga numpy / pillow solo si el programa los importa (están en el APK).
    try {
      await p.loadPackagesFromImports(m.codigo);
    } catch (e) {
      postMessage({
        id: m.id, ok: false, out: '', line: null,
        error: 'ImportError: esa librería no está disponible dentro de la app. Pruébala en tu computadora.',
      });
      return;
    }
    const f = p.globals.get('__ejecutar');
    const r = JSON.parse(f(m.codigo, m.entradas || []));
    f.destroy();
    postMessage({ id: m.id, ...r });
  } catch (e) {
    if (m.tipo === 'init') postMessage({ tipo: 'fallo', error: String(e) });
    else postMessage({ id: m.id, ok: false, out: '', error: String(e), line: null, interno: true });
  }
};
