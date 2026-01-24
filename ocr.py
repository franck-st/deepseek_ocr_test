import json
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


def sauvegarder_resultat(nom, texte, duree):
    # On ne garde que le texte et le temps, pas la réponse brute.
    dossier = Path("resultats")
    dossier.mkdir(exist_ok=True)
    contenu = {"texte": texte, "duree": round(duree, 2)}
    (dossier / f"{nom}.json").write_text(
        json.dumps(contenu, ensure_ascii=False, indent=2), encoding="utf-8"
    )


if __name__ == "__main__":
    chemin = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("images/exemple.png")
    texte, duree = lire_image(chemin)
    sauvegarder_resultat(chemin.stem, texte, duree)
    print(texte)
    print(f"Temps : {duree:.1f} s")
