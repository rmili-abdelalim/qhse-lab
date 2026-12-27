"""Génère les modèles modifiables de modeles/. Usage : python3 content/tools_modeles.py (après tools_build.py)"""
import json, pathlib, subprocess
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.shared import Pt, Mm
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
ROOT = pathlib.Path(__file__).parent.parent; OUT = ROOT / 'modeles'; OUT.mkdir(exist_ok=True)
data = lambda n: json.loads((ROOT / f'data/m01/{n}.json').read_text())
MENTION = 'QHSE Lab, données fictives uniquement. Créé par Abdelalim Rmili — tous droits réservés'

def document(titre, paysage):
    d = Document(); s = d.sections[0]
    s.page_width, s.page_height = (Mm(297), Mm(210)) if paysage else (Mm(210), Mm(297))
    if paysage: s.orientation = WD_ORIENT.LANDSCAPE
    s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Mm(18)
    d.styles['Normal'].font.name = 'Arial'; d.styles['Normal'].font.size = Pt(11)
    for n in ('Title', 'Heading 1'): d.styles[n].font.name = 'Arial'
    s.footer.paragraphs[0].text = MENTION
    d.add_heading(titre, 1); return d
def tableau(d, tete, lignes):
    t = d.add_table(rows=1 + len(lignes), cols=len(tete)); t.style = 'Table Grid'
    for i, ligne in enumerate([tete] + lignes):
        for j, v in enumerate(ligne):
            t.cell(i, j).text = v
            for r in t.cell(i, j).paragraphs[0].runs: r.font.size = Pt(9); r.bold = i == 0

tous = [c for f in sorted(ROOT.glob('data/m*/cours.json')) for c in json.loads(f.read_text())]
for c in tous:
    for b in c['blocs']:
        if b['t'] != 'livrable': continue
        d = document(b['titre'].replace(', exemple rempli', ''), len(b['tete']) > 4)
        d.add_paragraph('Modèle à remplir. Adapte les lignes à ton cas.')
        for champ in b['champs']:
            d.add_paragraph((champ.split(' : ')[0] + ' : ') if ' : ' in champ else '')
        tableau(d, b['tete'], [[''] * len(b['tete']) for _ in range(5)])
        d.add_page_break(); d.add_heading('Exemple rempli (fictif)', 1)
        for champ in b['champs']: d.add_paragraph(champ)
        tableau(d, b['tete'], b['lignes'])
        d.save(ROOT / b['fichier'])

e = data('epreuve')
d = document(e['titre'], False)
d.add_paragraph(f"Nom ou pseudonyme :        Date :        Durée : {e['duree']}"); d.add_paragraph(e['contexte'])
for o in e['observations']: d.add_paragraph(o, style='List Number')
d.add_heading('1. Mise en sécurité immédiate', 1); tableau(d, ['Action tout de suite', 'Personne alertée'], [['', '']] * 3)
d.add_heading('2. Registre des risques', 1); d.add_paragraph('À remplir dans le modèle tableur « registre-risques.xlsx ».')
d.add_heading('3. Note à la direction (une page)', 1)
for x in ('Objet :', 'Constats :', 'Options et coûts fictifs :', 'Décision demandée et date :'): d.add_paragraph(x); d.add_paragraph()
d.add_heading('4. Plan d’action', 1); tableau(d, ['Action', 'Responsable', 'Échéance', 'Indicateur', 'Preuve d’efficacité'], [[''] * 5] * 3)
d.save(OUT / 'epreuve-pratique.docx')

# Registre tableur : mêmes colonnes que le simulateur et l'export CSV.
cols = json.loads(subprocess.check_output(['node', '--input-type=module', '-e', "import {COLONNES} from './js/logique.js'; console.log(JSON.stringify(COLONNES))"], cwd=ROOT))
wb = Workbook(); ws = wb.active; ws.title = 'Registre'; N = 40
fin = Side(style='thin', color='67748F'); bord = Border(left=fin, right=fin, top=fin, bottom=fin)
ws.append(cols)
for i, l in enumerate([22, 46, 24, 16, 9, 11, 9, 30, 26, 16, 16, 34, 20, 13, 32], 1):
    ws.column_dimensions[ws.cell(1, i).column_letter].width = l
for r in range(2, N + 2):
    ws[f'G{r}'] = f'=IF(OR(E{r}="",F{r}=""),"",E{r}*F{r})'
    ws[f'K{r}'] = f'=IF(G{r}="","",IF(J{r}="Faible",G{r},IF(J{r}="Partielle",G{r}*0.75,IF(J{r}="Bonne",G{r}*0.5,""))))'
    ws[f'O{r}'] = f'=IF(D{r}="oui","0. Mise en sécurité immédiate",IF(G{r}="","",IF(E{r}=4,"1. Gravité 4",IF(G{r}>=12,"2. Critique",IF(G{r}>=8,"3. Élevé",IF(G{r}>=4,"4. Modéré","5. Faible"))))))'
    ws[f'N{r}'].number_format = 'dd/mm/yyyy'
for row in ws.iter_rows(min_row=1, max_row=N + 1, max_col=len(cols)):
    for c in row:
        c.border = bord; c.alignment = Alignment(wrap_text=True, vertical='top'); c.font = Font(name='Arial', size=10, bold=c.row == 1, color='FFFFFF' if c.row == 1 else '000000')
        if c.row == 1: c.fill = PatternFill('solid', fgColor='14213D')
for plage, f1 in (('D', '"oui,non"'), ('E', '"1,2,3,4"'), ('F', '"1,2,3,4"'), ('J', '"Non évaluée,Faible,Partielle,Bonne"')):
    v = DataValidation(type='list', formula1=f1, allow_blank=True); ws.add_data_validation(v); v.add(f'{plage}2:{plage}{N+1}')
