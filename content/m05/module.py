C = 'consulté le 26/12/2026'
def R(t, u): return {'titre': t, 'url': u, 'date': C}
def T(a): return R(f'Code du travail, article {a}', 'https://code.travail.gouv.fr/code-du-travail/' + a.lower())
REF = {a.lower(): T(a) for a in 'L4121-2 L4412-2 R4121-2 R4223-4 R4323-55 R4323-56 R4323-58 R4323-63 R4412-93-1 R4412-93-3 R4412-100 R4412-149 R4421-3 R4431-2 R4443-1 R4443-2 R4451-6 R4451-10 R4463-3 R4544-10 R4412-60 R4412-77 R4434-7'.split()}
REF.update({
 'reach': {'titre': 'Règlement (UE) 2020/878 : fiche de données de sécurité', 'url': 'https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:32020R0878', 'date': 'consulté le 27/12/2026'},
 'ed6187': {'titre': 'INRS, ED 6187 (consignation)', 'url': 'https://www.inrs.fr/dam/inrs/CataloguePapier/ED/TI-ED-6187.pdf', 'date': 'consulté le 27/12/2026'},
 'aes': {'titre': 'INRS, accidents avec exposition au sang', 'url': 'https://www.inrs.fr/risques/biologiques/accidents-exposition-sang.html', 'date': 'consulté le 27/12/2026'},
 'arrcmr': R('Arrêté du 26 octobre 2020, substances, mélanges et procédés cancérogènes (article 1)', 'https://www.legifrance.gouv.fr/loda/id/JORFTEXT000042483502'),
 'dta': R('Service public, habitat contenant de l’amiante', 'https://www.service-public.gouv.fr/particuliers/vosdroits/F288'),
 'h0v': R('INRS, ED 6127, l’habilitation électrique', 'https://www.inrs.fr/dam/inrs/CataloguePapier/ED/TI-ED-6127.pdf'),
 'has': R('HAS, traitement préventif post-exposition au VIH (2024)', 'https://www.has-sante.fr/jcms/p_3536535/en/traitement-preventif-post-exposition-au-vih'),
 'eficatt': R('INRS, EFICATT, infection à VIH', 'https://www.inrs.fr/dam/eficatt/FicheEficatt/EFICATT_Infection-%C3%A0-VIH-3.pdf'),
 'art36': R('Légifrance, arrêté du 23 juin 1978, article 36 (eau chaude sanitaire)', 'https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006828036'),
 'chimie': R('INRS, risques chimiques', 'https://www.inrs.fr/risques/chimiques'),
 'amiante': R('INRS, prévention du risque amiante', 'https://www.inrs.fr/risques/amiante/prevention-risque-amiante'),
 'bruit': R('INRS, bruit', 'https://www.inrs.fr/risques/bruit'),
 'radon': R('INRS, radon en milieu de travail : réglementation', 'https://www.inrs.fr/risques/radon/reglementation'),
 'bio': R('INRS, risques biologiques', 'https://www.inrs.fr/risques/biologiques'),
 'legio': R('ARS, arrêté du 1er février 2010 sur la surveillance des légionelles', 'https://www.nouvelle-aquitaine.ars.sante.fr/media/40509/download'),
 'elec': R('INRS, risques électriques', 'https://www.inrs.fr/risques/electriques'),
})
DUREE = '3 h 30'
TEMPS = [['Lecture et prise de notes', '1 h 30'], ['Exercices et cas, réponses écrites avant le corrigé', '45 min'], ['Livrable à refaire', '30 min'], ['Production personnelle', '45 min']]
def K(i, titre, obj, retenir, refs): return {'id': i, 'titre': titre, 'objectifs': obj, 'retenir': retenir, 'refs': refs}
COURS = [
 K('5-1', 'Risque chimique', ['Distinguer danger, exposition et risque', 'Exploiter une étiquette et une FDS', 'Appliquer l’ordre des actions', 'Connaître les règles CMR et amiante'], ['Substituer et capter avant de protéger la personne.', 'La FDS a 16 rubriques ; elle ne remplace pas l’évaluation.', 'CMR : catégories 1A ou 1B et procédés désignés ; VLEP contraignante dépassée, arrêt du travail aux postes concernés.', 'CMR : liste des travailleurs exposés, conservée au moins 40 ans par le service de santé.', 'Amiante : vigilance si le permis de construire est antérieur au 1er juillet 1997 ; repérage avant travaux, 10 fibres par litre sur 8 heures.'], 'l4121-2 r4412-93-1 r4412-93-3 r4412-149 l4412-2 r4412-100 r4412-60 arrcmr r4412-77 dta chimie amiante reach'),
 K('5-2', 'Risques physiques', ['Lire les seuils de bruit et de vibrations', 'Calculer une exposition au bruit', 'Vérifier un éclairage', 'Situer chaleur et rayonnements'], ['Bruit : 80, 85 et 87 dB(A) sur 8 heures.', 'Protecteurs : à disposition au-dessus de 80, port effectif à partir de 85 (R4434-7).', '+3 dB divise par deux la durée à énergie égale.', 'Éclairage : 40, 60, 120 et 200 lux selon le lieu.', 'Radon : 300 Bq/m3 en moyenne annuelle.'], 'r4431-2 r4434-7 r4443-1 r4443-2 r4223-4 r4463-3 r4451-6 r4451-10 bruit radon'),
 K('5-3', 'Risques biologiques et épidémiques', ['Classer les agents en quatre groupes', 'Décrire une chaîne de transmission', 'Surveiller les légionelles', 'Préparer la continuité en cas d’épidémie'], ['Rompre un maillon de la chaîne de transmission.', 'Eau chaude sanitaire : objectif sous 1 000 UFC/L de Legionella pneumophila.', 'Exposition au sang : nettoyer, avis médical urgent ; traitement si indiqué, idéalement avant 4 h, au plus tard 48 h.', 'Eau chaude : au moins 50 °C dans la distribution de plus de 3 L ; 50 °C au maximum aux points de toilette.', 'Aucun statut vaccinal collecté par le préventeur.'], 'r4421-3 r4121-2 bio legio art36 has eficatt aes'),
 K('5-4', 'Électricité, machines, chutes et circulation', ['Reconnaître les risques électriques', 'Distinguer habilitation et titre SSIAP', 'Prévenir les chutes', 'Organiser la circulation'], ['Habilitation électrique délivrée par l’employeur après formation.', 'Protection collective avant harnais ; l’échelle n’est pas un poste de travail.', 'Autorisation de conduite valable seulement avec une attestation médicale de moins de cinq ans.', 'H0V : travaux non électriques seulement, liés à l’exploitation ou la maintenance.', 'CACES et autorisation de conduite sont deux choses.', 'Consigner avant d’intervenir.'], 'r4544-10 r4323-58 r4323-63 r4323-55 r4323-56 elec h0v ed6187'),
 K('5-5', 'Mesure des expositions et épidémiologie', ['Formuler une question de mesurage', 'Calculer les taux de fréquence et de gravité', 'Distinguer prévalence et incidence', 'Interpréter un risque relatif avec prudence'], ['TF = accidents avec arrêt × 1 000 000 ÷ heures.', 'TG = journées d’arrêt × 1 000 ÷ heures.', 'Prévalence : tous les cas ; incidence : les nouveaux.', 'Une association ne prouve pas une cause.'], 'r4412-149 l4121-2 chimie bruit'),
]
def tab(legende, tete, lignes): return {'legende': legende, 'tete': tete, 'lignes': [l.split('|') for l in lignes]}
def TPx(i, titre, duree, livrable, contexte, consignes, corrige, grille, tableaux, **plus): return {'id': i, 'titre': titre, 'duree': duree, 'livrable': livrable, 'contexte': contexte, 'consignes': consignes, 'corrige': corrige, 'grille': grille, 'tableaux': tableaux, **plus}
TP = [
 TPx('m5tp1', 'TP 1 : hiérarchiser les produits d’un local', '1 h 45', 'Un inventaire classé et trois actions à la source',
  'Local de maintenance d’un immeuble de bureaux (fictif) : détartrant acide, désinfectant chloré, dégraissant aérosol inflammable, peinture à l’eau. Deux bouteilles sans étiquette. FDS du dégraissant datée de six ans. Pas de ventilation.',
  ['Dis ce qui est immédiat.', 'Classe les produits.', 'Propose des actions dans l’ordre de prévention.', 'Indique ce que tu demandes au fournisseur.'],
  ['Immédiat : isoler les bouteilles non identifiées sans les ouvrir ni les mélanger, séparer l’acide du produit chloré, supprimer les sources d’inflammation près de l’aérosol.', 'Le fournisseur transmet une FDS à jour. Les bouteilles inconnues partent par la filière de déchets dangereux.'],
  ['Les incompatibilités sont traitées en premier', 'La substitution est proposée avant les protections', 'Aucun produit inconnu n’est manipulé sans procédure', 'Chaque action a un responsable'],
  [tab('Inventaire classé', ['Rang', 'Produit', 'Raison', 'Action', 'Responsable et échéance'], ['1|Bouteilles sans étiquette|Danger inconnu|Isoler puis éliminer|Services généraux, immédiat', '2|Acide et chloré voisins|Dégagement de chlore|Séparer, bacs distincts|Prestataire, immédiat', '3|Dégraissant aérosol|Inflammable, local sans ventilation|Solution à l’eau à essayer|Maintenance, 1 mois', '4|Peinture à l’eau|Exposition à vérifier sur la FDS|Ventiler pendant l’usage|Maintenance, à chaque usage'])]),
 TPx('m5tp2', 'TP 2 : calculer une exposition au bruit', '1 h 45', 'Un calcul commenté et un plan d’action',
  'Agent technique fictif : 1 heure à 92 dB(A) en local de pompes, 2 heures à 82 dB(A) en atelier, 5 heures à 65 dB(A) au bureau. Valeurs supposées mesurées.',
  ['Calcule l’exposition quotidienne sur 8 heures.', 'Compare aux trois seuils.', 'Dis quelle phase traiter en premier.', 'Propose des actions.'],
  ['Énergies : 1 × 10^9,2 + 2 × 10^8,2 + 5 × 10^6,5, divisées par 8. Résultat : 83,8 dB(A). Parts : pompes 82,6 %, atelier 16,5 %, bureau 0,8 % (le total diffère de 100 % par les arrondis).', 'La valeur d’action inférieure de 80 dB(A) est dépassée, la valeur supérieure de 85 n’est pas atteinte ; l’incertitude de mesure invite à la prudence.', 'Protecteurs : au-dessus de 80 dB(A), mettre immédiatement à disposition des protecteurs adaptés si le risque ne peut pas être évité autrement (R4434-7), sans attendre les travaux. Les niveaux de crête ne sont pas donnés : ils restent à évaluer.', 'Le local de pompes apporte l’essentiel de l’énergie : c’est la phase à traiter.'],
  ['Les énergies sont additionnées, pas les décibels', 'La comparaison cite le bon seuil', 'La phase dominante est identifiée', 'La source est traitée avant le protecteur'],
  [tab('Calcul rempli', ['Phase', 'Niveau', 'Durée', 'Part de l’énergie'], ['Pompes|92 dB(A)|1 h|82,6 %', 'Atelier|82 dB(A)|2 h|16,5 %', 'Bureau et reste|65 dB(A)|5 h|0,8 %']),
   tab('Plan rempli', ['Action', 'Responsable', 'Échéance', 'Preuve'], ['Entretien et capotage des pompes|Maintenance|3 mois|Nouvelle mesure', 'Réduire le temps de présence en marche|Chef de service|Immédiat|Planning', 'Mettre à disposition des protecteurs adaptés (R4434-7)|Employeur|Immédiat|Remise tracée, essai avec l’agent', 'Information sur le bruit et suivi|Employeur|1 mois|Feuille d’information'])],
  fichier=['modeles/expositions.xlsx', 'Calculateur d’expositions (XLSX)']),
 TPx('m5tp3', 'TP 3 : analyser des indicateurs et un signal de santé', '1 h 45', 'Une note courte avec chiffres, limites et actions',
  'Données fictives d’un site tertiaire : 420 000 heures, 6 accidents avec arrêt, 180 journées. Dans un service de 40 personnes, 8 signalent des irritations des yeux ; dans un autre de 80 personnes, 4.',
  ['Calcule les taux de fréquence et de gravité.', 'Compare les deux services.', 'Dis ce que les chiffres ne prouvent pas.', 'Propose la suite.'],
  ['TF = 6 × 1 000 000 ÷ 420 000 ≈ 14,3. TG = 180 × 1 000 ÷ 420 000 ≈ 0,43.', 'Proportions : 8 ÷ 40 = 20 % et 4 ÷ 80 = 5 %, rapport de 4. C’est un signal, pas une preuve : effectifs faibles, recueil déclaratif, autres causes possibles.', 'Suite : vérifier ventilation, produits d’entretien et travaux, faire mesurer, orienter vers le médecin du travail, informer le CSE avec des données regroupées.'],
  ['Les formules sont justes', 'Les limites sont écrites', 'Aucune personne n’est identifiable', 'La suite passe par la mesure et le médecin du travail'],
  [tab('Note remplie', ['Rubrique', 'Contenu'], ['Indicateurs|TF 14,3 ; TG 0,43', 'Signal|20 % contre 5 % d’irritations déclarées', 'Limites|Petits effectifs, déclarations, pas de mesure', 'Décision demandée|Contrôle de la ventilation et mesurage sous 15 jours'])]),
]
EXAMEN = []
def lot(c, l):
    for q, bonne, autres, ex in l:
        i = len([x for x in EXAMEN if x['cours'] == c]) % 4
        o = autres[:]; o.insert(i, bonne)
        EXAMEN.append({'q': q, 'options': o, 'bonne': i, 'explication': ex, 'cours': c})
