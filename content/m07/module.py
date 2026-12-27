C = 'consulté le 27/12/2026'
def R(t, u): return {'titre': t, 'url': u, 'date': C}
CT = lambda a: R(f'Code du travail, article {a}', 'https://code.travail.gouv.fr/code-du-travail/' + a.lower())
LF = lambda t, i: R('Légifrance, ' + t, 'https://www.legifrance.gouv.fr/' + i)
REF = {
 'i9': R('ISO 9001:2026, fiche officielle ISO', 'https://www.iso.org/standard/9001'),
 'i9000': R('ISO 9000:2026, vocabulaire et principes (plateforme ISO)', 'https://www.iso.org/obp/ui#iso:std:iso:9000:ed-5:v1:en'),
 'i14': R('ISO 14001:2026, fiche officielle ISO', 'https://www.iso.org/standard/14001'),
 'i45': R('ISO 45001:2018, fiche officielle ISO', 'https://www.iso.org/standard/63787.html'),
 'amd': R('ISO 45001:2018/Amd 1:2024, fiche officielle ISO', 'https://www.iso.org/standard/88428.html'),
 'i19': R('ISO 19011:2026, fiche officielle ISO', 'https://www.iso.org/standard/19011'),
 'afnor': R('AFNOR, les évolutions de l’ISO 9001:2026', 'https://www.afnor.org/decryptages/protection-environnement/iso-9001-et-iso-14001-le-point-sur-la-derniere-version/'),
 'aci': R('Global ACI, exigences de transition ISO 9001:2026 (TECH-3-TR)', 'https://global-aci.org/en/news/global-aci-publishes-transition-requirements-for-iso-90012026/'),
 'afnorint': R('AFNOR International, ISO 9001:2026 est publiée', 'https://international.afnor.com/actualites-internationales/iso-90012026-un-nouveau-chapitre-pour-la-qualite-et-la-resilience-des-organisations/'),
 'cofrac': R('Cofrac, organisme national d’accréditation', 'https://www.cofrac.fr/'),
 'ms69': LF('arrêté du 25 juin 1980, article MS 69', 'loda/article_lc/LEGIARTI000020317748'),
 'r143-44': LF('Code de la construction, article R143-44 (registre de sécurité)', 'codes/article_lc/LEGIARTI000052645048/2026-07-01'),
 'r4512-7': CT('R4512-7'), 'l4121-1': CT('L4121-1'),
}
TEMPS = [['Lecture et prise de notes', '1 h'], ['Exercices et cas, réponses écrites avant le corrigé', '45 min'], ['Livrable à refaire', '20 min'], ['Production personnelle', '25 min']]
def K(i, titre, obj, retenir, refs): return {'id': i, 'titre': titre, 'objectifs': obj, 'retenir': retenir, 'refs': refs}
COURS = [
 K('7-1', 'Principes de la qualité', ['Distinguer conformité, satisfaction et performance', 'Appliquer les sept principes', 'Écrire une exigence vérifiable', 'Calculer couverture et conformité'], ['La qualité répond à des exigences.', 'Sept principes dans l’ISO 9000.', 'Une exigence vérifiable dit qui, quoi, quand et quelle preuve.', 'Un taux sans sa couverture trompe.', 'Une demande du client n’écarte pas une obligation.'], 'i9000 ms69'),
 K('7-2', 'ISO 9001:2026', ['Situer norme, loi et certification', 'Lire les articles 4 à 10', 'Repérer les évolutions de 2026', 'Préparer une transition'], ['Publiée le 16 septembre 2026 ; transition jusqu’au 30 septembre 2029.', 'Articles d’exigences : 4 à 10.', 'Culture qualité et éthique, risques et opportunités distincts, changements planifiés.', 'Un certificat ne prouve pas qu’une installation fonctionne.', 'Annexe A : informative, sans exigence supplémentaire.', 'L’IA n’est pas une exigence propre de la norme.'], 'i9 aci afnor afnorint cofrac'),
 K('7-3', 'Processus et maîtrise documentaire', ['Cartographier les processus', 'Rédiger une fiche processus', 'Distinguer consigne et enregistrement', 'Évaluer un prestataire'], ['Un processus a un pilote, des entrées, des sorties et un indicateur.', 'Une consigne se révise, un enregistrement ne se réécrit pas.', 'La bonne version au bon endroit, la nuit aussi.', 'Une moyenne ne masque pas un critère de sécurité faible.'], 'i9 r143-44 r4512-7'),
 K('7-4', 'Non-conformités et coût de la non-qualité', ['Décrire un écart factuel', 'Distinguer correction et action corrective', 'Chercher une cause', 'Chiffrer et prioriser'], ['Protéger d’abord.', 'Constat = exigence, fait, preuve.', 'Non-qualité : défaillances internes et externes.', 'La fréquence n’est pas la gravité.', 'Clore après vérification de l’efficacité.'], 'i9 i9000'),
 K('7-5', 'Système de management intégré QSE', ['Mettre en commun sans confondre', 'Conduire un entretien d’audit', 'Préparer une revue de direction', 'Construire un tableau de bord'], ['Méthode commune, évaluations des risques distinctes.', 'On n’audite pas son propre travail.', 'Une revue de direction produit des décisions, des moyens et des responsables.', 'Aucune certification ne remplace les obligations réglementaires.'], 'i9 i14 i45 amd i19 l4121-1'),
]
def tab(legende, tete, lignes): return {'legende': legende, 'tete': tete, 'lignes': [l.split('|') for l in lignes]}
def TPx(i, titre, duree, livrable, contexte, consignes, corrige, grille, tableaux, **plus): return {'id': i, 'titre': titre, 'duree': duree, 'livrable': livrable, 'contexte': contexte, 'consignes': consignes, 'corrige': corrige, 'grille': grille, 'tableaux': tableaux, **plus}
X = ['modeles/pilotage-qualite.xlsx', 'Registre qualité (XLSX)']
TP = [
 TPx('m7tp1', 'TP 1 : le processus de levée des réserves', '1 h 20', 'Une fiche processus, un logigramme et trois indicateurs',
  'Trois Quais Services (fictif). Après la vérification annuelle, 11 réserves sont reçues par courriel. Trois personnes tiennent chacune leur liste. Une réserve sur une porte coupe-feu est déclarée close sans essai.',
  ['Décris le processus actuel et ses ruptures.', 'Propose le processus cible avec ses décisions.', 'Nomme un pilote et les enregistrements.', 'Choisis trois indicateurs avec leur calcul.'],
  ['Ruptures : entrée par courriel personnel, trois listes, aucun critère de criticité, clôture déclarative.', 'Cible : un seul registre, qualification à réception, mesures adaptées sans délai si critique, restriction si la protection est impossible, commande, intervention, essai, clôture par le pilote avec preuve.', 'Indicateurs : réserves critiques avec mesures immédiates tracées ÷ critiques reçues ; réserves closes avec preuve ÷ closes ; réserves de plus de 90 jours.', 'La réserve sur la porte est rouverte jusqu’à l’essai.'],
  ['Une seule entrée et un seul registre', 'La criticité déclenche une mesure immédiate', 'La clôture exige une preuve', 'Les indicateurs ont numérateur et dénominateur'],
  [tab('Processus cible', ['Étape', 'Qui et preuve'], ['Enregistrer|Coordinateur, registre', 'Qualifier|Coordinateur et chef d’équipe, niveau noté', 'Compenser|Poste, main courante', 'Réparer|Mainteneur, bon d’intervention', 'Clore|Pilote, essai réussi'])],
  fichier=X),
 TPx('m7tp2', 'TP 2 : traiter une non-conformité et chiffrer', '1 h 20', 'Une fiche complète et un calcul de coût',
  'Salle de conférence du bâtiment B (fictif). La porte coupe-feu de la desserte est trouvée calée pour la cinquième fois ; la dernière fois, une commission interne l’a constaté. Coûts fictifs de l’année : prévention 2 500, évaluation 1 800, reprises internes 3 200, pénalité et annulation 6 500.',
  ['Joue le scénario de non-conformité.', 'Rédige le constat, la correction et la cause à vérifier.', 'Calcule la non-qualité et le coût total.', 'Définis le critère d’efficacité.'],
  ['Correction immédiate : décaler l’obstacle, refermer, vérifier la fermeture complète.', 'Constat factuel avec date, porte, consigne et photo sans personne identifiable.', 'Cause à vérifier : flux de service, absence de retenue asservie, horaires, consigne inconnue des livreurs.', 'Non-qualité : 3 200 + 6 500 = 9 700. Total : 2 500 + 1 800 + 9 700 = 14 000.', 'Efficacité : aucun calage lors de rondes aléatoires définies, sur deux mois.'],
  ['La porte est refermée avant toute analyse', 'Aucun coupable n’est désigné sans fait', 'Les deux calculs sont justes', 'Le critère a une date et un vérificateur'],
  [tab('Calcul', ['Poste', 'Montant (€)'], ['Prévention|2 500', 'Évaluation|1 800', 'Défaillances internes|3 200', 'Défaillances externes|6 500', 'Non-qualité|9 700', 'Total|14 000'])],
  simulateur='#/scenario/ecart', libelle='Lancer le scénario de non-conformité', fichier=X),
 TPx('m7tp3', 'TP 3 : auditer le permis de feu', '1 h 20', 'Un plan d’audit, des constats et une conclusion',
  'Audit interne fictif. Sur 12 permis de feu du trimestre : 12 signés, 9 avec heure de fin de surveillance, 2 sans mention de remise en service de la détection isolée, 1 version ancienne du formulaire.',
  ['Fixe l’objectif, le périmètre et les critères.', 'Joue le scénario d’entretien.', 'Rédige les constats avec preuve.', 'Classe et propose les suites.'],
  ['Critères : consigne interne de permis de feu, plan de prévention, exigences du système qualité.', 'Constats : 3 permis sur 12 (25 %) sans heure de fin ; 2 sans remise en service démontrée ; 1 formulaire périmé.', 'Les 2 détections : vérifier aujourd’hui qu’elles sont en service, avant de finir le rapport.', 'Conclusion : la délivrance est maîtrisée sur les 12 signatures, la clôture ne l’est pas. Un échantillon ne prouve rien au-delà de lui.'],
  ['Chaque constat cite une preuve et un critère', 'Le risque immédiat est traité sans attendre le rapport', 'La conclusion reste dans les limites de l’échantillon', 'L’auditeur n’a pas rédigé le formulaire audité'],
  [tab('Constats', ['Constat', 'Niveau et suite'], ['Détection non démontrée remise en service (2/12)|Critique : vérification immédiate', 'Heure de fin absente (3/12)|Majeur : clôture obligatoire au poste', 'Formulaire périmé (1/12)|Mineur : retrait des anciens'])],
  simulateur='#/scenario/audit', libelle='Lancer l’entretien d’audit', fichier=X),
]
EXAMEN = []
def lot(c, qs):
    for q, bonne, autres, expl in qs:
        o = list(autres); p = len(EXAMEN) % 4; o.insert(p, bonne)
        EXAMEN.append({'cours': c, 'q': q, 'options': o, 'bonne': p, 'explication': expl})
