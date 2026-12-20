// Calificación de consultas SQL con PGlite (PostgreSQL real compilado a WebAssembly).
//
// Este módulo NO importa PGlite: recibe la base `db` y el objeto `types`. Así lo usan la
// página de la app (assets/pglite/runner.html) y la prueba de escritorio
// (tools/sql_curso/probar_pglite.mjs), que ejecuta exactamente este mismo código.
//
// Cómo se califica: se ejecuta la consulta de la persona y la solución principal del
// ejercicio (cada una en una transacción que se deshace) y se comparan sus resultados.
// Así vale cualquier forma correcta de escribirla, no solo las listadas en `solutions`.

// Sintaxis que existe en PostgreSQL pero NO en MySQL: en las lecciones que practican con
// MySQL no se acepta por resultado (PGlite la ejecutaría sin quejarse).
export const SOLO_POSTGRES = [
  /::/, /\bILIKE\b/i, /\bRETURNING\b/i, /\bON\s+CONFLICT\b/i, /\bDISTINCT\s+ON\b/i,
  /\bSTRING_AGG\b/i, /\bGENERATE_SERIES\b/i, /\bFULL\s+(OUTER\s+)?JOIN\b/i,
  /\bNULLS\s+(FIRST|LAST)\b/i, /\bTO_CHAR\b/i, /\bDATE_TRUNC\b/i, /\|\|/, /\bEXCLUDED\b/i,
  /\bJSONB\b/i, /\bFETCH\s+FIRST\b/i, /\bINTERVAL\s*'/i, /\bSERIAL\b/i, /\bGENERATED\b/i,
];
// Cosas que podrían colgar la consulta (PGlite corre en el mismo hilo y no se puede cortar).
const PELIGROSAS = [/\bRECURSIVE\b/i, /\bGENERATE_SERIES\b/i, /\bPG_SLEEP\b/i];
const TRANSACCIONES = /\b(begin|commit|rollback|savepoint|release|start\s+transaction)\b/i;

/** Quita textos entre comillas y comentarios, para buscar palabras solo en el código. */
export function sinTextos(sql) {
  return sql
    .replace(/--[^\n]*/g, ' ')
    .replace(/\/\*[\s\S]*?\*\//g, ' ')
    .replace(/'(?:[^']|'')*'/g, "''")
    .replace(/"[^"]*"/g, '""');
}

export function mostrar(v) {
  if (v === null || v === undefined) return 'NULL';
  if (typeof v === 'boolean') return v ? 't' : 'f';
  return String(v);
}

/** Tabla de texto con el mismo formato que las del curso. */
export function tabla(cols, filas, maxFilas = 30) {
  const vistas = filas.slice(0, maxFilas).map((f) => f.map(mostrar));
  const anchos = cols.map((c, i) => Math.max(c.length, ...vistas.map((f) => f[i].length)));
  const lin = (xs) => xs.map((x, i) => x.padEnd(anchos[i])).join(' | ').trimEnd();
  const out = [lin(cols), anchos.map((w) => '-'.repeat(w)).join('-+-'), ...vistas.map(lin)];
  if (filas.length > maxFilas) out.push(`… (${filas.length - maxFilas} filas más)`);
  out.push(`(${filas.length} fila${filas.length === 1 ? '' : 's'})`);
  return out.join('\n');
}

/** Valor comparable: los decimales equivalentes (25.00 y 25) dan lo mismo. */
export function canon(v) {
  if (v === null || v === undefined) return 'NULL';
  if (typeof v === 'boolean') return v ? '1' : '0';
  let s = String(v);
  if (/^-?\d+\.\d+$/.test(s)) s = s.replace(/0+$/, '').replace(/\.$/, '');
  return s === '-0' ? '0' : s;
}

export function firma(r, ordenado, columnas) {
  let filas = r.rows.map((f) => JSON.stringify(f.map(canon)));
  if (!ordenado) filas = filas.slice().sort();
  const cols = columnas ? r.cols.map((c) => c.toLowerCase()) : null;
  return JSON.stringify([cols, filas]);
}

