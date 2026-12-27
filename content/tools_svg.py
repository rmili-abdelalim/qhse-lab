"""Génère les schémas img/*.svg (360 px de large, lisibles sur téléphone)."""
import pathlib, textwrap
from xml.sax.saxutils import escape
ROOT = pathlib.Path(__file__).parent.parent / 'img'; ROOT.mkdir(exist_ok=True)
E, D, B, R, V, J, O, N = '#14213D', '#46536F', '#1747C2', '#B3261E', '#8FD3AE', '#F2B705', '#F08A35', '#FFFFFF'
def txt(x, y, s, size=13, fill=E, anchor='start', bold=False, w=None):
    lines = textwrap.wrap(s, w) if w else [s]
    return ''.join(f'<text x="{x}" y="{y+i*size*1.25:.0f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{700 if bold else 400}">{escape(l)}</text>' for i, l in enumerate(lines))
def box(x, y, w, h, fill=N, stroke=E, sw=1): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def line(x1, y1, x2, y2, c=E, sw=1.5, dash=''): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" stroke-dasharray="{dash}"/>'
def down(x, y1, y2): return line(x, y1, x, y2-6) + f'<path d="M{x-5} {y2-7}L{x} {y2}L{x+5} {y2-7}Z" fill="{E}"/>'
def save(nom, h, body): (ROOT / f'{nom}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {h}" width="360" height="{h}" font-family="Verdana, sans-serif">{box(0,0,360,h,N,N)}{body}</svg>')

s = box(80, 135, 200, 60, E) + txt(180, 160, 'Fuite de produit', 14, N, 'middle', True) + txt(180, 180, 'dans un local technique', 12, N, 'middle')
for x, y, t, q, lx, ly in [(10, 10, 'Qualité', 'La prestation est-elle conforme ?', 130, 135), (190, 10, 'Santé', 'Quelqu’un respire-t-il le produit ?', 230, 135), (10, 240, 'Sécurité', 'Quelqu’un peut-il glisser ?', 130, 195), (190, 240, 'Environnement', 'Le produit rejoint-il l’eau ?', 230, 195)]:
    s += box(x, y, 160, 80, N, B, 2) + txt(x+10, y+24, t, 15, B, bold=True) + txt(x+10, y+46, q, 12, w=21) + line(lx, ly, x+80, y+80 if y < 100 else y)
save('domaines', 330, s)

s = ''
for i, (t, c, q) in enumerate([('Décider', E, 'Employeur, et encadrement avec délégation'), ('Conseiller', B, 'Préventeur, service de santé au travail, INRS, Carsat ou Cramif'), ('Représenter', '#146B44', 'CSE : le personnel'), ('Contrôler', R, 'Inspection du travail, Carsat ou Cramif ; certificateur pour un système volontaire')]):
    y = 10 + i*86
    s += box(10, y, 340, 76, N, c, 2) + box(10, y, 110, 76, c, c) + txt(65, y+43, t, 14, N, 'middle', True) + txt(130, y+24, q, 12, w=30)
save('acteurs', 354, s)

s = ''
for i, (t, q) in enumerate([('Danger', 'Un bidon de solvant'), ('Exposition', 'Un agent l’utilise, fenêtre fermée'), ('Événement', 'Les vapeurs s’accumulent'), ('Dommage', 'Malaise, intoxication')]):
    y = 10 + i*100
    s += box(50, y, 200, 58, N, R if i == 3 else E, 2) + txt(150, y+25, t, 15, R if i == 3 else E, 'middle', True) + txt(150, y+45, q, 12, D, 'middle')
    if i < 3: s += down(150, y+58, y+100)
for i, t in enumerate(['Substituer le produit', 'Ventiler', 'Détecter, secourir']):
    y = 88 + i*100
    s += line(125, y, 175, y, B, 6) + txt(185, y+4, t, 12, B, bold=True)
save('risque', 372, s)

s = txt(180, 20, 'Gravité (vers le haut) × fréquence (vers la droite)', 11, D, 'middle')
for g in range(4, 0, -1):
    for f in range(1, 5):
        n = g*f; c = R if n >= 12 else O if n >= 8 else J if n >= 4 else V
        x, y = 20+(f-1)*80, 32+(4-g)*44
        s += box(x, y, 80, 44, c, N, 2) + txt(x+10, y+28, str(n), 18, N if n >= 12 else E, bold=True)