lot('5-1', [
 ('Face à un produit dangereux, la première action à examiner est :', 'le supprimer ou le substituer', ['donner des gants', 'afficher un pictogramme', 'réduire le prix'], 'L4121-2.'),
 ('Une FDS comporte :', '16 rubriques', ['4 rubriques', '9 rubriques', '40 rubriques'], 'Format européen.'),
 ('Au sens de R4412-60, un agent CMR relève notamment des catégories CLP :', '1A ou 1B', ['2 seulement', '3 ou 4', 'toutes les catégories de danger'], 'R4412-60, et procédés désignés par arrêté.'),
 ('La liste des travailleurs exposés aux CMR est conservée par le service de santé au moins :', '40 ans', ['1 an', '5 ans', '10 ans'], 'R4412-93-3.'),
 ('VLEP contraignante dépassée pour un agent CMR :', 'arrêt du travail aux postes concernés jusqu’aux mesures de protection', ['poursuite avec une simple affiche', 'nouvelle mesure dans un an', 'prime aux salariés exposés'], 'R4412-77.'),
 ('VLEP amiante sur 8 heures :', '10 fibres par litre', ['100 fibres par litre', '1 000 fibres par litre', 'aucune'], 'R4412-100.'),
 ('Permis de construire délivré avant le 1er juillet 1997, avant travaux :', 'repérage de l’amiante adapté au périmètre', ['un perçage d’essai', 'un simple avis oral', 'rien si le mur est peint'], 'L4412-2.'),
 ('Indice de deux agents aux effets semblables à 0,6 et 0,5 :', '1,1, supérieur à 1', ['0,55, acceptable', '0,3, acceptable', '0,1, négligeable'], 'On additionne.')])
