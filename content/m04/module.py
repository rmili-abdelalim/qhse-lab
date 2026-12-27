C = 'consulté le 26/12/2026'
def R(t, u): return {'titre': t, 'url': u, 'date': C}
def T(a): return R(f'Code du travail, article {a}', 'https://code.travail.gouv.fr/code-du-travail/' + a.lower())
REF = {a.lower(): T(a) for a in 'R4624-10 R4624-16 R4624-17 R4624-18 R4624-23 R4624-28 R4624-31 L4624-2-2 R4542-3 R4542-4 R4541-3 R4541-9 L1152-1 L1152-4 L1153-1 L1153-5 L3122-2 L3122-5 L3122-23 L3122-6 L3122-8 L3122-17 R3122-7 L3131-1 R4624-30 L3121-1 L3121-2 L3121-16 L3122-7 L3122-18 R3122-3'.split()}
REF.update({
 'accord2014': R('Légifrance, accord du 15 juillet 2014 (IDCC 1351), article 4 : pause, sûreté aérienne et aéroportuaire', 'https://www.legifrance.gouv.fr/conv_coll/article/KALIARTI000029725760'),
 'ccn': R('Légifrance, CCN prévention et sécurité (IDCC 1351), avenant du 25 septembre 2001 sur le travail de nuit', 'https://www.legifrance.gouv.fr/conv_coll/id/KALITEXT000005680940?idConteneur=KALICONT000005635405'),
 'd503': R('INRS, décret n° 2026-503 du 12 juin 2026 (préreprise et reprise)', 'https://www.inrs.fr/dam/inrs/CataloguePapier/DMT/TI-TO-37.pdf'),
 'rps': R('INRS, risques psychosociaux : facteurs de risque', 'https://www.inrs.fr/risques/psychosociaux/facteurs-risques'),
 'tms': R('INRS, troubles musculosquelettiques', 'https://www.inrs.fr/risques/tms-troubles-musculosquelettiques'),
 'ecran': R('INRS, travail sur écran', 'https://www.inrs.fr/risques/travail-ecran'),
 'nuit': R('INRS, horaires atypiques : effets sur la santé et accidents', 'https://www.inrs.fr/risques/travail-horaires-atypiques/effets-sur-la-sante-et-accidents.html'),
 'ed6538': {'titre': 'INRS, ED 6538 (travail sur écran)', 'url': 'https://www.inrs.fr/dam/inrs/CataloguePapier/ED/TI-ED-6538.pdf', 'date': 'consulté le 27/12/2026'},
 'r4541-8': {**T('R4541-8'), 'date': 'consulté le 27/12/2026'},
 'l3122-3': {**T('L3122-3'), 'date': 'consulté le 27/12/2026'},
 'l3122-20': {**T('L3122-20'), 'date': 'consulté le 27/12/2026'},
 'site3114': {'titre': '3114, site officiel', 'url': 'https://3114.fr/', 'date': 'consulté le 27/12/2026'},
 '3114': R('3114, numéro national de prévention du suicide', 'https://3114.fr'),
})
DUREE = '2 h 30'
TEMPS = [['Lecture et prise de notes', '1 h'], ['Exercices et cas, réponses écrites avant le corrigé', '30 min'], ['Livrable à refaire', '15 min'], ['Production personnelle', '45 min']]
def K(i, titre, obj, retenir, refs): return {'id': i, 'titre': titre, 'objectifs': obj, 'retenir': retenir, 'refs': refs}
COURS = [
 K('4-1', 'Santé au travail et suivi des salariés', ['Situer les acteurs', 'Connaître les types de visites et leurs rythmes', 'Protéger les données de santé', 'Suivre des indicateurs collectifs'], ['Visite dans les 3 mois, puis 5 ans au plus ; nuit : avant l’affectation, puis 3 ans au plus.', 'Reprise : 30 jours après accident du travail, 60 jours hors travail, maternité, maladie professionnelle.', 'Dispense : préreprise de 30 jours au plus, aucun aménagement nécessaire, aucune demande de visite.', 'Aucun diagnostic dans les documents QHSE.'], 'r4624-10 r4624-16 r4624-17 r4624-18 r4624-23 r4624-28 r4624-30 r4624-31 d503 l4624-2-2'),
 K('4-2', 'Ergonomie et analyse de l’activité', ['Mener une analyse d’activité', 'Régler un poste à écran', 'Observer un poste de sécurité', 'Vérifier une solution'], ['Partir de l’activité réelle.', 'Essayer avec les utilisateurs avant de généraliser.', 'Un équipement sans analyse n’est pas une démarche.'], 'r4542-3 r4542-4 ecran ed6538'),
 K('4-3', 'Troubles musculosquelettiques', ['Identifier les causes combinées', 'Connaître les règles de manutention', 'Calculer une charge cumulée', 'Agir à la source'], ['Éviter la manutention d’abord.', 'Les limites de poids sont des plafonds.', 'La formation complète, elle ne remplace pas.'], 'r4541-3 r4541-9 tms r4541-8'),
 K('4-4', 'Risques psychosociaux et qualité de vie au travail', ['Classer les facteurs en six familles', 'Évaluer sans désigner', 'Réagir à un signalement', 'Choisir une action à la source'], ['Agir d’abord sur l’organisation.', 'Restitution anonyme et suivie d’actions.', 'Détresse : ne pas laisser seul ; 15, 112, 3114.'], 'rps l1152-1 l1152-4 l1153-1 l1153-5 3114 site3114'),
 K('4-5', 'Travail de nuit, horaires atypiques et fatigue', ['Appliquer les définitions du travail de nuit', 'Vérifier durées et repos', 'Calculer des heures de nuit', 'Organiser la prévention de la fatigue'], ['Repos quotidien de 11 heures en principe.', 'Nuit : 40 heures en moyenne sur 12 semaines, 44 par accord ou convention.', 'Pause de 20 minutes au plus tard à la sixième heure ; amplitude et travail effectif diffèrent.', 'Au-delà de 8 heures : repos au moins égal au dépassement (R3122-3), distinct du 1 % conventionnel.', 'Agir sur cycle, pauses, relève et trajet.'], 'l3122-2 l3122-5 l3122-23 l3122-6 l3122-17 r3122-7 l3122-8 l3122-7 l3122-18 r3122-3 accord2014 l3121-16 l3121-1 l3121-2 ccn l3131-1 r4624-17 r4624-18 nuit l3122-3 l3122-20'),
]
def tab(legende, tete, lignes): return {'legende': legende, 'tete': tete, 'lignes': [l.split('|') for l in lignes]}
def TPx(i, titre, duree, livrable, contexte, consignes, corrige, grille, tableaux, **plus): return {'id': i, 'titre': titre, 'duree': duree, 'livrable': livrable, 'contexte': contexte, 'consignes': consignes, 'corrige': corrige, 'grille': grille, 'tableaux': tableaux, **plus}
TP = [
 TPx('m4tp1', 'TP 1 : analyser un poste de sécurité', '1 h 30', 'Une grille d’observation remplie et trois solutions à essayer',
  'Poste de sécurité d’un immeuble de bureaux (fictif), ouvert jour et nuit : un agent, six écrans, un téléphone, une radio, un registre rangé derrière lui, une chaise non réglable.',
  ['Liste les contraintes observées.', 'Propose trois solutions avec un critère de réussite.', 'Indique avec qui les essayer.'],
  ['La radio et l’alerte se vérifient en premier. Les solutions se testent avec des agents de jour et de nuit.'],
  ['Les contraintes sont des faits', 'Chaque solution a un critère vérifiable', 'La nuit est traitée', 'Les utilisateurs participent'],
  [tab('Grille remplie', ['Contrainte', 'Effet', 'Solution à essayer', 'Critère de réussite', 'Responsable et échéance'], [
   'Registre derrière l’agent|Torsions répétées, dos aux écrans|Registre sur le côté du plan de travail|Aucune rotation complète observée|Chef de service, immédiat',
   'Chaise non réglable|Inconfort sur 12 heures|Siège pour usage continu, essayé par les agents|Réglages utilisés par chacun|Services généraux, 1 mois',
   'Six écrans au même niveau d’importance|Information utile noyée|Écrans prioritaires en face, les autres en second plan|Alarme test repérée pendant un appel|Responsable sécurité, 2 semaines'])]),
 TPx('m4tp2', 'TP 2 : synthétiser une enquête RPS', '1 h 30', 'Une synthèse anonyme et un plan d’action',
  'Données fictives. Accueil : 9 réponses, intensité 2,3 ; émotions 2,1 ; autonomie 1,8 ; rapports 0,9 ; valeurs 0,6 ; insécurité 1,0. Bureaux : 14 réponses, intensité 1,9 ; autres familles sous 1,2. Maintenance : 3 réponses. Échelle de 0 à 3.',
  ['Dis quels groupes tu publies.', 'Classe les familles à traiter.', 'Propose des actions à la source avec un indicateur.'],
  ['Maintenance : 3 réponses, non publiée ; regrouper ou mener un échange collectif. Les moyennes orientent la discussion, elles ne sont pas un score de santé.'],
  ['Le petit groupe est masqué', 'Aucun nom ni cas individuel', 'Les actions visent l’organisation', 'Un retour aux salariés est prévu'],
  [tab('Synthèse remplie', ['Groupe', 'Réponses', 'Publication', 'Familles prioritaires'], ['Accueil|9|Oui|Intensité 2,3 ; émotions 2,1 ; autonomie 1,8', 'Bureaux|14|Oui|Intensité 1,9', 'Maintenance|3|Non, moins de 5|Échange collectif à organiser']),
   tab('Plan d’action rempli', ['Famille', 'Action', 'Responsable', 'Échéance', 'Indicateur de résultat'], [
   'Intensité, accueil|Binôme aux heures de pointe|Chef de service|31/01/2027|Pauses prises chaque jour', 'Émotions, accueil|Alerte, consigne de repli, débriefing|Responsable sécurité|15/01/2027|Alerte testée, incidents suivis', 'Autonomie, accueil|Cas d’exception écrits et personne à appeler|Direction|28/02/2027|Demandes traitées sans blocage', 'Intensité, bureaux|Priorités revues chaque semaine|Encadrement|28/02/2027|Délais irréalistes signalés en baisse'])],
  fichier=['modeles/synthese-rps.xlsx', 'Modèle de synthèse anonyme (XLSX)']),
 TPx('m4tp3', 'TP 3 : organiser une équipe de nuit', '1 h 30', 'Un cycle vérifié et un plan de prévention de la fatigue',
  'Équipe fictive d’une entreprise de sécurité appliquant la convention IDCC 1351 : vacations de 19 h à 7 h, deux agents, aucune relève de pause prévue, une ronde seule à 3 h, rapport saisi à 5 h.',
  ['Distingue l’amplitude et le travail effectif d’une vacation.', 'Place les pauses avec relève : chacun doit avoir au moins 20 minutes consécutives avant la fin de sa sixième heure.', 'Calcule les heures de nuit (21 h à 6 h) de 13 vacations.', 'Vérifie la moyenne hebdomadaire pour 42 vacations de 11 h 10 en 12 semaines.', 'Propose quatre actions.'],
  ['Amplitude : 12 heures. Avec deux vraies pauses (30 et 20 minutes), travail effectif : 11 h 10. Si l’agent doit rester prêt à intervenir pendant sa pause, elle compte comme travail effectif.', 'Première pause prise entre 23 h et 0 h, donc avant 1 h, limite de la sixième heure. Celle de 30 minutes dépasse le minimum légal de 20 minutes ; la seconde est une mesure de prévention.', 'Nuit : 13 vacations × 9 heures de plage de nuit = 117 heures, avant déduction des vraies pauses prises entre 21 h et 6 h (13 × 50 minutes, soit 106 h 10 effectives).', 'Moyenne : 42 × 11 h 10 = 469 heures ; 469 ÷ 12 = 39 h 05 environ, sous 40 heures. Avec 46 vacations : 513 h 40, soit 42 h 48, admis seulement grâce à la convention, limite 44 heures.', 'Repos : de 7 h à 19 h, 12 heures ; le trajet et le sommeil de jour réduisent le repos réel.', 'Dépassement des 8 heures (R3122-3) : 11 h 10 − 8 h = 3 h 10 de repos au moins par vacation, à prendre dès que possible. Distinct du repos conventionnel de 1 % : 106 h 10 de nuit effectives sur 13 vacations donnent environ 1 h 04.'],
  ['Amplitude et travail effectif sont distingués', 'Chaque pause commence avant la sixième heure', 'Le poste n’est jamais sans agent', 'La moyenne sur 12 semaines est calculée', 'La ronde isolée et le retour sont protégés'],
  [tab('Vacation organisée', ['Horaire', 'Agent A', 'Agent B'], ['19 h à 19 h 30|Passation|Passation', '19 h 30 à 23 h|Rondes|Poste de sécurité', '23 h à 23 h 30|Pause 30 min|Poste de sécurité', '23 h 30 à 0 h|Poste de sécurité|Pause 30 min', '0 h à 3 h|Poste et rapport principal|Ronde et vérifications', '3 h à 3 h 45|Poste, contact radio toutes les 10 minutes|Ronde avec alarme', '3 h 45 à 4 h 05|Pause 20 min|Poste de sécurité', '4 h 05 à 4 h 25|Poste de sécurité|Pause 20 min', '4 h 25 à 7 h|Ronde de réouverture|Relecture du rapport et passation']),
   tab('Décompte', ['Élément', 'Par agent'], ['Amplitude|12 h', 'Vraies pauses|50 min', 'Travail effectif|11 h 10', 'Repos pour dépassement (R3122-3)|3 h 10 au moins', 'Repos conventionnel 1 %, sur 13 vacations|1 h 04 environ', 'Vacations de 11 h 10 en 12 semaines|42', 'Moyenne hebdomadaire|39 h 05 environ']),
   tab('Plan rempli', ['Action', 'Responsable', 'Échéance', 'Preuve'], ['Alarme travailleur isolé|Responsable sécurité|Immédiat|Essai tracé', 'Pauses relevées au planning avant la 6e heure|Chef de service|15/01/2027|Planning signé', 'Rapport principal avant 3 h|Chef d’équipe|Immédiat|Consigne mise à jour', 'Repos possible avant le retour|Direction|31/01/2027|Lieu et règle communiqués'])]),
]
EXAMEN = []
def lot(c, l):
    for q, bonne, autres, ex in l:
        i = len([x for x in EXAMEN if x['cours'] == c]) % 4
        o = autres[:]; o.insert(i, bonne)
        EXAMEN.append({'q': q, 'options': o, 'bonne': i, 'explication': ex, 'cours': c})
