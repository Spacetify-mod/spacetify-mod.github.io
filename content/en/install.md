---
title: Install
description: Install spacetify on Windows, macOS or Linux, in one line from a terminal or with the installer.
---

spacetify runs on Windows, macOS and Linux. The quickest way is one line in a terminal: it downloads the latest release from GitHub, checks it against its SHA-256, then installs it.

## In one line

### Windows

Open **PowerShell** (no need to run it as administrator) and paste:

```powershell
iwr -useb https://raw.githubusercontent.com/spacetify-mod/spacetify/main/install.ps1 | iex
```

It downloads the Windows installer, checks it, and opens it: follow its window. spacetify installs for your user only, without admin rights.

### macOS and Linux

Open a terminal and paste:

```sh
curl -fsSL https://raw.githubusercontent.com/spacetify-mod/spacetify/main/install.sh | sh
```

- **macOS**: it copies spacetify into *Applications* and opens it. One file for every Mac, Apple Silicon or Intel.
- **Linux**: it installs the `.deb` with apt (Ubuntu, Debian, Linux Mint, Pop!_OS…) or the `.rpm` with dnf (Fedora) or zypper (openSUSE). Like any system package, it asks for your password once. 64-bit Intel and AMD processors only.

### What the scripts do

Both scripts are short and can be read before you run them: [install.ps1](https://github.com/spacetify-mod/spacetify/blob/main/install.ps1) and [install.sh](https://github.com/spacetify-mod/spacetify/blob/main/install.sh). They:

1. ask GitHub for the latest release of `spacetify-mod/spacetify`;
2. download the package for your system and the `SHA256SUMS` file published with it;
3. compare the package with its SHA-256. If it differs, nothing is installed;
4. install it the usual way for your system.

To install a given version instead of the latest one, set `SPACETIFY_VERSION`:

```powershell
$env:SPACETIFY_VERSION = "v0.1.0"; iwr -useb https://raw.githubusercontent.com/spacetify-mod/spacetify/main/install.ps1 | iex
```

```sh
curl -fsSL https://raw.githubusercontent.com/spacetify-mod/spacetify/main/install.sh | SPACETIFY_VERSION=v0.1.0 sh
```

## Windows installer

Download `spacetify_<version>_x64-setup.exe` from the [latest release](https://github.com/spacetify-mod/spacetify/releases/latest) and open it. Its SHA-256 is in `SHA256SUMS-windows.txt` on the same page.

It installs for your user only, without admin rights: the app, the `spacetify` command (added to your `Path`, so it works in any new terminal) and the background service. The app sits in the notification area; closing its window does not stop the automatic repair.

The installer is not code-signed yet: free signing for open-source projects (the [SignPath Foundation](https://signpath.org)) first needs a project with a few public releases, so it comes later. Until then, when the installer comes from a browser, Windows SmartScreen shows *Windows protected your PC*, as for any new program. Click *More info*, then *Run anyway*. To check the file first, compare the result of `Get-FileHash .\spacetify_*_x64-setup.exe` in PowerShell with its line in `SHA256SUMS-windows.txt`. On a new Windows 11 where *Smart App Control* is on, unsigned programs are blocked outright: the signature will solve that. If Microsoft Defender flags spacetify, see [Antivirus software](/docs/safety/#antivirus-software).

## macOS

Download the `.dmg` from the [latest release](https://github.com/spacetify-mod/spacetify/releases/latest) (its SHA-256 is in `SHA256SUMS-macos.txt`).

1. Open the `.dmg` and drag *spacetify* into *Applications*. Start it from there: from anywhere else, the automatic repair may not find its service after a restart.
2. spacetify is not signed by Apple, so the first time, macOS says it cannot verify it. Click *Done*, then open *System Settings > Privacy & Security*, scroll down and click *Open Anyway* next to spacetify. macOS remembers it.

The `spacetify` command is inside the app, in `/Applications/spacetify.app/Contents/MacOS/spacetify`; the app's *Terminal* tab uses it directly.

## Linux

Download the `.deb` or the `.rpm` from the [latest release](https://github.com/spacetify-mod/spacetify/releases/latest) (their SHA-256 are in `SHA256SUMS-linux.txt`). Open the file with your software centre, or in a terminal:

```sh
sudo apt install ./spacetify_*_amd64.deb   # Ubuntu, Debian, Mint…
sudo dnf install ./spacetify-*.x86_64.rpm  # Fedora
```

It installs the app, the `spacetify` command and the background service in `/usr/bin`, the example mods in `/usr/lib/spacetify` and the menu entry. spacetify itself still runs as your user, without admin rights.

## Updates

When a new version is out, the app shows a banner and the background service a notification, with a button to the download page. They ask GitHub once a day (one small request, nothing about you is sent) and can be turned off in the app's *Settings*. Nothing is downloaded or installed on its own: run the new installer, or the one-line command again. It replaces the old version and keeps your mods, settings and backups.

## From source

Build with Rust 1.95 or newer (get it with [rustup](https://rustup.rs)):

```sh
git clone https://github.com/spacetify-mod/spacetify
cd spacetify
cargo install --path crates/cli
cargo install --path crates/service   # for automatic repair
```

The two programs must sit in the same folder (`cargo install` puts both in `~/.cargo/bin`). The desktop app is built with Node.js too, see [apps/desktop/README.md](https://github.com/spacetify-mod/spacetify/blob/main/apps/desktop/README.md).

## Uninstall

- **Windows**: uninstall spacetify from *Settings > Apps*. It offers to put Spotify back first, and keeps your mods and backups.
- **macOS**: run `spacetify restore`, then `spacetify service disable` (in the app's *Terminal* tab), then move the app to the Trash.
- **Linux**: run `spacetify restore` and `spacetify service disable`, then remove the `spacetify` package.

Your mods and backups stay. To remove everything, delete the folders listed in [Where files go](/docs/safety/#where-files-go).
