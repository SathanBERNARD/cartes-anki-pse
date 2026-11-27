"""Vérifie les fichiers de cartes : schéma YAML, unicité et stabilité des id,
cohérence avec le sommaire du référentiel, tags obligatoires, source.

Usage : python validate.py [--cartes DOSSIER] [--ids FICHIER]
Code de retour 1 en cas d'erreur.
"""
import argparse
import collections
import re
import sys

from commun import CARTES, IDS_PUBLIES, charger

FAMILLES_OBLIGATOIRES = ("PSE::", "niveau::", "type::")
MAX_GRAS = 7  # ligne éditoriale § 3.5 : jusqu'à 6 ou 7 notions (pas des mots) ; le nombre de passages en gras n'en est qu'un indice


def controler_tags(cartes):
    erreurs = []
    for c in cartes:
        for famille in FAMILLES_OBLIGATOIRES:
            if not any(t.startswith(famille) for t in c.tags):
                erreurs.append(f"{c.fichier} : {c.id} : aucun tag {famille}…")
        if not any(t.startswith(("fiche::", "logi::")) for t in c.tags):
            erreurs.append(f"{c.fichier} : {c.id} : aucun tag fiche:: ou logi::")
        if not c.champs.get("Source"):
            erreurs.append(f"{c.fichier} : {c.id} : champ Source vide")
    return erreurs


def avertissements(cartes):
    """Points à vérifier, sans bloquer la validation."""
    messages = []
    for c in cartes:
        reponse = c.champs.get("Verso") or c.champs.get("Extra") or ""
        reponse = re.sub(r"<i>.*?</i>", "", reponse)  # « Pourquoi » non exigé
        if "forme::etapes" in c.tags:
            # carte d'étapes : on compte les étapes numérotées, pas le gras
            n = len(re.findall(r"(?:^|<br>)\d+\. ", reponse))
            if n > MAX_GRAS:
                messages.append(f"{c.fichier} : {c.id} : {n} étapes, "
                                f"découper la manœuvre en phases de {MAX_GRAS} étapes au plus")
            continue
        n = reponse.count("<b>")
        if n > MAX_GRAS:
            messages.append(f"{c.fichier} : {c.id} : {n} passages en gras, "
                            f"vérifier que la réponse ne dépasse pas {MAX_GRAS} notions")
    return messages


def main():
    parser = argparse.ArgumentParser(description="Valide les fichiers de cartes.")
    parser.add_argument("--cartes", default=CARTES)
    parser.add_argument("--ids", default=IDS_PUBLIES)
    args = parser.parse_args()

    cartes, erreurs = charger(args.cartes, args.ids)
    erreurs += controler_tags(cartes)

    for e in erreurs:
        print(f"ERREUR {e}")
    for a in avertissements(cartes):
        print(f"AVERTISSEMENT {a}")
    stats = collections.Counter(str(c.pse) for c in cartes)
    print(f"{len(cartes)} notes ({', '.join(f'PSE {k} : {v}' for k, v in sorted(stats.items()))})")
    if erreurs:
        print(f"{len(erreurs)} erreur(s)")
        sys.exit(1)
    print("OK")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
