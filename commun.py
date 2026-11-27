"""Chargement et contrôle des fichiers de cartes, partagé par validate.py et build.py.

Un fichier YAML décrit une fiche du référentiel (cartes/<chapitre>/<code>.yaml)
ou un logigramme (cartes/logigrammes/LOGInn.yaml). Voir Docs/format-cartes.md.
"""
import html
import re
from dataclasses import dataclass, field
from pathlib import Path

import yaml

RACINE = Path(__file__).resolve().parent
CARTES = RACINE / "cartes"
MEDIA = RACINE / "media"
CONFIG = RACINE / "config.yaml"
CATALOGUE = RACINE / "sources" / "catalogue.yaml"
IDS_PUBLIES = RACINE / "ids-publies.txt"

RE_CODE_FICHE = re.compile(r"^(\d{2})(AC|PR|FT)(\d{2})$")
RE_CODE_LOGI = re.compile(r"^LOGI(\d{2})$")
RE_TROU = re.compile(r"\{\{c\d+::")
NIVEAUX = ("essentiel", "approfondi")
TYPES_CARTE = ("basique", "trou")
PSE_VALEURS = (1, 2, "complementaire")

CLES_FICHE = {"code", "titre", "page", "date", "pse", "themes", "image",
              "retires", "cartes", "commentaire"}
CLES_FICHE_REQUISES = {"code", "titre", "page", "date", "pse", "cartes"}
CLES_CARTE = {"id", "type", "niveau", "recto", "verso", "texte", "extra", "page",
              "image", "pse", "opt", "maj", "themes", "tags", "refs", "commentaire"}
RE_REF = re.compile(r"^(\d{2}(?:AC|PR|FT)\d{2}|LOGI\d{2})(?:\s+p\.\s*(\d+))?$")


@dataclass
class Carte:
    id: str
    modele: str            # "basique" | "trou"
    champs: dict           # nom du champ Anki -> HTML
    tags: list
    paquet: str
    pse: object            # 1 | 2 | "complementaire"
    niveau: str = ""       # "essentiel" | "approfondi"
    medias: set = field(default_factory=set)
    fichier: str = ""
    references: list = field(default_factory=list)  # textes « code — titre — doc, p. N »


def lire_yaml(chemin):
    with open(chemin, encoding="utf-8") as f:
        return yaml.safe_load(f)


def charger_config():
    return lire_yaml(CONFIG)


def charger_catalogue():
    """code -> fiche du sommaire, avec la dernière page de la fiche."""
    fiches = lire_yaml(CATALOGUE)["fiches"]
    par_code = {}
    for i, f in enumerate(fiches):
        suivante = fiches[i + 1]["page"] if i + 1 < len(fiches) else f["page"] + 10
        par_code[f["code"]] = dict(f, page_fin=max(f["page"], suivante - 1), ordre=i)
    return par_code


def en_html(texte):
    """Texte YAML -> HTML : **gras**, retours à la ligne. Le HTML brut est conservé."""
    if texte is None:
        return ""
    texte = str(texte).strip()
    # « < 60 » : un chevron qui n'ouvre pas une balise est échappé
    texte = re.sub(r"<(?![a-zA-Z/!])", "&lt;", texte)
    texte = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", texte)
    return texte.replace("\n", "<br>")


def balise_image(nom):
    return f'<img src="{html.escape(nom)}">' if nom else ""


def reference(code, page, config, catalogue):
    """Texte de référence d'une fiche ou d'un logigramme, et erreur éventuelle."""
    m_logi = RE_CODE_LOGI.match(code)
    if m_logi:
        ref = config["logigrammes"].get(m_logi[1])
        if ref is None:
            return None, f"référence {code} inconnue"
        page = page or ref["page"]
        if page != ref["page"]:
            return None, f"référence {code} : page {page} différente de p. {ref['page']}"
        return f"LOGI {m_logi[1]} — {ref['titre']} — {config['logigrammes_source']}, p. {page}", None
    ref = catalogue.get(code)
    if ref is None:
        return None, f"référence {code} absente du sommaire"
    page = page or ref["page"]
    if not ref["page"] <= page <= ref["page_fin"]:
        return None, f"référence {code} : page {page} hors de la fiche (p. {ref['page']} à {ref['page_fin']})"
    return f"{code} — {ref['titre']} — {config['referentiel']}, p. {page}", None


def ids_publies(fichier=IDS_PUBLIES):
    if not Path(fichier).exists():
        return set()
    lignes = Path(fichier).read_text(encoding="utf-8").splitlines()
    return {l.strip() for l in lignes if l.strip() and not l.startswith("#")}