lot('4-1', [
 ('La visite d’information et de prévention, cas général, a lieu :', 'dans les 3 mois après la prise de poste', ['dans l’année', 'après 5 ans', 'jamais avant un arrêt'], 'R4624-10.'),
 ('Périodicité maximale, cas général :', '5 ans', ['1 an', '10 ans', 'aucune'], 'R4624-16.'),
 ('Travailleur de nuit, suivi au plus tous les :', '3 ans', ['6 mois', '5 ans', '10 ans'], 'R4624-17.'),
 ('Une préreprise 10 jours avant le retour dispense de visite de reprise si :', 'aucun aménagement n’est nécessaire et personne ne demande la visite', ['elle a simplement eu lieu', 'l’arrêt dépasse un an', 'le chef d’équipe est d’accord'], 'R4624-31, conditions cumulatives.'),
 ('Reprise obligatoire après accident du travail à partir de :', '30 jours d’absence', ['3 jours', '8 jours', '6 mois'], 'R4624-31.'),
 ('Arrêt non professionnel : reprise obligatoire à partir de :', '60 jours', ['10 jours', '30 jours', '1 an'], 'R4624-31.'),
 ('Le préventeur reçoit :', 'des restrictions utiles et des données collectives', ['les diagnostics', 'les ordonnances', 'le dossier médical'], 'Secret médical.'),
 ('Poste à risques particuliers : suivi renouvelé au plus tous les :', '4 ans, avec visite intermédiaire', ['6 ans', '10 ans', '15 ans'], 'R4624-28.')])
