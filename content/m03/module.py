C = 'consulté le 26/12/2026'
def R(t, u): return {'titre': t, 'url': u, 'date': C}
def T(a): return R(f'Code du travail, article {a}', 'https://code.travail.gouv.fr/code-du-travail/' + a.lower())
REF = {a.lower(): T(a) for a in 'L4121-2 L4121-3 L4121-3-1 R4121-1 R4121-1-1 R4121-2 R4121-4 R4741-1 L2312-27 L8115-1 L8115-3 L2317-1'.split()}
REF.update({
 'loi2026': R('Loi n° 2026-534 du 25 juin 2026, amende DUERP (présentation Tennaxia)', 'https://www.tennaxia.com/blog/creation-de-sanctions-administratives-en-cas-dabsence-de-document-unique'),
 'sp': R('Service-public, document unique d’évaluation des risques (DUERP)', 'https://entreprendre.service-public.gouv.fr/vosdroits/F35360'),
 'inrs': R('INRS, document unique d’évaluation des risques', 'https://www.inrs.fr/demarche/document-unique'),
 'ed840': R('INRS ED 840, évaluation des risques : aide au repérage', 'https://inrs.fr/dam/inrs/CataloguePapier/ED/TI-ED-840.pdf'),
 'ed6564': R('INRS ED 6564, le document unique', 'https://www.inrs.fr/dam/inrs/CataloguePapier/ED/TI-ED-6564.pdf'),
 'portail': R('Réponse du ministère du Travail sur le portail de dépôt (synthèse Swim Legal)', 'https://www.swim.legal/blog/reforme-document-unique-reponse-ministere-travail'),
})
DUREE = '3 h'
TEMPS = [['Lecture et prise de notes', '1 h'], ['Exercices et cas, réponses écrites avant le corrigé', '40 min'], ['Livrable à refaire et atelier numérique', '20 min'], ['Production personnelle', '1 h']]
def K(i, titre, obj, retenir, refs): return {'id': i, 'titre': titre, 'objectifs': obj, 'retenir': retenir, 'refs': refs}
COURS = [
 K('3-1', 'La démarche d’évaluation et les unités de travail', ['Distinguer danger, exposition et risque', 'Préparer une évaluation', 'Découper un site en unités de travail', 'Appliquer les principes de prévention'], ['Une phrase de risque dit la source, l’exposition et la conséquence.', 'L’unité de travail regroupe des conditions comparables.', 'Supprimer et protéger collectivement avant d’équiper.'], 'l4121-3 r4121-1 l4121-2 inrs sp'),
 K('3-2', 'Observer le travail réel', ['Distinguer travail prescrit et travail réel', 'Mener une observation et un entretien', 'Repérer les familles de risques', 'Rédiger des faits sans jugement'], ['Un écart est une information, pas une faute.', 'Trois sources : observer, écouter, lire.', 'Aucune donnée de santé ni nom dans les constats.'], 'ed840 inrs'),
 K('3-3', 'Coter et hiérarchiser', ['Écrire une règle de cotation', 'Calculer notes et résiduel', 'Connaître les limites d’une matrice', 'Hiérarchiser avec la gravité'], ['La note ordonne, elle ne mesure pas.', 'Mise en sécurité, puis gravité 4, puis note.', 'Une justification cite un fait.'], 'l4121-3 l4121-2 inrs'),
 K('3-4', 'Construire et mettre à jour le DUERP', ['Citer le contenu du document unique', 'Connaître les déclencheurs de mise à jour', 'Organiser conservation et accès', 'Rédiger une ligne utile'], ['Au moins annuel à partir de 11 salariés, et à chaque changement important.', 'Versions conservées 40 ans au moins.', 'CSE consulté, lorsqu’il existe, sur le document et ses mises à jour.', 'Aucune donnée médicale.'], 'r4121-1 r4121-1-1 r4121-2 r4121-4 l4121-3-1 l4121-3 r4741-1 l8115-1 l8115-3 loi2026 sp ed6564 portail'),
 K('3-5', 'Du DUERP au programme de prévention', ['Choisir entre liste d’actions et PAPRIPACT', 'Définir une mesure vérifiable', 'Arbitrer un budget', 'Suivre et vérifier l’efficacité'], ['50 salariés et plus : programme annuel.', 'Indicateur de résultat, pas seulement de moyen.', 'Un danger immédiat n’attend pas le budget.'], 'l4121-3-1 l2312-27 l4121-2 sp inrs'),
]
def TPx(i, titre, duree, livrable, contexte, consignes, corrige, grille): return {'id': i, 'titre': titre, 'duree': duree, 'livrable': livrable, 'contexte': contexte, 'consignes': consignes, 'corrige': corrige, 'grille': grille}
TP = [
 TPx('m3tp1', 'TP 1 : découper et repérer', '1 h 45', 'Unités de travail et 10 phrases de risque',
  'Centre d’affaires des Tilleuls (fictif) : 30 salariés, accueil, bureaux, une cuisine partagée, un local d’archives en sous-sol, un technicien de maintenance, un agent de sécurité la nuit.',
  ['Propose 5 à 6 unités de travail et justifie le découpage.', 'Écris 10 risques en phrases complètes.', 'Indique pour chacun les personnes exposées.', 'Note 3 informations à aller chercher.'],
  ['Unités possibles : accueil, bureaux, cuisine partagée, archives, maintenance, sécurité de nuit.', 'Exemples : chute dans l’escalier du sous-sol en portant un carton ; électrisation du technicien lors d’un dépannage ; agression de l’agent d’accueil ; absence de secours pour l’agent seul la nuit ; brûlure à la bouilloire ; troubles liés à l’écran.', 'À chercher : accidents et presque accidents, fiches de données de sécurité des produits, rapports de vérification électrique et incendie.'],
  ['Chaque salarié appartient à une unité', 'Le travail de nuit est traité', 'Chaque phrase dit source, exposition et conséquence', 'Les prestataires sont pris en compte', 'Des informations manquantes sont listées']),
 TPx('m3tp2', 'TP 2 : construire le DUERP', '1 h 45', 'Un document unique de 8 lignes dans le simulateur ou le tableur',
  'Tertiaire du Canal (fictif), 62 salariés. Constats : agent seul la nuit sans alarme ; accès toiture sans protection ; câbles devant une armoire ; piétons sur la rampe du parking ; eau près d’un tableau électrique ; reflets sur les écrans ; cartons dans l’escalier ; produit d’entretien transvasé sans étiquette.',
  ['Saisis les 8 situations par unité de travail.', 'Cote et justifie chacune.', 'Signale les mises en sécurité immédiates.', 'Exporte le document et relis l’ordre des priorités.'],
  ['Mises en sécurité immédiates : eau près du tableau (accès empêché, personne habilitée), agent seul sans alarme, issue ou escalier encombré.', 'Gravité 4 : toiture, électricité, heurt sur la rampe, agent isolé.', 'Produit transvasé : retirer le contenant non identifié, contenant d’origine étiqueté, fiche de données de sécurité.', 'Deux cotations différentes peuvent être justes si le fait cité les soutient ; l’ordre gravité 4 d’abord doit être respecté.'],
  ['8 lignes avec unité et phrase complète', 'Une justification factuelle par cotation', 'Les mises en sécurité sont signalées', 'Personne non habilitée : aucune manipulation électrique', 'La gravité 4 passe avant la note']),
 TPx('m3tp3', 'TP 3 : bâtir le PAPRIPACT', '1 h 45', 'Un programme de 5 mesures et une note d’arbitrage',
  'Suite du TP 2. Budget fictif : 10 000 euros. Devis fictifs : garde-corps 6 800 ; alarme travailleur isolé 2 400 ; réparation de la fuite 600 ; cheminement piéton 900 ; stores 1 900 ; rangement des câbles 250.',
  ['Choisis les mesures et justifie.', 'Pour chacune : conditions, coût, responsable, échéance, indicateur de résultat.', 'Dis ce que tu reportes et comment tu protèges en attendant.'],
  ['Total des devis : 12 850 euros, au-delà du budget.', 'Gravités 4 : 6 800 + 2 400 + 600 + 900 = 10 700, qui dépasse déjà de 700 : on ne supprime pas, on demande une rallonge écrite ou une tranche, avec accès toiture interdit ou protégé en attendant.', 'Câbles (250) : faisable vite, à arbitrer avec la demande de rallonge ; stores reportés avec une organisation provisoire.'],
  ['Le total est calculé juste', 'Aucun danger grave laissé sans protection', 'Chaque mesure a un indicateur de résultat', 'Le report est écrit et daté', 'La demande à la direction est claire']),
]
EXAMEN = []
def Q(c, q, bonne, autres, ex):
    i = len([x for x in EXAMEN if x['cours'] == c]) % 4
    o = autres[:]; o.insert(i, bonne)
    EXAMEN.append({'q': q, 'options': o, 'bonne': i, 'explication': ex, 'cours': c})
