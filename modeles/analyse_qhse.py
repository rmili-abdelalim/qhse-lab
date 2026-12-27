"""Atelier QHSE Lab, module 12 : contrôler, résumer, relancer sans doublon. Données fictives.
Placer evenements.csv dans le même dossier, puis lancer : python3 analyse_qhse.py"""
import csv
import math
import sys
from collections import Counter
from datetime import date, datetime, timedelta
from pathlib import Path
from statistics import median

DOSSIER = Path(__file__).resolve().parent
AUJOURDHUI = date(2026, 12, 27)  # date de référence fixe : mêmes résultats pour tous
PREAVIS = timedelta(days=30)
BATIMENTS = {"A", "B", "C"}
COLONNES = {"identifiant", "date", "batiment", "type", "delai_min", "echeance", "equipement"}

def lire_date(texte):
    try:
        return date.fromisoformat((texte or "").strip())
    except ValueError:
        return None

def controler(ligne, vus):
    """Retourne le motif de refus, ou une chaîne vide si la ligne est retenue."""
    ident = (ligne["identifiant"] or "").strip()
    if not ident:
        return "identifiant manquant"
    if ident in vus:
        return "identifiant déjà utilisé"
    vus.add(ident)
    jour = lire_date(ligne["date"])
    if jour is None or jour > AUJOURDHUI:
        return "date impossible ou future"
    if ligne["batiment"] not in BATIMENTS:
        return "bâtiment inconnu"
    texte = (ligne["delai_min"] or "").strip().replace(",", ".")
    if texte:
        try:
            delai = float(texte)
        except ValueError:
            return "délai illisible"
        if not math.isfinite(delai) or not 0 <= delai <= 1440:
            return "délai refusé"
    if (ligne["echeance"] or "").strip() and lire_date(ligne["echeance"]) is None:
        return "échéance illisible"
    return ""

def neutre(valeur):
    """Empêche un tableur d'exécuter un texte comme une formule."""
    texte = str(valeur)
    return "'" + texte if texte.startswith(("=", "+", "-", "@", "\t", "\r")) else texte

def ecrire(chemin, entete, lignes, mode="w"):
    nouveau = mode == "w" or not chemin.exists()
    with open(chemin, mode, newline="", encoding="utf-8-sig" if nouveau else "utf-8") as f:
        w = csv.writer(f, delimiter=";")
        if nouveau:
            w.writerow(entete)
        w.writerows([[neutre(v) for v in l] for l in lignes])

def main(dossier=DOSSIER):
    source = dossier / "evenements.csv"
    if not source.exists():
        sys.exit("ÉCHEC : evenements.csv est absent. Aucun résultat écrit : faire le contrôle à la main.")
    with open(source, newline="", encoding="utf-8-sig") as f:
        lecteur = csv.DictReader(f, delimiter=";")
        manquantes = COLONNES - set(lecteur.fieldnames or [])
        if manquantes:
            sys.exit("ÉCHEC : colonnes absentes : " + ", ".join(sorted(manquantes)))
        lignes = list(lecteur)
    if not lignes:
        sys.exit("ÉCHEC : fichier vide. Vérifier l'export avant de conclure.")
    vus, retenues, refusees = set(), [], []
    for numero, ligne in enumerate(lignes, 2):
        motif = controler(ligne, vus)
        if motif:
            refusees.append((numero, ligne["identifiant"], motif))
        else:
            retenues.append(ligne)
    print(f"Lues : {len(lignes)} | retenues : {len(retenues)} | refusées : {len(refusees)}")
    for numero, ident, motif in refusees:
        print(f"  ligne {numero} ({ident or 'sans identifiant'}) : {motif}")
    print("Par bâtiment :", dict(sorted(Counter(l["batiment"] for l in retenues).items())))
    delais = [float(l["delai_min"].replace(",", ".")) for l in retenues if (l["delai_min"] or "").strip()]
    print("Délai médian :", f"{median(delais):g} min" if delais else "non calculable")

    # Rappels : échéance dépassée ou dans les 30 jours, jamais deux fois pour le même couple.
    journal_rappels = dossier / "rappels.csv"
    deja = set()
    if journal_rappels.exists():
        with open(journal_rappels, newline="", encoding="utf-8-sig") as f:
            deja = {(l["equipement"], l["echeance"]) for l in csv.DictReader(f, delimiter=";")}
    nouveaux = []
    for l in retenues:
        echeance = lire_date(l["echeance"])
        cle = (neutre(l["equipement"]), (l["echeance"] or "").strip())
        if echeance and echeance <= AUJOURDHUI + PREAVIS and cle not in deja:
            deja.add(cle)
            etat = "dépassée" if echeance < AUJOURDHUI else "à venir"
            nouveaux.append((l["equipement"], cle[1], etat, AUJOURDHUI.isoformat()))
    ecrire(journal_rappels, ("equipement", "echeance", "etat", "signale_le"), nouveaux, mode="a")
    print("Nouveaux rappels :", len(nouveaux))
    for equipement, echeance, etat, _ in nouveaux:
        print(f"  {equipement} : {echeance} ({etat})")
    ecrire(dossier / "refus.csv", ("ligne", "identifiant", "motif"), refusees)
    ecrire(dossier / "journal.csv", ("execution", "lues", "retenues", "refusees", "rappels"),
           [(datetime.now().isoformat(timespec="seconds"), len(lignes), len(retenues), len(refusees), len(nouveaux))], mode="a")
    print("Le rappel prépare le travail ; une personne vérifie et décide.")

if __name__ == "__main__":
    main()
