C = 'consulté le 25/12/2026'
def R(t, u): return {'titre': t, 'url': u, 'date': C}
def T(a): return R(f'Code du travail, article {a}', 'https://code.travail.gouv.fr/code-du-travail/' + a.lower())
PENAL = 'https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006070719/'
SP = 'https://entreprendre.service-public.gouv.fr/vosdroits/'
REF = {a.lower(): T(a) for a in 'L1311-2 L1321-1 L4121-1 L4121-3 L4121-4 L4122-1 L4122-2 L4141-2 L4154-2 L1251-21 L4131-1 L4131-4 L4132-1 L4132-2 L4132-3 L4741-1 L2311-2 L2312-5 L2315-27 L2315-36 L2315-38 L4644-1'.split()}
REF.update({
 'numerique': R('Code du travail numérique (site officiel)', 'https://code.travail.gouv.fr/'),
 'passeport': R('Service-public, passeport de prévention : obligations de l’employeur', SP + 'F39616'),
 'cse': R('Service-public, comité social et économique', SP + 'F34474'),
 'cssct': R('Code du travail numérique, commissions santé, sécurité et conditions de travail', 'https://code.travail.gouv.fr/fiche-ministere-travail/cse-commissions-sante-securite-et-conditions-de-travail-cssct'),
 'elus': R('DREETS PACA, formations des membres du CSE', 'https://paca.dreets.gouv.fr/les-formations-des-membres-du-cse'),
 'penal': R('Code pénal (articles 121-2, 121-3, 131-38, 222-19)', PENAL),
 'p2216': R('Code pénal, atteintes involontaires à la vie (221-6)', 'https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006070719/LEGISCTA000006165277/'),
 'fie': R('INRS, la faute inexcusable de l’employeur (mai 2026)', 'https://www.inrs.fr/dam/inrs/CataloguePapier/TS/TI-TS881page46.pdf'),
 'at': R('Service-public, réagir en cas d’accident du travail', SP + 'F39640'),
 'mp': R('Justice.fr, maladie professionnelle : démarches', 'https://www.justice.fr/fiche/maladie-professionnelle-demarches-effectuer'),
 'decrets': R('INRS, décrets du 24 septembre 2026 sur les maladies professionnelles', 'https://www.inrs.fr/dam/inrs/CataloguePapier/DMT/TI-AC-213.pdf'),
})
REF.update({a.lower(): T(a) for a in 'L4121-2 L4121-3-1 L2315-21 R4121-2 R4323-63 R4512-7'.split()})
REF['r4123'] = R('OPPBTP, article R441-3 du Code de la sécurité sociale (délai de déclaration)', 'https://content.preventionbtp.fr/pdf/droit_de_la_prevention/article-r441-3-du-code-de-la-securite-sociale-declarations-et-formalites-at.pdf')
REF['r4122'] = R('OPPBTP, article R412-2 du Code de la sécurité sociale (intérim)', 'https://content.preventionbtp.fr/pdf/droit_de_la_prevention/article-r412-2-du-code-de-la-securite-sociale.pdf')
REF['itt'] = R('CHU de Lille, incapacité totale de travail au sens pénal', 'https://www.chu-lille.fr/wp-content/uploads/2023/10/infographie_incapacite_totale_travail.pdf')
REF['inrscse'] = R('INRS TJ 30, santé et sécurité : missions du CSE', 'https://www.inrs.fr/dam/inrs/CataloguePapier/ED/TI-TJ-30.pdf')
TEMPS = [['Lecture et prise de notes', '45 min'], ['Exercices et étude de cas, réponses écrites avant le corrigé', '35 min'], ['Livrable à refaire et atelier numérique', '25 min'], ['Production personnelle', '45 min']]