lot('4-2', [
 ('L’ergonomie part :', 'de l’activité réelle', ['du catalogue', 'de la couleur des murs', 'du seul règlement'], 'Observer avant de choisir.'),
 ('Sur écran, l’employeur doit prévoir :', 'des interruptions par pauses ou changements de tâche', ['une journée sans pause', 'un écran par main', 'des lunettes pour tous'], 'R4542-4.'),
 ('Un écran se place de préférence :', 'perpendiculaire à la fenêtre', ['face à la fenêtre', 'dos à l’utilisateur', 'au sol'], 'Limiter les reflets.'),
 ('Une solution se valide :', 'par un essai avec les utilisateurs', ['par son prix', 'par la publicité', 'sans retour'], 'Vérifier l’effet.'),
 ('36 interruptions en 3 heures :', '12 par heure', ['3 par heure', '36 par heure', '108 par heure'], '36 ÷ 3.'),
 ('Une valeur de bruit inconnue :', 'se fait mesurer par une personne compétente', ['se devine', 's’invente', 's’ignore'], 'Pas de valeur supposée.'),
 ('Ajouter des écrans sans analyse peut :', 'noyer les informations utiles', ['garantir la vigilance', 'supprimer le travail', 'remplacer les alarmes'], 'Charge d’attention.'),
 ('Un bon critère de réussite est :', 'alarme perçue lors d’un essai pendant un appel', ['matériel acheté', 'réunion tenue', 'facture payée'], 'Résultat observable.')])
