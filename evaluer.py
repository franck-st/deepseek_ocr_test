import json
from pathlib import Path

from rapidfuzz.distance import Levenshtein


def taux_erreur(attendu, obtenu):
    # On compare les textes tels quels, sans normalisation.
    if not attendu:
        return float(bool(obtenu))
    distance = Levenshtein.distance(attendu, obtenu)
    return distance / len(attendu)


if __name__ == "__main__":
    scores = {}
    cers = []
    for chemin in sorted(Path("images").glob("*.txt")):
        nom = chemin.stem
        attendu = chemin.read_text(encoding="utf-8")
        chemin_resultat = Path("resultats") / f"{nom}.json"
        resultat = json.loads(chemin_resultat.read_text(encoding="utf-8"))
        cer = taux_erreur(attendu, resultat["texte"])
        scores[nom] = round(cer, 4)
        cers.append(cer)
        print(f"{nom} : CER brut = {cer:.2%} ; temps = {resultat['duree']:.2f} s")

    chemin_scores = Path("resultats/cer_brut.json")
    chemin_scores.write_text(
        json.dumps(scores, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Moyenne : {sum(cers) / len(cers):.2%}")
