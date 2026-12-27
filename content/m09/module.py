C = 'consulté le 27/12/2026'
def R(t, u): return {'titre': t, 'url': u, 'date': C}
ENV = 'https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006074220/'
REF = {
 'iso': R('ISO, ISO 14001:2026 est publiée', 'https://www.iso.org/news/2026/04/iso-14001-2026-published'),
 'isochg': R('ISO, ce qui change avec ISO 14001:2026', 'https://www.iso.org/climate-change/iso-14001-what-has-changed'),
 'aci': R('Global ACI, exigences de transition ISO 14001:2026', 'https://global-aci.org/en/news/global-aci-publishes-transition-requirements-for-iso-140012026/'),
 'afnor': R('AFNOR Certification, transition ISO 14001 vers 2026', 'https://certification.afnor.org/environnement/faq-transition-iso-14001-vers-la-version-2026'),
 'env': R('Code de l’environnement (Légifrance) : L511-1, L541-1, L541-2', ENV),
 'fgas': R('Règlement (UE) 2024/573 sur les gaz à effet de serre fluorés', 'https://eur-lex.europa.eu/eli/reg/2024/573/oj'),
 'r541-45': R('Code de l’environnement, article R541-45 (bordereaux, Trackdéchets, version en vigueur depuis le 05/06/2026)', 'https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054196196'),
 'l541-2': R('Code de l’environnement, article L541-2 (responsabilité du producteur)', 'https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000023268608'),
 'l511-1': R('Code de l’environnement, article L511-1 (installations classées)', 'https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000043978078'),
 'bacs': R('Code de la construction, article R175-2 (décret BACS)', 'https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000053216492'),
 'l229-68': R('Code de l’environnement, article L229-68 (neutralité carbone)', 'https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000043960256'),
 'alleg': R('Ministère de la Transition écologique, allégations environnementales et directive (UE) 2024/825', 'https://www.ecologie.gouv.fr/politiques-publiques/renforcement-lencadrement-allegations-environnementales-effets-directive'),
 'empco': R('Directive (UE) 2024/825', 'https://eur-lex.europa.eu/eli/dir/2024/825/oj'),
 'ukas': R('UKAS, calendrier de transition ISO 14001:2026 (31 octobre 2027)', 'https://www.ukas.com/resources/technical-bulletins/ems-iso-14001-2026-transition/'),
 'pfasrect': R('Rectificatif du 8 octobre 2025 au règlement (UE) 2025/1988 (JO L 2025/90800)', 'https://eur-lex.europa.eu/legal-content/FR/TXT/PDF/?uri=OJ:L_202590800'), 'pfas': R('Règlement (UE) 2025/1988, PFAS dans les mousses anti-incendie', 'https://eur-lex.europa.eu/eli/reg/2025/1988/oj/eng'),
 'td': R('Trackdéchets, service du ministère chargé de l’environnement', 'https://trackdechets.beta.gouv.fr/'),
 'sp': R('Service-public Entreprendre, gestion des déchets de l’entreprise', 'https://entreprendre.service-public.gouv.fr/vosdroits/F37825'),
 'operat': R('ADEME, plateforme OPERAT (Éco Énergie Tertiaire)', 'https://operat.ademe.fr/'),
 'csrd': R('Directive (UE) 2026/470, dite Omnibus I', 'https://eur-lex.europa.eu/eli/dir/2026/470/oj'),
 'civil': R('Code civil, article 1833', 'https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000038589931'),
 'iso26000': R('ISO 26000, responsabilité sociétale', 'https://www.iso.org/iso-26000-social-responsibility.html'),
}
TEMPS = [['Lecture et prise de notes', '1 h'], ['Exercices et cas, réponses écrites avant le corrigé', '45 min'], ['Livrable à refaire', '20 min'], ['Production personnelle', '25 min']]
def K(i, titre, obj, retenir, refs): return {'id': i, 'titre': titre, 'objectifs': obj, 'retenir': retenir, 'refs': refs}
COURS = [
 K('9-1', 'Aspects et impacts', ['Distinguer aspect et impact', 'Examiner les trois conditions', 'Choisir les aspects significatifs', 'Regarder le cycle de vie'], ['L’aspect interagit ; l’impact est la modification.', 'Normal, anormal, urgence.', 'Les critères sont définis par l’organisme.', 'Une obligation mal maîtrisée reste significative.'], 'isochg iso'),
 K('9-2', "Droit de l'environnement et installations classées", ['Cartographier les obligations', 'Situer les régimes ICPE', 'Calculer des tonnes équivalent CO2', 'Anticiper les PFAS et les obligations d’énergie'], ['ICPE : relever rubriques et seuils avant de conclure.', 'Charge × potentiel ÷ 1 000.', 'PFAS : seuil de 1 mg/L ; extincteurs portatifs utilisables au plus tard le 31 décembre 2030.', 'OPERAT : déclaration au plus tard le 30 septembre.'], 'env l511-1 fgas pfas pfasrect operat bacs'),
 K('9-3', 'Déchets, eau, air, sols et énergie', ['Situer la responsabilité du producteur', 'Tracer les déchets dangereux', 'Prévoir les eaux d’extinction', 'Économiser sans dégrader la sécurité'], ['Le producteur reste responsable jusqu’au traitement final.', 'Déchets dangereux : Trackdéchets.', 'Une donnée manquante n’est pas un zéro.', 'Aucune économie ne touche aux équipements de sécurité.'], 'l541-2 r541-45 td sp'),
 K('9-4', 'ISO 14001:2026 et cycle de vie', ['Dater la transition', 'Lire les évolutions', 'Planifier un changement', 'Distinguer maîtrise et influence'], ['Publiée le 15 avril 2026.', 'À compter du 31 octobre 2027, nouvelles certifications initiales accréditées selon ISO 14001:2026 uniquement ; fin de transition le 30 avril 2029.', 'Contexte environnemental élargi et changements planifiés.', 'Un certificat ne prouve pas la conformité de chaque installation.'], 'iso isochg aci ukas afnor'),
 K('9-5', 'RSE, climat et durabilité', ['Situer ISO 26000 et CSRD', 'Classer des émissions', 'Distinguer atténuation et adaptation', 'Éviter l’écoblanchiment'], ['ISO 26000 : lignes directrices, pas de certification.', 'CSRD : plus de 1 000 salariés et 450 M€.', 'Toute affirmation a une preuve, une date, un périmètre.'], 'iso26000 civil csrd l229-68 empco alleg'),
]
def tab(legende, tete, lignes): return {'legende': legende, 'tete': tete, 'lignes': [l.split('|') for l in lignes]}
def TPx(i, titre, duree, livrable, contexte, consignes, corrige, grille, tableaux, **plus): return {'id': i, 'titre': titre, 'duree': duree, 'livrable': livrable, 'contexte': contexte, 'consignes': consignes, 'corrige': corrige, 'grille': grille, 'tableaux': tableaux, **plus}
X = ['modeles/suivi-environnement.xlsx', 'Registre des aspects et suivi (XLSX)']
TP = [
 TPx('m9tp1', 'TP 1 : registre des aspects des locaux techniques', '1 h 20', 'Un registre coté et trois actions',
  'Campus fictif : pompe diesel, deux groupes froids, local de charge, stock de batteries au sol, registre actuel limité au papier.',
  ['Liste au moins huit aspects dans les trois conditions.', 'Cote-les avec la convention gravité × fréquence × maîtrise.', 'Repère les obligations liées.', 'Propose trois actions datées.'],
  ['Aspects attendus : gazole et fumées, déversement au dépotage, fluides, batteries, lampes, eaux d’extinction, électricité, eau des essais.', 'Une obligation mal maîtrisée reste significative quelle que soit la note.', 'Actions : rétention et kit, registre des fluides, bac à batteries et bordereaux.'],
  ['Les trois conditions sont présentes', 'Aspect et impact ne sont pas confondus', 'La convention est écrite', 'Chaque action a un responsable et une date'],
  [tab('Extrait', ['Aspect', 'Note et action'], ['Gazole au dépotage|4 × 2 × 3 = 24, rétention', 'Batteries au sol|3 × 3 × 3 = 27, bac et enlèvement', 'Fuite de fluide|3 × 2 × 2 = 12, registre'])], fichier=X),
 TPx('m9tp2', 'TP 2 : fuite de gazole au local de la pompe', '1 h 20', 'Une consigne d’urgence et un retour d’expérience',
  'Fictif. À 6 h, pendant un essai, un agent voit du gazole au sol près d’un avaloir relié au réseau pluvial.',
  ['Joue le scénario.', 'Écris la consigne en dix lignes.', 'Dis qui informer.', 'Propose la prévention.'],
  ['Alerter, écarter les sources d’inflammation, ne pas s’exposer.', 'Protéger l’avaloir avec le matériel prévu si c’est sans danger ; arrêter la source si la personne est formée.', 'Informer le responsable désigné, la maintenance, et les autorités selon l’ampleur et le rejet.', 'La pompe indisponible est une anomalie de la protection incendie : mesures compensatoires.', 'Déchets d’absorption suivis comme dangereux.'],
  ['Les personnes avant le milieu', 'L’avaloir est traité', 'La protection incendie n’est pas oubliée', 'Les absorbants souillés ont une filière'],
  [tab('Ordre d’action', ['Rang', 'Action'], ['1|Alerter et sécuriser', '2|Contenir sans s’exposer', '3|Traiter la disponibilité de la pompe', '4|Évacuer les déchets et analyser'])],
  simulateur='#/scenario/deversement', libelle='Lancer le scénario de fuite', fichier=X),
 TPx('m9tp3', 'TP 3 : sortir des déchets techniques', '1 h 20', 'Un plan d’enlèvement traçable',
  'Fictif. Après des travaux : 40 batteries de blocs, 12 extincteurs réformés, des lampes et deux détecteurs ioniques anciens.',
  ['Joue le scénario d’enlèvement.', 'Classe les déchets et leurs filières.', 'Liste les preuves à conserver.', 'Dis ce que tu refuses.'],
  ['Batteries et extincteurs : filières adaptées, stockage sûr, agent identifié.', 'Lampes : filière des équipements électriques.', 'Détecteurs ioniques : entreprise habilitée, jamais en benne.', 'Preuves : bordereaux Trackdéchets quand ils sont requis, registre, certificats de traitement.'],
  ['Aucun déchet technique en benne ordinaire', 'Le producteur est identifié', 'La traçabilité va jusqu’au traitement', 'Les détecteurs ioniques sont isolés'],
  [tab('Plan', ['Flux', 'Preuve'], ['Batteries|Bordereau et certificat', 'Extincteurs|Liste, agent, filière', 'Lampes|Bon de reprise', 'Détecteurs ioniques|Attestation de l’entreprise habilitée'])],
  simulateur='#/scenario/dechets', libelle='Lancer le scénario des déchets', fichier=X),
 TPx('m9tp4', 'Atelier Python : consommations et déchets', '2 h', 'Un script exécuté et commenté',
  'Relevés mensuels entièrement fictifs du campus. Un mois n’a pas été relevé. Les données sont dans le script : télécharge-le, puis lance : python3 suivi_environnement.py',
  ['Exécute le script et lis les résultats.', 'Explique pourquoi un mois vide n’est pas compté comme zéro.', 'Ajoute l’alerte sur l’eau au-delà de 450 m³.', 'Ajoute le total annuel uniquement si les douze mois sont présents.'],
  ['Le script ignore le mois vide et le signale.', 'Un zéro ferait croire à une économie.', 'Alerte : if eau is not None and eau > 450.', 'Total : vérifier len(valeurs) == 12 avant d’afficher.'],
  ['Le script tourne sans erreur', 'Le mois manquant est signalé', 'L’unité est affichée', 'Les modifications sont commentées'],
  [tab('Résultats attendus', ['Mesure', 'Valeur'], ['Mois relevés|11 sur 12', 'Valorisation|environ 65 %'])],
  fichier=['modeles/suivi_environnement.py', 'Script Python']),
]
EXAMEN = []
def lot(c, qs):
    for q, bonne, autres, expl in qs:
        o = list(autres); p = len(EXAMEN) % 4; o.insert(p, bonne)
        EXAMEN.append({'cours': c, 'q': q, 'options': o, 'bonne': p, 'explication': expl})
