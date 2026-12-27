"""Atelier QHSE Lab, module 10 : suivre des constats d'audit. Données entièrement fictives."""
import csv
from datetime import date

AUJOURDHUI = date(2027, 3, 31)  # date de référence fixe : mêmes résultats pour tous

def d(texte):
    return date.fromisoformat(texte) if texte else None

# numéro, classe, constat, cause, échéance, action faite le, preuve, efficacité vérifiée le
CONSTATS = [
    ("C1", "NC majeure", "Issue fermée à clé en présence du public", "Consigne de fermeture inadaptée", "2027-02-15", "", "", ""),
    ("C2", "NC mineure", "Deux permis de feu absents sur douze", "", "2027-04-30", "", "", ""),
    ("C3", "NC mineure", "Porte coupe-feu calée", "Passage de chariots", "2027-03-15", "2027-03-01", "Ventouse posée", ""),
    ("C4", "NC mineure", "Recyclage non suivi", "Aucune alerte d'échéance", "2027-03-20", "2027-03-10", "", "2027-03-20"),
    ("C5", "NC mineure", "Registre incomplet", "Rôle non désigné", "2027-03-10", "2027-03-05", "Trois relevés complets", "2027-03-15"),
    ("C6", "Observation", "Permis classés à deux endroits", "", "2027-03-01", "", "", ""),
]
CLES = ("numero", "classe", "constat", "cause", "echeance", "faite", "preuve", "verifie")

def analyser(c):
    """Retourne (état, alertes). Le script alerte, une personne décide."""
    alertes = []
    if c["classe"].startswith("NC") and not c["cause"]:
        alertes.append("cause manquante")
    if not c["faite"]:
        etat = "Ouvert"
        if d(c["echeance"]) and d(c["echeance"]) < AUJOURDHUI:
            etat = "En retard"
            alertes.append("échéance dépassée")
    else:
        if not c["preuve"]:
            alertes.append("preuve absente")
        if not c["verifie"]:
            alertes.append("efficacité non vérifiée")
        etat = "Soldé" if not alertes else "À vérifier"
    return etat, alertes

def main():
    lignes = []
    for valeurs in CONSTATS:
        c = dict(zip(CLES, valeurs))
        etat, alertes = analyser(c)
        lignes.append({**c, "etat": etat, "alertes": ", ".join(alertes)})
        print(f'{c["numero"]} | {c["classe"]:11} | {etat:10} | {", ".join(alertes) or "aucune alerte"}')
    print()
    print("Constats :", len(lignes))
    print("Soldés :", sum(l["etat"] == "Soldé" for l in lignes))
    print("En retard :", sum(l["etat"] == "En retard" for l in lignes))
    with open("synthese_constats.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(lignes[0]), delimiter=";")
        w.writeheader()
        w.writerows(lignes)
    print("Fichier écrit : synthese_constats.csv")

if __name__ == "__main__":
    main()