for x, y, l in [(75, 54, 'A'), (315, 186, 'B')]:
    s += f'<circle cx="{x}" cy="{y}" r="14" fill="{N}" stroke="{E}" stroke-width="3"/>' + txt(x, y+5, l, 14, E, 'middle', True)
s += txt(20, 232, 'A : chute mortelle très rare, 4 × 1 = 4', 12) + txt(20, 252, 'B : coupure bénigne chaque jour, 1 × 4 = 4', 12) + txt(20, 278, 'Gravité 4 : à examiner en premier.', 13, R, bold=True)
save('limites', 292, s)

s = box(10, 10, 340, 240, '#F3F6FA', E, 3) + txt(20, 32, 'Atelier, bâtiment C', 13, bold=True)
s += box(230, 20, 110, 80, N) + txt(285, 82, 'Compresseurs', 11, D, 'middle') + box(20, 180, 110, 55, N) + txt(75, 220, 'Établi', 11, D, 'middle')
s += line(20, 140, 340, 140, E, 3, '8 5') + txt(245, 158, 'Rallonge', 11, D) + txt(190, 205, 'Allée', 11, D) + box(90, 55, 40, 40, J) + txt(110, 112, 'Escabeau, 3 m', 11, D, 'middle')
for x, y, n in [(110, 75, 1), (75, 192, 2), (180, 140, 3), (285, 55, 4)]:
    s += f'<circle cx="{x}" cy="{y}" r="13" fill="{R}"/>' + txt(x, y+5, str(n), 14, N, 'middle', True)
s += txt(20, 272, '1 hauteur   2 dégraissant   3 rallonge   4 bruit', 12)
save('plan', 284, s)

s = txt(10, 20, 'Le plus efficace', 13, '#146B44', bold=True)
for i, (t, q) in enumerate([('Supprimer le risque', 'Commande depuis le sol'), ('Remplacer', 'Produit moins dangereux'), ('Protéger tout le monde', 'Garde-corps, capotage'), ('Organiser et instruire', 'Consigne, formation, rotation'), ('Protéger la personne', 'Lunettes, harnais')]):
    y, x = 32+i*58, 10+i*22
    s += box(x, y, 340-i*22, 52, N, B, 2) + box(x, y, 8, 52, B, B) + txt(x+18, y+22, t, 14, E, bold=True) + txt(x+18, y+41, q, 12, D)
s += txt(10, 342, 'Le plus dépendant des comportements', 13, R, bold=True)
save('hierarchie', 356, s)

s = f'<path d="M10 300L350 190L350 300Z" fill="#C3CEE0"/>'
cx, cy, r = 165, 130, 112
for (dx, dy, c, t, q, tx, ty) in [(0, -1, B, 'Planifier', 'P', -52, -52), (1, 0, E, 'Faire', 'D', 52, -52), (0, 1, '#146B44', 'Vérifier', 'C', 52, 52), (-1, 0, R, 'Agir', 'A', -52, 52)]:
    p = {'P': (-r, 0, 0, -r), 'D': (0, -r, r, 0), 'C': (r, 0, 0, r), 'A': (0, r, -r, 0)}[q]
    s += f'<path d="M{cx} {cy}L{cx+p[0]} {cy+p[1]}A{r} {r} 0 0 1 {cx+p[2]} {cy+p[3]}Z" fill="{c}" stroke="{N}" stroke-width="4"/>' + txt(cx+tx, cy+ty+5, t, 14, N, 'middle', True)
s += f'<path d="M196 248L252 230L240 262Z" fill="{J}" stroke="{E}" stroke-width="2"/>' + txt(256, 255, 'Standard', 13, E, bold=True) + txt(180, 324, 'Puis on recommence un cran plus haut.', 12, D, 'middle')
save('pdca', 336, s)

def n(x, y, w, t, c=E): return box(x, y, w, 56, N, c, 2) + txt(x+w/2, y+23, t, 12, E, 'middle', False, int(w/8))
s = n(100, 10, 160, 'Chute avec douleur au poignet', R)
s += line(180, 66, 180, 86) + line(90, 86, 270, 86) + line(90, 86, 90, 106) + line(270, 86, 270, 106)
s += n(10, 106, 160, 'Sol mouillé') + n(190, 106, 160, 'Passage emprunté par la salariée')
s += line(90, 162, 90, 186) + line(90, 186, 270, 186) + line(90, 186, 90, 206) + line(270, 186, 270, 206)
s += n(10, 206, 160, 'Fuite du meuble réfrigéré') + n(190, 206, 160, 'Fuite non réparée')
s += line(270, 262, 270, 306) + line(90, 262, 90, 306)
s += n(10, 306, 160, 'Joint usé, non contrôlé') + n(190, 306, 160, 'Signalements oraux sans trace')
s += txt(180, 386, 'Du dommage vers les faits antérieurs.', 12, D, 'middle')
save('arbre', 398, s)

