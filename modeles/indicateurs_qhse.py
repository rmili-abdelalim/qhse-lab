"""Atelier QHSE Lab, module 11 : indicateurs et Pareto. Données entièrement fictives."""
import csv
import math
from collections import Counter
from statistics import mean, median

# (identifiant de l'alarme, délai de levée de doute en minutes tel que saisi) ; certaines saisies sont volontairement mauvaises
DELAIS = [("A01", "3"), ("A02", "4"), ("A03", "4"), ("A04", "5"), ("A05", "5"), ("A06", "6"), ("A07", "7"), ("A08", "8"), ("A09", "30"),
          ("A10", ""), ("A11", "-2"), ("A12", "cinq"), ("A13", "inf"), ("", "4")]
ALARMES = {"Poussière de travaux": 24, "Vapeur d'office": 15, "Détecteur encrassé": 9,
           "Erreur d'un prestataire": 6, "Malveillance": 3, "Cause inconnue": 3}
# nom : (numérateur, dénominateur)
TAUX = {"Vérifications à temps": (45, 50), "Observations levées à temps": (6, 10), "Exercices réalisés": (0, 0)}

def lire_delais(saisies):
    """Sépare les délais retenus des saisies refusées (sans identifiant, en double, vide, texte, négatif, infini)."""
    valides, refus = [], []
    occurrences = Counter(ident.strip() for ident, _ in saisies)
    for ligne, (ident, texte) in enumerate(saisies, 1):
        ident = ident.strip()
        try:
            if not ident or occurrences[ident] > 1:
                raise ValueError
            valeur = float(texte.replace(",", "."))
            if not math.isfinite(valeur) or not 0 <= valeur <= 1440:
                raise ValueError
        except ValueError:
            refus.append((ligne, ident or "(sans identifiant)", texte or "(vide)"))
        else:
            valides.append(valeur)
    return valides, refus

def taux(numerateur, denominateur):
    """Retourne un pourcentage, ou None quand il n'est pas calculable (absent, infini, incohérent)."""
    if numerateur is None or denominateur is None or not (math.isfinite(numerateur) and math.isfinite(denominateur)):
        return None
    if denominateur <= 0 or not 0 <= numerateur <= denominateur:
        return None
    return 100 * numerateur / denominateur

def pareto(effectifs):
    """Lignes (catégorie, nombre, part, cumul), de la plus fréquente à la moins fréquente."""
    if any(type(n) is not int or n < 0 for n in effectifs.values()):
        raise ValueError("un effectif doit être un nombre entier positif ou nul")
    total, cumul, lignes = sum(effectifs.values()), 0, []
    if total == 0:
        return lignes
    for nom, n in sorted(effectifs.items(), key=lambda x: (-x[1], x[0])):
        cumul += n
        lignes.append((nom, n, round(100 * n / total, 1), round(100 * cumul / total, 1)))
    return lignes

def ecrire(nom, entete, lignes):
    with open(nom, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(entete)
        w.writerows(lignes)
    print("Fichier écrit :", nom)

def main():
    valides, refus = lire_delais(DELAIS)
    print(f"Délais valides : {len(valides)} sur {len(DELAIS)}")
    for ligne, ident, texte in refus:
        print(f"  ligne {ligne} refusée : {ident} : {texte}")
    if valides:
        print(f"Moyenne : {mean(valides):.1f} min | Médiane : {median(valides):g} min | Maximum : {max(valides):g} min")
    else:
        print("Moyenne et médiane : non calculables")
    resultats = []
    for nom, (num, den) in TAUX.items():
        t = taux(num, den)
        affiche = "non calculable" if t is None else f"{t:.0f} %"
        print(f"{nom} : {affiche} ({num}/{den})")
        resultats.append((nom, num, den, affiche))
    print()
    lignes = pareto(ALARMES)
    for nom, n, part, cumul in lignes:
        print(f"{nom:26} {n:3} | {part:5.1f} % | cumul {cumul:5.1f} %")
    print("Total des alarmes :", sum(ALARMES.values()))
    ecrire("indicateurs.csv", ("indicateur", "numerateur", "denominateur", "resultat"), resultats)
    ecrire("pareto.csv", ("categorie", "nombre", "part", "cumul"), lignes)

if __name__ == "__main__":
    main()