lot('9-1', [
 ('Qu’est-ce qu’un aspect environnemental ?', 'Un élément d’une activité qui interagit avec l’environnement', ['La modification du milieu', 'Une amende', 'Un certificat'], 'L’impact est la modification.'),
 ('La pollution d’un cours d’eau est ?', 'Un impact', ['Un aspect', 'Une obligation', 'Un indicateur de direction'], 'Le déversement est l’aspect.'),
 ('Quelles conditions examiner ?', 'Normales, anormales et urgences', ['Normales seulement', 'Celles de jour', 'Celles auditées'], 'Les cas graves sont souvent hors routine.'),
 ('Qui définit les critères de significativité ?', 'L’organisme, et il les écrit', ['L’ISO avec une formule', 'Le prestataire seul', 'Personne'], 'La norme n’impose pas de formule.'),
 ('Gravité 3 × fréquence 2 × maîtrise 3 ?', '18', ['8', '11', '36'], 'Produit des trois.'),
 ('Obligation mal maîtrisée avec note basse ?', 'L’aspect reste à traiter comme significatif', ['On l’ignore', 'On baisse encore la note', 'On attend l’audit'], 'La loi ne se cote pas.'),
 ('La perspective de cycle de vie demande ?', 'Regarder l’amont et l’aval', ['Une analyse complète obligatoire', 'Le seul tri', 'Rien hors du site'], 'Sans imposer une ACV complète.'),
 ('Quel aspect concerne l’incendie ?', 'Fumées et eaux d’extinction', ['Le tri du carton seul', 'La paie', 'Le badge'], 'À prévoir en urgence.'),
])
lot('9-2', [
 ('Trois régimes ICPE ?', 'Déclaration, enregistrement, autorisation', ['Contrôle, sanction, fermeture', 'A, B, C', 'Mairie, région, État'], 'Selon les seuils de la nomenclature.'),
 ('Avant de dire « pas ICPE » ?', 'Relever puissances, quantités et rubriques', ['Demander à un collègue', 'Regarder la surface seule', 'Attendre un accident'], 'La nomenclature fait foi.'),
 ('12 kg à potentiel 2 088 ?', '25,056 tonnes équivalent CO2', ['2,5 tonnes', '251 tonnes', '12 tonnes'], '12 × 2 088 ÷ 1 000.'),
 ('Gaz de l’annexe I, 25 t éq. CO2, sans détection ?', 'Contrôle au moins tous les 12 mois', ['Tous les 3 mois', 'Jamais', 'Tous les 5 ans'], 'De 5 à moins de 50 tonnes.'),
 ('Texte européen sur les PFAS des mousses ?', 'Règlement (UE) 2025/1988', ['Directive 2026/470', 'Règlement 2024/573', 'ISO 26000'], 'Restriction par étapes.'),
 ('Surface visée par Éco Énergie Tertiaire ?', 'Au moins 1 000 m² tertiaires', ['100 m²', '10 000 m² seulement', 'Les logements'], 'Objectifs 2030, 2040, 2050.'),
 ('Échéance annuelle OPERAT ?', 'Au plus tard le 30 septembre', ['Le 1er janvier', 'Le 31 mars', 'Tous les cinq ans'], 'Consommations de l’année précédente.'),
 ('800 MWh de référence, objectif −40 % ?', '480 MWh', ['320 MWh', '760 MWh', '400 MWh'], '800 × 0,60.'),
])
lot('9-3', [
 ('Priorité de gestion des déchets ?', 'Éviter avant tout', ['Éliminer', 'Incinérer', 'Stocker'], 'Hiérarchie des modes de traitement.'),
 ('Le prestataire enlève les bacs : responsabilité ?', 'Le producteur reste responsable jusqu’au traitement final', ['Elle disparaît', 'Elle passe à la mairie', 'Elle passe à l’agent'], 'Article L541-2.'),
 ('Où suivre les bordereaux de déchets dangereux ?', 'Trackdéchets', ['OPERAT', 'Le registre de sécurité seul', 'Un tableur privé seul'], 'Plateforme réglementaire.'),
 ('Détecteur ionique ancien ?', 'Entreprise habilitée', ['Benne métaux', 'Poubelle de bureau', 'Démontage sur place'], 'Source radioactive.'),
 ('11,7 t valorisées sur 18 t ?', '65 %', ['35 %', '154 %', '11,7 %'], '11,7 ÷ 18.'),
 ('1 104 000 kWh sur 9 600 m² ?', '115 kWh par m²', ['11,5', '1 150', '87'], 'Division.'),
 ('Économiser l’eau des essais sprinkleurs ?', 'On mesure, on ne supprime pas l’essai', ['On supprime l’essai', 'On essaie tous les cinq ans', 'On coupe la réserve'], 'La sécurité prime.'),
 ('Un mois non relevé ?', 'Le signaler, pas le mettre à zéro', ['Saisir zéro', 'Copier une économie', 'Supprimer l’année'], 'Un zéro fausse le total.'),
])
lot('9-4', [
 ('Date de publication d’ISO 14001:2026 ?', '15 avril 2026', ['16 septembre 2026', '30 avril 2029', '2015'], 'Quatrième édition.'),
 ('Fin de validité des certificats 2015 ?', '30 avril 2029', ['30 septembre 2029', '31 décembre 2026', 'Jamais'], 'Règles de transition Global ACI.'),
 ('Que remplace l’édition 2026 ?', 'L’édition 2015 et son amendement 2024', ['L’ISO 45001', 'Le Code de l’environnement', 'L’ISO 26000'], 'Nouvelle édition unique.'),
 ('Articles d’exigences ?', '4 à 10', ['1 à 3', 'L’annexe A', '11 à 20'], 'L’annexe A est informative.'),
 ('Qu’élargit le contexte en 2026 ?', 'Pollution, ressources, climat, biodiversité', ['Les salaires', 'La paie', 'La classification des ERP'], 'Articles 4.1 et 4.2.'),
 ('Quand évaluer un changement de groupe froid ?', 'Avant la commande', ['Après la pose', 'À l’audit', 'En cas de fuite'], 'Planification des changements.'),
 ('Sur un prestataire ?', 'Maîtriser ou influencer selon ce qu’on peut', ['Ne rien demander', 'Décider à sa place de tout', 'Ignorer ses déchets'], 'Contrat et dialogue.'),
 ('Que prouve un certificat ISO 14001 ?', 'Après audit, un tiers atteste que le système satisfait aux exigences sur ce périmètre', ['La conformité de chaque installation', 'Zéro pollution', 'La neutralité carbone'], 'Certification et conformité diffèrent.'),
])
lot('9-5', [
 ('ISO 26000 est ?', 'Des lignes directrices non certifiables', ['Une loi', 'Une norme certifiable', 'Un rapport obligatoire'], 'Responsabilité sociétale.'),
 ('Seuils CSRD après Omnibus I ?', 'Plus de 1 000 salariés et plus de 450 M€', ['250 salariés ou 50 M€', '11 salariés', '500 salariés seuls'], 'Les deux ensemble.'),
 ('1 200 salariés et 200 M€ ?', 'Un seul seuil dépassé', ['Les deux dépassés', 'Aucun dépassé', 'Seuils sans objet'], '200 est sous 450.'),
 ('Fuite de fluide frigorigène ?', 'Émission directe', ['Indirecte liée à l’énergie', 'Déplacement', 'Hors climat'], 'Source détenue ou exploitée.'),
 ('400 litres × 3 kg (facteur fictif) ?', '1 200 kg équivalent CO2', ['133 kg', '403 kg', '12 000 kg'], 'Activité × facteur.'),
 ('Adaptation signifie ?', 'Se préparer aux effets du climat', ['Réduire les émissions', 'Compenser', 'Communiquer'], 'L’atténuation réduit les émissions.'),
 ('« Bâtiment vert » sans chiffre ?', 'Affirmation à remplacer par une donnée prouvée', ['Suffisante', 'Obligatoire', 'Certifiée'], 'Risque d’écoblanchiment.'),
 ('Article du Code civil sur l’intérêt social et les enjeux ?', '1833', ['1240', '4121-1', '541-2'], 'Modifié par la loi Pacte.'),
])
qr = [
 [['Aspect ?', 'Ce qui interagit.'], ['Impact ?', 'La modification.'], ['Conditions ?', 'Normales, anormales, urgence.']],
 [['Tonnes éq. CO2 ?', 'kg × potentiel ÷ 1 000.'], ['Régimes ICPE ?', 'Déclaration, enregistrement, autorisation.'], ['OPERAT ?', '30 septembre.']],
 [['Qui reste responsable ?', 'Le producteur ou détenteur.'], ['Dangereux ?', 'Trackdéchets.'], ['Eaux d’extinction ?', 'Savoir où elles vont, à l’avance.']],
 [['Publication ?', '15 avril 2026.'], ['Transition ?', '30 avril 2029.'], ['Exigences ?', 'Articles 4 à 10.']],
 [['ISO 26000 ?', 'Lignes directrices.'], ['CSRD ?', '1 000 salariés et 450 M€.'], ['Allégation ?', 'Preuve, date, périmètre.']],
]
def F(cours, titre, points, questions): return {'cours': cours, 'titre': titre, 'points': points, 'questions': questions}
FICHES = [F(k['id'], k['titre'], k['retenir'], q) for k, q in zip(COURS, qr)]
GLOSSAIRE = [{'terme': t, 'definition': d} for t, d in [
 ('Aspect environnemental', 'Élément d’une activité, d’un produit ou d’un service qui interagit avec l’environnement.'), ('Impact environnemental', 'Modification de l’environnement qui résulte d’aspects.'),
 ('ICPE', 'Installation classée pour la protection de l’environnement.'), ('PFAS', 'Substances per- et polyfluoroalkylées, très persistantes.'),
 ('Tonne équivalent CO2', 'Unité qui compare l’effet de réchauffement des gaz.'), ('BSD', 'Bordereau de suivi des déchets.'),
 ('Rétention', 'Capacité qui recueille un liquide répandu.'), ('BACS', 'Système d’automatisation et de contrôle des bâtiments.'),
 ('RSE', 'Responsabilité sociétale des entreprises.'), ('Écoblanchiment', 'Affirmation environnementale trompeuse ou sans preuve.')]]
