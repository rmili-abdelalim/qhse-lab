import { el, annoncer, telecharger, date } from './ui.js';
import { etat, sauver, journal, remplacer, persistant } from './store.js';
import { noter, sansAccents, nettoyer, tirer } from './logique.js';

const pdf = (label) => el('button', { type: 'button', onclick: () => print() }, label);
const ligne = (marge, ...corps) => el('li', { class: 'ligne' }, el('div', { class: 'marge' }, marge), el('div', { class: 'corps' }, corps));
const lien = (href, texte, cls) => el('a', { href, class: cls }, texte);
const telechargement = (href, texte) => el('a', { href, download: '', class: 'bouton' }, texte);
const num = (id) => Number(id.split('-')[0]);
const modTp = (id) => (id.startsWith('m') ? Number(id.slice(1).split('tp')[0]) : 1);
const rempli = (sim) => {
  if (sim === true) return etat.matrice.length;
  if (sim === '#/duerp') return etat.duerp.length;
  if (sim === '#/verifications') return Object.keys(etat.verifs.dates).length;
  return etat.scenarios[sim.split('/')[2]]?.length;
};
const retour = (n) => el('p', { class: 'sans-impression' }, lien('#/module/' + n, 'Retour au module ' + n));
const liste = (items) => el('ul', {}, items.map((i) => el('li', {}, i)));

const rail = (d) => el('div', { class: 'rail' }, d.modules.map((m) => {
  const a = el('a', { href: '#/module/' + m.n, class: etat.lus.filter((x) => num(x) === m.n).length === 5 ? 'seg fait' : 'seg', 'aria-label': `Module ${m.n}, ${m.titre}, ${m.heures} heures` }, String(m.n));
  a.style.flexGrow = m.heures; return a;
}));

