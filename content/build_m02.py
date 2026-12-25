"""Construit data/m02/*.json. Usage : python3 content/build_m02.py"""
import json, pathlib, runpy
ROOT = pathlib.Path(__file__).parent.parent; OUT = ROOT / 'data/m02'; OUT.mkdir(exist_ok=True)
# Réutilise l'analyseur de tools_build.py sans reconstruire le module 1.
src = (ROOT / 'content/tools_build.py').read_text()
ns = {'__file__': str(ROOT / 'content/tools_build.py')}; exec(src.split('\nC = ')[0], ns); parse = ns['parse']
exec((ROOT / 'content/m02/module.py').read_text(), ns2 := {})
cours = []
for c in ns2['COURS']:
    blocs = parse((ROOT / f"content/m02/{c['id']}.txt").read_text())
    for b in blocs:
        if b['t'] == 'livrable': b['fichier'] = f"modeles/livrable-{c['id']}.docx"
    cours.append({**c, 'duree': '2 h 30', 'temps': ns2['TEMPS'], 'references': [ns2['REF'][k] for k in c.pop('refs').split()], 'blocs': blocs})
    print(c['id'], len(json.dumps(blocs, ensure_ascii=False).split()), 'mots')
for n, d in [('cours', cours), ('tp', ns2['TP']), ('examen', ns2['EXAMEN']), ('fiches', ns2['FICHES']), ('glossaire', ns2['GLOSSAIRE']), ('epreuve', ns2['EPREUVE'])]:
    (OUT / f'{n}.json').write_text(json.dumps(d, ensure_ascii=False, indent=1))
