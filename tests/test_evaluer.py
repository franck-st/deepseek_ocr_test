import pytest

from evaluer import normaliser, taux_erreur


def test_textes_identiques():
    assert taux_erreur("Bonjour", "Bonjour") == 0


def test_une_lettre_remplacee():
    assert taux_erreur("abc", "axc") == pytest.approx(1 / 3)


def test_texte_attendu_vide():
    assert taux_erreur("", "") == 0
    assert taux_erreur("", "abc") == 1


def test_normalisation_espaces_et_markdown():
    attendu = "Titre\nArticle Qté\nCahier 2"
    obtenu = "# Titre\n\n|Article|Qté|\n|---|---|\n|Cahier|2|"
    assert taux_erreur(attendu, obtenu) > 0
    assert normaliser(obtenu) == "Titre Article Qté Cahier 2"
    assert taux_erreur(normaliser(attendu), normaliser(obtenu)) == 0


def test_normalisation_garde_les_differences_de_mots():
    cer = taux_erreur(normaliser("Le chat"), normaliser("Le chien"))
    assert cer > 0