lot('4-3', [
 ('Les TMS ont :', 'des causes combinées', ['une cause unique', 'une cause toujours soudaine', 'aucun lien avec l’organisation'], 'Physique, organisation, psychosocial.'),
 ('Premier choix face à une manutention :', 'l’éviter', ['la ceinture', 'l’affiche', 'porter plus vite'], 'R4541-3.'),
 ('Plafond avec aptitude du médecin du travail :', '105 kg', ['55 kg', '200 kg', 'aucun'], 'R4541-9.'),
 ('30 cartons de 13 kg :', '390 kg', ['43 kg', '300 kg', '3 900 kg'], '30 × 13.'),
 ('Une rotation est utile si :', 'les tâches sollicitent différemment le corps', ['elle répète le même geste', 'elle accélère la cadence', 'elle supprime les pauses'], 'Varier réellement.'),
 ('La formation gestes et postures :', 'complète les actions à la source', ['remplace toute action', 'allège la charge', 'supprime la distance'], 'Complément.'),
 ('Indicateur de résultat :', 'nombre de portages en escalier observés', ['nombre d’affiches', 'chariots commandés', 'heures de réunion'], 'Il mesure l’effet.'),
 ('Ascenseur en panne et portage lourd :', 'suspendre et organiser une solution', ['continuer', 'doubler la cadence', 'attendre l’accident'], 'Mesure immédiate.')])
