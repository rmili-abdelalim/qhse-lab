C = 'consulté le 27/12/2026'
def R(t, u): return {'titre': t, 'url': u, 'date': C}
CT = lambda a: R(f'Code du travail, article {a}', 'https://code.travail.gouv.fr/code-du-travail/' + a.lower())
REF = {a.lower(): CT(a) for a in 'L4121-1 L4121-2 L4121-3 L4131-1 L4131-3 L4132-1 R4121-5 R4512-6 R4512-13 L4644-1 L2311-2 L2312-5 L2312-13 R4121-1 R4121-2 R4227-39 R4511-5 R4511-6 R4512-2 R4512-7'.split()}
REF.update({
 'i45': R('ISO 45001:2018, fiche officielle ISO', 'https://www.iso.org/standard/63787.html'),
 'amd': R('ISO 45001:2018/Amd 1:2024, fiche officielle ISO', 'https://www.iso.org/standard/88428.html'),
 'dis': R('ISO/DIS 45001, révision en préparation (non applicable)', 'https://www.iso.org/standard/45001/rev'),
 'at': R('INRS, analyse des accidents du travail', 'https://www.inrs.fr/demarche/analyse-accidents-travail/ce-qu-il-faut-retenir.html'),
 'ed6163': R('INRS ED 6163, la méthode de l’arbre des causes', 'https://www.inrs.fr/dam/inrs/CataloguePapier/ED/TI-ED-6163.pdf'),
 'p9': R('INRS, les neuf principes généraux de prévention', 'https://www.inrs.fr/demarche/principes-generaux/introduction.html'),
 'r441-3': R('Code de la sécurité sociale, article R441-3 (Légifrance)', 'https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000038423383'),
})
TEMPS = [['Lecture et prise de notes', '1 h'], ['Exercices et cas, réponses écrites avant le corrigé', '45 min'], ['Livrable à refaire', '20 min'], ['Production personnelle', '25 min']]
def K(i, titre, obj, retenir, refs): return {'id': i, 'titre': titre, 'objectifs': obj, 'retenir': retenir, 'refs': refs}
COURS = [
 K('8-1', 'Structure commune et contexte', ['Distinguer édition en vigueur et projet', 'Situer la norme par rapport à la loi', 'Analyser le contexte d’un service de sécurité', 'Définir un périmètre'], ['En vigueur : ISO 45001:2018 et amendement 2024.', 'La révision attendue en 2027 n’est pas applicable.', 'La certification ne remplace aucune obligation légale.', 'La nuit et les intervenants entrent dans le périmètre.'], 'i45 amd dis l4121-1 l4121-2 l4121-3'),
 K('8-2', 'Leadership et participation', ['Reconnaître un engagement réel', 'Distinguer consultation et participation', 'Situer le CSE et le droit de retrait', 'Faire remonter les signalements'], ['La direction reste redevable.', 'On consulte avant de décider.', 'Le CSE est consulté sur le document unique.', 'Danger grave et imminent : alerte et droit de retrait, sans créer un tel danger pour autrui.', 'Zéro signalement n’est pas une bonne nouvelle en soi.'], 'l4132-1 l4644-1 l2311-2 l2312-5 l2312-13 l4121-3 l4131-1 l4131-3'),
 K('8-3', 'Planification et exigences légales', ['Identifier dangers et risques', 'Relier système et document unique', 'Tenir un registre d’obligations', 'Appliquer la hiérarchie des mesures'], ['Le danger peut nuire ; le risque combine exposition et gravité.', 'Mise à jour annuelle du document unique dès onze salariés, et lors des changements.', 'Évaluer la conformité avec preuve et date.', 'Supprimer avant d’équiper.'], 'r4121-1 r4121-2 r4227-39 l4121-2 p9'),
 K('8-4', 'Maîtrise opérationnelle et sous-traitance', ['Maîtriser les changements', 'Coordonner les entreprises extérieures', 'Cadrer permis et consignation', 'Préparer les urgences'], ['L’entreprise utilisatrice coordonne, chaque employeur protège son personnel.', 'Inspection commune préalable.', 'Plan requis si des risques d’interférence existent ; écrit obligatoire à 400 heures ou pour travaux dangereux.', 'De nuit : personne sans secours possible à bref délai.', 'Un permis ne couvre pas une situation qui a changé.'], 'r4511-5 r4511-6 r4512-2 r4512-6 r4512-7 r4512-13'),
 K('8-5', 'Analyse des accidents', ['Agir dans les premières heures', 'Respecter les délais de déclaration', 'Construire un arbre des causes', 'Choisir et vérifier les mesures'], ['Secourir et protéger d’abord.', 'Salarié : 24 h ; employeur : 48 h hors dimanches et jours fériés.', 'Accident mortel : inspection du travail immédiatement, au plus tard sous 12 h.', 'Des faits, pas des jugements.', 'Plusieurs causes donnent plusieurs points d’action.', 'Fréquence et gravité varient fort sur de petits effectifs.'], 'r441-3 r4121-5 at ed6163'),
]
def tab(legende, tete, lignes): return {'legende': legende, 'tete': tete, 'lignes': [l.split('|') for l in lignes]}
def TPx(i, titre, duree, livrable, contexte, consignes, corrige, grille, tableaux, **plus): return {'id': i, 'titre': titre, 'duree': duree, 'livrable': livrable, 'contexte': contexte, 'consignes': consignes, 'corrige': corrige, 'grille': grille, 'tableaux': tableaux, **plus}
X = ['modeles/tableau-sst.xlsx', 'Tableau de bord santé-sécurité (XLSX)']
TP = [
 TPx('m8tp1', 'TP 1 : écarts et programme santé-sécurité', '1 h 20', 'Un diagnostic et trois actions planifiées',
  'Trois Quais Services (fictif), 24 salariés. Document unique daté de 20 mois ; aucune évaluation des obligations ; politique signée ; agents de nuit jamais consultés.',
  ['Sépare obligations légales et exigences de la norme.', 'Liste quatre écarts avec leur preuve.', 'Choisis trois actions avec responsable et date.', 'Écris ce que tu ne peux pas encore conclure.'],
  ['Obligation en retard : mise à jour du document unique (au moins annuelle dès onze salariés).', 'Écarts système : obligations non évaluées, consultation absente, politique sans suivi.', 'Actions : mettre à jour avec les agents de jour et de nuit et consulter le CSE ; créer le registre d’obligations ; fixer des objectifs et une revue.', 'On ne conclut pas sur la conformité des locaux sans les vérifications et observations.'],
  ['Le retard du document unique est traité comme une obligation', 'Les agents de nuit sont associés', 'Chaque action a un responsable et une date', 'Les limites sont écrites'],
  [tab('Programme', ['Action', 'Responsable et date'], ['Document unique avec les équipes|Coordinateur, 31 janvier', 'Registre d’obligations évalué|Coordinateur, 28 février', 'Revue avec objectifs|Direction, 31 mars'])], fichier=X),
 TPx('m8tp2', 'TP 2 : analyser une chute pendant la ronde', '1 h 20', 'Un arbre des causes et un plan d’action',
  'Fictif. À 3 h, un agent chute dans l’escalier B. Câble d’un chantier au sol, deux luminaires éteints signalés depuis douze jours, ronde avec un carton de consommables dans les bras. Entorse, 10 jours d’arrêt.',
  ['Joue le scénario des premières heures.', 'Liste les faits sans jugement.', 'Construis l’arbre avec ses conjonctions.', 'Propose des mesures à plusieurs niveaux et leur vérification.'],
  ['Déclaration : par la victime sous 24 h, par l’employeur sous 48 h hors dimanches et jours fériés.', 'Entorse, chute, pied sur le câble et marche peu visible, mains occupées à vérifier comme facteur.', 'Câble : alimentation provisoire et passage non protégé. Éclairage : défaut signalé et non traité.', 'Mesures : retirer le câble et rétablir l’éclairage (immédiat) ; délai de dépannage et contrôle des chantiers (fond) ; éviter le port de charges pendant la ronde.'],
  ['Aucun jugement sur la personne dans l’arbre', 'Au moins une conjonction', 'Mesures sur l’éclairage, le câble et l’organisation', 'Efficacité avec date et vérificateur'],
  [tab('Actions', ['Mesure', 'Niveau et vérification'], ['Câble supprimé ou protégé|Suppression, contrôle quotidien du chantier', 'Éclairage rétabli et délai fixé|Technique, contrôle à 2 mois', 'Ronde mains libres|Organisation, observation de nuit'])],
  simulateur='#/scenario/accident', libelle='Lancer le scénario d’accident', fichier=X),
 TPx('m8tp3', 'TP 3 : autoriser ou arrêter une intervention', '1 h 20', 'Une décision écrite et ses conditions de reprise',
  'Fictif. Un mainteneur et un sous-traitant non annoncé arrivent à 22 h pour changer un moteur de désenfumage en toiture.',
  ['Joue le scénario d’intervention.', 'Liste les points bloquants.', 'Écris la décision et qui la prend.', 'Définis les conditions de reprise.'],
  ['Bloquant : sous-traitant non coordonné, pas d’inspection commune ni d’information, habilitations et travail en hauteur non vérifiés, désenfumage perdu sans compensation.', 'Décision : démarrage suspendu par la personne désignée ; protection provisoire selon l’analyse.', 'Travail isolé de nuit : aucun travailleur en un point où il ne pourrait être secouru à bref délai (R4512-13).', 'Reprise : entreprises identifiées, inspection, plan si requis, habilitations, consignation, compensation, essai après travaux.'],
  ['L’urgence ne valide pas seule le démarrage', 'La protection incendie perdue est traitée', 'Le décideur est nommé', 'La reprise inclut un essai'],
  [tab('Décision', ['Rubrique', 'Contenu'], ['Décision|Suspendu à 22 h 15', 'Qui|Cadre d’astreinte désigné', 'Protection|Mesures pour la circulation concernée', 'Reprise|Dossier complet et essai final'])],
  simulateur='#/scenario/intervention', libelle='Lancer le scénario d’intervention', fichier=X),
]
EXAMEN = []
def lot(c, qs):
    for q, bonne, autres, expl in qs:
        o = list(autres); p = len(EXAMEN) % 4; o.insert(p, bonne)
        EXAMEN.append({'cours': c, 'q': q, 'options': o, 'bonne': p, 'explication': expl})
