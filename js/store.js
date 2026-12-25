import { vide, nettoyer } from './logique.js';
const CLE = 'qhselab.v1';
export let etat = vide();
export let persistant = true;
try { const brut = localStorage.getItem(CLE); if (brut) etat = nettoyer(JSON.parse(brut)); }
catch { persistant = false; }
export function sauver() {
  try { localStorage.setItem(CLE, JSON.stringify(etat)); persistant = true; }
  catch { persistant = false; }
  return persistant;
}
export function journal(texte) { etat.journal.push({ date: new Date().toISOString(), texte }); etat.journal = etat.journal.slice(-100); sauver(); }
export function remplacer(nouveau) { etat = nettoyer(nouveau); return sauver(); }