ws.freeze_panes = 'C2'; ws.auto_filter.ref = f'A1:O{N+1}'; ws.page_setup.orientation = 'landscape'; ws.sheet_properties.pageSetUpPr.fitToPage = True; ws.page_setup.fitToHeight = 0
ws.oddFooter.center.text = MENTION
aide = wb.create_sheet('Mode d’emploi'); aide.column_dimensions['A'].width = 110
for t in ['Remplis les colonnes A à F, H à J, L à N. Les colonnes G, K et O se calculent seules.',
          'Une situation dangereuse se met en sécurité tout de suite : n’attends ni la note ni le budget.',
          'Priorité : mise en sécurité immédiate, puis gravité 4, puis la note brute.',
          'Maîtrise (Faible 1, Partielle 0,75, Bonne 0,5) : convention pédagogique, ni norme ni méthode officielle. Elle ne baisse pas la priorité.',
          'Gravité : 1 soins légers, 2 arrêt court, 3 séquelles, 4 décès ou invalidité. Fréquence : 1 rare, 2 quelques fois par an, 3 chaque semaine, 4 chaque jour.',
          'Exemple : Maintenance | Chute depuis un escabeau pendant le relamping | 2 agents | oui | 4 | 2 | …', MENTION]:
    aide.append([t]); aide.cell(aide.max_row, 1).alignment = Alignment(wrap_text=True); aide.cell(aide.max_row, 1).font = Font(name='Arial')
from openpyxl.styles import Protection
from openpyxl.formatting.rule import FormulaRule
def verrouiller(feuille, derniere, calculees):
    for row in feuille.iter_rows(min_row=2, max_row=derniere):
        for c in row: c.protection = Protection(locked=c.column_letter in calculees)
    for v in feuille.data_validations.dataValidation:
        v.showErrorMessage = True; v.errorStyle = 'stop'; v.errorTitle = 'Valeur refusée'; v.error = v.error or 'Choisis une valeur dans la liste.'
    feuille.protection.sheet = True
    feuille.protection.autoFilter = False; feuille.protection.formatColumns = False; feuille.protection.formatRows = False
def dates(feuille, plage):
    v = DataValidation(type='date', operator='between', formula1='DATE(2000,1,1)', formula2='DATE(2100,12,31)', allow_blank=True)
    v.error = 'Saisis une date, par exemple 31/03/2027.'; feuille.add_data_validation(v); v.add(plage)
def rouge(feuille, plage, formule):
    feuille.conditional_formatting.add(plage, FormulaRule(formula=[formule], fill=PatternFill('solid', bgColor='F4C7C3')))
dates(ws, f'N2:N{N+1}'); verrouiller(ws, N + 1, 'GKO')
for col, ok in (('D', 'D2="oui",D2="non"'), ('E', 'OR(E2=1,E2=2,E2=3,E2=4)'), ('F', 'OR(F2=1,F2=2,F2=3,F2=4)')):
    rouge(ws, f'{col}2:{col}{N+1}', f'AND({col}2<>"",NOT(OR({ok})))')
aide.protection.sheet = True
wb.save(OUT / 'registre-risques.xlsx')
print(sorted(p.name for p in OUT.iterdir()))

# Module 2 : copie de l'épreuve et registre de veille.
e2 = json.loads((ROOT / 'data/m02/epreuve.json').read_text())
d = document(e2['titre'], True)
d.add_paragraph(f"Nom ou pseudonyme :        Date :        Durée : {e2['duree']}"); d.add_paragraph(e2['contexte'])
for o in e2['observations']: d.add_paragraph(o, style='List Number 2')
d.add_heading('1. Tout de suite', 1); tableau(d, ['Action', 'Personne alertée'], [['', '']] * 3)
d.add_heading('2. Analyse', 1); tableau(d, ['Observation', 'Règle et référence', 'Risque juridique'], [[str(i), '', ''] for i in range(1, 7)])
d.add_heading('3. Plan d’action', 1); tableau(d, ['Action', 'Responsable', 'Échéance', 'Preuve'], [[''] * 4] * 6)
d.add_heading('4. Note à la direction (une page)', 1)
for x in ('Objet :', 'Faits :', 'Décisions attendues et date :'): d.add_paragraph(x); d.add_paragraph()
d.save(OUT / 'epreuve-2.docx')
wv = Workbook(); w = wv.active; w.title = 'Veille'
tete = ['Référence', 'Sujet', 'Applicable ?', 'Raison', 'Exigence en mes mots', 'Écart', 'Action', 'Responsable', 'Échéance', 'Preuve', 'Consulté le', 'Source officielle (lien)', 'Action close ?', 'Alerte']
w.append(tete)
for i, l in enumerate([18, 26, 14, 28, 40, 28, 32, 18, 13, 22, 13, 34, 13, 22], 1): w.column_dimensions[w.cell(1, i).column_letter].width = l
for row in w.iter_rows(min_row=1, max_row=31, max_col=len(tete)):
    for c in row:
        c.border = bord; c.alignment = Alignment(wrap_text=True, vertical='top'); c.font = Font(name='Arial', size=10, bold=c.row == 1, color='FFFFFF' if c.row == 1 else '000000')
        if c.row == 1: c.fill = PatternFill('solid', fgColor='14213D')
        elif c.column in (9, 11): c.number_format = 'dd/mm/yyyy'
v = DataValidation(type='list', formula1='"Oui,Non,À vérifier"', allow_blank=True); w.add_data_validation(v); v.add('C2:C31')
oc = DataValidation(type='list', formula1='"Oui,Non"', allow_blank=True); w.add_data_validation(oc); oc.add('M2:M31')
for r in range(2, 32):
    w[f'N{r}'] = f'=IF(G{r}="","",IF(M{r}="Oui","Clos",IF(I{r}="","À planifier",IF(I{r}<TODAY(),"En retard",IF(I{r}-TODAY()<=30,"À moins de 30 jours","En cours")))))'
dates(w, 'I2:I31'); dates(w, 'K2:K31'); verrouiller(w, 31, 'N')
rouge(w, 'N2:N31', 'N2="En retard"'); rouge(w, 'C2:C31', 'AND(C2<>"",C2<>"Oui",C2<>"Non",C2<>"À vérifier")')
w.freeze_panes = 'B2'; w.auto_filter.ref = 'A1:N31'; w.page_setup.orientation = 'landscape'; w.sheet_properties.pageSetUpPr.fitToPage = True; w.page_setup.fitToHeight = 0; w.oddFooter.center.text = MENTION
wv.save(OUT / 'veille.xlsx')