lot('7-1', [
 ('Qu’est-ce que la qualité au sens de l’ISO 9000 ?', 'L’aptitude à satisfaire des exigences', ['Le niveau de prix le plus élevé', 'L’absence de toute réclamation', 'La possession d’un certificat'], 'La qualité se juge par rapport à des exigences.'),
 ('Combien de principes de management de la qualité ?', 'Sept', ['Cinq', 'Neuf', 'Douze'], 'Orientation client, leadership, implication, processus, amélioration, preuves, relations.'),
 ('Laquelle de ces exigences est vérifiable ?', 'Un agent sur place en moins de dix minutes, noté en main courante', ['Intervenir rapidement', 'Être réactif', 'Faire au mieux'], 'Elle donne un critère et une preuve.'),
 ('48 rondes faites dont 45 conformes, 56 prévues : couverture ?', '85,7 %', ['93,8 %', '80,4 %', '96 %'], 'La couverture rapporte le réalisé au prévu : 48 ÷ 56.'),
 ('Un client satisfait alors qu’un essai n’est pas tracé : que conclure ?', 'Une exigence n’est pas démontrée', ['Le service est conforme', 'La trace est inutile', 'Il faut antidater la mention'], 'Satisfaction et conformité sont distinctes.'),
 ('Que désigne une partie intéressée ?', 'Une personne ou un organisme qui peut affecter ou être affecté', ['Le seul client payeur', 'Le seul actionnaire', 'Le seul certificateur'], 'Ses attentes pertinentes sont analysées.'),
 ('Une demande du client contredit un texte obligatoire ?', 'Le texte s’impose et on l’explique au client', ['Le client l’emporte', 'On choisit le moins cher', 'On attend un incident'], 'Le contrat n’écarte pas une obligation.'),
 ('Que mesure l’efficience ?', 'Le résultat obtenu au regard des moyens utilisés', ['Le respect d’une exigence', 'La perception du client', 'La taille de l’équipe'], 'Elle rapporte résultats et ressources.'),
])
lot('7-2', [
 ('Quand l’ISO 9001:2026 a-t-elle été publiée ?', 'Le 16 septembre 2026', ['Le 16 septembre 2025', 'En avril 2024', 'Le 30 septembre 2029'], 'Elle remplace l’édition 2015.'),
 ('Jusqu’à quand court la transition des certificats 2015 ?', 'Le 30 septembre 2029', ['Le 30 septembre 2027', 'Le 31 décembre 2026', 'Sans limite'], 'Période de trois ans.'),
 ('Quels articles portent les exigences ?', 'Les articles 4 à 10', ['Les articles 1 à 3', 'La seule annexe A', 'Les articles 1 à 12'], 'Les premiers articles cadrent la norme.'),
 ('Quelle évolution figure dans l’édition 2026 ?', 'Culture qualité et comportement éthique', ['Suppression de l’approche processus', 'Fin de la revue de direction', 'Obligation d’un logiciel unique'], 'La direction les promeut.'),
 ('Que prouve un certificat ISO 9001 ?', 'Qu’après audit, un tiers atteste que le système satisfait aux exigences sur ce périmètre', ['Que le bâtiment est conforme à la réglementation', 'Que le désenfumage fonctionne', 'Que tous les agents sont habilités'], 'Il ne remplace aucune vérification.'),
 ('Qui accrédite les certificateurs en France ?', 'Le Cofrac', ['L’INRS', 'La commission de sécurité', 'Le CSE'], 'On vérifie l’accréditation du certificateur.'),
 ('Exclure une exigence parce qu’elle est difficile ?', 'Non, seulement si elle ne s’applique pas, avec justification', ['Oui, librement', 'Oui, si le client l’ignore', 'Oui, la première année'], 'L’exclusion ne doit pas affecter la conformité du service.'),
 ('Un objectif utile comporte ?', 'Départ, cible, échéance, responsable et moyens', ['Un slogan', 'Une date seule', 'Le nom de la norme'], 'Sinon il ne se pilote pas.'),
])
lot('7-3', [
 ('Qu’est-ce qu’un processus ?', 'Des activités liées qui transforment des entrées en résultats', ['Un organigramme', 'Un classeur', 'Une réunion annuelle'], 'Il traverse souvent plusieurs métiers.'),
 ('Différence entre consigne et enregistrement ?', 'La consigne se révise, l’enregistrement garde ce qui s’est passé', ['Aucune', 'L’enregistrement se réécrit chaque mois', 'La consigne ne change jamais'], 'Deux usages d’information documentée.'),
 ('Comment corriger une erreur dans un registre ?', 'Par une mention datée et signée qui laisse l’ancienne lisible', ['En effaçant', 'En arrachant la page', 'En recopiant le registre'], 'La trace reste honnête.'),
 ('Que faire d’une version obsolète au poste ?', 'La retirer et l’archiver à part', ['La laisser à côté de la nouvelle', 'La corriger au stylo sans date', 'La distribuer aux visiteurs'], 'Une seule version applicable.'),
 ('Qui fait vivre la fiche processus ?', 'Le pilote du processus', ['Le certificateur', 'Le prestataire seul', 'Personne après validation'], 'Il suit les indicateurs et les interfaces.'),
 ('Poids 30, 30, 25, 15 % et notes 3, 2, 4, 4 : note pondérée ?', '3,10', ['3,25', '2,90', '3,40'], '0,90 + 0,60 + 1,00 + 0,60.'),
 ('Un critère de sécurité faible dans une bonne moyenne ?', 'Fixer un minimum par critère et agir', ['Ignorer, la moyenne suffit', 'Supprimer le critère', 'Changer les poids après coup'], 'La moyenne peut masquer un risque.'),
 ('Avant de changer de logiciel de main courante ?', 'Analyser risques, essais, formation, reprise des données et retour arrière', ['Basculer un soir sans prévenir', 'Effacer l’ancien d’abord', 'Attendre la prochaine certification'], 'Les changements se planifient.'),
])
lot('7-4', [
 ('Définition d’une non-conformité ?', 'La non-satisfaction d’une exigence', ['Toute réclamation exagérée', 'Une faute d’un salarié', 'Un risque futur'], 'Elle se rapporte à une exigence.'),
 ('Refermer une porte coupe-feu calée, c’est ?', 'Une correction', ['Une action corrective', 'Une revue de direction', 'Un audit'], 'Le défaut est supprimé, pas sa cause.'),
 ('Un bon constat contient ?', 'Exigence, fait daté et preuve', ['Un jugement sur la personne', 'Une rumeur', 'La sanction envisagée'], 'Il doit pouvoir être vérifié.'),
 ('Quels coûts forment la non-qualité ?', 'Les défaillances internes et externes', ['La prévention et l’évaluation', 'La formation seule', 'Les salaires'], 'Ce sont les coûts subis.'),
 ('Prévention 4 000, évaluation 3 000, défaillances 17 000 : coût total ?', '24 000', ['17 000', '7 000', '21 000'], 'Somme des trois.'),
 ('Dans un Pareto, la première famille est ?', 'La plus fréquente', ['Forcément la plus grave', 'La plus récente', 'La moins chère'], 'La gravité s’examine en plus.'),
 ('Quand clore la fiche ?', 'Quand l’efficacité est constatée', ['Dès la correction', 'Après la réunion', 'Au bout d’un an sans regarder'], 'Le critère est fixé à l’avance.'),
 ('Une zone en dérangement quatre fois, close après réarmement : manque ?', 'La recherche de cause et la vérification d’efficacité', ['Un cinquième réarmement', 'La suppression de la zone', 'Rien'], 'Réarmer n’élimine pas la cause.'),
])
lot('7-5', [
 ('Quelle norme porte sur l’environnement ?', 'ISO 14001:2026', ['ISO 45001:2018', 'ISO 19011:2026', 'ISO 9000:2026'], 'Publiée en avril 2026.'),
 ('L’ISO 19011:2026 donne ?', 'Des lignes directrices pour l’audit des systèmes de management', ['Des exigences certifiables de sécurité', 'La classification des ERP', 'Les seuils de bruit'], 'Elle n’est pas certifiable.'),
 ('Qu’est-ce qui reste distinct dans un système intégré ?', 'Les évaluations des risques propres à chaque domaine', ['La méthode d’audit', 'La gestion des versions', 'Le suivi des actions'], 'La méthode est commune, pas les risques.'),
 ('Peut-on auditer son propre travail ?', 'Non, il faut préserver l’impartialité', ['Oui toujours', 'Oui si l’on est cadre', 'Oui avec une signature'], 'Un autre auditeur intervient.'),
 ('Quelle question d’audit obtient le mieux un fait ?', 'Montrez-moi la dernière intervention traitée', ['Vous respectez la procédure ?', 'Tout va bien ?', 'C’est à jour, non ?'], 'Elle demande une preuve.'),
 ('Que doit produire la revue de direction ?', 'Des décisions, des moyens et des responsables', ['Un simple compte rendu de présence', 'Un nouveau logo', 'La suppression des audits'], 'Elle pilote le système.'),
 ('La certification remplace-t-elle le document unique ?', 'Non', ['Oui, pour trois ans', 'Oui, en cas d’audit réussi', 'Oui, pour les bureaux'], 'Les obligations demeurent.'),
 ('Où en est l’ISO 45001 fin décembre 2026 ?', 'Édition 2018 amendée en vigueur, révision en préparation', ['Remplacée en 2026', 'Retirée sans successeur', 'Fusionnée avec l’ISO 9001'], 'La révision est attendue en 2027.'),
])
qr = [
 [['La qualité en une phrase ?', 'L’aptitude à satisfaire des exigences.'], ['Couverture ou conformité : 48 faites sur 56 ?', 'Couverture : 85,7 %.'], ['Une exigence vérifiable ?', 'Qui, quoi, quand, preuve.']],
 [['Date de l’ISO 9001:2026 ?', '16 septembre 2026.'], ['Fin de transition ?', '30 septembre 2029.'], ['Trois évolutions ?', 'Culture et éthique, risques et opportunités distincts, changements.']],
 [['Quatre éléments d’un processus ?', 'Entrées, activités, sorties, contrôle.'], ['Erreur dans un registre ?', 'Mention datée, ancienne lisible.'], ['Maîtriser un prestataire ?', 'Choisir, informer, contrôler, réévaluer.']],
 [['Correction ou action corrective ?', 'Le défaut ou sa cause.'], ['Non-qualité ?', 'Défaillances internes et externes.'], ['Clôture ?', 'Après efficacité constatée.']],
 [['Trois normes d’exigences ?', 'ISO 9001, 14001, 45001.'], ['Règle de l’auditeur ?', 'Impartialité.'], ['Sortie d’une revue ?', 'Décisions, moyens, responsables.']],
]
def F(cours, titre, points, questions): return {'cours': cours, 'titre': titre, 'points': points, 'questions': questions}
FICHES = [F(k['id'], k['titre'], k['retenir'], q) for k, q in zip(COURS, qr)]
GLOSSAIRE = [{'terme': t, 'definition': d} for t, d in [
 ('SMQ', 'Système de management de la qualité.'), ('Exigence', 'Besoin ou attente formulé, implicite ou obligatoire.'), ('Processus', 'Activités liées qui transforment des entrées en résultats.'),
 ('Pilote de processus', 'Personne qui suit le processus, ses interfaces et ses indicateurs.'), ('Information documentée', 'Document à tenir à jour ou enregistrement à conserver.'),
 ('Non-conformité', 'Non-satisfaction d’une exigence.'), ('Correction', 'Action qui élimine le défaut constaté.'), ('Action corrective', 'Action sur la cause pour éviter le retour.'),
 ('Coût de la non-qualité', 'Coût des défaillances internes et externes.'), ('Pareto', 'Classement décroissant des familles avec cumul.'),
 ('Audit', 'Examen méthodique de preuves au regard de critères.'), ('Revue de direction', 'Examen périodique du système par la direction, suivi de décisions.'),
 ('Certification', 'Attestation par une tierce partie indépendante qu’un objet défini, sur un périmètre, satisfait à des exigences spécifiées, après audit et avec surveillance.'), ('Accréditation', 'Reconnaissance de la compétence d’un organisme, en France par le Cofrac.'),
 ('QSE', 'Qualité, sécurité, environnement.'), ('Périmètre', 'Sites, services et activités couverts par le système.')]]
