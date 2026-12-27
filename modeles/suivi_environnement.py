"""Atelier QHSE Lab : relevés FICTIFS. Lancer : python3 suivi_environnement.py"""
import csv
import math

SURFACE_M2 = 9600
# Relevés fictifs. Le mois 08 n'a pas été relevé.
DONNEES = """mois;electricite_kwh;eau_m3;dechets_t;valorises_t
01;112000;390;1.6;1.0
02;104000;370;1.5;1.0
03;98000;400;1.6;1.1
04;88000;385;1.4;0.9
05;82000;410;1.5;1.0
06;86000;430;1.6;1.0
07;92000;520;1.3;0.8
08;;;;
09;84000;405;1.5;1.0
10;90000;395;1.7;1.1
11;99000;380;1.5;1.0
12;108000;385;1.4;0.9
"""

def nombre(texte):
    """Une case vide reste inconnue (None), elle ne devient jamais zéro."""
    texte = texte.strip().replace(',', '.')
    if not texte:
        return None
    valeur = float(texte)
    if not math.isfinite(valeur) or valeur < 0:
        raise ValueError(f"valeur refusée (infinie, non numérique ou négative) : {texte}")
    return valeur

lignes = list(csv.DictReader(DONNEES.splitlines(), delimiter=';'))

electricite, dechets, valorises = [], 0.0, 0.0
for l in lignes:
    kwh = nombre(l['electricite_kwh'])
    if kwh is None:
        print(f"Mois {l['mois']} : relevé manquant")
        continue
    electricite.append(kwh)
    print(f"Mois {l['mois']} : {kwh / SURFACE_M2:.1f} kWh/m2")
    d, v = nombre(l['dechets_t']), nombre(l['valorises_t'])
    if d is not None and v is not None:
        dechets += d
        valorises += v

print(f"Mois relevés : {len(electricite)} sur {len(lignes)}")
if dechets:
    print(f"Taux de valorisation : {valorises / dechets:.0%}")