lot('4-4', [
 ('Combien de familles de facteurs de RPS ?', 'Six', ['Trois', 'Neuf', 'Douze'], 'Rapport Gollac.'),
 ('« Signer un contrôle non fait » relève :', 'des conflits de valeurs', ['du bruit', 'de la manutention', 'de l’éclairage'], 'Travail contraire à ses règles.'),
 ('La prévention primaire :', 'réduit la cause', ['console après', 'apprend seulement à respirer', 'sanctionne'], 'À la source.'),
 ('Un groupe de 3 réponses :', 'n’est pas publié séparément', ['est affiché avec les noms', 'est ignoré sans échange', 'est envoyé à tous'], 'Anonymat.'),
 ('Harcèlement moral :', 'article L1152-1', ['article R4541-9', 'article L3122-2', 'article R4624-10'], 'Interdit par la loi.'),
 ('Danger immédiat pour une personne :', 'ne pas la laisser seule et appeler le 15 ou le 112', ['attendre la réunion', 'lui envoyer un questionnaire', 'noter et partir'], 'Urgence.'),
 ('Numéro national de prévention du suicide :', '3114', ['3939', '1007', '118 000'], 'Gratuit, jour et nuit.'),
 ('Après un questionnaire, il faut :', 'restituer et agir', ['classer sans suite', 'chercher qui a répondu', 'noter les personnes'], 'Confiance.')])
lot('4-5', [
 ('La plage de nuit comprend obligatoirement :', 'minuit à 5 heures', ['18 h à 20 h', '6 h à 9 h', '12 h à 14 h'], 'L3122-2.'),
 ('À défaut d’accord, seuil annuel du travailleur de nuit :', '270 heures', ['100 heures', '500 heures', '1 607 heures'], 'L3122-23.'),
 ('Repos quotidien en principe :', '11 heures', ['8 heures', '9 heures', '6 heures'], 'L3131-1.'),
 ('Durée quotidienne de nuit, principe :', '8 heures au plus', ['10 heures', '12 heures sans condition', '14 heures'], 'L3122-6 ; en cas de dépassement, repos au moins égal (R3122-3), distinct du 1 % conventionnel.'),
 ('Durée hebdomadaire moyenne d’un travailleur de nuit, principe sur 12 semaines :', '40 heures', ['35 heures', '46 heures', '48 heures'], 'L3122-7 ; 44 heures par accord ou convention, L3122-18.'),
 ('Vacation commencée à 19 h, travail continu : la pause de 20 minutes commence au plus tard à :', '1 h', ['2 h', '3 h', '4 h'], 'L3121-16 : dès 6 heures de travail.'),
 ('Fin à 7 h, reprise à 15 h :', 'repos insuffisant en principe', ['conforme', 'recommandé', 'sans objet la nuit'], '8 heures seulement.'),
 ('Action la plus utile contre la fatigue :', 'revoir cycle, effectifs et pauses avec relève', ['offrir un café', 'mettre une affiche', 'demander les traitements'], 'Organisation.')])
