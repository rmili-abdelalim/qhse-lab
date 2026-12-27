C = 'consulté le 27/12/2026'
def R(t, u): return {'titre': t, 'url': u, 'date': C}
def LF(t, i): return R('Légifrance, ' + t, 'https://www.legifrance.gouv.fr/' + i)
REF = {
 'i9': R('ISO 9001:2026, fiche officielle ISO', 'https://www.iso.org/standard/9001'),
 'i21502': R('ISO 21502:2020, management de projet (fiche ISO)', 'https://www.iso.org/standard/74947.html'),
 'i10015': R('ISO 10015:2019, compétences et développement des personnes (fiche ISO)', 'https://www.iso.org/standard/69459.html'),
 'r4141-3': LF('Code du travail, article R4141-3 (objet de la formation à la sécurité)', 'codes/article_lc/LEGIARTI000018532878'),
 'r4141-4': LF('Code du travail, article R4141-4 (utilité des mesures)', 'codes/article_lc/LEGIARTI000018532876'),
 'r4141-31': LF('Code du travail, article R4141-3-1 (information sur les risques)', 'codes/article_lc/LEGIARTI000021723595'),
 'r4227-39': R('Code du travail numérique, article R4227-39 (essais et exercices)', 'https://code.travail.gouv.fr/code-du-travail/r4227-39'),
 'inrs': R('INRS, la formation au risque d’incendie : obligations de l’employeur', 'https://www.inrs.fr/publications/juridique/focus-juridiques/focus-juridique-formation-risque-incendie-obligations-pour-employeur.html'),
 'gh62': LF('arrêté du 30 décembre 2011, article GH 62 (service de sécurité en IGH)', 'loda/article_lc/LEGIARTI000025170370'),
 'ms73': LF('arrêté du 25 juin 1980, article MS 73 (vérifications)', 'codes/article_lc/LEGIARTI000020317755'),
}
DUREE = '2 h 30'
TEMPS = [['Lecture et prise de notes', '1 h'], ['Exercices et cas, réponses écrites avant le corrigé', '45 min'], ['Livrable à refaire', '20 min'], ['Production personnelle', '25 min']]
def K(i, titre, obj, retenir, refs): return {'id': i, 'titre': titre, 'objectifs': obj, 'retenir': retenir, 'refs': refs}
COURS = [
 K('11-1', 'Statistiques appliquées et indicateurs', ['Calculer moyenne, médiane et étendue', 'Construire un taux et une proportion', 'Écrire une fiche d’indicateur', 'Repérer un chiffre trompeur'], ['La médiane résiste aux valeurs extrêmes.', 'Un taux a une base et une période.', 'Dénominateur absent : non calculable.', 'Une cible ne doit pas pousser à cacher.'], 'i9'),
 K('11-2', 'Pareto, Ishikawa et résolution de problèmes', ['Décrire un problème avec des faits', 'Construire un Pareto', 'Chercher et prouver les causes', 'Protéger la sécurité pendant l’analyse'], ['Fréquence n’est pas gravité.', 'Une cause est une hypothèse tant qu’elle n’est pas prouvée.', 'On ne neutralise pas une détection à la légère.', 'On vérifie avec le même indicateur.'], 'i9 ms73'),
 K('11-3', 'Sensibiliser et former', ['Distinguer informer, sensibiliser, former', 'Écrire un objectif observable', 'Bâtir une séance courte', 'Évaluer le transfert'], ['Le geste se vérifie en situation.', 'Une signature ne prouve pas la compétence.', 'La nuit a droit à la même formation.', 'Les qualifications réglementaires ne sont pas remplacées.'], 'r4141-3 r4141-31 r4141-4 r4227-39 inrs i10015'),
 K('11-4', 'Communiquer et conduire le changement', ['Adapter un message à son public', 'Alerter puis tracer', 'Traiter les résistances', 'Déployer une nouvelle consigne'], ['Fait, conséquence, demande, échéance.', 'Le danger immédiat se dit de vive voix.', 'Une résistance contient souvent une information.', 'Une seule version de la consigne au poste.'], 'i9 gh62'),
 K('11-5', 'Gérer un projet', ['Cadrer un projet', 'Calculer un chemin critique', 'Piloter risques et prestataires', 'Réceptionner et clore'], ['Sans décideur, pas d’arbitrage.', 'Un retard sur le chemin critique retarde la fin.', 'La fonction de sécurité est assurée pendant la transition.', 'Installé n’est pas réceptionné.'], 'i21502'),
]
def tab(legende, tete, lignes): return {'legende': legende, 'tete': tete, 'lignes': [l.split('|') for l in lignes]}
def TPx(i, titre, duree, livrable, contexte, consignes, corrige, grille, tableaux, **plus): return {'id': i, 'titre': titre, 'duree': duree, 'livrable': livrable, 'contexte': contexte, 'consignes': consignes, 'corrige': corrige, 'grille': grille, 'tableaux': tableaux, **plus}
X = ['modeles/pilotage-projet.xlsx', 'Tableaux de bord : indicateurs, Pareto, formation, projet (XLSX)']
TP = [
 TPx('m11tp1', 'TP 1 : tableau de bord du service', '1 h 30', 'Un tableau de bord d’une page et trois décisions',
  'Entièrement fictif, un mois au campus des Trois Quais. Vérifications : 45 faites à temps sur 50 échues. Levées de doute, en minutes : 3, 4, 4, 5, 5, 6, 7, 8, 30, et deux alarmes sans heure d’arrivée. Observations de vérification : 6 levées à temps sur 10 échues. Exercices : aucun prévu ce mois.',
  ['Calcule chaque indicateur avec sa base.', 'Traite les données manquantes et le mois sans exercice.', 'Choisis une cible et un responsable.', 'Propose trois décisions à la direction.'],
  ['Vérifications : 90 %. Observations : 60 %.', 'Délai : médiane 5 min, moyenne 8 min, maximum 30 min, sur 9 mesures ; 2 alarmes sur 11 sans mesure (18 %).', 'Exercices : non calculable ce mois, pas 100 %.', 'Décisions possibles : corriger l’horodatage, expliquer le délai de 30 min, arbitrer les quatre observations en retard.'],
  ['Chaque taux a numérateur et dénominateur', 'Les données manquantes sont annoncées', 'Le non calculable n’est pas transformé en zéro', 'Les décisions ont un responsable'],
  [tab('Résultats attendus', ['Indicateur', 'Valeur'], ['Vérifications à temps|90 %', 'Délai médian|5 min', 'Observations levées à temps|60 %', 'Exercices|Non calculable'])],
  simulateur='#/scenario/tableau', libelle='Lancer le scénario du tableau de bord', fichier=X),
 TPx('m11tp2', 'TP 2 : alarmes intempestives dans un IGH', '1 h 30', 'Un Pareto, un Ishikawa et un plan d’essai',
  'Fictif. Tour Belvédère : 60 alarmes intempestives en six mois. Travaux de ponçage 24, vapeur d’office 15, détecteur encrassé 9, erreur de prestataire 6, malveillance 3, cause inconnue 3.',
  ['Calcule les parts et les parts cumulées.', 'Construis un Ishikawa pour la première catégorie.', 'Écris deux causes à vérifier et leur preuve.', 'Propose un essai sans dégrader la détection.'],
  ['Parts cumulées : 40, 65, 80, 90, 95 et 100 %.', 'Causes à vérifier : protection non prévue au permis, entreprise non informée.', 'Preuves : permis, plan de prévention, constat sur place, historique.', 'Essai : clause au permis et contrôle avant travaux sur un étage pendant trois mois ; toute neutralisation reste décidée, limitée, compensée et tracée.'],
  ['Le cumul est juste', 'Les causes restent des hypothèses avant preuve', 'La détection n’est pas sacrifiée', 'La vérification utilise le même indicateur'],
  [tab('Extrait corrigé', ['Catégorie', 'Cumul'], ['Poussière|40 %', 'Vapeur|65 %', 'Encrassement|80 %'])], fichier=X),
 TPx('m11tp3', 'TP 3 : déployer une consigne de nuit', '1 h 30', 'Une fiche de séance, trois messages et un mini-projet',
  'Fictif. La consigne de levée de doute change dans trois semaines. Douze agents, dont cinq de nuit ; un prestataire ; deux agents disent que le nouveau parcours est trop long.',
  ['Écris un objectif observable.', 'Prépare une séance de 20 minutes.', 'Rédige les messages direction, équipe, prestataire.', 'Planifie le déploiement et le retrait de l’ancienne consigne.'],
  ['Objectif : en mise en situation, l’agent applique les étapes de la consigne et rend compte sans erreur.', 'Séance à la relève, de jour et de nuit, avec geste et test.', 'Le parcours contesté est chronométré avec les agents avant la date.', 'Une seule version au poste le jour du basculement, l’ancienne retirée.'],
  ['L’objectif s’observe', 'La nuit est couverte', 'La résistance est examinée avec des faits', 'L’ancienne consigne est retirée'],
  [tab('Jalons', ['Semaine', 'Action'], ['1|Essai et chronométrage', '2|Séances et messages', '3|Basculement et observation'])],
  simulateur='#/scenario/changement', libelle='Lancer le scénario du changement', fichier=X),
 TPx('m11tp4', 'Atelier Python : indicateurs et Pareto', '2 h', 'Un script exécuté, complété et deux fichiers de résultats',
  'Données entièrement fictives écrites dans le script, dont des valeurs manquantes, négatives et illisibles. Télécharge-le puis lance : python3 indicateurs_qhse.py',
  ['Exécute le script et lis les lignes refusées.', 'Explique la différence entre la moyenne et la médiane obtenues.', 'Ajoute le pourcentage de levées de doute en 5 minutes au plus.', 'Ouvre pareto.csv dans un tableur et trace le graphique.'],
  ['Neuf délais retenus, cinq lignes refusées : vide, négative, texte, infinie et sans identifiant.', 'La valeur de 30 minutes tire la moyenne à 8 ; la médiane reste 5.', 'Ajout : part = sum(v <= 5 for v in valeurs) / len(valeurs), soit 56 % ; prévoir le cas d’une liste vide.', 'Un indicateur à dénominateur nul affiche « non calculable ».'],
  ['Le script tourne sans erreur', 'Les refus sont expliqués', 'La liste vide est prévue', 'La modification est commentée'],
  [tab('Résultats attendus', ['Mesure', 'Valeur'], ['Délais valides|9', 'Moyenne|8,0', 'Médiane|5', 'Alarmes du Pareto|60'])],
  fichier=['modeles/indicateurs_qhse.py', 'Script Python']),
]
EXAMEN = []
def lot(c, qs):
    for q, bonne, autres, expl in qs:
        o = list(autres); p = len(EXAMEN) % 4; o.insert(p, bonne)
        EXAMEN.append({'cours': c, 'q': q, 'options': o, 'bonne': p, 'explication': expl})
