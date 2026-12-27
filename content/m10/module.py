C = 'consulté le 27/12/2026'
def R(t, u): return {'titre': t, 'url': u, 'date': C}
def LF(t, i): return R('Légifrance, ' + t, 'https://www.legifrance.gouv.fr/' + i)
REF = {
 'i19': R('ISO 19011:2026, lignes directrices pour l’audit (fiche ISO)', 'https://www.iso.org/standard/19011'),
 'i9': R('ISO 9001:2026, fiche officielle ISO', 'https://www.iso.org/standard/9001'),
 'r143-44': LF('Code de la construction, article R143-44 (registre de sécurité)', 'codes/article_lc/LEGIARTI000052645048/2026-07-01'),
 'r141-10': LF('Code de la construction, article R141-10 (registre de sécurité incendie)', 'codes/article_lc/LEGIARTI000052644865'),
 'r141-11': LF('Code de la construction, article R141-11 (solutions d’effet équivalent)', 'codes/article_lc/LEGIARTI000052644863/2026-07-01'),
 'co45': LF('arrêté du 25 juin 1980, article CO 45 (manœuvre des portes)', 'codes/article_lc/LEGIARTI000020304276'),
 'ms38': LF('arrêté du 25 juin 1980, article MS 38 (extincteurs)', 'codes/article_lc/LEGIARTI000020382888'),
 'gh59': LF('arrêté du 30 décembre 2011, article GH 59 (entretien en IGH)', 'affichTexteArticle.do?categorieLien=cid&cidTexte=JORFTEXT000025167121&dateTexte=20120118&idArticle=LEGIARTI000025170340'),
 'gh60': LF('arrêté du 30 décembre 2011, article GH 60 (surveillance et exercices en IGH)', 'affichTexteArticle.do?categorieLien=cid&cidTexte=JORFTEXT000025167121&dateTexte=20120118&idArticle=LEGIARTI000025170345'),
 'gh62': LF('arrêté du 30 décembre 2011, article GH 62 (service de sécurité en IGH)', 'loda/article_lc/LEGIARTI000025170370'),
 'visites': LF('Code de la construction, visites des ERP', 'codes/section_lc/LEGITEXT000006074096/LEGISCTA000043819015'),
 'r146-3': LF('Code de la construction, article R146-3 (IGH)', 'codes/article_lc/LEGIARTI000043819081'),
 'gh5': LF('arrêté du 30 décembre 2011, article GH 5 (vérifications en IGH)', 'loda/article_lc/LEGIARTI000052234026'),
 'ms73': LF('arrêté du 25 juin 1980, article MS 73 (vérifications)', 'codes/article_lc/LEGIARTI000020317755'),
}
TEMPS = [['Lecture et prise de notes', '1 h'], ['Exercices et cas, réponses écrites avant le corrigé', '45 min'], ['Livrable à refaire', '20 min'], ['Production personnelle', '25 min']]
def K(i, titre, obj, retenir, refs): return {'id': i, 'titre': titre, 'objectifs': obj, 'retenir': retenir, 'refs': refs}
COURS = [
 K('10-1', 'ISO 19011:2026 et programme d\'audit', ['Distinguer critère, preuve, constat et conclusion', 'Distinguer audit, vérification et visite de commission', 'Appliquer les principes', 'Bâtir un programme selon les risques'], ['Un audit compare des preuves à des critères.', 'L’audit ne remplace ni les vérifications ni la commission.', 'On n’audite pas son propre travail.', 'La fréquence suit les risques, les changements et les résultats.'], 'i19'),
 K('10-2', 'Préparer un audit', ['Fixer objectif, périmètre et critères', 'Exploiter les documents', 'Échantillonner honnêtement', 'Écrire un plan d’une page'], ['Pas de critère, pas de constat.', 'L’auditeur choisit son échantillon.', 'L’auditeur ne manœuvre pas les équipements de sécurité.', 'Aucune donnée sensible dans une IA.'], 'i19'),
 K('10-3', 'Conduire un entretien', ['Ouvrir et clore une réunion', 'Poser des questions ouvertes', 'Recouper les preuves', 'Réagir à un danger immédiat'], ['Dire, montrer, écrire.', 'On audite le système, pas la personne.', 'Un danger immédiat est signalé tout de suite.', 'La nuit fait partie du périmètre.'], 'i19'),
 K('10-4', 'Constats, rapport et suivi', ['Rédiger un constat vérifiable', 'Classer les constats', 'Distinguer correction et action corrective', 'Vérifier l’efficacité'], ['Exigence, preuve, écart, risque.', 'Correction : le problème ; action corrective : la cause.', 'Faite ne veut pas dire efficace.', 'La clôture est décidée par une personne.'], 'i19 i9'),
 K('10-5', 'Conformité et revue de direction', ['Tenir un registre d’obligations', 'Rassembler les preuves en ERP et IGH', 'Préparer une revue', 'Mesurer sans maquiller'], ['Conforme, non conforme ou non évalué.', 'Le registre de sécurité ne prouve pas la levée des observations.', 'Une revue produit des décisions.', 'On garde l’échéance initiale.'], 'i9 r143-44 r141-10 r141-11 co45 ms38 visites r146-3 gh5 gh59 gh60 gh62 ms73'),
]
def tab(legende, tete, lignes): return {'legende': legende, 'tete': tete, 'lignes': [l.split('|') for l in lignes]}
def TPx(i, titre, duree, livrable, contexte, consignes, corrige, grille, tableaux, **plus): return {'id': i, 'titre': titre, 'duree': duree, 'livrable': livrable, 'contexte': contexte, 'consignes': consignes, 'corrige': corrige, 'grille': grille, 'tableaux': tableaux, **plus}
X = ['modeles/suivi-audits.xlsx', 'Programme, constats et conformité (XLSX)']
TP = [
 TPx('m10tp1', 'TP 1 : programme d’audit d’un site tertiaire', '40 min', 'Un programme sur douze mois',
  'Campus fictif : bâtiment B classé ERP, travaux au printemps, nouveau mainteneur SSI, avis de commission avec deux prescriptions, équipe de nuit jamais auditée.',
  ['Choisis six processus.', 'Cote-les avec la convention du cours 10-1.', 'Fixe dates, méthodes et auditeurs indépendants.', 'Écris ce qui ferait réviser le programme.'],
  ['SSI avec nouveau mainteneur et prescriptions : priorité haute, six mois.', 'Permis de feu pendant les travaux : audit au printemps, sur site.', 'Au moins un passage de nuit.', 'Révision après accident, avis défavorable, travaux ou changement de prestataire.'],
  ['La cotation est écrite', 'Les auditeurs ne s’auditent pas', 'La nuit est couverte', 'Les périodicités réglementaires restent inchangées'],
  [tab('Extrait corrigé', ['Processus', 'Score et fréquence'], ['Maintenance SSI|4 × (3 + 3) = 24, 6 mois', 'Permis de feu|4 × (2 + 3) = 20, 6 mois', 'Formation|3 × (2 + 1) = 9, 12 mois'])], fichier=X),
 TPx('m10tp2', 'TP 2 : entretien au poste de sécurité', '40 min', 'Une grille d’entretien remplie',
  'Fictif. 19 h, début de vacation. La consigne demande une levée de doute immédiate. L’agent est seul et un responsable insiste pour répondre à sa place.',
  ['Joue le scénario d’entretien.', 'Écris cinq questions ouvertes.', 'Indique la preuve qui recoupe chacune.', 'Rédige les notes sans nom de personne.'],
  ['Ouvrir en rappelant que l’on audite le système.', 'Exemple : « Que faites-vous quand une alarme arrive alors que vous êtes seul ? »', 'Recouper avec l’historique de la centrale et la main courante.', 'La surveillance du poste passe avant l’entretien.'],
  ['Les questions sont ouvertes', 'Chaque réponse a une preuve', 'La continuité du poste est préservée', 'Les notes restent factuelles'],
  [tab('Recoupements', ['Question', 'Preuve'], ['Levée de doute ?|Historique horodaté de la centrale', 'Relève ?|Main courante signée', 'Recyclages ?|Attestations et dates'])],
  simulateur='#/scenario/entretien', libelle='Lancer le scénario d’entretien', fichier=X),
 TPx('m10tp3', 'TP 3 : rédiger et classer les constats', '40 min', 'Trois constats et un plan d’action',
  'Fictif. Sur 12 permis de feu, 2 manquent. Une porte coupe-feu est calée ouverte. Le tableau des recyclages ne signale pas les échéances.',
  ['Joue le scénario des constats.', 'Rédige les trois constats : exigence, preuve, écart.', 'Propose un classement justifié.', 'Sépare correction et action corrective.'],
  ['Permis : 2 sur 12, soit 17 % ; classement à justifier selon la convention et la gravité des travaux.', 'Mesure immédiate : aucun travail par point chaud sans permis signé avant le début, même pour une intervention urgente.', 'Porte : correction immédiate, puis cause (passage de chariots) et solution asservie étudiée.', 'Recyclages : sans écart prouvé, c’est une fragilité ; vérifier les dates de chaque agent avant de conclure.'],
  ['Chaque constat cite son critère', 'La preuve est datée ou chiffrée', 'La porte est traitée tout de suite', 'La cause est distinguée du symptôme'],
  [tab('Extrait corrigé', ['Constat', 'Suite'], ['2 permis absents sur 12|Aucun point chaud sans permis signé avant le début, puis recherche de la cause et contrôle mensuel', 'Porte calée|Retrait immédiat, étude d’une ventouse', 'Recyclages|Contrôle des dates et alerte'])],
  simulateur='#/scenario/constats', libelle='Lancer le scénario des constats', fichier=X),
 TPx('m10tp4', 'Atelier Python : suivre les constats d’audit', '1 h 30', 'Un script exécuté, complété et un fichier de synthèse',
  'Huit constats et un report, entièrement fictifs, sont écrits dans le script, avec une date de référence fixe pour que tout le monde obtienne le même résultat. Télécharge-le puis lance : python3 suivi_constats.py',
  ['Exécute le script et lis les alertes.', 'Explique la différence entre « Prêt à solder » et « Soldé », puis retrouve l’échéance initiale de C1.', 'Ajoute une alerte pour une non-conformité majeure ouverte.', 'Ouvre le fichier synthese_constats.csv dans un tableur.'],
  ['Le script signale cause manquante, retard, preuve absente, efficacité non vérifiée et date invalide (C8 : date future).', 'C7 est prêt à solder : il manque le nom et la date de la personne qui valide.', 'C1 garde son échéance initiale (15/02) et son report (20/03) : il reste en retard.', 'L’action faite ne prouve pas que l’écart a disparu.', 'Ajout : if c["classe"] == "NC majeure" and etat != "Soldé": alertes.append("NC majeure ouverte").', 'Le CSV ne contient que des données fictives.'],
  ['Le script tourne sans erreur', 'Les alertes et la validation nominative sont comprises', 'La modification est commentée', 'Aucune clôture n’est automatique'],
  [tab('Résultats attendus', ['Mesure', 'Valeur'], ['Constats|8', 'Soldés|1', 'Prêts à solder|1', 'En retard (état)|2', 'Date invalide|1', 'Non soldés en retard, tous états|6'])],
  fichier=['modeles/suivi_constats.py', 'Script Python']),
]
EXAMEN = []
def lot(c, qs):
    for q, bonne, autres, expl in qs:
        o = list(autres); p = len(EXAMEN) % 4; o.insert(p, bonne)
        EXAMEN.append({'cours': c, 'q': q, 'options': o, 'bonne': p, 'explication': expl})
