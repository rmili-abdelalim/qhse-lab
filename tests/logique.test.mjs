import * as L from '../js/logique.js';
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { niveau, nettoyer, celluleCsv, noter, tirer, priorite, residuel, ligneExport, COLONNES } from '../js/logique.js';
const lire = (n) => JSON.parse(readFileSync(new URL('../data/' + n, import.meta.url)));
test('seuils de la matrice', () => { assert.equal(niveau(1, 3)[0], 'faible'); assert.equal(niveau(2, 2)[0], 'modere'); assert.equal(niveau(4, 2)[0], 'eleve'); assert.equal(niveau(3, 4)[0], 'critique'); });
test('import : refuse un fichier étranger et filtre les valeurs', () => {
  assert.throws(() => nettoyer({}));
  const e = nettoyer({ version: 1, lus: ['1-1', '<x>'], examens: [{ note: 99, date: 'x' }], matrice: [{ g: 9, f: 1 }], tp: { __proto__: 1, tp9: {} }, theme: 'rose' });
  assert.deepEqual([e.lus, e.examens, e.matrice, e.tp, e.theme], [['1-1'], [], [], {}, null]);
});
test('CSV : pas de formule', () => assert.equal(celluleCsv('=1+1'), '"\'=1+1"'));
test('contenus : volumes attendus', () => {
  const ex = lire('m01/examen.json');
  assert.equal(lire('modules.json').length, 12); assert.equal(lire('m01/cours.json').length, 5); assert.equal(lire('m01/tp.json').length, 3); assert.equal(ex.length, 40);
  assert.ok(ex.every((q) => q.options.length === 4 && q.bonne >= 0 && q.bonne < 4 && q.explication));
  const t = tirer(ex);
  assert.equal(t.length, 20); assert.equal(new Set(t.map((q) => q.q)).size, 20);
  for (const q of t) { const o = ex.find((x) => x.q === q.q); assert.equal(q.options[q.bonne], o.options[o.bonne]); }
  for (let c = 1; c <= 5; c++) assert.equal(t.filter((q) => q.cours === '1-' + c).length, 4);
  assert.equal(noter(t, t.map((q) => q.bonne)), 20);
});

test('priorité : sécurité, puis gravité 4, puis note ; le résiduel ne la baisse pas', () => {
  assert.equal(priorite({ immediat: true })[0], 0); assert.equal(priorite({ g: 4, f: 1 })[0], 1);
  assert.equal(priorite({ g: 3, f: 4, maitrise: 'bonne' })[0], 2); assert.equal(residuel({ g: 3, f: 4, maitrise: 'bonne' }), 6); assert.equal(residuel({ g: 3, f: 4 }), null);
  assert.equal(ligneExport({ g: 2, f: 2 }).length, COLONNES.length);
});
test('import : garde les anciens risques et un danger immédiat non coté', () => {
  const e = nettoyer({ version: 1, matrice: [{ risque: 'a', g: 2, f: 3 }, { risque: 'b', immediat: true, maitrise: '__proto__' }, { risque: 'c' }] });
  assert.deepEqual(e.matrice.map((r) => [r.risque, r.g, r.maitrise]), [['a', 2, ''], ['b', null, '']]);
});
test('module 2 : volumes et tirage', () => {
  const ex = lire('m02/examen.json');
  assert.equal(lire('m02/cours.json').length, 5); assert.equal(lire('m02/tp.json').length, 3); assert.equal(ex.length, 40);
  assert.ok(ex.every((q) => q.options.length === 4 && new Set(q.options).size === 4 && q.explication));
  assert.equal(tirer(ex).length, 20); assert.equal(lire('m02/epreuve.json').criteres.reduce((n, c) => n + c.points, 0), 20);
});
test('module 4 : volumes', () => {
  const ex = lire('m04/examen.json');
  assert.equal(lire('m04/cours.json').length, 5); assert.equal(lire('m04/tp.json').length, 3); assert.equal(ex.length, 40);
  assert.ok(ex.every((q) => new Set(q.options).size === 4)); assert.equal(lire('m04/epreuve.json').criteres.reduce((n, c) => n + c.points, 0), 20);
  assert.ok(lire('m04/tp.json').every((t) => t.tableaux.length && t.tableaux.every((x) => x.lignes.every((l) => l.length === x.tete.length))));
});
test('module 3 : volumes, atelier DUERP et sauvegarde', async () => {
  const L = await import('../js/logique.js'); const D = await import('../js/duerp-donnees.js');
  const ex = lire('m03/examen.json');
  assert.equal(lire('m03/cours.json').length, 5); assert.equal(lire('m03/tp.json').length, 3); assert.equal(ex.length, 40);
  assert.ok(ex.every((q) => new Set(q.options).size === 4)); assert.equal(lire('m03/epreuve.json').criteres.reduce((n, c) => n + c.points, 0), 20);
  const e = L.nettoyer({ ...L.vide(), duerp: D.EXEMPLE });
  assert.deepEqual(e.duerp, D.EXEMPLE);
  assert.equal(L.nettoyer({ ...L.vide(), duerp: [{ ...D.EXEMPLE[0], cout: -5 }] }).duerp[0].cout, null);
  assert.deepEqual(L.nettoyer({ version: 1 }).duerp, []);
  assert.equal(L.programme(e.duerp)[0].immediat, true);
});
test('module 6 : échéances, scénarios et sauvegarde', () => {
  const v = (mois, jours = 0) => ({ mois, jours });
  assert.equal(L.prochaine('2027-01-12', v(0, 7)), '2027-01-19');
  assert.equal(L.prochaine('2028-02-29', v(12)), '2029-02-28');
  assert.equal(L.prochaine('2026-08-31', v(6)), '2027-02-28');
  assert.equal(L.prochaine('2026-02-30', v(12)), '');
  assert.equal(L.etatEcheance('2027-01-31', '2027-02-01')[0], 'retard');
  assert.equal(L.etatEcheance('2027-02-01', '2027-02-01')[0], 'bientot');
  assert.equal(L.etatEcheance('2027-03-03', '2027-02-01')[0], 'bientot');
  assert.equal(L.etatEcheance('2027-03-04', '2027-02-01')[0], 'ajour');
  assert.equal(L.etatEcheance('', '2027-02-01')[0], 'sans');
  const e = L.nettoyer({ version: 1, verifs: { ref: 'x', dates: { secours: '2026-01-01', pirate: '2026-01-01', exercice: '<b>' } }, scenarios: { panne: [0, 9, 'a', 2], autre: [1] } });
  assert.deepEqual(e.verifs, { ref: '', dates: { secours: '2026-01-01' } });
  assert.deepEqual(e.scenarios, { panne: [0, 2] });
  assert.deepEqual(L.nettoyer({ version: 1 }).verifs, { ref: '', dates: {} });
});

test('les TP du module 6 sont conservés à l’import', () => {
  const e = L.nettoyer({ version: 1, tp: { m6tp7: { reponse: 'x', coche: [0], corrige: true } } });
  assert.equal(e.tp.m6tp7.reponse, 'x');
});
