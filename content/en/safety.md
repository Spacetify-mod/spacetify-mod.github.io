---
title: Safety and files
description: What spacetify changes on your computer, how mods are verified, where its files go, and what it never does.
---

spacetify changes as little as it can, checks what it writes, and keeps a verified way back. This page lists what it does on your computer, and what it never does.

## How Spotify is changed

- **A minimal patch.** Only two tags are added to `index.html` inside Spotify's `xpui.spa`. Spotify's own code is never rewritten.
- **Verified backups.** The original file is backed up and checked by SHA-256 before anything is written. `restore` gives back the exact same bytes.
- **Update-aware.** The patched file records which original it came from, so spacetify can tell when an update has replaced it, and never "restores" an older interface over a newer one.
- **No file changes at all, if you prefer.** `launch --live` injects at runtime through Chromium's debugging protocol instead.
- **One broken mod never breaks Spotify.** Each extension runs on its own, and mods are validated before anything is injected.

## Verified mods

Every mod of the gallery goes through the ClamAV antivirus and a robot that looks for hidden, scrambled or risky code, then is read and accepted by the spacetify team. It shows as *Verified* in the gallery and in the app. A mod installed by hand, or changed since it was accepted, shows as *Not verified*. See [what the robot checks](/docs/gallery/#what-the-robot-checks).

## Where files go

| What | Windows | macOS | Linux |
| --- | --- | --- | --- |
| Config | `%APPDATA%\spacetify` | `~/Library/Application Support/spacetify` | `~/.config/spacetify` |
| Mods | `%APPDATA%\spacetify` | `~/Library/Application Support/spacetify` | `~/.config/spacetify` |
| Backups | `%LOCALAPPDATA%\spacetify` | `~/Library/Application Support/spacetify` | `~/.local/share/spacetify` |

Mods go in the `themes` and `extensions` folders, and `config.toml` remembers which ones are on. The service keeps its status, events and log in `service` next to the backups, and the last gallery list in `gallery`. Set `SPACETIFY_HOME` to keep everything in a single folder instead.

The Windows installer also adds, for the current user only: its folder in the user `Path`, the name of its notifications, the usual Start menu and desktop shortcuts, and uninstall information. Uninstalling removes them all. The macOS and Linux packages add nothing beyond their own files. The service adds one startup entry, listed in [Automatic repair](/docs/repair/#what-it-adds-to-the-system).

To remove spacetify completely: uninstall the app (or run `spacetify restore`, then `spacetify service disable`), then delete the folders above.

## Antivirus software

New, unsigned programs that start with Windows and change another app's files are sometimes flagged by mistake by antivirus software. To keep that rare, spacetify:

- has clear names (`spacetify.exe`, `spacetify-service.exe`) and Windows version information;
- is never packed or compressed;
- starts with Windows only through the standard per-user `Run` entry, visible in the Task Manager, and never copies itself anywhere;
- never asks for admin rights, never downloads a program, and never touches any program other than Spotify;
- downloads only the themes and extensions you install from the gallery: text files (CSS, JavaScript, TOML, images) that run inside Spotify like a web page, each one checked against the SHA-256 written in the list;
- looks for new versions of itself once a day with one small request to GitHub, and only tells you: it never downloads or installs an update on its own;
- never uploads anything: to submit a mod, the app makes a `.zip` and opens GitHub's form in your browser, where you send it yourself.

Every release is built by GitHub Actions from the public code, never on someone's computer, with the SHA-256 of every file published next to it. Windows releases will be signed through the [SignPath Foundation](https://signpath.org), which only takes projects that already publish releases: the first ones are not signed. On macOS, the app is only signed ad hoc for now.

## Privacy

spacetify collects nothing about you or your computer: no account, no statistics, no tracking. It connects to the internet only to download the gallery's list and the mods you choose to install (from GitHub, or its jsDelivr mirror), and once a day to ask GitHub for the number of the latest version of spacetify, which can be turned off in the app's *Settings*. Like any website, GitHub sees your IP address; nothing else is sent. An extension you install may itself contact a website (to fetch lyrics, for example): the gallery shows which ones before you install it.

If Microsoft Defender flags spacetify, you can report a false positive at [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/wdsi/filesubmission).

## Spotify's terms

spacetify is not affiliated with or endorsed by Spotify AB. Modifying the Spotify client may go against its terms of use: use it at your own risk.
