"""Calcule le détail des heures par module et l'écrit dans data/referentiel.json. Lancer après les build.py."""
import json, pathlib, re
R = pathlib.Path(__file__).parent.parent / 'data'
def minutes(t):
    h = re.match(r'\s*(\d+)\s*h\s*(\d+)?', t)
    return int(h[1]) * 60 + int(h[2] or 0) if h else int(re.match(r'\s*(\d+)\s*min', t)[1])
def heures(m): return f'{m // 60} h {m % 60:02d}' if m % 60 else f'{m // 60} h'
lire = lambda p: json.loads(p.read_text())
lignes, total = [], [0] * 6
for m in lire(R / 'modules.json'):
    d = R if m['n'] == 1 else R / f"m{m['n']:02d}"
    if not (d / 'cours.json').exists(): d = R / 'm01'
    c = sum(minutes(x['duree']) for x in lire(d / 'cours.json')); t = sum(minutes(x['duree']) for x in lire(d / 'tp.json'))
    e = 45 + minutes(lire(d / 'epreuve.json')['duree']); v = m['heures'] * 60 - c - t - e
    assert v >= 0, f"module {m['n']} : {-v} min de trop"
    vals = [c, t, e, v, c + t + e + v]
    total = [a + b for a, b in zip(total, vals)]
    lignes.append([str(m['n']), *map(heures, vals)])
assert total[4] == 264 * 60, total
lignes.append(['Total', *map(heures, total[:5])])
ref = lire(R / 'referentiel.json')
ref['durees'] = {'legende': 'Temps estimé par module.', 'tete': ['Module', 'Cours et exercices', 'TP', 'Examen et épreuve', 'Révision', 'Total'], 'lignes': lignes}
(R / 'referentiel.json').write_text(json.dumps(ref, ensure_ascii=False, indent=1))
print('264 h vérifiées')