lot('8-1', [
 ('Quel texte ISO s’applique fin décembre 2026 ?', 'ISO 45001:2018 avec l’amendement 1:2024', ['ISO 45001:2027', 'ISO/DIS 45001', 'L’OHSAS 18001 seule'], 'La révision n’est pas publiée.'),
 ('Que peut-on faire d’un projet DIS ?', 'Une veille, sans affirmer de conformité', ['Le certifier', 'L’imposer aux prestataires comme norme', 'Le substituer à la loi'], 'Le texte peut changer.'),
 ('Sur quoi porte l’amendement de 2024 ?', 'Le changement climatique dans le contexte', ['L’intelligence artificielle', 'Le document unique', 'Le bruit'], 'Il ajoute une prise en compte du climat.'),
 ('La certification ISO 45001 est-elle obligatoire par la loi ?', 'Non, elle est volontaire', ['Oui pour tous', 'Oui dès onze salariés', 'Oui pour les ERP'], 'Un contrat peut néanmoins la demander.'),
 ('Quel article pose l’obligation de protéger la santé physique et mentale ?', 'L4121-1', ['L2311-2', 'R4512-7', 'R441-3'], 'Obligation de l’employeur.'),
 ('38 000 heures dont 40 % de nuit : heures de nuit ?', '15 200', ['13 300', '22 800', '1 520'], '38 000 × 0,40.'),
 ('Le périmètre peut-il écarter les rondes de nuit à risque ?', 'Non, elles relèvent de l’activité couverte', ['Oui pour simplifier', 'Oui si aucune plainte', 'Oui la première année'], 'Le périmètre doit être sincère.'),
 ('Les obligations légales s’appliquent-elles sans certification ?', 'Oui', ['Non', 'Seulement après audit', 'Seulement aux grandes entreprises'], 'La loi ne dépend pas de la norme.'),
])
lot('8-2', [
 ('Consulter signifie ?', 'Demander un avis avant de décider', ['Informer après coup', 'Afficher la décision', 'Voter à la place de la direction'], 'L’avis doit pouvoir influencer.'),
 ('Nommer un préventeur transfère-t-il la redevabilité de la direction ?', 'Non', ['Oui totalement', 'Oui pour les accidents', 'Oui si écrit'], 'La direction reste redevable.'),
 ('Sur quoi le CSE est-il consulté ?', 'Le document unique et ses mises à jour', ['Les salaires individuels seuls', 'Le choix du logo', 'Les dossiers médicaux'], 'Article L4121-3.'),
 ('Quand peut-on se retirer d’une situation ?', 'Face à un danger grave et imminent, motif raisonnable', ['Pour tout désaccord', 'Après accord écrit du chef', 'Jamais de nuit'], 'Articles L4131-1 et L4131-3.'),
 ('12 réponses sous 7 jours pour 18 signalements ?', '66,7 %', ['150 %', '60 %', '33,3 %'], '12 ÷ 18.'),
 ('Aucun signalement pendant un an : que conclure ?', 'Vérifier si les personnes osent et savent signaler', ['Le risque a disparu', 'Le système est parfait', 'On supprime le formulaire'], 'Un silence peut être un symptôme.'),
 ('Moyen d’alerte qui ne passe pas au sous-sol ?', 'Protection provisoire immédiate puis correction', ['Attendre la revue annuelle', 'Demander plus de prudence', 'Noter sans agir'], 'Le risque existe maintenant.'),
 ('Quelle limite le droit de retrait a-t-il envers autrui ?', 'Ne pas créer pour autrui un nouveau danger grave et imminent', ['Attendre l’accord du chef', 'Rester seul sur place', 'Aucune limite'], 'Article L4132-1.'),
])
lot('8-3', [
 ('Qu’est-ce qu’un danger ?', 'Ce qui peut blesser ou altérer la santé', ['Une note de cotation', 'Un accident déjà survenu', 'Une obligation légale'], 'Le risque ajoute exposition et gravité.'),
 ('Mise à jour minimale du document unique à 24 salariés ?', 'Au moins chaque année, et lors des changements', ['Tous les cinq ans', 'Seulement après un accident', 'Tous les deux ans'], 'Article R4121-2.'),
 ('Première mesure dans la hiérarchie ?', 'Éliminer le danger', ['Distribuer un équipement', 'Afficher une consigne', 'Former'], 'On remonte la liste.'),
 ('Que doit montrer une évaluation de conformité ?', 'Une preuve, une date et un résultat', ['La mention conforme seule', 'Un avis oral', 'Le certificat du fournisseur'], 'Sinon rien n’est évalué.'),
 ('Gravité 3 et fréquence 4 ?', '12', ['7', '34', '1'], 'Produit des deux, convention d’entreprise.'),
 ('Remplacer un escabeau par une perche, c’est ?', 'Supprimer le travail en hauteur', ['Une protection individuelle', 'Une consigne', 'Une formation'], 'Haut de la hiérarchie.'),
 ('Le système de management remplace-t-il le document unique ?', 'Non, il s’appuie dessus', ['Oui', 'Oui après certification', 'Oui pour les bureaux'], 'Une seule évaluation cohérente.'),
 ('Pourquoi ne pas fixer le seul objectif zéro accident ?', 'Il peut pousser à sous-déclarer', ['Il est illégal', 'Il est trop facile', 'Il coûte trop cher'], 'Ajouter des objectifs de moyens.'),
])
lot('8-4', [
 ('Qui assure la coordination générale ?', 'L’entreprise utilisatrice', ['Le sous-traitant le plus gros', 'La commission de sécurité', 'L’assureur'], 'Article R4511-5.'),
 ('Qui protège le personnel du prestataire ?', 'Son employeur reste responsable', ['Uniquement l’entreprise utilisatrice', 'Le CSE du client', 'Personne'], 'Article R4511-6.'),
 ('Quand a lieu l’inspection commune ?', 'Avant le début des travaux', ['Après la réception', 'En cas d’accident', 'Une fois par an'], 'Article R4512-2.'),
 ('Seuil d’heures du plan de prévention écrit ?', '400 heures sur douze mois au plus', ['40 heures', '1 600 heures', '400 jours'], 'Ou travaux dangereux listés.'),
 ('150 + 180 + 90 heures pour la même opération ?', '420 heures, seuil dépassé', ['180 heures, seuil non atteint', '330 heures', '150 heures'], 'On raisonne sur l’opération.'),
 ('La situation change après la signature du permis ?', 'On arrête et on réévalue', ['Le permis reste valable', 'On continue prudemment', 'On signe après'], 'Le permis décrit des conditions.'),
 ('Sous-traitant non annoncé de nuit ?', 'Ne pas démarrer sans coordination, vérifications et secours organisé', ['Laisser faire', 'Lui prêter un badge et continuer', 'Signer le permis en blanc'], 'La coordination précède le travail.'),
 ('Des risques d’interférence existent, l’opération dure 3 heures sans travaux dangereux listés ?', 'Un plan de prévention est requis, l’écrit n’est pas imposé', ['Aucun plan n’est requis', 'L’écrit est obligatoire', 'Seul le permis de feu compte'], 'R4512-6 et R4512-7 répondent à deux questions.'),
])
lot('8-5', [
 ('Première priorité après un accident ?', 'Secourir et protéger', ['Remplir l’arbre', 'Chercher un responsable', 'Appeler le journaliste'], 'L’analyse vient après.'),
 ('Délai de déclaration par l’employeur ?', '48 heures hors dimanches et jours fériés', ['24 heures calendaires', '7 jours', '1 mois'], 'Article R441-3.'),
 ('Lequel est un fait ?', 'Deux luminaires étaient éteints', ['Il était négligent', 'L’escalier est mal conçu par nature', 'Il aurait dû faire attention'], 'Un fait s’observe.'),
 ('Conjonction dans un arbre ?', 'Plusieurs faits nécessaires ensemble pour en produire un', ['Une seule cause', 'Une sanction', 'Un indicateur'], 'Câble et marche peu visible.'),
 ('2 accidents avec arrêt, 38 000 heures : taux de fréquence ?', '52,6', ['5,3', '19', '0,79'], '2 × 1 000 000 ÷ 38 000.'),
 ('30 journées perdues, 38 000 heures : taux de gravité ?', '0,79', ['7,9', '1,27', '52,6'], '30 × 1 000 ÷ 38 000.'),
 ('Presque-accident grave en puissance ?', 'On l’analyse', ['On l’ignore', 'On attend un blessé', 'On sanctionne le témoin'], 'Le potentiel justifie l’analyse.'),
 ('Accident mortel : quand informer l’inspection du travail ?', 'Immédiatement, au plus tard dans les 12 heures', ['Sous 48 heures', 'Après l’analyse interne', 'Sous un mois'], 'Article R4121-5, en plus de la déclaration à la caisse.'),
])
qr = [
 [['Édition en vigueur ?', '2018 et amendement 2024.'], ['Révision ?', 'Projet, attendue en 2027, non applicable.'], ['Certification et loi ?', 'La première ne remplace pas la seconde.']],
 [['Consulter quand ?', 'Avant de décider.'], ['Retrait ?', 'Danger grave et imminent, sans créer pour autrui un nouveau danger grave et imminent.'], ['Rôle de la direction ?', 'Redevable, moyens, arbitrage.']],
 [['Danger ou risque ?', 'Source de dommage ; probabilité et gravité.'], ['Document unique dès 11 salariés ?', 'Au moins annuel.'], ['Premier niveau ?', 'Éliminer.']],
 [['Qui coordonne ?', 'L’entreprise utilisatrice.'], ['Plan ou écrit ?', 'Plan si interférence ; écrit à 400 h ou travaux dangereux.'], ['Après travaux ?', 'Essai et remise en service.']],
 [['Délais ?', '24 h salarié, 48 h employeur ; décès : inspection sous 12 h.'], ['Arbre : départ ?', 'Le dommage.'], ['Fréquence ?', 'AT avec arrêt × 1 000 000 ÷ heures.']],
]
def F(cours, titre, points, questions): return {'cours': cours, 'titre': titre, 'points': points, 'questions': questions}
FICHES = [F(k['id'], k['titre'], k['retenir'], q) for k, q in zip(COURS, qr)]
GLOSSAIRE = [{'terme': t, 'definition': d} for t, d in [
 ('SMSST', 'Système de management de la santé et de la sécurité au travail.'), ('Travailleur (ISO 45001)', 'Personne qui travaille sous le contrôle de l’organisme.'),
 ('DIS', 'Projet de norme internationale, soumis au vote, non applicable.'), ('Participation', 'Association des travailleurs à la prise de décision.'),
 ('Droit de retrait', 'Droit de quitter une situation de danger grave et imminent.'), ('Hiérarchie des mesures', 'Ordre de préférence, de l’élimination à l’équipement individuel.'),
 ('Presque-accident', 'Événement qui aurait pu blesser.'), ('Arbre des causes', 'Représentation des faits qui ont conduit au dommage.'),
 ('Taux de fréquence', 'Accidents avec arrêt × 1 000 000 ÷ heures travaillées.'), ('Taux de gravité', 'Journées perdues × 1 000 ÷ heures travaillées.'),
 ('Inspection commune', 'Visite préalable des lieux avec les entreprises extérieures.'), ('Consignation', 'Mise hors énergie sécurisée et maintenue par des personnes habilitées.')]]
