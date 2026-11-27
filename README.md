# Cartes Anki PSE1 / PSE2

> ## 🚧 Travail en cours (WIP)
> **Ce projet est en construction : aucun paquet n'est encore prêt à être utilisé pour réviser.** Seul un chapitre test (les hémorragies) est rédigé. Il est en cours de relecture par des formateurs. Les cartes, leur organisation et ce README peuvent encore changer.

Paquets [Anki](https://apps.ankiweb.net/) pour réviser le **PSE1** et le **PSE2** (Premiers Secours en Équipe), rédigés à partir des documents officiels de la DGSCGC :

- *Références techniques nationales PSE* (juillet 2026) ;
- *Logigrammes PSE* (juillet 2026).

Chaque carte indique sa source : code de la fiche ou du logigramme, titre et page. En cas de doute, le référentiel fait foi.

## À quoi servent ces cartes, et à quoi elles ne servent pas

Une bonne prise en charge demande de **reconnaître** la situation, de **décider**, d'**exécuter** les gestes et de **travailler en équipe**. Ces cartes n'entraînent que la première partie : les connaissances qui permettent de reconnaître une situation et de choisir la bonne conduite à tenir, au bon moment.

Elles **complètent** la formation pratique, les mises en situation et la formation continue. Elles **ne les remplacent pas**. Réussir ses cartes ne veut pas dire savoir faire le geste : un garrot, une compression ou une PLS s'apprennent et s'entretiennent les mains dessus, avec un formateur.

C'est pourquoi les cartes retiennent ce qui sert à **décider** ou à bien **exécuter un point clé** d'un geste, et non tout le contenu des fiches.

---

## Quel fichier télécharger ?

Les paquets se téléchargent dans la page [Releases](../../releases) du dépôt.

Choisissez selon votre situation :

| Fichier | Contenu | Pour qui |
|---|---|---|
| `PSE1-essentiel.apkg` | PSE1, niveau **essentiel** | **nouvel apprenant PSE1**, en formation ou juste après |
| `PSE2-essentiel.apkg` | PSE1 + PSE2, niveau **essentiel** | **nouvel apprenant PSE2** |
| `PSE1-complet.apkg` | PSE1, niveaux essentiel et approfondi | **secouriste PSE1 déjà formé** qui entretient ses connaissances sur le long terme |
| `PSE2-complet.apkg` | PSE1 + PSE2 + fiches complémentaires, tous niveaux | **secouriste PSE2 déjà formé**, formateurs |

Le niveau **essentiel** regroupe les automatismes : reconnaître une situation, conduites à tenir, gestes, valeurs chiffrées, interdits. Le niveau **approfondi** ajoute la compréhension : mécanismes, justifications détaillées, cas particuliers.

Vous changez de situation ? Vous pouvez **passer à un autre paquet sans rien perdre** : voir [Passer d'un paquet à un autre](#passer-dun-paquet-à-un-autre).

## Jamais utilisé Anki ? Les bases

**Anki** est une application gratuite de cartes de révision, sauf sur iPhone où elle est payante. Chaque carte pose une question. Anki vous la remontre **juste avant que vous ne l'oubliiez** : souvent au début, puis de plus en plus rarement. C'est la **répétition espacée**. Quelques minutes par jour suffisent pour retenir durablement.

**Une révision, pas à pas :**
1. Ouvrez le paquet **PSE** et appuyez sur **Étudier**.
2. Lisez la question et **répondez dans votre tête**, ou à voix haute, *avant* de regarder la réponse. C'est l'effort de se souvenir qui fait retenir.
3. Appuyez sur **Afficher la réponse** et comparez.
4. Notez-vous honnêtement :
   - **À revoir** : vous avez oublié au moins un mot en gras. La carte revient dans quelques minutes.
   - **Difficile** : réussi, mais avec beaucoup d'hésitation.
   - **Correct** : réussi. C'est le bouton le plus utilisé.
   - **Facile** : réussi sans aucun effort. La carte reviendra beaucoup plus tard.

**Les trois compteurs** en face de chaque paquet indiquent :
- en bleu, les **nouvelles** cartes du jour ;
- en rouge, les cartes **en cours d'apprentissage** ;
- en vert, les cartes **à revoir** aujourd'hui.

Quand les trois sont à zéro, vous avez fini pour la journée.

**Réviser sur plusieurs appareils** (téléphone et ordinateur) : créez un compte gratuit sur [AnkiWeb](https://ankiweb.net), puis appuyez sur **Synchroniser** dans chaque application. Vos progrès vous suivent d'un appareil à l'autre.

## Comment réviser

- **Une carte est réussie si vous citez tous les mots en gras de la réponse.** Si vous en oubliez un, répondez « À revoir ». La ligne « Pourquoi : … », quand elle est présente, aide à comprendre mais n'est pas exigée.
- **Ordre des nouvelles cartes.** Les cartes sont numérotées dans l'ordre du déroulé d'une intervention : d'abord le processus général et les regards du bilan, puis l'ordre du référentiel, chaque logigramme juste après les fiches qui s'y rapportent. Par défaut, Anki présente les nouvelles cartes sous-paquet par sous-paquet. Pour suivre l'ordre prévu, ouvrez les **options du paquet `PSE`** (roue dentée ⚙ à droite du paquet › **Options**), section *Ordre d'affichage*, et réglez l'**ordre de collecte des nouvelles cartes** (*New card gather order*) sur **Position croissante** (*Ascending position*).
- **Nombre de nouvelles cartes par jour** (*à ajuster selon votre temps*) : un nouvel apprenant peut commencer autour de **10 par jour**. Un secouriste déjà formé, qui connaît déjà l'essentiel, peut monter à **20 par jour**. Les révisions des jours suivants augmentent avec ce nombre.
- **Révisez un peu chaque jour** plutôt que beaucoup une fois par semaine : c'est la répétition espacée qui fait tenir les connaissances dans la durée.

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

## Passer d'un paquet à un autre

Les quatre paquets viennent de la même source, et **chaque carte a le même identifiant dans chacun d'eux**. Quand vous importez un nouveau paquet, Anki reconnaît les cartes que vous avez déjà : il garde **leur historique de révision** et n'ajoute que les cartes qui vous manquent.

**Pour passer à un paquet plus complet** (par exemple de `PSE1-essentiel` à `PSE1-complet`, ou de `PSE1-essentiel` à `PSE2-essentiel` quand vous commencez le PSE2) :
1. Téléchargez le nouveau fichier dans les [Releases](../../releases).
2. Importez-le **comme la première fois**. Voir [Installation et import](#installation-et-import).
3. C'est tout. Les nouvelles cartes s'ajoutent dans le même paquet **PSE**, à la suite de celles que vous avez déjà.

⚠ **Ne supprimez pas le paquet PSE avant d'importer le nouveau fichier** : vous perdriez tout votre historique de révision. L'import seul suffit.

**Pour revenir à un paquet plus léger** (par exemple de `PSE2-complet` à `PSE1-essentiel`), importer le petit paquet ne retire pas les cartes en trop. Mettez plutôt ces cartes de côté en les **suspendant** : elles ne vous seront plus présentées, mais vous pourrez les réactiver plus tard.
1. Ouvrez le **Parcourir** (ou **Navigateur**).
2. Recherchez par exemple `deck:PSE tag:niveau::approfondi` pour les cartes approfondies, ou `deck:PSE tag:PSE::2` pour les cartes PSE2.
3. Sélectionnez tout, puis **Cartes › Suspendre**. Pour les réactiver plus tard, refaites la même manipulation.

**Mises à jour** : quand une nouvelle version corrige des cartes, réimportez le **même** paquet que celui que vous utilisez. Les cartes sont mises à jour sans toucher à votre historique.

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
| `PSE::complementaire` | fiche du référentiel sans pastille PSE① ni PSE② : contenu complémentaire, pas d'enseignement obligatoire (uniquement dans `PSE2-complet.apkg`) |
| `PSE::opt` | élément marqué « OPT » dans les logigrammes |
| `niveau::essentiel` | automatismes : reconnaître, conduites à tenir, gestes, valeurs chiffrées, interdits |
| `niveau::approfondi` | compréhension : causes, mécanismes, justifications, cas particuliers |
| `prio::vitale` | touche directement au pronostic vital ou à une erreur grave |
| `forme::situation` | mise en situation |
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
| ce qui touche au pronostic vital (révision express) | `tag:prio::vitale` |
| tout ce qui concerne les hémorragies (fiches et logigrammes) | `tag:theme::hemorragie` |
| les nouveautés 2026 | `tag:maj::2026` |
| uniquement les logigrammes | `tag:type::LOGI` |
| une fiche précise | `tag:fiche::05PR01` |
| le PSE2 sans le PSE1 | `tag:PSE::2 -tag:PSE::1` |
| uniquement des mises en situation | `tag:forme::situation` |
| tout sauf les fiches complémentaires | `deck:PSE -tag:PSE::complementaire` |

Pour remettre les cartes dans leur paquet d'origine, supprimez le paquet filtré : **aucune révision n'est perdue**.

Astuce : si vous avez importé un paquet complet mais ne voulez pas des cartes approfondies, recherchez `tag:niveau::approfondi` dans le **Navigateur**, sélectionnez tout et faites **Cartes › Suspendre**.

---

## Contribuer

Vous avez trouvé une erreur, une valeur fausse, une formulation ambiguë ? Toute remontée est la bienvenue.

### Signaler une erreur (sans rien installer)
Ouvrez une [issue](../../issues) en précisant :
- l'**identifiant de la carte**, affiché en bas du verso (par exemple `Carte 05PR01-003`) ;
- ce qui est faux, et ce que dit le référentiel (citez la page).

### Signaler une carte que vous ratez sans cesse
Quand une carte est ratée de nombreuses fois, Anki la considère comme une **« sangsue »** (*leech*) et lui ajoute le tag `leech`. Une sangsue signale souvent une carte **mal écrite** : question ambiguë, réponse trop longue, notion mal découpée. Ce n'est pas forcément l'apprenant qui est en cause.

Pour retrouver vos sangsues : ouvrez le **Navigateur** et recherchez `tag:leech deck:PSE`. Signalez-les dans une [issue](../../issues) en donnant l'**identifiant de la carte**, affiché en bas du verso (par exemple `Carte 05PR01-003`). Si possible, dites ce qui vous bloque : vous confondez avec une autre carte, la réponse est trop longue, la question n'est pas claire…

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
build.py        génère les 4 paquets dans dist/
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
5. Importez `dist/PSE2-complet.apkg` dans un profil Anki de test pour contrôler le rendu, ou relisez `dist/apercu.pdf` (généré par `python outils/apercu.py`).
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
