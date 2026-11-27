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
    with zipfile.ZipFile(chemin) as z:
        z.extract("collection.anki2", tmp_path)
        medias = json.loads(z.read("media"))
    con = sqlite3.connect(str(tmp_path / "collection.anki2"))
    notes = {guid: (tags.split(), flds.split("\x1f"))
             for guid, tags, flds in con.execute("select guid, tags, flds from notes")}
    con.close()
    (tmp_path / "collection.anki2").unlink()
    return notes, set(medias.values())


@pytest.fixture(scope="module")
def paquets(tmp_path_factory):
    sortie = tmp_path_factory.mktemp("dist")
    subprocess.run([sys.executable, str(RACINE / "build.py"), "--cartes", str(CARTES),
                    "--ids", str(IDS), "--sortie", str(sortie)], check=True)
    tmp = tmp_path_factory.mktemp("lecture")
    return (lire_apkg(sortie / "PSE1.apkg", tmp), lire_apkg(sortie / "PSE1-PSE2.apkg", tmp))


def test_donnees_valides():
    cartes, erreurs = charger(CARTES, IDS)
    assert erreurs == []
    assert len(cartes) == 5


def test_pse1_ne_contient_que_pse1(paquets):
    (pse1, _), (tout, _) = paquets
    assert len(pse1) == 3 and len(tout) == 5
    for tags, _ in pse1.values():
        assert "PSE::1" in tags


def test_meme_guid_dans_les_deux_paquets(paquets):
    (pse1, _), (tout, _) = paquets
    assert set(pse1) <= set(tout)
    for guid in pse1:
        assert pse1[guid] == tout[guid]


def test_guid_stable_entre_deux_builds(paquets, tmp_path):
    sortie = tmp_path / "dist2"
    subprocess.run([sys.executable, str(RACINE / "build.py"), "--cartes", str(CARTES),
                    "--ids", str(IDS), "--sortie", str(sortie)], check=True)
    notes, _ = lire_apkg(sortie / "PSE1-PSE2.apkg", tmp_path)
    assert set(notes) == set(paquets[1][0])


def test_tags_et_source(paquets):
    _, (tout, medias) = paquets
    par_source = {flds[2]: tags for tags, flds in tout.values()}
    garrot = next(t for s, t in par_source.items() if "05FT04" in s and "p. 123" in s)
    assert {"PSE::1", "niveau::simple", "type::FT", "chapitre::05", "fiche::05FT04",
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
    ("niveau: avance", "niveau: expert", "niveau doit valoir"),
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
