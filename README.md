# QHSE Lab

Plateforme personnelle d'apprentissage QHSE. Un produit 3RM Lab.

Formation non diplômante, sans affiliation avec un établissement. Elle ne garantit aucune conformité réglementaire. Toutes les données d'exercice sont fictives.

## Contenu

- Tableau de bord, navigation des 12 modules (2 à 12 « à venir »)
- Module 1 : 5 cours, glossaire, fiches, 3 TP corrigés, examen de 20 questions tirées parmi 40
- Matrice des risques avec registre et export CSV
- Progression locale (LocalStorage), export et import JSON, historique
- Recherche, thème nuit, reprise de la dernière leçon, PDF par l'impression du navigateur

## Modifier les cours

Textes : `content/m01/*.txt`, puis `python3 content/tools_build.py`. Schémas : `python3 content/tools_svg.py` (dossier `img/`).

## Lancer en local

    python3 -m http.server 8765

puis ouvrir http://localhost:8765 (ouvrir index.html par double-clic ne fonctionne pas).

## Tests

    node --test tests/logique.test.mjs
    python3 tests/e2e.py        # serveur local lancé, Playwright et Chromium installés

## Mise en ligne sur GitHub Pages (gratuit, dépôt public)

Publier seulement après la recette validée.

1. Créer le dépôt `rmili-abdelalim/qhse-lab`.
2. Envoyer le contenu de ce dossier à la racine de la branche `main`.
3. Settings > Pages > Source : « Deploy from a branch », branche `main`, dossier `/ (root)`.

Avec un dépôt public, les corrigés et les réponses de l'examen sont lisibles par tous.

## Ajouter un module

Créer `data/m02/` sur le modèle de `data/m01/`, puis adapter le chargement dans `js/app.js` et les vues du module dans `js/vues.js` (la V1 ne gère que le module 1).

Créé par Abdelalim Rmili — tous droits réservés

## Version 1.16

Module 9 corrigé après audit : PFAS (1 mg/L, échéances, dérogations), seuils de l’annexe II et équipements scellés, BACS, calculs Excel sur valeurs exactes et obligations non renseignées, neutralité carbone, transition ISO 14001 (31 octobre 2027), Trackdéchets, CSRD consolidée, liens directs.
Module 10 « Audit, conformité et amélioration continue » : 5 cours, 3 TP, atelier Python, 40 questions, fiches, glossaire, épreuve, 2 scénarios, suivi-audits.xlsx.

## Version 1.15

- Module 9 : environnement, ISO 14001:2026 et RSE (5 cours, 3 TP, atelier Python, 2 scénarios, épreuve, registre XLSX).
- Module 8 : article L4132-1, accident mortel (R4121-5), travail isolé de nuit (R4512-13), plan de prévention (R4512-6 et R4512-7).
- Module 7 : définition de la certification harmonisée entre cours et QCM.

## Version 1.14

- Module 8 : santé et sécurité au travail, ISO 45001:2018 amendée (5 cours, 3 TP, 2 scénarios, épreuve, tableau de bord).
- Module 7 : continuité, résilience, connaissances, parties intéressées, IA, certification, liens officiels, clôture Excel renforcée.

## Version 1.13

- Module 7 : management de la qualité et ISO 9001:2026 (5 cours, 3 TP, 2 scénarios, épreuve, registre qualité).
- Module 6 : champ des exercices semestriels, désenfumage immédiat dans l’épreuve, article R146-4.
- Module 5 : exercice sur 84,99 dB(A).

## Version 1.12

- Audit du module 6 : GE 4 (version 2015), MS 69 pour l’essai hebdomadaire du SSI, liens officiels, GHW1 et GHW2, anomalies, réserves et prestataires.
- Module 6 porté à 24 h (4 études de cas), formation à 264 h.
- Module 5 : exemple 4 h à 88 dB(A).

## Version 1.11

- Module 6 (sécurité incendie, bâtiments et crise) : 5 cours, 3 TP, 40 questions, épreuve pratique, suivi des échéances, 3 scénarios de décision.
- Module 5 : exposition au bruit affichée sans arrondi vers le haut (84,99 reste 84,99) et signalée quand elle est proche de 85.

