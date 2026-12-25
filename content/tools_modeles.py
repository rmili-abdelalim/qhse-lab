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
