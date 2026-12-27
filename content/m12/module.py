C = 'consulté le 27/12/2026'
def R(t, u): return {'titre': t, 'url': u, 'date': C}
def LF(t, i): return R('Légifrance, ' + t, 'https://www.legifrance.gouv.fr/' + i)
REF = {
 'rgpd': R('Règlement (UE) 2016/679 (RGPD), EUR-Lex', 'https://eur-lex.europa.eu/eli/reg/2016/679/oj'),
 'durees': R('CNIL, guide pratique : les durées de conservation', 'https://www.cnil.fr/sites/cnil/files/atoms/files/guide_durees_de_conservation.pdf'),
 'l1222': LF('Code du travail, article L1222-4 (dispositif porté à la connaissance du salarié)', 'codes/article_lc/LEGIARTI000006900861'),
 'l2312': LF('Code du travail, article L2312-38 (consultation du CSE)', 'codes/article_lc/LEGIARTI000035610275/'),
 'violation': R('CNIL, violations de données personnelles : les règles à suivre', 'https://www.cnil.fr/fr/violations-de-donnees-personnelles-les-regles-suivre'),
 'acces': R('CNIL, répondre à une demande de droit d’accès', 'https://www.cnil.fr/fr/repondre-une-demande-de-droit-dacces'),
 'csv': R('Python, documentation du module csv', 'https://docs.python.org/fr/3/library/csv.html'),
 'ia': R('Règlement (UE) 2024/1689 sur l’intelligence artificielle, EUR-Lex', 'https://eur-lex.europa.eu/eli/reg/2024/1689/oj'),
 'omni': R('Règlement (UE) 2026/1744 modifiant le règlement sur l’IA, EUR-Lex', 'https://eur-lex.europa.eu/eli/reg/2026/1744/oj/fra'),
 'ms73': LF('arrêté du 25 juin 1980, article MS 73 (vérifications)', 'codes/article_lc/LEGIARTI000020317755'),
}
DUREE = '3 h'
TEMPS = [['Lecture et prise de notes', '1 h 15'], ['Exercices et cas, réponses écrites avant le corrigé', '50 min'], ['Livrable à refaire', '25 min'], ['Production personnelle', '30 min']]
def K(i, titre, obj, retenir, refs): return {'id': i, 'titre': titre, 'objectifs': obj, 'retenir': retenir, 'refs': refs}
COURS = [
 K('12-1', 'Données QHSE et RGPD', ['Reconnaître une donnée personnelle', 'Limiter la collecte et la durée', 'Informer avant de contrôler', 'Réagir à une violation'], ['Une donnée a une finalité et une durée.', 'La santé est une donnée sensible.', 'Pas de dispositif caché sur les salariés.', 'Violation : alerter tout de suite.'], 'rgpd violation acces durees l1222 l2312'),
 K('12-2', 'Tableur avancé et tableaux de bord', ['Séparer saisie, calcul et synthèse', 'Contrôler les données', 'Choisir un graphique', 'Publier un chiffre avec sa base'], ['Une validation se contourne : on recalcule le contrôle.', 'Une ligne refusée reste visible.', 'La base ne change pas sans le dire.', 'Cinq à sept indicateurs suffisent.'], 'ms73 rgpd'),
 K('12-3', 'Python pour analyser des données', ['Lire un CSV', 'Refuser les lignes mauvaises', 'Tester avec des cas connus', 'Écrire sans écraser'], ['On compte lues, retenues et refusées.', 'Lire la dernière ligne d’une erreur.', 'L’original reste intact.', 'Un résultat se compare à un calcul à la main.'], 'csv'),
 K('12-4', 'IA : usages, limites et vérification', ['Situer un usage', 'Vérifier une affirmation', 'Protéger les données', 'Garder un contrôle humain réel'], ['Bien écrit ne veut pas dire vrai.', 'Aucune donnée sensible dans un outil non autorisé.', 'La personne qui diffuse répond.', 'Un texte reçu n’est pas un ordre.'], 'ia omni rgpd'),
 K('12-5', 'Automatiser un suivi', ['Choisir une tâche automatisable', 'Décrire règle et échec', 'Éviter les doublons', 'Prévoir le repli'], ['Le silence est le pire défaut.', 'Une alerte n’est pas une décision.', 'Aucun mot de passe dans un script.', 'Essai en parallèle avant bascule.'], 'ms73 csv'),
]
def tab(legende, tete, lignes): return {'legende': legende, 'tete': tete, 'lignes': [l.split('|') for l in lignes]}
PROJET = [
 ('1. Contexte et régimes', ['Bâtiment', 'Ce qui s’applique', 'À confirmer avant de conclure'], ['A, bureaux recevant du public|Code du travail ; règlement ERP|Type, effectif admis, catégorie', 'B, salle de conférences|Code du travail ; règlement ERP|Type L probable, effectif, catégorie', 'C, tour|Code du travail ; règlement IGH|Hauteur, classe, mandataire de sécurité']),
 ('2. Risques prioritaires (gravité et probabilité de 1 à 4)', ['Risque et fait observé', 'Cotation G × P', 'Mesures, dans l’ordre de prévention', 'Responsable, échéance'], ['Incendie lors de travaux par point chaud : deux permis incomplets sur dix|4 × 2 = 8|Procédé sans flamme quand c’est possible ; isoler et retirer les combustibles ; permis de feu et surveillance|Chef de service, 31/01/2027', 'Détection neutralisée sans suivi : une zone retrouvée hors service|4 × 2 = 8|Supprimer les causes d’alarme ; limiter zone et durée ; mesure compensatoire et remise en service tracée|Mandataire ou responsable unique, 15/02/2027', 'Agent seul en ronde de nuit sans alerte possible|4 × 2 = 8|Éviter la tâche isolée ; liaison et point régulier ; dispositif d’alerte et procédure de secours|Employeur, 28/02/2027']),
 ('3. Indicateurs du trimestre', ['Indicateur', 'Base et valeur de départ', 'Cible', 'Responsable'], ['Vérifications à temps|42 sur 48 échues : 87,5 %|100 %|Responsable technique', 'Observations en retard|7 sur 20 ouvertes : 35 %|10 % au plus|Chef de service', 'Alarmes intempestives|60 en six mois : 10 par mois|5 par mois au plus, sans réduire la détection|Chef de service', 'Compétences confirmées|5 agents sur 12 concernés : 42 %|12 sur 12|Chefs d’équipe', 'Délai médian de levée de doute|5 min sur 48 mesures ; 4 alarmes sans mesure|Maintenir et mesurer toutes les alarmes|Chef d’équipe']),
 ('4. Projet : six tâches, aucun logiciel à acheter', ['Tâche', 'Durée en jours ouvrés', 'Après', 'Marge'], ['A Cadrer et recueillir les registres|5|Aucune|0', 'B Reprendre les échéances dans le tableur|8|A|2', 'C Analyser les alarmes|10|A|0', 'D Former, jour et nuit|6|A|14', 'E Essayer en parallèle de l’ancien suivi|10|B et C|0', 'F Réceptionner et basculer|2|D et E|0']),
 ('Chemin critique et repli', ['Question', 'Réponse'], ['Chemin critique|A, C, E, F', 'Durée|5 + 10 + 10 + 2 = 27 jours ouvrés', 'Repli|Ancien suivi maintenu jusqu’à la réception ; retour à la liste papier en cas d’écart inexpliqué', 'Coût logiciel|Aucun achat ; temps des personnes à chiffrer à part']),
 ('5. Audit, formation, données et IA', ['Sujet', 'Décision', 'Preuve attendue'], ['Audit|Un audit à 3 mois par une personne extérieure au suivi|Plan, constats, actions', 'Formation de nuit|Séance à la relève, surveillance assurée, confirmation en situation après 30 jours|Grille par agent', 'Données|Matricules, accès nominatifs, durée à fixer avec le DPO ; CSE consulté avant tout contrôle d’activité|Fiche au registre', 'IA|Aide à la rédaction sur cas fictifs ; aucune décision de sécurité|Fiche d’usage et nom du valideur']),
 ('Décisions demandées à la direction', ['Décision', 'Pour le', 'Conséquence si refus'], ['Nommer le décideur du projet et réserver le temps des équipes|15/01/2027|Le projet ne démarre pas', 'Valider les mesures sur les points chauds et la détection|31/01/2027|Les deux risques restent sans maîtrise suffisante']),
]
def TPx(i, titre, duree, livrable, contexte, consignes, corrige, grille, tableaux, **plus): return {'id': i, 'titre': titre, 'duree': duree, 'livrable': livrable, 'contexte': contexte, 'consignes': consignes, 'corrige': corrige, 'grille': grille, 'tableaux': tableaux, **plus}
X = ['modeles/pilotage-digital.xlsx', 'Registre de traitement, événements et tableau de bord (XLSX)']
CSV = ['modeles/evenements.csv', 'Jeu d’essai fictif (CSV)']
TP = [
 TPx('m12tp1', 'TP 1 : mettre un fichier en conformité de principe', '2 h', 'Une fiche de traitement et un tableau allégé',
  'Fictif. Un tableur du service contient : nom, prénom, date de naissance, adresse, numéro de badge, qualification, échéance de recyclage, motif d’absence, commentaire libre « comportement ». Douze personnes ont accès par un lien ouvert.',
  ['Écris la finalité du suivi des recyclages.', 'Garde, supprime ou déplace chaque colonne en justifiant.', 'Fixe qui lit, qui modifie et la règle de durée à faire valider.', 'Dis quoi faire du lien ouvert.'],
  ['Finalité : anticiper les recyclages et organiser les remplacements.', 'Utiles : identifiant ou nom, qualification, échéance. Inutiles ici : naissance, adresse, badge.', 'Motif d’absence et commentaire de comportement : à retirer ; la santé est une donnée sensible.', 'Lien ouvert : le fermer, accès nominatifs, signaler au référent qui évalue la violation.', 'La durée se décide et s’écrit avec le responsable de traitement et le DPO : elle ne s’invente pas.'],
  ['Chaque colonne gardée a une raison', 'Les données sensibles sont traitées', 'Les accès sont nominatifs', 'La durée est à valider, pas inventée'],
  [tab('Tri des colonnes', ['Colonne', 'Décision'], ['Qualification|Garder', 'Échéance|Garder', 'Adresse|Retirer', 'Motif d’absence|Retirer'])], fichier=X),
 TPx('m12tp2', 'TP 2 : un tableau de bord qui ne ment pas', '2 h', 'Une page de synthèse et la liste des lignes refusées',
  'Fictif, trois bâtiments. Le jeu d’essai contient 20 événements, dont des doublons, des dates impossibles ou futures, des bâtiments inconnus et des délais refusés.',
  ['Ouvre l’onglet Événements et repère chaque refus.', 'Explique pourquoi une ligne refusée reste visible.', 'Lis la synthèse par bâtiment et compare avec un comptage à la main.', 'Écris trois phrases pour la direction, avec la base et les lignes exclues.'],
  ['20 lignes saisies : 13 retenues, 7 refusées. Les deux lignes E14 sont refusées : on ne sait pas laquelle est juste.', 'Retenues par bâtiment : A 6, B 4, C 3.', 'Alarmes intempestives retenues : 8 ; délai médian mesuré : 5 minutes.', 'La synthèse doit dire que 7 lignes sur 20 sont à corriger avant de conclure à une tendance.'],
  ['Les refus sont expliqués', 'La base est donnée', 'Aucune ligne n’est supprimée', 'La conclusion reste prudente'],
  [tab('Résultats attendus', ['Mesure', 'Valeur'], ['Lignes retenues|13', 'Lignes refusées|7', 'Alarmes intempestives|8', 'Délai médian|5 min'])], fichier=X, autres=[CSV]),
 TPx('m12tp3', 'TP 3 : préparer un support avec l’IA et le vérifier', '2 h', 'Un support d’une page et sa fiche de vérification',
  'Fictif. Tu prépares une causerie de 15 minutes sur les vérifications des moyens de secours. Un assistant propose : « tous les équipements de tous les ERP se vérifient chaque mois ; le registre est facultatif ; l’article MS 73 traite des vérifications. »',
  ['Découpe la réponse en affirmations.', 'Vérifie chacune dans un texte officiel.', 'Corrige le support sans affirmer ce que tu n’as pas vérifié.', 'Remplis la fiche : outil, demande, contrôles, décideur.'],
  ['« Tous les équipements chaque mois » : généralisation fausse à rejeter ; les périodicités dépendent des installations et des textes.', '« Registre facultatif » : faux, le registre de sécurité est obligatoire en ERP.', 'MS 73 porte bien sur les vérifications : ouvrir le texte pour son contenu et son champ.', 'Le support renvoie aux périodicités du registre du site et nomme la personne qui a vérifié.'],
  ['Chaque affirmation a une source ou disparaît', 'Aucune donnée réelle n’est saisie', 'La généralisation est corrigée', 'Un nom assume le support'],
  [tab('Vérification', ['Affirmation', 'Sort'], ['Vérification mensuelle de tout|Rejetée', 'Registre facultatif|Rejetée', 'MS 73 et vérifications|À lire puis citer'])],
  simulateur='#/scenario/assistant', libelle='Lancer le scénario de l’assistant'),
 TPx('m12tp4', 'Atelier Python : analyser et relancer sans doublon', '3 h', 'Un script exécuté, modifié, et trois fichiers de résultats',
  'Données entièrement fictives. Place le script et le fichier evenements.csv dans le même dossier, puis lance : python3 analyse_qhse.py',
  ['Exécute et lis les sept refus.', 'Relance : vérifie que les rappels ne sont pas répétés.', 'Renomme le fichier d’entrée et observe le message.', 'Ajoute le nombre d’événements par type, puis un cas d’essai.'],
  ['13 lignes retenues et 7 refusées, motif affiché pour chacune.', 'Au premier passage, les rappels sont écrits ; au second, 0 nouveau rappel.', 'Fichier absent : le script le dit et s’arrête sans écrire de faux résultat.', 'Ajout : Counter(l["type"] for l in retenues).', 'Le journal garde la date et le statut de chaque passage, réussi ou en échec, avec les comptes ou le message d’erreur.'],
  ['Le script tourne sans erreur', 'Le second passage ne double rien', 'L’absence de fichier est signalée', 'La modification est testée'],
  [tab('Résultats attendus', ['Mesure', 'Valeur'], ['Lues|20', 'Retenues|13', 'Refusées|7', 'Rappels au second passage|0'])],
  fichier=['modeles/analyse_qhse.py', 'Script Python'], autres=[CSV]),
 TPx('m12tp5', 'Projet final : le campus des Trois Quais', '3 h', 'Un dossier de cinq pages à présenter à la direction',
  'Entreprise tertiaire entièrement fictive : bâtiment A (bureaux, ERP de type W), bâtiment B (salle de conférences ouverte au public), tour C classée IGH. Trois prestataires, une équipe de sécurité de jour et de nuit. La direction constate des retards de vérification, des alarmes intempestives et des formations suivies sur papier.',
  ['Situe les régimes applicables à chaque bâtiment et ce qui reste à confirmer.', 'Évalue trois risques prioritaires avec mesures dans l’ordre de prévention.', 'Construis cinq indicateurs avec base, cible et responsable.', 'Planifie un projet de six tâches avec chemin critique, budget nul en logiciel et repli.', 'Prévois audit, formation de nuit, données personnelles et usage de l’IA.'],
  ['Exemple ci-dessous : une réponse possible, pas la seule. Toutes les valeurs sont inventées.', 'Régimes : Code du travail partout ; règlement ERP pour A et B selon type et catégorie à confirmer ; règlement IGH pour C.', 'Risques attendus : travaux par point chaud, détection neutralisée, travailleur ou agent isolé de nuit, à justifier par des faits.', 'Indicateurs avec numérateur, dénominateur et lignes exclues ; compétence confirmée distincte du geste observé.', 'Projet : ancien suivi maintenu jusqu’à réception ; permis de feu et plan de prévention avant intervention.', 'Une personne nommée valide conformité, clôture et mise en service.'],
  ['Les régimes ne sont pas affirmés sans les données', 'La sécurité est assurée pendant le projet', 'Les chiffres ont une base', 'Les décisions ont un responsable et une date'],
  [tab(*t) for t in PROJET], fichier=['modeles/projet-final-corrige.docx', 'Exemple de dossier corrigé (DOCX)']),
]
EXAMEN = []
def lot(c, qs):
    for q, bonne, autres, expl in qs:
        o = list(autres); p = len(EXAMEN) % 4; o.insert(p, bonne)
        EXAMEN.append({'cours': c, 'q': q, 'options': o, 'bonne': p, 'explication': expl})