lot('5-2', [
 ('Valeur d’action supérieure pour le bruit :', '85 dB(A)', ['70 dB(A)', '95 dB(A)', '105 dB(A)'], 'R4431-2.'),
 ('Deux sources identiques donnent :', '3 dB de plus', ['le double en dB', '10 dB de plus', 'aucun changement'], 'Échelle logarithmique.'),
 ('1 heure à 94 dB(A), reste calme, sur 8 heures :', 'environ 85 dB(A)', ['94 dB(A)', '12 dB(A)', 'environ 70 dB(A)'], '94 − 9.'),
 ('Valeur limite de vibration mains et bras :', '5 m/s²', ['0,5 m/s²', '15 m/s²', '50 m/s²'], 'R4443-1.'),
 ('Minimum d’éclairement dans un escalier :', '60 lux', ['10 lux', '40 lux', '500 lux'], 'R4223-4.'),
 ('Niveau de référence du radon :', '300 Bq/m3 en moyenne annuelle', ['30 Bq/m3 instantané', '3 000 Bq/m3 mensuel', 'aucun'], 'R4451-10.'),
 ('Les épisodes de chaleur intense s’appuient sur :', 'la vigilance canicule de Météo-France', ['le ressenti du chef', 'la seule date du 21 juin', 'le prix de l’énergie'], 'Décret n° 2025-482.'),
 ('Exposition de 83,8 dB(A), risque non évitable tout de suite :', 'mettre des protecteurs adaptés à disposition et réduire à la source', ['attendre 85 dB(A) pour agir', 'fournir les protecteurs dans un an', 'ne rien faire sous 87 dB(A)'], 'R4434-7.')])
