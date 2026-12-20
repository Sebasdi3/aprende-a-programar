// Prueba de escritorio de la calificación por resultado que hace la app (PGlite).
// Carga el MISMO assets/pglite/sql_check.js que usa la app y lo aplica a las lecciones de SQL:
//   * la solución principal de cada ejercicio ejecutable debe calificarse como correcta;
//   * las demás soluciones que corren en PostgreSQL también (las exclusivas de MySQL solo
//     valen por texto: se informan);
//   * el código inicial roto de los ejercicios de «corregir» debe rechazarse;
//   * la solución de OTRO ejercicio no debe pasar;
//   * en las lecciones de MySQL, ninguna solución usa sintaxis exclusiva de PostgreSQL.
// Requiere haber ejecutado tools/descargar_pglite.sh.   Uso:  node tools/sql_curso/probar_pglite.mjs
import { readFileSync, readdirSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';
import { PGlite, types } from '../../assets/pglite/index.js';
import { crearComprobador, SOLO_POSTGRES, sinTextos } from '../../assets/pglite/sql_check.js';

const raiz = join(dirname(fileURLToPath(import.meta.url)), '..', '..');
const db = new PGlite();
await db.waitReady;
await db.exec(readFileSync(join(raiz, 'assets/pglite/tienda.sql'), 'utf8'));
const { comprobar, probar } = crearComprobador(db, types);
const version = (await db.query('show server_version')).rows[0].server_version;

const dir = join(raiz, 'assets/content/sql');
const ejercicios = [];
for (const f of readdirSync(dir).filter((x) => x.endsWith('.json')).sort()) {
  const l = JSON.parse(readFileSync(join(dir, f), 'utf8'));
  const num = parseInt(l.id.split('-')[1], 10);
  l.exercises.forEach((e, i) => {
    if (e.type === 'write_code') ejercicios.push({ l, num, i: i + 1, e, motor: num % 2 === 1 ? 'pg' : 'my' });
  });
}
const spec = (x, usuario) => ({
  usuario, solucion: x.e.solutions[0], setup: x.e.exec.setup, probe: x.e.exec.probe,
  ordenado: x.e.exec.ordered, columnas: x.e.exec.columns, motor: x.e.exec.engine,
});

let fallos = 0;
const falla = (msg) => { fallos++; console.log('FALLA  ' + msg); };
const ejec = ejercicios.filter((x) => x.e.exec);
const soloTexto = ejercicios.filter((x) => !x.e.exec);
let sols = 0, porTextoSolamente = [], rotos = 0, cruzados = 0;

for (const x of ejec) {
  const id = `${x.l.id} ej.${x.i}`;
  if (x.e.exec.engine !== x.motor) falla(`${id}: el motor del exec no coincide con la lección`);
  for (const [k, s] of x.e.solutions.entries()) {
    const r = await comprobar(spec(x, s));
    sols++;
    if (!r.correcto) {
      if (k === 0) falla(`${id}: la solución principal no pasa (${r.motivo}: ${r.error || ''})`);
      else porTextoSolamente.push(`${id} sol.${k + 1} (${r.motivo}${r.error ? ': ' + r.error : ''})`);
    }
    if (x.motor === 'my' && SOLO_POSTGRES.some((p) => p.test(sinTextos(s)))) falla(`${id}: una solución de MySQL usa sintaxis solo de PostgreSQL: ${s}`);
  }
  if (x.e.starter) {
    rotos++;
    const r = await comprobar(spec(x, x.e.starter));
    if (r.correcto) falla(`${id}: el código roto inicial se acepta`);
  }
  const otro = ejec.find((y) => y !== x && y.e.solutions[0] !== x.e.solutions[0] && y.l === x.l) || ejec.find((y) => y !== x && y.e.solutions[0] !== x.e.solutions[0]);
  cruzados++;
  const rc = await comprobar(spec(x, otro.e.solutions[0]));
  if (rc.correcto) falla(`${id}: se acepta la solución de ${otro.l.id} ej.${otro.i}`);
  const p = await probar(spec(x, x.e.solutions[0]));
  if (!p.ok || !p.tabla) falla(`${id}: «Probar» no devolvió resultado (${p.error})`);
}

// Casos sueltos del comprobador
const x13 = ejec.find((y) => y.l.id === 'sql-04');
const s0 = x13.e.solutions[0];
const casos = [
  ['BEGIN; COMMIT;', 'bloqueado'],
  ['SELECT 1; ROLLBACK', 'bloqueado'],
  ['WITH RECURSIVE n(x) AS (SELECT 1 UNION ALL SELECT x+1 FROM n) SELECT * FROM n', 'bloqueado'],
  ["SELECT nombre FROM productos WHERE nombre ILIKE 'a%'", 'bloqueado'],
  ["SELECT nombre::text FROM productos", 'bloqueado'],
  ['SELEC nombre FROM productos', 'error'],
  ['SELECT * FROM tabla_que_no_existe', 'error'],
  [s0.replace('precio <= 100', 'precio <= 90'), 'distinto'],
];
for (const [q, esperado] of casos) {
  const r = await comprobar(spec(x13, q));
  if (r.correcto || r.motivo !== esperado) falla(`caso «${q.slice(0, 40)}»: motivo ${r.motivo}, se esperaba ${esperado}`);
}
// El estado no se contamina: tras todo, la base sigue intacta
const n = (await db.query('select count(*)::int as n from productos')).rows[0].n;
const tablas = (await db.query("select count(*)::int as n from information_schema.tables where table_schema = 'public'")).rows[0].n;
if (n !== 8 || tablas !== 4) falla(`la base quedó contaminada (productos=${n}, tablas=${tablas})`);

console.log(`PGlite ${version}: ${ejec.length} ejercicios ejecutables de ${ejercicios.length} de escribir (${soloTexto.length} solo por texto).`);
console.log('Ejercicios solo por texto: ' + soloTexto.map((x) => x.l.id + ' ej.' + x.i).join(', '));
console.log(`Soluciones probadas: ${sols}; códigos rotos rechazados: ${rotos}; cruces probados: ${cruzados}; casos sueltos: ${casos.length}.`);
console.log(`Soluciones que solo valen por texto (usan algo exclusivo de MySQL u otro motivo): ${porTextoSolamente.length}`);
porTextoSolamente.forEach((s) => console.log('   · ' + s));
console.log(fallos ? `\n${fallos} FALLOS` : '\nTODO BIEN');
process.exit(fallos ? 1 : 0);
