# Changelog

Format inspiré de [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/). Le numéro de version figure dans la description du paquet `PSE` dans Anki.

Pour chaque version, signaler en particulier :
- les cartes **retirées** (une réimportation ne les supprime pas chez les apprenants : à supprimer à la main, recherche `tag:fiche::XXX`) ;
- les cartes dont le **sens a changé** (même `id`, contenu corrigé).

## [Non publié]

### Modifié
- Chapitre test réécrit selon la ligne éditoriale revue :
  - cartes « signe → hypothèse » (05AC02-009, 05AC03-008) ;
  - cartes de discrimination (05AC02-010 externe / extériorisée, 05PR02-012 nez choc minime / violent) ;
  - lignes « Pourquoi » tirées du référentiel ;
  - tags `prio::vitale` et `forme::situation` ;
  - questions ouvertes (« que fais-je ? ») pour les conduites à tenir ;
  - première carte de LOGI 00 (2e regard → hémorragie).
- Cartes fusionnées dans une ligne « Pourquoi » (jamais publiées) : 05PR01-004, 05PR02-008 et 05PR02-009, 05FT02-002, 05FT03-002 et 05FT03-004.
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
