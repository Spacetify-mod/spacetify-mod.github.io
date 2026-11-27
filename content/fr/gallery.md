---
title: La galerie
description: Parcourir et installer des thèmes et des extensions dans Spotify, et proposer tes propres mods à la galerie.
---

Une fois les mods appliqués, Spotify affiche le logo de spacetify à côté de ses flèches précédent et suivant. Il ouvre une page sur toute la fenêtre où tu parcours les thèmes et les extensions de la liste officielle, les installes et les actives ou désactives, sans quitter Spotify. *Retour à Spotify*, le logo à nouveau, la flèche retour de Spotify ou <kbd>Échap</kbd> la ferment.

La même liste est sur ce site : [voir la galerie](/fr/gallery/).

## Installer depuis la galerie

Un thème s'affiche tout de suite. Les extensions ont besoin que Spotify redémarre : le bouton *Redémarrer Spotify* le ferme, les applique et le rouvre en quelques secondes (sinon, c'est fait la prochaine fois que tu fermes Spotify).

La page a besoin du [service en arrière-plan](/fr/docs/repair/), qui fait le travail :

- La liste est un seul fichier dans le dépôt de la galerie : [`gallery/index.json`](https://github.com/spacetify-mod/gallery/blob/main/gallery/index.json) dans [spacetify-mod/gallery](https://github.com/spacetify-mod/gallery). Elle est téléchargée quand tu ouvres la galerie, gardée 10 minutes, et gardée sur le disque pour montrer quelque chose quand GitHub ne répond pas.
- Un mod n'est téléchargé que quand tu cliques sur *Installer*. Chaque fichier doit avoir l'empreinte SHA-256 écrite dans la liste, puis le mod est vérifié comme n'importe quel mod avant d'être installé. Si quelque chose diffère, rien n'est installé.
- Les fichiers sont lus sur `raw.githubusercontent.com`. Si GitHub refuse ou ne répond pas, les mêmes fichiers viennent du miroir jsDelivr (`cdn.jsdelivr.net`) : les empreintes rendent un miroir aussi sûr que GitHub.

## Proposer un mod

Tout le monde peut envoyer un thème ou une extension. Dans l'appli, ouvre **Proposer** (le bouton *Proposer un mod* de la galerie y mène aussi), choisis ton mod et clique sur *Préparer la demande* :

1. L'appli lance les contrôles de la galerie sur ton ordinateur, met le mod dans un `.zip` dans ton dossier Téléchargements et ouvre le formulaire de demande de GitHub dans ton navigateur, déjà rempli. Il te faut un compte GitHub gratuit ; spacetify lui-même n'envoie rien sur internet.
2. Tu déposes le `.zip` dans le formulaire et tu l'envoies.
3. Un robot vérifie à nouveau le mod, avec l'antivirus ClamAV, et répond sur la demande avec un rapport de sécurité.
4. Un responsable l'accepte ou le refuse. Tu reçois la notification de GitHub dans les deux cas, avec la raison s'il est refusé. Un mod accepté apparaît dans la galerie de tout le monde en quelques minutes.

Sans l'appli, `spacetify gallery pack <dossier>` fait le `.zip` et affiche le lien du formulaire, et `spacetify gallery review <dossier>` montre le rapport de sécurité.

Les images, la description longue et les tags de la page de ton mod vont dans un dossier `showcase/` : voir [Montrer ton mod dans la galerie](/fr/docs/themes/#montrer-ton-mod-dans-la-galerie).

## Ce que vérifie le robot

Il ne fait que lire les fichiers, il ne les lance jamais :

- que le mod est valide ;
- que chaque fichier est bien ce que dit son nom, et que seuls des fichiers permis sont là (aucun programme, archive, fichier caché ou lien) ;
- les virus connus, avec ClamAV ;
- les caractères invisibles, et ceux qui inversent le texte ;
- le code brouillé, et le code qui fabrique du code ;
- chaque adresse internet que le mod contacte ;
- l'accès au compte Spotify, aux cookies, au stockage, au presse-papiers ou au clavier ;
- les scripts cachés dans des images ;
- pour une mise à jour, ce qui a changé depuis la version acceptée.

Tout ce qui est *bloquant* arrête la demande jusqu'à ce que ce soit corrigé. Tout ce qui est *à regarder* est décidé par un responsable, qui reçoit un lien vers chaque ligne. Aucun contrôle automatique ne peut prouver qu'un code est sûr : le rapport montre ce qu'une personne doit lire.

## Essayer une autre liste

Définis `SPACETIFY_GALLERY` sur un dossier (une copie du dépôt de la galerie) ou sur une adresse de base pour essayer une autre liste, par exemple avant de publier un changement.