# Module 3 : copie de l'épreuve et classeur DUERP + PAPRIPACT.
e3 = json.loads((ROOT / 'data/m03/epreuve.json').read_text())
d = document(e3['titre'], True)
d.add_paragraph(f"Nom ou pseudonyme :        Date :        Durée : {e3['duree']}"); d.add_paragraph(e3['contexte'])
for o in e3['observations']: d.add_paragraph(o, style='List Number 2')
d.add_heading('1. Tout de suite', 1); tableau(d, ['Action', 'Personne alertée'], [['', '']] * 4)
d.add_heading('2. Unités de travail', 1); tableau(d, ['Unité', 'Qui, quand, où'], [['', '']] * 6)
d.add_heading('3. DUERP et PAPRIPACT', 1); d.add_paragraph('À remplir dans le modèle « duerp.xlsx » ou dans l’atelier DUERP.')
d.add_heading('4. Note à la direction et au CSE (une page)', 1)
for x in ('Objet :', 'Constats :', 'Budget et arbitrage :', 'Décisions attendues et date :'): d.add_paragraph(x); d.add_paragraph()
d.save(OUT / 'epreuve-3.docx')
wd = Workbook()
def feuille(ws, tete, largeurs, n=60):
    ws.append(tete)
    for i, l in enumerate(largeurs, 1): ws.column_dimensions[ws.cell(1, i).column_letter].width = l
    for row in ws.iter_rows(min_row=1, max_row=n + 1, max_col=len(tete)):
        for c in row:
            c.border = bord; c.alignment = Alignment(wrap_text=True, vertical='top'); c.font = Font(name='Arial', size=10, bold=c.row == 1, color='FFFFFF' if c.row == 1 else '000000')
            if c.row == 1: c.fill = PatternFill('solid', fgColor='14213D')
    ws.freeze_panes = 'C2'; ws.auto_filter.ref = f'A1:{ws.cell(1, len(tete)).column_letter}{n + 1}'; ws.page_setup.orientation = 'landscape'; ws.sheet_properties.pageSetUpPr.fitToPage = True; ws.page_setup.fitToHeight = 0; ws.oddFooter.center.text = MENTION
def liste_choix(ws, plage, f1):
    v = DataValidation(type='list', formula1=f1, allow_blank=True); ws.add_data_validation(v); v.add(plage)
u = wd.active; u.title = 'DUERP'; feuille(u, cols, [22, 46, 24, 16, 9, 11, 9, 30, 26, 16, 16, 34, 20, 13, 32])
for r in range(2, 62):
    u[f'G{r}'] = f'=IF(OR(E{r}="",F{r}=""),"",E{r}*F{r})'
    u[f'K{r}'] = f'=IF(G{r}="","",IF(J{r}="Faible",G{r},IF(J{r}="Partielle",G{r}*0.75,IF(J{r}="Bonne",G{r}*0.5,""))))'
    u[f'O{r}'] = f'=IF(D{r}="oui","0. Mise en sécurité immédiate",IF(G{r}="","",IF(E{r}=4,"1. Gravité 4",IF(G{r}>=12,"2. Critique",IF(G{r}>=8,"3. Élevé",IF(G{r}>=4,"4. Modéré","5. Faible"))))))'
for col, f1 in (('D', '"oui,non"'), ('E', '"1,2,3,4"'), ('F', '"1,2,3,4"'), ('J', '"Non évaluée,Faible,Partielle,Bonne"')): liste_choix(u, f'{col}2:{col}61', f1)
dates(u, 'N2:N61'); verrouiller(u, 61, 'GKO')
pa = wd.create_sheet('PAPRIPACT')
feuille(pa, ['Unité de travail', 'Risque', 'Priorité', 'Mesure', 'Conditions d’exécution', 'Coût estimé (euros)', 'Ressources', 'Responsable', 'Échéance', 'Indicateur de résultat', 'Terminée et vérifiée ?', 'Alerte'], [22, 40, 24, 36, 30, 16, 24, 20, 13, 34, 16, 20])
for r in range(2, 62): pa[f'L{r}'] = f'=IF(D{r}="","",IF(K{r}="Oui","Close",IF(I{r}="","À planifier",IF(I{r}<TODAY(),"En retard","En cours"))))'
liste_choix(pa, 'K2:K61', '"Oui,Non"'); dates(pa, 'I2:I61')
vc = DataValidation(type='decimal', operator='between', formula1='0', formula2='10000000', allow_blank=True); vc.error = 'Saisis un coût positif en euros.'; pa.add_data_validation(vc); vc.add('F2:F61')
verrouiller(pa, 61, 'L'); rouge(pa, 'L2:L61', 'L2="En retard"')
pa['E63'] = 'Total estimé'; pa['F63'] = '=SUM(F2:F61)'; pa['E64'] = 'Budget'; pa['E65'] = 'Reste'; pa['F65'] = '=IF(F64="","",F64-F63)'
pa['F64'].protection = Protection(locked=False); pa['F64'].fill = PatternFill('solid', fgColor='FFF2CC'); vc.add('F64')
ve = wd.create_sheet('Versions'); feuille(ve, ['Version', 'Date', 'Raison', 'Unités revues', 'Avis CSE', 'Transmis au service de santé', 'Auteur (fonction)'], [10, 13, 40, 30, 13, 24, 24], 20)
dates(ve, 'B2:B21'); verrouiller(ve, 21, '')
wd.save(OUT / 'duerp.xlsx')

# Module 4 : copie de l'épreuve et synthèse anonyme des RPS (données codées, aucun nom).
e4 = json.loads((ROOT / 'data/m04/epreuve.json').read_text())
d = document(e4['titre'], True)
d.add_paragraph(f"Nom ou pseudonyme :        Date :        Durée : {e4['duree']}"); d.add_paragraph(e4['contexte'])
for o in e4['observations']: d.add_paragraph(o, style='List Number 2')
d.add_heading('1. Tout de suite', 1); tableau(d, ['Action', 'Personne alertée'], [['', '']] * 4)
d.add_heading('2. Analyse et actions', 1); tableau(d, ['Situation', 'Action à la source', 'Responsable et échéance', 'Indicateur'], [['', '', '', '']] * 5)
d.add_heading('3. Note à la direction et au CSE (sans donnée personnelle)', 1)
for x in ('Objet :', 'Constats collectifs :', 'Décisions attendues et date :'): d.add_paragraph(x); d.add_paragraph()
d.save(OUT / 'epreuve-4.docx')
wr = Workbook(); r = wr.active; r.title = 'Réponses'
fam = ['Intensité', 'Émotions', 'Autonomie', 'Rapports sociaux', 'Valeurs', 'Insécurité']
feuille(r, ['Groupe', *fam], [24, 14, 14, 14, 18, 14, 14], 200)
v = DataValidation(type='whole', operator='between', formula1='0', formula2='3', allow_blank=True); v.showErrorMessage = True; v.errorStyle = 'stop'; v.error = 'Saisis 0, 1, 2 ou 3.'; r.add_data_validation(v); v.add('B2:G201')
for row in r.iter_rows(min_row=2, max_row=201, max_col=7):
    for c in row: c.protection = Protection(locked=False)
