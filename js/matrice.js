import { el, annoncer, telecharger } from './ui.js';
import { etat, sauver, journal } from './store.js';
import { niveau, celluleCsv, MAITRISE, COLONNES, ligneExport, brute, residuel, priorite, trier } from './logique.js';

const SITUATIONS = [
  { t: 'Un carton bloque en partie une issue de secours au 2e étage.', g: [3, 4], pourquoi: 'En cas d\'évacuation, les conséquences peuvent être graves, même si l\'incendie est rare. Dégage d\'abord l\'issue, puis cote.' },
  { t: 'Une rallonge traverse un passage emprunté toute la journée.', g: [2, 3], pourquoi: 'Une chute de plain-pied entraîne le plus souvent un arrêt, parfois des séquelles. La fréquence de passage est élevée.' },
  { t: 'Un écran est placé face à une fenêtre sans store.', g: [1, 2], pourquoi: 'La gêne est réelle et quotidienne, avec une gravité limitée.' }
];

export function vueMatrice() {
  let choix = null, situation = 0;
  const champ = (id, max, type = 'text') => el('input', { id, maxlength: max, type });
  const unite = champ('unite', 100), risque = champ('risque', 300), personnes = champ('personnes', 200), justif = champ('justif', 300);
  const existant = champ('existant', 300), mesure = champ('mesure', 300), resp = champ('resp', 100), echeance = champ('echeance', 10, 'date');
  const maitrise = el('select', { id: 'maitrise' }, Object.entries(MAITRISE).map(([v, [nom]]) => el('option', { value: v }, nom)));
  const immediat = el('input', { type: 'checkbox', id: 'immediat', onchange: () => { alerte.hidden = !immediat.checked; } });
  const alerte = el('p', { class: 'ko', role: 'alert' }, 'Agis maintenant : arrête ou isole, alerte la personne qui peut agir. N\'attends ni la note ni le budget. Le registre vient après.');
  alerte.hidden = true;
  const retour = el('p', { role: 'status', id: 'retour' }, 'Choisis une case : gravité vers le haut, fréquence vers la droite.');
  const enonce = el('p', { id: 'enonce' }, SITUATIONS[0].t);
  const registre = el('div');
  const cases = [];
  for (let g = 4; g >= 1; g--) for (let f = 1; f <= 4; f++) {
    const [cls, nom] = niveau(g, f);
    const b = el('button', { type: 'button', class: 'n-' + cls, 'aria-pressed': 'false', 'aria-label': `Gravité ${g}, fréquence ${f}, ${nom}`, onclick: () => {
      choix = { g, f }; cases.forEach((c) => c.setAttribute('aria-pressed', String(c === b)));
      const s = SITUATIONS[situation];
      retour.textContent = `Gravité ${g} × fréquence ${f} = ${g * f}, ${nom}. ` + (s.g.includes(g) ? 'Gravité cohérente. ' : 'Revois la gravité. ') + s.pourquoi + (g === 4 ? ' Gravité 4 : à examiner en premier, quelle que soit la note.' : '');
    } }, el('b', {}, String(g * f)), nom);
    cases.push(b);
  }
  const reinitialiser = () => {
    for (const c of [unite, risque, personnes, justif, existant, mesure, resp, echeance, maitrise]) c.value = '';
    immediat.checked = false; alerte.hidden = true; choix = null;
    cases.forEach((c) => c.setAttribute('aria-pressed', 'false')); retour.textContent = 'Choisis une case : gravité vers le haut, fréquence vers la droite.';
  };
  function dessiner() {
    if (!etat.matrice.length) { registre.replaceChildren(el('p', { class: 'note' }, 'Aucun risque enregistré.')); return; }
    const info = (nom, v) => v && el('div', {}, el('b', {}, nom + ' : '), v);
    registre.replaceChildren(el('ul', { class: 'registre' }, trier(etat.matrice).map((r) => el('li', { class: 'ligne' },
      el('div', { class: 'marge' }, brute(r) ? String(brute(r)) : '!'),
      el('div', { class: 'corps' }, el('div', { class: r.immediat ? 'ko' : 'note' }, `Priorité ${priorite(r)[1]}`), el('strong', {}, r.risque),
        info('Unité de travail', r.unite), info('Personnes exposées', r.personnes),
        info('Cotation', r.g ? `${niveau(r.g, r.f)[1]} (gravité ${r.g}, fréquence ${r.f})` : 'à faire après la mise en sécurité'),
        info('Justification', r.justif), info('Existant', r.existant),
        info('Résiduel', residuel(r) ? `${residuel(r)} (maîtrise ${MAITRISE[r.maitrise][0].toLowerCase()}, convention pédagogique)` : ''),
        info('Action', r.mesure || 'à définir'), info('Responsable', r.resp), info('Échéance', r.echeance && r.echeance.split('-').reverse().join('/')),
        el('button', { type: 'button', class: 'sans-impression', onclick: () => { etat.matrice.splice(etat.matrice.indexOf(r), 1); sauver(); dessiner(); } }, 'Retirer'))))));
  }
  const ajouter = () => {
    const v = (c) => c.value.trim();
    if (!v(risque)) { annoncer('Écris d\'abord le risque : source, exposition, conséquence.'); risque.focus(); return; }
    if (!choix && !immediat.checked) { annoncer('Choisis d\'abord une case de la matrice.'); return; }
    if (choix && !v(justif)) { annoncer('Justifie la gravité et la fréquence en une ligne.'); justif.focus(); return; }
    if (immediat.checked && !v(mesure)) { annoncer('Écris la mesure de mise en sécurité.'); mesure.focus(); return; }
    if (etat.matrice.length >= 100) { annoncer('Le registre contient 100 risques. Retires-en un.'); return; }
    etat.matrice.push({ unite: v(unite), risque: v(risque), personnes: v(personnes), g: choix?.g ?? null, f: choix?.f ?? null, justif: v(justif), existant: v(existant),
      maitrise: maitrise.value, mesure: v(mesure), resp: v(resp), echeance: echeance.value, immediat: immediat.checked });
    sauver(); journal('Risque ajouté à la matrice'); reinitialiser(); dessiner(); annoncer('Risque ajouté. Cotation réinitialisée.');
  };
  const exporter = () => {
    const l = [COLONNES, ...trier(etat.matrice).map(ligneExport)];
    telecharger('qhse-lab-registre-risques.csv', '\ufeff' + l.map((x) => x.map(celluleCsv).join(';')).join('\r\n'), 'text/csv');
  };
  dessiner();
  return [
    el('h1', {}, 'Matrice des risques'),
    el('p', {}, 'Exercice pédagogique sur un site fictif. N\'y saisis aucune donnée d\'un vrai lieu de travail.'),
    el('div', { class: 'feuillet exemple sans-impression' }, enonce, el('button', { type: 'button', onclick: () => {
      situation = (situation + 1) % SITUATIONS.length; enonce.textContent = SITUATIONS[situation].t; reinitialiser();
    } }, 'Autre situation')),
    el('p', { class: 'ko' }, 'Danger immédiat ? Mets en sécurité avant toute cotation.'),
    el('label', { class: 'choix sans-impression' }, immediat, 'Cette situation exige une mise en sécurité immédiate'), alerte,
    el('div', { class: 'matrice', role: 'group', 'aria-label': 'Matrice 4 par 4' }, cases), retour,
    el('p', { class: 'note' }, 'Faible : 1 à 3. Modéré : 4 à 6. Élevé : 8 à 9. Critique : 12 à 16. Gravité 1 : soins légers ; 2 : arrêt court ; 3 : séquelles ; 4 : décès ou invalidité. Fréquence 1 : rare ; 2 : quelques fois par an ; 3 : chaque semaine ; 4 : chaque jour.'),
    el('p', {}, 'Ordre des priorités : mise en sécurité immédiate, puis gravité 4, puis la note brute. Le résiduel, calculé avec une convention de QHSE Lab (ni norme ni méthode officielle), informe sans faire descendre la priorité. ', el('a', { href: '#/cours/1-3' }, 'Lire les limites dans le cours 3')),
    el('h2', {}, 'Mon registre'),
    el('div', { class: 'sans-impression' },
      el('label', { class: 'champ', for: 'unite' }, 'Unité de travail', unite),
      el('label', { class: 'champ', for: 'risque' }, 'Risque (source, exposition, conséquence)', risque),
      el('label', { class: 'champ', for: 'personnes' }, 'Personnes exposées', personnes),
      el('label', { class: 'champ', for: 'justif' }, 'Justification de la cotation', justif),
      el('label', { class: 'champ', for: 'existant' }, 'Mesures existantes', existant),
      el('label', { class: 'champ', for: 'maitrise' }, 'Maîtrise (convention pédagogique, pas une norme)', maitrise),
      el('label', { class: 'champ', for: 'mesure' }, 'Action de prévention ou de mise en sécurité', mesure),
      el('label', { class: 'champ', for: 'resp' }, 'Responsable (fonction, pas de nom réel)', resp),
      el('label', { class: 'champ', for: 'echeance' }, 'Échéance de la mesure durable', echeance),
      el('div', { class: 'actions' }, el('button', { type: 'button', class: 'plein', onclick: ajouter }, 'Ajouter au registre'),
        el('button', { type: 'button', onclick: exporter }, 'Exporter en CSV'), el('button', { type: 'button', onclick: () => print() }, 'Imprimer ou PDF'),
        el('a', { href: 'modeles/registre-risques.xlsx', download: '', class: 'bouton' }, 'Modèle tableur (XLSX)'))),
    registre
  ];
}
