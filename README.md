# Portfolio

Un mur de onze applis web : un aperçu de chacune et un bouton pour la tester. Site statique, dossier `public/`.

- `applis.json` : une entrée par appli (nom, adresse, couleurs, textes).
- `public/vues/<id>-a.avif`, `-b.avif` : deux captures 1600 × 1000. `-tel.avif` (585 × 1266) est facultative, `-mini.avif` (240 × 150) sert au téléphone.
- `python3 construire.py` : fabrique `public/index.html` et la partie couleurs de `public/style.css`. À relancer après chaque changement dans `applis.json`.

Chaque appli a son adresse directe, par exemple `/#sql`.

Voir en local : `python3 -m http.server 8000 --directory public`
