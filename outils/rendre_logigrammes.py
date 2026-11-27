"""Rend chaque page de logigramme en PNG dans media/.

Pages 3 à 17 du PDF = LOGI 00 à LOGI 14. Le code est relu sur la page pour
éviter tout décalage.

Usage : python outils/rendre_logigrammes.py [--dpi 150]
Écrit : media/LOGI00.png ... media/LOGI14.png
"""
import argparse
import re
from pathlib import Path

import fitz  # PyMuPDF

RACINE = Path(__file__).resolve().parent.parent
PDF = RACINE / "sources" / "Logigrammes PSE.pdf"
MEDIA = RACINE / "media"
CODE = re.compile(r"\[LOGI / (\d{2}) / \d{2}-\d{4}\]")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dpi", type=int, default=150)
    args = parser.parse_args()
    MEDIA.mkdir(exist_ok=True)
    doc = fitz.open(PDF)
    for i, page in enumerate(doc, start=1):
        # le code doit être dans l'en-tête (10 % supérieurs de la page) :
        # la préface cite aussi des codes dans son texte
        entete = fitz.Rect(0, 0, page.rect.width, page.rect.height * 0.1)
        m = CODE.search(page.get_text(clip=entete))
        if not m:
            continue
        sortie = MEDIA / f"LOGI{m[1]}.png"
        page.get_pixmap(dpi=args.dpi).save(sortie)
        print(f"p.{i} -> {sortie.relative_to(RACINE)}")


if __name__ == "__main__":
    main()
