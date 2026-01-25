import sys
from pathlib import Path

from ocr import lire_image

DEMANDES = [
    "Free OCR.",
    "Extract the text in the image.",
    "<|grounding|>Convert the document to markdown.",
    "<|grounding|>Given the layout of the image.",
    "Parse the figure.",
]


if __name__ == "__main__":
    chemin = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("images/exemple.png")

    # On teste chaque demande avec et sans retour à la ligne au début.
    for demande in DEMANDES:
        for avec_retour in (False, True):
            prompt = ("\n" if avec_retour else "") + demande
            texte, duree = lire_image(chemin, prompt)
            etiquette = "avec retour initial" if avec_retour else "sans retour initial"
            print(f"\n=== {demande} ({etiquette}) ===")
            print(texte)
            print(f"Temps : {duree:.1f} s")