EPREUVE = {'titre': 'Épreuve pratique de fin de module 9', 'duree': '1 h 15', 'seuil': 14,
 'contexte': 'Trois Quais Services (entièrement fictif). Audit ISO 14001:2026 envisagé. Tu prépares la note pour la direction.',
 'observations': ['Du gazole goutte en ce moment près d’un avaloir du local de la pompe.', 'Des batteries usagées sont posées au sol.', 'Le groupe froid 1 (12 kg, potentiel 2 088) n’a pas de fiche de contrôle depuis 26 mois.', 'La déclaration OPERAT n’a pas été faite cette année.', 'Un projet coupe la ventilation de nuit, asservissements compris.', 'La brochure annonce « campus neutre en carbone ».'],
 'consignes': ['Dis ce que tu fais immédiatement.', 'Calcule les tonnes équivalent CO2 et la périodicité.', 'Classe les écarts et les obligations.', 'Fais un plan d’action.', 'Réponds au projet de ventilation et à la brochure.'],
 'criteres': [],
 'competences': {'BC06': 'Mettre en place une démarche QHSSE', 'BC07': 'Analyser les risques et dysfonctionnements'},
 'corrige': ['Immédiat : alerter, sécuriser, protéger l’avaloir sans s’exposer, traiter la disponibilité de la pompe.', '12 × 2 088 ÷ 1 000 = 25,056 tonnes : contrôle annuel sans détection, donc en retard ; faire intervenir un opérateur attesté.', 'Obligations : contrôle d’étanchéité, traçabilité des batteries, déclaration OPERAT en retard. Système : registre, veille, maîtrise des changements.', 'Ventilation : refuser tout arrêt qui touche au désenfumage ou aux asservissements incendie sans analyse.', 'Brochure : retirer « neutre en carbone » (compensation visée par la directive (UE) 2024/825, L229-68 en France) et publier des réductions mesurées.'],
 'modeles': [['modeles/epreuve-9.docx', 'Copie à remplir (DOCX)'], ['modeles/suivi-environnement.xlsx', 'Registre des aspects et suivi (XLSX)']],
 'simulateur': '#/scenario/deversement'}
