import csv
import json
import re
import sys
from pathlib import Path


def extraire_total(texte):
    # On cherche la ligne TOTAL pour ignorer les articles, la TVA et le rendu.
    for ligne in texte.splitlines():
        if ligne.strip().upper().startswith("TOTAL"):
            montants = re.findall(r"\d+,\d{2}\s*€", ligne)
            if montants:
                return montants[0]
    return ""


def analyser_ticket(texte):
    lignes = [ligne.strip() for ligne in texte.splitlines() if ligne.strip()]
    magasin = lignes[0] if lignes else ""
    return magasin, extraire_total(texte)


if __name__ == "__main__":
    chemin = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("resultats/ticket.json")
    sortie = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("resultats/depenses.csv")
    resultat = json.loads(chemin.read_text(encoding="utf-8"))
    magasin, total = analyser_ticket(resultat["texte"])

    with sortie.open("w", encoding="utf-8", newline="") as fichier:
        writer = csv.writer(fichier, delimiter=";")
        writer.writerow(["magasin", "total"])
        writer.writerow([magasin, total])

    print(sortie.read_text(encoding="utf-8"))