r.protection.sheet = True; r.protection.autoFilter = False
sy = wr.create_sheet('Synthèse'); feuille(sy, ['Groupe', 'Réponses', *fam], [24, 12, 14, 14, 14, 18, 14, 14], 10)
for n in range(2, 12):
    sy[f'A{n}'].protection = Protection(locked=False); sy[f'A{n}'].fill = PatternFill('solid', fgColor='FFF2CC')
    sy[f'B{n}'] = f'=IF(A{n}="","",COUNTIF(\'Réponses\'!$A$2:$A$201,A{n}))'
    for i, col in enumerate('CDEFGH'):
        src = 'BCDEFG'[i]
        sy[f'{col}{n}'] = f'=IF($A{n}="","",IF($B{n}<5,"masqué",IF(COUNTIFS(\'Réponses\'!$A$2:$A$201,$A{n},\'Réponses\'!{src}$2:{src}$201,">=0")<5,"masqué",ROUND(AVERAGEIF(\'Réponses\'!$A$2:$A$201,$A{n},\'Réponses\'!{src}$2:{src}$201),1))))'
sy['A13'] = 'Écris un groupe par case jaune, comme dans « Réponses ». Échelle 0 (jamais) à 3 (souvent). Moins de 5 réponses : masqué. Aucun nom.'
sy.protection.sheet = True
wr.save(OUT / 'synthese-rps.xlsx')

# Module 5 : copie de l'épreuve et calculateur d'expositions.
e5 = json.loads((ROOT / 'data/m05/epreuve.json').read_text())
d = document(e5['titre'], True)
d.add_paragraph(f"Nom ou pseudonyme :        Date :        Durée : {e5['duree']}"); d.add_paragraph(e5['contexte'])
for o in e5['observations']: d.add_paragraph(o, style='List Number 3')
d.add_heading('1. Tout de suite', 1); tableau(d, ['Arrêter ou isoler', 'Personne alertée'], [['', '']] * 5)
d.add_heading('2. Analyse et actions', 1); tableau(d, ['Situation', 'Danger et personnes exposées', 'Action', 'Rôle et échéance'], [['', '', '', '']] * 5)
d.add_heading('3. Note à la direction', 1)
for x in ('Objet :', 'Faits constatés :', 'Hypothèses à vérifier :', 'Décisions attendues et date :'): d.add_paragraph(x); d.add_paragraph()
d.save(OUT / 'epreuve-5.docx')

def libre(ws, plage):
    for row in ws[plage]:
        for c in row: c.protection = Protection(locked=False)
def proteger(ws): ws.protection.sheet = True; ws.protection.autoFilter = False
def positif(ws, plage, mini=0, maxi=10000000):
    v = DataValidation(type='decimal', operator='between', formula1=str(mini), formula2=str(maxi), allow_blank=True)
    v.showErrorMessage = True; v.errorStyle = 'stop'; v.error = f'Saisis un nombre entre {mini} et {maxi}.'; ws.add_data_validation(v); v.add(plage)
wx = Workbook(); b = wx.active; b.title = 'Bruit'
feuille(b, ['Phase', 'Niveau en dB(A)', 'Durée en heures', 'Énergie'], [34, 18, 18, 18], 10)
for n in range(2, 12): b[f'D{n}'] = f'=IF(OR(B{n}="",C{n}=""),0,C{n}*10^(B{n}/10))'
libre(b, 'A2:C11'); positif(b, 'B2:B11', 0, 160); positif(b, 'C2:C11', 0, 24)
b['A13'] = 'Exposition sur 8 heures, dB(A), sans arrondi vers le haut'; b['B13'] = '=IF(SUM(D2:D11)=0,"",ROUNDDOWN(ROUND(10*LOG10(SUM(D2:D11)/8),6),2))'; b['B13'].number_format = '0.00'
b['A14'] = 'Comparaison (R4431-2), avant arrondi'; b['B14'] = '=IF(SUM(D2:D11)=0,"",IF(ROUND(10*LOG10(SUM(D2:D11)/8),6)>87,"Au-dessus de 87 : vérifier avec protecteurs",IF(ROUND(10*LOG10(SUM(D2:D11)/8),6)>=85,"Action supérieure atteinte (85)",IF(ROUND(10*LOG10(SUM(D2:D11)/8),6)>80,"Action inférieure dépassée (80)","Ne dépasse pas 80"))))'
b['A18'] = 'Proximité d’un seuil (repère pédagogique : moins de 0,5 dB sous 85)'; b['B18'] = '=IF(SUM(D2:D11)=0,"",IF(AND(ROUND(10*LOG10(SUM(D2:D11)/8),6)>84.5,ROUND(10*LOG10(SUM(D2:D11)/8),6)<85),"Sous 85 : valeur supérieure non atteinte, mais trop proche pour conclure sans l’incertitude de mesure","—"))'
b['A16'] = 'Protecteurs (R4434-7)'; b['B16'] = '=IF(SUM(D2:D11)=0,"",IF(ROUND(10*LOG10(SUM(D2:D11)/8),6)>=85,"Veiller au port effectif",IF(ROUND(10*LOG10(SUM(D2:D11)/8),6)>80,"Mettre à disposition","Selon l’évaluation des risques")))'
b['A15'] = 'Durée totale saisie (h)'; b['B15'] = '=SUM(C2:C11)'
b['A17'] = 'Remplis les colonnes A à C. Les niveaux de crête, en dB(C), ne sont PAS évalués. Une mesure par une personne compétente reste nécessaire.'
proteger(b)
p = wx.create_sheet('Produits'); feuille(p, ['Produit', 'Usage', 'CMR ?', 'Date de la FDS', 'Substitution étudiée ?', 'Alerte'], [30, 30, 10, 16, 22, 34], 40)
for n in range(2, 42): p[f'F{n}'] = f'=IF(A{n}="","",IF(AND(C{n}="oui",E{n}<>"oui"),"CMR : substitution à étudier",IF(D{n}="","FDS à obtenir",IF(TODAY()-D{n}>1095,"FDS à revoir","À suivre"))))'
libre(p, 'A2:E41'); liste_choix(p, 'C2:C41', '"oui,non"'); liste_choix(p, 'E2:E41', '"oui,non"'); dates(p, 'D2:D41'); proteger(p)
k = wx.create_sheet('Indicateurs'); feuille(k, ['Période', 'Heures travaillées', 'Accidents avec arrêt', 'Journées d’arrêt', 'Taux de fréquence', 'Taux de gravité'], [20, 20, 22, 20, 20, 18], 12)
for n in range(2, 14):
    k[f'E{n}'] = f'=IF(OR(N(B{n})=0,C{n}=""),"",ROUND(C{n}*1000000/B{n},1))'; k[f'F{n}'] = f'=IF(OR(N(B{n})=0,D{n}=""),"",ROUND(D{n}*1000/B{n},2))'