# Module 2
def pile(nom, lignes, h=46):
    s = ''
    for i, (t, c) in enumerate(lignes):
        w = 180 + i*(160/max(1, len(lignes)-1)); x = (360-w)/2
        s += box(x, 8+i*h, w, h-6, N, c, 2) + txt(180, 8+i*h+25, t, 12, E, 'middle', True)
    save(nom, len(lignes)*h+10, s)
pile('sources', [('Constitution', E), ('Europe et international', E), ('Loi', B), ('Décrets et arrêtés', B), ('Conventions et accords', '#146B44'), ('Règlement intérieur et consignes', '#146B44')])
def colonnes(nom, titre, items, pied):
    s = box(10, 8, 340, 34, E, E) + txt(180, 30, titre, 14, N, 'middle', True)
    for i, (t, q) in enumerate(items):
        x = 10+i*116
        s += box(x, 52, 108, 120, N, B, 2) + txt(x+54, 76, t, 13, B, 'middle', True) + txt(x+8, 100, q, 11, w=14)
    s += box(10, 182, 340, 34, J, E) + txt(180, 204, pied, 12, E, 'middle', True)
    save(nom, 226, s)
colonnes('obligations', 'Obligation de l’employeur', [('Prévenir', 'Supprimer et réduire les risques'), ('Former', 'Informer et former au poste'), ('Organiser', 'Des moyens adaptés et suivis')], 'Socle : le document unique')
colonnes('responsabilites', 'Un accident, trois voies', [('Pénale', 'Punir une infraction'), ('Réparation', 'Indemniser la victime'), ('Discipline', 'Dans l’entreprise')], 'Juges et buts différents')
s = ''
for i, (t, c, q) in enumerate([('Employeur', E, 'Décide et répond'), ('CSE', '#146B44', 'Représente, alerte'), ('Salarié compétent', B, 'Conseille en interne'), ('Santé au travail', B, 'Suit et conseille'), ('Inspection du travail', R, 'Contrôle'), ('Carsat ou Cramif', R, 'Conseille et contrôle')]):
    y = 8+i*50
    s += box(10, y, 340, 44, N, c, 2) + box(10, y, 10, 44, c, c) + txt(30, y+27, t, 13, E, bold=True) + txt(340, y+27, q, 12, D, 'end')
save('instances', 312, s)
s = ''
for i, (t, q) in enumerate([('24 h', 'Le salarié informe l’employeur'), ('48 h', 'L’employeur déclare (hors dimanches et fériés)'), ('10 j francs', 'Réserves motivées possibles après la déclaration')]):
    y = 10+i*82
    s += box(10, y, 100, 62, E, E) + txt(60, y+37, t, 16, N, 'middle', True) + box(110, y, 240, 62, N, E, 2) + txt(122, y+26, q, 12, w=30)
    if i < 2: s += down(60, y+62, y+82)
save('delais', 246, s)

# Module 3
def etapes(nom, items, pied, fleches=True):
    s = ''
    for i, t in enumerate(items):
        y = 8+i*52
        s += box(30, y, 300, 38, N, B, 2) + txt(180, y+24, t, 13, E, 'middle', True)
        if fleches and i < len(items)-1: s += down(180, y+38, y+52)
    y = 8+len(items)*52
    s += box(10, y, 340, 34, J, E) + txt(180, y+22, pied, 12, E, 'middle', True)
    save(nom, y+42, s)
etapes('demarche', ['1. Préparer', '2. Découper en unités', '3. Identifier et analyser', '4. Décider les actions', '5. Suivre et mettre à jour'], 'Puis on recommence')
colonnes('observation', 'Le travail réel', [('Observer', 'Gestes, lieux, moments'), ('Écouter', 'Les personnes au travail'), ('Lire', 'Accidents, rapports, registres')], 'Croiser les trois')
etapes('contenu', ['Inventaire par unité', 'Cotation et justification', 'Actions de prévention', 'Données d’exposition', 'Date et version'], 'Conservé au moins 40 ans')
s = ''
for i, g in enumerate((4, 3, 2, 1)):
    s += txt(30, 34+i*54, str(g), 14, E, 'middle', True)
    for f in range(1, 5):
        n = g*f; c = '#B3261E' if n >= 12 else '#F08A35' if n >= 8 else '#F2B705' if n >= 4 else '#8FD3AE'
        s += box(50+(f-1)*76, 6+i*54, 72, 50, c, c) + txt(86+(f-1)*76, 37+i*54, str(n), 18, N if n >= 12 else E, 'middle', True)