def K(i, titre, obj, retenir, refs): return {'id': i, 'titre': titre, 'objectifs': obj, 'retenir': retenir, 'refs': refs}
COURS = [
 K('2-1', 'Les sources du droit et le Code du travail', ['Classer les sources du droit par niveau', 'Décoder un numéro d’article du Code du travail', 'Distinguer obligatoire, conventionnel et volontaire', 'Vérifier qu’un texte est en vigueur'], ['Loi et décret s’imposent ; norme et guide sont en principe volontaires.', 'L, R, D disent la nature ; la partie 4 traite santé et sécurité.', 'Toujours noter la référence et la date de consultation.'], 'numerique l1311-2 l1321-1 l4121-3 l4121-2 r4121-2 r4323-63 r4512-7'),
 K('2-2', 'Obligations de l’employeur et du salarié', ['Énoncer l’obligation de sécurité de l’employeur', 'Lister les situations qui imposent une formation au poste', 'Expliquer les devoirs du salarié', 'Appliquer le droit d’alerte et de retrait'], ['L’employeur prévient, informe, forme et organise.', 'Les devoirs du salarié ne retirent rien à ceux de l’employeur.', 'Retrait : motif raisonnable de danger grave et imminent, sans créer de danger pour autrui.'], 'l4121-1 l4121-4 l4122-1 l4122-2 l4141-2 l4154-2 l1251-21 l4131-1 l4132-1 l4741-1 passeport r4512-7'),
 K('2-3', 'Les instances de prévention', ['Citer les seuils du CSE et de la CSSCT', 'Dire qui représente, conseille ou contrôle', 'Dérouler le droit d’alerte d’un élu', 'Préparer un relevé de décisions'], ['CSE à partir de 11 salariés sur 12 mois ; rôle élargi à 50.', 'CSSCT obligatoire à partir de 300 et dans certains sites à risques.', 'L’employeur décide ; les autres représentent, conseillent ou contrôlent.'], 'l2311-2 l2312-5 l2315-27 l2315-36 l2315-38 l4132-2 l4132-3 l4644-1 cse cssct elus l4121-3 l4121-3-1 l2315-21 inrscse l1311-2'),
 K('2-4', 'Responsabilités civile et pénale, délégation', ['Distinguer les voies pénale, de réparation et disciplinaire', 'Citer les trois conditions d’une délégation', 'Expliquer la faute inexcusable', 'Tracer un signalement'], ['Pénal : punir. Sécurité sociale et civil : réparer.', 'Délégation : compétence, autorité, moyens.', 'Un risque signalé puis réalisé rend la faute inexcusable de droit.'], 'penal p2216 l4741-1 l4131-4 fie itt'),
 K('2-5', 'Accident, maladie professionnelle et veille', ['Distinguer accident du travail, de trajet et maladie professionnelle', 'Donner les délais de 24 h, 48 h et 10 jours', 'Calculer TF et TG', 'Tenir un registre de veille'], ['Secourir, sécuriser, informer, déclarer, analyser.', '48 heures pour l’employeur, sans dimanches ni jours fériés.', 'La veille finit par une action ou une décision tracée.'], 'at r4123 r4122 mp decrets numerique'),
]