## Version 1.10

Module 5, corrections après audit : attestation médicale de conduite (R4323-56), limites de H0V, TP bruit (parts d'énergie, protecteurs R4434-7), classeur bruit (seuils comparés avant arrondi, crêtes non évaluées), exposition au sang (4 h / 48 h), légionelles (champs des arrêtés de 2010 et de 1978), CMR 1A/1B et procédés, amiante (1er juillet 1997), dépassement de VLEP (R4412-77).

## Version 1.9
Module 4 : repos pour dépassement des 8 heures (R3122-3), distinct du 1 % conventionnel ; pause de l’accord du 15 juillet 2014 limitée à la sûreté aéroportuaire.
Module 5 « Risques techniques, expositions et santé » : 5 cours, 3 TP, 40 questions, fiches, glossaire, épreuve, 5 livrables DOCX et calculateur expositions.xlsx.

## Version 1.8
Module 4 corrigé après audit : dispense de visite de reprise (R4624-31, décret n° 2026-503), durée hebdomadaire de nuit (40 h, 44 h) et convention IDCC 1351, pauses et amplitude du TP 3, QCM, corrigés et fiches. Pause propre à la branche : non vérifiée sur un texte officiel, le cours s'en tient au Code du travail.

## Version 1.7

Module 4 (santé au travail, ergonomie et RPS), avec un volet ERP et incendie par cours. Module 3 : deux peines distinctes pour l’entrave au CSE (L2317-1). Reconstruire : python3 content/build.py 4 ; python3 content/tools_modeles.py.

## Version 1.3

Module 2 (droit du travail) ajouté, bouton mode nuit en icône. Reconstruire : python3 content/build_m02.py puis python3 content/tools_modeles.py.

## Version 1.2

- `modeles/` : modèles DOCX et XLSX, régénérés par `python3 content/tools_modeles.py` (nécessite python-docx et openpyxl).
- `data/m01/epreuve.json` : épreuve pratique et barème. `data/referentiel.json` : correspondance RNCP40331 et Cnam.

## Version 1.18

- Module 12 : données et RGPD, tableaux de bord, Python, IA et automatisation (5 cours, 4 TP, projet final, 2 scénarios, 40 questions, épreuve). Les 12 modules sont rédigés (264 h prévues).
- Suivi d'audit : reports chronologiques, constats non soldés en retard comptés quel que soit leur état, « validation incomplète » identique dans Excel et Python.
- Tableaux de bord : geste observé distinct de la compétence confirmée, projet incomplet non calculé, délais négatifs ou sans identifiant exclus, effectifs fractionnaires refusés.
- PFAS : champ des services privés d'incendie précisé. IGH : conditions de mutualisation de GH 62 §4.

## Version 1.17

- Module 11 : statistiques, indicateurs, résolution de problèmes, formation, communication et projet (5 cours, 3 TP, atelier Python, 2 scénarios, 40 questions, épreuve, tableaux de bord Excel).
- Module 9 : rectificatif PFAS du 8 octobre 2025, champ du paragraphe 7, restrictions, lien R541-45 à jour.
- Module 10 : R143-44 à jour, R141-10 et R141-11, CO 45 et MS 38 au corrigé, cas d'audit en IGH, compléments ISO 19011:2026.
- Suivi d'audit (Excel et Python) : dates contrôlées, validation nominative, « prêt à solder » distinct de « soldé », conformité à justifier, reports historisés.

## Version 1.19
- Rappels Python : contrôles renforcés, écriture sans fichier partiel, chaque passage (réussi ou en échec) inscrit dans journal.csv.
- Doublons : toutes les occurrences d'un identifiant répété sont refusées (Python et Excel). Jeu fictif : 13 retenues, 7 refusées.
- Durées négatives refusées (projet, bruit, délais).
- CSV d'essai téléchargeable ; précisions RGPD (cours 12-1).
- 264 heures détaillées par module (content/durees.py) ; TP 1 à 3 du module 10 ramenés à 40 min pour tenir dans ses 18 h.
- Exemple de projet final corrigé (modeles/projet-final-corrige.docx).
