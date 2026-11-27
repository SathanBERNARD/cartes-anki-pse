"""Génère les quatre paquets de dist/ à partir de cartes/ (voir PAQUETS).

Usage : python build.py [--cartes DOSSIER] [--sortie DOSSIER] [--enregistrer-ids]

--enregistrer-ids ajoute à ids-publies.txt les id des cartes générées : à faire
avant chaque release, pour que validate.py détecte ensuite tout id qui disparaît.

IMPORTANT : les identifiants de modèles, le préfixe des GUID et la règle de calcul
des id de paquets ne doivent JAMAIS changer, sinon les réimportations créeraient
des doublons au lieu de mettre à jour les cartes des apprenants.
"""
import argparse
import hashlib
import sys
from pathlib import Path

import genanki

from commun import CARTES, IDS_PUBLIES, MEDIA, RACINE, charger, charger_config, ids_publies
from validate import controler_tags

# --- Constantes figées (voir docstring) -------------------------------------
ID_MODELE_BASIQUE = 1764230401
ID_MODELE_TROU = 1764230402
PREFIXE_GUID = "cartes-anki-pse"
# ---------------------------------------------------------------------------

DEPOT = "https://github.com/SathanBERNARD/cartes-anki-pse"

# Les paquets sont des sous-ensembles d'une même source : une carte a le même
# GUID partout, on passe de l'un à l'autre sans perdre sa progression.
PAQUETS = [
    ("PSE1-essentiel.apkg", "PSE1 — essentiel (nouvel apprenant)",
     lambda c: c.pse == 1 and c.niveau == "essentiel"),
    ("PSE2-essentiel.apkg", "PSE1 et PSE2 — essentiel (nouvel apprenant)",
     lambda c: c.pse in (1, 2) and c.niveau == "essentiel"),
    ("PSE1-complet.apkg", "PSE1 — complet (entretien des connaissances)",
     lambda c: c.pse == 1),
    ("PSE2-complet.apkg", "PSE1, PSE2 et fiches complémentaires — complet (entretien des connaissances)",
     lambda c: True),
]

CSS = """
.card {
  font-family: -apple-system, "Segoe UI", Roboto, Arial, sans-serif;
  font-size: 20px;
  line-height: 1.45;
  text-align: left;
  color: #1b1b1b;
  background: #fff;
  max-width: 42em;
  margin: 0 auto;
  padding: 0.6em;
}
.nightMode .card, .night_mode .card { color: #e8e8e8; background: #1e1e1e; }
.recto { font-weight: 600; }
.verso, .extra { margin-top: 0.6em; }
.cloze { font-weight: 700; color: #c0392b; }
.nightMode .cloze, .night_mode .cloze { color: #ff8a7a; }
.image img { max-width: 100%; height: auto; margin-top: 0.8em; border-radius: 4px; }
.source {
  margin-top: 1.2em;
  padding-top: 0.4em;
  border-top: 1px solid #ccc;
  font-size: 0.7em;
  color: #777;
}
hr#answer { border: none; border-top: 2px solid #c0392b; margin: 0.8em 0; }
ul, ol { padding-left: 1.3em; margin: 0.3em 0; }
"""

MODELE_BASIQUE = genanki.Model(
    ID_MODELE_BASIQUE,
    "PSE Basique",
    fields=[{"name": "Recto"}, {"name": "Verso"}, {"name": "Source"}, {"name": "Image"}],
    templates=[{
        "name": "Carte",
        "qfmt": '<div class="recto">{{Recto}}</div>',
        "afmt": ('<div class="recto">{{Recto}}</div><hr id="answer">'
                 '<div class="verso">{{Verso}}</div>'
                 '{{#Image}}<div class="image">{{Image}}</div>{{/Image}}'
                 '<div class="source">{{Source}}</div>'),
    }],
    css=CSS,
)

MODELE_TROU = genanki.Model(
    ID_MODELE_TROU,
    "PSE Trou",
    fields=[{"name": "Texte"}, {"name": "Extra"}, {"name": "Source"}, {"name": "Image"}],
    templates=[{
        "name": "Trou",
        "qfmt": "{{cloze:Texte}}",
        "afmt": ('{{cloze:Texte}}'
                 '{{#Extra}}<div class="extra">{{Extra}}</div>{{/Extra}}'
                 '{{#Image}}<div class="image">{{Image}}</div>{{/Image}}'
                 '<div class="source">{{Source}}</div>'),
    }],
    css=CSS,
    model_type=genanki.Model.CLOZE,
)