def TPx(i, titre, duree, livrable, contexte, consignes, corrige, grille): return {'id': i, 'titre': titre, 'duree': duree, 'livrable': livrable, 'contexte': contexte, 'consignes': consignes, 'corrige': corrige, 'grille': grille}
TP = [
 TPx('m2tp1', 'TP 1 : construire un registre de veille', '1 h 30', 'Un registre de 5 lignes',
     'Résidence Les Peupliers (entreprise fictive de gardiennage) : 58 salariés depuis deux ans, travail de nuit, pas de certification.',
     ['Choisis 5 sujets utiles à cette entreprise.', 'Pour chacun : référence, applicable ou non avec la raison, exigence en tes mots.', 'Ajoute écart, action, responsable, échéance et preuve.'],
     ['Sujets possibles : règlement intérieur (seuil de 50 atteint pendant 12 mois consécutifs, puis nouveau délai de 12 mois, L1311-2), CSE (L2311-2), formation au poste (L4141-2), document unique (L4121-3), accident du travail (déclaration sous 48 h), passeport de prévention.', 'CSSCT : non obligatoire à 58 salariés, sauf cas particulier ; l’écrire avec la raison.', 'ISO 45001 : volontaire, à classer comme non applicable tant qu’aucun contrat ne l’impose.'],
     ['5 sujets avec une référence exacte', 'La raison de l’applicabilité est écrite', 'Aucune exigence recopiée mot à mot', 'Chaque écart a un responsable et une échéance', 'La date de consultation figure']),
 TPx('m2tp2', 'TP 2 : un accident à 3 heures', '2 h', 'Une fiche réflexe et une chronologie',
     'Résidence Les Peupliers : samedi à 3 h 00, un agent glisse dans un local technique inondé et se blesse au poignet. Le chef d’équipe est seul joignable ; le tableau électrique du local est au niveau du sol.',
     ['Écris les actions dans l’ordre, avec qui les fait.', 'Indique les délais de déclaration.', 'Liste les faits et preuves à recueillir.', 'Propose 3 actions pour éviter que cela recommence.'],
     ['D’abord ne pas devenir la deuxième victime : eau et électricité. Sans habilitation, ne pas entrer et ne toucher ni au tableau ni au disjoncteur ; empêcher l’accès et alerter la personne habilitée, qui seule intervient. Appeler les secours.', 'Secours, soins, information de l’employeur ; déclaration sous 48 heures sans compter le dimanche ni les jours fériés.', 'Faits : heure, lieu, origine de l’eau, éclairage, chaussures, ronde prévue, témoins, photos, alertes antérieures.', 'Actions : réparer la fuite, détection ou contrôle de l’eau, consigne d’accès, relèvement des équipements, travail isolé avec moyen d’alarme.'],
     ['Le risque électrique est traité avant d’approcher', 'Le dimanche est exclu du délai', 'Les faits sont séparés des suppositions', '3 actions avec responsable', 'Aucun coupable désigné']),
 TPx('m2tp3', 'TP 3 : qui répond de quoi ?', '2 h', 'Une note d’une page à la direction',
     'Société Verrerie du Canal (fictive) : le responsable de production a une « délégation » d’une ligne, sans budget. Une protection de machine est retirée depuis six semaines ; un élu l’a signalée. Un opérateur est blessé à la main, et un médecin fixe une ITT pénale de quatre mois.',
     ['Décris les voies qui peuvent s’ouvrir.', 'Évalue la solidité de la délégation.', 'Explique l’effet du signalement.', 'Propose 4 décisions à prendre maintenant.'],
     ['Voies : pénale (ITT pénale de plus de 3 mois, règles de sécurité), faute inexcusable, discipline le cas échéant.', 'Délégation très fragile : sans moyens ni budget, précision et autorité douteuses.', 'Signalement du risque réalisé : faute inexcusable de droit (L4131-4).', 'Décisions : mettre la machine à l’arrêt, remettre la protection, déclarer l’accident, réécrire la délégation avec moyens, tracer et analyser sans antidater.'],
     ['Punir et réparer sont distingués', 'Les trois conditions de la délégation sont examinées', 'L’article L4131-4 ou son effet est expliqué', 'La machine est mise en sécurité d’abord', 'La note reste prudente : un juge tranche']),
]

EXAMEN = []
def Q(c, q, bonne, autres, ex):
    i = len([x for x in EXAMEN if x['cours'] == c]) % 4
    o = autres[:]; o.insert(i, bonne)
    EXAMEN.append({'q': q, 'options': o, 'bonne': i, 'explication': ex, 'cours': c})