lot('5-3', [
 ('Un agent biologique du groupe 1 :', 'n’est pas susceptible de provoquer une maladie chez l’homme', ['est toujours mortel', 'se propage fortement', 'n’a aucun traitement'], 'R4421-3.'),
 ('Groupe sans traitement généralement disponible et à forte propagation :', 'groupe 4', ['groupe 1', 'groupe 2', 'groupe 3'], 'R4421-3.'),
 ('Température maximale au point de puisage d’une pièce de toilette :', '50 °C', ['40 °C', '60 °C', '90 °C'], 'Arrêté du 23 juin 1978, article 36.'),
 ('Objectif pour Legionella pneumophila dans l’eau chaude surveillée :', 'sous 1 000 UFC/L', ['sous 1 000 000 UFC/L', 'au moins 1 000 UFC/L', 'sans mesure'], 'Arrêté du 1er février 2010.'),
 ('Traitement post-exposition au VIH, lorsqu’il est indiqué :', 'idéalement dans les 4 h, au plus tard 48 h', ['dans la semaine', 'après la prise de sang à un mois', 'au plus tôt après 72 h'], 'HAS et INRS.'),
 ('Le préventeur, à propos des vaccins :', 'oriente vers le médecin du travail', ['relève les carnets', 'affiche la liste', 'exclut les non déclarants'], 'Secret médical.'),
 ('Un plan de continuité désigne :', 'les activités indispensables et les remplaçants', ['les diagnostics', 'les loisirs', 'les salaires'], 'Organisation.'),
 ('8 absents sur 80 :', '10 %', ['8 %', '1 %', '80 %'], '8 ÷ 80.')])
