---
title: Écrire une extension
description: Créer une extension spacetify en JavaScript : l'API spacetify, le lecteur, la bibliothèque, les éléments d'interface et les raccourcis.
---

Une extension spacetify ajoute un comportement à Spotify en JavaScript. C'est un dossier avec un manifeste et un script. Un exemple complet est dans [`examples/extensions/hello-badge`](https://github.com/spacetify-mod/spacetify/tree/main/examples/extensions/hello-badge).

```text
hello-badge/
  extension.toml   obligatoire : nom, version, sélecteurs, réglages…
  main.js          obligatoire : le code
```

## En commencer une

```sh
spacetify new extension mon-extension   # crée le dossier mon-extension, prêt à modifier
spacetify dev mon-extension             # la lance dans Spotify, la recharge à chaque enregistrement
```

`spacetify new` écrit un manifeste, un `main.js` qui fait déjà quelque chose (un bouton qui ouvre une fenêtre), et deux fichiers pour ton éditeur : `spacetify.d.ts` décrit toute l'API, et `jsconfig.json` dit aux éditeurs comme VS Code de s'en servir. Ils proposent alors `spacetify.player.…` pendant que tu tapes et soulignent les erreurs. spacetify ne lit jamais ces deux fichiers, et la galerie les laisse de côté.

`spacetify dev` installe l'extension, lance Spotify en mode live et surveille le dossier : à chaque enregistrement, l'extension est vérifiée et réinstallée, et l'interface de Spotify se recharge en une seconde ou deux, sans redémarrer Spotify. Un enregistrement qui casse le manifeste est signalé dans le terminal, et Spotify garde la dernière bonne version. Ferme Spotify pour arrêter. Comme `launch --live`, il donne à Spotify un port de débogage sur `127.0.0.1` pendant qu'il tourne.

Sans `dev` :

```sh
spacetify install chemin/vers/mon-extension   # la copie et l'active
spacetify doctor                              # vérifie ses sélecteurs avec ton Spotify
spacetify apply                               # la lance dans Spotify
```

Après avoir modifié tes fichiers, relance `spacetify install` : il remplace la copie installée. `spacetify disable <id>` la désactive, et `spacetify restore` retire tout de Spotify.

## extension.toml

```toml
id = "hello-badge"              # unique, lettres minuscules, chiffres et tirets
name = "Hello badge"            # affiché à l'utilisateur
version = "1.0.0"               # MAJEURE.MINEURE.CORRECTIF
author = "Ton nom"
description = "Shows a badge."  # facultatif
spacetify = ">=0.2.0"           # versions de spacetify avec lesquelles cette extension marche

# Chaque sélecteur dont ton code a besoin. `spacetify doctor` les vérifie.
selectors = ['[data-testid="now-playing-bar"]']

# Réglages, lus et écrits depuis ton code. Facultatif.
[settings.text]
type = "string"                 # "boolean", "number", "string" ou "choice"
default = "spacetify ✓"
label = "Badge text"            # facultatif

[settings.side]
type = "choice"
choices = ["left", "right"]
default = "right"
```

Les champs inconnus sont refusés, pour attraper les fautes de frappe. L'identifiant `none` est réservé.

**Déclare tes sélecteurs.** spacetify ne peut pas lire ton code pour les trouver : `doctor` ne connaît que ceux listés ici. Liste chaque sélecteur que tu passes à `waitFor`, `observe` ou `querySelector`.

**Choisis des sélecteurs stables.** Préfère les attributs `data-testid` et les variables de couleur de Spotify. Évite les noms de classes générés comme `.gyQ3lHdZrOLMpQhHd2rw` et les attributs traduits comme `aria-label`. Le [guide des thèmes](/fr/docs/themes/) explique pourquoi, chiffres à l'appui.

## main.js

Ton code s'exécute une fois la page de Spotify chargée, dans une fonction qui reçoit un argument : `spacetify`, un objet d'API rien qu'à toi.

```js
spacetify.waitFor('[data-testid="now-playing-bar"]').then((bar) => {
  spacetify.log.info("player bar found", bar);
});
```

Du JavaScript moderne tout simple, sans modules ni étape de compilation : le fichier est injecté tel quel. Limite : 1 Mio.

### Isolation

Chaque extension tourne à part. Si ton code lance une erreur, au démarrage ou plus tard dans un rappel, l'erreur est notée sous le nom de ton extension, et Spotify, le thème et les autres extensions continuent de marcher. Une extension qui échoue 25 fois est arrêtée : ses rappels ne sont plus appelés et ses styles sont retirés.