def lot(c, l):
    for q in l: Q(c, q[0], q[1], q[2], q[3])
lot('3-1', [
 ('Un « danger » est :', 'ce qui peut causer un dommage', ['une note de 1 à 16', 'un accident déjà survenu', 'une amende'], 'Le risque naît de l’exposition.'),
 ('Quelle phrase de risque est complète ?', 'Chute dans l’escalier en portant un carton, avec fracture possible', ['Escalier', 'Manque d’attention', 'Sécurité des locaux'], 'Source, exposition, conséquence.'),
 ('Une unité de travail est :', 'un regroupement de conditions d’exposition comparables', ['obligatoirement un service', 'une seule personne', 'un étage entier'], 'Notion à comprendre largement.'),
 ('Le document unique est dû à partir de :', '1 salarié', ['11 salariés', '50 salariés', '300 salariés'], 'Dès le premier salarié.'),
 ('Quelle mesure passe en priorité ?', 'La protection collective', ['Le gant', 'L’affiche', 'La signature d’une consigne'], 'Article L4121-2.'),
 ('L’inventaire du document unique est organisé :', 'par unité de travail', ['par salaire', 'par date d’embauche', 'par fournisseur'], 'Article R4121-1.'),
 ('Le premier principe de prévention est :', 'éviter les risques', ['équiper chacun', 'informer par courriel', 'assurer l’entreprise'], 'Article L4121-2.'),
 ('Les résultats de l’évaluation tiennent compte de l’exposition différenciée selon :', 'le sexe', ['la nationalité', 'le salaire', 'la religion'], 'Article L4121-3.')])
