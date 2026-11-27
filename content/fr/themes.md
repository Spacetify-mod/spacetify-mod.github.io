---
title: Écrire un thème
description: Créer un thème spacetify : couleurs, CSS, images et polices, sur des repères qui survivent aux mises à jour de Spotify.
---

Un thème spacetify change l'apparence de Spotify. C'est un dossier avec un manifeste et un fichier de couleurs, une feuille de style, ou les deux. Un exemple complet est dans [`examples/themes/midnight`](https://github.com/spacetify-mod/spacetify/tree/main/examples/themes/midnight).

```text
midnight/
  theme.toml    obligatoire : nom, version, auteur…
  colors.toml   facultatif : les couleurs de Spotify, remplacées
  theme.css     facultatif : tout autre CSS
  assets/       facultatif : images et polices utilisées par theme.css
  showcase/     facultatif : images et texte pour la page de la galerie
```

Il faut au moins `colors.toml` ou `theme.css`.

## L'essayer

```sh
spacetify new theme mon-theme   # crée le dossier mon-theme, prêt à modifier
spacetify dev mon-theme         # l'affiche dans Spotify, le recharge à chaque enregistrement
```

`spacetify dev` lance Spotify en mode live et recharge le thème en une seconde ou deux à chaque fois que tu enregistres un fichier, sans redémarrer Spotify. Ferme Spotify pour arrêter. Le [guide des extensions](/fr/docs/extensions/#en-commencer-une) donne les détails. Sans lui :

```sh
spacetify install chemin/vers/mon-theme   # le copie et le choisit comme thème actif
spacetify doctor                          # le vérifie avec ton Spotify
spacetify apply                           # l'affiche dans Spotify
```

Après avoir modifié tes fichiers, relance `spacetify install` : il remplace la copie installée. `spacetify theme none` revient à l'apparence de Spotify, et `spacetify restore` retire tout de Spotify.

## Règle numéro un : n'utiliser que des repères stables

Les feuilles de style de Spotify sont générées. La plupart des noms de classes ressemblent à `.gyQ3lHdZrOLMpQhHd2rw` ou `.e-10860-button` : ils ne veulent rien dire et peuvent changer à n'importe quelle mise à jour. Les outils qui s'en servent cassent toutes les quelques semaines.

Nous avons comparé deux vraies versions de Spotify (1.3.5.3058 et 1.3.6.1921) pour voir ce qui survit à une mise à jour :

| Repère | Nombre | Toujours là après la mise à jour | L'utiliser ? |
| --- | --- | --- | --- |
| Variables de couleur (`--background-base`, …) | 410 | 100 % | Oui, en premier |
| Attributs `data-testid` | 321 | 99,7 % | Oui |
| Classes lisibles (`.encore-dark-theme`, …) | ~20 | 100 % | Oui |
| Classes générées (`.gyQ3lHdZrOLMpQhHd2rw`) | 5 476 | 99,4 %, sans garantie | Non |
| Classes versionnées (`.e-10860-button`) | 796 | 100 %, renommées ensemble | Non |
| `aria-label` | 556 | traduits dans chaque langue | Non |

Donc, par ordre de préférence :

1. **Les variables de couleur**, avec `colors.toml`. Toutes les couleurs de l'interface en viennent.
2. **Les attributs `data-testid`**, comme `[data-testid="now-playing-bar"]`. Spotify s'en sert pour ses propres tests, ils sont donc gardés exprès.
3. **Quelques classes lisibles** : `encore-dark-theme`, les classes `encore-*-set`, `main-view-container`, `NowPlayingView`, `YourLibraryX`.

Évite `aria-label` et `title` dans les sélecteurs : leur texte change avec la langue de Spotify, donc un thème écrit pour l'anglais ne marcherait pas en français.

`spacetify doctor` vérifie chaque sélecteur de ton thème et te dit lesquels manquent, sont générés ou impossibles à vérifier.

Pour trouver un `data-testid`, lance Spotify avec `spacetify launch --live -v`. Le journal affiche le port de débogage ; ajoute `127.0.0.1:<port>` dans *Configure* sur `chrome://inspect` dans Chrome, et tu peux inspecter la page de Spotify comme une page web. Le port n'existe qu'en mode live.

## theme.toml

```toml
id = "midnight"                 # unique, lettres minuscules, chiffres et tirets
name = "Midnight"               # affiché à l'utilisateur
version = "1.0.0"               # MAJEURE.MINEURE.CORRECTIF
author = "Ton nom"
description = "Deep blue backgrounds with a violet accent."   # facultatif
spacetify = ">=0.2.0"           # versions de spacetify avec lesquelles ce thème marche
```

Les champs inconnus sont refusés, pour attraper les fautes de frappe. L'identifiant `none` est réservé.

## colors.toml

Le système de design de Spotify, Encore, donne à chaque partie de l'interface un *jeu de couleurs*, et à chaque jeu les mêmes *jetons de couleur*. `colors.toml` remplace des jetons dans les jeux que tu nommes. Tout ce que tu laisses de côté garde la couleur de Spotify.

```toml
[base]
background-base = "#0f1020"
essential-bright-accent = "#a78bfa"

[bright-accent]
background-base = "#a78bfa"
```

Les couleurs s'écrivent `#rgb`, `#rgba`, `#rrggbb` ou `#rrggbbaa`. L'appli de bureau utilise toujours le thème sombre de Spotify, c'est donc à lui que s'appliquent ces couleurs.

### Les jeux

| Jeu | Utilisé pour |
| --- | --- |
| `base` | presque tout : panneaux, texte, icônes |
| `app-frame` | le cadre autour des panneaux (noir par défaut) |
| `bright-accent` | les boutons d'accent, comme le gros bouton lecture |
| `muted-accent` | les éléments d'accent plus discrets |
| `positive`, `positive-subdued` | les messages de réussite |
| `negative`, `negative-subdued` | les erreurs |
| `warning`, `warning-subdued` | les avertissements |
| `announcement`, `announcement-subdued` | les bandeaux d'information |
| `inverted`, `inverted-dark`, `inverted-light` | les éléments dessinés en couleurs inversées |
| `over-media` | les commandes dessinées par-dessus les images et les vidéos |

### Les jetons

| Jeton | Ce qu'il colore |
| --- | --- |
| `background-base`, `background-highlight`, `background-press` | les fonds : normal, survol, clic |
| `background-elevated-base`, `-elevated-highlight`, `-elevated-press` | les cartes, menus et fenêtres |
| `background-tinted-base`, `-tinted-highlight`, `-tinted-press` | les fonds translucides |
| `text-base`, `text-subdued` | le texte principal et secondaire |
| `text-bright-accent`, `text-positive`, `text-negative`, `text-warning`, `text-announcement` | le texte coloré |
| `essential-base`, `essential-subdued` | les icônes, bordures, curseurs |
| `essential-bright-accent`, `essential-positive`, `essential-negative`, `essential-warning`, `essential-announcement` | les icônes et barres colorées |
| `decorative-base`, `decorative-subdued` | les décorations et séparateurs |

Les noms `-elevated-` et `-tinted-` ci-dessus sont des raccourcis pour `background-elevated-base` et ainsi de suite.

## theme.css

N'importe quel CSS, injecté après les styles de Spotify. Utilise les variables ci-dessus pour rester accordé à `colors.toml` :

```css
[data-testid="now-playing-bar"] {
  border-top: 1px solid var(--essential-bright-accent);
}
```

Le fichier est vérifié avant d'être injecté. Sont refusés, avec le numéro de ligne : les commentaires, chaînes ou accolades non fermés, et `@import` (mets tout dans `theme.css`). Limite : 1 Mio.

Tu peux définir tes propres variables. `doctor` ne vérifie que celles qu'il ne te voit pas définir.

### Images et polices

Mets-les dans `assets/` et indique-les avec un chemin relatif :

```css
@font-face {
  font-family: "Ma Police";
  src: url("assets/ma-police.woff2");
}
.main-view-container {
  background-image: url("assets/etoiles.svg");
}
```

spacetify les intègre dans la feuille de style : elles marchent pareil avec `apply` et avec `launch --live`. Formats acceptés : png, jpg, gif, webp, svg, woff, woff2, ttf, otf. Limite : 2 Mio par fichier, 10 Mio pour tout le thème. Les adresses distantes (`https://…`) sont laissées telles quelles, mais Spotify peut les bloquer.

## Montrer ton mod dans la galerie

La galerie montre chaque mod sous forme de carte, et sur une page à lui quand on clique dessus. Un dossier `showcase/` facultatif les remplit. Il marche pareil pour les thèmes et les extensions, et il n'est jamais mis dans Spotify : il n'est montré que dans la galerie.

```text
mon-theme/
  showcase/
    1-home.png      images, dans l'ordre des noms : la première est la couverture de la carte
    2-playlist.png
    about.md        une description plus longue, en anglais
    about.fr.md     la même en français (facultatif)
    showcase.toml   tags = ["dark", "pastel"]
```

- **Images** : png, jpg, webp ou gif, 6 au plus, 1 Mio chacune. Les images larges (16:9, comme 1600 × 900) rendent le mieux. Un clic sur une image l'affiche en grand.
- **`about.md`** : jusqu'à 16 Kio de Markdown simple : titres `#`, paragraphes, listes, `**gras**`, `*italique*`, `` `code` ``, citations et `[liens](https://…)` (https seulement). Le HTML est affiché comme du texte brut, et les images ne peuvent pas aller dans le texte : mets-les dans le dossier. Quand Spotify est en français, `about.fr.md` est affiché s'il existe.
- **Tags** : 6 au plus, en lettres minuscules, chiffres et `-`, 20 caractères au plus. On peut les chercher.

Fais attention à ce que montrent tes images : une capture de ton Spotify montre ta bibliothèque, tes playlists et ta photo de compte. Utilise un compte de test, ou recadre-les.

Chaque fichier du showcase reçoit son empreinte SHA-256 dans la liste de la galerie, comme les fichiers du mod, et elle est vérifiée quand la galerie le télécharge. Le robot le relit comme le reste du mod : tout autre fichier dans `showcase/` bloque la demande.

## Venir de Spicetify

`spacetify leave-spicetify` (ou *Quitter Spicetify* sur la page Accueil de l'appli) importe pour toi les couleurs de tes thèmes Spicetify, avec la correspondance ci-dessous. Pour adapter un thème à la main :

- `color.ini` se transpose bien dans `colors.toml` : par exemple `main` → `background-base`, `text` → `text-base`, `subtext` → `text-subdued`, `button` → `essential-bright-accent`.
- `user.css` ne se transpose en général pas. Ses sélecteurs, comme `.main-nowPlayingBar-container`, n'existent que parce que Spicetify réécrit le code de Spotify pour les ajouter, et spacetify ne réécrit jamais le code de Spotify. Remplace-les par des sélecteurs `data-testid` ; `spacetify doctor` liste ceux qui n'existent pas.
