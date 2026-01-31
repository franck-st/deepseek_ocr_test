import os
from pathlib import Path

# On garde les fichiers temporaires hors du dépôt et de %TEMP%.
DOSSIER_TEMP = Path("E:/BROUILLON_AGENTS/vibe/tmp/gradio")
DOSSIER_TEMP.mkdir(parents=True, exist_ok=True)
os.environ["GRADIO_TEMP_DIR"] = str(DOSSIER_TEMP)
os.environ["TEMP"] = str(DOSSIER_TEMP)
os.environ["TMP"] = str(DOSSIER_TEMP)

import gradio as gr

from ocr import lire_image


def lire(chemin):
    if chemin is None:
        return ""
    texte, duree = lire_image(chemin)
    return f"{texte}\n\nTemps : {duree:.1f} s"


interface = gr.Interface(
    fn=lire,
    inputs=gr.Image(type="filepath", label="Image à lire"),
    outputs=gr.Textbox(label="Texte lu", lines=12),
    title="DeepSeek-OCR local",
    description="Choisis une image, puis lance la lecture sur cette machine.",
    analytics_enabled=False,
    flagging_mode="never",
    submit_btn="Lire",
    clear_btn="Effacer",
)


if __name__ == "__main__":
    interface.launch(share=False, enable_monitoring=False)