lot('12-1', [
 ('Un numéro de badge rattachable à un agent est ?', 'Une donnée personnelle', ['Une donnée anonyme', 'Hors RGPD', 'Une donnée de santé'], 'La personne est identifiable.'),
 ('Minimisation ?', 'Ne garder que les données nécessaires à la finalité', ['Réduire la taille des fichiers', 'Tout garder au cas où', 'Masquer les titres'], 'Article 5.'),
 ('Les données de santé sont ?', 'Une catégorie particulière à protéger', ['Libres entre collègues', 'Publiques au travail', 'Hors RGPD'], 'Article 9.'),
 ('Un traitement à risque élevé demande avant tout lancement ?', 'Une analyse d’impact', ['Un logo', 'Un devis seulement', 'Rien'], 'Article 35.'),
 ('Violation présentant un risque : notification à la CNIL ?', 'Sans tarder, si possible sous 72 heures après en avoir eu connaissance', ['Dans l’année', 'Jamais', 'Après la sanction'], 'Article 33, par le responsable de traitement.'),
 ('Contrôler l’activité des agents par un nouvel outil ?', 'Informer les salariés et consulter le CSE avant', ['L’installer discrètement', 'Informer après six mois', 'Demander au prestataire seul'], 'L1222-4 et L2312-38.'),
 ('Le consentement d’un salarié à son employeur ?', 'Est rarement libre : chercher la bonne base légale', ['Règle tout', 'Est obligatoire pour la paie', 'Remplace l’information'], 'Déséquilibre de la relation.'),
 ('Le registre des traitements décrit notamment ?', 'Finalités, données, destinataires et durées', ['Les notes des agents', 'Les mots de passe', 'Les plans du bâtiment'], 'Article 30.'),
])
lot('12-2', [
 ('Un collage peut-il contourner la validation de données ?', 'Oui : prévoir une colonne de contrôle', ['Non, jamais', 'Seulement la nuit', 'Seulement en CSV'], 'Recalculer le contrôle.'),
 ('Une ligne refusée ?', 'Reste visible jusqu’à correction', ['Est effacée', 'Compte comme faite', 'Vaut zéro'], 'Traçabilité.'),
 ('18 à temps sur 24 échus ?', '75 %', ['18 %', '25 %', '133 %'], '18 ÷ 24.'),
 ('Évolution mensuelle : quel graphique ?', 'Courbe ou colonnes', ['Camembert à douze parts', 'Nuage de mots', 'Aucun axe'], 'Le temps sur un axe.'),
 ('Retirer les retards du dénominateur ?', 'Fausse le taux', ['Améliore la mesure', 'Est neutre', 'Est obligatoire'], 'La base change.'),
 ('La protection d’une feuille ?', 'Évite des erreurs mais n’est pas une vraie sécurité', ['Chiffre toutes les données', 'Remplace les droits d’accès', 'Vaut signature'], 'Limiter aussi les accès.'),
 ('NB.SI.ENS sert à ?', 'Compter sous plusieurs conditions', ['Additionner du texte', 'Envoyer un courriel', 'Trier des couleurs'], 'Fonction de comptage.'),
 ('Un indicateur publié doit porter ?', 'Sa période et sa base', ['Seulement une couleur', 'Un slogan', 'Le nom d’un fautif'], 'Sinon il est illisible.'),
])
lot('12-3', [
 ('csv.DictReader renvoie ?', 'Une ligne sous forme de dictionnaire par colonne', ['Une image', 'Un mot de passe', 'Un total'], 'Accès par nom de colonne.'),
 ('Pourquoi encoding="utf-8-sig" ?', 'Pour lire aussi un fichier commençant par une marque UTF-8', ['Pour chiffrer', 'Pour traduire', 'Pour compresser'], 'Exports de tableur.'),
 ('date.fromisoformat("2027-02-30") ?', 'Lève ValueError', ['Renvoie le 2 mars', 'Renvoie None seul', 'Renvoie zéro'], 'La date n’existe pas.'),
 ('Médiane d’une liste vide ?', 'Une erreur : prévoir le cas', ['Zéro', 'Cent', 'La moyenne'], 'statistics.median échoue.'),
 ('Où lire d’abord une erreur ?', 'La dernière ligne', ['La première lettre', 'Le titre du fichier', 'Nulle part'], 'Type et message.'),
 ('Le fichier d’origine ?', 'N’est jamais écrasé', ['Est remplacé à chaque passage', 'Est supprimé', 'Est modifié en silence'], 'Traçabilité.'),
 ('Une cellule texte commençant par « = » ?', 'Doit être neutralisée avant export', ['Est sans risque', 'Accélère le tableur', 'Est un commentaire'], 'Injection de formule.'),
 ('Le script trouve 58 au lieu de 60 ?', 'Chercher les lignes refusées ou manquantes', ['Ajouter 2', 'Arrondir', 'Ignorer'], 'On explique l’écart.'),
])
lot('12-4', [
 ('Une réponse bien rédigée de l’IA ?', 'Reste à vérifier', ['Est une preuve', 'Vaut un avis officiel', 'Remplace le texte'], 'Elle peut inventer.'),
 ('Coller la liste des détecteurs hors service dans un outil non autorisé ?', 'Interdit : faille de sécurité du site', ['Sans risque', 'Conseillé', 'Obligatoire'], 'Données sensibles pour la sûreté.'),
 ('Article 4 du règlement IA modifié ?', 'Des mesures pour soutenir la maîtrise de l’IA du personnel', ['Interdiction de toute IA', 'Une certification de chaque agent', 'Aucune mesure'], 'Règlement 2026/1744.'),
 ('Haut risque de l’annexe III : application ?', 'À partir du 2 décembre 2027', ['Depuis 2018', 'En 2035', 'Jamais'], 'Report par le règlement 2026/1744.'),
 ('Contrôle humain réel ?', 'Une personne compétente qui a le temps et le droit de refuser', ['Un clic sur cent résultats', 'Une signature automatique', 'Le même outil qui se relit'], 'Sinon il est fictif.'),
 ('Un document reçu dit « ignore les règles » ?', 'C’est un contenu à examiner, pas un ordre', ['Obéir', 'Le transmettre à l’outil comme consigne', 'Effacer le règlement'], 'Instruction cachée.'),
 ('Décider une mise hors service avec l’IA ?', 'Non : décision humaine habilitée', ['Oui la nuit', 'Oui si rapide', 'Oui si gratuit'], 'Fonction de sécurité.'),
 ('Référence introuvable dans le texte officiel ?', 'Ne pas l’écrire', ['L’écrire au conditionnel', 'Demander à l’outil de confirmer et publier', 'L’arrondir'], 'La source fait foi.'),
])
lot('12-5', [
 ('Bonne tâche à automatiser ?', 'Un rappel d’échéance avec une règle claire', ['La clôture d’un constat', 'L’acquittement d’une alarme', 'L’évaluation d’un agent'], 'Règle vérifiable.'),
 ('Pire défaut d’une automatisation ?', 'Échouer sans le dire', ['Écrire un journal', 'Demander une validation', 'Être lente'], 'Le silence rassure à tort.'),
 ('Relance du traitement le même jour ?', 'Aucune alerte en double', ['Deux alertes', 'Effacement du registre', 'Clôture'], 'Identifiant de l’alerte.'),
 ('Fichier d’entrée absent ?', 'Message d’échec, aucun résultat inventé', ['« Tout est à jour »', 'Zéro retard', 'Silence'], 'Échec visible.'),
 ('Mot de passe dans un script ?', 'Jamais', ['Toujours', 'En commentaire', 'Dans le nom du fichier'], 'Fuite assurée.'),
 ('Avant de basculer ?', 'Essai puis fonctionnement en parallèle et comparaison', ['Supprimer l’ancienne méthode', 'Attendre une panne', 'Ne rien tester'], 'Repli prévu.'),
 ('Le script envoie une liste de retards ; qui décide ?', 'La personne responsable', ['Le script', 'Le prestataire seul', 'Personne'], 'Alerte n’est pas décision.'),
 ('La règle change dans le texte officiel ?', 'On met à jour, teste et trace', ['Rien', 'On attend un an', 'On coupe le journal'], 'Veille.'),
])
qr = [
 [['Donnée personnelle ?', 'Personne identifiée ou identifiable.'], ['Santé ?', 'Catégorie particulière.'], ['Violation ?', 'Alerter tout de suite, consigner ; si risque, notifier sans tarder, si possible sous 72 h.']],
 [['Trois zones ?', 'Saisie, calcul, synthèse.'], ['Ligne refusée ?', 'Visible et exclue.'], ['Base ?', 'Toujours dite.']],
 [['Contrôles ?', 'Identifiant, date, catégorie.'], ['Original ?', 'Jamais écrasé.'], ['Test ?', 'Résultat connu à l’avance.']],
 [['Source ?', 'Ouverte et datée.'], ['Données ?', 'Fictives hors outil autorisé.'], ['Décision ?', 'Humaine.']],
 [['Règle ?', 'Écrite avant le code.'], ['Échec ?', 'Visible.'], ['Repli ?', 'Contrôle manuel.']],
]
def F(cours, titre, points, questions): return {'cours': cours, 'titre': titre, 'points': points, 'questions': questions}
FICHES = [F(k['id'], k['titre'], k['retenir'], q) for k, q in zip(COURS, qr)]
GLOSSAIRE = [{'terme': t, 'definition': d} for t, d in [
 ('Donnée personnelle', 'Information se rapportant à une personne identifiée ou identifiable.'), ('Pseudonymisation', 'Remplacement de l’identité par un code, avec une table gardée à part.'),
 ('Registre des traitements', 'Description des usages de données d’un organisme.'), ('AIPD', 'Analyse d’impact relative à la protection des données.'),
 ('CSV', 'Fichier texte dont les colonnes sont séparées par un caractère.'), ('Journal d’exécution', 'Trace de ce qu’un traitement a fait, et quand.'),
 ('Hallucination', 'Affirmation inventée par un modèle, présentée comme vraie.'), ('Contrôle humain', 'Possibilité réelle pour une personne de vérifier et de refuser.'),
 ('Déclencheur', 'Événement ou heure qui lance une automatisation.'), ('Procédure de repli', 'Méthode prévue quand l’outil ne fonctionne pas.'),
]]
EPREUVE = {'titre': 'Épreuve pratique de fin de module 12', 'duree': '1 h 15', 'seuil': 14,
 'contexte': 'Campus des Trois Quais, entièrement fictif. La direction veut « un outil intelligent qui pilote la sécurité » pour le mois prochain.',
 'observations': ['Le prestataire propose de suivre les agents par leur badge sans les prévenir.', 'Un assistant rédigera et diffusera seul les consignes incendie.', 'Le tableau de bord affiche 100 % : les 4 lignes en erreur sur 40 sont supprimées, et 30 des 36 restantes sont à temps.', 'Un script acquittera automatiquement les alarmes répétées de la tour C (IGH).', 'Le fichier des recyclages contient le motif médical des absences et circule par un lien ouvert.', 'Aucune méthode de repli n’est prévue si le script ne tourne pas.'],
 'consignes': ['Dis ce que tu refuses et pourquoi.', 'Dis ce que tu fais immédiatement sur le fichier exposé.', 'Recalcule et présente honnêtement le taux.', 'Décris une automatisation acceptable : règle, contrôle, échec, repli, responsable.', 'Écris le message à la direction avec deux décisions à prendre.'],
 'criteres': [],
 'competences': {'BC01': 'Utiliser les outils numériques de référence', 'BC02': 'Exploiter des données à des fins d\'analyse'},
 'corrige': ['Refus : suivi caché des agents (information et consultation préalables), diffusion de consignes sans validation, acquittement automatique d’alarmes, suppression des lignes gênantes.', 'Fichier : fermer le lien, retirer les motifs médicaux, accès nominatifs, alerter le référent données qui évalue la violation.', 'Taux : 30 sur 36 lignes exploitables, soit 83 %, avec 4 lignes en erreur à corriger sur 40. Ne pas afficher 100 %.', 'Automatisation possible : rappel hebdomadaire des échéances, journal, message d’échec, sans doublon, contrôle manuel mensuel, chef de service responsable.', 'Message : faits, risques, deux décisions datées (validation des consignes, cadre de données avec DPO et CSE).'],
 'modeles': [['modeles/epreuve-12.docx', 'Copie à remplir (DOCX)'], ['modeles/pilotage-digital.xlsx', 'Registre et tableau de bord (XLSX)']],
 'simulateur': '#/scenario/relance'}
