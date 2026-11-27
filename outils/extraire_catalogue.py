"""Extrait le catalogue des fiches depuis le sommaire du référentiel (pages 3 à 8).

Pour chaque fiche : code, date, niveau PSE, titre, page, et si la date est
surlignée en jaune (fiche nouvelle ou modifiée intégralement).

Usage : python outils/extraire_catalogue.py
Écrit : sources/catalogue.yaml
"""
import re
import sys
from pathlib import Path

import fitz  # PyMuPDF
import yaml

RACINE = Path(__file__).resolve().parent.parent
PDF = RACINE / "sources" / "References-techniques-nationales-PSE_juillet-2026.pdf"
SORTIE = RACINE / "sources" / "catalogue.yaml"
PAGES_SOMMAIRE = range(3, 9)  # pages imprimées = pages PDF

LIGNE = re.compile(
    r"^\[(?P<code>\d{2}(?:AC|PR|FT)\d{2}) / (?P<date>\d{2}[-/]\d{4})\]\s*"
    r"(?:PSE(?P<pse>[①②]+))?\s*(?P<titre>.*?)\s*_*\s*(?P<page>\d+)$"
)
JAUNE = (1.0, 1.0, 0.0)


def lignes(page):
    """Regroupe les mots d'une page par ligne (même ordonnée)."""
    par_y = {}
    for x0, y0, x1, y1, mot, *_ in page.get_text("words"):
        par_y.setdefault(round(y1), []).append((x0, fitz.Rect(x0, y0, x1, y1), mot))
    for y in sorted(par_y):
        mots = sorted(par_y[y], key=lambda m: m[0])
        yield " ".join(m[2] for m in mots), mots


def main():
    doc = fitz.open(PDF)
    fiches = []
    for num in PAGES_SOMMAIRE:
        page = doc[num - 1]
        jaunes = [d["rect"] for d in page.get_drawings()
                  if d.get("fill") and tuple(round(c, 2) for c in d["fill"]) == JAUNE]
        for texte, mots in lignes(page):
            m = LIGNE.match(texte)
            if not m:
                continue
            # le mot de la date est le 3e : "[05PR01", "/", "07-2026]"
            rect_date = mots[2][1]
            surligne = any(j.intersects(rect_date) for j in jaunes)
            # « PSE①② » : fiche commune aux deux niveaux, rangée en PSE1
            # (elle entre alors aussi dans les paquets PSE2, qui incluent PSE1).
            marque = m["pse"] or ""
            pse = 1 if "①" in marque else 2 if "②" in marque else "complementaire"
            fiches.append({
                "code": m["code"],
                "date": m["date"].replace("/", "-"),
                "date_surlignee": surligne,
                "pse": pse,
                "titre": m["titre"].strip(),
                "page": int(m["page"]),
            })
    codes = [f["code"] for f in fiches]
    if len(codes) != len(set(codes)):
        sys.exit("Codes en double dans le sommaire : vérifier l'extraction")
    entete = ("# Généré par outils/extraire_catalogue.py depuis le sommaire du référentiel.\n"
              "# Ne pas modifier à la main : corriger le script et le relancer.\n")
    with open(SORTIE, "w", encoding="utf-8", newline="\n") as f:  # LF, comme dans le dépôt
        f.write(entete + yaml.safe_dump({"fiches": fiches}, allow_unicode=True,
                                        sort_keys=False))
    print(f"{len(fiches)} fiches -> {SORTIE.relative_to(RACINE)}")


if __name__ == "__main__":
    main()
