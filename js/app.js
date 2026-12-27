import { el } from './ui.js';
import { etat, sauver } from './store.js';
import * as v from './vues.js';
import { vueMatrice } from './matrice.js';
import { vueDuerp } from './duerp.js';
import { vueVerifications, vueScenario } from './pilotage.js';

const main = document.getElementById('contenu');
const bTheme = document.getElementById('theme');
const json = (p) => fetch(p).then((r) => { if (!r.ok) throw new Error(p); return r.json(); });
let donnees, premier = true;

function adapterVisuels() {
  const nuit = document.documentElement.dataset.theme === 'nuit';
  main.querySelectorAll('img.vis').forEach((i) => { const s = nuit ? i.dataset.d : i.dataset.l; if (i.getAttribute('src') !== s) i.setAttribute('src', s); });
}
function theme() {
  const t = etat.theme || (matchMedia('(prefers-color-scheme: dark)').matches ? 'nuit' : 'jour');
  document.documentElement.dataset.theme = t;
  bTheme.setAttribute('aria-pressed', String(t === 'nuit'));
  adapterVisuels();
}
bTheme.addEventListener('click', () => { etat.theme = document.documentElement.dataset.theme === 'nuit' ? 'jour' : 'nuit'; sauver(); theme(); });

const dz = document.getElementById('dz');
function route() {
  if (dz.open) dz.close();
  if (location.hash === '#contenu') { main.focus(); return; }
  let parts;
  try { parts = location.hash.replace(/^#\/?/, '').split('/').map(decodeURIComponent); } catch { parts = ['?']; }
  const [page, arg] = parts;
  const n = Number(arg || 1), m = donnees.mods[n];
  const vues = {
    '': () => v.accueil(donnees, route), module: () => m && v.module(m), cours: () => v.cours(donnees, arg),
    tp: () => v.tp(donnees, arg), examen: () => m && v.examen(m), glossaire: () => v.glossaire(donnees), fiches: () => v.fiches(donnees),
    matrice: () => vueMatrice(), duerp: () => donnees.mods[3] && vueDuerp(), epreuve: () => m && v.epreuve(m), referentiel: () => v.referentiel(donnees), historique: () => v.historique(), recherche: () => v.recherche(donnees, arg || ''),
    verifications: () => donnees.mods[6] && vueVerifications(), scenario: () => vueScenario(Object.values(donnees.mods).flatMap((x) => x.scenarios), arg)
  };
  const contenu = (Object.hasOwn(vues, page) && vues[page]()) || [el('h1', {}, 'Page introuvable'), el('p', {}, el('a', { href: '#/' }, 'Revenir à l\'accueil'))];
  main.replaceChildren(...contenu.flat(Infinity).filter(Boolean));
  document.querySelectorAll('nav a').forEach((a) => {
    const p = a.getAttribute('href').split('/')[1];
    const actif = p === page || (p === 'module' && ['cours', 'tp', 'examen', 'epreuve', 'referentiel', 'duerp', 'verifications', 'scenario'].includes(page));
    if (actif) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
  });
  adapterVisuels();
  document.title = (main.querySelector('h1')?.textContent || 'Accueil') + ' | QHSE Lab';
  if (!premier) { window.scrollTo(0, 0); main.focus({ preventScroll: true }); }
  premier = false;
}

document.getElementById('recherche').addEventListener('submit', (e) => {
  e.preventDefault();
  const h = '#/recherche/' + encodeURIComponent(document.getElementById('q').value);
  if (location.hash === h) route(); else location.hash = h;
});

// Zoom des visuels
document.getElementById('fermer').addEventListener('click', () => dz.close());
dz.addEventListener('close', () => document.body.classList.remove('fige'));
main.addEventListener('click', (e) => {
  const b = e.target.closest('button.zoom'); if (!b) return;
  const i = b.querySelector('img'), g = document.getElementById('grand');
  g.src = i.dataset.g || i.getAttribute('src'); g.alt = i.alt; g.style.width = (i.dataset.g ? 1100 : 720) + 'px';
  document.body.classList.add('fige'); dz.showModal(); dz.querySelector('.z').scrollTo(0, 0);
});

theme();
try {
  const [modules, referentiel, visuels] = await Promise.all(['data/modules.json', 'data/referentiel.json', 'data/visuels.json'].map(json));
  const noms = ['cours', 'glossaire', 'fiches', 'tp', 'examen', 'epreuve'];
  const mods = {};
  await Promise.all(modules.filter((x) => x.disponible).map(async (info) => {
    const lus = await Promise.all(noms.map((f) => json(`data/m${String(info.n).padStart(2, '0')}/${f}.json`)));
    const scenarios = [6, 7, 8, 9, 10, 11, 12].includes(info.n) ? await json(`data/m${String(info.n).padStart(2, '0')}/scenarios.json`) : [];
    mods[info.n] = { scenarios, info, ...Object.fromEntries(noms.map((f, i) => [f, lus[i]])) };
  }));
  const ordre = Object.values(mods).sort((a, b) => a.info.n - b.info.n);
  donnees = { modules, referentiel, visuels, mods, cours: ordre.flatMap((x) => x.cours), tp: ordre.flatMap((x) => x.tp), fiches: ordre.flatMap((x) => x.fiches),
    glossaire: ordre.flatMap((x) => x.glossaire).sort((a, b) => a.terme.localeCompare(b.terme, 'fr')) };
  addEventListener('hashchange', route);
  route();
} catch {
  main.replaceChildren(el('h1', {}, 'Les cours ne se chargent pas'), el('p', {}, 'Vérifie ta connexion puis recharge la page. En local, lance un serveur : python3 -m http.server'));
}
// Les corrigés repliés sont ouverts le temps d'une impression.
let fermes = [];
addEventListener('beforeprint', () => { fermes = [...document.querySelectorAll('details:not([open])')]; fermes.forEach((x) => (x.open = true)); });
addEventListener('afterprint', () => fermes.forEach((x) => (x.open = false)));
