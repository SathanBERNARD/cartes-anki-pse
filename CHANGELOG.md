# Changelog

Format inspiré de [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/). Le numéro de version figure dans la description du paquet `PSE` dans Anki.

Pour chaque version, signaler en particulier :
- les cartes **retirées** (une réimportation ne les supprime pas chez les apprenants : à supprimer à la main, recherche `tag:fiche::XXX`) ;
- les cartes dont le **sens a changé** (même `id`, contenu corrigé).

## [Non publié]

### Ajouté
- Structure du dépôt, cahier des charges (`Docs/`), README.
- Catalogue des 198 fiches extrait du sommaire (`sources/catalogue.yaml`) et images des 15 logigrammes (`media/`).
- `validate.py`, `build.py` (modèles « PSE Basique » et « PSE Trou »), tests, CI GitHub.
- Chapitre test **Hémorragies** : 05AC02, 05PR01, 05AC03, 05PR02, 05FT02, 05FT03, 05FT04, 05FT05 et LOGI 03 (89 notes, réécrites selon la ligne éditoriale).
- `outils/surlignages.py` : liste des passages surlignés en jaune d'une plage de pages.
