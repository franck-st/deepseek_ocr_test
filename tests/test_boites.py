from boites import en_pixels, lire_boites


def test_lecture_des_boites_reelles():
    texte = (
        "title[[40, 66, 316, 123]]  \n\n"
        "text[[41, 168, 276, 219]]\n"
        "table[[39, 325, 930, 759]]"
    )
    assert lire_boites(texte) == [
        ("title", (40, 66, 316, 123)),
        ("text", (41, 168, 276, 219)),
        ("table", (39, 325, 930, 759)),
    ]


def test_lignes_sans_positions_ignorees():
    texte = "Bonjour\nsub_title[[1, 2, 3, 4]]"
    assert lire_boites(texte) == [("sub_title", (1, 2, 3, 4))]


def test_conversion_aux_limites():
    assert en_pixels((0, 0, 999, 999), 1400, 700) == (0, 0, 1400, 700)


def test_conversion_sur_la_facture():
    assert en_pixels((40, 66, 316, 123), 1400, 700) == (56, 46, 443, 86)