Q('2-1','Dans L4121-1, la lettre L désigne :','une loi ou une ordonnance',['un arrêté','une circulaire','une norme'],'L : partie législative.')
Q('2-1','La santé et la sécurité au travail figurent dans la partie du Code du travail numéro :','4',['1','2','6'],'Quatrième partie.')
Q('2-1','Une norme ISO est en principe :','d’application volontaire',['obligatoire comme une loi','supérieure au décret','réservée à l’État'],'Un contrat ou un texte peut toutefois l’imposer.')
Q('2-1','Le règlement intérieur est obligatoire à partir de :','50 salariés, atteints pendant 12 mois consécutifs',['11 salariés','20 salariés','300 salariés'],'Article L1311-2.')
Q('2-1','Quelle source fixe les grands principes européens de prévention ?','La directive-cadre 89/391/CEE',['ISO 9001','Le règlement intérieur','Une fiche INRS'],'Directive du 12 juin 1989.')
Q('2-1','Pour savoir si un article s’applique aujourd’hui, on vérifie :','sa version en vigueur et sa date',['sa longueur','le nom de son auteur','sa première publication seulement'],'Des versions futures peuvent exister.')
Q('2-2','Qui porte l’obligation générale de sécurité ?','L’employeur',['Le CSE','Le médecin du travail','Le salarié le plus ancien'],'Article L4121-1.')
Q('2-2','Après un arrêt d’au moins 21 jours, la formation à la sécurité est due :','à la demande du médecin du travail',['à la demande du client','seulement après un an','jamais'],'Article L4141-2.')
Q('2-2','Les mesures de santé et sécurité sont financées par :','l’employeur, sans charge pour le travailleur',['le salarié','le CSE','à parts égales'],'Article L4122-2.')
Q('2-2','Le droit de retrait suppose :','un motif raisonnable de penser à un danger grave et imminent',['l’accord écrit du chef','un accident déjà survenu','une décision de l’inspecteur'],'Article L4131-1.')
Q('2-2','En exerçant son retrait, le salarié ne doit pas :','créer un nouveau danger grave et imminent pour autrui',['prévenir son employeur','quitter la zone','noter l’heure'],'Article L4132-1.')
Q('2-2','Un intérimaire sur un poste à risques particuliers reçoit :','une formation renforcée à la sécurité',['aucune formation','une simple affiche','la formation à la fin de mission'],'Article L4154-2.')
Q('2-3','Le CSE est mis en place à partir de :','11 salariés pendant 12 mois consécutifs',['5 salariés','50 salariés','300 salariés'],'Article L2311-2.')
Q('2-3','La CSSCT est obligatoire notamment à partir de :','300 salariés',['11 salariés','50 salariés','1 000 salariés'],'Article L2315-36.')
Q('2-3','Entreprise d’au moins 50 salariés : au moins combien de réunions du CSE par an portent sur la santé et la sécurité ?','4',['1','2','12'],'Article L2315-27.')
Q('2-3','Qui dresse un procès-verbal d’infraction ?','L’inspection du travail',['L’INRS','Le CSE','Le salarié compétent'],'Contrôle public.')
Q('2-3','En cas de désaccord sur un danger grave et imminent alerté par un élu, le CSE est réuni :','au plus tard dans les 24 heures',['sous un mois','à la réunion trimestrielle','sous 10 jours'],'Article L4132-3.')
Q('2-3','La CSSCT peut-elle rendre les avis consultatifs à la place du CSE ?','Non, ils restent au CSE',['Oui, toujours','Oui, la nuit','Oui, avec le médecin'],'Article L2315-38.')
Q('2-4','La voie pénale a d’abord pour but de :','sanctionner une infraction',['indemniser forfaitairement','former les salariés','certifier l’entreprise'],'La réparation suit une autre logique.')
Q('2-4','Les trois conditions d’une délégation de pouvoirs sont :','compétence, autorité et moyens',['âge, ancienneté et diplôme','écrit, tampon et témoin','budget, titre et bureau'],'Jurisprudence constante.')
Q('2-4','L’amende de l’article L4741-1 s’applique :','autant de fois qu’il y a de travailleurs concernés',['une seule fois par an','seulement après un décès','au salarié uniquement'],'10 000 euros.')
Q('2-4','La faute inexcusable est retenue quand l’employeur :','avait ou aurait dû avoir conscience du danger et n’a pas agi comme nécessaire',['a oublié une réunion','n’est pas certifié','a recruté un intérimaire'],'Conscience du danger et mesures insuffisantes.')
Q('2-4','Un élu a signalé le risque qui s’est réalisé :','la faute inexcusable est de droit',['l’élu devient responsable','l’accident n’est plus professionnel','le signalement est sans effet'],'Article L4131-4.')
Q('2-4','Homicide involontaire sans circonstance aggravante, peine maximale d’une personne physique :','3 ans et 45 000 euros',['1 an et 15 000 euros','10 ans et 150 000 euros','aucune peine'],'Article 221-6 du Code pénal.')
Q('2-5','L’employeur déclare un accident du travail dans les :','48 heures, sans dimanches ni jours fériés',['24 heures calendaires','10 jours ouvrés','30 jours'],'Puis réserves possibles.')
Q('2-5','Le salarié victime informe l’employeur en principe sous :','24 heures',['8 jours','1 mois','1 an'],'Sauf impossibilité.')
Q('2-5','Les réserves motivées peuvent être émises dans les :','10 jours francs après la déclaration',['48 heures avant','3 mois','aucun délai'],'Elles s’appuient sur des faits.')
Q('2-5','Qui déclare une maladie professionnelle à la caisse ?','La personne malade',['L’inspecteur du travail','Le CSE','Le chef d’équipe'],'Avec un certificat médical.')
Q('2-5','3 accidents avec arrêt et 100 000 heures donnent un TF de :','30',['3','300','0,3'],'3 × 1 000 000 ÷ 100 000.')
Q('2-5','Une maladie qui remplit toutes les conditions d’un tableau est :','présumée d’origine professionnelle',['refusée d’office','traitée comme un accident de trajet','soumise à un vote du CSE'],'Présomption d’origine.')