libre(k, 'A2:D13'); positif(k, 'B2:D13'); proteger(k)
wx.save(OUT / 'expositions.xlsx')

# Module 6 : copie de l'épreuve et suivi des vérifications.
e6 = json.loads((ROOT / 'data/m06/epreuve.json').read_text())
d = document(e6['titre'], True)
d.add_paragraph(f"Nom ou pseudonyme :        Date :        Durée : {e6['duree']}"); d.add_paragraph(e6['contexte'])
for o in e6['observations']: d.add_paragraph(o, style='List Number 2')
d.add_heading('1. Tout de suite', 1); tableau(d, ['Action', 'Personne alertée', 'Trace'], [['', '', '']] * 4)
d.add_heading('2. Plan d’action', 1); tableau(d, ['Écart', 'Priorité et raison', 'Action', 'Responsable et échéance', 'Preuve'], [[''] * 5] * 6)
d.add_heading('3. Encadrement du soudage', 1); tableau(d, ['Avant', 'Pendant', 'Après'], [['', '', '']] * 4)
d.add_heading('4. Note au directeur', 1)
for x in ('Objet :', 'Constats datés :', 'Mesures prises :', 'Décisions et budget demandés :'): d.add_paragraph(x); d.add_paragraph()
d.save(OUT / 'epreuve-6.docx')
w6 = Workbook(); v = w6.active; v.title = 'Vérifications'
feuille(v, ['Équipement ou action', 'Périodicité (jours)', 'Périodicité (mois)', 'Dernière date', 'Prochaine échéance', 'État', 'Responsable', 'Preuve (rapport, registre)'], [46, 18, 18, 16, 20, 18, 22, 36])
lignes6 = json.loads(subprocess.check_output(['node', '--input-type=module', '-e', "import {VERIFS} from './js/logique.js'; console.log(JSON.stringify(VERIFS))"], cwd=ROOT))
for r, x in enumerate(lignes6, 2):
    v[f'A{r}'] = f"{x['nom']} ({x['texte']})"; v[f'B{r}'] = x['jours'] or None; v[f'C{r}'] = x['mois'] or None
for r in range(2, 62):
    v[f'E{r}'] = f'=IF(OR(D{r}="",AND(B{r}="",C{r}="")),"",IF(C{r}<>"",EDATE(D{r},C{r}),D{r}+B{r}))'
    v[f'E{r}'].number_format = 'dd/mm/yyyy'; v[f'D{r}'].number_format = 'dd/mm/yyyy'
    v[f'F{r}'] = f'=IF(A{r}="","",IF(E{r}="","Sans date",IF(E{r}<TODAY(),"En retard",IF(E{r}-TODAY()<=30,"Sous 30 jours","À jour"))))'
dates(v, 'D2:D61'); verrouiller(v, 61, 'EF'); rouge(v, 'F2:F61', 'F2="En retard"')
v['A63'] = 'Remplis la colonne D. Une seule périodicité par ligne. Repères ERP de 1re à 4e catégorie et lieux de travail : vérifie ce qui s’applique à ton cas.'
v['A64'] = MENTION
rs = w6.create_sheet('Réserves')
feuille(rs, ['N°', 'Ouverte le', 'Équipement et constat', 'Niveau', 'Mesure provisoire', 'Responsable', 'Échéance', 'Preuve de levée', 'Levée le', 'Jours ouverts', 'État'], [8, 14, 44, 12, 32, 20, 14, 32, 14, 14, 20])
for r in range(2, 62):
    rs[f'J{r}'] = f'=IF(B{r}="","",IF(AND(I{r}<>"",H{r}<>""),I{r}-B{r},TODAY()-B{r}))'
    rs[f'K{r}'] = f'=IF(C{r}="","",IF(AND(I{r}<>"",H{r}<>""),"Levée",IF(I{r}<>"","Preuve manquante",IF(G{r}="","À planifier",IF(G{r}<TODAY(),"En retard","Ouverte")))))'
    for k in 'BGI': rs[f'{k}{r}'].number_format = 'dd/mm/yyyy'
liste_choix(rs, 'D2:D61', '"Critique,Majeur,Mineur"'); [dates(rs, p) for p in ('B2:B61', 'G2:G61', 'I2:I61')]; verrouiller(rs, 61, 'JK'); rouge(rs, 'K2:K61', 'OR(K2="En retard",K2="Preuve manquante")')
rs['C63'] = 'Une réserve n’est levée qu’avec une date ET une preuve. Niveaux : convention pédagogique QHSE Lab.'
w6.save(OUT / 'suivi-verifications.xlsx')