EPREUVE = {'titre': 'Épreuve pratique de fin de module 8', 'duree': '1 h 15', 'seuil': 14,
 'contexte': 'Trois Quais Services (entièrement fictif), 24 salariés. Audit ISO 45001 annoncé. Tu prépares la synthèse pour la direction.',
 'observations': ['Cette nuit, un agent est envoyé seul en levée de doute au niveau -2 avec un moyen d’alerte qui ne passe pas.', 'Le document unique date de 20 mois.', 'Un accident avec arrêt d’il y a six jours n’a pas été déclaré.', 'Un mainteneur travaille en toiture sans inspection commune.', 'La direction veut annoncer la conformité à ISO 45001:2027.', 'Le CSE n’a pas été consulté.'],
 'consignes': ['Dis ce que tu fais immédiatement.', 'Classe les écarts entre obligations légales et exigences du système.', 'Fais un plan d’action.', 'Esquisse l’analyse de l’accident.', 'Réponds à l’annonce envisagée.'],
 'criteres': [],
 'competences': {'BC06': 'Mettre en place une démarche QHSSE', 'BC07': 'Analyser les risques et dysfonctionnements', 'BC08': 'Évaluer et améliorer un système QHSSE'},
 'corrige': ['Immédiat : protéger l’agent isolé (binôme ou autre moyen fiable, ou pas de mission seul) ; arrêter le travail en toiture tant que la coordination et la protection ne sont pas assurées.', 'Déclaration en retard : la faire sans attendre et informer la direction.', 'Obligations : déclaration, document unique, consultation du CSE, coordination de l’entreprise extérieure. Système : participation, audit, suivi des actions.', 'Analyse : faits, entretiens, arbre, mesures, vérification.', 'Annonce : refuser la mention 2027, édition non publiée.'],
 'modeles': [['modeles/epreuve-8.docx', 'Copie à remplir (DOCX)'], ['modeles/tableau-sst.xlsx', 'Tableau de bord santé-sécurité (XLSX)']],
 'simulateur': '#/scenario/accident'}
