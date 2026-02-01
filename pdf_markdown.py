import sys
from pathlib import Path

import pymupdf

from ocr import lire_image, sauvegarder_resultat

DEMANDE = "Free OCR."


def creer_pdf(chemin):
    document = pymupdf.open()
    page = document.new_page()
    page.insert_text((72, 80), "Document de test", fontsize=24)
    page.insert_text((72, 130), "Première page du document.", fontsize=14)
    page.insert_text((72, 160), "Ce PDF sert à essayer la lecture page par page.", fontsize=14)

    page = document.new_page()
    page.insert_text((72, 80), "Liste de courses", fontsize=20)
    page.insert_text((72, 130), "- Pommes", fontsize=14)
    page.insert_text((72, 160), "- Poires", fontsize=14)
    page.insert_text((72, 190), "- Pain", fontsize=14)

    # On vide les métadonnées avant d'enregistrer le PDF de test.
    document.set_metadata({})
    document.save(chemin)
    document.close()


def preparer_pages(chemin):
    document = pymupdf.open(chemin)
    chemins = []
    for numero, page in enumerate(document, start=1):
        pixmap = page.get_pixmap(matrix=pymupdf.Matrix(2, 2))
        chemin_image = chemin.with_name(f"{chemin.stem}_page{numero}.png")
        pixmap.save(chemin_image)
        chemins.append(chemin_image)
    document.close()
    return chemins


def lire_pdf(chemin):
    morceaux = []
    for numero, chemin_image in enumerate(preparer_pages(chemin), start=1):
        texte, duree = lire_image(chemin_image, DEMANDE)
        sauvegarder_resultat(f"{chemin.stem}_page{numero}", texte, duree)
        morceaux.append(f"## Page {numero}\n\n{texte}")
        print(f"Page {numero} lue en {duree:.1f} s")
    return "\n\n".join(morceaux)


if __name__ == "__main__":
    chemin = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("images/document.pdf")
    if not chemin.exists():
        creer_pdf(chemin)
    markdown = lire_pdf(chemin)
    sortie = Path("resultats/document_markdown.md")
    sortie.write_text(markdown, encoding="utf-8")
    print(markdown)