export function accueil(d, rafraichir) {
  const reste = d.cours.find((c) => !etat.lus.includes(c.id));
  const cible = d.cours.find((c) => c.id === etat.dernier && !etat.lus.includes(c.id)) || reste;
  const meilleur = (n) => { const l = etat.examens.filter((e) => (e.module || 1) === n); return l.length ? Math.max(...l.map((e) => e.note)) : null; };
  const lus = (n) => etat.lus.filter((x) => num(x) === n).length;
  const suite = (n) => { const x = meilleur(n); return x === null ? '' : `, examen ${x} sur 20`; };
  const confirmation = el('div');
  const fichier = el('input', { type: 'file', accept: '.json,application/json', class: 'cache', id: 'fichier', onchange: async (ev) => {
    const f = ev.target.files[0]; if (!f) return;
    try {
      if (f.size > 1000000) throw new Error('Fichier trop lourd pour une sauvegarde.');
      const donnees = JSON.parse(await f.text());
      nettoyer(donnees);
      confirmation.replaceChildren(el('div', { class: 'feuillet exemple' }, el('p', {}, `Remplacer la progression actuelle par celle du fichier « ${f.name} » ?`),
        el('div', { class: 'actions' }, el('button', { type: 'button', class: 'plein', onclick: () => { remplacer(donnees); rafraichir(); annoncer('Sauvegarde importée.'); } }, 'Remplacer ma progression'),
          el('button', { type: 'button', onclick: () => confirmation.replaceChildren() }, 'Annuler'))));
    } catch (e) { annoncer(e instanceof SyntaxError ? 'Ce fichier est illisible. Choisis un export QHSE Lab.' : e.message); }
    finally { ev.target.value = ''; }
  } });
  return [
    el('h1', {}, etat.dernier ? 'Reprends à la page où tu t\'es arrêté' : 'Commence par le premier cours'),
    el('p', {}, cible ? `Module ${num(cible.id)}, cours ${cible.id.split('-')[1]} : ${cible.titre}.` : 'Tous les cours disponibles sont lus. Passe aux TP et aux examens.'),
    el('div', { class: 'actions' }, lien(cible ? '#/cours/' + cible.id : '#/module/1', cible ? (etat.dernier ? 'Reprendre la leçon' : 'Ouvrir la leçon') : 'Ouvrir le module 1', 'bouton plein')),
    !persistant && el('p', { class: 'ko' }, 'Ce navigateur bloque l\'enregistrement. Exporte ta progression avant de fermer.'),
    el('h2', {}, 'Ta progression'),
    el('p', {}, el('b', {}, `${etat.lus.length} cours lu${etat.lus.length > 1 ? 's' : ''} sur ${d.modules.length * 5}`)),
    el('progress', { max: d.modules.length * 5, value: etat.lus.length, 'aria-label': 'Cours lus' }),
    el('h2', {}, `Les ${d.modules.reduce((t, m) => t + m.heures, 0)} heures`), rail(d),
    el('p', { class: 'note' }, 'Largeur proportionnelle au volume estimé de chaque module.'),
    el('h2', {}, 'Registre des modules'),
    el('ul', { class: 'registre' }, d.modules.map((m) => ligne(String(m.n),
      m.disponible ? lien('#/module/' + m.n, m.titre) : el('strong', {}, m.titre),
      el('div', { class: m.disponible ? 'ok' : 'note' }, m.disponible ? `${lus(m.n)} cours sur 5 lus${suite(m.n)}` : `À venir, ${m.heures} heures`),
      !m.disponible && el('details', {}, el('summary', {}, 'Voir les 5 cours prévus'), liste(m.cours))))),
    el('p', { class: 'note' }, '264 heures de travail estimées pour les 12 modules, projet final compris. Ce volume n\'est ni mesuré ni certifié. ', lien('#/referentiel', 'Voir le détail par module')),
    el('h2', {}, 'Sauvegarde'),
    el('p', {}, 'La progression reste dans ce navigateur. Exporte-la pour la garder ou la déplacer.'),
    el('div', { class: 'actions' },
      el('button', { type: 'button', onclick: () => { journal('Sauvegarde exportée'); telecharger(`qhse-lab-sauvegarde-${new Date().toISOString().slice(0, 10)}.json`, JSON.stringify(etat, null, 2), 'application/json'); } }, 'Exporter ma progression'),
      el('button', { type: 'button', onclick: () => fichier.click() }, 'Importer une sauvegarde'), fichier),
    confirmation
  ];
}

export function module(d) {
  const n = d.info.n;
  return [
    el('h1', {}, `Module ${n} : ${d.info.titre}`),
    el('p', {}, d.info.resume),
    el('ul', { class: 'registre' }, d.cours.map((c) => ligne(c.id.split('-')[1], lien('#/cours/' + c.id, c.titre), el('div', { class: etat.lus.includes(c.id) ? 'ok' : 'note' }, etat.lus.includes(c.id) ? 'Lu' : c.duree)))),
    el('h2', {}, 'Travaux pratiques'),
    el('ul', { class: 'registre' }, d.tp.map((t, i) => ligne(String(i + 1), lien('#/tp/' + t.id, t.titre), el('div', { class: 'note' }, `${t.duree}. Livrable : ${t.livrable.toLowerCase()}`)))),
    el('h2', {}, 'Réviser et valider'),
    el('div', { class: 'actions' }, lien('#/fiches', 'Fiches de révision', 'bouton'), lien('#/glossaire', 'Glossaire', 'bouton'), lien('#/examen/' + n, 'Passer l\'examen', 'bouton plein'), n === 3 && lien('#/duerp', 'Atelier DUERP', 'bouton'), n === 6 && lien('#/verifications', 'Suivi des échéances', 'bouton'), (d.scenarios || []).map((s) => lien('#/scenario/' + s.id, 'Scénario : ' + s.titre, 'bouton')), lien('#/epreuve/' + n, 'Épreuve pratique', 'bouton')),
    el('p', {}, lien('#/referentiel', 'Voir la correspondance avec le RNCP40331 et le Cnam'))
  ];
}