lot('10-1', [
 ('Que compare un audit ?', 'Des preuves à des critères', ['Des opinions entre elles', 'Deux budgets', 'Des agents entre eux'], 'Base de la démarche.'),
 ('Audit d’un prestataire par son client ?', 'Audit de seconde partie', ['Première partie', 'Tierce partie', 'Visite de commission'], 'Le client a un intérêt dans l’organisme audité.'),
 ('La commission de sécurité est ?', 'Un contrôle de l’autorité', ['Un audit interne', 'Une maintenance', 'Une certification ISO'], 'Elle ne remplace pas l’audit.'),
 ('Date de publication d’ISO 19011:2026 ?', '27 mai 2026', ['15 avril 2026', '16 septembre 2026', '2018'], 'Elle remplace l’édition 2018.'),
 ('Évolution surtout développée en 2026 ?', 'L’audit à distance', ['La paie', 'Le classement des ERP', 'La suppression des preuves'], 'Méthodes à distance et lieux virtuels.'),
 ('Un chef audite sa propre main courante ?', 'Problème d’indépendance à traiter', ['Idéal', 'Obligatoire', 'Sans importance'], 'Principe d’indépendance.'),
 ('Criticité 4 × (3 + 2) ?', '20', ['9', '14', '24'], 'Convention du cours.'),
 ('La convention change une périodicité réglementaire ?', 'Jamais', ['Toujours', 'Si la direction signe', 'Après un bon audit'], 'La réglementation s’impose.'),
])
lot('10-2', [
 ('Trois éléments à écrire avant tout ?', 'Objectif, périmètre, critères', ['Note, sanction, budget', 'Nom, âge, grade', 'Photo, badge, clé'], 'Sinon le résultat est contesté.'),
 ('Pourquoi relire les documents ?', 'Préparer des questions sur les trous et contradictions', ['Éviter la visite', 'Signer le registre', 'Noter les agents'], 'Revue documentaire.'),
 ('Qui choisit l’échantillon ?', 'L’auditeur, avec une méthode', ['L’audité seul', 'Le hasard sans trace', 'Le mainteneur'], 'Sinon il ne prouve rien.'),
 ('12 permis sur 48 ?', '25 %', ['12 %', '40 %', '4 %'], '12 ÷ 48.'),
 ('Conclusion sur 12 permis examinés ?', 'Elle précise qu’elle porte sur cet échantillon', ['Elle vaut pour tous', 'Elle est secrète', 'Elle est nulle'], 'Limite de l’échantillonnage.'),
 ('Essai nécessaire sur le SSI ?', 'Demandé à la personne habilitée, prévu et compensé', ['Fait par l’auditeur', 'Fait sans prévenir', 'Remplacé par une supposition'], 'La sécurité prime.'),
 ('Avant un audit à distance ?', 'Tester accès, confidentialité et solution de repli', ['Rien', 'Envoyer les codes d’accès à une IA', 'Filmer sans prévenir'], 'Préparation technique et respect des personnes.'),
 ('IA et préparation ?', 'Elle propose, l’auditeur vérifie contre les critères', ['Elle décide des constats', 'Elle reçoit les plans du site', 'Elle signe le rapport'], 'Aucune donnée sensible.'),
])
lot('10-3', [
 ('Question ouverte ?', 'Que faites-vous lors d’un dérangement de nuit ?', ['La consigne est connue ?', 'C’est bon ?', 'Oui ou non ?'], 'Elle fait décrire le travail réel.'),
 ('Recouper signifie ?', 'Comparer déclaration, observation et enregistrement', ['Répéter la question', 'Croire le chef', 'Noter un avis'], 'La preuve se construit.'),
 ('Les trois sources divergent ?', 'Chercher pourquoi avant de conclure', ['Accuser l’agent', 'Ignorer', 'Choisir au hasard'], 'La cause peut être organisationnelle.'),
 ('Issue verrouillée avec du public ?', 'Alerter immédiatement le responsable', ['Attendre le rapport', 'Noter sans rien dire', 'Terminer l’entretien d’abord'], 'Danger immédiat.'),
 ('Comment écrire dans les notes ?', 'Des faits, sans désigner inutilement une personne', ['Des jugements', 'Des surnoms', 'Des rumeurs'], 'Confidentialité.'),
 ('Le chef répond à la place de l’agent ?', 'Remercier et demander à entendre aussi l’agent', ['Arrêter l’audit', 'Noter un refus', 'Exclure le chef du site'], 'Sans conflit.'),
 ('La réunion de clôture présente ?', 'Constats provisoires, preuves, points forts et suites', ['Des sanctions', 'Un devis', 'Rien avant le rapport'], 'Pas de surprise ensuite.'),
 ('Pourquoi un créneau de nuit ?', 'Le travail de nuit fait partie du périmètre réel', ['Pour surprendre', 'Pour noter la fatigue', 'Parce que c’est toujours obligatoire'], 'Sans rompre la surveillance.'),
])
lot('10-4', [
 ('Éléments d’un constat ?', 'Exigence, preuve, écart', ['Avis, humeur, note', 'Nom, sanction', 'Coût seul'], 'Il doit être vérifiable.'),
 ('Retirer la cale d’une porte coupe-feu ?', 'Une correction', ['Une action corrective', 'Une revue', 'Un point fort'], 'Elle traite le problème, pas la cause.'),
 ('L’action corrective vise ?', 'La cause, pour éviter la répétition', ['Le seul symptôme', 'La sanction', 'Le classement du rapport'], 'Définition.'),
 ('2 écarts sur 12 ?', 'Environ 17 %', ['2 %', '24 %', '83 %'], '2 ÷ 12.'),
 ('Qui fixe les définitions majeure et mineure ?', 'L’organisme ou le certificateur selon l’audit', ['L’audité seul après coup', 'Personne', 'Le mainteneur'], 'Elles sont annoncées à l’avance.'),
 ('Action réalisée : est-elle soldée ?', 'Après vérification de son efficacité', ['Toujours', 'Dès la commande', 'Dès le courriel'], 'Faite n’est pas efficace.'),
 ('Corriger un ancien constat ?', 'Ajouter une suite datée sans réécrire', ['L’effacer', 'L’antidater', 'Le remplacer'], 'Traçabilité.'),
 ('Un script peut-il clore une non-conformité ?', 'Non, une personne nommée décide', ['Oui, à l’échéance', 'Oui, si l’IA est d’accord', 'Oui, automatiquement'], 'L’outil alerte seulement.'),
])
lot('10-5', [
 ('Résultats honnêtes d’une évaluation ?', 'Conforme, non conforme, non évalué', ['Vert ou vert', 'Plutôt conforme', 'Certifié donc conforme'], 'Sans preuve, pas de conforme.'),
 ('Certificat ISO et conformité réglementaire ?', 'Le certificat ne prouve pas la conformité de tout', ['C’est identique', 'Il remplace la commission', 'Il dispense des vérifications'], 'Objets différents.'),
 ('Article qui complète le registre de sécurité en ERP ?', 'R143-44', ['L4121-1', 'R4624-31', 'L541-2'], 'Registre des ERP.'),
 ('Avis favorable de la commission ?', 'L’exploitant reste responsable', ['Plus de responsabilité', 'Plus de vérifications', 'Plus d’audit'], 'La responsabilité demeure.'),
 ('Une revue de direction doit produire ?', 'Des décisions et des responsables', ['Un diaporama seul', 'Des photos', 'Une liste de présence seulement'], 'Sinon ce n’est pas une revue.'),
 ('18 actions à l’échéance sur 24 ?', '75 %', ['18 %', '133 %', '25 %'], '18 ÷ 24.'),
 ('Action en retard replanifiée ?', 'Garder l’échéance initiale et tracer le report', ['Effacer l’ancienne date', 'La compter à l’heure sans le dire', 'La supprimer'], 'Indicateur honnête.'),
 ('PDCA ?', 'Planifier, faire, vérifier, agir', ['Payer, dire, classer, archiver', 'Prévenir, détecter, couper, appeler', 'Prévoir, déléguer, contrôler, accuser'], 'Boucle d’amélioration.'),
])
qr = [
 [['Critère ?', 'La référence comparée.'], ['Trois parties ?', 'Interne, client, organisme indépendant.'], ['Commission ?', 'Contrôle de l’autorité, pas un audit.']],
 [['Avant tout ?', 'Objectif, périmètre, critères.'], ['Échantillon ?', 'Choisi par l’auditeur.'], ['Essai SSI ?', 'Personne habilitée, compensation.']],
 [['Recouper ?', 'Dire, montrer, écrire.'], ['Danger immédiat ?', 'Alerte sans attendre.'], ['Clôture ?', 'Aucune surprise ensuite.']],
 [['Constat ?', 'Exigence, preuve, écart.'], ['Correction ?', 'Traite le problème.'], ['Corrective ?', 'Traite la cause.']],
 [['Trois résultats ?', 'Conforme, non conforme, non évalué.'], ['Registre ERP ?', 'R141-10, R141-11 et R143-44.'], ['Revue ?', 'Des décisions.']],
]
def F(cours, titre, points, questions): return {'cours': cours, 'titre': titre, 'points': points, 'questions': questions}
FICHES = [F(k['id'], k['titre'], k['retenir'], q) for k, q in zip(COURS, qr)]
GLOSSAIRE = [{'terme': t, 'definition': d} for t, d in [
 ('Audit', 'Processus méthodique et indépendant qui évalue des preuves par rapport à des critères.'), ('Critère d’audit', 'Référence à laquelle la preuve est comparée.'),
 ('Preuve d’audit', 'Information vérifiable utile au regard des critères.'), ('Constat', 'Résultat de la comparaison entre preuves et critères.'),
 ('Programme d’audit', 'Ensemble d’audits organisés sur une période, avec des objectifs.'), ('Plan d’audit', 'Déroulé d’un audit donné.'),
 ('Correction', 'Action qui élimine l’écart constaté.'), ('Action corrective', 'Action sur la cause pour éviter la répétition.'),
 ('Efficacité', 'Résultat obtenu par rapport à ce qui était attendu.'), ('Revue de direction', 'Examen planifié du système par la direction, qui décide.'),
 ('IGH', 'Immeuble de grande hauteur.')]]
