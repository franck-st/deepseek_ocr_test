# deepseek_ocr_test
Mini application pour tester DeepSeek OCR

## Description

Cette application permet de tester les capacités OCR (Optical Character Recognition) de DeepSeek en extrayant le texte d'images.

## Prérequis

- Python 3.7 ou supérieur
- Une clé API DeepSeek (obtenue sur [DeepSeek Platform](https://platform.deepseek.com))

## Démo Rapide

Pour voir une démonstration de l'application sans clé API :
```bash
python demo.py
```

## Installation

1. Clonez ce dépôt :
```bash
git clone https://github.com/stephanekmr/deepseek_ocr_test.git
cd deepseek_ocr_test
```

2. Installez les dépendances :
```bash
pip install -r requirements.txt
```

3. Configurez votre clé API :
```bash
cp .env.example .env
```
Éditez le fichier `.env` et remplacez `your_deepseek_api_key_here` par votre clé API DeepSeek.

## Utilisation

```bash
python deepseek_ocr.py <chemin_vers_image>
```

### Exemple

```bash
python deepseek_ocr.py sample_image.png
```

L'application affichera le texte extrait de l'image dans la console.

## Formats d'image supportés

- JPEG (.jpg, .jpeg)
- PNG (.png)
- GIF (.gif)
- WebP (.webp)

## Fonctionnalités

- ✅ Extraction de texte depuis des images
- ✅ Support de plusieurs formats d'image
- ✅ Gestion des erreurs
- ✅ Configuration via fichier .env

## Exemple de sortie

```
============================================================
DeepSeek OCR Test Application
============================================================

Processing image: sample_image.png
------------------------------------------------------------

Extracted Text:
============================================================
[Texte extrait de l'image]
============================================================

✓ OCR completed successfully!
```

## Licence

MIT