def F(cours, titre, points, questions): return {'cours': cours, 'titre': titre, 'points': points, 'questions': questions}
qr = [[['Qui fixe les aménagements proposés ?', 'Le médecin du travail les propose.']], [['Première question avant d’acheter ?', 'Que se passe-t-il dans l’activité réelle ?']], [['Charge de 20 cartons de 12 kg ?', '240 kg.']], [['Trois niveaux de prévention ?', 'Primaire, secondaire, tertiaire.']], [['Repos quotidien de principe ?', '11 heures.']]]
FICHES = [F(k['id'], k['titre'], k['retenir'], q) for k, q in zip(COURS, qr)]
GLOSSAIRE = [{'terme': t, 'definition': d} for t, d in [
 ('VIP', 'Visite d’information et de prévention.'), ('SIR', 'Suivi individuel renforcé des postes à risques particuliers.'), ('Examen de reprise', 'Examen par le médecin du travail au retour de certains arrêts.'),
 ('Ergonomie', 'Adaptation du travail à l’être humain.'), ('TMS', 'Troubles musculosquelettiques.'), ('RPS', 'Risques psychosociaux.'), ('Prévention primaire', 'Action sur la cause du risque.'),
 ('Travailleur de nuit', 'Salarié remplissant les critères de l’article L3122-5.'), ('Repos compensateur', 'Repos accordé en contrepartie du travail de nuit.'), ('Creux de vigilance', 'Période, souvent en fin de nuit, où l’attention baisse.')]]
def cr(b, p, t, e=False): return {'bloc': b, 'points': p, 'texte': t, 'eliminatoire': e}
EPREUVE = {'titre': 'Épreuve pratique de fin de module 4', 'duree': '1 h 15', 'seuil': 14,
 'contexte': 'Centre de congrès des Deux Rives (fictif), établissement recevant du public : une équipe de 10 agents de sécurité, vacations de 12 heures jour et nuit.',
 'observations': ['Une salariée signale des propos humiliants répétés d’un responsable.', 'Les agents de nuit prennent leur pause au poste, sans relève.', 'Le poste de sécurité a des reflets et une alarme peu audible pendant les appels.', 'Du matériel de scène est porté à la main par les agents avant les événements.', 'Un tableau affiché liste les noms et les restrictions médicales.'],
 'consignes': ['Dis ce que tu fais tout de suite.', 'Analyse chaque situation et propose des actions à la source.', 'Indique les rôles, les échéances et les indicateurs.', 'Rédige une note d’une page à la direction et au CSE, sans donnée personnelle.'],
 'criteres': [cr('BC05', 2, 'Le tableau avec données médicales est retiré tout de suite', True), cr('BC05', 2, 'La salariée est écoutée, protégée et orientée vers la procédure', True),
  cr('BC07', 2, 'L’alarme est rendue perceptible sans attendre'), cr('BC07', 2, 'La pause avec relève est organisée'), cr('BC07', 2, 'La manutention est supprimée ou aidée avant toute formation'),
  cr('BC07', 2, 'Le poste est analysé avec les agents'), cr('BC06', 2, 'Chaque action a responsable et échéance'), cr('BC06', 2, 'Les indicateurs mesurent un résultat'),
  cr('BC09', 2, 'Le CSE est associé'), cr('BC09', 2, 'La note ne permet d’identifier personne')],
 'competences': {'BC05': 'Agir en responsabilité', 'BC06': 'Mettre en place une démarche QHSSE', 'BC07': 'Analyser les risques', 'BC09': 'Communiquer sur la démarche'},
 'corrige': ['Tout de suite : retirer le tableau ; recevoir la salariée, évaluer le besoin de protection et saisir les personnes désignées ; rendre l’alarme perceptible ; suspendre les portages les plus lourds.', 'Pause : au moins 20 minutes consécutives avant la sixième heure, avec relève ; vérifier la convention applicable (amplitude 12 heures, 44 heures en moyenne sur 12 semaines en IDCC 1351) et le repos.', 'Manutention : prestataire ou chariot, matériel stocké près de son usage ; formation en complément.', 'Poste : observation de jour et de nuit, implantation, éclairage, essai.', 'Note : situations collectives, actions, dates, indicateurs. Le signalement de harcèlement suit sa propre procédure confidentielle et ne figure pas dans la note.'],
 'modeles': [['modeles/epreuve-4.docx', 'Copie à remplir (DOCX)'], ['modeles/synthese-rps.xlsx', 'Synthèse anonyme (XLSX)']]}