Le moteur attrape les erreurs lancées au démarrage, dans les rappels de l'API, dans les promesses rendues à l'API, et les erreurs non attrapées qui viennent de ton fichier. Les erreurs dans tes propres écouteurs d'événements sont attrapées aussi, tant que ton code ne les avale pas.

## L'API `spacetify`

### `spacetify.waitFor(selector, options?) → Promise<Element>`

Se résout avec le premier élément qui correspond à `selector`, dès qu'il existe. Échoue après `options.timeout` millisecondes (`30000` par défaut, `0` attend sans fin). Un sélecteur invalide lance une erreur tout de suite.

```js
const bar = await spacetify.waitFor('[data-testid="now-playing-bar"]');
```

### `spacetify.observe(selector, callback) → stop()`

Appelle `callback(element)` une fois pour chaque élément qui correspond à `selector` : ceux déjà sur la page, puis chaque nouveau, tant que Spotify tourne. Spotify redessine des parts de son interface quand tu changes de page ; les nouveaux éléments sont retrouvés. Renvoie une fonction qui arrête d'observer.

```js
spacetify.observe('[data-testid="play-button"]', (button) => {
  button.style.outline = "2px solid var(--essential-bright-accent)";
});
```

Les vérifications sont regroupées et lancées au plus toutes les 100 ms : observer ne coûte presque rien.

### `spacetify.onNavigate(callback) → stop()`

Appelle `callback(path)` quand Spotify affiche une autre page, par exemple `/playlist/37i9dQZF1DXcBWIGoYBM5M`.

### `spacetify.currentPath() → string` et `spacetify.navigate(target)`

`currentPath()` donne la page qu'affiche Spotify. Dans l'appli de bureau, l'adresse de la page reste toujours `/index.html` : utilise ceci plutôt que `location`. `navigate` affiche une autre page, à partir d'un chemin (`"/search"`) ou d'une URI Spotify (`"spotify:album:1XslIirSxfAhhxRdn4Li9t"`).

### `spacetify.addStyle(css) → remove()`

Ajoute du CSS à la page, après les styles de Spotify. Renvoie une fonction qui le retire. Les styles sont retirés automatiquement si l'extension est arrêtée.

### `spacetify.settings`

Les réglages déclarés dans `extension.toml`. Les valeurs sont enregistrées dans Spotify : elles survivent aux redémarrages et aux mises à jour. Une valeur absente ou invalide donne la valeur par défaut.

| Méthode | Ce qu'elle fait |
| --- | --- |
| `get(name)` | La valeur actuelle |
| `set(name, value)` | Enregistre une valeur ; lance une erreur si le type ne correspond pas |
| `reset(name?)` | Revient à la valeur par défaut, pour un réglage ou tous |
| `all()` | Toutes les valeurs, dans un objet |
| `onChange((name, value) => …)` | Appelé après `set` ou `reset` ; renvoie `stop()` |
| `definitions` | Les réglages tels que déclarés dans le manifeste |

L'appli de bureau affiche chaque réglage déclaré dans son onglet Extensions (avec `label`), et enregistre les valeurs choisies dans le `config.toml` de spacetify, sous `[settings.<id>]`. Au prochain démarrage de Spotify après un apply, les valeurs changées dans l'appli remplacent celles enregistrées dans Spotify ; un réglage remis à zéro dans l'appli revient à sa valeur par défaut. Les valeurs fixées avec `set()` depuis tes propres commandes restent jusqu'à ce que l'appli les change à nouveau : les deux peuvent cohabiter.

### `spacetify.player`

Ce qui joue, et comment le contrôler.

```js
await spacetify.player.ready();             // Spotify trouve son lecteur un instant après le démarrage
const now = spacetify.player.state();       // { track, isPlaying, position, duration, … }
spacetify.player.onTrackChange((track) => spacetify.log.info("now playing", track && track.name));
await spacetify.player.addToQueue("spotify:track:6rqhFgbbKwnb9MLmUQDhG6");
```