export function crearComprobador(db, types) {
  const id = (s) => s;
  // Todo lo "raro" (fechas, decimales, enteros grandes…) llega como texto, sin que
  // JavaScript lo convierta (una fecha no debe cambiar por la zona horaria).
  const opciones = {
    rowMode: 'array',
    parsers: {
      [types.DATE]: id, [types.TIMESTAMP]: id, [types.TIMESTAMPTZ]: id, [types.TIME]: id,
      [types.TIMETZ]: id, [types.NUMERIC]: id, [types.INT8]: id, [types.INTERVAL]: id,
    },
  };

  /** Ejecuta preparación + consulta + comprobación y deshace todo. */
  async function correr(setup, texto, probe) {
    await db.exec('BEGIN');
    try {
      if (setup) await db.exec(setup, opciones);
      const res = await db.exec(texto, opciones);
      const pro = probe ? await db.exec(probe, opciones) : null;
      const conFilas = (pro || res).filter((r) => r.fields && r.fields.length);
      const ult = conFilas.length ? conFilas[conFilas.length - 1] : null;
      return {
        ok: true,
        hayFilas: ult !== null,
        cols: ult ? ult.fields.map((f) => f.name) : [],
        rows: ult ? ult.rows : [],
      };
    } catch (e) {
      return { ok: false, error: String((e && e.message) || e).split('\n')[0] };
    } finally {
      try { await db.exec('ROLLBACK'); } catch (_) { /* nada */ }
    }
  }

  /** ¿La consulta puede ejecutarse? Devuelve un motivo si no. */
  function bloqueo(spec, texto) {
    const limpio = sinTextos(texto);
    const ref = sinTextos(spec.solucion || '');
    if (TRANSACCIONES.test(limpio) && !TRANSACCIONES.test(ref)) {
      return 'En este ejercicio no se usan transacciones (BEGIN, COMMIT, ROLLBACK).';
    }
    for (const p of PELIGROSAS) {
      if (p.test(limpio) && !p.test(ref)) return 'Esa construcción no está permitida en este ejercicio.';
    }
    if (spec.motor === 'my' && SOLO_POSTGRES.some((p) => p.test(limpio) && !p.test(ref))) {
      return 'Esa sintaxis es de PostgreSQL; esta lección practica con MySQL.';
    }
    return null;
  }

  /** Ejecuta solo la consulta de la persona (botón «Probar»). */
  async function probar(spec) {
    const b = bloqueo(spec, spec.usuario);
    if (b) return { ok: false, error: b, tabla: null };
    const r = await correr(spec.setup, spec.usuario, '');
    if (!r.ok) return { ok: false, error: r.error, tabla: null };
    return { ok: true, error: null, tabla: r.hayFilas ? tabla(r.cols, r.rows) : 'Se ejecutó sin devolver filas.' };
  }

  /** Califica por resultado: la consulta de la persona frente a la solución principal. */
  async function comprobar(spec) {
    const b = bloqueo(spec, spec.usuario);
    if (b) return { correcto: false, motivo: 'bloqueado', error: b, tabla: null };
    const u = await correr(spec.setup, spec.usuario, spec.probe);
    if (!u.ok) return { correcto: false, motivo: 'error', error: u.error, tabla: null };
    const s = await correr(spec.setup, spec.solucion, spec.probe);
    if (!s.ok) throw new Error('La solución del ejercicio falla en PGlite: ' + s.error);
    const tablaU = u.hayFilas ? tabla(u.cols, u.rows) : null;
    const igual = u.hayFilas && firma(u, !!spec.ordenado, !!spec.columnas) === firma(s, !!spec.ordenado, !!spec.columnas);
    return { correcto: igual, motivo: igual ? 'ok' : 'distinto', error: null, tabla: tablaU };
  }

  return { comprobar, probar, correr };
}
