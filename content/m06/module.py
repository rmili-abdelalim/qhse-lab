C = 'consulté le 26/12/2026'
def R(t, u): return {'titre': t, 'url': u, 'date': C}
CT = lambda a: R(f'Code du travail, article {a}', 'https://code.travail.gouv.fr/code-du-travail/' + a.lower())
LF = lambda t, i: R('Légifrance, ' + t, 'https://www.legifrance.gouv.fr/' + i)
REF = {a.lower(): CT(a) for a in 'L4121-1 R4227-29 R4227-34 R4227-37 R4227-38 R4227-39 R4227-52 R4512-7'.split()}
REF.update({
 'r143-3': LF('Code de la construction, article R143-3', 'codes/article_lc/LEGIARTI000043818943'),
 'r143-19': LF('Code de la construction, article R143-19 (catégories d’ERP)', 'codes/article_lc/LEGIARTI000043818977'),
 'r143-44': LF('Code de la construction, article R143-44 (registre de sécurité)', 'codes/article_lc/LEGIARTI000043819037'),
 'visites': LF('Code de la construction, visites des ERP', 'codes/section_lc/LEGITEXT000006074096/LEGISCTA000043819015'),
 'ge4': LF('arrêté du 25 juin 1980, article GE 4', 'loda/article_lc/LEGIARTI000020304166/1980-08-15'),
 'ms46': LF('arrêté du 25 juin 1980, article MS 46', 'codes/article_lc/LEGIARTI000021838331'),
 'ms53': LF('arrêté du 25 juin 1980, article MS 53 (SSI)', 'codes/article_lc/LEGIARTI000020317726'),
 'ms68': LF('arrêté du 25 juin 1980, article MS 68', 'codes/article_lc/LEGIARTI000020317749'),
 'ms73': LF('arrêté du 25 juin 1980, article MS 73', 'codes/article_lc/LEGIARTI000020317755'),
 'gn13': LF('arrêté du 25 juin 1980, article GN 13 (travaux)', 'codes/article_lc/LEGIARTI000020303866'),
 'gh4': LF('arrêté du 30 décembre 2011, IGH (article GH 4)', 'jorf/id/JORFSCTA000025167132'),
 'ssiap': LF('arrêté du 2 mai 2005, service de sécurité incendie', 'codes/article_lc/LEGIARTI000049957986'),
 'ed6030': R('INRS, ED 6030, le permis de feu', 'https://www.inrs.fr/dms/inrs/CataloguePapier/ED/TI-ED-6030-2/ed6030.pdf'),
 'iso22301': R('ISO 22301:2019, continuité d’activité (présentation)', 'https://www.iso.org/standard/88412.html'),
 'iso22361': R('ISO 22361:2022, gestion de crise (présentation)', 'https://www.iso.org/fr/standard/50267.html'),
})
DUREE = '2 h'
TEMPS = [['Lecture et prise de notes', '45 min'], ['Exercices et cas, réponses écrites avant le corrigé', '30 min'], ['Livrable à refaire', '20 min'], ['Production personnelle', '25 min']]
def K(i, titre, obj, retenir, refs): return {'id': i, 'titre': titre, 'objectifs': obj, 'retenir': retenir, 'refs': refs}
COURS = [
 K('6-1', 'Du poste de sécurité à la prévention', ['Situer les rôles et leurs limites', 'Passer du réflexe au pilotage', 'Rédiger une alerte utile', 'Répartir les actions avec une matrice RACI'], ['Un contrat de prestation ne supprime pas les obligations de l’employeur ni de l’exploitant.', 'La responsabilité s’apprécie au cas par cas, selon le pouvoir réel et les moyens.', 'Alerter par écrit : fait, risque, mesure immédiate, décision attendue, décideur, échéance.', 'Une fonction d’entreprise ne donne pas les prérogatives d’un emploi SSIAP.'], 'l4121-1 r143-3 ssiap ms46'),
 K('6-2', 'ERP, IGH et Code du travail', ['Qualifier un bâtiment', 'Déterminer type et catégorie d’ERP', 'Situer le rôle des commissions', 'Tenir un registre de sécurité utile'], ['Trois régimes peuvent se cumuler : travail, ERP, IGH.', 'Catégories : plus de 1 500, 701 à 1 500, 301 à 700, 300 et moins, puis 5e selon les seuils du type.', 'IGH : plus de 28 m, ou 50 m pour l’habitation.', 'La commission donne un avis ; l’autorité de police décide.', 'Lieux de travail : essais et exercices au moins tous les six mois.'], 'r4227-29 r4227-34 r4227-39 r143-19 r143-44 visites ge4 gh4'),
 K('6-3', 'Évaluer le risque incendie et explosion', ['Analyser un scénario incendie', 'Situer l’ATEX et le document de protection contre les explosions', 'Lire un système de sécurité incendie', 'Contrôler désenfumage et compartimentage'], ['Les fumées menacent les personnes avant les flammes.', 'Zones ATEX : 0, 1, 2 pour les gaz ; 20, 21, 22 pour les poussières.', 'SSI : collecte, traitement et mise en sécurité ; catégories A à E.', 'Détection et mise en sécurité ont leurs propres zones, reliées par un scénario.', 'Un percement non rebouché ruine un compartiment.'], 'r4227-52 ms53'),
 K('6-4', 'Permis de feu et entreprises extérieures', ['Savoir quand le plan de prévention est écrit', 'Encadrer un travail par point chaud', 'Définir des mesures compensatoires', 'Suivre vérifications et prestataires'], ['Plan de prévention écrit : 400 heures sur douze mois ou travaux dangereux listés.', 'Pas de travaux dangereux pour le public en sa présence (GN 13).', 'Surveillance après point chaud : au moins deux heures en pratique de référence, à adapter.', 'Protection isolée : zone minimale, durée connue, compensation, remise en service signée.', 'Entretenir et vérifier sont deux missions distinctes.'], 'r4512-7 gn13 ed6030 ms68 ms73'),
 K('6-5', 'Plan d’urgence et cellule de crise', ['Distinguer incident, urgence et crise', 'Organiser une cellule de crise', 'Tenir une main courante', 'Préparer la continuité et le retour d’expérience'], ['Des seuils écrits pour activer la cellule.', 'La consigne prévoit aussi l’évacuation des personnes handicapées.', 'Main courante : heure, fait, source, décision, responsable.', 'Continuité : activités essentielles, interruption supportable, ressources, repli essayé.'], 'r4227-37 r4227-38 iso22301 iso22361'),
]
def tab(legende, tete, lignes): return {'legende': legende, 'tete': tete, 'lignes': [l.split('|') for l in lignes]}
def TPx(i, titre, duree, livrable, contexte, consignes, corrige, grille, tableaux, **plus): return {'id': i, 'titre': titre, 'duree': duree, 'livrable': livrable, 'contexte': contexte, 'consignes': consignes, 'corrige': corrige, 'grille': grille, 'tableaux': tableaux, **plus}
TP = [
 TPx('m6tp1', 'TP 1 : piloter les vérifications du campus', '1 h 10', 'Un échéancier à jour et une note sur les retards',
  'Campus des Trois Quais (fictif), situation au 1er février 2027. SSI de catégorie A au bâtiment B, désenfumage mécanique. Dernières dates : essai hebdomadaire le 12 janvier 2027, vérification annuelle des moyens de secours le 15 décembre 2025, vérification triennale du SSI le 3 mars 2025, désenfumage le 20 février 2026, exercice d’évacuation le 10 juin 2026. Aucune date n’est connue pour la révision décennale des extincteurs.',
  ['Saisis ces dates dans le suivi des échéances.', 'Classe : en retard, sous 30 jours, à jour, sans date.', 'Dis ce que tu fais pour chaque retard.', 'Rédige la note au directeur en cinq lignes.'],
  ['En retard au 1er février 2027 : essai hebdomadaire (dû le 19 janvier), vérification annuelle (due le 15 décembre 2026), exercice (dû le 10 décembre 2026).', 'Sous 30 jours : désenfumage (dû le 20 février 2027). À jour : triennale du SSI (due le 3 mars 2028). Sans date : révision décennale, à retrouver sur les appareils et les rapports.', 'Actions : reprendre les essais hebdomadaires et tracer, commander la vérification annuelle avec date ferme, programmer l’exercice, confirmer l’intervention désenfumage. La triennale désenfumage par organisme agréé se suit aussi séparément.'],
  ['Les retards sont identifiés avec leur date due', 'L’absence de date n’est pas traitée comme conforme', 'Chaque retard a une action et un responsable', 'La note demande une décision datée'],
  [tab('Note remplie', ['Rubrique', 'Contenu'], ['Constat|Trois échéances dépassées au 1er février', 'Risque|Protection non démontrée, écart à la visite de la commission', 'Mesure immédiate|Essai du SSI ce jour, inscrit au registre', 'Décision|Commande de la vérification annuelle avant le 3 février', 'Suivi|Point chaque lundi jusqu’à la levée'])],
  simulateur='#/verifications', libelle='Ouvrir le suivi des échéances', fichier=['modeles/suivi-verifications.xlsx', 'Suivi des vérifications (XLSX)']),
 TPx('m6tp2', 'TP 2 : détection en dérangement et point chaud', '1 h 10', 'Une fiche d’indisponibilité et une décision sur le permis de feu',
  'Bâtiment B (fictif), 10 h, restaurant et salle ouverts à midi. La zone de détection de la réserve du sous-sol est en dérangement. Un plombier demande à braser dans le local voisin à 11 h.',
  ['Déroule le scénario dans le simulateur.', 'Écris la protection perdue et les mesures.', 'Décide pour le point chaud et justifie.', 'Fixe les conditions de retour à la normale.'],
  ['La détection perdue et le point chaud ne se cumulent pas : le brasage est reporté tant que la détection n’est pas rétablie ou que des mesures validées ne la remplacent pas, et jamais s’il met le public en danger.', 'Mesures : ronde avec moyen d’alerte, stockage limité, information du poste, du chef de service et du mainteneur, inscription au registre.', 'Retour à la normale : réparation, essai réussi, mention signée, puis nouveau permis de feu si les travaux reprennent.'],
  ['La protection perdue est nommée', 'Le point chaud est suspendu ou strictement conditionné', 'Les personnes informées sont listées', 'La remise en service est vérifiée et tracée'],
  [tab('Fiche remplie', ['Rubrique', 'Contenu'], ['Zone|Réserve du sous-sol, défaut depuis 10 h', 'Mesures|Ronde dédiée, pas de point chaud, accès limité', 'Informés|Chef de service, exploitant, mainteneur', 'Point chaud|Reporté, nouveau permis après essai', 'Levée|Essai, heure et signature'])],
  simulateur='#/scenario/panne', libelle='Lancer le scénario de panne'),
 TPx('m6tp3', 'TP 3 : tenir la cellule de crise', '1 h 10', 'Une main courante et un message aux salariés',
  'Fumée dans le parc du campus (fictif) à 23 h. Deux salariés dans le bâtiment A, un prestataire de ménage quelque part, un journaliste qui appelle.',
  ['Joue le scénario de crise.', 'Exporte la main courante.', 'Liste les activités à reprendre en premier.', 'Rédige le message du matin.'],
  ['Priorités : personnes, alerte, secours, recensement, puis activation de la cellule.', 'La main courante sépare faits et hypothèses, avec heure et source.', 'Reprise : poste de sécurité sans interruption, puis les activités au plus court délai supportable, après avis sur la réoccupation.', 'Message : faits confirmés, accès fermés, consignes de travail, heure de la prochaine information, contact unique.'],
  ['Aucune personne n’est envoyée dans la fumée', 'Les personnes sont toutes recherchées et comptées', 'Les hypothèses ne sont pas écrites comme des faits', 'La communication passe par une seule voix'],
  [tab('Message rempli', ['Rubrique', 'Contenu'], ['Faits|Fumée dans le parc cette nuit, secours intervenus', 'Accès|Parc fermé jusqu’à nouvel ordre', 'Travail|Équipe du bâtiment B à distance aujourd’hui', 'Prochain point|11 h, par courriel et affichage', 'Contact|Responsable désigné'])],
  simulateur='#/scenario/crise', libelle='Lancer le scénario de crise'),
]
EXAMEN = []
def lot(c, l):
    for q, bonne, autres, ex in l:
        i = len([x for x in EXAMEN if x['cours'] == c]) % 4
        o = autres[:]; o.insert(i, bonne)
        EXAMEN.append({'q': q, 'options': o, 'bonne': i, 'explication': ex, 'cours': c})