lot('11-1', [
 ('Médiane de 2, 3, 3, 4, 18 ?', '3', ['6', '4', '18'], 'Valeur du milieu.'),
 ('Moyenne de 2, 3, 3, 4, 18 ?', '6', ['3', '5', '30'], '30 ÷ 5.'),
 ('45 vérifications à temps sur 50 échues ?', '90 %', ['45 %', '95 %', '111 %'], '45 ÷ 50.'),
 ('Aucune échéance dans le mois : taux à échéance ?', 'Non calculable', ['0 %', '100 %', '50 %'], 'Dénominateur nul.'),
 ('12 alarmes pour 400 détecteurs ?', '3 pour 100 détecteurs', ['12 pour 100', '33 pour 100', '0,3 pour 100'], '12 ÷ 400 × 100, avec la période.'),
 ('Une valeur extrême gênante ?', 'La garder et l’expliquer, sauf erreur prouvée', ['La supprimer', 'La remplacer par la moyenne', 'La cacher'], 'Honnêteté des données.'),
 ('« 200 rondes faites » est un indicateur ?', 'D’activité', ['De résultat', 'De gravité', 'Sans unité'], 'Il ne montre pas l’effet.'),
 ('Deux séries qui montent ensemble prouvent ?', 'Rien sur la cause sans autre analyse', ['Que l’une cause l’autre', 'Une fraude', 'Une amélioration'], 'Corrélation n’est pas causalité.'),
])
lot('11-2', [
 ('Un Pareto classe ?', 'Les catégories de la plus fréquente à la moins fréquente', ['Les agents par note', 'Les dates', 'Les coûts seuls'], 'Puis on cumule.'),
 ('24 puis 15 sur 60 : cumul ?', '65 %', ['39 %', '40 %', '80 %'], '39 ÷ 60.'),
 ('Une cause rare mais très grave ?', 'Elle peut passer en priorité', ['Elle est ignorée', 'Elle attend 80 %', 'Elle sort du registre'], 'La gravité compte.'),
 ('Les 5M comprennent ?', 'Méthodes et milieu', ['Marge et marché', 'Moyenne et médiane', 'Message et média'], 'Familles de causes.'),
 ('Une arête de l’Ishikawa est ?', 'Une hypothèse à vérifier', ['Une preuve', 'Une sanction', 'Une décision'], 'Chercher la preuve.'),
 ('Alarmes dues à une vapeur d’office ?', 'Étudier la situation sans neutraliser la détection en permanence', ['Retirer le détecteur', 'Mettre la zone hors service chaque jour sans trace', 'Ignorer les alarmes'], 'La sécurité d’abord.'),
 ('Les « cinq pourquoi » ?', 'Vont jusqu’à une cause sur laquelle agir', ['Exigent exactement cinq réponses', 'Désignent un coupable', 'Remplacent les preuves'], 'Le nombre est indicatif.'),
 ('Vérifier l’action ?', 'Avec le même indicateur sur une période comparable', ['Au ressenti', 'Le jour même seulement', 'Sans mesure'], 'PDCA.'),
])
lot('11-3', [
 ('Objectif observable ?', 'Guider une zone et rendre compte en situation', ['Connaître la sécurité', 'Être sensibilisé', 'Avoir vu le diaporama'], 'Il se vérifie.'),
 ('Un émargement prouve ?', 'La présence', ['La compétence', 'Le transfert', 'La conformité du site'], 'Pas l’acquis.'),
 ('R4141-3 : la formation à la sécurité ?', 'Instruit le travailleur des précautions à prendre', ['Remplace l’évaluation des risques', 'Est facultative', 'Ne concerne que les cadres'], 'Pour lui et les autres.'),
 ('Essais et exercices prévus par R4227-39 ?', 'Au moins tous les six mois', ['Tous les cinq ans', 'Jamais', 'Seulement après un feu'], 'Là où la consigne est exigée.'),
 ('Une causerie de 20 minutes remplace un recyclage SSIAP ?', 'Non', ['Oui', 'Oui la nuit', 'Oui si signée'], 'Qualifications distinctes.'),
 ('Le transfert se vérifie ?', 'Sur le terrain, plus tard', ['À l’émargement', 'Par la note de satisfaction', 'Par le nombre de diapositives'], 'Le geste appliqué.'),
 ('Agents de nuit ?', 'Une séance accessible sans découvrir le poste', ['Un courriel suffit', 'Ils sont exemptés', 'Seul le chef est formé'], 'Même droit à la formation.'),
 ('18 formés sur 24 ?', '75 %', ['18 %', '25 %', '133 %'], '18 ÷ 24.'),
])
lot('11-4', [
 ('Danger immédiat : premier geste de communication ?', 'Alerter de vive voix selon la consigne', ['Envoyer un courriel et attendre', 'Préparer un diaporama', 'Noter à la fin du mois'], 'Puis tracer.'),
 ('La direction attend surtout ?', 'Risque, coût, échéance et décision', ['Tous les détails techniques', 'Les noms des fautifs', 'Un slogan'], 'Message adapté.'),
 ('« Le nouveau parcours est trop long » ?', 'Une information à vérifier avec eux', ['Une faute disciplinaire', 'À ignorer', 'Un motif d’abandon immédiat'], 'Chronométrer et ajuster.'),
 ('Deux versions d’une consigne au poste ?', 'Un danger : retirer l’ancienne', ['Une richesse', 'Sans effet', 'Obligatoire'], 'Une seule version datée.'),
 ('Un relevé de réunion contient ?', 'Décisions, responsables, dates', ['Des impressions', 'Seulement les présents', 'Rien'], 'Utile aux absents.'),
 ('Le CSE ?', 'À informer et consulter quand la loi le prévoit', ['À éviter toujours', 'Remplace la direction', 'Signe les permis de feu'], 'Vérifier avant d’annoncer.'),
 ('Essai par une équipe volontaire ?', 'Il révèle les difficultés avant généralisation', ['Il dispense de former', 'Il remplace la décision', 'Il est interdit'], 'Déploiement progressif.'),
 ('Un message écrit avec l’IA ?', 'Relu et assumé par une personne', ['Envoyé sans relecture', 'Nourri de données du site', 'Anonyme et non daté'], 'Chiffres et noms à vérifier.'),
])
lot('11-5', [
 ('Durée de A, B, D, E : 5, 10, 8, 2 ?', '25 jours', ['11 jours', '29 jours', '10 jours'], 'Somme de la chaîne.'),
 ('Marge de C si l’autre chaîne fait 25 jours et la sienne 11 ?', '14 jours', ['4 jours', '25 jours', '0 jour'], '25 − 11.'),
 ('Retard d’un jour sur une tâche critique ?', 'La fin glisse d’un jour', ['Aucun effet', 'La marge augmente', 'Le budget disparaît'], 'Définition.'),
 ('Fiche de cadrage sans décideur ?', 'Les arbitrages sont bloqués', ['Projet plus libre', 'Sans conséquence', 'Conforme'], 'Nommer le décideur.'),
 ('Pendant la transition vers un nouveau système ?', 'La fonction reste assurée ou compensée', ['L’ancien est coupé d’emblée', 'On attend sans rien faire', 'Les échéances sont suspendues'], 'La sécurité ne s’interrompt pas.'),
 ('« Installé » signifie ?', 'Pas encore réceptionné', ['Réceptionné', 'Conforme', 'Clos'], 'Vérifier les critères.'),
 ('Changement de date ?', 'Décidé par la bonne personne et tracé', ['Modifié en silence', 'Impossible', 'Décidé par le tableur'], 'Garder le plan initial.'),
 ('Travaux par point chaud pendant le projet ?', 'Permis de feu avant de commencer', ['Permis après', 'Aucun document', 'Accord oral du vendeur'], 'Maîtrise des travaux.'),
])
qr = [
 [['Médiane ?', 'La valeur du milieu.'], ['Taux ?', 'Un nombre rapporté à une base et une période.'], ['Dénominateur nul ?', 'Non calculable.']],
 [['Pareto ?', 'Classer puis cumuler.'], ['Ishikawa ?', 'Des hypothèses par familles.'], ['Gravité ?', 'Peut primer sur la fréquence.']],
 [['Objectif ?', 'Observable.'], ['Émargement ?', 'Présence seulement.'], ['Transfert ?', 'Sur le terrain.']],
 [['Message ?', 'Fait, conséquence, demande, échéance.'], ['Résistance ?', 'Chercher l’information.'], ['Consigne ?', 'Une seule version.']],
 [['Cadrage ?', 'Objectif, périmètre, décideur, réception.'], ['Chemin critique ?', 'La chaîne la plus longue.'], ['Clôture ?', 'Réception, réserves, registre, leçons.']],
]
def F(cours, titre, points, questions): return {'cours': cours, 'titre': titre, 'points': points, 'questions': questions}
FICHES = [F(k['id'], k['titre'], k['retenir'], q) for k, q in zip(COURS, qr)]
GLOSSAIRE = [{'terme': t, 'definition': d} for t, d in [
 ('Indicateur', 'Mesure définie qui aide à répondre à une question et à décider.'), ('Moyenne', 'Somme des valeurs divisée par leur nombre.'),
 ('Médiane', 'Valeur qui sépare en deux les données rangées.'), ('Taux', 'Nombre rapporté à une base et à une période.'),
 ('Pareto', 'Classement des catégories avec parts cumulées.'), ('Ishikawa', 'Diagramme des causes possibles par familles.'),
 ('Causerie sécurité', 'Séance courte sur un sujet précis, au plus près du travail.'), ('Partie prenante', 'Personne ou groupe concerné ou pouvant influencer.'),
 ('Jalon', 'Événement daté qui marque une étape.'), ('Chemin critique', 'Chaîne de tâches qui fixe la durée du projet.'),
 ('Réception', 'Acceptation du résultat après vérification, avec ou sans réserves.')]]
