"""Atelier QHSE Lab, module 12 : contrôler, résumer, relancer sans doublon. Données fictives.
Placer evenements.csv dans le même dossier, puis lancer : python3 analyse_qhse.py"""
import csv
import math
import os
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

def controler(ligne, occurrences):
    """Retourne le motif de refus, ou une chaîne vide si la ligne est retenue."""
    ident = (ligne["identifiant"] or "").strip()
    if not ident:
        return "identifiant manquant"
    if occurrences[ident] > 1:
        return "identifiant en double"
    jour = lire_date(ligne["date"])
    if jour is None or jour > AUJOURDHUI:
        return "date impossible ou future"
    if (ligne["batiment"] or "").strip() not in BATIMENTS:
        return "bâtiment inconnu"
    texte = (ligne["delai_min"] or "").strip().replace(",", ".")
    if texte:
        try:
            delai = float(texte)
        except ValueError:
            return "délai illisible"
        if not math.isfinite(delai) or not 0 <= delai <= 1440:
            return "délai refusé"
    if (ligne["echeance"] or "").strip():
        if lire_date(ligne["echeance"]) is None:
            return "échéance illisible"
        if not (ligne["equipement"] or "").strip():
            return "échéance sans équipement"
    return ""

def neutre(valeur):
    """Empêche un tableur d'exécuter un texte comme une formule."""
    texte = str(valeur)
    return "'" + texte if texte.startswith(("=", "+", "-", "@", "\t", "\r")) else texte

class Echec(Exception):
    """Erreur prévue : on l'écrit dans le journal et on s'arrête."""

JOURNAL = ("execution", "statut", "lues", "retenues", "refusees", "rappels", "message")
RAPPELS = ("equipement", "echeance", "etat", "signale_le")

def ecrire(chemin, entete, lignes):
    """Écrit d'abord un fichier temporaire : une panne ne laisse pas un fichier à moitié écrit."""
    temporaire = chemin.with_name(chemin.name + ".tmp")
    with open(temporaire, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(entete)
        w.writerows(lignes)
    os.replace(temporaire, chemin)

def relire(chemin, entete):
    """Lignes déjà écrites par le script. Refuse un fichier modifié à la main."""
    if not chemin.exists():
        return []
    with open(chemin, newline="", encoding="utf-8-sig") as f:
        lignes = list(csv.reader(f, delimiter=";"))
    if not lignes:
        return []
    if tuple(lignes[0]) != entete or any(len(l) != len(entete) for l in lignes[1:]):
        raise Echec(f"{chemin.name} a un format inattendu : le mettre de côté et vérifier les rappels à la main")
    return lignes[1:]

def journaliser(dossier, statut, lues="", retenues="", refusees="", rappels="", message=""):
    chemin = dossier / "journal.csv"
    ligne = [datetime.now().isoformat(timespec="seconds"), statut, lues, retenues, refusees, rappels, neutre(message)]
    try:
        try:
            anciennes = relire(chemin, JOURNAL)
        except (Echec, UnicodeDecodeError, csv.Error):
            os.replace(chemin, chemin.with_name(f"journal-ancien-{datetime.now():%Y%m%d-%H%M%S}.csv"))
            anciennes = []
        ecrire(chemin, JOURNAL, anciennes + [ligne])
    except OSError as erreur:
        print(f"ATTENTION : le journal n'a pas pu être écrit ({erreur})", file=sys.stderr)

def traiter(dossier):
    source = dossier / "evenements.csv"
    if not source.exists():
        raise Echec("evenements.csv est absent")
    with open(source, newline="", encoding="utf-8-sig") as f:
        lecteur = csv.DictReader(f, delimiter=";")
        manquantes = COLONNES - set(lecteur.fieldnames or [])
        if manquantes:
            raise Echec("colonnes absentes (séparateur attendu : point-virgule) : " + ", ".join(sorted(manquantes)))
        lignes = list(lecteur)
    if not lignes:
        raise Echec("aucune ligne : vérifier l'export avant de conclure")
    occurrences = Counter((l["identifiant"] or "").strip() for l in lignes)
    retenues, refusees = [], []
    for numero, ligne in enumerate(lignes, 2):
        motif = controler(ligne, occurrences)
        if motif:
            refusees.append((numero, neutre(ligne["identifiant"] or ""), motif))
        else:
            retenues.append(ligne)
    print(f"Lues : {len(lignes)} | retenues : {len(retenues)} | refusées : {len(refusees)}")
    for numero, ident, motif in refusees:
        print(f"  ligne {numero} ({ident or 'sans identifiant'}) : {motif}")
    print("Par bâtiment :", dict(sorted(Counter(l["batiment"].strip() for l in retenues).items())))
    delais = [float(l["delai_min"].replace(",", ".")) for l in retenues if (l["delai_min"] or "").strip()]
    print("Délai médian :", f"{median(delais):g} min" if delais else "non calculable")

    # Rappels : échéance dépassée ou dans les 30 jours, jamais deux fois pour le même couple.
    anciens = relire(dossier / "rappels.csv", RAPPELS)
    deja = {(l[0], l[1]) for l in anciens}
    nouveaux = []
    for l in retenues:
        echeance = lire_date(l["echeance"])
        if not echeance or echeance > AUJOURDHUI + PREAVIS:
            continue
        cle = (neutre((l["equipement"] or "").strip()), echeance.isoformat())
        if cle not in deja:
            deja.add(cle)
            nouveaux.append([*cle, "dépassée" if echeance < AUJOURDHUI else "à venir", AUJOURDHUI.isoformat()])
    ecrire(dossier / "refus.csv", ("ligne", "identifiant", "motif"), refusees)
    ecrire(dossier / "rappels.csv", RAPPELS, anciens + nouveaux)
    print("Nouveaux rappels :", len(nouveaux))
    for equipement, echeance, etat, _ in nouveaux:
        print(f"  {equipement} : {echeance} ({etat})")
    journaliser(dossier, "OK", len(lignes), len(retenues), len(refusees), len(nouveaux))
    print("Le rappel prépare le travail ; une personne vérifie et décide.")

def main(dossier=DOSSIER):
    try:
        traiter(dossier)
        return
    except Echec as erreur:
        message = str(erreur)
    except UnicodeDecodeError:
        message = "fichier illisible : l'enregistrer en « CSV UTF-8 »"
    except PermissionError as erreur:
        message = f"accès refusé (fichier ouvert dans un tableur ?) : {Path(erreur.filename).name}"
    except Exception as erreur:  # toute autre panne doit aussi laisser une trace
        message = f"erreur inattendue : {type(erreur).__name__} : {erreur}"
    journaliser(dossier, "ÉCHEC", message=message)
    sys.exit(f"ÉCHEC : {message}. Rappels non garantis : faire le contrôle à la main.")

if __name__ == "__main__":
    main()