lot('3-2', [
 ('Le travail réel est :', 'ce que la personne fait pour réussir malgré les aléas', ['la fiche de poste', 'le contrat', 'le règlement intérieur'], 'À distinguer du prescrit.'),
 ('Quelle question ouvre l’entretien ?', 'Qu’est-ce qui vous gêne dans cette tâche ?', ['Vous respectez la consigne ?', 'Tout va bien ?', 'Vous portez les gants ?'], 'Question ouverte.'),
 ('Lequel est un fait ?', 'La porte est tenue ouverte par un extincteur', ['L’équipe est négligente', 'L’agent s’en moque', 'Le site est mal tenu'], 'Observable.'),
 ('Devant un danger grave et immédiat pendant l’observation :', 'on arrête et on agit', ['on note et on continue', 'on attend le rapport annuel', 'on photographie seulement'], 'La sécurité d’abord.'),
 ('Un écart à la consigne est d’abord :', 'une information sur le travail', ['une faute certaine', 'un motif de sanction immédiate', 'sans intérêt'], 'On cherche la cause.'),
 ('Pour le bruit, faute de certitude, on :', 'prévoit un mesurage par une personne compétente', ['devine une valeur', 'l’ignore', 'demande à une IA la valeur du site'], 'Pas de valeur inventée.'),
 ('Que ne met-on pas dans les constats ?', 'L’état de santé d’une personne nommée', ['Le lieu', 'L’heure', 'L’activité'], 'Vie privée.'),
 ('La brochure INRS ED 840 est :', 'une aide au repérage des risques', ['un document unique prêt à signer', 'une loi', 'une certification'], 'Aide, pas modèle imposé.')])
lot('3-3', [
 ('Gravité 3 et fréquence 4 donnent :', '12', ['7', '34', '1'], '3 × 4.'),
 ('À traiter d’abord, hors mise en sécurité :', 'gravité 4, fréquence 1', ['gravité 2, fréquence 4', 'gravité 1, fréquence 4', 'gravité 3, fréquence 2'], 'La gravité 4 passe devant.'),
 ('Brut 8, maîtrise partielle : résiduel pédagogique ?', '6', ['8', '4', '2'], '8 × 0,75.'),
 ('La matrice est :', 'un choix de l’entreprise, à écrire', ['une grille imposée par la loi', 'une norme obligatoire', 'un calcul du juge'], 'Aucune grille imposée.'),
 ('Deux évaluateurs divergent. Tu :', 'retournes aux faits sur le terrain', ['fais la moyenne', 'gardes la note la plus basse', 'supprimes la ligne'], 'La moyenne cache le désaccord.'),
 ('Une note de 8 comparée à 4 signifie :', 'un rang plus élevé, sans rapport de proportion', ['un danger exactement double', 'un coût double', 'deux victimes'], 'Échelle ordinale.'),
 ('Le résiduel peut-il faire descendre la priorité d’une gravité 4 ?', 'Non', ['Oui, avec une affiche', 'Oui, sans accident récent', 'Oui, la nuit'], 'Règle QHSE Lab.'),
 ('Une bonne justification est :', 'deux presque accidents depuis juin', ['ça me semble élevé', 'comme d’habitude', 'note demandée par le chef'], 'Un fait.')])
