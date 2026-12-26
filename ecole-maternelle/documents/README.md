# Documents du projet d'école

`finaux/` contient les fichiers à lire, imprimer ou remplir. Les scripts Python les fabriquent.

| Script | Document |
| --- | --- |
| `formulaire.py` | 0. Présentation et formulaire |
| `projet.py` | 1. Dossier du projet (plans, surfaces, règles, quantités) |
| `finance.py`, `calculateur.py` | 2. Planification financière (guide PDF et calculateur Excel) |
| `scolaire.py` | 3. Planification scolaire |
| `seances/` | 4 à 7. Documents de réunion |

Pour refaire les fichiers : `export SORTIE=/chemin/sortie`, lancer les scripts, puis `node pdf.cjs $SORTIE`.
Le calculateur doit être recalculé (ouvert et enregistré avec Excel ou LibreOffice) avant l'envoi.

Les quantités viennent de la maquette 3D (`blender/`). Les règles, salaires et coûts cités viennent d'extraits
de sources publiques, à confirmer auprès du ministère et de l'ingénieur.

## Le site

`site/pages.py` écrit les pages (accueil, plans, formulaire, calculateur, argent, école, construction, documents) ;
`public/site.css`, `public/site.js` et `public/calcul.js` sont communs. Les réponses restent dans le navigateur
(localStorage) et partent seulement quand la personne les envoie. `public/calcul.js` refait les calculs du fichier Excel :
changer l'un oblige à changer l'autre. `site/photos.py` range les rendus de `blender/vues_a.py` dans `public/photos`.
Après une modification des PDF ou du fichier Excel, copier `documents/finaux` dans `public/documents` et refaire le ZIP.

## Coût et financement

`cout.py` contient les prix, les quantités et les recettes de calcul. `finance_texte.py` contient les textes et les sources. Le PDF (`cout_financement.py`), le fichier Excel (`estimation_excel.py`) et les pages `estimation.html` et `financer.html` (`site/cout_pages.py`, `public/cout.js`) utilisent les mêmes données : changer un prix dans `cout.py`, puis tout régénérer.
