"""Construit data/mNN/*.json. Usage : python3 content/build.py 2 (ou 3)"""
import json, pathlib, sys
M = f'm{int(sys.argv[1]):02d}'
ROOT = pathlib.Path(__file__).parent.parent; OUT = ROOT / 'data' / M; OUT.mkdir(exist_ok=True)
# Réutilise l'analyseur de tools_build.py sans reconstruire le module 1.
src = (ROOT / 'content/tools_build.py').read_text()
ns = {'__file__': str(ROOT / 'content/tools_build.py')}; exec(src.split('\nC = ')[0], ns); parse = ns['parse']
exec((ROOT / f'content/{M}/module.py').read_text(), ns2 := {})
cours = []
for c in ns2['COURS']:
    blocs = parse((ROOT / f"content/{M}/{c['id']}.txt").read_text())
    for b in blocs:
        if b['t'] == 'livrable': b['fichier'] = f"modeles/livrable-{c['id']}.docx"
    cours.append({**c, 'duree': c.get('duree', ns2.get('DUREE', '2 h 30')), 'temps': c.get('temps', ns2['TEMPS']), 'references': [ns2['REF'][k] for k in c.pop('refs').split()], 'blocs': blocs})
    print(c['id'], len(json.dumps(blocs, ensure_ascii=False).split()), 'mots')
for n, d in [('cours', cours), ('tp', ns2['TP']), ('examen', ns2['EXAMEN']), ('fiches', ns2['FICHES']), ('glossaire', ns2['GLOSSAIRE']), ('epreuve', ns2['EPREUVE']), *([('scenarios', ns2['SCENARIOS'])] if 'SCENARIOS' in ns2 else [])]:
    (OUT / f'{n}.json').write_text(json.dumps(d, ensure_ascii=False, indent=1))
