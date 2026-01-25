import json
import re
from pathlib import Path

from rapidfuzz.distance import Levenshtein


def taux_erreur(attendu, obtenu):
    # On compare les textes tels quels, sans normalisation.
    if not attendu:
        return float(bool(obtenu))
    distance = Levenshtein.distance(attendu, obtenu)
    return distance / len(attendu)


def normaliser(texte):
    # On enlève le markdown et on réduit les espaces.
    lignes = []
    for ligne in texte.splitlines():
        if re.fullmatch(r"[\s|:-]+", ligne):
            continue
        ligne = re.sub(r"^\s*#{1,6}\s*", "", ligne)
        lignes.append(ligne.replace("|", " "))
    return " ".join(" ".join(lignes).split())


if __name__ == "__main__":
    scores = {}
    cers_bruts = []
    cers_corriges = []
    for chemin in sorted(Path("images").glob("*.txt")):
        nom = chemin.stem
        attendu = chemin.read_text(encoding="utf-8")
        chemin_resultat = Path("resultats") / f"{nom}.json"
        resultat = json.loads(chemin_resultat.read_text(encoding="utf-8"))
        obtenu = resultat["texte"]
        cer_brut = taux_erreur(attendu, obtenu)
        cer_corrige = taux_erreur(normaliser(attendu), normaliser(obtenu))
        scores[nom] = {
            "brut": round(cer_brut, 4),
            "corrige": round(cer_corrige, 4),
        }
        cers_bruts.append(cer_brut)
        cers_corriges.append(cer_corrige)
        print(
            f"{nom} : CER {cer_brut:.2%} -> {cer_corrige:.2%} ; "
            f"temps = {resultat['duree']:.2f} s"
        )

    chemin_scores = Path("resultats/cer_comparaison.json")
    chemin_scores.write_text(
        json.dumps(scores, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    moyenne_brute = sum(cers_bruts) / len(cers_bruts)
    moyenne_corrigee = sum(cers_corriges) / len(cers_corriges)
    print(f"Moyenne : {moyenne_brute:.2%} -> {moyenne_corrigee:.2%}")