def id_paquet(nom):
    """Id de paquet stable, dérivé du nom complet."""
    return int(hashlib.sha1(nom.encode("utf-8")).hexdigest()[:12], 16)


def construire(cartes, fichier, intitule, version, config):
    racine = config["paquet_racine"]
    paquets = {racine: genanki.Deck(id_paquet(racine), racine, description=(
        f"<b>{intitule}</b> — version {version}<br>"
        f"D'après les {config['referentiel']} et les {config['logigrammes_source']} "
        f"(DGSCGC). Le référentiel fait foi.<br>"
        f"Une carte est réussie si vous citez <b>tous les mots en gras</b> de la réponse.<br>"
        f"Ces cartes complètent la formation pratique, elles ne la remplacent pas.<br>"
        f'Sources et corrections : <a href="{DEPOT}">{DEPOT}</a>'))}
    medias = set()
    for position, c in enumerate(cartes):
        if c.paquet not in paquets:
            paquets[c.paquet] = genanki.Deck(id_paquet(c.paquet), c.paquet)
        modele = MODELE_BASIQUE if c.modele == "basique" else MODELE_TROU
        champs = [c.champs[f["name"]] for f in modele.fields]
        paquets[c.paquet].add_note(genanki.Note(
            model=modele, fields=champs, tags=c.tags,
            guid=genanki.guid_for(PREFIXE_GUID, c.id),
            due=position))  # ordre de présentation des nouvelles cartes
        medias |= c.medias
    paquet = genanki.Package(list(paquets.values()))
    paquet.media_files = [str(MEDIA / m) for m in sorted(medias)]
    paquet.write_to_file(str(fichier))
    print(f"{fichier} : {len(cartes)} notes, {len(medias)} image(s)")


def notes_de_version(version):
    """Section « ## [version] » du CHANGELOG, utilisée comme texte de la Release."""
    lignes = (RACINE / "CHANGELOG.md").read_text(encoding="utf-8").splitlines()
    section, dedans = [], False
    for ligne in lignes:
        if ligne.startswith("## "):
            dedans = ligne.startswith(f"## [{version}]")
            continue
        if dedans:
            section.append(ligne)
    corps = "\n".join(section).strip() or "Voir CHANGELOG.md."
    return (f"{corps}\n\n**Quel fichier ?** Nouvel apprenant : `PSE1-essentiel.apkg` ou "
            f"`PSE2-essentiel.apkg`. Secouriste déjà formé : `PSE1-complet.apkg` ou "
            f"`PSE2-complet.apkg`. Voir le README.\n")


def main():
    parser = argparse.ArgumentParser(description="Génère les paquets Anki.")
    parser.add_argument("--cartes", default=CARTES)
    parser.add_argument("--sortie", default=RACINE / "dist")
    parser.add_argument("--ids", default=IDS_PUBLIES)
    parser.add_argument("--enregistrer-ids", action="store_true")
    args = parser.parse_args()

    cartes, erreurs = charger(args.cartes, args.ids)
    erreurs += controler_tags(cartes)
    if erreurs:
        for e in erreurs:
            print(f"ERREUR {e}")
        sys.exit("Build annulé : lancer validate.py et corriger les erreurs.")

    config = charger_config()
    version = (RACINE / "VERSION").read_text(encoding="utf-8").strip()
    sortie = Path(args.sortie)
    sortie.mkdir(parents=True, exist_ok=True)
    for nom, intitule, garder in PAQUETS:
        construire([c for c in cartes if garder(c)], sortie / nom,
                   f"Cartes {intitule}", version, config)

    (sortie / "notes-de-version.md").write_text(notes_de_version(version), encoding="utf-8")

    if args.enregistrer_ids:
        nouveaux = sorted({c.id for c in cartes} - ids_publies(args.ids))
        with open(args.ids, "a", encoding="utf-8") as f:
            for cid in nouveaux:
                f.write(cid + "\n")
        print(f"{len(nouveaux)} id ajouté(s) à {Path(args.ids).name}")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
