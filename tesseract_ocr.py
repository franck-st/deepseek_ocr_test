import json
import time
from pathlib import Path

import pytesseract
from PIL import Image

from evaluer import normaliser, taux_erreur

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
TESSDATA = "E:/MODELES/tesseract"


def lire_image_tesseract(chemin, langue="fra+eng"):
    # On utilise les langues françaises et anglaises hors du dépôt.
    debut = time.perf_counter()
    with Image.open(chemin) as image:
        texte = pytesseract.image_to_string(
            image, lang=langue, config=f"--tessdata-dir {TESSDATA}"
        )
    duree = time.perf_counter() - debut
    return texte, duree


def sauvegarder_tesseract(nom, texte, duree):
    contenu = {"texte": texte, "duree": round(duree, 2)}
    chemin = Path("resultats") / f"tesseract_{nom}.json"
    chemin.write_text(
        json.dumps(contenu, ensure_ascii=False, indent=2), encoding="utf-8"
    )


if __name__ == "__main__":
    comparaison = {}
    for chemin in sorted(Path("images").glob("*.txt")):
        nom = chemin.stem
        attendu = chemin.read_text(encoding="utf-8")
        texte, duree = lire_image_tesseract(chemin.with_suffix(".png"))
        sauvegarder_tesseract(nom, texte, duree)

        resultat_deepseek = json.loads(
            (Path("resultats") / f"{nom}.json").read_text(encoding="utf-8")
        )
        cer_deepseek = taux_erreur(
            normaliser(attendu), normaliser(resultat_deepseek["texte"])
        )
        cer_tesseract = taux_erreur(normaliser(attendu), normaliser(texte))
        comparaison[nom] = {
            "deepseek_cer": round(cer_deepseek, 4),
            "tesseract_cer": round(cer_tesseract, 4),
            "deepseek_duree": resultat_deepseek["duree"],
            "tesseract_duree": round(duree, 2),
        }
        print(
            f"{nom} : DeepSeek {cer_deepseek:.2%} ({resultat_deepseek['duree']:.2f} s) ; "
            f"Tesseract {cer_tesseract:.2%} ({duree:.2f} s)"
        )

    chemin_comparaison = Path("resultats/comparaison_tesseract.json")
    chemin_comparaison.write_text(
        json.dumps(comparaison, ensure_ascii=False, indent=2), encoding="utf-8"
    )
