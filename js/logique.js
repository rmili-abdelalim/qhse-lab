// Fonctions pures, testées par tests/logique.test.mjs
export const niveau = (g, f) => { const s = g * f; return s >= 12 ? ['critique', 'Critique'] : s >= 8 ? ['eleve', 'Élevé'] : s >= 4 ? ['modere', 'Modéré'] : ['faible', 'Faible']; };
// Maîtrise : convention pédagogique QHSE Lab, ni norme ni méthode officielle.
export const MAITRISE = { '': ['Non évaluée', null], faible: ['Faible', 1], partielle: ['Partielle', 0.75], bonne: ['Bonne', 0.5] };
export const brute = (r) => (r.g && r.f ? r.g * r.f : null);
export const residuel = (r) => { const n = brute(r), k = MAITRISE[r.maitrise || ''][1]; return n && k ? Math.round(n * k * 100) / 100 : null; };
// Le résiduel ne fait jamais descendre la priorité.
export function priorite(r) {
  if (r.immediat) return [0, '0. Mise en sécurité immédiate'];
  if (r.g === 4) return [1, '1. Gravité 4'];
  const s = brute(r);
  return s >= 12 ? [2, '2. Critique'] : s >= 8 ? [3, '3. Élevé'] : s >= 4 ? [4, '4. Modéré'] : [5, '5. Faible'];
}
export const trier = (l) => [...l].sort((a, b) => priorite(a)[0] - priorite(b)[0] || (brute(b) || 0) - (brute(a) || 0));
export const COLONNES = ['Unité de travail', 'Risque (source, exposition, conséquence)', 'Personnes exposées', 'Mise en sécurité immédiate', 'Gravité', 'Fréquence', 'Note brute', 'Justification', 'Mesures existantes', 'Maîtrise (convention)', 'Risque résiduel (convention)', 'Action', 'Responsable', 'Échéance', 'Priorité'];
export const ligneExport = (r) => [r.unite, r.risque, r.personnes, r.immediat ? 'oui' : 'non', r.g ?? '', r.f ?? '', brute(r) ?? '', r.justif, r.existant, MAITRISE[r.maitrise || ''][0], residuel(r) ?? '', r.mesure, r.resp, r.echeance, priorite(r)[1]].map((v) => v ?? '');
export const programme = (l) => trier(l.filter((r) => r.mesure));
export const COLONNES_PROGRAMME = ['Unité de travail', 'Risque', 'Priorité', 'Mesure', 'Conditions d\'exécution', 'Coût estimé (euros)', 'Responsable', 'Échéance', 'Indicateur de résultat'];
export const ligneProgramme = (r) => [r.unite, r.risque, priorite(r)[1], r.mesure, r.conditions, r.cout ?? '', r.resp, r.echeance, r.indicateur].map((v) => v ?? '');
export const vide = () => ({ version: 1, lus: [], dernier: null, tp: {}, examens: [], epreuve: { reponse: '', coche: [], corrige: false }, epreuves: {}, matrice: [], duerp: [], verifs: { ref: '', dates: {} }, scenarios: {}, journal: [], theme: null });
const texte = (v, max) => (typeof v === 'string' ? v.slice(0, max) : '');
const entier = (v, min, max) => Number.isInteger(v) && v >= min && v <= max;
const liste = (v, max) => (Array.isArray(v) ? v.slice(-max) : []);
const dateOk = (v) => typeof v === 'string' && !Number.isNaN(Date.parse(v));
// Reconstruit un état propre à partir de données non fiables (fichier importé ou stockage abîmé).
export function nettoyer(d) {
  if (!d || typeof d !== 'object' || d.version !== 1) throw new Error('Ce fichier n\'est pas une sauvegarde QHSE Lab.');
  const e = vide();
  e.lus = [...new Set(liste(d.lus, 100).filter((x) => /^\d{1,2}-[1-5]$/.test(x)))];
  e.dernier = /^\d{1,2}-[1-5]$/.test(d.dernier) ? d.dernier : null;
  e.theme = ['jour', 'nuit'].includes(d.theme) ? d.theme : null;
  const ids = ['tp1', 'tp2', 'tp3'];
  for (let m = 2; m <= 12; m++) for (let n = 1; n <= 7; n++) ids.push(`m${m}tp${n}`);
  for (const k of ids) {
    const t = d.tp && d.tp[k];
    if (t) e.tp[k] = { reponse: texte(t.reponse, 10000), coche: liste(t.coche, 10).filter((i) => entier(i, 0, 9)), corrige: t.corrige === true };
  }
  e.examens = liste(d.examens, 50).filter((x) => x && entier(x.note, 0, 20) && dateOk(x.date)).map((x) => ({ note: x.note, date: x.date, ...(entier(x.module, 2, 12) ? { module: x.module } : {}) }));
  const propre = (x) => ({ reponse: texte(x.reponse, 20000), coche: [...new Set(liste(x.coche, 30).filter((i) => entier(i, 0, 29)))], corrige: x.corrige === true });
  if (d.epreuve) e.epreuve = propre(d.epreuve);
  for (let m = 2; m <= 12; m++) if (d.epreuves && d.epreuves[m]) e.epreuves[m] = propre(d.epreuves[m]);
  const note = (x) => entier(x.g, 1, 4) && entier(x.f, 1, 4);
  e.matrice = liste(d.matrice, 100).filter((x) => x && (note(x) || x.immediat === true)).map((x) => ({
    unite: texte(x.unite, 100), risque: texte(x.risque, 300), personnes: texte(x.personnes, 200), g: note(x) ? x.g : null, f: note(x) ? x.f : null,
    justif: texte(x.justif, 300), existant: texte(x.existant, 300), maitrise: Object.hasOwn(MAITRISE, x.maitrise) ? x.maitrise : '',
    mesure: texte(x.mesure, 300), resp: texte(x.resp, 100), echeance: /^\d{4}-\d{2}-\d{2}$/.test(x.echeance) ? x.echeance : '', immediat: x.immediat === true }));
  e.duerp = liste(d.duerp, 100).filter((x) => x && (note(x) || x.immediat === true)).map((x) => ({
    unite: texte(x.unite, 100), risque: texte(x.risque, 300), personnes: texte(x.personnes, 200), g: note(x) ? x.g : null, f: note(x) ? x.f : null,
    justif: texte(x.justif, 300), existant: texte(x.existant, 300), maitrise: Object.hasOwn(MAITRISE, x.maitrise) ? x.maitrise : '',
    mesure: texte(x.mesure, 300), conditions: texte(x.conditions, 300), resp: texte(x.resp, 100), echeance: /^\d{4}-\d{2}-\d{2}$/.test(x.echeance) ? x.echeance : '',
    cout: entier(x.cout, 0, 10000000) ? x.cout : null, indicateur: texte(x.indicateur, 300), immediat: x.immediat === true }));
  const vf = d.verifs || {};
  e.verifs = { ref: jourValide(vf.ref) ? vf.ref : '', dates: Object.fromEntries(VERIFS.filter((v) => jourValide(vf.dates?.[v.id])).map((v) => [v.id, vf.dates[v.id]])) };
  for (const k of ['panne', 'crise', 'commission', 'ecart', 'audit', 'accident', 'intervention', 'deversement', 'dechets', 'entretien', 'constats', 'tableau', 'changement', 'assistant', 'relance']) {
    const c = d.scenarios?.[k];
    if (Array.isArray(c)) e.scenarios[k] = c.slice(0, 10).filter((i) => entier(i, 0, 2));
  }
  e.journal = liste(d.journal, 100).filter((x) => x && dateOk(x.date)).map((x) => ({ date: x.date, texte: texte(x.texte, 200) }));
  return e;
}
// Neutralise les formules à l'ouverture dans un tableur.
export const celluleCsv = (v) => { let s = String(v); if (/^[=+\-@\t\r]/.test(s)) s = "'" + s; return '"' + s.replace(/"/g, '""') + '"'; };
export const sansAccents = (s) => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
export const noter = (questions, reponses) => questions.reduce((n, q, i) => n + (reponses[i] === q.bonne ? 1 : 0), 0);
// Tire n questions par cours et mélange les réponses, pour un examen différent à chaque essai.
export function melanger(t, alea = Math.random) { const a = [...t]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(alea() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
export function tirer(banque, n = 4, alea = Math.random) {
  const cours = [...new Set(banque.map((q) => q.cours))];
  return melanger(cours.flatMap((c) => melanger(banque.filter((q) => q.cours === c), alea).slice(0, n)), alea).map((q) => {
    const ordre = melanger(q.options.map((_, i) => i), alea);
    return { ...q, options: ordre.map((i) => q.options[i]), bonne: ordre.indexOf(q.bonne) };
  });
}

// Module 6 : repères de périodicité (ERP des quatre premières catégories, lieux de travail). À adapter au site.
export const VERIFS = [
  { id: 'ssi-semaine', nom: 'Essai de fonctionnement du SSI et des alimentations', texte: 'MS 69', jours: 7, mois: 0 },
  { id: 'secours', nom: 'Vérification annuelle des moyens de secours, dont SSI', texte: 'MS 73', jours: 0, mois: 12 },
  { id: 'ssi-3ans', nom: 'Vérification triennale SSI A ou B et sprinkleur', texte: 'MS 73', jours: 0, mois: 36 },
  { id: 'desenfumage', nom: 'Vérification annuelle du désenfumage', texte: 'DF 10', jours: 0, mois: 12 },
  { id: 'desenfumage-3ans', nom: 'Triennale désenfumage mécanique avec SSI A ou B', texte: 'DF 10', jours: 0, mois: 36 },
  { id: 'extincteurs', nom: 'Vérification annuelle des extincteurs', texte: 'MS 38', jours: 0, mois: 12 },
  { id: 'extincteurs-10ans', nom: 'Révision des extincteurs', texte: 'MS 38', jours: 0, mois: 120 },
  { id: 'exercice', nom: 'Essais et exercice d’évacuation, établissements soumis à la consigne', texte: 'R4227-37 et R4227-39', jours: 0, mois: 6 }];
const iso = (d) => d.toISOString().slice(0, 10);
export const jourValide = (s) => typeof s === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(s) && !Number.isNaN(Date.parse(s + 'T00:00:00Z')) && iso(new Date(s + 'T00:00:00Z')) === s;
export function prochaine(derniere, v) {
  if (!jourValide(derniere)) return '';
  const [a, m, j] = derniere.split('-').map(Number);
  if (!v.mois) return iso(new Date(Date.UTC(a, m - 1, j + v.jours)));
  const fin = new Date(Date.UTC(a, m - 1 + v.mois + 1, 0)).getUTCDate(); // dernier jour du mois visé
  return iso(new Date(Date.UTC(a, m - 1 + v.mois, Math.min(j, fin))));
}
export function etatEcheance(echeance, ref) {
  if (!echeance) return ['sans', 'Sans date'];
  if (echeance < ref) return ['retard', 'En retard'];
  return (Date.parse(echeance) - Date.parse(ref)) / 86400000 <= 30 ? ['bientot', 'Sous 30 jours'] : ['ajour', 'À jour'];
}
export const EXEMPLE_VERIFS = { ref: '2027-02-01', dates: { 'ssi-semaine': '2027-01-12', secours: '2025-12-15', 'ssi-3ans': '2025-03-03', desenfumage: '2026-02-20', exercice: '2026-06-10' } };
export function bilanScenario(s, choix) {
  const points = choix.reduce((n, c, i) => n + (s.etapes[i]?.choix[c]?.points ?? 0), 0);
  return { points, sur: s.etapes.length * 2, erreurs: choix.filter((c, i) => s.etapes[i]?.choix[c]?.points === 0).length };
}