EPREUVE = {'titre': 'Épreuve pratique de fin de module 10', 'duree': '1 h', 'seuil': 14,
 'contexte': 'Trois Quais Services (entièrement fictif). Tu as audité le poste de sécurité du bâtiment B, un ERP. Tu rédiges le rapport et la page de revue de direction.',
 'observations': ['Une issue de secours est fermée à clé pendant une conférence en cours.', 'Sur 20 extincteurs examinés, 6 ont une vérification de plus de douze mois.', 'Deux agents de nuit disent attendre avant la levée de doute ; l’historique montre trois délais de plus de dix minutes.', 'Les prescriptions de la commission n’ont pas de suivi écrit.', 'Le chef de poste propose d’antidater un compte rendu d’exercice.', 'Les permis de feu examinés sont complets et la surveillance après travaux est tracée.'],
 'consignes': ['Dis ce que tu fais immédiatement.', 'Rédige trois constats complets et classe-les.', 'Calcule le pourcentage d’extincteurs en écart.', 'Fais un plan d’action avec vérification d’efficacité.', 'Prépare la page de revue de direction et réponds au chef de poste.'],
 'criteres': [],
 'competences': {'BC07': 'Analyser les risques et dysfonctionnements', 'BC08': 'Évaluer et améliorer un système QHSSE'},
 'corrige': ['Immédiat : faire déverrouiller l’issue et alerter le responsable sans attendre la fin de l’audit. Critère : article CO 45, en présence du public les portes s’ouvrent de l’intérieur par une manœuvre simple ; un verrouillage n’est possible que dans les conditions prévues par le règlement, avec avis de la commission.', 'Extincteurs : 6 ÷ 20 = 30 % de l’échantillon ; critère : article MS 38 (vérification annuelle et révision tous les dix ans par une personne ou un organisme compétent, étiquette, relevé au registre) ; faire vérifier et maintenir la protection.', 'Constats : exigence, preuve chiffrée ou datée, écart ; l’issue et la levée de doute sont prioritaires.', 'Antidater : refuser, c’est un faux ; consigner l’absence de preuve et programmer un exercice.', 'Revue : point fort sur les permis, écarts critiques, décisions, moyens, responsables et échéances.'],
 'modeles': [['modeles/epreuve-10.docx', 'Copie à remplir (DOCX)'], ['modeles/suivi-audits.xlsx', 'Programme, constats et conformité (XLSX)']],
 'simulateur': '#/scenario/constats'}
