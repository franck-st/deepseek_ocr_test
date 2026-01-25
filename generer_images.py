import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

DOSSIER = Path("images")
POLICE = "C:/Windows/Fonts/arial.ttf"


def police(taille):
    return ImageFont.truetype(POLICE, taille)


def enregistrer(image, nom, texte):
    # On garde chaque image avec le texte exact attendu.
    image.save(DOSSIER / f"{nom}.png")
    (DOSSIER / f"{nom}.txt").write_text(texte, encoding="utf-8")


def creer_exemple():
    image = Image.new("RGB", (1200, 500), "white")
    dessin = ImageDraw.Draw(image)
    texte = "Bonjour DeepSeek OCR\nCeci est mon premier essai.\nÀ bientôt !"
    dessin.multiline_text((60, 60), texte, font=police(48), fill="black", spacing=20)
    enregistrer(image, "exemple", texte)


def creer_lettre():
    image = Image.new("RGB", (1200, 800), "white")
    dessin = ImageDraw.Draw(image)
    texte = (
        "Objet : essai OCR\n\n"
        "Bonjour,\n\n"
        "Cette lettre sert à tester la lecture\n"
        "d'un document simple avec DeepSeek-OCR.\n\n"
        "Merci pour votre attention.\n\n"
        "Cordialement,\n"
        "L'équipe Exemple"
    )
    dessin.multiline_text((70, 60), texte, font=police(36), fill="black", spacing=14)
    enregistrer(image, "lettre", texte)


def creer_facture():
    image = Image.new("RGB", (1400, 700), "white")
    dessin = ImageDraw.Draw(image)
    dessin.text((60, 45), "FACTURE 2026-001", font=police(42), fill="black")
    dessin.text((60, 120), "Client : Exemple SARL", font=police(32), fill="black")

    # On dessine un petit tableau avec trois colonnes.
    xs = [60, 800, 1000, 1300]
    haut = 230
    hauteur_ligne = 75
    for i in range(5):
        y = haut + i * hauteur_ligne
        dessin.line((xs[0], y, xs[-1], y), fill="black", width=2)
    for x in xs:
        dessin.line((x, haut, x, haut + 4 * hauteur_ligne), fill="black", width=2)

    lignes = [
        ("Article", "Qté", "Prix"),
        ("Cahier", "2", "6,00 €"),
        ("Stylo", "3", "2,50 €"),
        ("Total", "", "19,50 €"),
    ]
    for i, ligne in enumerate(lignes):
        y = haut + i * hauteur_ligne + 18
        for j, cellule in enumerate(ligne):
            dessin.text((xs[j] + 18, y), cellule, font=police(30), fill="black")

    texte = (
        "FACTURE 2026-001\n"
        "Client : Exemple SARL\n\n"
        "Article              Qté    Prix\n"
        "Cahier               2      6,00 €\n"
        "Stylo                3      2,50 €\n"
        "Total                       19,50 €"
    )
    enregistrer(image, "facture", texte)


def creer_ticket():
    image = Image.new("RGB", (900, 800), "white")
    dessin = ImageDraw.Draw(image)
    texte = (
        "BOULANGERIE EXEMPLE\n"
        "1 baguette          1,30 €\n"
        "2 croissants        2,60 €\n"
        "1 café              2,00 €\n"
        "TOTAL               5,90 €\n"
        "TVA 10 %            0,54 €\n"
        "ESPÈCES            10,00 €\n"
        "RENDU               4,10 €\n"
        "MERCI !"
    )
    dessin.multiline_text((60, 50), texte, font=police(34), fill="black", spacing=18)
    enregistrer(image, "ticket", texte)


def creer_deux_colonnes():
    image = Image.new("RGB", (1400, 650), "white")
    dessin = ImageDraw.Draw(image)
    gauche = ["Colonne gauche", "Premier point", "Deuxième point"]
    droite = ["Colonne droite", "Troisième point", "Quatrième point"]
    for i in range(3):
        y = 80 + i * 150
        dessin.text((60, y), gauche[i], font=police(36), fill="black")
        dessin.text((760, y), droite[i], font=police(36), fill="black")
    texte = (
        "Colonne gauche     Colonne droite\n"
        "Premier point      Troisième point\n"
        "Deuxième point     Quatrième point"
    )
    enregistrer(image, "deux_colonnes", texte)


def image_avec_texte(texte, taille=42, chemin_police=POLICE):
    image = Image.new("RGB", (1200, 400), "white")
    dessin = ImageDraw.Draw(image)
    fonte = ImageFont.truetype(chemin_police, taille)
    dessin.multiline_text((60, 60), texte, font=fonte, fill="black", spacing=16)
    return image


def creer_penchee():
    texte = "Le chat dort sur le tapis.\nIl fait beau aujourd'hui."
    image = image_avec_texte(texte).rotate(8, expand=True, fillcolor="white")
    enregistrer(image, "penchee", texte)


def creer_floue():
    texte = "Le chat dort sur le tapis.\nIl fait beau aujourd'hui."
    image = image_avec_texte(texte).filter(ImageFilter.GaussianBlur(1.5))
    enregistrer(image, "floue", texte)


def creer_bruitee():
    texte = "Le chat dort sur le tapis.\nIl fait beau aujourd'hui."
    image = image_avec_texte(texte)
    alea = random.Random(12)
    pixels = image.load()
    # On ajoute 1 % de pixels noirs ou blancs, toujours avec la même graine.
    for y in range(image.height):
        for x in range(image.width):
            if alea.random() < 0.01:
                pixels[x, y] = (0, 0, 0) if alea.random() < 0.5 else (255, 255, 255)
    enregistrer(image, "bruitee", texte)


def creer_manuscrite():
    texte = "Bonjour,\nCeci est un essai manuscrit.\nMerci !"
    image = image_avec_texte(texte, 46, "C:/Windows/Fonts/Inkfree.ttf")
    enregistrer(image, "manuscrite", texte)


if __name__ == "__main__":
    DOSSIER.mkdir(exist_ok=True)
    creer_exemple()
    creer_lettre()
    creer_facture()
    creer_ticket()
    creer_deux_colonnes()
    creer_penchee()
    creer_floue()
    creer_bruitee()
    creer_manuscrite()
    print("9 images et leurs textes attendus ont été créés dans images/.")