# Module 7 : copie de l'épreuve et registre qualité.
e7 = json.loads((ROOT / 'data/m07/epreuve.json').read_text())
d = document(e7['titre'], True)
d.add_paragraph(f"Nom ou pseudonyme :        Date :        Durée : {e7['duree']}"); d.add_paragraph(e7['contexte'])
for o in e7['observations']: d.add_paragraph(o, style='List Number 2')
d.add_heading('1. Tout de suite', 1); tableau(d, ['Action', 'Personne alertée', 'Trace'], [['', '', '']] * 3)
d.add_heading('2. Non-conformités', 1); tableau(d, ['Exigence', 'Fait constaté', 'Preuve'], [['', '', '']] * 3)
d.add_heading('3. Cause et efficacité', 1); tableau(d, ['Cause à vérifier', 'Action', 'Critère, date, vérificateur'], [['', '', '']] * 2)
d.add_heading('4. Indicateurs', 1); tableau(d, ['Indicateur', 'Calcul', 'Cible', 'Responsable'], [[''] * 4] * 3)
d.add_heading('5. Réponse à la demande d’antidater', 1); d.add_paragraph(); d.add_paragraph()
d.save(OUT / 'epreuve-7.docx')
w7 = Workbook(); q = w7.active; q.title = 'Non-conformités'
feuille(q, ['N°', 'Ouverte le', 'Exigence', 'Constat et preuve', 'Correction', 'Cause documentée ou justification', 'Action corrective (ou « sans objet » justifié)', 'Échéance', 'Efficacité vérifiée le', 'Preuve d’efficacité', 'État'], [8, 14, 28, 40, 28, 34, 34, 14, 20, 32, 30])
for r in range(2, 62):
    q[f'K{r}'] = f'=IF(D{r}="","",IF(I{r}<>"",IF(NOT(ISNUMBER(I{r})),"Date invalide",IF(I{r}>TODAY(),"Date de vérification future",IF(TRIM(F{r})="","Cause ou justification manquante",IF(TRIM(G{r})="","Action manquante",IF(TRIM(J{r})="","Preuve manquante","Close"))))),IF(H{r}="","À planifier",IF(H{r}<TODAY(),"En retard","Ouverte"))))'
    for k in 'BHI': q[f'{k}{r}'].number_format = 'dd/mm/yyyy'
[dates(q, p) for p in ('B2:B61', 'H2:H61', 'I2:I61')]; verrouiller(q, 61, 'K'); rouge(q, 'K2:K61', 'AND(K2<>"",K2<>"Close",K2<>"Ouverte",K2<>"À planifier")')
q['C63'] = 'Close seulement avec cause ou justification, action, preuve d’efficacité et date de vérification non future. ' + MENTION
c = w7.create_sheet('Coût de non-qualité')
feuille(c, ['Catégorie', 'Montant (€)'], [52, 20], 4)
for r, t in enumerate(['Prévention', 'Évaluation', 'Défaillances internes', 'Défaillances externes'], 2): c[f'A{r}'] = t
libre(c, 'B2:B5'); positif(c, 'B2:B5')
c['A7'] = 'Coût de la non-qualité'; c['B7'] = '=IF(COUNT(B4:B5)=0,"",SUM(B4:B5))'
c['A8'] = 'Coût total d’obtention de la qualité'; c['B8'] = '=IF(COUNT(B2:B5)=0,"",SUM(B2:B5))'
c['A9'] = 'Chiffre d’affaires (à saisir)'; c['B9'].protection = Protection(locked=False)
c['A10'] = 'Part de la non-qualité'; c['B10'] = '=IF(OR(N(B9)<=0,B7=""),"",B7/B9)'; c['B10'].number_format = '0.00%'
c['A12'] = 'Saisis B2 à B5 et B9. Données fictives uniquement.'; proteger(c)
w7.save(OUT / 'pilotage-qualite.xlsx')

# Module 8 : copie de l'épreuve et tableau de bord santé-sécurité.
e8 = json.loads((ROOT / 'data/m08/epreuve.json').read_text())
d = document(e8['titre'], True)
d.add_paragraph(f"Nom ou pseudonyme :        Date :        Durée : {e8['duree']}"); d.add_paragraph(e8['contexte'])
for o in e8['observations']: d.add_paragraph(o, style='List Number 2')
d.add_heading('1. Tout de suite', 1); tableau(d, ['Action', 'Personne alertée', 'Trace'], [['', '', '']] * 3)
d.add_heading('2. Écarts', 1); tableau(d, ['Écart', 'Obligation légale ou système', 'Preuve'], [['', '', '']] * 6)
d.add_heading('3. Plan d’action', 1); tableau(d, ['Action', 'Responsable', 'Échéance', 'Preuve'], [[''] * 4] * 6)
d.add_heading('4. Analyse de l’accident', 1); tableau(d, ['Fait', 'Il a fallu', 'Mesure possible'], [['', '', '']] * 5)
d.add_heading('5. Réponse à l’annonce envisagée', 1); d.add_paragraph(); d.add_paragraph()
d.save(OUT / 'epreuve-8.docx')
w8 = Workbook(); a = w8.active; a.title = 'Actions'
feuille(a, ['Risque ou écart', 'Action', 'Niveau de prévention', 'Responsable', 'Échéance', 'Efficacité vérifiée le', 'Preuve d’efficacité', 'État'], [40, 40, 26, 20, 14, 20, 34, 30])
for r in range(2, 62):
    a[f'H{r}'] = f'=IF(A{r}="","",IF(F{r}<>"",IF(NOT(ISNUMBER(F{r})),"Date invalide",IF(F{r}>TODAY(),"Date de vérification future",IF(TRIM(B{r})="","Action manquante",IF(TRIM(G{r})="","Preuve manquante","Close")))),IF(E{r}="","À planifier",IF(E{r}<TODAY(),"En retard","Ouverte"))))'
    for k in 'EF': a[f'{k}{r}'].number_format = 'dd/mm/yyyy'
liste_choix(a, 'C2:C61', '"Élimination,Substitution,Protection collective,Organisation,Formation et consignes,Équipement individuel"'); [dates(a, p) for p in ('E2:E61', 'F2:F61')]; verrouiller(a, 61, 'H'); rouge(a, 'H2:H61', 'AND(H2<>"",H2<>"Close",H2<>"Ouverte",H2<>"À planifier")')
a['A63'] = MENTION
t = w8.create_sheet('Indicateurs')
feuille(t, ['Période', 'Heures travaillées', 'Accidents avec arrêt', 'Journées perdues', 'Taux de fréquence', 'Taux de gravité'], [20, 20, 22, 20, 20, 18], 12)
for n in range(2, 14):
    t[f'E{n}'] = f'=IF(OR(N(B{n})<=0,C{n}=""),"",ROUND(C{n}*1000000/B{n},1))'; t[f'F{n}'] = f'=IF(OR(N(B{n})<=0,D{n}=""),"",ROUND(D{n}*1000/B{n},2))'