lot('3-4', [
 ('Mise à jour au moins annuelle à partir de :', '11 salariés', ['1 salarié', '50 salariés', '300 salariés'], 'Article R4121-2.'),
 ('Autre déclencheur de mise à jour :', 'un aménagement important des conditions de travail', ['un changement de logo', 'un nouvel exercice comptable seulement', 'les vacances'], 'Article R4121-2.'),
 ('Les versions sont conservées au moins :', '40 ans', ['1 an', '5 ans', '10 ans'], 'Conservation longue.'),
 ('À chaque mise à jour, le document est transmis :', 'au service de prévention et de santé au travail', ['au client', 'à la presse', 'au tribunal'], 'Article L4121-3-1.'),
 ('Le portail national de dépôt :', 'n’a pas été mis en service', ['est obligatoire chaque mois', 'remplace le document', 'est géré par l’INRS'], 'À suivre dans la veille.'),
 ('Que ne contient jamais le document ?', 'Le diagnostic d’un salarié', ['L’unité de travail', 'La cotation', 'L’action prévue'], 'Aucune donnée médicale.'),
 ('Lorsqu’un CSE existe, sur la mise à jour du document unique, il :', 'est consulté', ['n’est informé qu’après un accident', 'n’a aucun rôle sous 50 salariés', 'signe à la place de l’employeur'], 'Article L4121-3.'),
 ('Un salarié veut consulter le document :', 'il y a accès selon les modalités affichées', ['seul le directeur peut le lire', 'il doit porter plainte', 'après dix ans'], 'Article R4121-4.')])
lot('3-5', [
 ('Le PAPRIPACT concerne les entreprises d’au moins :', '50 salariés', ['1 salarié', '11 salariés', '1 000 salariés'], 'Article L4121-3-1.'),
 ('En dessous de ce seuil, on consigne :', 'une liste d’actions dans le document unique', ['rien', 'seulement le budget', 'une certification'], 'Article L4121-3-1.'),
 ('Le programme annuel comprend notamment :', 'coûts estimés, indicateurs et calendrier', ['les salaires', 'les diagnostics', 'les notes d’examen'], 'Article L4121-3-1.'),
 ('Quel est un indicateur de résultat ?', 'Alerte reçue en tout point lors de l’essai', ['Appareils achetés', 'Affiches posées', 'Réunions tenues'], 'Il montre l’effet.'),
 ('Danger grave et budget épuisé :', 'arrêter ou isoler en attendant la mesure', ['attendre l’an prochain', 'baisser la gravité', 'retirer la ligne'], 'La protection n’attend pas.'),
 ('11 actions faites sur 18 : avancement ?', 'environ 61 %', ['18 %', '39 %', '11 %'], '11 ÷ 18.'),
 ('Une action est close quand :', 'son efficacité est vérifiée', ['le devis est demandé', 'la réunion est finie', 'le courriel est envoyé'], 'Vérifier sur le terrain.'),
 ('Le CSE, à partir de 50 salariés, sur le programme annuel :', 'est consulté', ['n’est jamais informé', 'décide seul', 'le finance'], 'Article L2312-27.')])
