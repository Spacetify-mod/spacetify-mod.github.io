---
title: Utiliser spacetify
description: L'appli de bureau, toutes les commandes de spacetify, et comment activer et appliquer thèmes et extensions.
---

Tout ce que fait spacetify est dans l'appli de bureau, et tout existe aussi en commande. L'onglet *Terminal* de l'appli lance les mêmes commandes : tu peux passer de l'un à l'autre.

## L'appli de bureau

L'appli a un onglet pour chaque partie :

| Onglet | À quoi il sert |
| --- | --- |
| Accueil | L'état de Spotify, *Appliquer* et *Restaurer*, et *Quitter Spicetify* quand Spicetify est trouvé |
| Thèmes | Les thèmes installés et leurs couleurs ; un seul est actif à la fois |
| Extensions | Les extensions installées, activées ou non, avec leurs réglages |
| Compatibilité | Le rapport de `doctor` : tes mods vont-ils avec le Spotify installé |
| Réparation auto | Le service en arrière-plan et ce qu'il a fait récemment |
| Proposer | Envoyer un de tes mods à la galerie |
| Terminal | Lance les commandes ci-dessous |

Sous Windows, l'appli reste dans la zone de notification. Fermer sa fenêtre n'arrête pas la réparation automatique.

![L'onglet Thèmes de l'appli spacetify : les couleurs d'origine de Spotify, et le thème Midnight, actif et vérifié, avec ses six couleurs](/img/app/fr-themes.webp)

## Les commandes

Tape `spacetify` tout seul pour ouvrir un menu interactif (flèches, Entrée, `q` pour quitter). Chaque action existe aussi en commande :

| Commande | Ce qu'elle fait |
| --- | --- |
| `spacetify status` | Où est Spotify, sa version, et qui l'a modifié |
| `spacetify backup` | Sauvegarder l'interface d'origine, sans rien changer |
| `spacetify apply` | Sauvegarder, puis injecter (sans risque à relancer) |
| `spacetify restore` | Remettre le fichier d'origine, vérifié par empreinte |
| `spacetify launch` | Lancer Spotify |
| `spacetify launch --live` | Lancer Spotify et injecter sans toucher aucun fichier |
| `spacetify list` | Les thèmes et extensions installés |
| `spacetify install DOSSIER` | Installer un thème ou une extension, et l'activer |
| `spacetify uninstall ID` | Supprimer un thème ou une extension installé |
| `spacetify enable ID` | Activer une extension, ou choisir un thème comme actif |
| `spacetify disable ID` | Désactiver une extension ou le thème actif |
| `spacetify theme ID` | Choisir le thème actif (`none` pour celui de Spotify) |
| `spacetify doctor` | Vérifier les mods actifs avec le Spotify installé |
| `spacetify leave-spicetify` | Passer de Spicetify à spacetify, voir [Quitter Spicetify](/fr/docs/spicetify/) |
| `spacetify new TYPE ID` | Créer un thème ou une extension, prêt à modifier |
| `spacetify dev DOSSIER` | Lancer un mod dans Spotify, rechargé à chaque enregistrement |
| `spacetify service …` | Réparation automatique après les mises à jour, voir [Réparation automatique](/fr/docs/repair/) |

Options utiles : `--yes` ferme Spotify sans demander, `--lang en|fr` choisit la langue, `--spotify-path DOSSIER` indique une installation à un autre endroit, `-v` affiche les journaux.

L'interface est en français et en anglais. Par défaut, elle suit la langue du système.

## Thèmes et extensions

Le plus simple pour avoir des mods, c'est la [galerie dans Spotify](/fr/docs/gallery/). Un mod que tu as fait ou téléchargé toi-même s'installe depuis son dossier :

```sh
spacetify install examples/themes/midnight
spacetify install examples/extensions/hello-badge
spacetify doctor
spacetify apply
```

Un seul thème est actif à la fois ; autant d'extensions que tu veux peuvent être activées. Les changements apparaissent dans Spotify après le prochain `apply` (ou `launch --live`). Une fois les mods appliqués, le service en arrière-plan le fait aussi pour toi : il applique tout changement la prochaine fois que Spotify est fermé. `restore` retire tout.

Un mod installé à la main est marqué *Non vérifié* : seuls les mods de la galerie, inchangés depuis leur acceptation, sont marqués *Vérifié*.

## Le mode live

`spacetify launch --live` lance Spotify avec un port de débogage limité à `127.0.0.1` et garde le terminal attaché. Rien n'est écrit sur le disque, mais tant que Spotify tourne, n'importe quel programme de ton ordinateur pourrait utiliser ce port pour le contrôler. Utilise-le si tu comprends ce compromis.

## Règles de sécurité

- Rien n'est modifié pendant que Spotify tourne. On te propose de le fermer.
- Si Spicetify a modifié Spotify, spacetify ne change rien et explique comment passer de l'un à l'autre. Les restes inactifs de Spicetify sont signalés et laissés tels quels, jusqu'à ce que tu choisisses de [quitter Spicetify](/fr/docs/spicetify/).
- Les versions Microsoft Store et Snap de Spotify sont en lecture seule, et détectées comme telles.