for f in range(1, 5): s += txt(86+(f-1)*76, 238, str(f), 14, E, 'middle', True)
s += txt(180, 260, 'Gravité vers le haut, fréquence vers la droite', 12, D, 'middle')
save('matrice', 272, s)
etapes('programme', ['Priorités', 'Mesures et moyens', 'Calendrier', 'Réalisation', 'Vérification d’efficacité'], 'Retour au document unique')

# Module 4
etapes('suivi', ['Embauche : visite', 'Suivi périodique', 'Reprise après certains arrêts', 'Mi-carrière', 'Visite à la demande'], 'Secret médical')
colonnes('ergonomie', 'Analyser un poste', [('Personne', 'Capacités variées'), ('Tâche', 'Gestes, attention, temps'), ('Cadre', 'Ambiance, organisation')], 'Partir de l’activité réelle')
colonnes('tms', 'Causes des TMS', [('Physiques', 'Efforts, répétition, postures'), ('Organisation', 'Cadence, récupération'), ('Psychosocial', 'Pression, soutien')], 'Agir à la source')
etapes('rps', ['Intensité et temps de travail', 'Exigences émotionnelles', 'Manque d’autonomie', 'Rapports sociaux dégradés', 'Conflits de valeurs', 'Insécurité de la situation'], 'Six familles de facteurs', False)
etapes('nuit', ['Limiter la nuit au nécessaire', 'Construire le cycle', 'Pauses avec relève', 'Organiser les tâches', 'Protéger repos et trajet'], 'Prévention collective')

# Module 5
etapes('chimique', ['1. Supprimer ou substituer', '2. Travailler en système clos', '3. Capter à la source', '4. Organiser', '5. Protéger la personne'], 'Du collectif vers l’individuel')
colonnes('physiques', 'Où agir', [('Source', 'Machine, entretien, réglage'), ('Trajet', 'Capotage, écran, distance'), ('Personne', 'Durée, protecteur')], 'D’abord près de la source')
etapes('biologique', ['Réservoir', 'Porte de sortie', 'Transmission', 'Porte d’entrée', 'Personne exposée'], 'Rompre un maillon')
colonnes('accidents', 'Accidents soudains', [('Électricité', 'Habiliter, consigner'), ('Hauteur', 'Protection collective'), ('Circulation', 'Séparer piétons et engins')], 'Machines : protecteurs en place')
etapes('mesure', ['Poser la question', 'Préparer la mesure', 'Comparer', 'Agir', 'Vérifier'], 'Une mesure sert à décider')

