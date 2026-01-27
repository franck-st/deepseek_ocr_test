import sys
from pathlib import Path

from ocr import lire_image, sauvegarder_resultat

DEMANDE = "<|grounding|>Given the layout of the image."


if __name__ == "__main__":
    chemin = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("images/facture.png")

    # On regarde d'abord la forme réelle des positions.
    texte, duree = lire_image(chemin, DEMANDE)
    sauvegarder_resultat(f"grounding_{chemin.stem}", texte, duree)
    print(texte)
    print(f"Temps : {duree:.1f} s")
