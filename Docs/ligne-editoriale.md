# Ligne éditoriale

Rédigée le 27/11/2026 après la relecture du chapitre test, puis validée par le porteur du projet le même jour. Elle remplace la partie « Rédaction des cartes » du cahier des charges.

## 1. À quoi servent les cartes

Elles doivent faire ressortir **le bon réflexe au bon moment de l'intervention**. On ne demande pas au secouriste de réciter le référentiel. On lui fait mémoriser ce qu'il doit faire, vérifier ou dire à un moment précis, sans rien oublier.

## 2. Deux priorités

| Priorité | Contenu | Niveau |
|---|---|---|
| **1. Automatismes** | conduites à tenir, gestes, valeurs chiffrées, vérifications avant et après un geste, consignes à donner à la victime, contre-indications, ce qu'on cherche à chaque regard du bilan | `niveau::simple` |
| **2. Compréhension** | définitions, causes, mécanismes, justifications, cas rares. Utile quand la situation est complexe et laisse le temps de réfléchir. | `niveau::avance` |

Les fiches **AC** (apports de connaissances) servent surtout à la priorité 2 : elles donnent le contexte. Elles vont en niveau avancé, sauf ce qui sert directement à agir, par exemple le critère « un mouchoir imbibé en quelques secondes » pour reconnaître une hémorragie.

Il n'y a **pas de plafond** au nombre de cartes par fiche AC. Leurs cartes peuvent être plus longues que les autres. Quand le verso contient une liste, les **mots-clés** que le secouriste doit ressortir pour valider la carte sont **en gras**.

## 3. Écrire les cartes

### 3.0 Le mot du terrain en tête de carte (indice de récupération)
**Objectif** : quand le secouriste se dit « j'ai une hémorragie », ce mot doit lui rappeler le contenu des cartes.

**Principe** (psychologie cognitive) : une connaissance peut être stockée en mémoire (*disponible*) sans revenir au bon moment (*accessible*). On s'en souvient mieux quand l'indice présent au moment du rappel est le même que celui présent lors de l'apprentissage. C'est la *spécificité de l'encodage*, décrite par Tulving. Les cartes entraînent donc le rappel à partir de l'indice que le secouriste aura vraiment sur le terrain. Une question vague, qui oblige à un rappel libre, n'entraîne pas ce réflexe.

**Règles** :
- **Le recto commence par l'indice de terrain**, suivi de deux-points : le mot que le secouriste se dit ou le signe qu'il voit. Exemples : « **Hémorragie externe** : … », « **Garrot posé** : … », « **Saignement de nez** après un choc minime : … ».
- **Toujours le même indice pour la même notion** : on écrit partout « hémorragie externe », pas tantôt « saignement abondant », tantôt « hémorragie ». Le terme est celui du référentiel.
- **Les signes observés sont aussi des indices.** Si le référentiel relie un signe à une notion, la carte part du signe. Par exemple, le référentiel dit qu'un saignement par la bouche est le plus souvent lié à des crachats ou des vomissements. La carte devient : « **La victime crache ou vomit** : à quelle hémorragie dois-je penser ? »
- **Éviter les rectos sans indice** comme « Qu'est-ce que… ? » ou « Pourquoi… ? » : on les réécrit sous la forme « **Indice** : … ».

### 3.1 Une question qui part d'une situation
Le recto décrit **le moment de l'intervention** où le secouriste a besoin de l'information, vu de son côté :

- ✅ « Plaie simple soignée : que dois-je conseiller à la victime ? », à condition que le référentiel parle bien de conseils à donner. On ne dit « avant de la laisser » que si le texte le précise.
- ✅ « Hémorragie externe, je la recherche : qu'est-ce qui peut la masquer ? »
- ✅ « Avant de poser une attelle, que dois-je vérifier ? » puis « Attelle posée : que dois-je vérifier ? »
- ❌ « Quelle est la définition de… ? » : seulement pour les définitions utiles, en niveau avancé.
- ❌ « Quelles sont les causes de… ? » sans contexte. On écrit plutôt : « Dans quelles circonstances dois-je penser à rechercher une hémorragie externe ? »

### 3.2 Les listes à ressortir en entier
Ce qu'il faut citer **sans rien oublier**, comme les signes qui doivent faire reconsulter, les vérifications ou les consignes, devient **une carte de restitution** :

- recto : la situation, avec le nombre d'éléments attendus (« 5 signes ») ;
- verso : la liste exacte du référentiel, présentée en puces.

Au-delà de 5 ou 6 éléments, on découpe en sous-listes qui ont du sens, chacune avec son propre déclencheur.

**Pas de texte à trous.** Le modèle « PSE Trou » reste disponible dans les outils, mais on ne s'en sert plus.

### 3.3 Les exceptions sur la carte du geste
Une contre-indication ou un cas où le geste ne s'applique pas figure **sur la carte du geste**. Exemple : « comprimer l'endroit qui saigne… **sauf s'il y a un corps étranger** ». On ne la relègue pas sur une carte à part, que l'apprenant pourrait réviser sans l'autre.

### 3.4 Pas de doublon
Une information n'apparaît que sur une seule carte. Si une définition contient déjà un critère, on ne fait pas une seconde carte pour ce critère. C'était le cas de 05AC02-003, déjà couverte par la définition. Quand un logigramme reprend une fiche mot pour mot, on garde la carte de la fiche.

### 3.5 Les mises en situation
Dans les fiches PR, c'est le format principal : une situation courte et réaliste. La réponse donne les actions dans un ordre logique, mais sans numérotation imposée, car les puces du référentiel ne fixent pas toujours l'ordre. On les tire du référentiel, et on cite dans `refs` toutes les fiches que la situation combine.

### 3.6 Les logigrammes
Une carte par **embranchement**, sous la forme « je suis à tel point, telle condition est vraie : que fais-je ? ». L'image du logigramme s'affiche au verso. On ne crée pas de carte pour une case qui recopie une fiche.

### 3.7 Toujours citer ses références
Chaque carte affiche sa source : code, titre, document et page. Quand une carte s'appuie sur plusieurs fiches ou logigrammes (mise en situation, carte de logigramme qui renvoie à une fiche), **toutes** sont citées avec la clé `refs`. Exemple : `refs: [05FT04, "05FT05 p. 125"]`. La fiche du fichier est toujours citée en premier.

## 4. Fidélité : jamais rien hors référentiel
Aucun ajout, **y compris dans la mise en situation du recto**. Le moment, le déclencheur ou la personne à qui l'on parle doivent tous figurer dans le texte. Si le référentiel ne précise pas quand une action a lieu, la question ne l'invente pas : on la reformule.
Pas de moyen mnémotechnique. Les valeurs chiffrées sont recopiées exactement, et le référentiel fait foi face aux logigrammes.
La voix du secouriste (« je… ») est permise si elle ne change pas le sens.
Tout ce qui doit être ressorti pour valider une carte est **en gras** au verso, quel que soit le type de fiche.

## 5. Décisions du 27/11/2026
- Pas de moyen mnémotechnique : ce serait hors référentiel.
- Pas de plafond de cartes pour les fiches AC.
- Anatomie : à faire plus tard (voir la TODO du cahier des charges).
- Le recto commence par l'indice de terrain (§ 3.0), et les références sont toujours citées, au besoin plusieurs (§ 3.7).
- Relecture par des formateurs, à partir de l'aperçu HTML/PDF (`outils/apercu.py`).