def F(c, titre, points, questions): return {'cours': c, 'titre': titre, 'points': points, 'questions': questions}
plus = [['Préparer : pilote, périmètre, documents, méthode, calendrier.'], ['Moments à observer : nuit, pointe, fin de vacation, intervention rare.'], ['Échelle pédagogique 1 à 4 ; faible, modéré, élevé, critique.'], ['Accès : salariés, CSE, santé au travail, inspection, Carsat.'], ['Une mesure : quoi, qui, coût, date, indicateur, preuve.']]
qr = [[['Danger ou risque : un câble ?', 'Le câble sous tension est un danger.']], [['Deux sources à croiser avec l’observation ?', 'La parole et les écrits.']], [['4 × 2 et 2 × 4 : même priorité ?', 'Non : la gravité 4 d’abord.']], [['Durée de conservation ?', 'Au moins 40 ans.']], [['Seuil du PAPRIPACT ?', '50 salariés.']]]
FICHES = [F(k['id'], k['titre'], k['retenir'] + p, q) for k, p, q in zip(COURS, plus, qr)]
for t in TP[1:]: t['simulateur'] = '#/duerp'
GLOSSAIRE = [{'terme': t, 'definition': d} for t, d in [
 ('Unité de travail', 'Ensemble de situations où les personnes sont exposées à des conditions comparables.'), ('Situation d’exposition', 'Moment où une personne est au contact d’un danger.'),
 ('Travail prescrit', 'Ce que les consignes demandent de faire.'), ('Travail réel', 'Ce qui est effectivement fait, avec les aléas.'),
 ('Gravité', 'Importance du dommage possible.'), ('Fréquence d’exposition', 'Nombre d’occasions où la personne est exposée.'),
 ('Risque résiduel', 'Risque qui reste après les mesures existantes.'), ('PAPRIPACT', 'Programme annuel de prévention des risques professionnels et d’amélioration des conditions de travail.'),
 ('Indicateur de résultat', 'Mesure de l’effet obtenu sur le risque.'), ('Indicateur de moyen', 'Mesure de ce qui a été mis en œuvre.'),
 ('Travailleur isolé', 'Personne hors de vue et de voix des autres, sans secours rapide possible.'), ('Coactivité', 'Présence d’activités de plusieurs entreprises au même endroit.')]]
def cr(b, p, t, e=False): return {'bloc': b, 'points': p, 'texte': t, 'eliminatoire': e}
EPREUVE = {'titre': 'Épreuve pratique de fin de module 3', 'duree': '2 h', 'seuil': 14,
 'contexte': 'Résidence d’affaires Saint-Éloi (fictive) : 58 salariés, un immeuble de 6 étages, parking souterrain, accueil ouvert de 7 h à 21 h, un agent seul la nuit. Budget de prévention fictif : 9 000 euros. Le document unique date de 30 mois.',
 'observations': ['L’agent de nuit n’a aucun moyen d’alerte au sous-sol.', 'Une porte coupe-feu est maintenue ouverte par une cale.', 'L’accueil subit des agressions verbales chaque semaine, sans consigne.', 'Un technicien monte en toiture par une échelle sans protection.', 'Des cartons d’archives sont portés à la main sur deux étages.', 'Un étage a été réaménagé en espace ouvert il y a six mois.'],
 'consignes': ['Dis ce que tu fais tout de suite.', 'Découpe en unités de travail et rédige le document unique dans le simulateur ou le tableur.', 'Construis le PAPRIPACT avec le budget. Devis fictifs : alarme 2 400, échelle à crinoline ou accès sécurisé 5 500, chariot monte-escalier 1 800, fermeture automatique de porte 700, formation accueil 1 200.', 'Rédige une note d’une page à la direction et au CSE.'],
 'criteres': [cr('BC07', 2, 'La cale est retirée et la porte coupe-feu refermée tout de suite', True), cr('BC05', 2, 'L’agent de nuit reçoit un moyen d’alerte immédiat, même provisoire', True),
  cr('BC07', 2, 'Les unités de travail couvrent nuit, accueil, maintenance et bureaux'), cr('BC07', 2, 'Chaque risque est une phrase complète et justifiée'), cr('BC07', 2, 'Les gravités 4 passent devant'),
  cr('BC06', 2, 'La mise à jour en retard et le réaménagement sont traités'), cr('BC06', 2, 'Le PAPRIPACT a coûts, responsables, échéances et indicateurs de résultat'), cr('BC06', 2, 'Le dépassement de budget est calculé et arbitré'),
  cr('BC09', 2, 'La consultation du CSE est prévue'), cr('BC09', 2, 'La note est claire, factuelle, sur une page')],
 'competences': {'BC05': 'Agir en responsabilité', 'BC06': 'Mettre en place une démarche QHSSE', 'BC07': 'Analyser les risques', 'BC09': 'Communiquer sur la démarche'},
 'corrige': ['Tout de suite : retirer la cale ; donner à l’agent une radio ou un dispositif testé au sous-sol et organiser le secours ; interdire la montée en toiture tant que l’accès n’est pas sûr.', 'Unités : accueil, bureaux dont espace ouvert, maintenance et toiture, archives et logistique, sécurité de nuit, parking.', 'Total des devis : 2 400 + 5 500 + 1 800 + 700 + 1 200 = 11 600 euros, soit 2 600 de plus que le budget.', 'Gravité 4 d’abord : alarme, accès toiture, porte. Total 8 600. Reste 400 : formation accueil et chariot demandés en complément, avec mesures provisoires (consigne d’alerte à l’accueil, portages limités et à deux).', 'Le document de 30 mois doit être mis à jour : périodicité annuelle dépassée et aménagement important. Consultation du CSE sur le document et le programme.'],
 'modeles': [['modeles/epreuve-3.docx', 'Copie à remplir (DOCX)'], ['modeles/duerp.xlsx', 'DUERP et PAPRIPACT (XLSX)']], 'simulateur': '#/duerp'}

