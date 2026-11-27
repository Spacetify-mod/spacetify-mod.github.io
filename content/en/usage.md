---
title: Use spacetify
description: The desktop app, every spacetify command, and how themes and extensions are turned on and applied.
---

Everything spacetify does is in the desktop app, and everything is also a command. The app's *Terminal* tab runs the same commands, so you can switch between both.

## The desktop app

The app has a tab for each part:

| Tab | What it is for |
| --- | --- |
| Home | The state of Spotify, *Apply* and *Restore*, and *Leave Spicetify* when Spicetify is found |
| Themes | The installed themes and their colours; one is active at a time |
| Extensions | The installed extensions, turned on or off, with their settings |
| Compatibility | `doctor`'s report: whether your mods fit the installed Spotify |
| Auto repair | The background service and what it did lately |
| Submit | Send one of your mods to the gallery |
| Terminal | Runs the commands below |

On Windows, the app stays in the notification area. Closing its window does not stop the automatic repair.

![The Themes tab of the spacetify app: Spotify's own colours, and the Midnight theme, active and verified, with its six colours](/img/app/en-themes.webp)

## Commands

Run `spacetify` on its own to open an interactive menu (arrow keys, Enter, `q` to quit). Every action is also a command:

| Command | What it does |
| --- | --- |
| `spacetify status` | Where Spotify is, its version, and who modified it |
| `spacetify backup` | Back up the original interface, change nothing |
| `spacetify apply` | Back up, then inject (safe to run again) |
| `spacetify restore` | Put back the original file, verified by hash |
| `spacetify launch` | Start Spotify |
| `spacetify launch --live` | Start Spotify and inject without touching any file |
| `spacetify list` | Installed themes and extensions |
| `spacetify install DIR` | Install a theme or an extension, and turn it on |
| `spacetify uninstall ID` | Delete an installed theme or extension |
| `spacetify enable ID` | Turn an extension on, or make a theme active |
| `spacetify disable ID` | Turn an extension or the active theme off |
| `spacetify theme ID` | Choose the active theme (`none` for Spotify's own) |
| `spacetify doctor` | Check the active mods against the installed Spotify |
| `spacetify leave-spicetify` | Move from Spicetify to spacetify, see [Leaving Spicetify](/docs/spicetify/) |
| `spacetify new KIND ID` | Create a theme or an extension, ready to edit |
| `spacetify dev DIR` | Run a mod in Spotify, reloaded at each save |
| `spacetify service …` | Automatic repair after updates, see [Automatic repair](/docs/repair/) |

Useful options: `--yes` closes Spotify without asking, `--lang en|fr` picks the language, `--spotify-path DIR` points to a custom install, `-v` shows logs.

The interface is in English and French. By default it follows the system language.

## Themes and extensions

The easiest way to get mods is the [gallery inside Spotify](/docs/gallery/). A mod you made or downloaded yourself is installed from its folder:

```sh
spacetify install examples/themes/midnight
spacetify install examples/extensions/hello-badge
spacetify doctor
spacetify apply
```

One theme is active at a time; any number of extensions can be on. Changes show in Spotify after the next `apply` (or `launch --live`). Once mods have been applied, the background service also does it for you: it applies any change the next time Spotify is closed. `restore` takes everything out again.

A mod installed by hand shows as *Not verified*: only mods from the gallery, unchanged since they were accepted, show as *Verified*.

## Live mode

`spacetify launch --live` starts Spotify with a remote debugging port bound to `127.0.0.1` and keeps the terminal attached. Nothing is written to disk, but while Spotify runs, any program on your computer could use that port to control it. Use it if you understand that trade-off.

## Safety rules

- Nothing is modified while Spotify is running. You are offered to close it.
- If Spicetify has modified Spotify, spacetify changes nothing and explains how to switch. Inactive Spicetify leftovers are reported and left alone, until you choose to [leave Spicetify](/docs/spicetify/).
- The Microsoft Store and Snap versions of Spotify are read-only, and are detected as such.
