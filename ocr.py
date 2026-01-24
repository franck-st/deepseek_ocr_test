import os
import sys
import time
from pathlib import Path

import ollama
from dotenv import load_dotenv

load_dotenv()
MODELE = os.getenv("MODELE_OCR", "deepseek-ocr")


def lire_image(chemin, demande="\nExtract the text in the image."):
    # On envoie l'image au modèle local et on mesure le temps.
    debut = time.perf_counter()
    reponse = ollama.generate(model=MODELE, prompt=demande, images=[str(chemin)])
    duree = time.perf_counter() - debut
    return reponse.response, duree


if __name__ == "__main__":
    chemin = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("images/exemple.png")
    texte, duree = lire_image(chemin)
    print(texte)
    print(f"Temps : {duree:.1f} s")