EPREUVE = {'titre': 'Épreuve pratique de fin de module 7', 'duree': '1 h 15', 'seuil': 14,
 'contexte': 'Trois Quais Services (entièrement fictif) assure la sécurité incendie et le suivi technique du campus. Audit de certification ISO 9001 dans deux mois. Tu prépares le dossier pour le directeur.',
 'observations': ['Un volet de désenfumage de la salle de conférence, ouverte ce soir, ne s’est pas ouvert à l’essai de ce matin.', 'La liste des réserves existe en trois versions.', 'Neuf permis de feu sur vingt n’indiquent pas la fin de surveillance.', 'Le mainteneur a manqué deux visites et n’a jamais été évalué.', 'La direction demande d’antidater les comptes rendus de revue de direction absents.', 'Aucun indicateur n’a de cible.'],
 'consignes': ['Dis ce que tu traites immédiatement.', 'Rédige trois non-conformités avec exigence, fait et preuve.', 'Choisis une cause à chercher pour les permis de feu et un critère d’efficacité.', 'Propose trois indicateurs avec cible.', 'Réponds à la demande d’antidater.'],
 'criteres': [],
 'competences': {'BC06': 'Mettre en place une démarche QHSSE', 'BC08': 'Évaluer et améliorer un système QHSSE'},
 'corrige': ['Immédiat : le désenfumage défaillant est une anomalie critique : alerte du directeur et du mainteneur, compensation, restriction ou annulation de la séance selon l’analyse, registre.', 'Non-conformités : liste des réserves non maîtrisée ; permis de feu incomplets (9 sur 20, soit 45 %) ; prestataire ni suivi ni évalué.', 'Cause à vérifier : personne désignée pour clore le permis en fin de surveillance ? Efficacité : tous les permis complets sur deux mois, contrôle hebdomadaire.', 'Indicateurs : permis complets 100 % ; visites faites à date 100 % ; réserves closes avec preuve 100 %.', 'Antidater : refus. On tient la revue maintenant, datée du jour, en disant que les précédentes n’ont pas eu lieu, avec un calendrier.'],
 'modeles': [['modeles/epreuve-7.docx', 'Copie à remplir (DOCX)'], ['modeles/pilotage-qualite.xlsx', 'Registre qualité (XLSX)']],
 'simulateur': '#/scenario/audit'}