lot('6-1', [
 ('Un contrat avec une société de sécurité transfère-t-il toutes les obligations ?', 'Non, l’employeur et l’exploitant gardent les leurs', ['Oui, dès sa signature', 'Oui, si la société est certifiée', 'Oui, pour les bâtiments ouverts au public'], 'Le contrat organise des prestations et se contrôle.'),
 ('Que suppose une délégation de pouvoirs ?', 'Compétence, autorité et moyens', ['Un titre sur l’organigramme', 'Une ancienneté de dix ans', 'Un diplôme SSIAP'], 'Un titre seul ne suffit pas.'),
 ('Que contient une alerte utile à la direction ?', 'Fait, risque, mesure immédiate, décision attendue et échéance', ['Le seul nom du fautif', 'Une copie intégrale du règlement', 'Un avis général sur la sécurité'], 'Elle permet de décider.'),
 ('Dans une matrice RACI, combien de personnes approuvent une action ?', 'Une seule', ['Toutes celles consultées', 'Au moins trois', 'Aucune'], 'La décision doit être identifiable.'),
 ('Quel emploi encadre une équipe de sécurité incendie ?', 'Chef d’équipe SSIAP 2', ['Agent SSIAP 1', 'Vérificateur technique', 'Mainteneur'], 'L’arrêté du 2 mai 2005 distingue trois emplois.'),
 ('Qui assure le management du service de sécurité incendie ?', 'Le chef de service SSIAP 3', ['L’agent SSIAP 1', 'La commission de sécurité', 'L’assureur'], 'C’est l’une de ses missions.'),
 ('Quel indicateur aide à piloter les levées ?', 'Nombre d’observations ouvertes depuis plus de 90 jours', ['Nombre de pages du registre', 'Couleur des classeurs', 'Nombre de réunions'], 'Il conduit à une décision.'),
 ('Face à un danger hors de ton pouvoir de décision, que fais-tu ?', 'Alerter par écrit le décideur et proposer une mesure immédiate', ['Attendre la prochaine commission', 'Ne rien noter', 'Signer à la place du vérificateur'], 'Signaler et suivre.'),
])
lot('6-2', [
 ('Quelle catégorie pour un effectif de 450 personnes ?', '3e', ['2e', '4e', '1re'], 'La 3e va de 301 à 700.'),
 ('À partir de quelle hauteur de plancher un immeuble de bureaux est-il IGH ?', 'Plus de 28 m', ['Plus de 18 m', 'Plus de 50 m', 'Plus de 200 m'], '50 m vise l’habitation.'),
 ('Que désigne le type W ?', 'Administrations, banques et bureaux ouverts au public', ['Hôtels', 'Magasins', 'Salles de spectacle'], 'La lettre décrit l’activité.'),
 ('Que fait la commission de sécurité ?', 'Elle donne un avis à l’autorité de police', ['Elle répare les installations', 'Elle signe le permis de feu', 'Elle emploie les agents SSIAP'], 'La décision revient à l’autorité.'),
 ('Qu’inscrit-on au registre de sécurité d’un ERP ?', 'Contrôles, observations, consignes, personnel et travaux', ['Les salaires', 'Les dossiers médicaux', 'Les seuls incendies réels'], 'Article R143-44.'),
 ('Fréquence minimale des essais et exercices dans un lieu de travail soumis à la consigne ?', 'Tous les six mois', ['Tous les deux ans', 'Tous les cinq ans', 'Une seule fois à l’ouverture'], 'Article R4227-39.'),
 ('Extincteurs à eau pulvérisée dans les lieux de travail : repère minimal ?', '6 L pour 200 m² et au moins un par niveau', ['2 L pour 500 m²', '50 L par bâtiment', 'Un seul à l’accueil'], 'Article R4227-29.'),
 ('Des bureaux sans public relèvent d’abord de quel texte ?', 'Du Code du travail', ['Du seul règlement ERP', 'Du règlement IGH même à 8 m', 'D’aucun texte'], 'Le public déclenche le régime ERP.'),
])
lot('6-3', [
 ('Que signifie SSI ?', 'Système de sécurité incendie', ['Service de secours intérieur', 'Signal sonore individuel', 'Sécurité des systèmes informatiques'], 'Sens retenu en incendie.'),
 ('Quelle catégorie de SSI est la plus complète ?', 'A', ['E', 'C', 'B'], 'La sévérité décroît de A à E.'),
 ('À quoi sert le désenfumage ?', 'Garder les cheminements praticables et aider les secours', ['Éteindre le feu', 'Détecter la chaleur', 'Couper le gaz'], 'Il extrait une partie des fumées.'),
 ('Quelle classe de feu concerne les gaz ?', 'C', ['A', 'D', 'F'], 'A solides, B liquides, C gaz.'),
 ('Quelles zones ATEX concernent les poussières ?', '20, 21 et 22', ['0, 1 et 2', 'A, B et C', '1, 2 et 3'], '0, 1, 2 : gaz et vapeurs.'),
 ('Où l’évaluation du risque explosion est-elle intégrée ?', 'Au document unique, avec le document de protection contre les explosions', ['Au contrat de ménage', 'Au bulletin de paie', 'Au seul registre du personnel'], 'Article R4227-52.'),
 ('Quel élément relie détection et commandes ?', 'Le scénario ou tableau de corrélation', ['Le plan de prévention', 'La fiche de paie', 'La matrice RACI'], 'Il dit quelle zone commande quoi.'),
 ('Un câble traverse une paroi coupe-feu sans rebouchage : effet ?', 'Le compartimentage est dégradé', ['Aucun si le câble est neuf', 'Le SSI passe en catégorie A', 'Le désenfumage devient inutile'], 'La fumée passe.'),
])
lot('6-4', [
 ('Quand le plan de prévention est-il écrit au titre des heures ?', 'À partir de 400 heures sur douze mois au plus', ['À partir de 40 heures', 'À partir de 1 600 heures', 'Jamais'], 'Ou pour des travaux dangereux listés.'),
 ('Des travaux dangereux pour le public dans un ERP ouvert ?', 'Interdits en présence du public', ['Libres avec un cône', 'Autorisés si courts', 'Décidés par le seul intervenant'], 'Article GN 13.'),
 ('Que comporte un permis de feu ?', 'Lieu, tâche, horaires, précautions, surveillance et signatures', ['Le prix des travaux seul', 'Le contrat de travail', 'La liste du public'], 'Il est daté et limité.'),
 ('Après un point chaud ?', 'Surveillance prolongée, usuellement deux heures au moins', ['Fermeture immédiate sans ronde', 'Détection isolée jusqu’au lendemain', 'Aucune action'], 'Un feu peut couver.'),
 ('Fréquence de l’essai de fonctionnement du SSI par l’exploitant en ERP ?', 'Au moins chaque semaine', ['Chaque année', 'Tous les trois ans', 'À la demande de l’assureur'], 'Article MS 68.'),
 ('Vérification des moyens de secours en exploitation ?', 'Au moins annuelle, avec en plus une triennale pour certains systèmes', ['Tous les dix ans', 'Uniquement après un feu', 'Jamais si un contrat existe'], 'Article MS 73.'),
 ('Première question devant une protection indisponible ?', 'Quelle protection est perdue et par quoi la remplacer', ['Qui paiera', 'Quel est le modèle du matériel', 'Comment éviter de le noter'], 'La compensation vient de l’analyse.'),
 ('Quelle différence entre mainteneur et vérificateur ?', 'Le premier entretient et répare, le second constate', ['Aucune', 'Le vérificateur répare', 'Le mainteneur délivre l’avis de la commission'], 'Deux missions distinctes.'),
])
lot('6-5', [
 ('Qu’est-ce qui distingue une crise d’une urgence courante ?', 'Les consignes ne suffisent plus : décisions à plusieurs avec incertitude', ['La présence d’un bruit', 'La durée de la ronde', 'Le nombre d’extincteurs'], 'D’où une cellule.'),
 ('Qu’écrit la main courante ?', 'Heure, fait, source, décision et responsable', ['Les opinions', 'Les rumeurs sans mention', 'Un résumé une semaine après'], 'Elle se tient en temps réel.'),
 ('Fumée dans un parc : un agent doit-il y entrer pour chercher l’origine ?', 'Non, il donne l’alarme, fait évacuer et renseigne les secours', ['Oui, seul', 'Oui, avec un mouchoir', 'Oui, avant d’appeler'], 'La personne passe avant le matériel.'),
 ('Qui répond à un journaliste ?', 'La personne désignée pour la communication', ['Le premier qui décroche', 'Le prestataire de ménage', 'Personne, jamais'], 'Un message validé.'),
 ('Que prépare la continuité d’activité ?', 'La reprise des activités essentielles', ['L’extinction du feu', 'Le classement ERP', 'La paie des vérificateurs'], 'Priorités, ressources, repli.'),
 ('La consigne de sécurité doit prévoir pour les personnes handicapées ?', 'Des mesures spécifiques, dont les espaces d’attente sécurisés', ['Rien', 'Leur absence du site', 'L’usage de tout ascenseur'], 'Article R4227-38.'),
 ('À quoi sert le retour d’expérience ?', 'Trouver les causes et dater des actions', ['Désigner un coupable', 'Effacer la main courante', 'Remplacer la consigne par un débriefing'], 'Il améliore le dispositif.'),
 ('ISO 22361:2022 traite de ?', 'La gestion de crise, sous forme de lignes directrices', ['La classification des ERP', 'Les extincteurs', 'Le permis de feu'], 'Elle ne remplace pas la réglementation.'),
])
qr = [
 [['Que ne supprime pas un contrat de prestation ?', 'Les obligations de l’employeur et de l’exploitant.'], ['Les cinq éléments d’une alerte ?', 'Fait, risque, mesure immédiate, décision, échéance.'], ['SSIAP 3 : quel rôle ?', 'Chef de service.']],
 [['Les seuils des catégories ?', '1 500, 700, 300, puis 5e selon le type.'], ['IGH de bureaux ?', 'Plus de 28 m.'], ['Qui décide après la commission ?', 'L’autorité de police.']],
 [['Cinq fonctions d’un SSI ?', 'Compartimentage, évacuation, désenfumage, extinction, arrêts techniques.'], ['Zones gaz ?', '0, 1, 2.'], ['But du désenfumage ?', 'Cheminements praticables, propagation limitée, aide aux secours.']],
 [['Plan écrit : quand ?', '400 h sur douze mois ou travaux dangereux listés.'], ['Après un point chaud ?', 'Surveillance, puis remise en service et clôture.'], ['Essai du SSI par l’exploitant ?', 'Au moins chaque semaine.']],
 [['Une ligne de main courante ?', 'Heure, fait, source, décision, responsable.'], ['Quand activer la cellule ?', 'Au seuil écrit.'], ['Continuité : quatre éléments ?', 'Activités, délai supportable, ressources, repli.']],
]
def F(cours, titre, points, questions): return {'cours': cours, 'titre': titre, 'points': points, 'questions': questions}
FICHES = [F(k['id'], k['titre'], k['retenir'], q) for k, q in zip(COURS, qr)]
GLOSSAIRE = [{'terme': t, 'definition': d} for t, d in [
 ('ERP', 'Établissement recevant du public.'), ('IGH', 'Immeuble de grande hauteur.'), ('SSI', 'Système de sécurité incendie : collecte, traite et met le bâtiment en sécurité.'),
 ('CMSI', 'Centralisateur de mise en sécurité incendie, qui commande les dispositifs.'), ('DAS', 'Dispositif actionné de sécurité : porte, clapet, volet, exutoire.'),
 ('Désenfumage', 'Extraction d’une partie des fumées en début d’incendie.'), ('Compartimentage', 'Découpage qui limite la propagation du feu et des fumées.'),
 ('Commission de sécurité', 'Instance qui visite et rend un avis à l’autorité de police.'), ('Registre de sécurité', 'Trace des consignes, contrôles, observations et travaux.'),
 ('Permis de feu', 'Autorisation écrite, datée et limitée, d’un travail par point chaud.'), ('Plan de prévention', 'Document de coordination des risques avec une entreprise extérieure.'),
 ('Mesure compensatoire', 'Mesure provisoire qui remplace une protection indisponible.'), ('ATEX', 'Atmosphère explosive.'), ('DRPCE', 'Document relatif à la protection contre les explosions.'),
 ('Mandataire de sécurité', 'Personne désignée en IGH comme interlocuteur et organisateur de la sécurité.'), ('Main courante', 'Journal horodaté des faits et décisions.'),
 ('PCA', 'Plan de continuité d’activité.'), ('Retour d’expérience', 'Analyse après un événement pour corriger durablement.'), ('RACI', 'Réalise, approuve, consulté, informé.')]]
