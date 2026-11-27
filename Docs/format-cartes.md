# Format des fichiers de cartes

Un fichier YAML par fiche du référentiel ou par logigramme :

- `cartes/<dossier du chapitre>/<code>.yaml`, par exemple `cartes/05-urgences-vitales/05PR01.yaml` ;
- `cartes/logigrammes/LOGInn.yaml`, par exemple `cartes/logigrammes/LOGI03.yaml`.

Les noms de dossiers sont définis dans [`config.yaml`](../config.yaml).

## Exemple

```yaml
code: 05FT04
titre: Garrot              # identique au sommaire (sources/catalogue.yaml)
page: 123                  # page de début de la fiche
date: 07-2026
pse: 1                     # 1 | 2 | complementaire  (identique au sommaire)
themes: [hemorragie, materiel]   # thèmes déclarés dans config.yaml
retires: []                # id de cartes supprimées : ne jamais les réutiliser
commentaire: notes internes, non exportées
cartes:
  - id: 05FT04-001         # <code>-NNN, définitif
    type: basique          # basique | trou
    niveau: essentiel      # essentiel | approfondi
    recto: Dans quel cas pose-t-on un garrot ?
    verso: |
      Réponse.
      Un retour à la ligne est conservé ; **gras** possible.
  - id: 05FT04-002
    type: trou
    niveau: approfondi
    page: 124              # facultatif : page précise dans la fiche
    texte: Le garrot se pose {{c1::…}}.
    extra: complément affiché au verso (facultatif)
```

## Champs d'une carte

| Clé | Obligatoire | Rôle |
|---|---|---|
| `id` | oui | `<code>-NNN`. Ne jamais le modifier ni le réutiliser : il détermine le GUID Anki. |
| `type` | oui | `basique` (recto/verso) ou `trou` (texte à trous Anki : `{{c1::…}}`, `{{c2::…}}`…, chaque trou devient une carte) |
| `niveau` | oui | `essentiel` ou `approfondi` |
| `recto`, `verso` | si basique | question, réponse |
| `texte`, `extra` | si trou | texte avec trous, complément facultatif |
| `page` | non | page précise, comprise dans la fiche (par défaut : la page de la fiche) |
| `pse` | non | remplace le niveau de la fiche. Sert surtout aux branches de logigramme marquées PSE2. |
| `opt` | non | `true` pour un élément marqué OPT dans un logigramme (tag `PSE::opt`) |
| `maj` | non | `true` si la carte porte sur un passage surligné en jaune (tag `maj::2026`) |
| `themes` | non | thèmes en plus de ceux de la fiche |
| `image` | non | fichier de `media/` affiché au verso (par défaut l'image du logigramme pour les LOGI) |
| `tags` | non | tags libres en plus, sans espace |
| `refs` | non | autres fiches ou logigrammes sur lesquels la carte s’appuie : `[05FT04, "05FT05 p. 125", LOGI03]`. Tous apparaissent dans le champ Source. |
| `commentaire` | non | note interne, non exportée |

## Tags générés automatiquement

| Tag | Règle |
|---|---|
| `PSE::1`, `PSE::2`, `PSE::complementaire` | `pse` de la carte, sinon celui de la fiche |
| `PSE::opt` | `opt: true` |
| `niveau::…` | `niveau` |
| `type::AC/PR/FT/LOGI` | code de la fiche |
| `chapitre::05`, `fiche::05FT04` | fiches du référentiel |
| `logi::03` | logigrammes |
| `theme::…` | `themes` de la fiche et de la carte |
| `prio::vitale`, `forme::situation`, `forme::etapes` | ajoutés à la main par la clé `tags` de la carte (voir la ligne éditoriale § 3.9, § 3.11 et § 3.13) |
| `maj::2026` | toutes les cartes d'une fiche dont la date est **surlignée** dans le sommaire (fiche nouvelle ou entièrement modifiée), toutes les cartes de logigramme (document nouveau), et les cartes avec `maj: true` |

## Contrôles de `validate.py`

- YAML lisible ; clés connues uniquement, ce qui détecte les fautes de frappe.
- Code, titre, page, date et niveau PSE identiques au sommaire, ou à `config.yaml` pour les logigrammes.
- Fichier rangé dans le bon dossier, sous le bon nom.
- `id` au bon format, unique dans tout le dépôt, absent de `retires`.
- Aucun `id` listé dans `ids-publies.txt` ne disparaît sans figurer dans `retires`.
- Page comprise dans la fiche, image présente dans `media/`, thèmes déclarés.
- Tags `PSE::`, `niveau::`, `type::`, `fiche::`/`logi::` et champ Source présents sur chaque carte.

## Ordre de présentation et paquets

- **Ordre** : les nouvelles cartes sont numérotées d'abord selon `ordre_debut` (`config.yaml` : LOGI 00 et les regards du bilan), puis dans l'ordre du référentiel. Un logigramme se place juste après la fiche indiquée par `apres` dans `config.yaml`, sinon à la fin. À l'intérieur d'un fichier, on garde l'ordre des cartes.
- **Paquets** (`PAQUETS` dans `build.py`) : `PSE1-essentiel`, `PSE2-essentiel`, `PSE1-complet`, `PSE2-complet`. Ce sont des sous-ensembles d'une même source : une carte a le même GUID partout.

## Publier une version

1. Mettre à jour `CHANGELOG.md` avec une section `## [x.y.z]`, et `VERSION`.
2. Lancer `python build.py --enregistrer-ids`, puis commiter `ids-publies.txt`.
3. Poser un tag `vx.y.z` et le pousser. La CI vérifie que le tag correspond à `VERSION`, puis crée la Release avec les deux `.apkg`.

## Outils

- `outils/extraire_catalogue.py` régénère `sources/catalogue.yaml` depuis le sommaire (code, date, date surlignée, niveau, titre, page).
- `outils/surlignages.py 116 125` liste les passages surlignés en jaune, pour savoir où mettre `maj: true`.
- `outils/apercu.py` génère `dist/apercu.html` et `dist/apercu.pdf` pour la relecture par des formateurs qui n’ont pas Anki : références, cases « conforme / à corriger » et ligne de remarque pour chaque carte.
- `outils/rendre_logigrammes.py` régénère `media/LOGI00.png` à `LOGI14.png` (150 dpi).
