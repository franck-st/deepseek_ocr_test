# deepseek_ocr_test

Pour apprendre à lire des documents avec DeepSeek-OCR en local et comparer ses limites à Tesseract.

## Lancer
Prérequis : `ollama pull deepseek-ocr` (6,7 Go) ; données Tesseract dans `E:\MODELES\tesseract`.
```bash
uv venv --python 3.13.9 .venv
uv pip install --python .venv --exclude-newer 2026-01-22 -r requirements.txt
python ocr.py images/exemple.png
python app.py
```
Autres commandes : `python evaluer.py`, `python tesseract_ocr.py`, `python pdf_markdown.py`, `python tickets.py`, `python -m pytest -q`.

## Résultats
CER après normalisation des espaces et du markdown, sur 9 images.

| Image | DeepSeek CER | Tesseract CER | DeepSeek s | Tesseract s |
|---|---:|---:|---:|---:|
| bruitee | 0 % | 0 % | 11,05 | 0,30 |
| deux_colonnes | 37,78 % | 0 % | 21,81 | 0,31 |
| exemple | 0 % | 0 % | 1,57 | 0,29 |
| facture | 0 % | 0 % | 3,57 | 0,32 |
| floue | 0 % | 0 % | 11,88 | 0,29 |
| lettre | 0 % | 0 % | 36,33 | 0,35 |
| manuscrite | 0 % | 4,44 % | 11,86 | 0,28 |
| penchee | 0 % | 73,08 % | 35,78 | 0,31 |
| ticket | 0 % | 0,73 % | 31,27 | 0,34 |

## Ce que j’ai appris
- Le retour initial et la ponctuation changent la réponse du modèle.
- Le CER brut pénalise le markdown ; la normalisation ne corrige pas l’ordre de lecture.
- Tesseract est plus rapide ici ; DeepSeek-OCR gagne sur le penché et le manuscrit.
- Les coordonnées grounding vont de 0 à 999, pas en pixels.

## Ce qui ne marche pas
- Deux colonnes : ordre différent, CER DeepSeek de 37,78 %.
- `Parse the figure.` décrit l’image au lieu de la transcrire.
- À 390 px, l’interface coupe encore le titre et les boutons.
- DeepSeek-OCR 2 non testé ; 9 images et temps variables sur GTX 1650, donc pas de conclusion générale.
