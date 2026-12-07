---
title: Installer
description: Installer spacetify sous Windows, macOS ou Linux, en une ligne depuis un terminal ou avec l'installeur.
---

spacetify fonctionne sous Windows, macOS et Linux. Le plus rapide, c'est une ligne dans un terminal : elle télécharge la dernière version depuis GitHub, la vérifie avec son empreinte SHA-256, puis l'installe.

## En une ligne

### Windows

Ouvre **PowerShell** (pas besoin de le lancer en administrateur) et colle :

```powershell
iwr -useb https://raw.githubusercontent.com/spacetify-mod/spacetify/main/install.ps1 | iex
```

Il télécharge l'installeur Windows, le vérifie et l'ouvre : suis sa fenêtre. spacetify s'installe pour ton utilisateur seulement, sans droits administrateur.

### macOS et Linux

Ouvre un terminal et colle :

```sh
curl -fsSL https://raw.githubusercontent.com/spacetify-mod/spacetify/main/install.sh | sh
```

- **macOS** : il copie spacetify dans *Applications* et l'ouvre. Un seul fichier pour tous les Mac, Apple Silicon ou Intel.
- **Linux** : il installe le `.deb` avec apt (Ubuntu, Debian, Linux Mint, Pop!_OS…) ou le `.rpm` avec dnf (Fedora) ou zypper (openSUSE). Comme pour tout paquet système, ton mot de passe est demandé une fois. Processeurs Intel et AMD 64 bits seulement.

### Ce que font les scripts

Les deux scripts sont courts et se lisent avant de les lancer : [install.ps1](https://github.com/spacetify-mod/spacetify/blob/main/install.ps1) et [install.sh](https://github.com/spacetify-mod/spacetify/blob/main/install.sh). Ils :

1. demandent à GitHub la dernière version de `spacetify-mod/spacetify` ;
2. téléchargent le paquet pour ton système et le fichier `SHA256SUMS` publié avec ;
3. comparent le paquet avec son empreinte SHA-256. S'il diffère, rien n'est installé ;
4. l'installent de la façon habituelle pour ton système.

Pour installer une version précise plutôt que la dernière, définis `SPACETIFY_VERSION` :

```powershell
$env:SPACETIFY_VERSION = "v0.1.0"; iwr -useb https://raw.githubusercontent.com/spacetify-mod/spacetify/main/install.ps1 | iex
```

```sh
curl -fsSL https://raw.githubusercontent.com/spacetify-mod/spacetify/main/install.sh | SPACETIFY_VERSION=v0.1.0 sh
```

## Installeur Windows

Télécharge `spacetify_<version>_x64-setup.exe` depuis la [dernière version](https://github.com/spacetify-mod/spacetify/releases/latest) et ouvre-le. Son empreinte SHA-256 est dans `SHA256SUMS-windows.txt`, sur la même page.

Il installe pour ton utilisateur seulement, sans droits administrateur : l'appli, la commande `spacetify` (ajoutée à ton `Path`, elle marche donc dans tout nouveau terminal) et le service en arrière-plan. L'appli reste dans la zone de notification ; fermer sa fenêtre n'arrête pas la réparation automatique.

L'installeur n'est pas encore signé : la signature gratuite pour les projets open source (la [SignPath Foundation](https://signpath.org)) demande d'abord un projet qui a déjà publié quelques versions, elle viendra donc plus tard. D'ici là, quand l'installeur vient d'un navigateur, Windows SmartScreen affiche *Windows a protégé votre ordinateur*, comme pour tout nouveau programme. Clique sur *Informations complémentaires*, puis *Exécuter quand même*. Pour vérifier le fichier avant, compare le résultat de `Get-FileHash .\spacetify_*_x64-setup.exe` dans PowerShell avec sa ligne dans `SHA256SUMS-windows.txt`. Sur un Windows 11 neuf où le *Contrôle intelligent des applications* est activé, les programmes non signés sont bloqués d'office : la signature réglera ça. Si Microsoft Defender signale spacetify, voir [Antivirus](/fr/docs/safety/#antivirus).

## macOS

Télécharge le `.dmg` depuis la [dernière version](https://github.com/spacetify-mod/spacetify/releases/latest) (son empreinte SHA-256 est dans `SHA256SUMS-macos.txt`).

1. Ouvre le `.dmg` et glisse *spacetify* dans *Applications*. Lance-le depuis là : ailleurs, la réparation automatique pourrait ne pas retrouver son service après un redémarrage.
2. spacetify n'est pas signé par Apple, donc la première fois, macOS dit qu'il ne peut pas le vérifier. Clique sur *Terminé*, puis ouvre *Réglages Système > Confidentialité et sécurité*, descends et clique sur *Ouvrir quand même* à côté de spacetify. macOS s'en souvient.

La commande `spacetify` est dans l'appli, dans `/Applications/spacetify.app/Contents/MacOS/spacetify` ; l'onglet *Terminal* de l'appli l'utilise directement.

## Linux

Télécharge le `.deb` ou le `.rpm` depuis la [dernière version](https://github.com/spacetify-mod/spacetify/releases/latest) (leurs empreintes SHA-256 sont dans `SHA256SUMS-linux.txt`). Ouvre le fichier avec ta logithèque, ou dans un terminal :

```sh
sudo apt install ./spacetify_*_amd64.deb   # Ubuntu, Debian, Mint…
sudo dnf install ./spacetify-*.x86_64.rpm  # Fedora
```

Il installe l'appli, la commande `spacetify` et le service en arrière-plan dans `/usr/bin`, les mods d'exemple dans `/usr/lib/spacetify` et l'entrée du menu. spacetify lui-même tourne toujours avec ton utilisateur, sans droits administrateur.

## Mises à jour

Quand une nouvelle version sort, l'appli affiche un bandeau et le service en arrière-plan une notification, avec un bouton vers la page de téléchargement. Ils demandent à GitHub une fois par jour (une petite requête, rien sur toi n'est envoyé) et se désactivent dans les *Réglages* de l'appli. Rien n'est téléchargé ni installé tout seul : lance le nouvel installeur, ou relance la commande en une ligne. Il remplace l'ancienne version et garde tes mods, tes réglages et tes sauvegardes.

## Depuis le code source

Compile avec Rust 1.95 ou plus récent (installe-le avec [rustup](https://rustup.rs)) :

```sh
git clone https://github.com/spacetify-mod/spacetify
cd spacetify
cargo install --path crates/cli
cargo install --path crates/service   # pour la réparation automatique
```

Les deux programmes doivent être dans le même dossier (`cargo install` les met tous les deux dans `~/.cargo/bin`). L'appli de bureau a aussi besoin de Node.js, voir [apps/desktop/README.md](https://github.com/spacetify-mod/spacetify/blob/main/apps/desktop/README.md).

## Désinstaller

- **Windows** : désinstalle spacetify depuis *Paramètres > Applications*. Il propose d'abord de remettre Spotify d'origine, et garde tes mods et tes sauvegardes.
- **macOS** : lance `spacetify restore`, puis `spacetify service disable` (dans l'onglet *Terminal* de l'appli), puis mets l'appli à la corbeille.
- **Linux** : lance `spacetify restore` et `spacetify service disable`, puis désinstalle le paquet `spacetify`.

Tes mods et tes sauvegardes restent. Pour tout enlever, supprime les dossiers listés dans [Où vont les fichiers](/fr/docs/safety/#ou-vont-les-fichiers).
