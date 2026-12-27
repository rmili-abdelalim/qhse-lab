// Module 6 : suivi des échéances et scénarios de décision. Données fictives, aucune garantie de conformité.
import { el, annoncer, telecharger } from './ui.js';
import { etat, sauver, journal } from './store.js';
import { VERIFS, EXEMPLE_VERIFS, prochaine, etatEcheance, jourValide, bilanScenario, celluleCsv } from './logique.js';

const jour = (d) => (d ? d.split('-').reverse().join('/') : '');
const aujourdhui = () => { const d = new Date(); return new Date(d - d.getTimezoneOffset() * 60000).toISOString().slice(0, 10); };
const csv = (nom, lignes) => telecharger(nom, '\ufeff' + lignes.map((l) => l.map(celluleCsv).join(';')).join('\r\n'), 'text/csv;charset=utf-8');
const retour = (n = 6) => el('p', { class: 'sans-impression' }, el('a', { href: '#/module/' + n }, 'Retour au module ' + n));
const court = (v) => (!v.mois ? `${v.jours} j` : v.mois === 12 ? '1 an' : v.mois % 12 ? `${v.mois} m.` : `${v.mois / 12} ans`);
const periode = (v) => (v.mois ? `${v.mois} mois` : `${v.jours} jours`);

export function vueVerifications() {
  const zone = el('div'), bilan = el('p', { role: 'status' });
  const ref = el('input', { type: 'date', id: 'v-ref', onchange: () => { etat.verifs.ref = jourValide(ref.value) ? ref.value : ''; sauver(); dessiner(); } });
  const dateRef = () => etat.verifs.ref || aujourdhui();
  const calcul = () => VERIFS.map((v) => { const derniere = etat.verifs.dates[v.id] || '', suite = prochaine(derniere, v); return { v, derniere, suite, statut: etatEcheance(suite, dateRef()) }; });
  const entrees = new Map(), sorties = new Map();
  const dessiner = () => {
    const l = calcul();
    for (const x of l) sorties.get(x.v.id).replaceChildren(el('b', { class: x.statut[0] === 'ajour' ? 'ok' : x.statut[0] === 'retard' ? 'ko' : 'note' }, x.statut[1]), x.suite ? `, prochaine le ${jour(x.suite)}` : '');
    const n = (k) => l.filter((x) => x.statut[0] === k).length;
    bilan.textContent = `Au ${jour(dateRef())} : ${n('retard')} en retard, ${n('bientot')} sous 30 jours, ${n('sans')} sans date, ${n('ajour')} à jour.`;
  };
  const charger = () => { ref.value = etat.verifs.ref; for (const [id, i] of entrees) i.value = etat.verifs.dates[id] || ''; dessiner(); };
  zone.append(el('ul', { class: 'registre' }, VERIFS.map((v) => {
    const i = el('input', { type: 'date', id: 'v-' + v.id, onchange: () => { if (jourValide(i.value)) etat.verifs.dates[v.id] = i.value; else delete etat.verifs.dates[v.id]; sauver(); dessiner(); } });
    const s = el('div'); entrees.set(v.id, i); sorties.set(v.id, s);
    return el('li', { class: 'ligne' }, el('div', { class: 'marge' }, court(v)), el('div', { class: 'corps' }, el('label', { class: 'champ', for: 'v-' + v.id }, `${v.nom} (${v.texte}), dernière date`, i), s));
  })));
  charger();
  const confirmer = el('div');
  return [retour(), el('h1', {}, 'Suivi des échéances'),
    el('p', {}, 'Saisis la dernière date de chaque vérification. La prochaine échéance et l\'alerte se calculent. Ce sont des repères : le type de bâtiment, sa catégorie et les prescriptions peuvent changer la liste.'),
    el('label', { class: 'champ', for: 'v-ref' }, 'Situation à la date du (vide : aujourd\'hui)', ref),
    bilan, zone,
    el('div', { class: 'actions sans-impression' },
      el('button', { type: 'button', onclick: () => confirmer.replaceChildren(el('div', { class: 'feuillet' }, el('p', {}, 'Remplacer les dates saisies par l\'exemple fictif du TP 1 ?'), el('div', { class: 'actions' },
        el('button', { type: 'button', class: 'plein', onclick: () => { etat.verifs = { ref: EXEMPLE_VERIFS.ref, dates: { ...EXEMPLE_VERIFS.dates } }; sauver(); journal('Exemple d\'échéances chargé'); charger(); confirmer.replaceChildren(); } }, 'Charger l\'exemple'),
        el('button', { type: 'button', onclick: () => confirmer.replaceChildren() }, 'Annuler')))) }, 'Charger l\'exemple fictif'),
      el('button', { type: 'button', onclick: () => { csv('suivi-verifications.csv', [['Équipement ou action', 'Texte', 'Périodicité', 'Dernière date', 'Prochaine échéance', `État au ${jour(dateRef())}`], ...calcul().map((x) => [x.v.nom, x.v.texte, periode(x.v), jour(x.derniere), jour(x.suite), x.statut[1]])]); journal('Échéancier exporté'); annoncer('Fichier CSV préparé.'); } }, 'Exporter en CSV'),
      el('button', { type: 'button', onclick: () => print() }, 'Imprimer ou PDF')),
    confirmer];
}