# Corrigés intégralement remplis des TP.
def tab(legende, tete, lignes): return {'legende': legende, 'tete': tete, 'lignes': [l.split('|') for l in lignes]}
TP[0]['tableaux'] = [
 tab('Les six unités de travail', ['Unité', 'Qui', 'Quand et où', 'Pourquoi à part'], [
  'Accueil|Agent d’accueil|Jour, hall|Contact avec le public', 'Bureaux|24 salariés|Jour, étages|Travail sur écran', 'Cuisine partagée|Tous|Midi, pause|Brûlures et sols', 'Archives|Personnel administratif|Ponctuel, sous-sol|Escalier et manutention', 'Maintenance|Technicien|Jour, locaux techniques|Électricité et hauteur', 'Sécurité de nuit|Agent seul|Nuit, tout le site|Isolement']),
 tab('Les dix phrases de risque', ['N°', 'Unité', 'Risque : source, exposition, conséquence', 'Personnes exposées'], [
  '1|Accueil|Agression lors d’un refus d’accès, avec blessure ou choc émotionnel|Agent d’accueil', '2|Accueil|Chute sur le hall mouillé par temps de pluie, avec entorse|Accueil et occupants', '3|Bureaux|Douleurs par travail prolongé sur un écran mal réglé|Salariés de bureau', '4|Bureaux|Chute sur un câble dans un passage, avec fracture|Occupants',
  '5|Cuisine|Brûlure par eau bouillante en manipulant la bouilloire|Tous', '6|Archives|Chute dans l’escalier en portant un carton|Personnel administratif', '7|Archives|Évacuation bloquée par des cartons devant la porte en cas de feu|Personnes au sous-sol', '8|Maintenance|Électrisation lors d’un dépannage sur une armoire|Technicien', '9|Maintenance|Chute d’un escabeau lors du changement d’un luminaire|Technicien', '10|Sécurité de nuit|Absence de secours en cas de malaise pendant une ronde|Agent de nuit']),
 tab('Les trois informations à chercher', ['Information', 'Où la trouver', 'Qui la demande', 'Pour quand'], [
  'Accidents et presque accidents sur 3 ans|Registre et déclarations|Responsable sécurité|15/01/2027', 'Produits utilisés et fiches de données de sécurité|Prestataire de ménage|Services généraux|15/01/2027', 'Rapports de vérification électrique et incendie|Registre de sécurité|Responsable maintenance|22/01/2027'])]
