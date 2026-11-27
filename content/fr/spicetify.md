---
title: Quitter Spicetify
description: Passer de Spicetify à spacetify en un clic, avec tes jeux de couleurs et les équivalents de tes extensions dans la galerie.
---

Quand Spicetify est trouvé, la page Accueil de l'appli propose de le quitter (ou lance `spacetify leave-spicetify`). Elle montre d'abord ce qui va se passer, puis le fait en un clic.

![La page Accueil de l'appli spacetify avec le panneau Quitter Spicetify : il liste ce qui va arriver à Spotify, à un thème Sleek et à trois extensions](/img/app/fr-home.webp)

## Ce qui se passe

- **Spotify.** Si Spicetify le modifie, son interface d'origine revient depuis la sauvegarde de Spicetify, mais seulement si cette sauvegarde a été faite à partir de la version installée de Spotify. Sinon, rien n'est touché et on te dit de lancer `spicetify restore` ou de réinstaller Spotify. Les dossiers que Spicetify a décompressés dans Spotify (`Apps/xpui`, `Apps/login`) sont supprimés une fois que Spotify ne s'en sert plus.
- **Thèmes.** Chaque jeu de couleurs des thèmes du dossier de Spicetify devient un thème spacetify (leur identifiant commence par `spicetify-`), et celui que Spicetify affichait devient le thème actif. Seules les couleurs suivent : le `user.css` de Spicetify repose sur les changements qu'il fait dans le code de Spotify. Un thème choisi dans le Marketplace de Spicetify vit dans la page de Spotify, pas dans un fichier : la galerie importe ses couleurs au prochain démarrage de Spotify.
- **Extensions.** Celles qui ont un équivalent dans la galerie (Full App Display, Trashbin, Bookmark…) sont installées depuis la galerie et activées ; les autres sont listées. Le Marketplace de Spicetify est remplacé par la galerie.
- Ensuite, les mods sont appliqués et Spotify se rouvre.

Spicetify lui-même reste installé, sans servir : aucun de ses fichiers n'est supprimé.

## Pourquoi les mods de Spicetify ne marchent pas tels quels

Spicetify réécrit le code de Spotify pour y ajouter ses propres repères (`Spicetify.Player`, `Spicetify.Platform`, des classes comme `.main-nowPlayingBar-container`). Ce sont ces réécritures qui cassent à chaque mise à jour de Spotify. spacetify ne réécrit jamais le code de Spotify, il ne peut donc pas lancer ces mods sans les changer. La galerie a refait les thèmes et les extensions officiels de Spicetify, avec le nom de leurs auteurs, sur des repères qui survivent aux mises à jour.

Pour adapter un mod toi-même, voir *Venir de Spicetify* dans [Écrire un thème](/fr/docs/themes/#venir-de-spicetify) et [Écrire une extension](/fr/docs/extensions/#venir-de-spicetify).
