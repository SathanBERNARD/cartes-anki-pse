# Cahier des charges — usage interne (Claude)

Ce fichier me sert de référence de travail. Les deux premières sections reprennent intégralement le cahier des charges initial (rédigé par une autre IA, puis transmis par le porteur du projet). La section « Écarts constatés et points à challenger » regroupe mes vérifications et propositions de modification : elle évolue au fil du projet. Quand une proposition est validée, je la reporte dans le texte du cahier des charges et je la date dans le journal en bas de page.

---

## Cahier des charges

### Public et usage
- Partage à des apprenants PSE1 et PSE2, révision sur Anki desktop, AnkiDroid, AnkiMobile, AnkiWeb.
- Deux niveaux de détail : **simple** (l'essentiel pour l'examen : signes, conduites à tenir, valeurs chiffrées, branches clés des logigrammes) et **avancé** (en plus : causes, justifications, variantes, points clés des gestes, risques, cas particuliers).
- Les niveaux sont gérés par **tags** dans un même paquet, pas par des paquets séparés.

> **Ajout du 27/11/2026 — public débutant sur Anki.** La plupart des apprenants n'auront **jamais utilisé Anki**. Conséquences :
> - le README explique les bases (une révision pas à pas, les boutons, les compteurs, la synchronisation) et comment passer d'un paquet à un autre, sans jargon ;
> - les paquets doivent fonctionner **avec les réglages par défaut d'Anki**. Un réglage conseillé (ordre de présentation, nombre de nouvelles cartes) reste facultatif et doit être expliqué pas à pas ;
> - une manipulation risquée (supprimer le paquet avant de réimporter) est signalée explicitement ;
> - le choix entre les quatre paquets se fait en une question : « nouvel apprenant ou déjà formé ? PSE1 ou PSE2 ? ».

### Livrables
> **Remplacé le 27/11/2026** : quatre paquets, `PSE1-essentiel`, `PSE2-essentiel`, `PSE1-complet` et `PSE2-complet` (voir la section F et la ligne éditoriale, § 6). Les niveaux `simple` / `avance` deviennent `essentiel` / `approfondi`.

