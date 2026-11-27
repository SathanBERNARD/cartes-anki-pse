# Cartes Anki PSE1 / PSE2

Paquets [Anki](https://apps.ankiweb.net/) pour réviser le **PSE1** et le **PSE2** (Premiers Secours en Équipe), rédigés à partir des documents officiels de la DGSCGC :

- *Références techniques nationales PSE* (juillet 2026) ;
- *Logigrammes PSE* (juillet 2026).

Chaque carte indique sa source : code de la fiche ou du logigramme, titre et page. En cas de doute, le référentiel fait foi.

> **État du projet : en construction.** La structure et les scripts sont en cours de mise en place. Le premier chapitre publié sera celui des hémorragies.

---

## Quel fichier télécharger ?

Les paquets se téléchargent dans la page [Releases](../../releases) du dépôt.

| Fichier | Contenu | Pour qui |
|---|---|---|
| `PSE1.apkg` | cartes PSE1 uniquement | apprenants PSE1 |
| `PSE1-PSE2.apkg` | toutes les cartes (PSE1 + PSE2 + fiches complémentaires) | apprenants PSE2, ou PSE1 qui veulent aller plus loin |

Passer du PSE1 au PSE2 ne fait **rien perdre** : chaque carte garde le même identifiant dans les deux fichiers. Importez `PSE1-PSE2.apkg` par-dessus `PSE1.apkg` : vos révisions sont conservées et seules les nouvelles cartes s'ajoutent.

Il en va de même pour les mises à jour : réimporter une version corrigée met les cartes à jour sans toucher à l'historique de révision.

## Installation et import

### Anki sur ordinateur (Windows, macOS, Linux)
1. Installez Anki depuis <https://apps.ankiweb.net/>.
2. Double-cliquez sur le fichier `.apkg`, ou dans Anki : **Fichier › Importer…** puis choisissez le fichier.
3. Pour une mise à jour, gardez les options d'import par défaut (mise à jour des notes « si plus récente »).

### AnkiDroid (Android)
1. Installez AnkiDroid depuis le Play Store ou F-Droid.
2. Ouvrez le fichier `.apkg` depuis vos téléchargements (« Ouvrir avec AnkiDroid »), ou dans AnkiDroid : menu **⋮ › Importer**.

### AnkiMobile (iPhone, iPad)
1. Installez AnkiMobile depuis l'App Store (application payante).
2. Ouvrez le fichier `.apkg` depuis l'app Fichiers ou Safari et choisissez **Partager › AnkiMobile**.

### AnkiWeb (navigateur)
AnkiWeb ne peut pas importer de `.apkg`. Importez le fichier dans Anki ordinateur, AnkiDroid ou AnkiMobile, puis **synchronisez** : le paquet apparaît alors sur AnkiWeb et sur vos autres appareils.

## Organisation des cartes

```
PSE
├── 01 Attitude et comportement
├── 02 Protection et sécurité
├── …
├── 13 Formations
└── Logigrammes
```

Chaque carte porte des **tags**, qui servent à trier :

| Tag | Signification |
|---|---|
| `PSE::1`, `PSE::2` | niveau de formation |
| `PSE::complementaire` | fiche du référentiel sans pastille PSE① ni PSE② : contenu complémentaire, pas d'enseignement obligatoire (uniquement dans `PSE1-PSE2.apkg`) |
| `PSE::opt` | élément marqué « OPT » dans les logigrammes |
| `niveau::simple` | l'essentiel pour l'examen : signes, conduites à tenir, valeurs chiffrées |
| `niveau::avance` | en plus : causes, justifications, variantes, risques, cas particuliers |
| `type::AC`, `type::PR`, `type::FT`, `type::LOGI` | apport de connaissances, procédure, fiche technique, logigramme |
| `chapitre::05`, `fiche::05PR01`, `logi::03` | origine précise de la carte |
| `theme::hemorragie`, `theme::pediatrie`, … | thème transversal à plusieurs fiches et logigrammes |
| `maj::2026` | contenu nouveau ou modifié dans l'édition 2026 |

## Réviser une partie seulement : le paquet filtré

Un **paquet filtré** regroupe temporairement les cartes qui répondent à une recherche, sans les retirer de leur paquet d'origine.

### Sur ordinateur
1. **Outils › Créer un paquet filtré…** (touche `F`).
2. Dans **Rechercher**, tapez par exemple l'une des recherches ci-dessous.
3. Réglez la limite de cartes, puis **Construire**.

### Sur AnkiDroid
Écran des paquets › bouton **+** › **Créer un paquet filtré**, puis même recherche.

### Sur AnkiMobile
Écran des paquets › **+** (en bas) › **Filtered Deck**, puis même recherche.

### Exemples de recherches

| Je veux réviser… | Recherche |
|---|---|
| l'essentiel du PSE1 seulement | `deck:PSE tag:PSE::1 tag:niveau::simple` |
| tout ce qui concerne les hémorragies (fiches et logigrammes) | `tag:theme::hemorragie` |
| les nouveautés 2026 | `tag:maj::2026` |
| uniquement les logigrammes | `tag:type::LOGI` |
| une fiche précise | `tag:fiche::05PR01` |
| le PSE2 sans le PSE1 | `tag:PSE::2 -tag:PSE::1` |
| tout sauf les fiches complémentaires | `deck:PSE -tag:PSE::complementaire` |

Pour remettre les cartes dans leur paquet d'origine, supprimez le paquet filtré : **aucune révision n'est perdue**.

Astuce : pour ne jamais voir les cartes avancées, recherchez `tag:niveau::avance` dans le **Navigateur**, sélectionnez tout et faites **Cartes › Suspendre**.

---

## Contribuer

Vous avez trouvé une erreur, une valeur fausse, une formulation ambiguë ? Toute remontée est la bienvenue.

### Signaler une erreur (sans rien installer)
Ouvrez une [issue](../../issues) en précisant :
- le contenu de la carte, ou le **champ Source** affiché au verso (code de fiche et page) ;
- ce qui est faux, et ce que dit le référentiel (citez la page).

### Corriger ou ajouter des cartes
Les cartes ne sont pas écrites dans Anki : elles sont décrites dans des fichiers YAML, un par fiche, puis converties en `.apkg` par un script.

```
cartes/
├── 05-urgences-vitales/
│   └── 05PR01.yaml
└── logigrammes/
    └── LOGI03.yaml
config.yaml     sous-paquets, logigrammes, thèmes autorisés
sources/        PDF officiels + catalogue.yaml (fiches extraites du sommaire)
media/          images des logigrammes
build.py        génère dist/PSE1.apkg et dist/PSE1-PSE2.apkg
validate.py     vérifie les fichiers YAML
outils/         régénération du catalogue et des images
```

Le format détaillé d'un fichier de cartes est décrit dans [Docs/format-cartes.md](Docs/format-cartes.md).

1. Faites un fork du dépôt et créez une branche.
2. Installez les dépendances (Python 3.8 ou plus récent) :
   ```
   pip install -r requirements.txt
   ```
3. Modifiez ou ajoutez des cartes dans `cartes/`.
4. Vérifiez puis générez les paquets :
   ```
   python validate.py
   python build.py
   python -m pytest
   ```
5. Importez `dist/PSE1-PSE2.apkg` dans un profil Anki de test pour contrôler le rendu.
6. Ouvrez une pull request.

### Règles de rédaction
- **Fidélité au référentiel** : rien hors référentiel ; les valeurs chiffrées sont recopiées exactement.
- **Une idée par carte** : pas de liste de plus de 4 ou 5 éléments à réciter d'un coup. Découpez en textes à trous, un trou par carte.
- **Ne jamais modifier ni réutiliser l'`id`** d'une carte existante : c'est lui qui préserve la progression des apprenants. Pour une nouvelle carte, prenez le numéro suivant.
- Une divergence entre référentiel et logigrammes se signale dans `DIVERGENCES.md`. Le référentiel fait foi.
- Les changements notables vont dans `CHANGELOG.md`.

À chaque push, la CI GitHub valide les fichiers et génère les paquets. À chaque tag `v*`, elle crée une Release.

## Avertissement

Ces cartes sont un outil de révision. Elles ne remplacent ni la formation, ni les *Références techniques nationales*, qui seules font foi. Ce projet n'est pas affilié à la DGSCGC.
