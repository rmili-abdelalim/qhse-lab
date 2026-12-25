"""Régénère data/m01/cours.json depuis content/m01/*.txt. Usage : python3 content/tools_build.py"""
import json, re, pathlib
ROOT = pathlib.Path(__file__).parent.parent
DIRECT = ('@cas', '@exo', '@liv', '@code', '@tab', '@img')
def parse(src):
    L = src.split('\n'); i = 0; out = []
    def suite(stop):
        nonlocal i
        while i < len(L) and not stop(L[i]):
            yield L[i]; i += 1
    cells = lambda s: [c.strip() for c in s.split('|')]
    while i < len(L):
        l = L[i]; i += 1
        if not l.strip(): continue
        if l.startswith('### '): out.append({'t': 'h3', 'x': l[4:]})
        elif l.startswith('## '): out.append({'t': 'h', 'x': l[3:]})
        elif l.startswith('- '):
            if out and out[-1]['t'] == 'liste': out[-1]['x'].append(l[2:])
            else: out.append({'t': 'liste', 'x': [l[2:]]})
        elif l.startswith('@img '):
            f, alt, leg = cells(l[5:]); assert (ROOT / f'img/{f}.svg').exists(), f
            out.append({'t': 'img', 'src': f'img/{f}.svg', 'alt': alt, 'legende': leg})
        elif l.startswith('@tab '):
            rows = [cells(r) for r in suite(lambda s: not s.strip())]
            assert all(len(r) == len(rows[0]) for r in rows), l
            out.append({'t': 'tableau', 'tete': rows[0], 'lignes': rows[1:], 'legende': l[5:]})
        elif l.startswith(('@cas ', '@exo ')):
            texte, qr = [], []
            for r in suite(lambda s: not s.strip() or s.startswith('## ')):
                if r.startswith('? '): qr.append([r[2:], ''])
                elif r.startswith('= '): qr[-1][1] = r[2:]
                else: texte.append(r)
            assert qr and all(a for _, a in qr), l
            out.append({'t': 'cas', 'titre': l[5:], 'x': ' '.join(texte), 'qr': qr})
        elif l.startswith('@liv '):
            body = list(suite(lambda s: s == '@fin')); i += 1
            rows = [cells(r) for r in body if '|' in r]
            assert all(len(r) == len(rows[0]) for r in rows), l
            out.append({'t': 'livrable', 'titre': l[5:], 'champs': [r for r in body if '|' not in r], 'tete': rows[0], 'lignes': rows[1:]})
        elif l.startswith('@code '):
            body = list(suite(lambda s: s == '@fin')); i += 1
            out.append({'t': 'code', 'titre': l[6:], 'x': '\n'.join(body)})
        else: out.append({'t': 'p', 'x': l})
    return out

C = 'consulté le 25/12/2026'
def R(t, url): return {'titre': t, 'url': url, 'date': C}
LF = 'https://www.legifrance.gouv.fr/codes/'
REF = {
 'sec': R('Code du travail, articles L4121-1 à L4122-2', LF + 'section_lc/LEGITEXT000006072050/LEGISCTA000006160774/'),
 'l2': R('Code du travail, article L4121-2', LF + 'article_lc/LEGIARTI000033019913'),
 'l3': R('Code du travail, article L4121-3 (version en vigueur depuis le 31/03/2022)', LF + 'article_lc/LEGIARTI000043893923'),
 'l31': R('Code du travail, article L4121-3-1', LF + 'article_lc/LEGIARTI000043893919'),
 'r2': R('Code du travail, article R4121-2 (mise à jour du document unique)', LF + 'article_lc/LEGIARTI000045386446'),
 'l4644': R('Code du travail, article L4644-1 (salariés compétents)', LF + 'article_lc/LEGIARTI000043893856/2022-03-31/'),
 'r4644': R('Code du travail, article R4644-1 (version en vigueur depuis le 01/01/2018)', LF + 'article_lc/LEGIARTI000036483822'),
 'cse': R('Code du travail, article L2311-2 (mise en place du CSE)', LF + 'article_lc/LEGIARTI000035609353'),
 'l4132': R('Code du travail, article L4132-1 (exercice du droit de retrait)', LF + 'article_lc/LEGIARTI000006903159'),
 'r4323': R('Code du travail, article R4323-63 (échelles, escabeaux, marchepieds)', LF + 'article_lc/LEGIARTI000018531385'),
 'i9': R('ISO 9001:2026, fiche officielle ISO', 'https://www.iso.org/standard/9001'),
 'i14': R('ISO 14001:2026, fiche officielle ISO', 'https://www.iso.org/standard/14001'),
 'i45': R('ISO 45001:2018, fiche officielle ISO', 'https://www.iso.org/standard/63787.html'),
 'amd': R('ISO 45001:2018/Amd 1:2024, fiche officielle ISO', 'https://www.iso.org/standard/88428.html'),
 'dis': R('ISO/DIS 45001, révision en préparation (non applicable)', 'https://www.iso.org/standard/45001/rev'),
 'i19': R('ISO 19011:2026, fiche officielle ISO', 'https://www.iso.org/standard/19011'),
 'p9': R('INRS, les neuf principes généraux de prévention', 'https://www.inrs.fr/demarche/principes-generaux/introduction.html'),
 'du': R('INRS, document unique : ce qu’il faut retenir', 'https://www.inrs.fr/demarche/document-unique/ce-qu-il-faut-retenir.html'),
 'ed840': R('INRS ED 840, évaluation des risques professionnels', 'https://www.inrs.fr/dam/inrs/CataloguePapier/ED/TI-ED-840.pdf'),
 'at': R('INRS, analyse des accidents du travail', 'https://www.inrs.fr/demarche/analyse-accidents-travail/ce-qu-il-faut-retenir.html'),
 'ed6163': R('INRS ED 6163, la méthode de l’arbre des causes (septembre 2025)', 'https://www.inrs.fr/dam/inrs/CataloguePapier/ED/TI-ED-6163.pdf'),
 'retrait': R('Code du travail, droits d’alerte et de retrait (L4131-1 et suivants)', LF + 'section_lc/LEGITEXT000006072050/LEGISCTA000006160775/'),
}
REFS = {'1-1': 'sec i9 i14 i45 amd dis i19', '1-2': 'sec cse l4644 r4644 retrait l4132', '1-3': 'l3 l31 r2 r4323 du ed840', '1-4': 'l2 p9 l31 r4323', '1-5': 'at ed6163 i9 i45 amd'}
TEMPS = [['Lecture et prise de notes', '30 min'], ['Exercices et étude de cas, réponses écrites avant le corrigé', '30 min'], ['Livrable à refaire et atelier numérique', '20 min'], ['Production personnelle', '25 min']]

path = ROOT / 'data/m01/cours.json'
cours = json.loads(path.read_text())
for c in cours:
    blocs = parse((ROOT / f"content/m01/{c['id']}.txt").read_text())
    refs = [REF[k] for k in REFS[c['id']].split()]
    if c['id'] == '1-5':
        refs += [r for r in c['references'] if 'RNCP' in r['titre']]
    for b in blocs:
        if b['t'] == 'livrable': b['fichier'] = f"modeles/livrable-{c['id']}.docx"
    c['references'] = refs; c['blocs'] = blocs; c['temps'] = TEMPS
    print(c['id'], len(json.dumps(blocs, ensure_ascii=False).split()), 'mots')
path.write_text(json.dumps(cours, ensure_ascii=False, indent=1))
