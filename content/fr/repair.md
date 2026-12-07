---
title: Réparation automatique
description: Comment spacetify remet tes mods tout seul après une mise à jour de Spotify, et les commandes de son service en arrière-plan.
---

Une mise à jour de Spotify remplace le fichier de son interface, ce qui retire les mods. Le service en arrière-plan de spacetify les remet tout seul. Les installeurs l'activent ; depuis le code source, lance `spacetify service enable`.

![La page Réparation auto de l'appli spacetify : le service est en marche et démarre avec Windows, et son historique montre la mise à jour de Spotify 1.3.10, puis les mods remis en place](/img/app/fr-repair.webp)

## Les commandes

| Commande | Ce qu'elle fait |
| --- | --- |
| `spacetify service enable` | Démarrer le service maintenant et à chaque connexion |
| `spacetify service disable` | L'arrêter et le retirer du démarrage |
| `spacetify service start` / `stop` | Pareil, mais seulement pour maintenant |
| `spacetify service status` | S'il tourne et ce qu'il fait |
| `spacetify service events` | Ce qu'il a fait récemment (`-n 50` pour en voir plus) |
| `spacetify service simulate-update` | Faire ce que fait une mise à jour, pour tester la réparation |

Les mêmes actions sont dans l'onglet *Réparation auto* de l'appli, et dans le menu interactif.

## Comment il marche

- Il dort jusqu'à ce que le système signale un changement dans le dossier `Apps` de Spotify, avec une vérification de sécurité toutes les 10 minutes. Au repos, il utilise environ 2 à 3 Mo de mémoire et aucun temps de processeur.
- Il n'écrit jamais pendant que Spotify ou son outil de mise à jour tourne, ni pendant que le fichier change encore. Spotify se rouvre souvent tout seul après une mise à jour : une notification propose alors un bouton *Redémarrer Spotify*, qui ferme Spotify, remet les mods et le rouvre en quelques secondes. Sans clic, rien n'est coupé : les mods reviennent la prochaine fois que tu fermes Spotify, même brièvement.
- Il sauvegarde d'abord la nouvelle interface et la vérifie par empreinte : `restore` rend toujours la version que tu as, jamais une plus ancienne.
- Il lance `doctor` sur la nouvelle version et désactive les mods qui ne vont plus (`spacetify enable ID` en réactive un), et le dit.
- Il n'utilise que la méthode par fichier. Il ne lance jamais Spotify avec le port de débogage de `--live` et n'a jamais besoin de droits administrateur. Il ne télécharge que ce que tu installes depuis la galerie, et demande à GitHub une fois par jour si une nouvelle version de spacetify est sortie (voir [Mises à jour](/fr/docs/install/#mises-a-jour)).
- Il garde Spotify en accord avec tes mods. Quand un thème, une extension ou un réglage a changé (dans l'appli, en ligne de commande ou dans la galerie), ou que spacetify lui-même a été mis à jour, il les réapplique la prochaine fois que Spotify est fermé, ou tout de suite avec *Redémarrer Spotify* dans la galerie. Il ne fait rien quand Spotify porte déjà ce qu'il faut.
- Après `spacetify restore`, il laisse Spotify tranquille jusqu'au prochain `apply`.

Un seul service tourne à la fois. Il échange avec la ligne de commande et l'appli de bureau par des fichiers dans son dossier. La page de la galerie dans Spotify ne peut pas écrire de fichiers : le service écoute donc aussi sur `127.0.0.1` (jamais sur le réseau), sur un port choisi une fois pour toutes. Il ne répond qu'aux demandes qui viennent de l'interface de Spotify et portent un secret que spacetify met dans Spotify avec les mods. Les deux sont gardés dans `service/gallery.json`, que seul ton utilisateur peut lire.

## Le tester

1. Applique tes mods, puis lance `spacetify service enable`.
2. Lance `spacetify service simulate-update`. Il remet l'interface d'origine de Spotify exactement comme une mise à jour (Spotify est redémarré s'il était ouvert).
3. Appuie sur *Redémarrer Spotify* dans la notification, ou ferme Spotify : les mods reviennent quelques secondes plus tard.

`spacetify service events` montre chaque étape.

## Ce qu'il ajoute au système

`spacetify service enable` ajoute une seule entrée, et rien d'autre :

| Système | Entrée |
| --- | --- |
| Windows | la valeur `spacetify` dans `HKCU\Software\Microsoft\Windows\CurrentVersion\Run` |
| macOS | `~/Library/LaunchAgents/io.github.spacetify-mod.spacetify.plist` |
| Linux | `~/.config/autostart/spacetify-service.desktop` |

Sous Windows, il apparaît comme *spacetify* dans *Gestionnaire des tâches > Applications de démarrage*, où on peut aussi le désactiver. `spacetify service disable` retire l'entrée.