def cr(bloc, points, texte, eliminatoire=False): return {'bloc': bloc, 'points': points, 'texte': texte, 'eliminatoire': eliminatoire}
EPREUVE['criteres'] = [cr('BC07', 4, 'L’agent isolé est protégé immédiatement', True), cr('BC07', 3, 'Le travail en toiture est arrêté ou sécurisé immédiatement', True), cr('BC06', 3, 'La déclaration en retard est faite sans attendre'), cr('BC06', 3, 'Obligations légales et exigences du système sont distinguées'), cr('BC07', 3, 'L’analyse part de faits sans désigner de fautif'), cr('BC08', 2, 'Le plan d’action a responsables, dates et preuves'), cr('BC08', 2, 'L’annonce de conformité 2027 est refusée')]
assert sum(c['points'] for c in EPREUVE['criteres']) == 20
def E(heure, situation, *choix): return {'heure': heure, 'situation': situation, 'choix': [{'texte': t, 'points': p, 'retour': r} for t, p, r in choix]}
SCENARIOS = [
 {'id': 'accident', 'titre': 'Chute dans l’escalier B', 'contexte': 'Service de nuit fictif.', 'etapes': [
  E('3 h 05', 'L’agent appelle : il est au sol dans l’escalier, douleur à la cheville.', ('Faire porter secours selon la consigne sans exposer d’autres personnes', 2, 'La personne d’abord.'), ('Demander d’abord comment il est tombé', 0, 'Le secours passe avant l’enquête.'), ('Lui dire de finir la ronde et de voir demain', 0, 'Aggravation possible.')),
  E('3 h 30', 'L’agent est pris en charge.', ('Sécuriser l’escalier, photographier sans personne, noter les faits', 2, 'Le danger est écarté et les éléments préservés.'), ('Ranger le câble sans rien noter', 1, 'Le danger est levé mais l’information est perdue.'), ('Attendre la réunion mensuelle', 0, 'Le danger demeure.')),
  E('9 h 00', 'Tu prépares la suite.', ('Faire déclarer dans les délais et lancer l’analyse en parallèle', 2, 'Déclaration et analyse sont distinctes.'), ('Attendre la fin de l’arbre pour déclarer', 0, 'Le délai court.'), ('Ne pas déclarer pour préserver les taux', 0, 'Manquement grave.')),
  E('J + 3', 'La direction conclut « inattention ».', ('Présenter les faits : câble, éclairage, défaut signalé, charge', 2, 'Plusieurs points d’action apparaissent.'), ('Accepter pour clore vite', 0, 'Rien ne change.'), ('Accuser l’entreprise du chantier sans vérifier', 0, 'Jugement avant les faits.'))]},
 {'id': 'intervention', 'titre': 'Intervention de nuit en toiture', 'contexte': 'Campus fictif.', 'etapes': [
  E('22 h 00', 'Le mainteneur arrive avec un sous-traitant non annoncé.', ('Ne pas donner accès au travail avant d’avoir joint la personne désignée', 2, 'La coordination précède l’intervention.'), ('Remettre les clés de la toiture', 0, 'Aucune maîtrise.'), ('Renvoyer tout le monde sans informer personne', 0, 'La protection défaillante reste sans suite.')),
  E('22 h 15', 'Le moteur est hors service : la circulation n’est plus désenfumée.', ('Qualifier l’anomalie critique, compenser et alerter', 2, 'La protection perdue est traitée.'), ('Attendre le matin', 0, 'Exposition prolongée.'), ('Bloquer les volets ouverts sans analyse', 0, 'Modification non validée.')),
  E('22 h 40', 'Le mainteneur propose de monter seul, sans vérification.', ('Refuser tant que hauteur, électricité et informations ne sont pas maîtrisées', 2, 'L’urgence ne supprime pas les conditions.'), ('Accepter s’il signe une décharge', 0, 'Une décharge ne protège personne.'), ('L’accompagner sans habilitation', 0, 'Deux personnes exposées.')),
  E('J + 1', 'Le dossier est complet et les travaux réalisés.', ('Faire essayer le désenfumage, inscrire au registre et lever la compensation', 2, 'La remise en service est démontrée.'), ('Lever la compensation sur parole', 0, 'Pas de preuve.'), ('Classer la facture', 0, 'Une facture n’est pas un essai.'))]},
]
