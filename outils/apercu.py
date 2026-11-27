"""Génère un aperçu des cartes pour relecture sans Anki (formateurs).

Sorties : dist/apercu.html (navigateur, imprimable) et dist/apercu.pdf.
Usage : python outils/apercu.py [--filtre 05PR] [--sans-pdf]
"""
import argparse
import datetime
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from commun import MEDIA, RACINE, charger  # noqa: E402

CSS = """
body { font-family: Arial, Helvetica, sans-serif; font-size: 11pt; color: #1b1b1b;
       max-width: 50em; margin: 1.5em auto; padding: 0 1em; }
h1 { font-size: 18pt; margin-bottom: .2em; }
h2 { font-size: 14pt; margin-top: 1.6em; padding-bottom: .2em; border-bottom: 2px solid #c0392b; }
.consignes { background: #f4f6f8; border: 1px solid #ccd; padding: .5em .8em; font-size: 10pt; }
.carte { border: 1px solid #bbb; margin: .9em 0; padding: .5em .8em; page-break-inside: avoid; }
.entete { font-size: 9pt; color: #555; }
.entete b { color: #1b1b1b; }
.face { margin: .35em 0; padding: .35em .6em; border-left: 5px solid; }
.recto { background-color: #e8f1fb; border-color: #2f6db5; }
.verso { background-color: #eaf6ec; border-color: #2e8b57; }
.etiquette { font-size: 8pt; font-weight: bold; letter-spacing: .05em; color: #555; margin-bottom: .15em; }
.recto .etiquette { color: #2f6db5; }
.verso .etiquette { color: #2e8b57; }
.refs { font-size: 9pt; color: #333; background: #fbf3e4; padding: .2em .4em; }
.relecture { font-size: 9pt; color: #333; margin-top: .4em; border-top: 1px dashed #bbb; padding-top: .3em; }
.ligne { border-bottom: 1px dotted #999; height: 1.3em; }
.trou { background: #ffe08a; }
img.logi { width: 100%; border: 1px solid #ccc; }
"""

CONSIGNES = """<div class="consignes">
<b>Pour la relecture.</b> Chaque carte a deux faces : le <b>RECTO</b> (cadre bleu) est la question
que voit l'apprenant ; le <b>VERSO</b> (cadre vert) est la réponse attendue, affichée ensuite.
Au verso, les mots en <b>gras</b> sont ceux que l'apprenant doit ressortir pour valider la carte ;
la ligne en <i>italique</i> (« Pourquoi… ») aide à comprendre mais n'est pas exigée.
Vérifier pour chaque carte : fidélité au référentiel (aucun ajout, valeurs exactes), utilité pour le
secouriste, clarté de la question. Les <b>références</b> indiquent où vérifier dans les
Références techniques nationales PSE (RTN) ou les logigrammes.<br>
Niveau <b>essentiel</b> = automatismes à connaître pour l'examen et l'intervention ;
<b>approfondi</b> = compréhension, justifications, cas particuliers.
Pour signaler une remarque, noter l'<b>identifiant</b> de la carte (ex. 05PR01-003).
</div>"""


def trous(texte):
    return re.sub(r"\{\{c(\d+)::(.*?)(?:::(.*?))?\}\}", r'<span class="trou">\2</span>', texte)


def carte_html(c):
    niveau = c.niveau
    pse = str(c.pse).replace("complementaire", "complémentaire")
    maj = " · <b>modifié en 2026</b>" if "maj::2026" in c.tags else ""
    themes = ", ".join(t.split("::")[1] for t in c.tags if t.startswith("theme::"))
    if c.modele == "basique":
        q, r = c.champs["Recto"], c.champs["Verso"]
    else:
        q, r = trous(c.champs["Texte"]), c.champs["Extra"]
    refs = "<br>".join(html.escape(x) for x in c.references)
    marques = ""
    if "prio::vitale" in c.tags:
        marques += " · <b>prio vitale</b>"
    if "forme::situation" in c.tags:
        marques += " · mise en situation"
    return (f'<div class="carte"><div class="entete"><b>{c.id}</b> · niveau {niveau} · PSE {pse}{maj}'
            f'{marques} · thèmes : {themes}</div>'
            f'<div class="face recto"><div class="etiquette">RECTO — question</div>{q}</div>'
            f'<div class="face verso"><div class="etiquette">VERSO — réponse attendue</div>{r}</div>'
            f'<div class="refs">Références : {refs}</div>'
            f'<div class="relecture">☐ Conforme &nbsp;&nbsp; ☐ À corriger &nbsp;&nbsp; Remarque :'
            f'<div class="ligne"></div></div></div>')


def generer_html(cartes, images_absolues):
    date = datetime.date.today().strftime("%d/%m/%Y")
    version = (RACINE / "VERSION").read_text(encoding="utf-8").strip()
    parts = [f"<!doctype html><html lang=fr><meta charset=utf-8><title>Cartes PSE — relecture</title>"
             f"<style>{CSS}</style><body>",
             f"<h1>Cartes Anki PSE — document de relecture</h1>",
             f"<p>Version {version} · généré le {date} · {len(cartes)} cartes</p>", CONSIGNES]
    fichier = None
    for c in cartes:
        if c.fichier != fichier:
            fichier = c.fichier
            titre = c.references[0].split(" — ")
            parts.append(f"<h2>{html.escape(titre[0])} — {html.escape(titre[1])}</h2>")
            images = {m for x in cartes if x.fichier == fichier for m in x.medias}
            for img in sorted(images):
                src = (MEDIA / img).as_uri() if images_absolues else f"../media/{img}"
                parts.append(f'<img class="logi" src="{src}" alt="{html.escape(img)}">')
        parts.append(carte_html(c))
    parts.append("</body></html>")
    return "\n".join(parts)


def generer_pdf(document, sortie):
    import fitz  # PyMuPDF

    story = fitz.Story(html=document, archive=fitz.Archive(str(MEDIA)))
    writer = fitz.DocumentWriter(str(sortie))
    page = fitz.paper_rect("a4")
    zone = page + (40, 40, -40, -40)
    plus = True
    while plus:
        dev = writer.begin_page(page)
        plus, _ = story.place(zone)
        story.draw(dev)
        writer.end_page()
    writer.close()


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser()
    parser.add_argument("--filtre", default="", help="ne garder que les id qui commencent ainsi")
    parser.add_argument("--sans-pdf", action="store_true")
    args = parser.parse_args()
    cartes, erreurs = charger()
    if erreurs:
        sys.exit("Erreurs de validation : lancer validate.py")
    cartes = [c for c in cartes if c.id.startswith(args.filtre)]
    dist = RACINE / "dist"
    dist.mkdir(exist_ok=True)
    (dist / "apercu.html").write_text(generer_html(cartes, images_absolues=True), encoding="utf-8")
    print(dist / "apercu.html")
    if not args.sans_pdf:
        # pour le PDF, les images sont lues dans l'archive media/ par leur nom
        doc = generer_html(cartes, images_absolues=False).replace('src="../media/', 'src="')
        generer_pdf(doc, dist / "apercu.pdf")
        print(dist / "apercu.pdf")


if __name__ == "__main__":
    main()