EPREUVE = {'titre': 'Épreuve pratique de fin de module 6', 'duree': '1 h 15', 'seuil': 14,
 'contexte': 'Campus des Trois Quais (entièrement fictif). Tu es chargé de sécurité incendie, sous l’autorité du directeur du site. Visite de la commission du bâtiment B dans trois semaines.',
 'observations': ['Une issue de secours de la salle de conférence est encombrée de chaises.', 'Deux volets de désenfumage ne se sont pas ouverts au dernier essai, il y a un mois.', 'La zone de détection de la réserve est restée isolée depuis des travaux de la semaine passée.', 'Le dernier rapport annuel des moyens de secours a quatorze mois.', 'Une entreprise doit souder à l’oxyacétylène sur une canalisation du parc.', 'Le registre ne mentionne aucun exercice cette année.'],
 'consignes': ['Dis ce que tu fais immédiatement.', 'Classe les écarts et justifie.', 'Fais un plan d’action : responsable, échéance, preuve.', 'Encadre le travail de soudage.', 'Rédige la note au directeur avant la commission.'],
 'criteres': [],
 'competences': {'BC07': 'Analyser les risques et dysfonctionnements', 'BC09': 'Animer et communiquer sur la démarche'},
 'corrige': ['Immédiat : dégager l’issue ; remettre la détection en service après vérification, ou compenser et alerter si elle ne peut pas l’être ; informer le directeur.', 'Priorités suivantes : volets de désenfumage (réparation, mesures provisoires, inscription), vérification annuelle en retard, exercice, puis préparation du dossier de visite.', 'Chaque ligne du plan a un responsable, une date et une preuve : rapport, essai, photo, mention au registre.', 'Soudage : inspection commune, plan de prévention écrit (travaux listés), permis de feu daté, pas en présence du public s’il le met en danger, surveillant, extincteur, surveillance après travaux, détection remise en service.', 'Note : faits datés, écarts ouverts, mesures prises, décisions et budget demandés ; rien n’est présenté comme levé sans preuve.'],
 'modeles': [['modeles/epreuve-6.docx', 'Copie à remplir (DOCX)'], ['modeles/suivi-verifications.xlsx', 'Suivi des vérifications (XLSX)']],
 'simulateur': '#/scenario/commission'}
