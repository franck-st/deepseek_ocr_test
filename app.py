import os
from pathlib import Path

# On garde les fichiers temporaires hors du dépôt et de %TEMP%.
DOSSIER_TEMP = Path("E:/BROUILLON_AGENTS/vibe/tmp/gradio")
DOSSIER_TEMP.mkdir(parents=True, exist_ok=True)
os.environ["GRADIO_TEMP_DIR"] = str(DOSSIER_TEMP)
os.environ["TEMP"] = str(DOSSIER_TEMP)
os.environ["TMP"] = str(DOSSIER_TEMP)

import gradio as gr

from boites import DEMANDE, dessiner_boites, lire_boites
from ocr import lire_image


def lire(chemin, avec_boites):
    if chemin is None:
        return "", None
    texte, duree = lire_image(chemin)
    message = f"{texte}\n\nTemps OCR : {duree:.1f} s"
    image_annotee = None

    # On ne lance le grounding que lorsque les boîtes sont demandées.
    if avec_boites:
        grounding, duree_boites = lire_image(chemin, DEMANDE)
        image_annotee = dessiner_boites(chemin, lire_boites(grounding))
        message += f" + boîtes : {duree_boites:.1f} s"
    return message, image_annotee


interface = gr.Interface(
    fn=lire,
    inputs=[
        gr.Image(type="filepath", label="Image à lire"),
        gr.Checkbox(label="Afficher les boîtes", value=False),
    ],
    outputs=[
        gr.Textbox(label="Texte lu", lines=12),
        gr.Image(label="Boîtes détectées", interactive=False),
    ],
    title="DeepSeek-OCR, image par image",
    description="Modèle local, temps mesuré pour chaque appel",
    analytics_enabled=False,
    flagging_mode="never",
    submit_btn="Lire",
    clear_btn="Effacer",
    show_progress="minimal",
)


if __name__ == "__main__":
    theme = gr.themes.Base(primary_hue="red", secondary_hue="slate", neutral_hue="zinc")
    # On assombrit le rouge pour garder un texte blanc lisible.
    theme.set(
        button_primary_background_fill="*primary_600",
        button_primary_background_fill_hover="*primary_700",
    )
    head = "<style>footer { display: none !important; }</style>"
    css = """
    .gradio-container { min-width: 0 !important; }
    .gradio-container > div { min-width: 0 !important; }
    h1 {
      font-size: clamp(24px, 4vw, 36px) !important;
      white-space: normal !important;
    }
    button { min-width: 0 !important; }
    @media (max-width: 768px) {
      .gradio-container { max-width: 100% !important; padding: 16px !important; }
    }
    """
    interface.launch(
        share=False,
        enable_monitoring=False,
        theme=theme,
        css=css,
        head=head,
    )