# Module 6
etapes('coordination', ['Prévenir', 'Organiser', 'Contrôler', 'Rendre compte'], 'Puis améliorer')
colonnes('regimes', 'Quels textes ?', [('Travail', 'Employeur, Code du travail'), ('ERP', 'Public admis, type et catégorie'), ('IGH', 'Plus de 28 m ou 50 m')], 'Les régimes se cumulent')
etapes('scenario', ['Prévenir l’allumage', 'Détecter', 'Alarmer', 'Contenir', 'Désenfumer', 'Évacuer'], 'Plusieurs barrières')
etapes('travaux', ['Inspection et plan', 'Permis de feu', 'Surveillance', 'Remise en service', 'Clôture tracée'], 'Protection compensée')
etapes('crise', ['Alerter', 'Protéger', 'Activer la cellule', 'Tracer', 'Communiquer', 'Reprendre et apprendre'], 'Faits, heures, décisions')
etapes('qualite', ['Comprendre le besoin', 'Planifier', 'Réaliser', 'Vérifier', 'Corriger et améliorer'], 'Le client en entrée et en sortie')
etapes('iso9001', ['4 Contexte', '5 Direction', '6 Planification', '7 Support', '8 Réalisation', '9 Évaluation', '10 Amélioration'], 'Articles 4 à 10', False)
etapes('processus', ['Entrées', 'Activités', 'Sorties', 'Contrôle et preuve'], 'Un pilote, un indicateur')
etapes('nc', ['Détecter', 'Contenir', 'Chercher la cause', 'Agir', 'Vérifier l’efficacité'], 'Clore sur preuve')
colonnes('qse', 'Un seul système', [('Qualité', 'ISO 9001 : conformité et client'), ('Sécurité', 'ISO 45001 : santé au travail'), ('Environnement', 'ISO 14001 : impacts')], 'Exigences communes, risques distincts')
colonnes('sst-versions', 'Quelle édition ?', [('En vigueur', 'ISO 45001:2018 et amendement 2024'), ('En projet', 'ISO/DIS 45001, texte non final'), ('Attendue', 'Nouvelle édition prévue en 2027')], 'On applique l’édition publiée')
etapes('participation', ['Informer', 'Consulter', 'Faire participer', 'Décider', 'Rendre compte'], 'Sans crainte de représailles')
etapes('hierarchie', ['Supprimer le danger', 'Substituer', 'Protections collectives', 'Organisation et consignes', 'Équipements individuels'], 'Du plus efficace au moins efficace')
etapes('soustraitance', ['Choisir', 'Informer', 'Inspection commune', 'Coordonner', 'Contrôler et réceptionner'], 'Un plan quand il est requis')
etapes('arbre', ['Secourir et préserver', 'Recueillir les faits', 'Construire l’arbre', 'Choisir les mesures', 'Vérifier et partager'], 'Des faits, pas des fautes')
etapes('iso14001', ['Contexte', 'Aspects et impacts', 'Objectifs et actions', 'Maîtrise au quotidien', 'Mesurer et revoir'], 'Puis on améliore')
etapes('cycledevie', ['Acheter', 'Transporter', 'Installer et exploiter', 'Maintenir', 'Déposer et traiter'], 'Regarder avant et après le site', fleches=True)
etapes('dechets', ['Éviter', 'Réemployer', 'Recycler', 'Valoriser', 'Éliminer'], 'L’ordre de priorité des déchets')
colonnes('rse', 'Trois choses différentes', [('ISO 14001', 'Exigences d’un système, avec certificat'), ('ISO 26000', 'Lignes directrices RSE, sans certification'), ('CSRD', 'Obligation de rapport pour les très grandes entreprises')], 'Ne pas les confondre')
etapes('audit', ['Programmer', 'Préparer', 'Recueillir les preuves', 'Constater', 'Suivre'], 'Puis on ajuste le programme')
etapes('preparation', ['Objectif', 'Périmètre et critères', 'Documents', 'Plan d’audit', 'Liste de questions'], 'Avant d’entrer dans le local')
etapes('entretien', ['Accueillir', 'Questionner', 'Écouter', 'Faire montrer', 'Reformuler'], 'Dire, montrer, écrire')
etapes('constat', ['Exigence', 'Preuve', 'Écart', 'Risque', 'Suite à donner'], 'Un constat se vérifie')
etapes('amelioration', ['Obligations', 'Évaluation', 'Décisions', 'Actions', 'Nouvelle évaluation'], 'La boucle recommence')
etapes('indicateur', ['Question', 'Définition', 'Données', 'Calcul', 'Décision'], 'On part de la question')
etapes('probleme', ['Décrire', 'Trier', 'Chercher les causes', 'Agir', 'Vérifier'], 'Pas de solution avant la description')
etapes('pedagogie', ['Besoin', 'Objectif', 'Séance', 'Évaluation', 'Suivi sur le terrain'], 'Ce que la personne sait faire ensuite')
etapes('changement', ['Expliquer', 'Écouter', 'Tester', 'Accompagner', 'Ancrer'], 'Avec ceux qui le vivent')
etapes('projet', ['Cadrer', 'Découper', 'Planifier', 'Piloter', 'Réceptionner'], 'Définir « terminé » dès le début')

# Module 12
etapes('donnees', ['Finalité', 'Données utiles', 'Accès limité', 'Durée', 'Suppression'], 'Ne collecter que l’utile')
etapes('tableaubord', ['Saisie', 'Contrôle', 'Calcul', 'Affichage', 'Décision'], 'On ne saisit jamais un résultat')
etapes('python', ['Lire', 'Contrôler', 'Calculer', 'Écrire', 'Vérifier'], 'L’original reste intact')
etapes('ia', ['Demander', 'Vérifier', 'Corriger', 'Assumer', 'Tracer'], 'Une personne répond du contenu')
etapes('automatisation', ['Règle', 'Déclencheur', 'Contrôle', 'Alerte', 'Décision'], 'L’alerte prépare, la personne décide')
