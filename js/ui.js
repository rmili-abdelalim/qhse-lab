// Construction du DOM sans innerHTML : tout texte passe par des nœuds texte.
export function el(tag, attrs = {}, ...enfants) {
  const n = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (v === false || v === null || v === undefined) continue;
    if (k.startsWith('on')) n.addEventListener(k.slice(2), v);
    else n.setAttribute(k, v === true ? '' : v);
  }
  n.append(...enfants.flat().filter((e) => e !== null && e !== undefined && e !== false));
  return n;
}
let minuterie;
export function annoncer(texte) {
  const z = document.getElementById('annonce');
  z.textContent = texte;
  clearTimeout(minuterie);
  minuterie = setTimeout(() => (z.textContent = ''), 4000);
}
export function telecharger(nom, texte, type) {
  const url = URL.createObjectURL(new Blob([texte], { type }));
  const a = el('a', { href: url, download: nom });
  document.body.append(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}
export const date = (iso) => new Date(iso).toLocaleString('fr-FR', { dateStyle: 'short', timeStyle: 'short' });