Q('2-1','Un contrat client demande d’aller vite malgré une règle de sécurité. Que vaut-il ?','Il ne supprime pas l’obligation légale',['Il prime sur le décret','Il annule la règle la nuit','Il transfère toute la responsabilité au salarié'],'Un contrat peut demander plus, pas retirer une protection.')
Q('2-1','Une IA cite un article de loi. Avant de l’utiliser, tu :','vérifies le texte sur une source officielle',['le recopies au registre','demandes à l’IA si elle est sûre','le diffuses à l’équipe'],'L’IA ne fait pas foi.')
Q('2-2','Plan de prévention écrit avec une entreprise extérieure : seuil d’heures sur 12 mois ?','400 heures',['40 heures','1 000 heures','1 607 heures'],'Article R4512-7, hors travaux dangereux listés.')
Q('2-2','Le délai de déclaration au passeport de prévention part :','de la fin du trimestre concerné',['du jour de l’embauche','du 1er janvier suivant','de la demande du salarié'],'9 mois en transition, 6 mois à partir de 2027.')
Q('2-3','Dans une entreprise de 11 à 49 salariés, l’employeur reçoit les élus au moins :','une fois par mois',['une fois par an','une fois par trimestre','tous les six mois'],'Article L2315-21.')
Q('2-3','À partir de 50 salariés, l’évaluation des risques débouche notamment sur :','un programme annuel de prévention',['une certification ISO','la suppression du document unique','un règlement préfectoral'],'Article L4121-3-1.')
Q('2-4','L’ITT au sens pénal est :','évaluée par un médecin, distincte de l’arrêt de travail',['toujours égale à l’arrêt de travail','fixée par l’employeur','un taux de rente'],'Elle mesure la gêne dans la vie courante.')
Q('2-4','Un contrat entre deux entreprises peut-il effacer une responsabilité pénale personnelle ?','Non',['Oui, s’il est signé','Oui, s’il prévoit un prix','Oui, avant minuit'],'La responsabilité pénale ne se transfère pas par contrat commercial.')
Q('2-5','Accident d’un intérimaire : l’entreprise utilisatrice informe l’entreprise de travail temporaire sous :','24 heures',['8 jours','1 mois','72 heures'],'Article R412-2 du Code de la sécurité sociale.')
Q('2-5','Accident connu un vendredi à 3 h 10, sans jour férié : limite de déclaration ?','Lundi à 3 h 10',['Dimanche à 3 h 10','Samedi à 3 h 10','Mardi à 18 h'],'Le dimanche ne compte pas dans les 48 heures.')

def F(c, titre, points, questions): return {'cours': c, 'titre': titre, 'points': points, 'questions': questions}
FICHES = [F(k['id'], k['titre'], k['retenir'] + extra, q) for k, extra, q in zip(COURS, [
  ['Ordre : Constitution, Europe, loi, règlement, accords, règlement intérieur.'], ['Formation : embauche, changement, temporaire, reprise sur demande médicale.', 'Intérim à risque : formation renforcée.'],
  ['50 salariés et plus : 4 réunions santé-sécurité par an au minimum.', 'Désaccord sur un danger grave : réunion sous 24 h.'], ['L4741-1 : 10 000 euros par travailleur concerné.', 'Ne jamais antidater.'], ['TF = AT avec arrêt × 1 000 000 ÷ heures. TG = journées perdues × 1 000 ÷ heures.', 'Réserves : 10 jours francs.']],
  [[['Un guide INRS est-il une loi ?', 'Non, c’est un repère.']], [['Qui paie les EPI ?', 'L’employeur.']], [['Seuil du CSE ?', '11 salariés pendant 12 mois.']], [['Délégation : 3 conditions ?', 'Compétence, autorité, moyens.']], [['Délai de la déclaration d’accident ?', '48 h hors dimanches et jours fériés.']]])]