TP[1]['tableaux'] = [
 tab('DUERP rempli : risques et cotation', ['N°', 'Unité', 'Risque', 'G', 'F', 'Note', 'Priorité', 'Justification'], [
  '1|Sécurité de nuit|Absence de secours pour l’agent seul sans alarme|4|4|16|0, immédiate|Seul chaque nuit, aucun moyen d’alerte',
  '2|Maintenance|Électrisation près d’un tableau avec eau au sol|4|2|8|0, immédiate|Fuite vue à côté du tableau, passage des rondes',
  '3|Archives|Chute et évacuation gênée par des cartons dans l’escalier|3|3|9|0, immédiate|Escalier servant à évacuer, encombré chaque semaine',
  '4|Parking|Heurt d’un piéton par un véhicule sur la rampe|4|3|12|1, gravité 4|Rampe empruntée chaque semaine par les piétons',
  '5|Toiture|Chute de hauteur à la ventilation|4|2|8|1, gravité 4|Accès mensuel sans garde-corps',
  '6|Locaux techniques|Chute sur des câbles devant une armoire|2|4|8|3, élevé|Passage quotidien',
  '7|Entretien|Brûlure ou intoxication par un produit sans étiquette|3|3|9|3, élevé|Flacon transvasé utilisé chaque semaine',
  '8|Bureaux|Fatigue visuelle due aux reflets sur les écrans|1|4|4|4, modéré|Gêne signalée chaque jour']),
 tab('DUERP rempli : actions (personnes, mesure, suivi)', ['N°', 'Personnes', 'Mesure', 'Responsable', 'Échéance', 'Coût (euros)', 'Indicateur de résultat'], [
  '1|Agents de nuit|Radio tout de suite, puis alarme travailleur isolé|Responsable sécurité|31/01/2027|2 400|Alerte reçue sur tout le parcours',
  '2|Technicien, agents|Accès empêché, personne habilitée, réparation de la fuite|Responsable maintenance|26/12/2026|600|Sol sec et contrôle écrit',
  '3|Personnel, occupants|Dégager l’escalier, déplacer le stockage|Services généraux|26/12/2026|0|Aucun carton lors des rondes du mois',
  '4|Salariés, agents|Cheminement piéton marqué et séparé|Services généraux|28/02/2027|900|Aucun piéton observé sur la voie des véhicules',
  '5|Technicien, prestataires|Accès interdit sans protection, puis garde-corps|Directeur technique|31/03/2027|6 800|Accès protégé et vérifié',
  '6|Technicien, agents|Ranger et fixer les câbles|Responsable maintenance|15/01/2027|250|Passage libre à chaque ronde',
  '7|Personnel d’entretien|Retirer le flacon, contenants d’origine, fiche de données de sécurité|Prestataire et services généraux|26/12/2026|50|100 % des contenants étiquetés',
  '8|Personnel administratif|Stores et repositionnement des postes|Services généraux|30/06/2027|1 900|Reflets disparus à l’observation'])]
TP[1]['corrige'].append('Consultation : le projet est présenté au CSE pour avis avant validation, puis transmis au service de prévention et de santé au travail.')
TP[2]['tableaux'] = [
 tab('PAPRIPACT rempli : les 5 mesures', ['Risque', 'Mesure', 'Conditions et ressources', 'Coût (euros)', 'Responsable', 'Échéance', 'Indicateur de résultat'], [
  'Agent isolé, G4|Alarme travailleur isolé|Essais sur tout le parcours, procédure de secours|2 400|Responsable sécurité|31/01/2027|Alerte reçue partout, délai testé',
  'Eau près du tableau, G4|Réparation de la fuite|Personne habilitée, accès empêché jusque-là|600|Responsable maintenance|31/12/2026|Sol sec après contrôle à 1 mois',
  'Heurt sur la rampe, G4|Cheminement piéton|Travaux hors pointe, information des usagers|900|Services généraux|28/02/2027|Aucun piéton sur la voie à l’observation',
  'Chute en toiture, G4|Garde-corps|Entreprise qualifiée, plan de prévention|6 800|Directeur technique|31/03/2027|Accès protégé et vérifié',
  'Câbles, élevé|Rangement et fixation|Intervention interne, 2 heures|250|Responsable maintenance|15/01/2027|Passage libre à chaque ronde']),
 tab('Budget', ['Ligne', 'Montant (euros)'], ['Total des 5 mesures|10 950', 'Budget disponible|10 000', 'Complément à demander|950', 'Reporté : stores|1 900'])]
TP[2]['corrige'] = ['Note d’arbitrage remplie. Objet : programme de prévention 2027. « Quatre risques de gravité 4 coûtent 10 700 euros pour un budget de 10 000. Avec le rangement des câbles, le programme atteint 10 950 euros. Je demande un complément de 950 euros avant le 15 janvier 2027. »',
 '« En cas de refus : le garde-corps passe en seconde tranche datée ; d’ici là, l’accès à la toiture reste interdit et toute intervention est reportée ou faite avec un moyen d’accès protégé et vérifié. »',
 '« Stores reportés au second semestre : les postes gênés sont déplacés ou tournés. Le programme est soumis à la consultation du CSE. »']
