"""Atelier QHSE Lab, module 10 : suivre des constats d'audit. Données entièrement fictives."""
import csv
from datetime import date

AUJOURDHUI = date(2027, 3, 31)  # date de référence fixe : mêmes résultats pour tous

# numéro, classe, date du constat, constat, cause, échéance initiale, action faite le,
# preuve, efficacité vérifiée le, validé par (nom), validé le
CONSTATS = [
    ("C1", "NC majeure", "2027-01-10", "Issue fermée à clé en présence du public", "Consigne de fermeture inadaptée", "2027-02-15", "", "", "", "", ""),
    ("C2", "NC mineure", "2027-01-10", "Deux permis de feu absents sur douze", "", "2027-04-30", "", "", "", "", ""),
    ("C3", "NC mineure", "2027-01-10", "Porte coupe-feu calée", "Passage de chariots", "2027-03-15", "2027-03-01", "Ventouse posée", "", "", ""),
    ("C4", "NC mineure", "2027-01-10", "Recyclage non suivi", "Aucune alerte d'échéance", "2027-03-20", "2027-03-10", "", "2027-03-20", "", ""),
    ("C5", "NC mineure", "2027-01-10", "Registre incomplet", "Rôle non désigné", "2027-03-10", "2027-03-05", "Trois relevés complets", "2027-03-15", "A. Martin (fictif)", "2027-03-16"),
    ("C6", "Observation", "2027-01-10", "Permis classés à deux endroits", "", "2027-03-01", "", "", "", "", ""),
    ("C7", "NC mineure", "2027-01-10", "Consigne de relève absente", "Modèle non diffusé", "2027-03-25", "2027-03-12", "Consigne signée", "2027-03-22", "", ""),
    ("C8", "NC mineure", "2027-01-10", "Plan d'intervention périmé", "Mise à jour non attribuée", "2027-03-30", "2027-04-15", "Plan affiché", "", "", ""),
]
CLES = ("numero", "classe", "date_constat", "constat", "cause", "echeance", "faite", "preuve", "verifie", "validateur", "valide_le")

# reports : numéro, nouvelle échéance, motif, décidé par, date de la décision. On ajoute, on n'efface jamais.
REPORTS = [("C1", "2027-03-20", "Serrure en commande", "B. Diallo (fictif)", "2027-02-10")]

def lire_date(texte):
    """Retourne la date, None si vide, ou lève ValueError si le texte n'est pas une date AAAA-MM-JJ."""
    return date.fromisoformat(texte) if texte else None

def historique(numero, initiale, constat, faite):
    """Liste des échéances successives ; la première est toujours l'échéance initiale."""
    dates, derniere_decision = [initiale], constat
    for n, nouvelle, motif, qui, decide in REPORTS:
        if n != numero:
            continue
        nouvelle_d, decide_d = lire_date(nouvelle), lire_date(decide)
        if not (motif.strip() and qui.strip() and nouvelle_d and decide_d):
            raise ValueError("report incomplet")
        if not (derniere_decision and derniere_decision <= decide_d <= AUJOURDHUI):
            raise ValueError("décision de report future, antérieure au constat ou au report précédent")
        if not (nouvelle_d > dates[-1] and nouvelle_d > decide_d):
            raise ValueError("la nouvelle échéance doit suivre l'ancienne et la décision")
        if faite and decide_d > faite:
            raise ValueError("report décidé après l'action faite")
        dates.append(nouvelle_d)
        derniere_decision = decide_d
    return dates

def analyser(c):
    """Retourne (état, alertes, échéances). Le script alerte, une personne nommée décide."""
    try:
        constat, initiale, faite, verifie, valide_le = (lire_date(c[k]) for k in ("date_constat", "echeance", "faite", "verifie", "valide_le"))
        echeances = historique(c["numero"], initiale, constat, faite) if initiale else []
    except ValueError as erreur:
        return "Date invalide", [str(erreur)], []
    if not constat or constat > AUJOURDHUI:
        return "Date invalide", ["date du constat absente ou future"], echeances
    if not initiale or initiale < constat:
        return "Date invalide", ["échéance absente ou antérieure au constat"], echeances
    for nom, valeur, mini in (("action faite", faite, constat), ("vérification", verifie, faite), ("validation", valide_le, verifie)):
        if valeur and (valeur > AUJOURDHUI or not mini or valeur < mini):
            return "Date invalide", [f"{nom} : date future ou incohérente"], echeances
    alertes = []
    if c["classe"].startswith("NC") and not c["cause"].strip():
        alertes.append("cause manquante")
    if not faite:
        if echeances[-1] < AUJOURDHUI:
            return "En retard", alertes + ["échéance dépassée"], echeances
        return "Ouvert", alertes, echeances
    if not c["preuve"].strip():
        alertes.append("preuve absente")
    if not verifie:
        alertes.append("efficacité non vérifiée")
    if alertes:
        return "À vérifier", alertes, echeances
    if not c["validateur"].strip() and not valide_le:
        return "Prêt à solder", ["validation nominative attendue"], echeances
    if not (c["validateur"].strip() and valide_le):
        return "Validation incomplète", ["nom ou date du validateur manquant"], echeances
    return "Soldé", [], echeances

def en_retard(c, etat, echeances):
    """Non soldé et échéance en vigueur dépassée, quel que soit l'état. None si l'échéance est inexploitable."""
    if etat == "Soldé":
        return False
    try:
        echeance = echeances[-1] if echeances else lire_date(c["echeance"])
    except ValueError:
        return None
    return None if echeance is None else echeance < AUJOURDHUI

def main():
    lignes = []
    numeros = [v[0] for v in CONSTATS]
    for valeurs in CONSTATS:
        c = dict(zip(CLES, valeurs))
        etat, alertes, echeances = analyser(c)
        if numeros.count(c["numero"]) > 1:
            etat, alertes = "N° en double", ["même numéro sur plusieurs constats : à corriger"]
        retard = {True: "Oui", False: "Non", None: "Échéance à corriger"}[en_retard(c, etat, echeances)]
        lignes.append({**c, "historique_echeances": " -> ".join(d.isoformat() for d in echeances), "etat": etat, "retard": retard, "alertes": ", ".join(alertes)})
        print(f'{c["numero"]} | {c["classe"]:11} | {etat:13} | {", ".join(alertes) or "aucune alerte"}')
    print()
    print("Constats :", len(lignes))
    for etat in ("Soldé", "Prêt à solder", "Validation incomplète", "En retard", "Date invalide"):
        print(f"{etat} :", sum(l["etat"] == etat for l in lignes))
    print("Non soldés en retard (tous états) :", sum(l["retard"] == "Oui" for l in lignes))
    with open("synthese_constats.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(lignes[0]), delimiter=";")
        w.writeheader()
        w.writerows(lignes)
    print("Fichier écrit : synthese_constats.csv")

if __name__ == "__main__":
    main()