export function vueScenario(scenarios, id) {
  const n = ['ecart', 'audit'].includes(id) ? 7 : ['accident', 'intervention'].includes(id) ? 8 : ['deversement', 'dechets'].includes(id) ? 9 : ['entretien', 'constats'].includes(id) ? 10 : ['tableau', 'changement'].includes(id) ? 11 : ['assistant', 'relance'].includes(id) ? 12 : 6;
  const s = scenarios.find((x) => x.id === id);
  if (!s) return null;
  const zone = el('div');
  const dessiner = (nouveau) => {
    const faits = (etat.scenarios[s.id] || []).slice(0, s.etapes.length);
    const passe = faits.map((c, i) => { const e = s.etapes[i], x = e.choix[c];
      return el('li', { class: 'ligne' }, el('div', { class: 'marge' }, e.heure), el('div', { class: 'corps' }, el('p', {}, e.situation), el('p', {}, el('b', {}, 'Décision : '), x.texte), el('p', { class: x.points === 2 ? 'ok' : x.points ? 'note' : 'ko' }, (x.points === 2 ? 'Juste. ' : x.points ? 'Discutable. ' : 'Erreur. ') + x.retour))); });
    const e = s.etapes[faits.length];
    let suite;
    if (e) {
      // Ordre d'affichage décalé à chaque étape : la bonne réponse n'est pas toujours la première.
      const ordre = e.choix.map((_, i) => (i + faits.length + s.id.length) % e.choix.length);
      suite = el('div', { class: 'feuillet', tabindex: '-1' }, el('h2', {}, `${e.heure}, étape ${faits.length + 1} sur ${s.etapes.length}`), el('p', {}, e.situation),
        el('div', { class: 'actions' }, ordre.map((i) => el('button', { type: 'button', onclick: () => {
          etat.scenarios[s.id] = [...faits, i]; sauver();
          if (faits.length + 1 === s.etapes.length) journal('Scénario terminé : ' + s.titre);
          dessiner(true);
        } }, e.choix[i].texte))));
    } else {
      const b = bilanScenario(s, faits);
      suite = el('div', { class: 'feuillet', tabindex: '-1' }, el('h2', {}, `Bilan : ${b.points} sur ${b.sur}`),
        el('p', { class: b.erreurs ? 'ko' : 'ok' }, b.erreurs ? `${b.erreurs} décision(s) dangereuse(s) ou fausse(s) : relis les retours et recommence.` : 'Aucune décision dangereuse.'),
        el('div', { class: 'actions sans-impression' },
          el('button', { type: 'button', class: 'plein', onclick: () => csv(`main-courante-${s.id}.csv`, [['Heure', 'Situation', 'Décision', 'Retour'], ...faits.map((c, i) => [s.etapes[i].heure, s.etapes[i].situation, s.etapes[i].choix[c].texte, s.etapes[i].choix[c].retour])]) }, 'Exporter la main courante (CSV)'),
          el('button', { type: 'button', onclick: () => print() }, 'Imprimer ou PDF')));
    }
    zone.replaceChildren(...[passe.length && el('h2', {}, 'Main courante'), passe.length && el('ul', { class: 'registre' }, passe), suite,
      faits.length && el('p', { class: 'sans-impression' }, el('button', { type: 'button', onclick: () => { delete etat.scenarios[s.id]; sauver(); dessiner(true); } }, 'Recommencer'))].filter(Boolean));
    if (nouveau) zone.querySelector('.feuillet').focus();
  };
  dessiner();
  return [retour(n), el('h1', {}, s.titre), el('p', {}, s.contexte), zone];
}