| Membre | Ce qu'il fait |
| --- | --- |
| `available` | `false` si ce Spotify cache son lecteur (voir plus bas) |
| `ready(timeout?)` | Se résout une fois le lecteur utilisable |
| `state()` | Ce qui joue maintenant, ou `null` avant que le lecteur soit prêt |
| `onChange(callback)` | Appelé à chaque changement : titre, pause, position, aléatoire… |
| `onTrackChange(callback)` | Appelé avec le nouveau titre quand un autre commence |
| `onVolumeChange(callback)` | Appelé avec le nouveau volume, de 0 à 1 |
| `play()`, `pause()`, `togglePlay()` | Lance ou arrête la lecture |
| `next()`, `previous()` | Passe au suivant ou au précédent |
| `seek(milliseconds)` | Va à une position |
| `setShuffle(on)` | `true` ou `false` |
| `setRepeat(mode)` | `"off"`, `"context"` (l'album ou la playlist) ou `"track"` |
| `playUri(uri)` | Lit un titre, un album, une playlist… |
| `playTracks(uris)` | Lit une liste de titres dans cet ordre, comme une playlist (10 000 au plus ; la file d'attente n'en garde qu'environ 80) |
| `getVolume()`, `setVolume(volume)` | De 0 à 1 |
| `queue()` | `{ current, queued, next }` : ce qui joue, ce qui a été ajouté avec *Ajouter à la file d'attente*, ce qui vient ensuite |
| `addToQueue(uris)` | Une URI ou une liste |
| `removeFromQueue(uris)` | Retire des titres ajoutés à la file d'attente |
| `clearQueue()` | Vide ce qui a été ajouté à la file d'attente |

`state()` donne `track` (`uri`, `name`, `type`, `duration`, `artists`, `album`, `image`, `isLocal`, `isExplicit`), `context` (l'album ou la playlist en cours), `isPlaying`, `isPaused`, `position` et `duration` en millisecondes, `shuffle`, `repeat` et `speed`. Chaque action renvoie une promesse. Les rappels et les promesses sont isolés comme le reste de l'API.

**Comment il reste fiable.** Spotify confie son lecteur à sa propre interface ; spacetify le trouve par ce qu'il sait faire, jamais par les noms générés du code de Spotify, et ne change rien dans Spotify. Ton extension ne voit que l'API de spacetify ci-dessus : si une mise à jour de Spotify déplace le lecteur, spacetify est corrigé à un seul endroit et ton extension continue de marcher sans changement.

**Plan B.** En attendant, `available` vaut `false` et le lecteur marche à partir de ce qui est à l'écran : ses boutons et ses barres, trouvés par leur `data-testid`. `state()` (titre, artistes, album, pochette, position, durée, lecture, aléatoire, répétition), les événements de changement, de titre et de volume, `play`, `pause`, `togglePlay`, `next`, `previous`, `seek`, `setShuffle`, `setRepeat`, `getVolume` et `setVolume` continuent de marcher. Seuls `playUri`, `playTracks` et la file d'attente échouent, avec une erreur claire. `ready()` se résout dans tous les cas.

### `spacetify.library`

```js
const tracks = await spacetify.library.tracks("spotify:playlist:37i9dQZF1DXcBWIGoYBM5M");
spacetify.log.info(tracks.length, "tracks");
```

`library.tracks(uri)` donne tous les titres d'une playlist (`spotify:playlist:…`) ou des Titres likés (`spotify:collection:tracks`), dans l'ordre, lus page par page depuis les services qu'utilisent les pages de Spotify (20 000 au plus). Chaque titre a les mêmes champs que `player.state().track`. Les titres qui ne peuvent pas être lus ici sont laissés de côté. Les autres URI (albums, artistes) sont refusées : lis-les, puis lis `player.queue()`. Comme la file d'attente, il a besoin des services du lecteur de Spotify (`player.available`).

### `spacetify.ui`

Des éléments d'interface tout prêts, dessinés dans le style de Spotify et aux couleurs du thème. Chacun est retiré si l'extension est arrêtée.

```js
const page = spacetify.ui.page({
  render(container) {
    container.innerHTML = "<h1>My page</h1>";
  },
});
spacetify.ui.topbarButton({ label: "My page", icon: '<svg viewBox="0 0 16 16">…</svg>', onClick: () => page.open() });
spacetify.ui.contextMenuItem({
  label: "Log the link",
  when: (target) => target.type === "track",
  onClick: (target) => spacetify.log.info(target.uri),
});
```

| Fonction | Ce qu'elle ajoute |
| --- | --- |
| `topbarButton(options)` | Un bouton dans la barre du haut, après les flèches précédent et suivant |
| `playbarButton(options)` | Un bouton dans la barre de lecture, avant le bouton des paroles |
| `contextMenuItem(options)` | Une entrée à la fin du menu du clic droit de Spotify |
| `popup(options)` | Une fenêtre par-dessus Spotify, fermée par ×, Échap ou un clic à côté |
| `page(options)` | Une page à elle, dans la vue principale de Spotify |

- **Les boutons** prennent `label` (affiché au survol), `onClick` et un `icon` facultatif : un seul élément `<svg>`, dessiné avec `currentColor` (sans lui, la première lettre du label s'affiche). Ils renvoient `{ element, setLabel, setActive, remove }` ; `setActive(true)` affiche le bouton dans la couleur d'accent.
- **Les entrées du clic droit** prennent `label`, `onClick(target)`, et en option `icon` et `when(target)`, qui cache l'entrée quand il renvoie faux. `target` est ce qui a reçu le clic droit : `{ uri, uris, type, contextUri }`, où `uris` contient chaque élément sélectionné et `type` vaut `"track"`, `"album"`, `"playlist"`, `"artist"`…
- **Les fenêtres** prennent `title`, `content` (du texte ou un élément à toi), `width` en pixels et `onClose`. Elles renvoient `{ element, close }`.
- **Les pages** prennent `render(container)`, appelé à chaque ouverture de la page, et un `name` facultatif pour en avoir plusieurs. `render` peut renvoyer une fonction, appelée à la fermeture de la page. La page vit à `/spacetify/<id de l'extension>` (ou `/spacetify/<id de l'extension>/<name>`) : les flèches précédent et suivant de Spotify marchent avec elle, et la barre latérale et la barre de lecture restent. Elle renvoie `{ path, isOpen, open, remove }`.

### `spacetify.keyboard.add(shortcut, callback, options?) → stop()`

Un raccourci clavier, comme `"ctrl+shift+k"`, `"alt+arrowleft"` ou `"f2"`. Les touches de modification sont `ctrl`, `shift`, `alt` et `meta` (`cmd`). Les lettres et les chiffres correspondent aussi par leur place sur le clavier : les raccourcis marchent avec toutes les dispositions. Il ne se déclenche pas pendant la saisie dans un champ de texte, sauf si `options.inInputs` vaut `true`. Quand il se déclenche, Spotify ne voit pas les touches.

### `spacetify.log.info / warn / error(...values)`

Écrit dans la console de Spotify, précédé de `[spacetify:<id>]`. Les 300 dernières lignes, toutes extensions confondues, sont gardées et se lisent avec `__spacetify.logs()`.

### Informations

- `spacetify.version` : la version de spacetify.
- `spacetify.mode` : `"file"` après `apply`, `"live"` avec `launch --live`.
- `spacetify.extension` : `{ id, name, version }` de ton manifeste.

### Déboguer

Dans la console de Spotify (voir le [guide des thèmes](/fr/docs/themes/) pour l'ouvrir en mode live) :

```js
__spacetify.extensions()   // [{ id, name, version, status, errors }]
__spacetify.logs()         // les dernières lignes du journal de spacetify et de chaque extension
```

`status` vaut `loading`, `running`, `failed` (elle a lancé une erreur au démarrage, ou son fichier a une erreur de syntaxe) ou `stopped` (trop d'erreurs).

## Montrer ton mod dans la galerie

Un dossier `showcase/` facultatif donne à ton extension des images, une description plus longue et des tags dans la galerie. Il marche exactement comme pour les thèmes : voir [Montrer ton mod dans la galerie](/fr/docs/themes/#montrer-ton-mod-dans-la-galerie).

## Venir de Spicetify

Les extensions Spicetify utilisent `Spicetify.Player`, `Spicetify.Platform` et React, que Spicetify crée en réécrivant le code de Spotify. spacetify ne réécrit jamais le code de Spotify : ces extensions ne peuvent pas tourner telles quelles, mais presque tout ce qu'elles font a un équivalent.

| Spicetify | spacetify |
| --- | --- |
| `Spicetify.Player.play`, `pause`, `next`, `seek`… | `spacetify.player.play`, `pause`, `next`, `seek`… |
| `Spicetify.Player.data`, l'événement `songchange` | `player.state()`, `player.onTrackChange` |
| `Spicetify.addToQueue`, `Platform.PlayerAPI` | `player.addToQueue`, `player.queue()` |
| `Platform.PlaylistAPI.getContents`, `LibraryAPI.getTracks` | `library.tracks(uri)` |
| `Spicetify.Platform.History.push`, `listen` | `spacetify.navigate`, `spacetify.onNavigate` |
| `Spicetify.Topbar.Button`, `Playbar.Button` | `ui.topbarButton`, `ui.playbarButton` |
| `Spicetify.ContextMenu.Item` | `ui.contextMenuItem` |
| `Spicetify.PopupModal.display` | `ui.popup` |
| `Spicetify.Mousetrap.bind` | `keyboard.add` |
| une appli personnalisée | `ui.page` |

Remplace les noms de classes générés par des sélecteurs `data-testid`, et les composants React par de simples éléments.