def cr(bloc, points, texte, eliminatoire=False): return {'bloc': bloc, 'points': points, 'texte': texte, 'eliminatoire': eliminatoire}
EPREUVE['criteres'] = [cr('BC06', 4, 'Le désenfumage est traité avant tout le reste', True), cr('BC08', 3, 'La demande d’antidater est refusée avec une solution honnête', True), cr('BC08', 4, 'Trois non-conformités citent exigence, fait et preuve'), cr('BC08', 3, 'La cause est à vérifier et le critère d’efficacité est mesurable'), cr('BC06', 3, 'Trois indicateurs ont un calcul et une cible'), cr('BC06', 3, 'Le prestataire fait l’objet d’un suivi et d’une évaluation')]
assert sum(c['points'] for c in EPREUVE['criteres']) == 20
def E(heure, situation, *choix): return {'heure': heure, 'situation': situation, 'choix': [{'texte': t, 'points': p, 'retour': r} for t, p, r in choix]}
SCENARIOS = [
 {'id': 'ecart', 'titre': 'La porte coupe-feu calée', 'contexte': 'Bâtiment B, fictif. Cinquième constat en trois mois.', 'etapes': [
  E('21 h 10', 'La porte coupe-feu de la desserte est calée par un carton pendant une livraison.', ('Retirer la cale, vérifier la fermeture complète et noter', 2, 'La protection est rétablie et tracée.'), ('Remplir d’abord la fiche, fermer ensuite', 0, 'La protection passe avant le formulaire.'), ('Laisser jusqu’à la fin de la livraison', 0, 'Le compartiment reste ouvert.')),
  E('21 h 25', 'Le livreur explique que le quai habituel est fermé la nuit.', ('Noter ce fait et vérifier l’horaire et le circuit réels', 2, 'Une piste de cause, à confirmer.'), ('Écrire « négligence du livreur »', 0, 'Jugement sans analyse.'), ('Clore la fiche, la porte est fermée', 0, 'La cause reste.')),
  E('J + 7', 'Le changement d’horaire du quai est confirmé, jamais analysé avec la sécurité.', ('Proposer l’analyse des changements et une solution de passage validée', 2, 'L’action porte sur la cause.'), ('Refaire un rappel oral seulement', 1, 'Utile mais insuffisant : la cause demeure.'), ('Faire bloquer la porte ouverte en permanence', 0, 'Danger grave et non autorisé.')),
  E('J + 60', 'L’action est en place depuis six semaines.', ('Contrôler par rondes aléatoires selon le critère prévu avant de clore', 2, 'L’efficacité est démontrée ou non.'), ('Clore car l’action est faite', 0, 'Une action faite n’est pas une action efficace.'), ('Clore sur la parole du livreur', 0, 'Pas de preuve.'))]},
 {'id': 'audit', 'titre': 'Entretien d’audit au poste', 'contexte': 'Audit interne fictif du permis de feu. Tu es l’auditeur.', 'etapes': [
  E('Q1', 'Tu commences l’entretien avec le chef d’équipe, un peu inquiet.', ('Expliquer le but, puis demander à voir le dernier permis traité', 2, 'Cadre clair et preuve réelle.'), ('Annoncer que tu cherches des fautes', 0, 'L’entretien se ferme.'), ('Demander s’il respecte la procédure', 1, 'Question fermée, peu informative.')),
  E('Q2', 'Un permis n’indique pas la fin de surveillance.', ('Demander comment la fin est constatée et chercher une autre preuve', 2, 'Tu vérifies avant de conclure.'), ('Lui faire compléter l’heure de mémoire', 0, 'Falsification d’un enregistrement.'), ('Ignorer, un seul cas', 0, 'Écart non tracé.')),
  E('Q3', 'Tu découvres qu’une zone de détection est peut-être restée isolée après des travaux.', ('Interrompre pour faire vérifier immédiatement et alerter', 2, 'Le risque immédiat passe avant l’audit.'), ('L’écrire dans le rapport à la fin du mois', 0, 'Le bâtiment reste exposé.'), ('La remettre en service toi-même sans avertir', 0, 'Hors de ton rôle et sans contrôle.')),
  E('Q4', 'Tu conclus après avoir vu 12 permis.', ('Présenter les écarts avec preuves, les points forts et les limites de l’échantillon', 2, 'Conclusion vérifiable.'), ('Déclarer tout le système conforme', 0, 'L’échantillon ne le permet pas.'), ('Nommer le responsable fautif', 0, 'Un audit porte sur le système.'))]},
]