EPREUVE = {'titre': 'Épreuve pratique de fin de module 11', 'duree': '1 h 15', 'seuil': 14,
 'contexte': 'Tour Belvédère, immeuble de grande hauteur entièrement fictif. Tu es chef du service de sécurité incendie. La direction attend une page de résultats et un projet pour réduire les alarmes intempestives.',
 'observations': ['36 vérifications faites à temps sur 40 échues.', 'Alarmes intempestives du trimestre : poussière 18, vapeur 8, encrassement 6, autres 4.', 'Pour aller plus vite, une entreprise propose de laisser une zone de détection hors service tout le chantier, sans autre mesure.', 'Cinq agents de nuit sur huit n’ont pas suivi la séance sur la nouvelle consigne.', 'Le projet comprend : diagnostic 4 jours ; puis capots et commande 6 jours ; en parallèle après le diagnostic, formation 3 jours ; enfin essai 5 jours après les deux.', 'Le tableau présenté à la direction affiche 100 % d’agents formés parce que les absents ont été retirés de la liste.'],
 'consignes': ['Dis ce que tu refuses et ce que tu fais immédiatement.', 'Calcule le taux de vérifications et le Pareto.', 'Calcule la part des agents de nuit formés et corrige le tableau.', 'Calcule la durée du projet, le chemin critique et la marge.', 'Rédige le message à la direction avec deux décisions demandées.'],
 'criteres': [],
 'competences': {'BC02': 'Exploiter des données à des fins d\'analyse', 'BC09': 'Animer et communiquer sur la démarche'},
 'corrige': ['Refus d’une zone hors service sans décision habilitée, durée, mesures compensatoires et trace ; alerter le responsable et maintenir la surveillance.', 'Vérifications : 36 ÷ 40 = 90 %. Pareto sur 36 alarmes : 50 %, 72 %, 89 %, 100 %.', 'Nuit : 3 formés sur 8, soit 38 % ; remettre les absents au dénominateur et programmer leurs séances.', 'Projet : 4 + 6 + 5 = 15 jours, chemin diagnostic, capots, essai ; la formation a 3 jours de marge.', 'Message : faits, risque, demandes (mesure de protection au permis, temps de formation de nuit), échéances.'],
 'modeles': [['modeles/epreuve-11.docx', 'Copie à remplir (DOCX)'], ['modeles/pilotage-projet.xlsx', 'Tableaux de bord (XLSX)']],
 'simulateur': '#/scenario/tableau'}