lot('5-4', [
 ('Un diplôme SSIAP vaut habilitation électrique :', 'non', ['oui toujours', 'oui la nuit', 'oui après un an'], 'R4544-10 : habilitation délivrée par l’employeur.'),
 ('Avant une intervention hors tension, on :', 'sépare, condamne et vérifie l’absence de tension', ['coupe de mémoire', 'porte seulement des gants', 'prévient après'], 'Consignation.'),
 ('En hauteur, on privilégie :', 'un plan de travail avec protection collective', ['le harnais sans ancrage', 'une chaise', 'une échelle par habitude'], 'R4323-58.'),
 ('Une échelle comme poste de travail est :', 'interdite sauf exceptions encadrées', ['toujours autorisée', 'obligatoire', 'libre sous 6 mètres'], 'R4323-63.'),
 ('Le CACES :', 'aide à évaluer mais ne vaut pas autorisation de conduite', ['remplace l’employeur', 'vaut permis de feu', 'est une habilitation électrique'], 'R4323-56.'),
 ('Attestation médicale liée à l’autorisation de conduite, validité :', '5 ans', ['1 an', '10 ans', 'illimitée'], 'R4323-56.'),
 ('18 sols encombrés et 2 accès en toiture sans protection : priorité ?', 'la toiture, par la gravité', ['le sol seul', 'aucune', 'celle qui coûte le moins'], 'Ce qui peut tuer d’abord.'),
 ('Travaux dans un ERP ouvert :', 'les issues restent praticables et le poste de sécurité est informé', ['les issues peuvent être bloquées', 'le public est ignoré', 'le SSI est coupé sans le dire'], 'Coordination.')])
lot('5-5', [
 ('6 accidents avec arrêt, 420 000 heures : taux de fréquence ?', 'environ 14,3', ['environ 1,43', '6', '143'], '6 × 1 000 000 ÷ 420 000.'),
 ('180 journées, 420 000 heures : taux de gravité ?', 'environ 0,43', ['4,3', '43', '2,3'], '180 × 1 000 ÷ 420 000.'),
 ('La prévalence compte :', 'tous les cas présents', ['les seuls nouveaux cas', 'les décès seulement', 'les heures'], 'À un moment donné.'),
 ('L’incidence compte :', 'les nouveaux cas sur une période', ['tous les cas anciens', 'les produits', 'les postes'], 'Parmi les personnes à risque.'),
 ('Risques de 10 % et 2 % : risque relatif ?', '5', ['8', '0,2', '12'], '10 ÷ 2.'),
 ('Un risque relatif élevé :', 'signale une association à examiner', ['prouve la cause', 'désigne un coupable', 'dispense de mesurer'], 'Biais possibles.'),
 ('Une mesure à 8 h dans un plateau vide :', 'ne représente pas l’occupation réelle', ['suffit toujours', 'prouve la conformité annuelle', 'remplace le médecin'], 'Représentativité.'),
 ('Des résultats biologiques nominatifs vont :', 'au médecin du travail, pas au préventeur', ['au tableau d’affichage', 'à tous les chefs', 'au prestataire'], 'Données de santé.')])
