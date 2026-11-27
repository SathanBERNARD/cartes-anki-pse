"""Liste les passages surlignés en jaune d'une plage de pages du référentiel.

Sert à poser `maj: true` sur les cartes qui portent sur un passage modifié.
Usage : python outils/surlignages.py 116 125
"""
import sys
from pathlib import Path

import fitz  # PyMuPDF

PDF = Path(__file__).resolve().parent.parent / "sources" / "References-techniques-nationales-PSE_juillet-2026.pdf"


def est_jaune(couleur):
    r, v, b = couleur
    return r > 0.9 and v > 0.85 and b < 0.4


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    debut, fin = int(sys.argv[1]), int(sys.argv[2] if len(sys.argv) > 2 else sys.argv[1])
    doc = fitz.open(PDF)
    for num in range(debut, fin + 1):
        page = doc[num - 1]
        print(f"== p. {num}")
        for d in page.get_drawings():
            if d.get("fill") and est_jaune(d["fill"]):
                texte = " ".join(page.get_text(clip=d["rect"]).split())
                if texte:
                    print("  ", texte)


if __name__ == "__main__":
    main()
