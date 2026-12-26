// Atelier DUERP : immeuble tertiaire fictif. Aucun calcul ne garantit une conformité.
import { el, annoncer, telecharger } from './ui.js';
import { etat, sauver, journal } from './store.js';
import { niveau, celluleCsv, MAITRISE, COLONNES, ligneExport, brute, residuel, priorite, trier, COLONNES_PROGRAMME, ligneProgramme, programme } from './logique.js';
import { UNITES, EXEMPLE } from './duerp-donnees.js';

const euros = (n) => n.toLocaleString('fr-FR') + ' €';
const jour = (d) => (d ? d.split('-').reverse().join('/') : '');

export function vueDuerp() {
  let modifie = null;
  const champ = (id, max, type = 'text') => el('input', { id: 'd-' + id, maxlength: max, type });
  const choix = (id, options) => el('select', { id: 'd-' + id }, options.map(([v, t]) => el('option', { value: v }, t)));
  const unite = choix('unite', [['', 'Choisis une unité'], ...Object.keys(UNITES).map((u) => [u, u]), ['Autre', 'Autre unité']]);
  const propose = choix('propose', [['', 'Choisis d\'abord une unité']]);
  const risque = champ('risque', 300), personnes = champ('personnes', 200), justif = champ('justif', 300), existant = champ('existant', 300);
  const gravite = choix('g', [['', 'Gravité ?'], ['1', '1, soins légers'], ['2', '2, arrêt court'], ['3', '3, séquelles'], ['4', '4, décès ou invalidité']]);
  const frequence = choix('f', [['', 'Fréquence ?'], ['1', '1, rare'], ['2', '2, quelques fois par an'], ['3', '3, chaque semaine'], ['4', '4, chaque jour']]);
  const maitrise = choix('maitrise', Object.entries(MAITRISE).map(([v, [n]]) => [v, n]));
  const immediat = el('input', { type: 'checkbox', id: 'd-immediat', onchange: () => noter() });
  const mesure = champ('mesure', 300), conditions = champ('conditions', 300), resp = champ('resp', 100), echeance = champ('echeance', 10, 'date');
  const cout = el('input', { id: 'd-cout', type: 'number', min: '0', max: '10000000', step: '1', inputmode: 'numeric' }), indicateur = champ('indicateur', 300);
  const budget = el('input', { id: 'd-budget', type: 'number', min: '0', step: '1', inputmode: 'numeric', oninput: () => dessiner() });
  const retour = el('p', { role: 'status', id: 'd-note' });
  const erreurBudget = el('p', { class: 'ko', role: 'alert', id: 'd-erreur-budget' });
  const valider = el('button', { type: 'button', class: 'plein', onclick: () => ajouter() }, 'Ajouter au document unique');
  const zoneDu = el('div', { id: 'd-document' }), zonePa = el('div', { id: 'd-programme' });
  const champs = [risque, personnes, justif, existant, gravite, frequence, maitrise, mesure, conditions, resp, echeance, cout, indicateur];

  const lire = () => ({ g: Number(gravite.value) || null, f: Number(frequence.value) || null, maitrise: maitrise.value, immediat: immediat.checked });
  function noter() {
    const r = lire();
    retour.textContent = (r.immediat ? 'Agis d\'abord : arrête, isole ou interdis, puis alerte. ' : '') +
      (r.g && r.f ? `Note ${brute(r)}, ${niveau(r.g, r.f)[1]}. Priorité ${priorite(r)[1]}.` + (residuel(r) ? ` Résiduel pédagogique ${residuel(r)}.` : '') : 'Choisis une gravité et une fréquence.');
  }
  gravite.addEventListener('change', noter); frequence.addEventListener('change', noter); maitrise.addEventListener('change', noter);
  const reflexe = el('p', { class: 'note', role: 'status', id: 'd-reflexe' });
  const situations = () => {
    reflexe.textContent = '';
    const l = UNITES[unite.value] || [];
    propose.replaceChildren(el('option', { value: '' }, l.length ? 'Choisis une situation ou écris la tienne' : 'Écris ta situation'), ...l.map((s, i) => el('option', { value: String(i) }, s[0])));
  };
  unite.addEventListener('change', situations);
  propose.addEventListener('change', () => {
    const s = UNITES[unite.value]?.[Number(propose.value)];
    if (propose.value !== '' && s) { risque.value = s[1]; personnes.value = s[2]; }
    reflexe.textContent = propose.value !== '' && s && s[3] ? 'Premier réflexe : ' + s[3] : '';
  });
  const reinitialiser = () => { champs.forEach((c) => (c.value = '')); immediat.checked = false; propose.value = ''; reflexe.textContent = ''; modifie = null; valider.textContent = 'Ajouter au document unique'; noter(); };

  function ajouter() {
    const v = (c) => c.value.trim();
    const r = lire();
    const manque = (c, m) => { annoncer(m); c.focus(); };
    if (!unite.value) return manque(unite, 'Choisis une unité de travail.');
    if (!v(risque)) return manque(risque, 'Écris le risque : source, exposition, conséquence.');
    if (!r.immediat && !(r.g && r.f)) return manque(gravite, 'Choisis la gravité et la fréquence.');
    if (r.g && r.f && !v(justif)) return manque(justif, 'Justifie la cotation avec un fait.');
    if (r.immediat && !v(mesure)) return manque(mesure, 'Écris la mesure de mise en sécurité.');
    if (cout.value !== '' && !(Number.isInteger(Number(cout.value)) && Number(cout.value) >= 0 && Number(cout.value) <= 10000000)) return manque(cout, 'Le coût est un nombre entier d\'euros, de 0 à 10 000 000.');
    if (modifie === null && etat.duerp.length >= 100) return annoncer('Le document contient 100 risques. Retires-en un.');
    const ligne = { unite: unite.value, risque: v(risque), personnes: v(personnes), g: r.g && r.f ? r.g : null, f: r.g && r.f ? r.f : null, justif: v(justif), existant: v(existant),
      maitrise: r.maitrise, mesure: v(mesure), conditions: v(conditions), resp: v(resp), echeance: echeance.value, cout: cout.value === '' ? null : Number(cout.value), indicateur: v(indicateur), immediat: r.immediat };
    const i = etat.duerp.indexOf(modifie);
    if (i >= 0) etat.duerp[i] = ligne; else etat.duerp.push(ligne);
    sauver(); journal(i >= 0 ? 'DUERP : risque modifié' : 'DUERP : risque ajouté'); reinitialiser(); dessiner(); annoncer('Document unique mis à jour.');
  }
  function modifier(r) {
    modifie = r; unite.value = Object.hasOwn(UNITES, r.unite) ? r.unite : 'Autre'; situations();
    for (const [c, k] of [[risque, 'risque'], [personnes, 'personnes'], [justif, 'justif'], [existant, 'existant'], [maitrise, 'maitrise'], [mesure, 'mesure'], [conditions, 'conditions'], [resp, 'resp'], [echeance, 'echeance'], [indicateur, 'indicateur']]) c.value = r[k] || '';
    gravite.value = r.g ? String(r.g) : ''; frequence.value = r.f ? String(r.f) : ''; cout.value = r.cout ?? ''; immediat.checked = r.immediat;
    valider.textContent = 'Enregistrer la modification'; noter(); risque.focus();
  }

  function dessiner() {
    const invalide = budget.validity.badInput || (budget.value !== '' && !(Number.isFinite(Number(budget.value)) && Number(budget.value) >= 0));
    budget.setAttribute('aria-invalid', String(invalide));
    erreurBudget.textContent = invalide ? 'Budget refusé : saisis un montant positif ou nul, en chiffres.' : '';
    if (!etat.duerp.length) {
      zoneDu.replaceChildren(el('p', { class: 'note' }, 'Ton document unique est vide.'), el('button', { type: 'button', class: 'sans-impression', onclick: () => { etat.duerp = EXEMPLE.map((x) => ({ ...x })); sauver(); dessiner(); annoncer('Exemple fictif chargé.'); } }, 'Charger un exemple rempli'));
      zonePa.replaceChildren(el('p', { class: 'note' }, 'Le programme se construit à partir des actions saisies.'));
      return;
    }
    const tri = trier(etat.duerp);
    const info = (nom, v) => v && el('div', {}, el('b', {}, nom + ' : '), v);
    const unites = [...new Set(tri.map((r) => r.unite))];
    zoneDu.replaceChildren(el('p', {}, `${tri.length} risque(s), ${unites.length} unité(s) de travail.`), ...unites.map((u) => el('div', {}, el('h3', {}, u),
      el('ul', { class: 'registre' }, tri.filter((r) => r.unite === u).map((r) => el('li', { class: 'ligne' },
        el('div', { class: 'marge' }, brute(r) ? String(brute(r)) : '!'),
        el('div', { class: 'corps' }, el('div', { class: r.immediat ? 'ko' : 'note' }, `Priorité ${priorite(r)[1]}`), el('strong', {}, r.risque),
          info('Personnes exposées', r.personnes), info('Cotation', r.g ? `gravité ${r.g}, fréquence ${r.f}, ${niveau(r.g, r.f)[1]}` : 'à faire après la mise en sécurité'),
          info('Justification', r.justif), info('Existant', r.existant), info('Action', r.mesure || 'à définir'),
          el('div', { class: 'actions sans-impression' }, el('button', { type: 'button', onclick: () => modifier(r) }, 'Modifier'),
            el('button', { type: 'button', onclick: () => { if (modifie === r) reinitialiser(); etat.duerp.splice(etat.duerp.indexOf(r), 1); sauver(); dessiner(); } }, 'Retirer')))))))));
    const prog = programme(etat.duerp);
    const total = prog.reduce((n, r) => n + (r.cout || 0), 0);
    const b = budget.value === '' || invalide ? null : Number(budget.value);
    const sansCout = prog.filter((r) => r.cout === null).length;
    zonePa.replaceChildren(...[
      el('p', {}, `${prog.length} mesure(s). Coût estimé : ${euros(total)}${sansCout ? `, ${sansCout} sans coût` : ''}.`),
      b !== null && el('p', { class: total > b ? 'ko' : 'ok', role: 'status' }, total > b ? `Dépassement de ${euros(total - b)} : arbitre et écris ce qui protège en attendant.` : `Reste ${euros(b - total)} sur le budget.`),
      prog.length ? el('div', { class: 'table' }, el('table', {}, el('caption', {}, 'Programme classé par priorité'),
        el('thead', {}, el('tr', {}, ['Risque et priorité', 'Mesure et conditions', 'Coût', 'Responsable et échéance', 'Indicateur de résultat'].map((t) => el('th', { scope: 'col' }, t)))),
        el('tbody', {}, prog.map((r) => el('tr', {}, el('td', {}, r.risque, el('br'), el('span', { class: 'note' }, priorite(r)[1])), el('td', {}, r.mesure, r.conditions && [el('br'), el('span', { class: 'note' }, r.conditions)]),
          el('td', {}, r.cout === null ? 'à estimer' : euros(r.cout)), el('td', {}, [r.resp || 'à désigner', jour(r.echeance) || 'à dater'].join(', ')), el('td', {}, r.indicateur || 'à définir')))))) : el('p', { class: 'note' }, 'Ajoute une action à au moins un risque.')].filter(Boolean));
  }
  const csv = (nom, lignes) => telecharger(nom, '\ufeff' + lignes.map((x) => x.map(celluleCsv).join(';')).join('\r\n'), 'text/csv');
  let confirmation = false;
  const vider = el('button', { type: 'button', onclick: () => {
    if (!confirmation) { confirmation = true; vider.textContent = 'Confirmer : tout effacer'; return; }
    confirmation = false; vider.textContent = 'Vider le document'; etat.duerp = []; sauver(); reinitialiser(); dessiner();
  } }, 'Vider le document');
  const label = (texte, c) => el('label', { class: 'champ', for: c.id }, texte, c);
  noter(); dessiner();
  return [
    el('p', { class: 'sans-impression' }, el('a', { href: '#/module/3' }, 'Retour au module 3')),
    el('h1', {}, 'Atelier DUERP : immeuble tertiaire'),
    el('p', {}, 'Tertiaire du Canal, société fictive de 62 salariés. Ne saisis aucune donnée d\'un vrai lieu de travail, aucun nom, aucune information de santé.'),
    el('div', { class: 'feuillet sans-impression' },
      el('h2', {}, '1. La situation'), label('Unité de travail', unite), label('Situations proposées', propose), reflexe, label('Risque : source, exposition, conséquence', risque), label('Personnes exposées', personnes),
      el('h2', {}, '2. La cotation'), el('label', { class: 'choix' }, immediat, 'Mise en sécurité immédiate nécessaire'),
      label('Gravité', gravite), label('Fréquence d\'exposition', frequence), label('Justification (un fait)', justif), label('Mesures existantes', existant), label('Maîtrise (convention pédagogique)', maitrise), retour,
      el('h2', {}, '3. L\'action'), label('Mesure', mesure), label('Conditions d\'exécution', conditions), label('Responsable (fonction)', resp), label('Échéance', echeance), label('Coût estimé fictif, en euros', cout), label('Indicateur de résultat', indicateur),
      el('div', { class: 'actions' }, valider, el('button', { type: 'button', onclick: reinitialiser }, 'Effacer la saisie'))),
    el('h2', {}, 'Mon document unique'), zoneDu,
    el('h2', {}, 'Programme de prévention (PAPRIPACT)'), el('p', { class: 'note' }, 'À partir de 50 salariés, programme annuel avec mesures, conditions, coûts, indicateurs, ressources et calendrier (article L4121-3-1). Complète les ressources dans le modèle tableur.'),
    label('Budget fictif en euros (facultatif)', budget), erreurBudget, zonePa,
    el('div', { class: 'actions' },
      el('button', { type: 'button', onclick: () => csv('qhse-lab-duerp.csv', [COLONNES, ...trier(etat.duerp).map(ligneExport)]) }, 'Exporter le DUERP (CSV)'),
      el('button', { type: 'button', onclick: () => csv('qhse-lab-papripact.csv', [COLONNES_PROGRAMME, ...programme(etat.duerp).map(ligneProgramme)]) }, 'Exporter le programme (CSV)'),
      el('a', { class: 'bouton', href: 'modeles/duerp.xlsx', download: true }, 'Modèle tableur (XLSX)'),
      el('button', { type: 'button', onclick: () => window.print() }, 'Imprimer ou PDF'), vider),
    el('p', { class: 'note' }, 'Exercice pédagogique. Il ne garantit aucune conformité réglementaire.')
  ];
}