Deux fichiers `.apkg` générés depuis la même source :
- `PSE1.apkg` : uniquement les cartes PSE1 ;
- `PSE1-PSE2.apkg` : toutes les cartes, y compris les cartes `PSE::complementaire` *(ajout validé le 27/11/2026, voir B1)*.
Une même carte a le **même GUID** dans les deux fichiers (GUID déterministe dérivé d'un `id` stable écrit dans la source) : un apprenant qui passe du PSE1 au PSE2 importe le second fichier sans perdre sa progression, et une réimportation après correction met à jour les cartes sans réinitialiser les révisions.

### Organisation dans Anki
- Paquet racine `PSE`, un sous-paquet par chapitre du référentiel (`PSE::05 Urgences vitales`), plus `PSE::Logigrammes`.
- Tags hiérarchiques :
  - `PSE::1`, `PSE::2`, `PSE::opt` (pour les éléments marqués OPT dans les logigrammes)
  - `PSE::complementaire` pour les fiches sans pastille PSE① ni PSE② *(ajout validé le 27/11/2026, voir B1)*
  - `niveau::simple`, `niveau::avance`
  - `type::AC`, `type::PR`, `type::FT`, `type::LOGI`
  - `chapitre::05`, `fiche::05PR01`, `logi::03`
  - `theme::…` (transversal : hemorragie, voies-aeriennes, arret-cardiaque, pediatrie, trauma, hygiene, materiel…) pour réviser ensemble des fiches qui ont des points communs, y compris fiches + logigrammes
  - `maj::2026` pour les fiches datées 07-2026 (nouvelles ou modifiées cette année)
- Champ **Source** sur chaque note : code de fiche ou du logigramme, titre et page.

### Rédaction des cartes
> **Remplacée par [ligne-editoriale.md](ligne-editoriale.md)** (validée le 27/11/2026) : pas de texte à trous, priorité aux automatismes, mots-clés en gras, rien hors référentiel, y compris dans les mises en situation.

- Une idée par carte ; jamais une liste de plus de 4 ou 5 éléments à réciter d'un bloc (découper en textes à trous, un trou par carte).
- Selon le type de fiche :
  - **AC (apport de connaissances)** : questions-réponses sur la définition, les causes, les risques, les signes et le principe de l'action.
  - **PR (procédure)** : texte à trous sur les étapes, plus des cartes de mise en situation (« Victime X, situation Y : que fais-tu ? »).
  - **FT (fiche technique)** : indication, matériel, réalisation (points clés), risques et contraintes, évaluation.
  - **LOGI** : une carte par embranchement (« condition → action / sous-processus »), avec l'image du logigramme au verso.
- Rester fidèle au texte : pas d'ajout hors référentiel ; reformuler sans dénaturer ; conserver exactement les valeurs chiffrées.
- Si le référentiel et les logigrammes divergent, le référentiel fait foi (c'est ce que dit la préface des logigrammes) : signaler la divergence dans un fichier `DIVERGENCES.md`.

### Technique
- Source : un fichier YAML par fiche, `cartes/<chapitre>/<code>.yaml` (ex. `cartes/05-urgences-vitales/05PR01.yaml`) et `cartes/logigrammes/LOGI03.yaml`. Chaque fichier contient les métadonnées de la fiche (code, titre, page, date, niveau PSE, thèmes) et une liste de cartes, chacune avec : `id` stable (ex. `05PR01-003`), `type` (basique | trou), `recto`/`verso` ou `texte`, `niveau` (simple | avance), tags supplémentaires facultatifs.
- Images des logigrammes : extraire chaque page en PNG dans `media/` (pdftoppm, environ 150 dpi).
- `build.py` (genanki) génère les deux `.apkg` dans `dist/`, avec un modèle de note propre (champs : Recto, Verso, Source, Image) et un style CSS lisible sur mobile.
- `validate.py` vérifie : schéma YAML, unicité des `id`, présence des tags obligatoires, aucune carte sans source.
- GitHub Action : à chaque push sur `main`, lancer la validation puis le build, et publier les `.apkg` comme artefacts. À chaque tag `v*`, créer une Release avec les `.apkg`.
- `CHANGELOG.md` tenu à jour ; numéro de version visible dans la description du paquet.

### Méthode de travail
1. Mettre en place la structure, les scripts, la CI et le cahier des charges.
2. **Chapitre test** : les hémorragies (05AC02, 05PR01, 05AC03, 05PR02, 05FT02 à 05FT05) et le LOGI 03 « Arrêter l'hémorragie ». Me le soumettre avant de continuer.
3. Ensuite, un chapitre par PR, dans l'ordre du référentiel, avec les logigrammes associés.
4. Avant chaque PR : relire chaque carte contre le texte source (valeurs, ordre des étapes, niveau PSE) et faire tourner validate et build.

## Informations sur les sources (relevées le 27/11/2026)
- Codes des fiches : `[CCTTnn / MM-AAAA]`, où CC = chapitre, TT = AC/PR/FT, nn = ordre ; suivi de PSE① ou PSE②. Exemple : `[05PR01 / 07-2026] PSE① Hémorragies externes`.
- 173 fiches : 117 PSE①, 56 PSE② ; 66 datées 07-2026. Le sommaire (pages 3 à 8) donne le code, la date, le niveau et la page de chaque fiche.
- Chapitres : 01 Attitude et comportement (11 fiches) · 02 Protection et sécurité (4) · 03 Hygiène et asepsie (13) · 04 Bilans (22) · 05 Urgences vitales (37) · 06 Malaises et affections spécifiques (8) · 07 Traumatismes (35) · 08 Atteintes circonstancielles et environnementales (21) · 09 Souffrance psychique et comportements inhabituels (2) · 10 Relevage et brancardage (14) · 11 Situations particulières (2) · 12 Divers (3) · 13 Formations (1). Vérifier l'ordre exact des intitulés de 06 à 09 dans le sommaire.
- La page imprimée = la page du PDF (`pdftotext -f N -l N` fonctionne directement).
- Dans les fiches, une surlignure jaune signale les modifications. `pdftotext` perd l'ordre des puces dans les listes : contrôler visuellement (rendu PNG) les procédures et les tableaux (ex. tableau 13 de 05PR02).
- Logigrammes : codes `[LOGI / nn / 07-2026]`. LOGI 00 « Pour toute intervention » (processus général organisé en 1er à 4e regard) appelle les sous-processus 01 à 14 : 01 Sécuriser l'intervention, 02 Repérage de nombreuses victimes, 03 Arrêter l'hémorragie, 04 Libérer les voies aériennes, 05 Réanimer la victime, 06 Maintenir les voies aériennes libres, 07 Limiter l'aggravation d'une détresse vitale, 08 Mettre en position d'attente, 09 Plaie, 10 Brûlure, 11 Traumatisme, 12 Malaise, 13 Atteinte circonstancielle, 14 Surveiller / Transporter. Ces intitulés viennent de LOGI 00 : vérifier les titres exacts sur chaque page.
- Dans les logigrammes, bleu = processus, orange = technique, et des pastilles PSE1, PSE2, OPT indiquent le public. LOGI 03 est en page 6 du PDF.
- Les PDF des logigrammes se lisent mal en texte : travailler à partir du rendu image de chaque page.

---

## Écarts constatés et points à challenger

Vérifications faites le 27/11/2026 sur les PDF copiés dans `sources/` (sommaire extrait avec `pdftotext -enc UTF-8 -layout -f 3 -l 8`, puis comptage par script).

### A. Corrections factuelles sur les sources

| Point | Cahier des charges | Constaté | Statut |
|---|---|---|---|
| Nombre de fiches | 173 | **198** (56 AC, 58 PR, 84 FT) | à corriger |
| PSE① | 117 | **118** | à corriger |
| PSE② | 56 | 56 | OK |
| Sans pastille PSE | non mentionné | **24** fiches | décision à prendre (voir B1) |
| Datées 07-2026 | 66 | **73** (48 PSE①, 18 PSE②, 7 sans pastille). Le chiffre 66 ne compte que les fiches avec pastille. | à corriger |
| Chapitre 04 Bilans | 22 | **23** | à corriger |
| Chapitre 06 Malaises | 8 | **17** | à corriger |
| Chapitre 07 Traumatismes | 35 | **36** | à corriger |
| Chapitre 08 Atteintes circ. | 21 | **35** | à corriger |
| Autres chapitres | — | conformes (01:11, 02:4, 03:13, 05:37, 09:2, 10:14, 11:2, 12:3, 13:1) | OK |
| Ordre des chapitres 06 à 09 | à vérifier | conforme au sommaire | OK |
| Pages | 389 | 389 ; la page imprimée correspond bien à la page du PDF | OK |
| Logigrammes | 18 pages | p.1 couverture, p.2 préface, p.3 à 17 = LOGI 00 à 14, p.18 ISBN. LOGI 03 en p.6 | OK |

**Fiches sans pastille PSE (24)** : 04FT11 (ECG), 06AC04 à 06PR07 (crise convulsive, asthme, hypoglycémie, allergie), 07FT10 (attelle à traction), 08AC03/08PR03 (plongée), 08AC07/08PR08 (gelures), 08AC10/08PR12 (suspension), 08AC12/08PR14 (explosion), 08AC13/08PR15 (compression de membre), 08AC14/08PR16 (avalanche), 08AC15/08PR17 (foudre). D'après la préface du sommaire, seules les fiches marquées PSE① ou PSE② sont d'enseignement **obligatoire** : les 24 autres sont donc du contenu complémentaire.

**Intitulés exacts des logigrammes** (en-tête de chaque page, différents de ceux de LOGI 00 pour plusieurs) :
00 Pour toute intervention · 01 Sécuriser l'intervention · 02 Effectuer le repérage de nombreuses victimes · 03 Arrêter l'hémorragie · 04 Libérer les voies aériennes · 05 Réanimer une victime · 06 Maintenir les voies aériennes libres · 07 Limiter l'aggravation d'une détresse vitale · 08 Mettre en position d'attente · 09 Prendre en charge une plaie · 10 Prendre en charge une brûlure · 11 Prendre en charge un traumatisme · 12 Prendre en charge un malaise · 13 Prendre en charge une atteinte circonstancielle · 14 Surveiller et transporter la victime sous surveillance.
Tous les en-têtes portent PSE①PSE② : le niveau d'une branche se lit sur ses pastilles, pas sur l'en-tête.

### B. Propositions de modification du cahier des charges

Légende : ✅ validé ou imposé par la technique · 🛠️ implémenté, en attente de validation · sans marque = à discuter.


1. ✅ **Fiches sans pastille — validé le 27/11/2026.** Les cartes des 24 fiches sans pastille PSE portent le tag `PSE::complementaire` (et non `PSE::1` ni `PSE::2`). Elles ne figurent que dans `PSE1-PSE2.apkg`, jamais dans `PSE1.apkg`, et se suspendent en masse avec la recherche `tag:PSE::complementaire`. Pour les fiches de ce type, le champ `pse` du YAML prend la valeur `complementaire`, et `validate.py` exige l'une des trois valeurs `1`, `2` ou `complementaire`.
2. 🛠️ *Implémenté le 27/11/2026, à valider.* **`maj::2026` trop grossier.** Le sommaire distingue deux cas : date surlignée = fiche nouvelle ou entièrement modifiée ; date non surlignée = seules les parties surlignées ont changé (les suppressions ne sont pas signalées). Proposition : `maj::2026` sur toutes les cartes d'une fiche à date surlignée, et seulement sur les cartes qui portent sur un passage surligné pour les autres. Le champ `date` de la fiche reste dans le YAML.
3. ✅ *Implémenté le 27/11/2026 (nécessité technique).* **Un seul modèle de note ne suffit pas.** Un texte à trous Anki exige un modèle de type *Cloze*. Il faut donc deux modèles : « PSE Basique » (Recto, Verso, Source, Image) et « PSE Trou » (Texte, Extra, Source, Image). Leurs ID doivent être fixés une fois pour toutes, sinon les mises à jour ne s'appliqueront plus aux cartes existantes.
4. ✅ *Implémenté le 27/11/2026 : `ids-publies.txt` + `retires`.* **Stabilité des `id`.** Règle à ajouter : un `id` n'est jamais réutilisé ni renuméroté. Une carte supprimée laisse un trou dans la numérotation. Une carte réécrite en profondeur reçoit un nouvel `id`. `validate.py` vérifie qu'aucun `id` déjà publié ne disparaît sans être déclaré dans une liste `retires`.
5. 🛠️ *Documenté dans le CHANGELOG ; arborescence à figer avant la v1.0.* **Ce qu'une réimportation ne fait pas.** Anki met à jour les champs et les tags, mais **ne déplace pas** une carte déjà importée vers un autre sous-paquet, et ne supprime pas une carte qui a disparu de la source. Il faut donc fixer l'arborescence des paquets avant la v1.0 et documenter les retraits dans le CHANGELOG.
6. 🛠️ *Implémenté le 27/11/2026 (pages entières) ; recadrages à faire au cas par cas.* **Rendu des logigrammes : PyMuPDF plutôt que pdftoppm.** `pdftoppm` n'est pas installé sur le poste local (seul `pdftotext` l'est). PyMuPDF s'installe avec pip, marche de la même façon en local et en CI, et sait recadrer une zone. Proposition : un script `render_logi.py`, avec PNG à 150 dpi en version complète et, si besoin, des recadrages par embranchement.
7. **Lisibilité mobile.** Une page entière de logigramme en verso est illisible sur un téléphone. Proposition : au verso, le recadrage de la zone concernée ; l'image complète en option (lien ou champ séparé).
8. **AC « principalement à destination des formateurs »** (préface du sommaire). Proposition : les cartes AC sont par défaut `niveau::avance`, sauf définitions et signes indispensables.
9. ✅ *Implémenté le 27/11/2026.* **Python.** Le Python local est la 3.8 (plus maintenue). La CI tournera en 3.12, et les scripts resteront compatibles 3.8 tant que c'est possible.
10. **Nom du dépôt.** Le dépôt existant s'appelle `cartes-anki-pse` (remote `SathanBERNARD/cartes-anki-pse`), pas `anki-pse` : je garde `cartes-anki-pse`.
11. **Redistribution des PDF.** Les PDF (environ 20 Mo) sont versionnés dans `sources/`. Si le dépôt est public, il faut vérifier les conditions de réutilisation des documents DGSCGC. On peut aussi pointer vers la source officielle, sans versionner les fichiers.

### C. Décisions techniques prises à l'étape 1 (27/11/2026)

- **Catalogue généré** : `outils/extraire_catalogue.py` lit le sommaire avec PyMuPDF et écrit `sources/catalogue.yaml` (198 fiches). Il relève aussi la **date surlignée en jaune**, détectée par les rectangles jaunes du PDF et vérifiée visuellement sur la page 5. 18 fiches ont une date surlignée : 05PR03 à 05PR07, 06PR01 à 06PR07, 07AC03, 07PR03, 07FT04, 07PR07, 08FT02 et 08FT03. Aucune des fiches du chapitre test sur les hémorragies n'en fait partie : `maj::2026` n'y sera donc posé que carte par carte (`maj: true`).
- **Métadonnées contrôlées** : le YAML d'une fiche contient bien code, titre, page, date et pse, comme le demande le cahier des charges. `validate.py` exige qu'ils soient identiques au catalogue, ce qui empêche toute dérive.
- **`config.yaml`** : noms des sous-paquets, dossiers, titres exacts et pages des logigrammes, liste fermée des thèmes. Un thème non déclaré est une erreur.
- **Niveau PSE des logigrammes** : `pse: 1` au niveau du fichier, puis surcharge `pse: 2` et `opt: true` carte par carte, d'après les pastilles de chaque branche.
- **Constantes figées** dans `build.py` : ID des modèles, préfixe de GUID (`cartes-anki-pse`), id de paquet = hash du nom. Conséquence : **renommer un sous-paquet crée un nouveau paquet**, et les cartes déjà importées restent dans l'ancien. Raison de plus pour figer les noms avant la v1.0.
- **Format des textes** : retour à la ligne → `<br>`, `**gras**` → `<b>`, HTML brut accepté.
- **Release** : `VERSION` + section du CHANGELOG ; la CI refuse un tag qui ne correspond pas à `VERSION`.
- **Non vérifié** : l'import réel dans Anki ou AnkiDroid. Les tests lisent la base SQLite des `.apkg` (GUID, tags, médias). À contrôler à la main au chapitre test.

### D. Constats du chapitre test (27/11/2026)

- **Couleurs des logigrammes** : sur LOGI 03, les cases **jaune-orangé** sont des techniques (compression manuelle, garrot…), les **grises** des actions (écarter les vêtements, allonger…), les **vertes** des types ou des sorties (Externe, Extériorisée, Poursuivre l'intervention), et les **losanges blancs** des questions. Il n'y a pas de bleu sur cette page : la légende « bleu = processus » est à vérifier sur LOGI 00.
- **Les puces d'une procédure ne sont pas forcément ordonnées.** La préface du sommaire le dit : « celles-ci n'induisent pas systématiquement une hiérarchisation stricte ». Les cartes PR ne numérotent donc pas les étapes. Elles demandent le contenu (« premières actions », « une fois la compression obtenue »), pas un rang.
- **Les surlignages sont détectables automatiquement** : `outils/surlignages.py <page début> <page fin>` liste les passages surlignés. Je m'en sers pour poser `maj: true`. Les notes de bas de page surlignées comptent aussi.
- **Mises en situation** : elles peuvent combiner deux fiches du même sujet (par exemple 05PR01 et 05FT04 pour savoir si une zone est « garrotable »). La combinaison est indiquée dans le `commentaire` du fichier. Le champ Source ne cite que la fiche principale.
- **Doublons fiche / logigramme** : quand une branche de logigramme reprend mot pour mot une fiche (les localisations de l'hémorragie extériorisée dans LOGI 03, par exemple), je fais une seule carte de synthèse côté LOGI, pas une carte par case. Le tag `theme::` suffit pour réviser les deux ensemble.
- **Volume** : 89 notes après réécriture, dont 80 pour les 8 fiches et 9 pour LOGI 03 (une carte par note, sans texte à trous). Sur l’ensemble du référentiel, cela ferait environ 2 000 notes.

### E. Retours sur le chapitre test (27/11/2026)

Les retours du porteur du projet, à l'origine de [ligne-editoriale.md](ligne-editoriale.md) :
- **Pas de cartes à trou** : le format ne plaît pas.
- **Objectif** : renforcer les **automatismes** du secouriste, c'est-à-dire ce qu'il doit se rappeler et ressortir au bon moment. Exemples : les signes à surveiller après une plaie simple, le contrôle de la sensibilité et de la motricité avant et après une attelle.
- **Fiches AC** : à garder pour le contexte, mais moins prioritaires. Plutôt en niveau approfondi.
- **Formulation active**, du point de vue du secouriste. Exemple : « Lorsque je recherche une hémorragie externe, qu'est-ce qui… ».
- **Pas de redondance** : 05AC02-003 répète la définition.
- **Moments du bilan** : 05AC02-008 a moins d'intérêt que l'automatisme « hémorragie : je vérifie » au 2e regard et au 4e regard.
- **Contre-indications sur la carte du geste** : 05PR01-002 doit mentionner qu'on ne comprime pas en présence d'un corps étranger.
- **Anatomie** : prévoir la révision des parties du corps.

Le chapitre test n'a jamais été publié (`ids-publies.txt` est vide). Ses `id` peuvent donc être renumérotés librement lors de la réécriture.

### F. Les paquets — ✅ validé le 27/11/2026 (revue, point 9)

Le porteur du projet propose de **séparer deux publics** : les **nouveaux apprenants** et les **personnes déjà formées** qui veulent entretenir leurs connaissances sur le long terme.

Proposition : générer, depuis la même source, des **sous-ensembles qui partagent les mêmes GUID**, sur le même principe que PSE1 ⊂ PSE1-PSE2 :

| Fichier | Contenu | Public |
|---|---|---|
| `PSE1-essentiel.apkg` | PSE1, niveau essentiel | nouvel apprenant PSE1 |
| `PSE2-essentiel.apkg` | PSE1 + PSE2, niveau essentiel | nouvel apprenant PSE2 |
| `PSE1-complet.apkg` | PSE1, tous niveaux | secouriste PSE1 formé, entretien |
| `PSE2-complet.apkg` | tout, y compris les fiches complémentaires | secouriste PSE2 formé, entretien, formateurs |

- **Passer d'un paquet à un autre ne fait rien perdre**, quel que soit le sens.
- Dans les paquets essentiels, les nouvelles cartes arrivent **dans l'ordre du déroulé** : LOGI 00 et les regards d'abord, puis l'ordre du référentiel, « ce qui tue en premier ».
- Les **réglages Anki** ne voyagent pas de façon fiable dans un `.apkg`. Le README conseillera donc, pour chaque public, un nombre de nouvelles cartes par jour.
- Il faudra fixer la **cible de taille du noyau** (400 à 600 cartes pour le PSE1), puis la vérifier chapitre après chapitre.

## TODO

- **Anatomie** : un sous-paquet de révision des parties du corps (bras, avant-bras, racine du membre, creux axillaire, pli de l'aine…), construit à partir de ce que dit le référentiel. À faire après le chapitre 05.

---

## Journal

- 27/11/2026 — Création du fichier ; copie des PDF dans `sources/` ; vérification du sommaire et des en-têtes des logigrammes (section « Écarts constatés »).
- 27/11/2026 — B1 validé : tag `PSE::complementaire` pour les fiches sans pastille, présentes uniquement dans `PSE1-PSE2.apkg`.
- 27/11/2026 — Étape 1 réalisée : structure, catalogue, images des logigrammes, `validate.py`, `build.py`, tests, CI, CHANGELOG, DIVERGENCES, `Docs/format-cartes.md` (section C).
- 27/11/2026 — Chapitre test rédigé (05AC02, 05PR01, 05AC03, 05PR02, 05FT02 à 05FT05, LOGI 03) : 111 notes. Constats en section D, première divergence dans DIVERGENCES.md.
- 27/11/2026 — Retours sur le chapitre test (section E) ; projet de ligne éditoriale dans `Docs/ligne-editoriale.md`.
- 27/11/2026 — Ligne éditoriale validée ; anatomie ajoutée à la TODO ; réécriture du chapitre test.
- 27/11/2026 — Revue critique de la ligne éditoriale (`revue-ligne-editoriale.md`) : décisions intégrées à `ligne-editoriale.md` ; point « paquets » en section F ; identifiant de la carte affiché dans le champ Source.
- 27/11/2026 — Quatre paquets (essentiel / complet), niveaux renommés `essentiel` / `approfondi`, ordre de présentation des nouvelles cartes ; mnémotechniques du référentiel autorisés ; test du contexte des mises en situation adopté.
- 27/11/2026 — Public débutant sur Anki pris en compte (section « Public et usage ») ; README : bandeau « travail en cours », bases d'Anki, passage d'un paquet à l'autre ; chapitre test réécrit selon la ligne éditoriale revue.
