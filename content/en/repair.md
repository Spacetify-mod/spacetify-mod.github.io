---
title: Automatic repair
description: How spacetify puts your mods back by itself after a Spotify update, and the commands of its background service.
---

A Spotify update replaces its interface file, which removes the mods. spacetify's background service puts them back by itself. The installers turn it on; from source, run `spacetify service enable`.

![The Auto repair page of the spacetify app: the service is running and starts with Windows, and its history shows Spotify 1.3.10 updating, then the mods put back](/img/app/en-repair.webp)

## Commands

| Command | What it does |
| --- | --- |
| `spacetify service enable` | Start the service now and at every login |
| `spacetify service disable` | Stop it and remove it from startup |
| `spacetify service start` / `stop` | Same, for now only |
| `spacetify service status` | Whether it runs and what it is doing |
| `spacetify service events` | What it did lately (`-n 50` for more) |
| `spacetify service simulate-update` | Do what an update does, to test the repair |

The same actions are in the app's *Auto repair* tab, and in the interactive menu.

## How it works

- It sleeps until the system reports a change in Spotify's `Apps` folder, with a safety check every 10 minutes. Idle, it uses about 2 to 3 MB of memory and no processor time.
- It never writes while Spotify or its updater runs, nor while the file is still changing. Spotify usually reopens by itself after an update, so a notification offers a *Restart Spotify* button: it closes Spotify, puts the mods back and opens it again in a few seconds. Without a click, nothing is cut: the mods come back the next time you close Spotify, even briefly.
- It first backs up the new interface and checks it by hash, so `restore` always gives back the version you have, never an older one.
- It runs `doctor` on the new version and turns off mods that no longer fit (`spacetify enable ID` turns one back on), and says so.
- It only uses the file method. It never starts Spotify with `--live`'s debugging port and never needs admin rights. It downloads nothing but what you install from the gallery, and once a day asks GitHub whether a new version of spacetify is out (see [Updates](/docs/install/#updates)).
- It keeps Spotify in step with your mods. When a theme, an extension or a setting changed (in the app, the command line or the gallery), or spacetify itself was updated, it applies them again the next time Spotify is closed, or right away with the gallery's *Restart Spotify*. It does nothing when Spotify already carries what it should.
- After `spacetify restore`, it leaves Spotify alone until the next `apply`.

Only one service runs at a time. It talks to the command line and the desktop app through files in its folder. The gallery page inside Spotify cannot write files, so the service also listens on `127.0.0.1` (never on the network), on a port chosen once. It only answers requests that come from Spotify's interface and carry a secret that spacetify puts into Spotify with the mods. Both are kept in `service/gallery.json`, which only your user can read.

## Test it

1. Apply your mods, then run `spacetify service enable`.
2. Run `spacetify service simulate-update`. It puts Spotify's original interface back exactly as an update does (Spotify is restarted if it was open).
3. Press *Restart Spotify* in the notification, or close Spotify: the mods are back a few seconds later.

`spacetify service events` shows each step.

## What it adds to the system

`spacetify service enable` adds one entry, and nothing else:

| System | Entry |
| --- | --- |
| Windows | value `spacetify` in `HKCU\Software\Microsoft\Windows\CurrentVersion\Run` |
| macOS | `~/Library/LaunchAgents/io.github.spacetify-mod.spacetify.plist` |
| Linux | `~/.config/autostart/spacetify-service.desktop` |

On Windows it shows as *spacetify* in *Task Manager > Startup apps*, where it can also be turned off. `spacetify service disable` removes the entry.
