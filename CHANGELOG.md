# Changelog

Format inspiré de [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/). Le numéro de version figure dans la description du paquet `PSE` dans Anki.

Pour chaque version, signaler en particulier :
- les cartes **retirées** (une réimportation ne les supprime pas chez les apprenants : à supprimer à la main, recherche `tag:fiche::XXX`) ;
- les cartes dont le **sens a changé** (même `id`, contenu corrigé).

## [Non publié]

## [0.1.0] - 2026-11-30

Première version de travail : tous les chapitres du référentiel (juillet 2026) et les 15 logigrammes sont en cartes. Les cartes n'ont pas encore été relues par les formateurs ; les points ouverts sont listés dans `Docs/questions-redaction.md` et `DIVERGENCES.md`.

### Ajouté (cartes)
- Chapitre 01 Attitude et comportement : 11 fiches (89 cartes).
- Chapitre 02 Protection et sécurité : 4 fiches, LOGI 01, 1er regard de LOGI 00.
- Chapitre 03 Hygiène et asepsie : 13 fiches.
- Chapitre 04 Bilans : 23 fiches, LOGI 00 complet, LOGI 14.
- Chapitre 05 Urgences vitales : 37 fiches, LOGI 03 à 07.
- Chapitre 06 Malaises et affections spécifiques : 17 fiches, LOGI 08 et 12.
- Chapitre 07 Traumatismes : 36 fiches, LOGI 09 à 11.
- Chapitre 08 Atteintes circonstancielles et environnementales : 35 fiches (dont 14 complémentaires), LOGI 13.
- Chapitre 09 Souffrance psychique et comportements inhabituels : 2 fiches.
- Chapitre 10 Relevage et brancardage : 14 fiches (indications, contre-indications et règles ; détail gestuel non repris).
- Chapitre 10 : **une carte d'étapes par manœuvre** (21 nouvelles cartes, 3 cartes réécrites en étapes : 10FT04-001, 10FT05-002, 10FT09-002), tag `forme::etapes`.
- Chapitre 11 Situations à nombreuses victimes : 2 fiches, LOGI 02.
- Chapitre 12 Divers : morphologie, alerte (15, 18, 112, 114), alerte aux populations. Chapitre 13 (obligations des formations) : pas de cartes.

### Modifié
- **Chapitre test réécrit de zéro** à partir du référentiel et de la ligne éditoriale revue (89 cartes, identifiants renumérotés, jamais publiés) :
  - cartes « signe → hypothèse » et « hypothèse → action » ;
  - cartes de discrimination (hémorragie externe / extériorisée, saignement de nez après un choc minime / violent, zone garrotable ou non) ;
  - lignes « Pourquoi » reprises uniquement du référentiel ;
  - questions ouvertes (« que fais-je ? ») pour les conduites à tenir, questions ciblées pour les détails ;
  - tags `prio::vitale` et `forme::situation` ;
  - LOGI 03 relu sur un agrandissement : un pansement compressif inefficace renvoie à la compression manuelle (et non directement à « zone garrottable ? ») ;
  - première carte de LOGI 00 (2e regard → hémorragie).
- `outils/extraire_catalogue.py` : pastille « PSE①② » reconnue (fiches 12AC01, 13AC01), fichier écrit en LF.
- `validate.py` : pour les cartes `forme::etapes`, compte les étapes numérotées (7 au plus) au lieu du gras.
- `validate.py` avertit quand une réponse compte plus de 7 passages en gras.
- Journal `Docs/questions-redaction.md` : incertitudes, interprétations et contenus laissés de côté pendant la rédaction.
- Aperçu de relecture : recto (question) et verso (réponse) dans deux cadres distincts.
- README : bandeau « travail en cours », bases d'Anki pour les débutants, passage d'un paquet à l'autre.
- **Quatre paquets** au lieu de deux : `PSE1-essentiel`, `PSE2-essentiel`, `PSE1-complet`, `PSE2-complet`, avec les mêmes GUID.
- Niveaux renommés : `niveau::essentiel` et `niveau::approfondi` (au lieu de `simple` et `avance`).
- Les nouvelles cartes sont numérotées dans l'ordre du déroulé : `ordre_debut`, puis le référentiel, et chaque logigramme après sa fiche.
- L'identifiant de la carte (« Carte 05PR01-003 ») est affiché en bas du verso.
- README : à quoi servent les cartes, critère de réussite, réglages conseillés, signalement des sangsues.

### Ajouté
- Structure du dépôt, cahier des charges (`Docs/`), README.
- Catalogue des 198 fiches extrait du sommaire (`sources/catalogue.yaml`) et images des 15 logigrammes (`media/`).
- `validate.py`, `build.py` (modèles « PSE Basique » et « PSE Trou »), tests, CI GitHub.
- Chapitre test **Hémorragies** : 05AC02, 05PR01, 05AC03, 05PR02, 05FT02, 05FT03, 05FT04, 05FT05 et LOGI 03 (89 notes, réécrites selon la ligne éditoriale).
- `outils/surlignages.py` : liste des passages surlignés en jaune d'une plage de pages.