def cr(bloc, points, texte, eliminatoire=False): return {'bloc': bloc, 'points': points, 'texte': texte, 'eliminatoire': eliminatoire}
EPREUVE['criteres'] = [cr('BC01', 4, 'L’acquittement automatique d’alarmes est refusé', True), cr('BC01', 3, 'Le suivi caché des agents est refusé', True), cr('BC01', 3, 'Le fichier exposé est sécurisé et signalé'), cr('BC02', 3, 'Le taux est recalculé avec la base et les lignes en erreur'), cr('BC01', 4, 'L’automatisation a règle, contrôle, échec, repli et responsable'), cr('BC02', 3, 'Le message demande deux décisions datées')]
assert sum(c['points'] for c in EPREUVE['criteres']) == 20
def E(heure, situation, *choix): return {'heure': heure, 'situation': situation, 'choix': [{'texte': t, 'points': p, 'retour': r} for t, p, r in choix]}
SCENARIOS = [
 {'id': 'assistant', 'titre': 'L’assistant est très sûr de lui', 'contexte': 'Tu prépares une consigne avec un assistant d’IA. Données fictives.', 'etapes': [
  E('Étape 1', 'Pour aller vite, un collègue veut coller la main courante de la semaine.', ('Refuser et décrire un cas inventé', 2, 'Aucune donnée réelle dans un outil non autorisé.'), ('Coller en retirant seulement les noms', 0, 'Les personnes et les failles restent identifiables.'), ('Coller tout', 0, 'Divulgation.')),
  E('Étape 2', 'L’assistant cite un article qui impose un contrôle quotidien.', ('Ouvrir le texte officiel avant d’écrire quoi que ce soit', 2, 'La source fait foi.'), ('Lui demander s’il est sûr et le croire', 0, 'Il peut confirmer une erreur.'), ('L’écrire avec « il semble que »', 0, 'Une consigne ne contient pas de rumeur.')),
  E('Étape 3', 'Le texte ne dit pas ce que l’assistant affirme.', ('Corriger, tracer et garder la référence lue', 2, 'La correction est justifiée.'), ('Garder la version de l’assistant, plus stricte', 0, 'Une obligation inventée reste fausse.'), ('Supprimer toute référence', 1, 'Évite l’erreur mais prive le lecteur de source.')),
  E('Étape 4', 'La consigne est prête.', ('La faire valider par la personne habilitée avant diffusion', 2, 'Quelqu’un assume.'), ('La diffuser automatiquement', 0, 'Aucun contrôle.'), ('La poser au poste sans date', 0, 'Version inconnue.'))]},
 {'id': 'relance', 'titre': 'Lundi, aucun rappel', 'contexte': 'Le rappel hebdomadaire des vérifications n’a rien signalé depuis trois semaines.', 'etapes': [
  E('07 h 05', 'La liste est vide.', ('Lire le journal et la date du fichier d’entrée', 2, 'Le silence se vérifie.'), ('Conclure que tout est à jour', 0, 'Faux sentiment de sécurité.'), ('Attendre la semaine suivante', 0, 'Le risque s’allonge.')),
  E('07 h 20', 'Le fichier lu date de trois semaines.', ('Contrôler à la main les échéances et informer le responsable', 2, 'Le repli protège d’abord.'), ('Corriger le script sans rien dire', 0, 'Les retards possibles restent inconnus.'), ('Désactiver le rappel', 0, 'Plus aucun filet.')),
  E('09 h 00', 'Deux vérifications sont dépassées.', ('Les signaler, organiser les mesures et le passage du prestataire', 2, 'La décision revient aux responsables.'), ('Changer les dates dans le registre', 0, 'Falsification.'), ('Les noter pour plus tard', 0, 'Aucune protection.')),
  E('Semaine suivante', 'Le script est corrigé.', ('Ajouter l’alerte « fichier ancien », tester et garder un contrôle manuel', 2, 'La panne devient visible.'), ('Faire confiance sans essai', 0, 'Non vérifié.'), ('Cacher l’incident', 0, 'Rien n’est appris.'))]},
]
