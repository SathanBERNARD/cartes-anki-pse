"""Tests de validate/build sur des cartes factices (tests/donnees/)."""
import json
import shutil
import sqlite3
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

from commun import charger  # noqa: E402

DONNEES = Path(__file__).resolve().parent / "donnees"
CARTES = DONNEES / "cartes"
IDS = DONNEES / "ids-publies.txt"


def lire_apkg(chemin, tmp_path):
    """Renvoie ({guid: (tags, champs)}, médias, [guid dans l'ordre de présentation])."""
    with zipfile.ZipFile(chemin) as z:
        z.extract("collection.anki2", tmp_path)
        medias = json.loads(z.read("media"))
    con = sqlite3.connect(str(tmp_path / "collection.anki2"))
    notes = {guid: (tags.split(), flds.split(""))
             for guid, tags, flds in con.execute("select guid, tags, flds from notes")}
    ordre = [g for (g,) in con.execute(
        "select n.guid from cards c join notes n on c.nid = n.id order by c.due, c.id")]
    con.close()
    (tmp_path / "collection.anki2").unlink()
    return notes, set(medias.values()), ordre


NOMS = ["PSE1-essentiel", "PSE2-essentiel", "PSE1-complet", "PSE2-complet"]


@pytest.fixture(scope="module")
def paquets(tmp_path_factory):
    sortie = tmp_path_factory.mktemp("dist")
    subprocess.run([sys.executable, str(RACINE / "build.py"), "--cartes", str(CARTES),
                    "--ids", str(IDS), "--sortie", str(sortie)], check=True)
    tmp = tmp_path_factory.mktemp("lecture")
    return {nom: lire_apkg(sortie / f"{nom}.apkg", tmp) for nom in NOMS}


def test_donnees_valides():
    cartes, erreurs = charger(CARTES, IDS)
    assert erreurs == []
    assert len(cartes) == 5


def test_contenu_des_quatre_paquets(paquets):
    tailles = {nom: len(paquets[nom][0]) for nom in NOMS}
    assert tailles == {"PSE1-essentiel": 2, "PSE2-essentiel": 3,
                       "PSE1-complet": 3, "PSE2-complet": 5}
    for nom in ("PSE1-essentiel", "PSE1-complet"):
        for tags, _ in paquets[nom][0].values():
            assert "PSE::1" in tags
    for nom in ("PSE1-essentiel", "PSE2-essentiel"):
        for tags, _ in paquets[nom][0].values():
            assert "niveau::essentiel" in tags and "PSE::complementaire" not in tags


@pytest.mark.parametrize("petit, grand", [
    ("PSE1-essentiel", "PSE2-essentiel"), ("PSE1-essentiel", "PSE1-complet"),
    ("PSE2-essentiel", "PSE2-complet"), ("PSE1-complet", "PSE2-complet"),
])
def test_sous_ensembles_meme_guid(paquets, petit, grand):
    """On passe d'un paquet à un plus grand sans perdre sa progression."""
    a, b = paquets[petit][0], paquets[grand][0]
    assert set(a) <= set(b)
    for guid in a:
        assert a[guid] == b[guid]


def test_guid_stable_entre_deux_builds(paquets, tmp_path):
    sortie = tmp_path / "dist2"
    subprocess.run([sys.executable, str(RACINE / "build.py"), "--cartes", str(CARTES),
                    "--ids", str(IDS), "--sortie", str(sortie)], check=True)
    notes, _, _ = lire_apkg(sortie / "PSE2-complet.apkg", tmp_path)
    assert set(notes) == set(paquets["PSE2-complet"][0])


def test_ordre_de_presentation(paquets):
    """05FT04, puis LOGI03 (placé après 05FT05 dans config.yaml), puis 08AC07."""
    notes, _, ordre = paquets["PSE2-complet"]
    fiches = [notes[g][1][2].split(" — ")[0] for g in ordre]
    assert fiches == ["05FT04", "05FT04", "LOGI 03", "LOGI 03", "08AC07"]


def test_tags_et_source(paquets):
    tout, medias, _ = paquets["PSE2-complet"]
    par_source = {flds[2]: tags for tags, flds in tout.values()}
    garrot = next(t for s, t in par_source.items() if "05FT04" in s and "p. 123" in s)
    assert {"PSE::1", "niveau::essentiel", "type::FT", "chapitre::05", "fiche::05FT04",
            "theme::hemorragie", "theme::materiel"} <= set(garrot)
    assert "maj::2026" not in garrot          # date 07-2026 non surlignée
    source = next(s for s in par_source if "p. 123" in s)
    assert "05PR01 — Hémorragies externes" in source and "LOGI 03 — Arrêter" in source
    trou = next(t for s, t in par_source.items() if "p. 124" in s)
    assert "maj::2026" in trou               # maj: true sur la carte
    logi_opt = next(t for t, f in tout.values() if "PSE::opt" in t)
    assert {"PSE::2", "type::LOGI", "logi::03", "maj::2026"} <= set(logi_opt)
    assert medias == {"LOGI03.png"}
    assert any("PSE::complementaire" in t for t, _ in tout.values())


def copie(tmp_path):
    dest = tmp_path / "cartes"
    shutil.copytree(str(CARTES), str(dest))
    return dest


def remplacer(fichier, avant, apres):
    texte = fichier.read_text(encoding="utf-8")
    assert avant in texte
    fichier.write_text(texte.replace(avant, apres), encoding="utf-8")


@pytest.mark.parametrize("avant, apres, attendu", [
    ("id: 05FT04-003", "id: 05FT04-001", "déjà utilisé"),
    ("page: 124", "page: 130", "hors de la fiche"),
    ("titre: Garrot", "titre: Garot", "ne correspond pas"),
    ("    maj: true", "    maj: true\n    verso_: x", "clé inconnue"),
    ("niveau: approfondi", "niveau: expert", "niveau doit valoir"),
    ("{{c1::trou}}", "trou", "{{c1::"),
    ("themes: [hemorragie, materiel]", "themes: [hemorragies]", "non déclaré"),
    ("id: 05FT04-003", "id: 05FT04-002", "retires"),
    ("id: 05FT04-001", "id: 05FT04-004", "a disparu"),
    ("refs: [05PR01, LOGI03]", "refs: [05ZZ01]", "invalide"),
    ("refs: [05PR01, LOGI03]", 'refs: ["05PR01 p. 140"]', "hors de la fiche"),
    ("refs: [05PR01, LOGI03]", "refs: [05PR99]", "absente du sommaire"),
])
def test_erreurs_detectees(tmp_path, avant, apres, attendu):
    dest = copie(tmp_path)
    remplacer(dest / "05-urgences-vitales" / "05FT04.yaml", avant, apres)
    _, erreurs = charger(dest, IDS)
    assert any(attendu in e for e in erreurs), erreurs