libre(t, 'A2:D13'); positif(t, 'B2:D13'); proteger(t)
w8.save(OUT / 'tableau-sst.xlsx')

# Module 9 : copie de l'épreuve et registre environnemental.
e9 = json.loads((ROOT / 'data/m09/epreuve.json').read_text())
d = document(e9['titre'], True)
d.add_paragraph(f"Nom ou pseudonyme :        Date :        Durée : {e9['duree']}"); d.add_paragraph(e9['contexte'])
for o in e9['observations']: d.add_paragraph(o, style='List Number 2')
d.add_heading('1. Tout de suite', 1); tableau(d, ['Action', 'Personne alertée', 'Trace'], [['', '', '']] * 3)
d.add_heading('2. Fluide frigorigène', 1); tableau(d, ['Calcul', 'Tonnes éq. CO2', 'Périodicité'], [['', '', '']])
d.add_heading('3. Écarts', 1); tableau(d, ['Écart', 'Obligation ou système', 'Preuve'], [['', '', '']] * 5)
d.add_heading('4. Plan d’action', 1); tableau(d, ['Action', 'Responsable', 'Échéance', 'Preuve'], [[''] * 4] * 6)
d.add_heading('5. Ventilation et brochure', 1); d.add_paragraph(); d.add_paragraph()
d.save(OUT / 'epreuve-9.docx')
w9 = Workbook(); a = w9.active; a.title = 'Aspects'
feuille(a, ['Activité', 'Aspect', 'Impact', 'Condition', 'Gravité (1-4)', 'Fréquence (1-4)', 'Maîtrise (1-3)', 'Note', 'Obligation liée', 'Obligation maîtrisée ?', 'Significatif', 'Alerte'], [30, 30, 26, 14, 14, 16, 16, 10, 32, 24, 14, 38])
for r in range(2, 62):
    a[f'H{r}'] = f'=IF(COUNT(E{r}:G{r})<3,"",E{r}*F{r}*G{r})'
    a[f'K{r}'] = f'=IF(B{r}="","",IF(J{r}="Non","Oui",IF(H{r}="","À coter",IF(H{r}>=$B$64,"Oui","Non"))))'
    a[f'L{r}'] = f'=IF(B{r}="","",IF(TRIM(I{r})="","Obligation non renseignée",IF(J{r}="","Maîtrise de l’obligation non évaluée","")))'
a['A63'] = MENTION; a['A64'] = 'Seuil de la note (convention à fixer)'; a['B64'] = 18
a['A65'] = 'Sans obligation après vérification : écrire « Aucune identifiée » et choisir « Sans objet ».'
liste_choix(a, 'D2:D61', '"Normale,Anormale,Urgence"'); liste_choix(a, 'J2:J61', '"Oui,Non,Sans objet"'); positif(a, 'E2:F61', 1, 4); positif(a, 'G2:G61', 1, 3); positif(a, 'B64', 1, 48)
verrouiller(a, 61, 'HKL'); a['B64'].protection = Protection(locked=False); rouge(a, 'L2:L61', 'L2<>""')
g = w9.create_sheet('Fluides')
feuille(g, ['Équipement', 'Famille de gaz', 'Charge (kg)', 'Potentiel (PRP, annexe I)', 'Tonnes éq. CO2', 'Scellé et étiqueté ?', 'Bâtiment résidentiel ?', 'Détection de fuites ?', 'Contrôle d’étanchéité'], [26, 22, 14, 24, 18, 20, 24, 22, 40], 20)
for r in range(2, 22):
    g[f'E{r}'] = f'=IF(OR(B{r}<>"Annexe I",COUNT(C{r}:D{r})<2),"",C{r}*D{r}/1000)'
    g[f'E{r}'].number_format = '0.000'
    # Palier 0 = sous le seuil ; les comparaisons portent sur les valeurs exactes.
    pal = f'IF(B{r}="Annexe I",IF(E{r}>=500,3,IF(E{r}>=50,2,IF(E{r}>=5,1,0))),IF(C{r}>=100,3,IF(C{r}>=10,2,IF(C{r}>=1,1,0))))'
    disp = f'AND(F{r}="Oui",OR(AND(B{r}="Annexe I",N(E{r})<10),AND(B{r}="Annexe II section 1",C{r}<2),AND(G{r}="Oui",C{r}<3)))'
    g[f'I{r}'] = (f'=IF(COUNTA(A{r}:D{r})=0,"",IF(OR(B{r}="",NOT(ISNUMBER(C{r})),AND(B{r}="Annexe I",NOT(ISNUMBER(D{r})))),"À compléter",'
                  f'IF({disp},"Dispensé (hermétique étiqueté)",IF({pal}=0,"Sous le seuil",IF(F{r}="","À compléter : scellé ?",IF(H{r}="","À compléter : détection ?",'
                  f'"Tous les "&IF(H{r}="Oui",CHOOSE({pal},24,12,6),CHOOSE({pal},12,6,3))&" mois"))))))')
liste_choix(g, 'B2:B21', '"Annexe I,Annexe II section 1"'); [liste_choix(g, p, '"Oui,Non"') for p in ('F2:F21', 'G2:G21', 'H2:H21')]
libre(g, 'A2:D21'); libre(g, 'F2:H21'); positif(g, 'C2:D21', 0, 100000); proteger(g)
g['A23'] = 'Règlement (UE) 2024/573, article 5. Vérifier la famille du gaz sur la fiche du fluide ; gaz dans des mousses et cas particuliers : relire le texte.'
w9.save(OUT / 'suivi-environnement.xlsx')