def cr(bloc, points, texte, eliminatoire=False): return {'bloc': bloc, 'points': points, 'texte': texte, 'eliminatoire': eliminatoire}
EPREUVE['criteres'] = [cr('BC07', 3, 'L’issue de secours est dégagée immédiatement', True), cr('BC07', 3, 'La détection isolée est remise en service ou compensée, avec alerte', True), cr('BC07', 3, 'Le désenfumage défaillant a une réparation datée et une mesure provisoire'), cr('BC07', 2, 'La vérification en retard et l’exercice sont traités'), cr('BC07', 3, 'Le soudage a plan de prévention, permis de feu et surveillance'), cr('BC09', 3, 'Le plan d’action donne responsable, échéance et preuve'), cr('BC09', 3, 'La note demande des décisions sans annoncer conforme ce qui ne l’est pas')]
assert sum(c['points'] for c in EPREUVE['criteres']) == 20
def E(heure, situation, *choix): return {'heure': heure, 'situation': situation, 'choix': [{'texte': t, 'points': p, 'retour': r} for t, p, r in choix]}
SCENARIOS = [
 {'id': 'panne', 'titre': 'Détection en dérangement avant le service', 'contexte': 'Bâtiment B, fictif. Tu coordonnes la sécurité incendie.', 'etapes': [
  E('10 h 00', 'La zone de détection de la réserve passe en dérangement.', ('Faire contrôler sur place, noter, alerter le chef de service et le mainteneur', 2, 'La cause et la protection perdue sont établies et tracées.'), ('Acquitter et attendre la maintenance planifiée', 0, 'La réserve reste sans détection, sans compensation.'), ('Isoler tout le niveau pour supprimer le signal', 0, 'Tu agrandis la perte de protection.')),
  E('10 h 20', 'Le mainteneur ne peut venir qu’à 15 h. Le public arrive à midi.', ('Désigner une ronde avec moyen d’alerte, limiter le stockage et l’accès, informer l’exploitant', 2, 'La compensation est concrète et le décideur est informé.'), ('Demander à l’accueil de « faire attention »', 0, 'Personne n’a de mission précise.'), ('Fermer le site sans analyse ni décideur', 1, 'La fermeture peut être nécessaire, mais elle se décide sur une analyse par la personne habilitée.')),
  E('11 h 00', 'Le plombier veut braser dans le local voisin.', ('Reporter le point chaud jusqu’au retour de la détection', 2, 'On ne cumule pas perte de détection et source d’allumage.'), ('Autoriser avec un permis de feu verbal', 0, 'Un permis est écrit, et la détection manque.'), ('Autoriser si le plombier a un extincteur', 0, 'Un extincteur ne remplace pas la prévention.')),
  E('15 h 30', 'La carte est remplacée.', ('Essayer la zone, inscrire au registre, lever les mesures et signer', 2, 'La remise en service est démontrée.'), ('Arrêter la ronde sur parole du mainteneur', 0, 'Aucune preuve que la zone fonctionne.'), ('Noter demain', 0, 'La trace perd sa valeur et peut être oubliée.')),
 ]},
 {'id': 'crise', 'titre': 'Fumée dans le parc à 23 h', 'contexte': 'Campus fictif, service de nuit.', 'etapes': [
  E('23 h 02', 'L’agent de ronde voit de la fumée au niveau -1.', ('Alarme selon la consigne, appel des sapeurs-pompiers, évacuation', 2, 'Les personnes et les secours d’abord.'), ('Descendre chercher l’origine avant d’appeler', 0, 'Exposition à la fumée et temps perdu.'), ('Appeler d’abord le directeur', 0, 'Le directeur ne remplace pas les secours.')),
  E('23 h 08', 'Deux salariés sont sortis. L’agent de ménage manque.', ('Signaler aux secours la personne manquante et sa dernière position connue', 2, 'L’information peut guider la recherche.'), ('Envoyer un salarié la chercher', 0, 'Une victime de plus.'), ('Attendre qu’elle appelle', 0, 'Le doute se traite tout de suite.')),
  E('23 h 25', 'Le parc sera inutilisable plusieurs jours.', ('Activer la cellule de crise et ouvrir la main courante', 2, 'Le seuil de durée est atteint.'), ('Attendre le matin', 0, 'Les décisions de reprise prennent du retard.'), ('Prévenir tous les salariés sur une messagerie personnelle', 0, 'Canal non maîtrisé, informations non validées.')),
  E('23 h 40', 'Un journaliste demande si un prestataire a mis le feu.', ('Transmettre au responsable communication sans commenter', 2, 'Une seule voix, des faits confirmés.'), ('Dire que c’est probablement le prestataire', 0, 'Hypothèse présentée comme un fait, tort possible à une personne.'), ('Raccrocher sans rien noter', 1, 'Pas de spéculation, mais l’appel doit être transmis et tracé.')),
  E('07 h 00', 'La direction veut rouvrir le bâtiment A.', ('Rouvrir après avis des personnes compétentes et informer les occupants', 2, 'La réoccupation se décide sur des éléments vérifiés.'), ('Rouvrir parce qu’il n’y a plus de fumée visible', 0, 'Air, installations et structure non vérifiés.'), ('Fermer un mois par précaution sans analyse', 1, 'Prudent, mais non fondé et coûteux pour la continuité.')),
 ]},
 {'id': 'commission', 'titre': 'Préparer la visite de la commission', 'contexte': 'Bâtiment B, fictif. Visite annoncée dans trois semaines.', 'etapes': [
  E('1', 'Trois semaines avant : tu ouvres le dossier.', ('Rassembler registre, rapports, prescriptions précédentes et preuves', 2, 'Tu vois les écarts à temps.'), ('Imprimer les contrats', 0, 'Un contrat ne prouve pas la réalisation.'), ('Attendre la convocation détaillée', 0, 'Le délai se perd.')),
  E('2', 'Deux semaines avant : une prescription ancienne n’a pas de preuve de levée.', ('La déclarer ouverte, chiffrer, désigner un responsable et une date', 2, 'La transparence permet de décider et de compenser.'), ('L’inscrire comme levée au registre', 0, 'Fausse mention : faute grave et danger réel.'), ('Retirer la page', 0, 'Destruction de trace.')),
  E('3', 'Trois jours avant : un essai de désenfumage échoue.', ('Réparer en urgence, compenser, inscrire et informer le directeur', 2, 'La défaillance est traitée et visible.'), ('Reporter l’essai après la visite', 0, 'La défaillance demeure.'), ('Bloquer le volet ouvert sans avis', 0, 'Modification non maîtrisée du scénario de sécurité.')),
  E('4', 'Deux jours après : la commission a formulé trois prescriptions.', ('Créer un plan d’action avec échéances, budget et preuves', 2, 'Chaque prescription devient un travail suivi.'), ('Classer le procès-verbal', 0, 'Rien ne sera levé.'), ('Transférer au prestataire sans suivi', 0, 'L’exploitant garde ses obligations.')),
 ]},
]