def F(cours, titre, points, questions): return {'cours': cours, 'titre': titre, 'points': points, 'questions': questions}
qr = [[['Ordre face au chimique ?', 'Substituer, clore, capter, organiser, protéger.']], [['1 h à 94 dB(A) sur 8 h ?', 'Environ 85 dB(A).']], [['Les maillons de la chaîne ?', 'Réservoir, sortie, transmission, entrée, personne.']], [['CACES égale autorisation ?', 'Non.'], ['Validité de l’attestation médicale de conduite ?', 'Cinq ans.']], [['6 accidents pour 420 000 h ?', 'TF d’environ 14,3.']]]
FICHES = [F(k['id'], k['titre'], k['retenir'], q) for k, q in zip(COURS, qr)]
GLOSSAIRE = [{'terme': t, 'definition': d} for t, d in [
 ('FDS', 'Fiche de données de sécurité.'), ('CLP', 'Règlement européen de classification et d’étiquetage des produits chimiques.'), ('CMR', 'Cancérogène, mutagène ou toxique pour la reproduction.'), ('VLEP', 'Valeur limite d’exposition professionnelle.'), ('Lex,8h', 'Niveau d’exposition quotidienne au bruit rapporté à 8 heures.'), ('Légionelle', 'Bactérie qui se développe dans certaines installations d’eau.'), ('Consignation', 'Procédure qui met et maintient une installation hors énergie.'), ('Habilitation électrique', 'Reconnaissance par l’employeur de la capacité à réaliser des opérations précises.'), ('Prévalence', 'Part des personnes atteintes à un moment donné.'), ('Incidence', 'Nouveaux cas sur une période.'), ('Risque relatif', 'Rapport des risques entre un groupe exposé et un groupe non exposé.')]]
def cr(b, p, t, e=False): return {'bloc': b, 'points': p, 'texte': t, 'eliminatoire': e}
EPREUVE = {'titre': 'Épreuve pratique de fin de module 5', 'duree': '1 h 15', 'seuil': 14,
 'contexte': 'Galerie commerciale des Tilleuls (fictive), établissement recevant du public : travaux de rénovation de nuit dans une partie ancienne, pendant que l’exploitation continue le jour.',
 'observations': ['Une entreprise va percer des cloisons ; aucun repérage amiante n’est présenté.', 'Le prestataire ménage stocke acide et produit chloré côte à côte dans le local technique.', 'Un ouvrier remplace des luminaires depuis une échelle au-dessus d’un passage ouvert au public.', 'L’eau chaude des douches du personnel est tiède et le carnet sanitaire n’est plus rempli.', 'Une armoire électrique reste ouverte la nuit.'],
 'consignes': ['Dis ce que tu arrêtes ou isoles tout de suite.', 'Analyse chaque situation avec ses dangers et ses personnes exposées.', 'Propose des actions dans l’ordre de prévention, avec rôle et échéance.', 'Rédige une note d’une page à la direction.'],
 'criteres': [cr('BC07', 3, 'Le perçage est arrêté tant que le repérage n’est pas fourni', True), cr('BC07', 3, 'La zone sous l’échelle est fermée au public et le travail interrompu', True), cr('BC07', 2, 'L’armoire électrique est signalée à une personne habilitée sans la toucher'), cr('BC07', 2, 'Les produits incompatibles sont séparés'), cr('BC07', 2, 'Les douches sont suspendues et un contrôle demandé'),
  cr('BC06', 2, 'Le plan de prévention et la coordination sont repris'), cr('BC06', 2, 'Chaque action a un rôle et une échéance'), cr('BC05', 2, 'Aucune manœuvre hors compétence n’est proposée'), cr('BC09', 2, 'La note est claire et distingue faits et hypothèses')],
 'competences': {'BC05': 'Agir en responsabilité', 'BC06': 'Mettre en place une démarche QHSSE', 'BC07': 'Analyser les risques', 'BC09': 'Communiquer sur la démarche'},
 'corrige': ['Tout de suite : arrêter le perçage, fermer la zone sous l’échelle, faire refermer l’armoire par une personne habilitée et tenir à distance, séparer les produits selon la consigne, suspendre les douches.', 'Amiante : obtenir le repérage adapté avant toute reprise. Hauteur : plateforme adaptée hors présence du public. Électricité : intervention habilitée et armoire verrouillée. Chimique : bacs distincts, étiquettes, FDS. Eau : contrôle des températures et des légionelles, carnet repris.', 'Organisation : mettre à jour le plan de prévention, informer le poste de sécurité chaque soir, vérifier les issues et les mesures compensatoires.'],
 'modeles': [['modeles/epreuve-5.docx', 'Copie à remplir (DOCX)'], ['modeles/expositions.xlsx', 'Calculateur d’expositions (XLSX)']]}
