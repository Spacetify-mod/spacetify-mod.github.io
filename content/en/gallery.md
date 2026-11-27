---
title: The gallery
description: Browse and install themes and extensions inside Spotify, and send your own mods to the gallery.
---

Once mods are applied, Spotify shows the spacetify logo next to its back and forward arrows. It opens a page over the whole window where you browse the themes and extensions of the official list, install them and turn them on or off, without leaving Spotify. *Back to Spotify*, the logo again, Spotify's back arrow or <kbd>Esc</kbd> close it.

The same list is on this website: [browse the gallery](/gallery/).

## Installing from the gallery

A theme shows at once. Extensions need Spotify to restart: the *Restart Spotify* button closes it, applies them and opens it again in a few seconds (or it is done the next time you close Spotify).

The page needs the [background service](/docs/repair/), which does the work:

- The list is one file in the gallery's own repository: [`gallery/index.json`](https://github.com/spacetify-mod/gallery/blob/main/gallery/index.json) in [spacetify-mod/gallery](https://github.com/spacetify-mod/gallery). It is downloaded when you open the gallery, kept for 10 minutes, and kept on disk to show something when GitHub cannot be reached.
- A mod is downloaded only when you click *Install*. Every file must have the SHA-256 written in the list, then the mod is checked like any other mod before it is installed. If anything differs, nothing is installed.
- Files are read from `raw.githubusercontent.com`. If GitHub refuses or cannot be reached, the same files come from the jsDelivr mirror (`cdn.jsdelivr.net`): the hashes make a mirror as safe as GitHub.

## Submitting a mod

Anyone can send a theme or an extension. In the app, open **Submit** (the gallery's *Submit a mod* button leads there too), pick your mod and click *Prepare the request*:

1. The app runs the gallery's checks on your computer, puts the mod in a `.zip` in your Downloads folder and opens GitHub's request form in your browser, already filled in. You need a free GitHub account; spacetify itself sends nothing over the internet.
2. You drop the `.zip` into the form and send it.
3. A robot checks the mod again, with the ClamAV antivirus, and answers on the request with a security report.
4. A maintainer accepts or refuses it. You get GitHub's notification either way, with the reason if it is refused. An accepted mod shows in everyone's gallery within a few minutes.

Without the app, `spacetify gallery pack <folder>` makes the `.zip` and prints the form's link, and `spacetify gallery review <folder>` shows the security report.

Pictures, a longer description and tags for your mod's page go in a `showcase/` folder: see [Showing your mod in the gallery](/docs/themes/#showing-your-mod-in-the-gallery).

## What the robot checks

It only reads the files, it never runs them:

- that the mod is valid;
- that each file is what its name says, and that only allowed files are there (no program, archive, hidden file or link);
- known viruses, with ClamAV;
- invisible characters, and characters that reverse text;
- scrambled code, and code that builds code;
- every web address the mod contacts;
- access to the Spotify account, cookies, storage, clipboard or keyboard;
- scripts hidden in pictures;
- for an update, what changed since the accepted version.

Anything *blocking* stops the request until it is fixed. Anything *to look at* is decided by a maintainer, who gets a link to each line. No automatic check can prove code is safe: the report shows what a person must read.

## Trying another list

Set `SPACETIFY_GALLERY` to a folder (a copy of the gallery repository) or to a base URL to try another list, for example before publishing a change to it.