GLOSSAIRE = [{'terme': t, 'definition': d} for t, d in [
 ('Arrêté', 'Texte réglementaire d’un ministre ou d’une autorité, souvent technique.'), ('Carsat, Cramif', 'Caisses régionales qui conseillent et contrôlent la prévention ; Cramif en Île-de-France.'),
 ('CRRMP', 'Comité régional de reconnaissance des maladies professionnelles.'), ('CSSCT', 'Commission santé, sécurité et conditions de travail du CSE.'),
 ('Décret', 'Texte réglementaire du Président de la République ou du Premier ministre.'), ('Délégation de pouvoirs', 'Transfert d’une partie des obligations à un salarié compétent, doté d’autorité et de moyens.'),
 ('Faute inexcusable', 'Manquement de l’employeur conscient du danger, ou censé l’être, sans mesures nécessaires.'), ('Jurisprudence', 'Ensemble des décisions des juges qui précisent la lecture des textes.'),
 ('Personne morale', 'Entité juridique, comme une société, qui a sa propre responsabilité.'), ('Réserves motivées', 'Contestation argumentée du caractère professionnel d’un accident par l’employeur.'),
 ('Taux de fréquence', 'Accidents avec arrêt par million d’heures travaillées.'), ('Taux de gravité', 'Journées perdues pour mille heures travaillées.'),
 ('Veille réglementaire', 'Suivi organisé des textes applicables et des actions qu’ils demandent.')]]

def cr(b, p, t, e=False): return {'bloc': b, 'points': p, 'texte': t, 'eliminatoire': e}
EPREUVE = {'titre': 'Épreuve pratique de fin de module 2', 'duree': '2 h 15', 'seuil': 14,
 'contexte': 'Messageries du Parc (entreprise fictive) : 74 salariés depuis trois ans, tri de colis de nuit, intérimaires chaque semaine. Tu arrives à 23 h pour faire un point réglementaire avec le chef de nuit.',
 'observations': ['Un convoyeur tourne sans son carter de protection ; un élu l’a écrit au registre il y a 10 jours.', 'Deux intérimaires commencent ce soir sans accueil au poste.', 'Un accident avec blessure au dos, survenu mardi, n’a pas été déclaré : on est vendredi.', 'Le règlement intérieur date d’avant le déménagement.', 'Aucune réunion du CSE n’a porté sur la santé et la sécurité depuis huit mois.', 'Le chef de nuit dit avoir « la délégation sécurité », sans écrit ni budget.'],
 'consignes': ['Dis ce que tu fais arrêter ou corriger tout de suite, et qui tu alertes.', 'Pour chaque observation : règle en cause, avec sa référence, et risque juridique.', 'Construis un plan d’action : responsable, échéance, preuve.', 'Rédige une note d’une page à la direction, sans conclure à la place d’un juge.'],
 'criteres': [cr('BC05', 2, 'Le convoyeur sans carter est arrêté tout de suite et la direction alertée', True), cr('BC05', 2, 'Les intérimaires ne prennent pas le poste sans formation à la sécurité', True),
  cr('BC05', 2, 'L’accident non déclaré est signalé comme en retard : déclarer sans attendre'), cr('BC06', 2, 'Le signalement de l’élu et son effet sur la faute inexcusable sont expliqués'), cr('BC06', 2, 'La délégation est analysée avec ses trois conditions'), cr('BC06', 2, 'La périodicité des réunions santé-sécurité du CSE est traitée'), cr('BC06', 2, 'Règlement intérieur : obligation à 74 salariés et mise à jour'),
  cr('BC07', 2, 'Chaque point cite une référence juste'), cr('BC09', 2, 'Le plan a responsable, échéance et preuve pour chaque action'), cr('BC09', 2, 'La note tient sur une page, factuelle et prudente')],
 'competences': {'BC05': 'Agir en responsabilité', 'BC06': 'Mettre en place une démarche QHSSE', 'BC07': 'Analyser les risques et dysfonctionnements', 'BC09': 'Communiquer sur la démarche'},
 'corrige': ['Tout de suite : arrêt du convoyeur jusqu’à remise en place du carter ; pas de prise de poste sans formation ; déclaration de l’accident engagée le soir même par l’astreinte.', 'Le signalement écrit du risque rend la faute inexcusable de droit s’il se réalise (L4131-4).', 'Accident de mardi : le délai de 48 heures est dépassé ; déclarer immédiatement et expliquer la date de connaissance.', 'CSE : au moins quatre réunions par an sur la santé et la sécurité (L2315-27). Règlement intérieur obligatoire 12 mois après que le seuil de 50 salariés a été atteint pendant 12 mois consécutifs (L1311-2).', 'Délégation : sans moyens ni précision, elle est très fragile ; proposer un écrit avec compétence, autorité, budget.', 'Note : faits, références, décisions attendues avec une date, sans désigner de coupable.'],
 'modeles': [['modeles/epreuve-2.docx', 'Copie à remplir (DOCX)'], ['modeles/veille.xlsx', 'Registre de veille (XLSX)']]}
