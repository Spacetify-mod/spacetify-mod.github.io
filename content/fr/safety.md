---
title: Sécurité et fichiers
description: Ce que spacetify change sur ton ordinateur, comment les mods sont vérifiés, où vont ses fichiers, et ce qu'il ne fait jamais.
---

spacetify change le moins possible, vérifie ce qu'il écrit, et garde toujours un retour en arrière vérifié. Cette page liste ce qu'il fait sur ton ordinateur, et ce qu'il ne fait jamais.

## Comment Spotify est modifié

- **Une modification minimale.** Seules deux balises sont ajoutées à `index.html`, dans le `xpui.spa` de Spotify. Le code de Spotify n'est jamais réécrit.
- **Des sauvegardes vérifiées.** Le fichier d'origine est sauvegardé et vérifié par SHA-256 avant toute écriture. `restore` rend exactement les mêmes octets.
- **Attentif aux mises à jour.** Le fichier modifié retient de quel original il vient : spacetify sait quand une mise à jour l'a remplacé, et ne « restaure » jamais une interface plus ancienne par-dessus une plus récente.
- **Aucun fichier modifié, si tu préfères.** `launch --live` injecte plutôt pendant que Spotify tourne, par le protocole de débogage de Chromium.
- **Un mod cassé ne casse jamais Spotify.** Chaque extension tourne à part, et les mods sont validés avant d'être injectés.

## Des mods vérifiés

Chaque mod de la galerie passe par l'antivirus ClamAV et par un robot qui cherche le code caché, brouillé ou risqué, puis il est lu et accepté par l'équipe spacetify. Il est marqué *Vérifié* dans la galerie et dans l'appli. Un mod installé à la main, ou modifié depuis son acceptation, est marqué *Non vérifié*. Voir [ce que vérifie le robot](/fr/docs/gallery/#ce-que-verifie-le-robot).

## Où vont les fichiers

| Quoi | Windows | macOS | Linux |
| --- | --- | --- | --- |
| Configuration | `%APPDATA%\spacetify` | `~/Library/Application Support/spacetify` | `~/.config/spacetify` |
| Mods | `%APPDATA%\spacetify` | `~/Library/Application Support/spacetify` | `~/.config/spacetify` |
| Sauvegardes | `%LOCALAPPDATA%\spacetify` | `~/Library/Application Support/spacetify` | `~/.local/share/spacetify` |

Les mods vont dans les dossiers `themes` et `extensions`, et `config.toml` retient lesquels sont activés. Le service garde son état, ses événements et son journal dans `service`, à côté des sauvegardes, et la dernière liste de la galerie dans `gallery`. Définis `SPACETIFY_HOME` pour tout garder dans un seul dossier.

L'installeur Windows ajoute aussi, pour l'utilisateur actuel seulement : son dossier dans le `Path` de l'utilisateur, le nom de ses notifications, les raccourcis habituels du menu Démarrer et du bureau, et les informations de désinstallation. La désinstallation les retire tous. Les paquets macOS et Linux n'ajoutent rien d'autre que leurs propres fichiers. Le service ajoute une entrée au démarrage, listée dans [Réparation automatique](/fr/docs/repair/#ce-quil-ajoute-au-systeme).

Pour retirer complètement spacetify : désinstalle l'appli (ou lance `spacetify restore`, puis `spacetify service disable`), puis supprime les dossiers ci-dessus.

## Antivirus

Les programmes nouveaux et non signés qui démarrent avec Windows et modifient les fichiers d'une autre appli sont parfois signalés par erreur par les antivirus. Pour que ce soit rare, spacetify :

- a des noms clairs (`spacetify.exe`, `spacetify-service.exe`) et des informations de version Windows ;
- n'est jamais compressé ni empaqueté ;
- ne démarre avec Windows que par l'entrée `Run` standard de l'utilisateur, visible dans le Gestionnaire des tâches, et ne se copie jamais nulle part ;
- ne demande jamais de droits administrateur, ne télécharge jamais de programme, et ne touche à aucun autre programme que Spotify ;
- ne télécharge que les thèmes et extensions que tu installes depuis la galerie : des fichiers texte (CSS, JavaScript, TOML, images) qui tournent dans Spotify comme une page web, chacun vérifié avec l'empreinte SHA-256 écrite dans la liste ;
- cherche ses nouvelles versions une fois par jour avec une petite requête à GitHub, et te prévient seulement : il ne télécharge ni n'installe jamais une mise à jour tout seul ;
- n'envoie jamais rien : pour proposer un mod, l'appli fait un `.zip` et ouvre le formulaire de GitHub dans ton navigateur, où tu l'envoies toi-même.

Chaque version est fabriquée par GitHub Actions à partir du code public, jamais sur l'ordinateur de quelqu'un, avec l'empreinte SHA-256 de chaque fichier publiée à côté. Les versions Windows seront signées par la [SignPath Foundation](https://signpath.org), qui n'accepte que les projets ayant déjà publié des versions : les premières ne sont pas signées. Sur macOS, l'appli n'est pour l'instant signée que localement (ad hoc).

## Vie privée

spacetify ne collecte rien sur toi ni sur ton ordinateur : pas de compte, pas de statistiques, pas de pistage. Il ne se connecte à internet que pour télécharger la liste de la galerie et les mods que tu choisis d'installer (depuis GitHub, ou son miroir jsDelivr), et une fois par jour pour demander à GitHub le numéro de la dernière version de spacetify, ce qui se désactive dans les *Réglages* de l'appli. Comme tout site web, GitHub voit ton adresse IP ; rien d'autre n'est envoyé. Une extension que tu installes peut elle-même contacter un site (pour chercher des paroles, par exemple) : la galerie montre lesquelles avant que tu l'installes.

Si Microsoft Defender signale spacetify, tu peux déclarer un faux positif sur [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/wdsi/filesubmission).

## Les conditions de Spotify

spacetify n'a aucun lien avec Spotify AB et n'est pas approuvé par Spotify. Modifier le client Spotify peut aller contre ses conditions d'utilisation : à utiliser à tes risques.
