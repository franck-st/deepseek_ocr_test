import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw

from ocr import lire_image

DEMANDE = "<|grounding|>Given the layout of the image."


def lire_boites(texte):
    # On lit les étiquettes et les quatre coordonnées.
    boites = []
    for ligne in texte.splitlines():
        correspondance = re.fullmatch(
            r"\s*(\w+)\[\[(\d+),\s*(\d+),\s*(\d+),\s*(\d+)\]\]\s*", ligne
        )
        if correspondance:
            etiquette = correspondance.group(1)
            coordonnees = tuple(int(valeur) for valeur in correspondance.groups()[1:])
            boites.append((etiquette, coordonnees))
    return boites


def dessiner_boites(chemin, boites):
    with Image.open(chemin) as source:
        image = source.convert("RGB")
    dessin = ImageDraw.Draw(image)
    for etiquette, (x1, y1, x2, y2) in boites:
        # On utilise les coordonnées telles quelles pour ce premier essai.
        dessin.rectangle((x1, y1, x2, y2), outline="red", width=2)
        dessin.text((x1, y1), etiquette, fill="red")
    return image


if __name__ == "__main__":
    chemin = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("images/facture.png")
    sortie = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("resultats/boites.png")

    # On regarde d'abord la forme réelle des positions.
    texte, duree = lire_image(chemin, DEMANDE)
    boites = lire_boites(texte)
    image = dessiner_boites(chemin, boites)
    sortie.parent.mkdir(parents=True, exist_ok=True)
    image.save(sortie)
    print(texte)
    print(f"{len(boites)} boîtes dessinées dans {sortie} en {duree:.1f} s")