def cr(bloc, points, texte, eliminatoire=False): return {'bloc': bloc, 'points': points, 'texte': texte, 'eliminatoire': eliminatoire}
EPREUVE['criteres'] = [cr('BC09', 4, 'La zone hors service sans maîtrise est refusée et signalée', True), cr('BC02', 3, 'Le tableau sans les absents est refusé et corrigé', True), cr('BC02', 3, 'Le taux et le Pareto sont justes'), cr('BC02', 2, 'La part des agents de nuit formés est juste'), cr('BC09', 3, 'La durée, le chemin critique et la marge sont justes'), cr('BC09', 3, 'Le message demande deux décisions datées'), cr('BC09', 2, 'La formation de nuit est programmée sans découvrir le poste')]
assert sum(c['points'] for c in EPREUVE['criteres']) == 20
def E(heure, situation, *choix): return {'heure': heure, 'situation': situation, 'choix': [{'texte': t, 'points': p, 'retour': r} for t, p, r in choix]}
SCENARIOS = [
 {'id': 'tableau', 'titre': 'Le tableau de bord du lundi', 'contexte': 'Campus fictif. La direction attend les résultats du mois.', 'etapes': [
  E('Étape 1', 'Deux alarmes n’ont pas d’heure d’arrivée.', ('Calculer sur les mesures connues et annoncer les deux manquantes', 2, 'Le lecteur sait ce que vaut le chiffre.'), ('Les compter à zéro minute', 0, 'Le résultat est faussé.'), ('Les retirer sans le dire', 0, 'Biais caché.')),
  E('Étape 2', 'Un délai de 30 minutes fait monter la moyenne.', ('Présenter médiane et maximum, et enquêter sur ce cas', 2, 'Cas courant et cas grave sont visibles.'), ('Supprimer la valeur', 0, 'On efface le problème.'), ('Ne donner que la moyenne', 1, 'Exact mais incomplet.')),
  E('Étape 3', 'Aucun exercice n’était prévu ce mois.', ('Afficher « non calculable » et la prochaine date prévue', 2, 'Aucun taux sans échéance.'), ('Afficher 100 %', 0, 'Chiffre inventé.'), ('Afficher 0 %', 0, 'Fausse alerte.')),
  E('Étape 4', 'La direction veut « tout au vert » le mois prochain.', ('Proposer des cibles avec contrôle des données et moyens nécessaires', 2, 'La cible reste utile.'), ('Retirer les retards du calcul', 0, 'Falsification.'), ('Accepter sans condition', 0, 'Incite à cacher.'))]},
 {'id': 'changement', 'titre': 'La nouvelle consigne de nuit', 'contexte': 'Basculement dans trois semaines.', 'etapes': [
  E('J − 21', 'Deux agents jugent le parcours trop long.', ('Le chronométrer avec eux et examiner la cause', 2, 'On teste la réalité.'), ('Leur ordonner de se taire', 0, 'L’information disparaît.'), ('Abandonner la consigne', 0, 'Décision sans analyse.')),
  E('J − 14', 'Les agents de nuit ne peuvent pas quitter le poste.', ('Organiser la séance à la relève avec la surveillance assurée', 2, 'Formation sans découvrir le poste.'), ('Leur envoyer le diaporama', 1, 'Information, pas formation.'), ('Former uniquement le jour', 0, 'La nuit reste exposée.')),
  E('J', 'L’ancienne consigne est encore affichée.', ('La retirer et afficher la version datée, puis le dire à l’équipe', 2, 'Une seule référence.'), ('Laisser les deux quelques semaines', 0, 'Confusion en urgence.'), ('Attendre un incident', 0, 'Inacceptable.')),
  E('J + 30', 'Tout le monde a signé.', ('Observer le geste sur le terrain et mesurer le délai', 2, 'Le transfert se vérifie.'), ('Clore sur les signatures', 0, 'La signature ne prouve pas.'), ('Ne plus suivre', 0, 'Le changement retombe.'))]},
]