function bloc(b) {
  if (b.t === 'p') return el('p', {}, b.x);
  if (b.t === 'h') return el('h2', {}, b.x);
  if (b.t === 'h3') return el('h3', {}, b.x);
  if (b.t === 'img') return el('figure', { class: 'planche' }, el('img', { src: b.src, alt: b.alt }), el('figcaption', {}, b.legende));
  if (b.t === 'code') return el('figure', {}, el('figcaption', {}, b.titre), el('pre', {}, el('code', {}, b.x)));
  if (b.t === 'cas') return el('div', { class: 'feuillet exemple' }, el('h3', {}, b.titre), b.x && el('p', {}, b.x), el(/^\d/.test(b.qr[0][0]) ? 'ul' : 'ol', {}, b.qr.map(([q, r]) => el('li', {}, el('p', {}, q), el('details', {}, el('summary', {}, 'Voir un corrigé'), el('p', {}, r))))));
  if (b.t === 'livrable') return el('div', { class: 'livrable' }, el('h3', {}, b.titre), b.champs.map((c) => el('p', {}, c)), el('div', { class: 'table' }, el('table', {}, el('thead', {}, el('tr', {}, b.tete.map((h) => el('th', { scope: 'col' }, h)))), el('tbody', {}, b.lignes.map((l) => el('tr', {}, l.map((c) => el('td', {}, c))))))), b.fichier && el('p', { class: 'sans-impression' }, telechargement(b.fichier, 'Télécharger le modèle modifiable (DOCX)')));
  if (b.t === 'liste') return liste(b.x);
  if (b.t === 'exemple') return el('div', { class: 'feuillet exemple' }, el('h3', {}, 'Cas : ' + b.titre), el('p', {}, b.x));
  if (b.t === 'tableau') return el('div', { class: 'table' }, el('table', {}, el('caption', {}, b.legende), el('thead', {}, el('tr', {}, b.tete.map((h) => el('th', { scope: 'col' }, h)))), el('tbody', {}, b.lignes.map((l) => el('tr', {}, l.map((c) => el('td', {}, c)))))));
  return el('figure', {}, el('div', { class: 'schema ' + b.forme }, b.x.map((i) => el('div', {}, el('strong', {}, i.titre), i.texte))), el('figcaption', {}, b.legende));
}

const PRATIQUE = ['Étude de cas', 'Exercice', 'Livrable', 'Atelier numérique', 'Production personnelle'];
const visuel = (v) => el('figure', { class: 'visuel' }, el('button', { type: 'button', class: 'zoom', 'aria-label': 'Agrandir : ' + v.alt },
  el('img', { class: 'vis', loading: 'lazy', decoding: 'async', width: v.w, height: v.h, src: document.documentElement.dataset.theme === 'nuit' ? v.d : v.l, 'data-l': v.l, 'data-d': v.d, 'data-g': v.g, alt: v.alt })),
  v.legende && el('figcaption', {}, v.legende));
const repli = (titre, ...corps) => el('details', { class: 'section' }, el('summary', {}, titre), el('div', {}, corps.flat(Infinity)));
const references = (c) => el('ul', {}, c.references.map((r) => el('li', {}, r.url ? el('a', { href: r.url, target: '_blank', rel: 'noopener noreferrer' }, r.titre) : r.titre, el('span', { class: 'note' }, ` (${r.date})`))));
const temps = (c) => el('div', { class: 'table' }, el('table', {}, el('caption', {}, 'Repères de temps estimés, à ajuster à ton rythme.'), el('tbody', {}, c.temps.map(([a, t]) => el('tr', {}, el('th', { scope: 'row' }, a), el('td', {}, t))))));