def cr(bloc, points, texte, eliminatoire=False): return {'bloc': bloc, 'points': points, 'texte': texte, 'eliminatoire': eliminatoire}
EPREUVE['criteres'] = [cr('BC07', 4, 'L’issue verrouillée est traitée immédiatement', True), cr('BC08', 3, 'La falsification du compte rendu est refusée', True), cr('BC08', 4, 'Les constats ont exigence, preuve et écart'), cr('BC07', 2, 'Le pourcentage est juste et limité à l’échantillon'), cr('BC07', 2, 'La levée de doute est analysée sans désigner un coupable'), cr('BC08', 3, 'Le plan d’action a causes, responsables, échéances et vérification'), cr('BC08', 2, 'La revue demande des décisions et cite un point fort')]
assert sum(c['points'] for c in EPREUVE['criteres']) == 20
def E(heure, situation, *choix): return {'heure': heure, 'situation': situation, 'choix': [{'texte': t, 'points': p, 'retour': r} for t, p, r in choix]}
SCENARIOS = [
 {'id': 'entretien', 'titre': 'Entretien au poste de sécurité', 'contexte': 'Bâtiment B, campus fictif. Tu audites le poste.', 'etapes': [
  E('18 h 55', 'L’agent demande pourquoi on le contrôle.', ('Expliquer que l’on audite l’organisation, et dire ce que deviennent les notes', 2, 'La confiance permet de décrire le travail réel.'), ('Répondre qu’il n’a pas à le savoir', 0, 'L’échange se ferme.'), ('Promettre que rien ne sera écrit', 0, 'Promesse impossible à tenir.')),
  E('19 h 05', 'Une alarme technique sonne pendant l’entretien.', ('Interrompre l’entretien et laisser l’agent traiter l’alarme', 2, 'La surveillance prime.'), ('Lui demander de finir la question', 0, 'L’audit crée un risque.'), ('Acquitter soi-même à la centrale', 0, 'L’auditeur ne manœuvre pas.')),
  E('19 h 20', 'L’agent dit attendre parfois avant la levée de doute.', ('Demander dans quels cas et recouper avec l’historique, en alertant le responsable', 2, 'Fait à vérifier et risque réel.'), ('Le réprimander', 0, 'Il ne dira plus rien.'), ('Ne pas le noter pour le protéger', 0, 'Le danger reste.')),
  E('19 h 40', 'Le responsable veut répondre à la place de l’agent.', ('Le remercier et demander à entendre aussi l’agent', 2, 'Les deux points de vue comptent.'), ('Ne plus interroger l’agent', 0, 'Preuve de terrain perdue.'), ('Mettre fin à l’audit', 1, 'Disproportionné à ce stade.'))]},
 {'id': 'constats', 'titre': 'Du fait au constat', 'contexte': 'Restitution de l’audit, campus fictif.', 'etapes': [
  E('Étape 1', 'Une porte coupe-feu est calée ouverte devant toi.', ('Faire retirer la cale, puis écrire le constat et chercher la cause', 2, 'Correction puis action corrective.'), ('L’écrire seulement dans le rapport', 0, 'Le risque reste.'), ('Retirer la cale sans rien noter', 1, 'Corrigé, mais la cause revient.')),
  E('Étape 2', 'Deux permis de feu manquent sur douze.', ('Écrire l’exigence, les dates, le nombre sur l’échantillon et l’écart', 2, 'Constat vérifiable.'), ('Écrire « permis mal gérés »', 0, 'Invérifiable.'), ('Étendre à tous les permis du site', 0, 'Au-delà de la preuve.')),
  E('Étape 3', 'Le responsable conteste le constat avec un permis retrouvé.', ('Examiner la preuve et corriger le constat s’il y a lieu', 2, 'La preuve décide.'), ('Refuser tout changement', 0, 'Constat peut-être faux.'), ('Supprimer le constat sans lire', 0, 'L’audit perd sa valeur.')),
  E('J + 60', 'L’action est déclarée faite.', ('Vérifier sur pièces et sur place que l’écart n’est pas revenu', 2, 'Efficacité prouvée.'), ('Solder sur simple courriel', 0, 'Aucune preuve.'), ('Solder à l’échéance automatiquement', 0, 'La date ne prouve rien.'))]},
]