def cr(bloc, points, texte, eliminatoire=False): return {'bloc': bloc, 'points': points, 'texte': texte, 'eliminatoire': eliminatoire}
EPREUVE['criteres'] = [cr('BC07', 4, 'La fuite est traitée immédiatement, sans s’exposer', True), cr('BC07', 3, 'La coupure des asservissements incendie est refusée', True), cr('BC07', 3, 'Le calcul du fluide et la périodicité sont justes'), cr('BC06', 3, 'La protection incendie de la pompe est prise en compte'), cr('BC06', 3, 'Obligations et exigences du système sont distinguées'), cr('BC06', 2, 'Le plan d’action a responsables, dates et preuves'), cr('BC06', 2, 'L’allégation non prouvée est refusée')]
assert sum(c['points'] for c in EPREUVE['criteres']) == 20
def E(heure, situation, *choix): return {'heure': heure, 'situation': situation, 'choix': [{'texte': t, 'points': p, 'retour': r} for t, p, r in choix]}
SCENARIOS = [
 {'id': 'deversement', 'titre': 'Gazole près de l’avaloir', 'contexte': 'Local de la pompe, campus fictif.', 'etapes': [
  E('6 h 00', 'Du gazole s’étend vers un avaloir pendant un essai.', ('Alerter, écarter toute source d’inflammation et contenir si c’est sans danger', 2, 'Les personnes puis le milieu.'), ('Rincer à grande eau', 0, 'Le polluant part dans le réseau.'), ('Finir l’essai puis voir', 0, 'La fuite continue.')),
  E('6 h 10', 'La pompe doit être arrêtée pour réparer.', ('Signaler la pompe indisponible et déclencher les mesures compensatoires', 2, 'La protection incendie reste traitée.'), ('Ne rien dire avant réparation', 0, 'Protection perdue cachée.'), ('Remettre en service sans réparer', 0, 'La fuite reprend.')),
  E('7 h 00', 'Les absorbants sont souillés.', ('Les stocker comme déchets dangereux et les faire suivre', 2, 'Filière et traçabilité.'), ('Les jeter aux ordures', 0, 'Filière interdite.'), ('Les laisser sur place', 1, 'Contenu, mais pas traité.')),
  E('J + 2', 'La direction demande de classer l’affaire.', ('Analyser la cause, vérifier la rétention et mettre à jour la consigne', 2, 'On évite la récidive.'), ('Classer sans analyse', 0, 'Rien n’est appris.'), ('Supprimer les essais mensuels', 0, 'La fiabilité incendie chute.'))]},
 {'id': 'dechets', 'titre': 'Enlèvement après travaux', 'contexte': 'Campus fictif.', 'etapes': [
  E('Jour 1', 'Tout est mélangé dans un coin du parking.', ('Sécuriser, trier par nature et identifier chaque flux', 2, 'On ne peut tracer que ce qu’on a identifié.'), ('Tout mettre dans une benne', 0, 'Mélange de déchets dangereux.'), ('Laisser au mainteneur sans écrit', 0, 'La responsabilité ne disparaît pas.')),
  E('Jour 2', 'Deux détecteurs ioniques sont trouvés.', ('Les isoler et faire intervenir une entreprise habilitée', 2, 'Source radioactive.'), ('Les casser pour récupérer le métal', 0, 'Exposition possible.'), ('Les jeter avec les lampes', 0, 'Mauvaise filière.')),
  E('Jour 5', 'Le transporteur propose un enlèvement sans bordereau.', ('Refuser et établir la traçabilité requise', 2, 'Pas d’enlèvement sans suivi.'), ('Accepter pour libérer le parking', 0, 'Manquement.'), ('Signer un papier vierge', 0, 'Aucune preuve fiable.')),
  E('Jour 30', 'Le stock est parti.', ('Vérifier le traitement final et compléter le registre', 2, 'Le producteur suit jusqu’au bout.'), ('S’arrêter à la facture', 1, 'La facture ne prouve pas le traitement.'), ('Effacer l’inventaire', 0, 'La preuve disparaît.'))]},
]