// Présentation illustrée : l'essentiel d'abord, le détail replié.
function illustre(c, v) {
  const sections = [['Pour commencer', []]];
  c.blocs.forEach((b) => { if (b.t === 'h') sections.push([b.x, []]); else if (b.t !== 'img') sections.at(-1)[1].push(b); });
  const visibles = [], notions = [], pratique = [];
  let nNotions = 0, nPratique = 0;
  sections.forEach(([titre, blocs]) => {
    const vis = v.sections[titre];
    if (vis) visibles.push(el('h3', {}, titre), ...vis.map(visuel), ...(blocs.length ? [repli('Lire les explications', blocs.map(bloc))] : []));
    else if (blocs.length) {
      const activite = PRATIQUE.some((p) => titre.startsWith(p));
      if (activite) nPratique++; else nNotions++;
      (activite ? pratique : notions).push(el('h3', {}, titre), ...blocs.map(bloc));
    }
  });
  return [
    el('h2', {}, 'L\'essentiel'), el('div', { class: 'essentiel' }, liste(c.retenir)),
    visuel(v.tete),
    el('h2', {}, 'Comprendre'), visibles,
    repli(`Approfondir les notions (${nNotions} sujets)`, notions),
    el('h2', {}, 'Aller plus loin'),
    repli(`Mettre en pratique (${nPratique} activités)`, pratique),
    repli('Objectifs, références et temps conseillé', el('h3', {}, 'Objectifs'), liste(c.objectifs), el('h3', {}, 'Références officielles'), references(c), el('h3', {}, 'Temps conseillé'), temps(c))
  ];
}

export function cours(d, id) {
  const i = d.cours.findIndex((c) => c.id === id);
  if (i < 0) return null;
  const c = d.cours[i];
  etat.dernier = id; sauver();
  const n = num(id), m = d.mods[n];
  const rang = m.cours.indexOf(c);
  const suivant = m.cours[rang + 1];
  const marquer = el('button', { type: 'button', class: 'plein', onclick: () => {
    if (!etat.lus.includes(id)) { etat.lus.push(id); journal(`Cours ${n}.${id.split('-')[1]} terminé : ${c.titre}`); }
    marquer.textContent = 'Cours marqué comme lu'; annoncer('Progression enregistrée.');
  } }, etat.lus.includes(id) ? 'Cours marqué comme lu' : 'Marquer comme lu');
  return [
    retour(n),
    el('h1', {}, c.titre),
    el('p', { class: 'note' }, `Module ${n}, cours ${rang + 1} sur 5, environ ${c.duree} avec les exercices et la production.`),
    d.visuels[id] ? illustre(c, d.visuels[id]) : [
      temps(c),
      el('div', { class: 'feuillet' }, el('h3', {}, 'À la fin de ce cours, tu sais'), liste(c.objectifs)),
      c.blocs.map(bloc),
      el('h2', {}, 'À retenir'), liste(c.retenir),
      el('h2', {}, 'Références officielles'), references(c)
    ],
    el('div', { class: 'actions' }, marquer, suivant && lien('#/cours/' + suivant.id, 'Cours suivant', 'bouton'), !suivant && lien('#/tp/' + m.tp[0].id, 'Passer aux TP', 'bouton'), pdf('Imprimer ou PDF'))
  ];
}

