# Lancer d'abord : python3 -m http.server 8765   puis : python3 tests/e2e.py
import json, tempfile, os
from playwright.sync_api import sync_playwright
U = 'http://localhost:8765/'
ex = json.load(open(os.path.join(os.path.dirname(__file__), '../data/m01/examen.json')))
routes = ['', 'module/1', *[f'cours/1-{i}' for i in range(1, 6)], 'tp/tp1', 'tp/tp2', 'tp/tp3', 'examen', 'matrice', 'epreuve', 'referentiel', 'glossaire', 'fiches', 'historique', 'module/2', 'module/3', 'module/4', 'module/5', *[f'cours/5-{i}' for i in range(1, 6)], 'tp/m5tp1', 'tp/m5tp2', 'tp/m5tp3', 'examen/5', 'epreuve/5', *[f'cours/4-{i}' for i in range(1, 6)], 'tp/m4tp1', 'tp/m4tp2', 'tp/m4tp3', 'examen/4', 'epreuve/4', *[f'cours/3-{i}' for i in range(1, 6)], 'tp/m3tp1', 'tp/m3tp2', 'tp/m3tp3', 'examen/3', 'epreuve/3', 'duerp', *[f'cours/2-{i}' for i in range(1, 6)], 'tp/m2tp1', 'tp/m2tp2', 'tp/m2tp3', 'examen/2', 'epreuve/2', *[f'cours/6-{i}' for i in range(1, 6)], 'module/6', 'tp/m6tp1', 'tp/m6tp2', 'tp/m6tp3', 'tp/m6tp4', 'tp/m6tp5', 'tp/m6tp6', 'tp/m6tp7', 'examen/6', 'epreuve/6', 'verifications', 'scenario/panne', 'scenario/crise', 'scenario/commission', 'recherche/risque', 'inconnue', 'module/7', '__proto__']
with sync_playwright() as p:
    b = p.chromium.launch()
    for largeur in (1280, 768, 360):
        c = b.new_context(viewport={'width': largeur, 'height': 800}, accept_downloads=True)
        pg = c.new_page(); erreurs = []
        pg.on('pageerror', lambda e: erreurs.append(str(e)))
        pg.on('console', lambda m: m.type == 'error' and 'fonts.g' not in (m.location or {}).get('url', '') and erreurs.append(m.text))
        pg.on('dialog', lambda d: d.accept())
        pg.goto(U); pg.wait_for_selector('h1')
        for theme in (0, 1):
            for r in routes:
                pg.goto(U + '#/' + r); pg.wait_for_timeout(60)
                assert pg.locator('main h1').count() == 1, r
                assert pg.evaluate('document.documentElement.scrollWidth') <= largeur, f'débordement {r} {largeur}'
            pg.click('#theme')
        pg.goto(U + '#/cours/1-3'); pg.click('text=Marquer comme lu'); pg.reload(); pg.wait_for_selector('text=Cours marqué comme lu')
        pg.goto(U + '#/'); pg.wait_for_selector('text=1 cours sur 5 lus')
        pg.goto(U + '#/tp/tp1'); pg.click('text=Voir le corrigé'); assert 'Rédige' in pg.inner_text('#annonce')
        pg.fill('#reponse', 'Employeur décide, le préventeur conseille, l\'inspection contrôle.'); pg.click('text=Voir le corrigé'); pg.wait_for_selector('text=Corrigé proposé'); pg.locator('input[type=checkbox]').first.check()
        pg.goto(U + '#/examen'); pg.click('text=Corriger mon examen'); assert 'question 1' in pg.inner_text('#annonce')
        bonnes = {q['q']: q['options'][q['bonne']] for q in ex}
        for i in range(20):
            f = pg.locator('fieldset').nth(i)
            f.get_by_label(bonnes[f.locator('legend').inner_text().split('. ', 1)[1]], exact=True).check()
        pg.click('text=Corriger mon examen'); pg.wait_for_selector('text=Note : 20 sur 20')
        pg.goto(U + '#/epreuve'); pg.fill('#reponse', 'Je retire la chaîne, je condamne l’armoire et j’alerte le responsable.'); pg.click('text=Voir le corrigé et le barème')
        boites = pg.locator('main input[type=checkbox]')
        for i in range(2, boites.count()): boites.nth(i).check()
        assert 'Non validé' in pg.inner_text('main')
        boites.nth(0).check(); boites.nth(1).check(); pg.wait_for_selector('text=20 sur 20'); pg.wait_for_selector('text=Épreuve validée')
        for f in ['registre-risques.xlsx', 'epreuve-pratique.docx', *[f'livrable-1-{i}.docx' for i in range(1, 6)]]:
            assert pg.request.get(U + 'modeles/' + f).ok, f
        pg.goto(U + '#/matrice'); pg.click('text=Ajouter au registre'); assert 'Écris' in pg.inner_text('#annonce')
        pg.fill('#risque', '=HYPERLINK("x") <img src=x onerror=alert(1)>'); pg.click('[aria-label^="Gravité 4, fréquence 2"]'); pg.click('text=Ajouter au registre'); assert 'Justifie' in pg.inner_text('#annonce')
        pg.fill('#justif', 'test'); pg.select_option('#maitrise', 'bonne'); pg.fill('#echeance', '2027-01-31'); pg.click('text=Ajouter au registre')
        assert pg.input_value('#risque') == '' and pg.input_value('#justif') == '' and pg.input_value('#maitrise') == ''
        assert pg.locator('.matrice [aria-pressed=true]').count() == 0
        pg.fill('#risque', 'Issue fermée'); pg.click('#immediat'); pg.click('text=Ajouter au registre'); assert 'mise en sécurité' in pg.inner_text('#annonce')
        pg.fill('#mesure', 'Ouvrir'); pg.click('text=Ajouter au registre')
        assert 'Mise en sécurité' in pg.locator('main .registre li').first.inner_text()
        assert pg.locator('main img').count() == 0
        with pg.expect_download() as d: pg.click('text=Exporter en CSV')
        assert "\"'=HYPERLINK" in open(d.value.path(), encoding='utf-8-sig').read()
        pg.goto(U + '#/')
        with pg.expect_download() as d: pg.click('text=Exporter ma progression')
        sauvegarde = d.value.path(); copie = tempfile.mktemp(suffix='.json'); open(copie, 'w').write(open(sauvegarde).read())
        pg.evaluate('localStorage.clear()'); pg.reload(); pg.wait_for_selector('text=0 cours sur 5 lus')
        pg.set_input_files('#fichier', copie); pg.click('text=Remplacer ma progression'); pg.wait_for_selector('text=1 cours sur 5 lus, examen 20 sur 20')
        mauvais = tempfile.mktemp(suffix='.json'); open(mauvais, 'w').write('{pas du json')
        pg.set_input_files('#fichier', mauvais); pg.wait_for_timeout(100); assert 'illisible' in pg.inner_text('#annonce')
        pg.evaluate("localStorage.setItem('qhselab.v1','abîmé')"); pg.reload(); pg.wait_for_selector('h1')
        pg.fill('#q', 'exposition'); pg.press('#q', 'Enter'); pg.wait_for_selector('text=Recherche : exposition')
        for i in range(1, 6):
            pg.goto(U + f'#/cours/1-{i}'); pg.wait_for_selector('h1')
            for img in pg.locator('main img').all():
                img.scroll_into_view_if_needed(); assert img.evaluate('e => e.complete && e.naturalWidth > 0')
        ex2 = json.load(open(os.path.join(os.path.dirname(__file__), '../data/m02/examen.json')))
        pg.goto(U + '#/examen/2'); b2 = {q['q']: q['options'][q['bonne']] for q in ex2}
        for i in range(20):
            f = pg.locator('fieldset').nth(i); f.get_by_label(b2[f.locator('legend').inner_text().split('. ', 1)[1]], exact=True).check()
        pg.click('text=Corriger mon examen'); pg.wait_for_selector('text=Note : 20 sur 20')
        pg.goto(U + '#/epreuve/2'); pg.fill('#reponse', 'Je fais arrêter le convoyeur et je préviens la direction tout de suite.'); pg.click('text=Voir le corrigé et le barème')
        boites = pg.locator('main input[type=checkbox]')
        for i in range(boites.count()): boites.nth(i).check()
        pg.wait_for_selector('text=Épreuve validée')
        pg.reload(); pg.wait_for_selector('text=Épreuve validée')
        for f in ['veille.xlsx', 'epreuve-2.docx', *[f'livrable-2-{i}.docx' for i in range(1, 6)]]:
            assert pg.request.get(U + 'modeles/' + f).ok, f
        for i in range(1, 6):
            pg.goto(U + f'#/cours/2-{i}'); pg.wait_for_selector('h1')
            for img in pg.locator('main img').all():
                img.scroll_into_view_if_needed(); assert img.evaluate('e => e.complete && e.naturalWidth > 0')
        if largeur == 360:
            pg.goto(U + '#/cours/2-4'); pg.screenshot(path='/tmp/m2.png', full_page=True)
        pg.goto(U + '#/tp/m3tp2'); pg.wait_for_selector('h1')
        pg.fill('textarea', 'Ma réponse rédigée pour le document unique, assez longue.'); pg.click('button:has-text("corrigé")')
        pg.wait_for_selector('text=DUERP rempli : risques et cotation')
        assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth'), 'débordement TP'
        pg.goto(U + '#/duerp'); pg.wait_for_selector('h1')
        pg.select_option('#d-unite', 'Sécurité incendie et évacuation'); pg.select_option('#d-propose', '0'); assert 'registre de sécurité' in pg.inner_text('#d-reflexe')
        pg.fill('#d-budget', '-500'); pg.wait_for_selector('text=Budget refusé'); assert 'Reste' not in pg.inner_text('#d-programme'); pg.fill('#d-budget', ''); pg.reload()
        pg.click('text=Charger un exemple rempli'); pg.wait_for_selector('text=3 risque(s), 3 unité(s)'); pg.wait_for_selector('text=Coût estimé : 11')
        assert 'false' not in pg.inner_text('#d-programme')
        pg.fill('#d-budget', '10000'); pg.wait_for_selector('text=Dépassement de 1')
        pg.click('text=Ajouter au document unique'); assert 'Choisis une unité' in pg.inner_text('#annonce')
        pg.select_option('#d-unite', 'Parking et livraisons'); pg.select_option('#d-propose', '0'); assert 'Heurt' in pg.input_value('#d-risque')
        pg.select_option('#d-g', '4'); pg.select_option('#d-f', '3'); pg.fill('#d-justif', 'Rampe empruntée chaque nuit'); pg.fill('#d-mesure', '<img src=x onerror=alert(1)>'); pg.fill('#d-cout', '900')
        pg.click('text=Ajouter au document unique'); pg.wait_for_selector('text=4 risque(s), 4 unité(s)')
        assert pg.locator('#d-programme img').count() == 0
        pg.reload(); pg.wait_for_selector('text=4 risque(s), 4 unité(s)')
        pg.locator('#d-document button:has-text("Modifier")').first.click(); pg.fill('#d-resp', 'Chef de nuit'); pg.click('text=Enregistrer la modification'); pg.wait_for_selector('text=4 risque(s)'); pg.wait_for_selector('text=Chef de nuit')
        for bouton in ('Exporter le DUERP (CSV)', 'Exporter le programme (CSV)'):
            with pg.expect_download() as dl: pg.click('text=' + bouton)
            assert 'Unité de travail' in open(dl.value.path(), encoding='utf-8-sig').read()
        assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth'), 'débordement'
        pg.screenshot(path=f'/tmp/duerp-{largeur}.png', full_page=True)
        pg.click('text=Vider le document'); pg.click('text=Confirmer : tout effacer'); pg.wait_for_selector('text=Ton document unique est vide')
        for f in ['duerp.xlsx', 'epreuve-3.docx', *[f'livrable-3-{i}.docx' for i in range(1, 6)]]:
            assert pg.request.get(U + 'modeles/' + f).ok, f
        for i in range(1, 6):
            pg.goto(U + f'#/cours/3-{i}'); pg.wait_for_selector('h1')
            assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth'), f'débordement 3-{i}'
            if i == 3: pg.screenshot(path=f'/tmp/cours-{largeur}.png', full_page=True)
            for img in pg.locator('main img').all():
                img.scroll_into_view_if_needed(); assert img.evaluate('e => e.complete && e.naturalWidth > 0')
        for f in ['synthese-rps.xlsx', 'epreuve-4.docx', *[f'livrable-4-{i}.docx' for i in range(1, 6)]]:
            assert pg.request.get(U + 'modeles/' + f).ok, f
        for i in range(1, 6):
            pg.goto(U + f'#/cours/4-{i}'); pg.wait_for_selector('h1')
            assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth'), f'débordement 4-{i}'
            for img in pg.locator('main img').all():
                img.scroll_into_view_if_needed(); assert img.evaluate('e => e.complete && e.naturalWidth > 0')
        for f in ['expositions.xlsx', 'epreuve-5.docx', *[f'livrable-5-{i}.docx' for i in range(1, 6)]]:
            assert pg.request.get(U + 'modeles/' + f).ok, f
        for i in range(1, 6):
            pg.goto(U + f'#/cours/5-{i}'); pg.wait_for_selector('h1')
            assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth'), f'débordement 5-{i}'
            if i == 2: pg.screenshot(path=f'/tmp/m5-{largeur}.png', full_page=True)
            for img in pg.locator('main img').all():
                img.scroll_into_view_if_needed(); assert img.evaluate('e => e.complete && e.naturalWidth > 0')
        pg.goto(U + '#/tp/m4tp2'); pg.wait_for_selector('h1'); pg.fill('textarea', 'Ma synthèse rédigée pour les trois groupes de l’enquête fictive.'); pg.click('button:has-text("corrigé")'); pg.wait_for_selector('text=Plan d’action rempli')
        assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth'), 'débordement TP 4'
        for f in ['suivi-verifications.xlsx', 'epreuve-6.docx', *[f'livrable-6-{i}.docx' for i in range(1, 6)]]:
            assert pg.request.get(U + 'modeles/' + f).ok, f
        for i in range(1, 6):
            pg.goto(U + f'#/cours/6-{i}'); pg.wait_for_selector('h1')
            assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth'), f'débordement 6-{i}'
            for img in pg.locator('main img').all():
                img.scroll_into_view_if_needed(); assert img.evaluate('e => e.complete && e.naturalWidth > 0')
        pg.goto(U + '#/verifications'); pg.click('text=Charger l\'exemple fictif'); pg.click('button:text-is("Charger l\'exemple")')
        pg.wait_for_selector('text=3 en retard, 1 sous 30 jours, 3 sans date, 1 à jour')
        with pg.expect_download() as dl: pg.click('text=Exporter en CSV')
        assert 'En retard' in open(dl.value.path(), encoding='utf-8-sig').read()
        pg.reload(); pg.wait_for_selector('text=3 en retard'); assert pg.input_value('#v-secours') == '2025-12-15'
        pg.screenshot(path=f'/tmp/verifs-{largeur}.png', full_page=True)
        sc = json.load(open(os.path.join(os.path.dirname(__file__), '../data/m06/scenarios.json')))
        for x in sc:
            pg.goto(U + '#/scenario/' + x['id'])
            for et in x['etapes']:
                pg.get_by_role('button', name=next(c['texte'] for c in et['choix'] if c['points'] == 2), exact=True).click()
            pg.wait_for_selector(f"text=Bilan : {2 * len(x['etapes'])} sur {2 * len(x['etapes'])}")
            assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth'), 'débordement scénario'
            with pg.expect_download() as dl: pg.click('text=Exporter la main courante')
            assert x['etapes'][0]['heure'] in open(dl.value.path(), encoding='utf-8-sig').read()
        pg.screenshot(path=f'/tmp/scenario-{largeur}.png', full_page=True)
        pg.click('text=Recommencer'); pg.wait_for_selector('text=étape 1 sur')
        pg.get_by_role('button', name=sc[-1]['etapes'][0]['choix'][1]['texte'], exact=True).click(); pg.wait_for_selector('text=Erreur.')
        pg.goto(U + '#/tp/m6tp1'); pg.click('button:has-text("corrigé")'); pg.wait_for_selector('text=Note remplie')
        for f in ['pilotage-qualite.xlsx', 'epreuve-7.docx', *[f'livrable-7-{i}.docx' for i in range(1, 6)]]:
            assert pg.request.get(U + 'modeles/' + f).ok, f
        for r in ['module/7', *[f'cours/7-{i}' for i in range(1, 6)], 'tp/m7tp1', 'tp/m7tp2', 'tp/m7tp3', 'examen/7', 'epreuve/7']:
            pg.goto(U + '#/' + r); pg.wait_for_selector('main h1'); pg.wait_for_timeout(60)
            assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth'), 'débordement ' + r
            for img in pg.locator('main img').all():
                img.scroll_into_view_if_needed(); assert img.evaluate('e => e.complete && e.naturalWidth > 0')
        for x in json.load(open(os.path.join(os.path.dirname(__file__), '../data/m07/scenarios.json'))):
            pg.goto(U + '#/scenario/' + x['id'])
            for et in x['etapes']:
                pg.get_by_role('button', name=next(c['texte'] for c in et['choix'] if c['points'] == 2), exact=True).click()
            pg.wait_for_selector(f"text=Bilan : {2 * len(x['etapes'])} sur {2 * len(x['etapes'])}")
        pg.reload(); pg.wait_for_selector('text=Bilan : 8 sur 8')
        assert pg.locator('text=Retour au module 7').count() == 1
        for f in ['tableau-sst.xlsx', 'epreuve-8.docx', *[f'livrable-8-{i}.docx' for i in range(1, 6)]]:
            assert pg.request.get(U + 'modeles/' + f).ok, f
        for r in ['module/8', *[f'cours/8-{i}' for i in range(1, 6)], 'tp/m8tp1', 'tp/m8tp2', 'tp/m8tp3', 'examen/8', 'epreuve/8']:
            pg.goto(U + '#/' + r); pg.wait_for_selector('main h1'); pg.wait_for_timeout(60)
            assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth'), 'débordement ' + r
            for img in pg.locator('main img').all():
                img.scroll_into_view_if_needed(); assert img.evaluate('e => e.complete && e.naturalWidth > 0')
        for x in json.load(open(os.path.join(os.path.dirname(__file__), '../data/m08/scenarios.json'))):
            pg.goto(U + '#/scenario/' + x['id'])
            for et in x['etapes']:
                pg.get_by_role('button', name=next(c['texte'] for c in et['choix'] if c['points'] == 2), exact=True).click()
            pg.wait_for_selector(f"text=Bilan : {2 * len(x['etapes'])} sur {2 * len(x['etapes'])}")
            assert pg.locator('text=Retour au module 8').count() == 1
        for f in ['suivi-environnement.xlsx', 'epreuve-9.docx', 'suivi_environnement.py', *[f'livrable-9-{i}.docx' for i in range(1, 6)]]:
            assert pg.request.get(U + 'modeles/' + f).ok, f
        for r in ['module/9', *[f'cours/9-{i}' for i in range(1, 6)], 'tp/m9tp1', 'tp/m9tp2', 'tp/m9tp3', 'tp/m9tp4', 'examen/9', 'epreuve/9']:
            pg.goto(U + '#/' + r); pg.wait_for_selector('main h1'); pg.wait_for_timeout(60)
            assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth'), 'débordement ' + r
            for img in pg.locator('main img').all():
                img.scroll_into_view_if_needed(); assert img.evaluate('e => e.complete && e.naturalWidth > 0')
        for x in json.load(open(os.path.join(os.path.dirname(__file__), '../data/m09/scenarios.json'))):
            pg.goto(U + '#/scenario/' + x['id'])
            for et in x['etapes']:
                pg.get_by_role('button', name=next(c['texte'] for c in et['choix'] if c['points'] == 2), exact=True).click()
            pg.wait_for_selector(f"text=Bilan : {2 * len(x['etapes'])} sur {2 * len(x['etapes'])}")
            assert pg.locator('text=Retour au module 9').count() == 1
        for f in ['suivi-audits.xlsx', 'epreuve-10.docx', 'suivi_constats.py', *[f'livrable-10-{i}.docx' for i in range(1, 6)]]:
            assert pg.request.get(U + 'modeles/' + f).ok, f
        for r in ['module/10', *[f'cours/10-{i}' for i in range(1, 6)], 'tp/m10tp1', 'tp/m10tp2', 'tp/m10tp3', 'tp/m10tp4', 'examen/10', 'epreuve/10']:
            pg.goto(U + '#/' + r); pg.wait_for_selector('main h1'); pg.wait_for_timeout(60)
            assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth'), 'débordement ' + r
            for img in pg.locator('main img').all():
                img.scroll_into_view_if_needed(); assert img.evaluate('e => e.complete && e.naturalWidth > 0')
        for x in json.load(open(os.path.join(os.path.dirname(__file__), '../data/m10/scenarios.json'))):
            pg.goto(U + '#/scenario/' + x['id'])
            for et in x['etapes']:
                pg.get_by_role('button', name=next(c['texte'] for c in et['choix'] if c['points'] == 2), exact=True).click()
            pg.wait_for_selector(f"text=Bilan : {2 * len(x['etapes'])} sur {2 * len(x['etapes'])}")
            assert pg.locator('text=Retour au module 10').count() == 1
        for f in ['pilotage-projet.xlsx', 'epreuve-11.docx', 'indicateurs_qhse.py', *[f'livrable-11-{i}.docx' for i in range(1, 6)]]:
            assert pg.request.get(U + 'modeles/' + f).ok, f
        for r in ['module/11', *[f'cours/11-{i}' for i in range(1, 6)], 'tp/m11tp1', 'tp/m11tp2', 'tp/m11tp3', 'tp/m11tp4', 'examen/11', 'epreuve/11']:
            pg.goto(U + '#/' + r); pg.wait_for_selector('main h1'); pg.wait_for_timeout(60)
            assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth'), 'débordement ' + r
            for img in pg.locator('main img').all():
                img.scroll_into_view_if_needed(); assert img.evaluate('e => e.complete && e.naturalWidth > 0')
        for x in json.load(open(os.path.join(os.path.dirname(__file__), '../data/m11/scenarios.json'))):
            pg.goto(U + '#/scenario/' + x['id'])
            for et in x['etapes']:
                pg.get_by_role('button', name=next(c['texte'] for c in et['choix'] if c['points'] == 2), exact=True).click()
            pg.wait_for_selector(f"text=Bilan : {2 * len(x['etapes'])} sur {2 * len(x['etapes'])}")
            assert pg.locator('text=Retour au module 11').count() == 1
        for f in ['pilotage-digital.xlsx', 'epreuve-12.docx', 'analyse_qhse.py', 'evenements.csv', *[f'livrable-12-{i}.docx' for i in range(1, 6)]]:
            assert pg.request.get(U + 'modeles/' + f).ok, f
        for r in ['module/12', *[f'cours/12-{i}' for i in range(1, 6)], *[f'tp/m12tp{i}' for i in range(1, 6)], 'examen/12', 'epreuve/12']:
            pg.goto(U + '#/' + r); pg.wait_for_selector('main h1'); pg.wait_for_timeout(60)
            assert pg.evaluate('document.documentElement.scrollWidth <= innerWidth'), 'débordement ' + r
            for img in pg.locator('main img').all():
                img.scroll_into_view_if_needed(); assert img.evaluate('e => e.complete && e.naturalWidth > 0')
        for x in json.load(open(os.path.join(os.path.dirname(__file__), '../data/m12/scenarios.json'))):
            pg.goto(U + '#/scenario/' + x['id'])
            for et in x['etapes']:
                pg.get_by_role('button', name=next(c['texte'] for c in et['choix'] if c['points'] == 2), exact=True).click()
            pg.wait_for_selector(f"text=Bilan : {2 * len(x['etapes'])} sur {2 * len(x['etapes'])}")
            assert pg.locator('text=Retour au module 12').count() == 1
        assert not erreurs, erreurs
        print('OK', largeur)
        if largeur == 360:
            pg.goto(U + '#/cours/1-3'); pg.screenshot(path='/tmp/s1.png', full_page=True)
            pg.goto(U + '#/'); pg.screenshot(path='/tmp/s2.png')
            pg.goto(U + '#/matrice'); pg.click('#theme'); pg.screenshot(path='/tmp/s3.png')
    b.close()