# Module 10 : copie de l'épreuve et suivi des audits.
e10 = json.loads((ROOT / 'data/m10/epreuve.json').read_text())
d = document(e10['titre'], True)
d.add_paragraph(f"Nom ou pseudonyme :        Date :        Durée : {e10['duree']}"); d.add_paragraph(e10['contexte'])
for o in e10['observations']: d.add_paragraph(o, style='List Number 2')
d.add_heading('1. Tout de suite', 1); tableau(d, ['Action', 'Personne alertée', 'Trace'], [['', '', '']] * 3)
d.add_heading('2. Constats', 1); tableau(d, ['Exigence', 'Preuve', 'Écart', 'Classe'], [[''] * 4] * 4)
d.add_heading('3. Calcul', 1); tableau(d, ['Calcul', 'Résultat', 'Limite de la conclusion'], [['', '', '']])
d.add_heading('4. Plan d’action', 1); tableau(d, ['Cause', 'Action', 'Responsable', 'Échéance', 'Vérification'], [[''] * 5] * 5)
d.add_heading('5. Revue de direction et réponse au chef de poste', 1); d.add_paragraph(); d.add_paragraph()
d.save(OUT / 'epreuve-10.docx')
wa = Workbook(); a = wa.active; a.title = 'Programme'
feuille(a, ['Processus', 'Criticité (1-4)', 'Résultat précédent (1-3)', 'Changement (1-3)', 'Score', 'Intervalle (mois)', 'Dernier audit', 'Prochain audit', 'Alerte'], [34, 18, 26, 20, 10, 20, 18, 18, 22], 30)
for r in range(2, 32):
    a[f'E{r}'] = f'=IF(COUNT(B{r}:D{r})<3,"",B{r}*(C{r}+D{r}))'
    a[f'F{r}'] = f'=IF(E{r}="","",IF(E{r}>=16,6,IF(E{r}>=8,12,24)))'
    a[f'H{r}'] = f'=IF(OR(F{r}="",NOT(ISNUMBER(G{r}))),"",EDATE(G{r},F{r}))'
    a[f'I{r}'] = f'=IF(A{r}="","",IF(E{r}="","À coter",IF(H{r}="","À programmer",IF(H{r}<TODAY(),"En retard",""))))'
    for k in 'GH': a[f'{k}{r}'].number_format = 'dd/mm/yyyy'
positif(a, 'B2:B31', 1, 4); positif(a, 'C2:D31', 1, 3); dates(a, 'G2:G31'); verrouiller(a, 31, 'EFHI'); rouge(a, 'I2:I31', 'I2<>""')
a['A33'] = MENTION; a['A34'] = 'Convention pédagogique : à adapter. Elle ne modifie aucune périodicité réglementaire de vérification.'
c = wa.create_sheet('Constats')
feuille(c, ['N°', 'Classe', 'Exigence', 'Preuve', 'Cause', 'Action', 'Responsable', 'Échéance', 'Action faite le', 'Preuve d’efficacité', 'Efficacité vérifiée le', 'État'], [8, 18, 34, 34, 30, 30, 18, 14, 18, 30, 24, 26], 60)
for r in range(2, 62):
    nc = f'AND(LEFT(B{r},3)="Non",TRIM(E{r})="")'
    c[f'L{r}'] = (f'=IF(COUNTA(B{r}:D{r})=0,"",IF(B{r}="","Classe manquante",IF(OR(TRIM(C{r})="",TRIM(D{r})=""),"Constat incomplet",IF(B{r}="Point fort","Sans action",'
                  f'IF({nc},"Cause manquante",IF(TRIM(F{r})="","Action manquante",IF(I{r}="",IF(NOT(ISNUMBER(H{r})),"À planifier",IF(H{r}<TODAY(),"En retard","Ouvert")),'
                  f'IF(OR(NOT(ISNUMBER(I{r})),N(I{r})>TODAY()),"Date invalide",IF(K{r}="","Efficacité à vérifier",IF(OR(NOT(ISNUMBER(K{r})),N(K{r})>TODAY(),N(K{r})<N(I{r})),"Date invalide",'
                  f'IF(TRIM(J{r})="","Preuve manquante","Soldé")))))))))))')
    for k in 'HIK': c[f'{k}{r}'].number_format = 'dd/mm/yyyy'
liste_choix(c, 'B2:B61', '"Non-conformité majeure,Non-conformité mineure,Observation,Point fort"'); [dates(c, p) for p in ('H2:H61', 'I2:I61', 'K2:K61')]; verrouiller(c, 61, 'L'); rouge(c, 'L2:L61', 'AND(L2<>"",L2<>"Soldé",L2<>"Ouvert",L2<>"Sans action")')
o = wa.create_sheet('Conformité')
feuille(o, ['Obligation', 'Référence', 'Preuve', 'Responsable', 'Évaluée le', 'Résultat', 'Alerte'], [38, 26, 34, 18, 16, 18, 30], 40)
for r in range(2, 42):
    o[f'G{r}'] = (f'=IF(A{r}="","",IF(F{r}="","Résultat manquant",IF(N(E{r})>TODAY(),"Date future",IF(F{r}="Non évalué","À évaluer",'
                  f'IF(OR(TRIM(C{r})="",NOT(ISNUMBER(E{r}))),"Preuve datée manquante",IF(F{r}="Non conforme","Action à suivre",""))))))')
    o[f'E{r}'].number_format = 'dd/mm/yyyy'
liste_choix(o, 'F2:F41', '"Conforme,Non conforme,Non évalué"'); dates(o, 'E2:E41'); verrouiller(o, 41, 'G'); rouge(o, 'G2:G41', 'G2<>""')
sy = wa.create_sheet('Synthèse')
feuille(sy, ['Mesure', 'Nombre'], [36, 14], 1)
for i, (nom, formule) in enumerate([
    ('Constats en retard', '=COUNTIF(Constats!L2:L61,"En retard")'), ('Constats soldés', '=COUNTIF(Constats!L2:L61,"Soldé")'),
    ('Causes manquantes', '=COUNTIF(Constats!L2:L61,"Cause manquante")'), ('Efficacité à vérifier', '=COUNTIF(Constats!L2:L61,"Efficacité à vérifier")'),
    ('Obligations conformes avec preuve', '=COUNTIFS(Conformité!F2:F41,"Conforme",Conformité!G2:G41,"")'), ('Obligations non conformes', '=COUNTIF(Conformité!F2:F41,"Non conforme")'),
    ('Obligations non évaluées', '=COUNTIF(Conformité!F2:F41,"Non évalué")'), ('Audits en retard', '=COUNTIF(Programme!I2:I31,"En retard")')], 2):
    sy[f'A{i}'] = nom; sy[f'B{i}'] = formule
proteger(sy)
wa.save(OUT / 'suivi-audits.xlsx')