export function tp(d, id) {
  const t = d.tp.find((x) => x.id === id);
  if (!t) return null;
  const s = etat.tp[id] || { reponse: '', coche: [], corrige: false };
  const garder = () => { etat.tp[id] = s; sauver(); };
  const apercu = el('p', {}, s.reponse);
  const zone = el('textarea', { id: 'reponse', maxlength: 10000, oninput: () => { s.reponse = zone.value; apercu.textContent = zone.value; garder(); } });
  zone.value = s.reponse;
  const score = el('p', { class: 'ok', role: 'status' });
  const majScore = () => { score.textContent = `Auto-évaluation : ${s.coche.length} critère(s) sur ${t.grille.length}.`; };
  const corrige = el('div', {});
  const montrer = () => {
    majScore();
    corrige.replaceChildren(el('div', { class: 'feuillet exemple' }, el('h2', {}, 'Corrigé proposé'), liste(t.corrige), (t.tableaux || []).map((x) => bloc({ t: 'tableau', ...x }))),
      el('fieldset', {}, el('legend', {}, 'Compare avec ta réponse'), t.grille.map((g, i) => el('label', { class: 'choix' }, el('input', { type: 'checkbox', checked: s.coche.includes(i), onchange: (e) => {
        s.coche = e.target.checked ? [...new Set([...s.coche, i])] : s.coche.filter((x) => x !== i); garder(); majScore();
      } }), g))), score);
  };
  if (s.corrige) montrer();
  return [
    retour(modTp(id)),
    el('h1', {}, t.titre),
    el('p', { class: 'note' }, `${t.duree}. Livrable : ${t.livrable.toLowerCase()}.`),
    el('p', {}, t.contexte), el('h2', {}, 'Consignes'), el('ol', {}, t.consignes.map((c) => el('li', {}, c))),
    t.simulateur === true && el('div', { class: 'actions' }, lien('#/matrice', 'Ouvrir le simulateur de matrice', 'bouton'), telechargement('modeles/registre-risques.xlsx', 'Modèle tableur (XLSX)')),
    t.fichier && el('div', { class: 'actions' }, [t.fichier, ...(t.autres || [])].map(([h, x]) => telechargement(h, x))),
    typeof t.simulateur === 'string' && el('div', { class: 'actions' }, lien(t.simulateur, t.libelle || 'Ouvrir l\'atelier DUERP', 'bouton'), t.simulateur === '#/duerp' && telechargement('modeles/duerp.xlsx', 'DUERP et PAPRIPACT (XLSX)')),
    id === 'm2tp1' && el('div', { class: 'actions' }, telechargement('modeles/veille.xlsx', 'Registre de veille (XLSX)')),
    el('label', { class: 'champ', for: 'reponse' }, 'Ma réponse (données fictives uniquement)', zone),
    el('div', { class: 'actions' }, el('button', { type: 'button', class: 'plein', onclick: () => {
      if (!t.simulateur && s.reponse.trim().length < 30) { annoncer('Rédige d\'abord ta réponse, au moins quelques phrases.'); zone.focus(); return; }
      if (t.simulateur && !rempli(t.simulateur) && s.reponse.trim().length < 30) { annoncer('Fais d\'abord l\'exercice dans le simulateur ou rédige ta réponse ici.'); return; }
      if (!s.corrige) { s.corrige = true; garder(); journal('Corrigé consulté : ' + t.titre); }
      montrer();
    } }, 'Voir le corrigé'), pdf('Imprimer ou PDF mon livrable')),
    el('div', { class: 'impression feuillet' }, apercu),
    corrige
  ];
}

