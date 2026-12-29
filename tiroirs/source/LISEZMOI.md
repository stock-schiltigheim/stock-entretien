# Mes tiroirs : reprendre le travail

Application de rangement de documents de Fouad (responsable du secteur Est, équipements sportifs et associatifs, Schiltigheim).
En ligne : https://stock-schiltigheim.github.io/stock-entretien/tiroirs/ (`version.json` donne la version).

## Règles à respecter
- Tutoiement, français simple, réponses courtes. Design sobre et professionnel (barre sombre, aperçus). Pas de meuble 3D ni de couleurs vives.
- Ne jamais effacer de documents. Ne rien modifier hors de `tiroirs/` sans accord. Le portail n'a qu'un bouton : `#outil-tir` dans `portail.html` et `test/portail.html`, visible si `d.admin`.
- La corbeille reste le bouton central du bas.
- Aucun code, mot de passe ni document ici : ce dépôt est public.

## Comment c'est fait
- Une seule page, `../index.html`, fabriquée par `build.py`. Modifier ici, jamais dans `index.html`.
- `ui.js` : écrans, classement, corbeille, sauvegarde. `drive.js` : synchronisation Google Drive. `code.js` : code d'ouverture et mise à jour automatique. `style.css` : apparence. `moteur/` : lecture des fichiers, arborescence.
- Données : IndexedDB `mes-dossiers` (`d` fiches, `f` fichiers, `k` réglages, aperçus `v:<id>`, code `code`).
- Google : projet « MES TIROIRS » (mes-tiroirs), publié, droit `drive.file` seulement, identifiant public dans `client_id.txt`. Dossier Drive « Mes tiroirs » ; chaque appareil écrit son index dans « _ne pas supprimer », le changement le plus récent gagne.
- Restent sur l'appareil : catégories 10 et 16, dossiers de personnes, mots repérés par `SEN7`. Fouad a refusé d'élargir ce tri (27/12/2026).
- Archives : simple tri à l'affichage (`arc9`, `vue9`, `AR` dans `ui.js`). Est archivé ce qui a une année, une date d'ajout et un `inf.act` tous antérieurs à l'année en cours. Rien n'est déplacé, ni sur l'appareil ni sur Drive. Essai : `essais/t25.py`.
- Code : propre à chaque appareil, gardé sous forme d'empreinte ; oublié, il se retire en se reconnectant au même compte Google.

## Publier
1. `npm i lucide-static @fontsource-variable/raleway @fontsource-variable/hanken-grotesk` hors du dépôt, puis `export MODULES=<chemin>/node_modules`.
2. Augmenter le numéro dans `build.py` : `mes-tiroirs-NN'`, `{"v":NN,` et `VER=NN`.
3. `python3 build.py` (essai dans /tmp/tiroirs-essai), essais du dossier `essais/` (`GID=test.apps python3 build.py`, serveur local 8123), puis `python3 build.py <chemin>/tiroirs/`.
4. Pousser sur `main` ; en ligne après une minute environ.