def charger(dossier=CARTES, fichier_ids=IDS_PUBLIES):
    """Lit et contrôle toutes les cartes. Renvoie (cartes, erreurs)."""
    config = charger_config()
    catalogue = charger_catalogue()
    erreurs = []
    cartes = []
    vus = {}           # id -> fichier
    retires = set()
    fichiers = sorted(Path(dossier).rglob("*.yaml"))

    debut = [str(x) for x in config.get("ordre_debut") or []]

    def cle_ordre(code):
        """Ordre de présentation des nouvelles cartes : d'abord config.ordre_debut,
        puis l'ordre du référentiel ; un logigramme se place après la fiche
        indiquée par « apres » dans config.yaml, sinon à la fin."""
        if code in debut:
            return (0, debut.index(code), 0)
        if code in catalogue:
            return (1, catalogue[code]["ordre"], 0)
        m = RE_CODE_LOGI.match(code)
        if m:
            apres = (config["logigrammes"].get(m[1]) or {}).get("apres")
            if apres and apres != code:
                k = cle_ordre(str(apres))
                return (k[0], k[1], 1)
            return (2, int(m[1]), 0)
        return (3, 0, 0)

    def ordre(chemin):
        return cle_ordre(chemin.stem)

    for chemin in sorted(fichiers, key=ordre):
        rel = chemin.relative_to(dossier).as_posix()

        def err(msg, rel=rel):
            erreurs.append(f"{rel} : {msg}")

        try:
            data = lire_yaml(chemin)
        except yaml.YAMLError as e:
            err(f"YAML invalide : {e}")
            continue
        if not isinstance(data, dict):
            err("le fichier doit contenir un dictionnaire")
            continue
        for cle in sorted(set(data) - CLES_FICHE):
            err(f"clé inconnue « {cle} »")
        for cle in sorted(CLES_FICHE_REQUISES - set(data)):
            err(f"clé obligatoire manquante « {cle} »")
        if CLES_FICHE_REQUISES - set(data):
            continue

        code = str(data["code"])
        if chemin.stem != code:
            err(f"le nom du fichier doit être {code}.yaml")
        m_fiche, m_logi = RE_CODE_FICHE.match(code), RE_CODE_LOGI.match(code)

        if m_fiche:
            ref = catalogue.get(code)
            if ref is None:
                err(f"code {code} absent du sommaire (sources/catalogue.yaml)")
                continue
            chap = m_fiche[1]
            dossier_attendu = config["chapitres"][chap]["dossier"]
            if chemin.parent.name != dossier_attendu:
                err(f"doit être dans cartes/{dossier_attendu}/")
            attendu = {k: ref[k] for k in ("titre", "page", "date", "pse")}
            type_fiche = m_fiche[2]
            paquet = f"{config['paquet_racine']}::{chap} {config['chapitres'][chap]['nom']}"
            tags_fiche = [f"type::{type_fiche}", f"chapitre::{chap}", f"fiche::{code}"]
            refonte = ref["date_surlignee"]
            pages = (ref["page"], ref["page_fin"])
            source_doc, code_lisible = config["referentiel"], code
        elif m_logi:
            num = m_logi[1]
            ref = config["logigrammes"].get(num)
            if ref is None:
                err(f"logigramme {num} absent de config.yaml")
                continue
            if chemin.parent.name != "logigrammes":
                err("doit être dans cartes/logigrammes/")
            attendu = {"titre": ref["titre"], "page": ref["page"], "date": "07-2026"}
            type_fiche = "LOGI"
            paquet = config["paquet_logigrammes"]
            tags_fiche = ["type::LOGI", f"logi::{num}"]
            refonte = True  # les logigrammes sont un document nouveau en 2026
            pages = (ref["page"], ref["page"])
            source_doc, code_lisible = config["logigrammes_source"], f"LOGI {num}"
            data.setdefault("image", f"{code}.png")
        else:
            err(f"code « {code} » invalide (attendu CCTTnn ou LOGInn)")
            continue

        for k, v in attendu.items():
            if str(data[k]).replace("’", "'") != str(v).replace("’", "'"):
                err(f"{k} = « {data[k]} » ne correspond pas à la source (« {v} »)")
        if data["pse"] not in PSE_VALEURS:
            err(f"pse doit valoir 1, 2 ou complementaire (et non « {data['pse']} »)")

        themes_fiche = data.get("themes") or []
        for t in themes_fiche:
            if t not in config["themes"]:
                err(f"thème « {t} » non déclaré dans config.yaml")
        retires_fiche = data.get("retires") or []
        retires.update(retires_fiche)

        if not isinstance(data["cartes"], list):
            err("« cartes » doit être une liste")
            continue

        for i, c in enumerate(data["cartes"], start=1):
            if not isinstance(c, dict) or "id" not in c:
                err(f"carte n°{i} : « id » manquant")
                continue
            cid = str(c["id"])

            def errc(msg, cid=cid):
                err(f"{cid} : {msg}")

            for cle in sorted(set(c) - CLES_CARTE):
                errc(f"clé inconnue « {cle} »")
            if not re.fullmatch(rf"{code}-\d{{3}}", cid):
                errc(f"id invalide (attendu {code}-NNN)")
            if cid in vus:
                errc(f"id déjà utilisé dans {vus[cid]}")
            vus[cid] = rel
            if cid in retires_fiche:
                errc("id déclaré dans « retires » mais encore utilisé")

            modele = c.get("type")
            if modele not in TYPES_CARTE:
                errc(f"type doit valoir {' ou '.join(TYPES_CARTE)}")
                continue
            if c.get("niveau") not in NIVEAUX:
                errc(f"niveau doit valoir {' ou '.join(NIVEAUX)}")
            if modele == "basique":
                if not c.get("recto") or not c.get("verso"):
                    errc("une carte basique demande « recto » et « verso »")
                if "texte" in c or "extra" in c:
                    errc("« texte »/« extra » sont réservés aux cartes trou")
            else:
                if not c.get("texte") or not RE_TROU.search(str(c["texte"])):
                    errc("une carte trou demande un « texte » contenant {{c1::…}}")
                if "recto" in c or "verso" in c:
                    errc("« recto »/« verso » sont réservés aux cartes basiques")

            pse = c.get("pse", data["pse"])
            if pse not in PSE_VALEURS:
                errc(f"pse doit valoir 1, 2 ou complementaire (et non « {pse} »)")
            page = c.get("page", data["page"])
            if not isinstance(page, int) or not pages[0] <= page <= pages[1]:
                errc(f"page {page} hors de la fiche (p. {pages[0]} à {pages[1]})")

            image = c.get("image", data.get("image"))
            medias = set()
            if image:
                if not (MEDIA / image).exists():
                    errc(f"image media/{image} introuvable")
                medias.add(image)

            themes = list(dict.fromkeys(themes_fiche + (c.get("themes") or [])))
            for t in c.get("themes") or []:
                if t not in config["themes"]:
                    errc(f"thème « {t} » non déclaré dans config.yaml")

            tags = [f"PSE::{pse}", f"niveau::{c.get('niveau')}"] + tags_fiche
            tags += [f"theme::{t}" for t in themes]
            if c.get("opt"):
                tags.append("PSE::opt")
            if refonte or c.get("maj"):
                tags.append("maj::2026")
            for t in c.get("tags") or []:
                if " " in str(t):
                    errc(f"tag « {t} » : pas d'espace dans un tag")
                tags.append(str(t))

            references = [f"{code_lisible} — {data['titre']} — {source_doc}, p. {page}"]
            for r in c.get("refs") or []:
                m = RE_REF.match(str(r).strip())
                if not m:
                    errc(f"référence « {r} » invalide (attendu « 05FT04 » ou « 05FT04 p. 124 »)")
                    continue
                texte, erreur = reference(m[1], int(m[2]) if m[2] else None, config, catalogue)
                if erreur:
                    errc(erreur)
                elif texte not in references:
                    references.append(texte)
            source = "<br>".join(html.escape(r) for r in references)
            source += f"<br>Carte {cid}"
            if modele == "basique":
                champs = {"Recto": en_html(c["recto"]), "Verso": en_html(c["verso"])}
            else:
                champs = {"Texte": en_html(c["texte"]), "Extra": en_html(c.get("extra"))}
            champs["Source"] = source
            champs["Image"] = balise_image(image)

            cartes.append(Carte(id=cid, modele=modele, champs=champs,
                                tags=list(dict.fromkeys(tags)), paquet=paquet,
                                pse=pse, niveau=c.get("niveau"), medias=medias, fichier=rel,
                                references=references))

    # Un id publié ne doit jamais disparaître sans être déclaré retiré
    for cid in sorted(ids_publies(fichier_ids) - set(vus) - retires):
        erreurs.append(f"ids-publies.txt : {cid} a disparu sans être déclaré dans « retires »")

    return cartes, erreurs