export function examen(d) {
  const n = d.info.n;
  const reponses = [];
  const questions = tirer(d.examen);
  const resultat = el('div', { role: 'status' });
  const champs = questions.map((q, i) => el('fieldset', {}, el('legend', {}, `${i + 1}. ${q.q}`), q.options.map((o, j) => el('label', { class: 'choix' }, el('input', { type: 'radio', name: 'q' + i, onchange: () => (reponses[i] = j) }), o)), el('p', { class: 'correction' })));
  const bouton = el('button', { type: 'button', class: 'plein', onclick: () => {
    const manque = questions.findIndex((_, i) => reponses[i] === undefined);
    if (manque >= 0) { annoncer(`Il manque la question ${manque + 1}.`); champs[manque].querySelector('input').focus(); return; }
    const note = noter(questions, reponses);
    etat.examens.push({ note, date: new Date().toISOString(), ...(n > 1 ? { module: n } : {}) }); etat.examens = etat.examens.slice(-50); journal(`Examen du module ${n} : ${note} sur 20`);
    champs.forEach((f, i) => {
      const q = questions[i], juste = reponses[i] === q.bonne, p = f.querySelector('.correction');
      p.className = 'correction ' + (juste ? 'ok' : 'ko');
      p.replaceChildren(`${juste ? 'Juste.' : 'Faux. Bonne réponse : ' + q.options[q.bonne] + '.'} ${q.explication} `, el('a', { href: '#/cours/' + q.cours }, `Revoir le cours ${q.cours.split('-')[1]}`));
      f.querySelectorAll('input').forEach((x) => (x.disabled = true));
    });
    bouton.disabled = true;
    resultat.replaceChildren(el('div', { class: 'feuillet' }, el('h2', {}, `Note : ${note} sur 20`), el('p', {}, note >= 14 ? 'Objectif de 14 atteint.' : 'Objectif : 14 sur 20. Relis les corrections, puis les fiches.')));
    resultat.scrollIntoView();
  } }, 'Corriger mon examen');
  return [retour(n), el('h1', {}, `Examen du module ${n}`), el('p', {}, `20 questions tirées parmi ${d.examen.length}, 4 par cours, réponses mélangées. La correction s'affiche à la fin.`), resultat, champs,
    el('div', { class: 'actions' }, bouton, el('button', { type: 'button', onclick: () => dispatchEvent(new Event('hashchange')) }, 'Nouveau tirage'), pdf('Imprimer ou PDF'))];
}

export function glossaire(d) {
  const zone = el('ul', { class: 'registre' });
  const filtre = el('input', { id: 'filtre', type: 'search', oninput: () => dessiner() });
  const dessiner = () => {
    const q = sansAccents(filtre.value.trim());
    const r = d.glossaire.filter((g) => sansAccents(g.terme + ' ' + g.definition).includes(q));
    zone.replaceChildren(...(r.length ? r.map((g) => ligne(g.terme[0], el('strong', {}, g.terme), el('div', {}, g.definition))) : [el('li', { class: 'corps' }, 'Aucun terme ne correspond. Essaie un mot plus court.')]));
  };
  dessiner();
  return [el('h1', {}, 'Glossaire'), el('label', { class: 'champ', for: 'filtre' }, 'Filtrer les termes', filtre), zone];
}

export function fiches(d) {
  return [el('h1', {}, 'Fiches de révision'), el('div', { class: 'actions' }, pdf('Imprimer ou PDF les fiches')),
    d.fiches.map((f) => el('section', { class: 'feuillet' }, el('h2', {}, f.titre), liste(f.points),
      f.questions.map(([q, r]) => el('details', {}, el('summary', {}, q), el('p', {}, r))), el('p', { class: 'sans-impression' }, lien('#/cours/' + f.cours, 'Relire le cours'))))];
}

export function recherche(d, q) {
  const n = sansAccents(q.trim());
  const trouves = n.length < 2 ? [] : d.cours.filter((c) => sansAccents(JSON.stringify([c.titre, c.objectifs, c.blocs, c.retenir])).includes(n));
  const prevus = n.length < 2 ? [] : d.modules.flatMap((m) => m.disponible ? [] : m.cours.filter((t) => sansAccents(t).includes(n)).map((t) => `Module ${m.n} : ${t} (à venir)`));
  return [el('h1', {}, `Recherche : ${q}`), el('p', {}, n.length < 2 ? 'Saisis au moins 2 lettres.' : `${trouves.length} cours disponible(s).`),
    el('ul', { class: 'registre' }, trouves.map((c) => ligne(c.id.replace('-', '.'), lien('#/cours/' + c.id, c.titre)))), prevus.length > 0 && liste(prevus)];
}

