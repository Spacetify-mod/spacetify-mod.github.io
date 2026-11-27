---
title: Leaving Spicetify
description: Move from Spicetify to spacetify in one click, with your colour schemes and the gallery equivalents of your extensions.
---

When Spicetify is found, the app's Home page offers to leave it (or run `spacetify leave-spicetify`). It shows what will happen first, then does it in one click.

![The Home page of the spacetify app with the Leave Spicetify panel: it lists what will happen to Spotify, to a Sleek theme and to three extensions](/img/app/en-home.webp)

## What happens

- **Spotify.** If Spicetify modifies it, its original interface comes back from Spicetify's own backup, but only if that backup was made from the installed version of Spotify. Otherwise nothing is touched and you are told to run `spicetify restore` or reinstall Spotify. The folders Spicetify unpacked inside Spotify (`Apps/xpui`, `Apps/login`) are removed once Spotify no longer uses them.
- **Themes.** Every colour scheme of the themes in Spicetify's folder becomes a spacetify theme (their ids start with `spicetify-`), and the one Spicetify showed becomes the active theme. Only the colours come along: Spicetify's `user.css` relies on changes it makes to Spotify's code. A theme chosen in Spicetify's Marketplace lives in Spotify's page, not in a file: the gallery imports its colours the next time Spotify starts.
- **Extensions.** Those with an equivalent in the gallery (Full App Display, Trashbin, Bookmark…) are installed from it and turned on; the others are listed. Spicetify's Marketplace is replaced by the gallery.
- Then the mods are applied and Spotify opens again.

Spicetify itself stays installed, unused: none of its own files are deleted.

## Why Spicetify mods do not run as they are

Spicetify rewrites Spotify's code to add its own hooks (`Spicetify.Player`, `Spicetify.Platform`, classes such as `.main-nowPlayingBar-container`). Those rewrites are what break at each Spotify update. spacetify never rewrites Spotify's code, so it cannot run these mods unchanged. The gallery has remade Spicetify's official themes and extensions, credited to their authors, on hooks that survive updates.

To carry a mod over yourself, see *Coming from Spicetify* in [Write a theme](/docs/themes/#coming-from-spicetify) and [Write an extension](/docs/extensions/#coming-from-spicetify).