export function historique() {
  const h = [...etat.journal].reverse();
  return [el('h1', {}, 'Historique'), el('h2', {}, 'Résultats d\'examen'),
    etat.examens.length ? el('ul', { class: 'registre' }, [...etat.examens].reverse().map((e) => ligne(String(e.note), `Module ${e.module || 1} : ${e.note} sur 20`, el('div', { class: 'note' }, date(e.date))))) : el('p', {}, 'Aucun examen passé pour l\'instant.'),
    el('h2', {}, 'Main courante'),
    h.length ? el('ul', { class: 'registre' }, h.map((j) => el('li', { class: 'corps' }, el('div', { class: 'note' }, date(j.date)), j.texte))) : el('p', {}, 'Rien d\'inscrit. Ouvre un cours pour commencer.')];
}

export function epreuve(d) {
  const n = d.info.n;
  const t = d.epreuve, s = n === 1 ? etat.epreuve : (etat.epreuves[n] ||= { reponse: '', coche: [], corrige: false });
  const apercu = el('p', {}, s.reponse);
  const zone = el('textarea', { id: 'reponse', maxlength: 20000, oninput: () => { s.reponse = zone.value; apercu.textContent = zone.value; sauver(); } });
  zone.value = s.reponse;
  const bilan = el('div', { role: 'status' });
  const corrige = el('div');
  const calculer = () => {
    const obtenu = (l) => l.reduce((n, c) => n + (s.coche.includes(t.criteres.indexOf(c)) ? c.points : 0), 0);
    const total = obtenu(t.criteres);
    const securite = t.criteres.every((c, i) => !c.eliminatoire || s.coche.includes(i));
    const niveaux = Object.entries(t.competences).map(([code, nom]) => {
      const l = t.criteres.filter((c) => c.bloc === code), part = obtenu(l) / l.reduce((n, c) => n + c.points, 0);
      return el('tr', {}, el('th', { scope: 'row' }, `${code} : ${nom}`), el('td', {}, part >= 0.9 ? 'Maîtrisé' : part >= 0.7 ? 'Acquis' : part >= 0.5 ? 'En cours' : 'Non acquis'));
    });
    bilan.replaceChildren(el('div', { class: 'feuillet' }, el('h2', {}, `Auto-évaluation : ${total} sur 20`),
      el('p', { class: securite && total >= t.seuil ? 'ok' : 'ko' }, !securite ? 'Non validé : une mise en sécurité immédiate manque. Aucun total ne la compense.' : total >= t.seuil ? 'Épreuve validée.' : `Objectif : ${t.seuil} sur 20.`),
      el('div', { class: 'table' }, el('table', {}, el('caption', {}, 'Grille de compétences (repères du RNCP40331, sans valeur certifiante).'), el('tbody', {}, niveaux)))));
  };
  const montrer = () => {
    calculer();
    corrige.replaceChildren(el('div', { class: 'feuillet exemple' }, el('h2', {}, 'Corrigé proposé'), liste(t.corrige)),
      el('fieldset', {}, el('legend', {}, 'Barème : coche ce que ta copie contient vraiment'), t.criteres.map((c, i) => el('label', { class: 'choix' }, el('input', { type: 'checkbox', checked: s.coche.includes(i), onchange: (e) => {
        s.coche = e.target.checked ? [...new Set([...s.coche, i])] : s.coche.filter((x) => x !== i); sauver(); calculer();
      } }), `${c.texte} (${c.points} pt${c.points > 1 ? 's' : ''}${c.eliminatoire ? ', indispensable' : ''})`))), bilan);
  };
  if (s.corrige) montrer();
  return [
    retour(n),
    el('h1', {}, t.titre),
    el('p', { class: 'note' }, `${t.duree}, sans les cours. Barème sur 20, validation à ${t.seuil} avec les deux mises en sécurité.`),
    el('p', {}, t.contexte), el('h2', {}, 'Ce que tu observes'), el('ol', {}, t.observations.map((c) => el('li', {}, c))),
    el('h2', {}, 'Consignes'), el('ol', {}, t.consignes.map((c) => el('li', {}, c))),
    el('div', { class: 'actions' }, t.modeles.map(([h, x]) => telechargement(h, x)), t.simulateur && lien(t.simulateur === true ? '#/matrice' : t.simulateur, 'Simulateur', 'bouton')),
    el('label', { class: 'champ', for: 'reponse' }, 'Ma réponse (ou le nom de mes fichiers et un résumé)', zone),
    el('div', { class: 'actions' }, el('button', { type: 'button', class: 'plein', onclick: () => {
      if (s.reponse.trim().length < 30) { annoncer('Rédige d\'abord ta réponse ou un résumé de ta copie.'); zone.focus(); return; }
      if (!s.corrige) { s.corrige = true; sauver(); journal(`Épreuve pratique du module ${n} : corrigé consulté`); }
      montrer();
    } }, 'Voir le corrigé et le barème'), pdf('Imprimer ou PDF')),
    el('div', { class: 'impression feuillet' }, apercu),
    corrige
  ];
}

export function referentiel(d) {
  const r = d.referentiel;
  return [el('h1', {}, 'Correspondance avec la licence visée'),
    el('p', {}, 'Tableau établi par QHSE Lab à partir de la fiche RNCP40331 et du programme Cnam Paris LP14000A, consultés le 25/12/2026. Il n\'est ni approuvé par le Cnam ni une équivalence. Les 12 modules sont rédigés.'),
    el('ul', {}, [['Fiche RNCP40331', 'https://www.francecompetences.fr/recherche/rncp/40331/'], ['Programme Cnam Paris LP14000A', 'https://www.cnam-paris.fr/choisir-ma-formation/par-discipline/licence-professionnelle-qualite-hygiene-securite-sante-environnement-parcours-evaluation-et-gestion-des-risques-pour-la-sante-securite-dans-les-entreprises-1486944.kjsp']].map(([t, u]) => el('li', {}, el('a', { href: u, target: '_blank', rel: 'noopener noreferrer' }, t)))),
    el('h2', {}, 'Les 264 heures'),
    el('p', {}, 'Ce sont des estimations de travail personnel : lecture et exercices, travaux pratiques, examen (45 minutes), épreuve pratique et révision des fiches. Le projet final du module 12 (3 heures) est compris. Si tu le prolonges, ce temps s\'ajoute. Ce volume n\'a été ni mesuré avec des apprenants ni certifié.'),
    bloc({ t: 'tableau', ...r.durees }),
    el('h2', {}, 'Par module'),
    d.modules.map((m) => { const x = r.modules.find((y) => y.n === m.n); return el('section', { class: 'feuillet' }, el('h3', {}, `${m.n}. ${m.titre}`),
      el('p', {}, el('b', {}, 'Compétences : '), x.blocs.join(', ')), el('p', {}, el('b', {}, 'UE Cnam proches : '), x.ue.join(', ') || 'aucune UE dédiée'), el('p', {}, el('b', {}, 'Atelier numérique : '), x.atelier)); }),
    el('h2', {}, 'Blocs de compétences'),
    el('ul', {}, Object.entries(r.blocs).map(([k, v]) => el('li', {}, `${k} : ${v}. Modules ${r.modules.filter((m) => m.blocs.includes(k)).map((m) => m.n).join(', ')}.`))),
    el('h2', {}, 'UE du Cnam'),
    el('ul', {}, r.ue.map(([k, v]) => el('li', {}, `${k} : ${v}. ${r.modules.some((m) => m.ue.includes(k)) ? 'Modules ' + r.modules.filter((m) => m.ue.includes(k)).map((m) => m.n).join(', ') : 'Non couverte'}.`))),
    el('p', { class: 'note' }, 'Limites : l\'anglais n\'est présent que par un petit lexique au module 2 ; le projet tuteuré est seulement préparé par le projet final ; le mémoire et l\'expérience en entreprise ne sont pas remplacés.')];
}
