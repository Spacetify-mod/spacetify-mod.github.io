"""Builds the spacetify website into dist/.

    python build.py            # writes dist/
    python build.py --serve    # writes dist/ and serves it on http://localhost:4173

Needs Python 3.10+ and the `markdown` package (pip install markdown).
Pages: the home page, the gallery and the docs, in English (/) and French (/fr/).
Docs are Markdown files in content/en and content/fr, with the same names.
"""

from __future__ import annotations

import html
import re
import shutil
import sys
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
SITE_URL = "https://spacetify-mod.github.io"
REPO = "https://github.com/spacetify-mod/spacetify"
GALLERY_REPO = "https://github.com/spacetify-mod/gallery"
RAW = "https://raw.githubusercontent.com/spacetify-mod/spacetify/main"
WIN_COMMAND = f"iwr -useb {RAW}/install.ps1 | iex"
UNIX_COMMAND = f"curl -fsSL {RAW}/install.sh | sh"

# Lucide icons (ISC licence), drawn at 24 and shown at 16 or 20.
ICONS = {
    "copy": '<rect width="14" height="14" x="8" y="8" rx="2" ry="2"/><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "arrow": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
    "menu": '<path d="M4 6h16"/><path d="M4 12h16"/><path d="M4 18h16"/>',
    "x": '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
    "search": '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
    "chevron": '<path d="m6 9 6 6 6-6"/>',
    "github": '<path d="M15 22v-4a4.8 4.8 0 0 0-1-3.5c3 0 6-2 6-5.5.08-1.25-.27-2.48-1-3.5.28-1.15.28-2.35 0-3.5 0 0-1 0-3 1.5-2.64-.5-5.36-.5-8 0C6 2 5 2 5 2c-.3 1.15-.3 2.35 0 3.5A5.403 5.403 0 0 0 4 9c0 3.5 3 5.5 6 5.5-.39.49-.68 1.05-.85 1.65-.17.6-.22 1.23-.15 1.85v4"/><path d="M9 18c-4.51 2-5-2-7-2"/>',
    "shield": '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
    "file": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="m10 13-2 2 2 2"/><path d="m14 17 2-2-2-2"/>',
    "undo": '<path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/>',
    "activity": '<path d="M22 12h-2.48a2 2 0 0 0-1.93 1.46l-2.35 8.36a.25.25 0 0 1-.48 0L9.24 2.18a.25.25 0 0 0-.48 0l-2.35 8.36A2 2 0 0 1 4.49 12H2"/>',
    "layers": '<path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/>',
    "zap": '<path d="M4 14a1 1 0 0 1-.78-1.63l9.9-10.2a.5.5 0 0 1 .86.46l-1.92 6.02A1 1 0 0 0 13 10h7a1 1 0 0 1 .78 1.63l-9.9 10.2a.5.5 0 0 1-.86-.46l1.92-6.02A1 1 0 0 0 11 14z"/>',
}


def icon(name: str, cls: str = "icon") -> str:
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'


# Six themes of the gallery for the home page: id, name, accent colour.
SHOWCASE = [
    ("sleek-coral", "Sleek · Coral", "#f88379"),
    ("starry-night-galaxy", "Starry Night · Galaxy", "#fff3c4"),
    ("matte-porcelain", "Matte · Porcelain", "#43a8ff"),
    ("text-rose-pine", "Text · Rose Pine", "#ebbcba"),
    ("dreary-golden", "Dreary · Golden", "#b28228"),
    ("flow-ocean", "Flow · Ocean", "#62828a"),
]
PREVIEW_MODS = "true-shuffle,sleek-coral,popup-lyrics,starry-night-galaxy"

# Docs: slug, group. Titles come from each file.
DOCS = [
    ("install", "start"),
    ("usage", "start"),
    ("repair", "features"),
    ("gallery", "features"),
    ("spicetify", "features"),
    ("safety", "features"),
    ("themes", "make"),
    ("extensions", "make"),
]

T = {
    "en": {
        "prefix": "",
        "other": "fr",
        "other_label": "Français",
        "skip": "Skip to content",
        "docs": "Docs",
        "gallery": "Gallery",
        "menu": "Menu",
        "copy": "Copy",
        "groups": {"start": "Get started", "features": "How it works", "make": "Make mods"},
        "on_page": "On this page",
        "prev": "Previous",
        "next": "Next",
        "pick_page": "Page",
        "tab_win": "Windows",
        "tab_unix": "macOS and Linux",
        "install_note": "Downloads the latest release, checks its SHA-256, then installs it. No admin rights needed on Windows. No version has been released yet: until the first one, the command says so and changes nothing.",
        "title": "spacetify, mods for Spotify that survive its updates",
        "description": "A mod manager for the Spotify desktop app. Themes and extensions that come back on their own after every Spotify update. Windows, macOS and Linux.",
        "status": "Early development · Windows, macOS and Linux",
        "h1": "Your Spotify theme survives every update",
        "lead": "spacetify is a mod manager for the Spotify desktop app. When an update wipes your themes and extensions, it puts them back on its own, with nothing to type.",
        "other_ways": "Other ways to install",
        "browse": "Browse the gallery",
        "switcher_label": "Theme previews from the gallery",
        "more_themes": "{themes} themes in the gallery",
        "repair_h2": "Spotify updates, your mods come back",
        "repair_p": "A Spotify update replaces its interface file, which removes every mod. spacetify's background service notices it and puts them back the next time Spotify closes, or right away from a notification.",
        "steps": [
            ("warn", "Spotify updates itself", "its new interface has no mods"),
            ("", "The service notices it", "backs up the new version, checks it by hash and runs doctor on it"),
            ("good", "Your mods are back", "as soon as Spotify closes, or with Restart Spotify in the notification"),
        ],
        "repair_link": "How automatic repair works",
        "repair_alt": "The Auto repair page of the spacetify app: the service is running, and its history shows Spotify 1.3.10 updating, then the mods put back",
        "why_h2": "Built to last through updates",
        "why_p": "Other tools patch Spotify's minified code with search-and-replace rules, and every update renames what they look for. spacetify changes as little as it can.",
        "points": [
            ("file", "A minimal patch", "Only two tags are added to <code>index.html</code>. Spotify's own code is never rewritten."),
            ("undo", "Verified backups", "The original file is backed up and checked by SHA-256 before anything is written. <code>restore</code> gives back the exact same bytes."),
            ("activity", "Mods on stable hooks", "Themes and extensions use Spotify's colour variables and <code>data-testid</code> attributes. <code>spacetify doctor</code> warns before something breaks."),
            ("layers", "One broken mod never breaks Spotify", "Each extension runs on its own, and mods are checked before anything is injected."),
            ("shield", "Safe mode", "Every gallery mod goes through the ClamAV antivirus and a robot that looks for hidden or risky code, then is read by a person."),
            ("zap", "No file changes, if you prefer", "<code>launch --live</code> injects at runtime through Chromium's debugging protocol, and writes nothing."),
        ],
        "gallery_h2": "A gallery inside Spotify",
        "gallery_p": "<span data-count=\"all\">143</span> themes and extensions, browsed and installed without leaving Spotify. Each one is read by the spacetify team, and every file is checked against its SHA-256 before it is installed.",
        "spicetify_h2": "Coming from Spicetify",
        "spicetify_p": "One click moves you over. The app shows what will happen first, then brings your themes along. Spicetify stays installed, unused: none of its files are deleted.",
        "compare": [
            ("Themes", "every colour scheme comes along"),
            ("Extensions", "gallery equivalents, installed and on"),
            ("Marketplace", "replaced by the gallery"),
            ("Spotify", "its original interface, from Spicetify's backup"),
        ],
        "spicetify_link": "Leaving Spicetify",
        "spicetify_alt": "The Home page of the spacetify app, with the Leave Spicetify panel listing what will happen to Spotify, a Sleek theme and three extensions",
        "terminal_h2": "Everything from a terminal too",
        "terminal_p": "The app runs the same commands, in its Terminal tab. Run <code>spacetify</code> on its own for an interactive menu.",
        "commands": [
            ("spacetify status", "Where Spotify is, its version, and who modified it"),
            ("spacetify apply", "Back up, then inject (safe to run again)"),
            ("spacetify restore", "Put back the original file, verified by hash"),
            ("spacetify install DIR", "Install a theme or an extension, and turn it on"),
            ("spacetify theme ID", "Choose the active theme"),
            ("spacetify doctor", "Check the active mods against the installed Spotify"),
            ("spacetify leave-spicetify", "Move from Spicetify to spacetify"),
            ("spacetify service enable", "Automatic repair, now and at every login"),
        ],
        "all_commands": "All commands",
        "closing_h2": "Install spacetify",
        "closing_p": "Windows, macOS and Linux, in English and in French. Free and open source, under the GPL-3.0.",
        "footer_about": "A mod manager for the Spotify desktop app. Not affiliated with Spotify.",
        "footer_project": "Project",
        "footer_source": "Source code",
        "footer_releases": "Releases",
        "footer_issue": "Report a problem",
        "footer_docs": "Docs",
        "footer_gallery": "Gallery",
        "footer_browse": "Browse",
        "footer_send": "Send a mod",
        "footer_repo": "Gallery repository",
        "footer_license": "Code under the GPL-3.0. Spotify is a trademark of Spotify AB.",
        "gallery_title": "Gallery",
        "gallery_lead": "Themes and extensions read by the spacetify team. Install them from the gallery inside Spotify: the spacetify logo next to the back and forward arrows opens it.",
        "all": "All",
        "themes": "Themes",
        "extensions": "Extensions",
        "search": "Search",
        "loading": "Loading the gallery",
        "noscript": "The gallery needs JavaScript. It is also on GitHub: github.com/spacetify-mod/gallery",
        "not_found": "Page not found",
        "not_found_p": "This page does not exist, or it moved.",
        "home": "Home page",
    },
    "fr": {
        "prefix": "/fr",
        "other": "en",
        "other_label": "English",
        "skip": "Aller au contenu",
        "docs": "Docs",
        "gallery": "Galerie",
        "menu": "Menu",
        "copy": "Copier",
        "groups": {"start": "Démarrer", "features": "Comment ça marche", "make": "Créer des mods"},
        "on_page": "Sur cette page",
        "prev": "Précédent",
        "next": "Suivant",
        "pick_page": "Page",
        "tab_win": "Windows",
        "tab_unix": "macOS et Linux",
        "install_note": "Télécharge la dernière version, vérifie son empreinte SHA-256, puis l'installe. Aucun droit administrateur sous Windows. Aucune version n'est encore publiée : d'ici la première, la commande le dit et ne change rien.",
        "title": "spacetify, des mods pour Spotify qui survivent à ses mises à jour",
        "description": "Un gestionnaire de mods pour l'appli Spotify sur ordinateur. Des thèmes et des extensions qui reviennent tout seuls après chaque mise à jour de Spotify. Windows, macOS et Linux.",
        "status": "En développement · Windows, macOS et Linux",
        "h1": "Ton thème Spotify survit à chaque mise à jour",
        "lead": "spacetify est un gestionnaire de mods pour l'appli Spotify sur ordinateur. Quand une mise à jour efface tes thèmes et tes extensions, il les remet tout seul, sans commande à taper.",
        "other_ways": "Autres façons d'installer",
        "browse": "Voir la galerie",
        "switcher_label": "Aperçus de thèmes de la galerie",
        "more_themes": "{themes} thèmes dans la galerie",
        "repair_h2": "Spotify se met à jour, tes mods reviennent",
        "repair_p": "Une mise à jour de Spotify remplace le fichier de son interface, ce qui retire tous les mods. Le service de spacetify le remarque et les remet dès que Spotify est fermé, ou tout de suite depuis une notification.",
        "steps": [
            ("warn", "Spotify se met à jour", "sa nouvelle interface n'a plus les mods"),
            ("", "Le service le remarque", "il sauvegarde la nouvelle version, la vérifie par empreinte et lance doctor dessus"),
            ("good", "Tes mods sont de retour", "dès que Spotify est fermé, ou avec Redémarrer Spotify dans la notification"),
        ],
        "repair_link": "Comment marche la réparation automatique",
        "repair_alt": "La page Réparation auto de l'appli spacetify : le service est en marche, et son historique montre la mise à jour de Spotify 1.3.10, puis les mods remis en place",
        "why_h2": "Fait pour tenir après les mises à jour",
        "why_p": "Les autres outils modifient le code compressé de Spotify avec des règles de rechercher-remplacer, et chaque mise à jour renomme ce qu'elles cherchent. spacetify change le moins possible.",
        "points": [
            ("file", "Une modification minimale", "Seules deux balises sont ajoutées à <code>index.html</code>. Le code de Spotify n'est jamais réécrit."),
            ("undo", "Des sauvegardes vérifiées", "Le fichier d'origine est sauvegardé et vérifié par SHA-256 avant toute écriture. <code>restore</code> rend exactement les mêmes octets."),
            ("activity", "Des mods sur des repères stables", "Thèmes et extensions utilisent les variables de couleur de Spotify et ses attributs <code>data-testid</code>. <code>spacetify doctor</code> prévient avant que quelque chose casse."),
            ("layers", "Un mod cassé ne casse jamais Spotify", "Chaque extension tourne à part, et les mods sont vérifiés avant d'être injectés."),
            ("shield", "Mode sûr", "Chaque mod de la galerie passe par l'antivirus ClamAV et par un robot qui cherche le code caché ou risqué, puis il est lu par une personne."),
            ("zap", "Aucun fichier modifié, si tu préfères", "<code>launch --live</code> injecte pendant que Spotify tourne, par le protocole de débogage de Chromium, sans rien écrire."),
        ],
        "gallery_h2": "Une galerie dans Spotify",
        "gallery_p": "<span data-count=\"all\">143</span> thèmes et extensions, à parcourir et installer sans quitter Spotify. Chacun est lu par l'équipe spacetify, et chaque fichier est vérifié avec son empreinte SHA-256 avant d'être installé.",
        "spicetify_h2": "Tu viens de Spicetify ?",
        "spicetify_p": "Un clic suffit pour passer à spacetify. L'appli montre d'abord ce qui va se passer, puis emporte tes thèmes. Spicetify reste installé, sans servir : aucun de ses fichiers n'est supprimé.",
        "compare": [
            ("Thèmes", "chaque jeu de couleurs suit"),
            ("Extensions", "leurs équivalents de la galerie, installés et activés"),
            ("Marketplace", "remplacé par la galerie"),
            ("Spotify", "son interface d'origine, depuis la sauvegarde de Spicetify"),
        ],
        "spicetify_link": "Quitter Spicetify",
        "spicetify_alt": "La page Accueil de l'appli spacetify, avec le panneau Quitter Spicetify qui liste ce qui va arriver à Spotify, à un thème Sleek et à trois extensions",
        "terminal_h2": "Tout se fait aussi depuis un terminal",
        "terminal_p": "L'appli lance les mêmes commandes, dans son onglet Terminal. Tape <code>spacetify</code> tout seul pour un menu interactif.",
        "commands": [
            ("spacetify status", "Où est Spotify, sa version, et qui l'a modifié"),
            ("spacetify apply", "Sauvegarder, puis injecter (sans risque à relancer)"),
            ("spacetify restore", "Remettre le fichier d'origine, vérifié par empreinte"),
            ("spacetify install DOSSIER", "Installer un thème ou une extension, et l'activer"),
            ("spacetify theme ID", "Choisir le thème actif"),
            ("spacetify doctor", "Vérifier les mods actifs avec le Spotify installé"),
            ("spacetify leave-spicetify", "Passer de Spicetify à spacetify"),
            ("spacetify service enable", "Réparation automatique, maintenant et à chaque connexion"),
        ],
        "all_commands": "Toutes les commandes",
        "closing_h2": "Installer spacetify",
        "closing_p": "Windows, macOS et Linux, en français et en anglais. Gratuit et libre, sous licence GPL-3.0.",
        "footer_about": "Un gestionnaire de mods pour l'appli Spotify sur ordinateur. Sans lien avec Spotify.",
        "footer_project": "Projet",
        "footer_source": "Code source",
        "footer_releases": "Versions",
        "footer_issue": "Signaler un problème",
        "footer_docs": "Docs",
        "footer_gallery": "Galerie",
        "footer_browse": "Parcourir",
        "footer_send": "Proposer un mod",
        "footer_repo": "Dépôt de la galerie",
        "footer_license": "Code sous licence GPL-3.0. Spotify est une marque de Spotify AB.",
        "gallery_title": "Galerie",
        "gallery_lead": "Des thèmes et des extensions lus par l'équipe spacetify. Installe-les depuis la galerie dans Spotify : le logo de spacetify à côté des flèches précédent et suivant l'ouvre.",
        "all": "Tout",
        "themes": "Thèmes",
        "extensions": "Extensions",
        "search": "Rechercher",
        "loading": "Chargement de la galerie",
        "noscript": "La galerie a besoin de JavaScript. Elle est aussi sur GitHub : github.com/spacetify-mod/gallery",
        "not_found": "Page introuvable",
        "not_found_p": "Cette page n'existe pas, ou elle a changé d'adresse.",
        "home": "Page d'accueil",
    },
}


def e(text: str) -> str:
    return html.escape(text, quote=True)


def url(lang: str, path: str) -> str:
    """A site path for this language: url("fr", "/docs/install/") -> /fr/docs/install/."""
    return T[lang]["prefix"] + path


def install_box(lang: str, key: str) -> str:
    t = T[lang]
    copy = f'<button class="copy" type="button" aria-label="{e(t["copy"])}">{icon("copy", "icon idle")}{icon("check", "icon done")}</button>'
    return f"""<div class="install">
  <div class="install-tabs" role="tablist">
    <button type="button" role="tab" id="{key}-tab-win" aria-controls="{key}-win" aria-selected="true" data-os="windows">{e(t["tab_win"])}</button>
    <button type="button" role="tab" id="{key}-tab-unix" aria-controls="{key}-unix" aria-selected="false" tabindex="-1" data-os="unix">{e(t["tab_unix"])}</button>
  </div>
  <div class="install-panel" id="{key}-win" role="tabpanel" aria-labelledby="{key}-tab-win">
    <div class="command"><pre><span class="prompt">PS&gt; </span>{e(WIN_COMMAND)}</pre>{copy.replace('class="copy"', f'class="copy" data-copy="{e(WIN_COMMAND)}"')}</div>
  </div>
  <div class="install-panel" id="{key}-unix" role="tabpanel" aria-labelledby="{key}-tab-unix" hidden>
    <div class="command"><pre><span class="prompt">$ </span>{e(UNIX_COMMAND)}</pre>{copy.replace('class="copy"', f'class="copy" data-copy="{e(UNIX_COMMAND)}"')}</div>
  </div>
  <p class="install-note">{e(t["install_note"])}</p>
</div>"""


def header(lang: str, current: str, other_path: str) -> str:
    t = T[lang]
    other = t["other"]

    def nav(path: str, label: str, key: str) -> str:
        cur = ' aria-current="page"' if current == key else ""
        return f'<a href="{url(lang, path)}"{cur}>{e(label)}</a>'

    return f"""<a class="skip" href="#content">{e(t["skip"])}</a>
<header class="top">
  <div class="wrap">
    <a class="brand" href="{url(lang, "/")}"><img src="/img/logo.svg" alt="" width="28" height="28">spacetify</a>
    <nav class="nav" aria-label="{e(t["menu"])}">
      {nav("/docs/install/", t["docs"], "docs")}
      {nav("/gallery/", t["gallery"], "gallery")}
    </nav>
    <div class="top-end">
      <a class="lang" href="{other_path}" hreflang="{other}" lang="{other}" data-lang-switch="{other}">{e(t["other_label"])}</a>
      <a class="icon-link" href="{REPO}" aria-label="GitHub">{icon("github")}</a>
      <button class="icon-link menu-button" type="button" aria-label="{e(t["menu"])}" aria-expanded="false">{icon("menu")}</button>
    </div>
  </div>
</header>"""


def footer(lang: str) -> str:
    t = T[lang]
    return f"""<footer class="footer">
  <div class="wrap">
    <div class="about">
      <a class="brand" href="{url(lang, "/")}"><img src="/img/logo.svg" alt="" width="24" height="24">spacetify</a>
      <p>{e(t["footer_about"])}</p>
      <p>{e(t["footer_license"])}</p>
    </div>
    <div>
      <h4>{e(t["footer_project"])}</h4>
      <ul>
        <li><a href="{REPO}">{e(t["footer_source"])}</a></li>
        <li><a href="{REPO}/releases">{e(t["footer_releases"])}</a></li>
        <li><a href="{REPO}/issues/new/choose">{e(t["footer_issue"])}</a></li>
      </ul>
    </div>
    <div>
      <h4>{e(t["footer_docs"])}</h4>
      <ul>
        {"".join(f'<li><a href="{url(lang, f"/docs/{slug}/")}">{e(DOC_TITLES[lang][slug])}</a></li>' for slug in ("install", "usage", "themes", "extensions"))}
      </ul>
    </div>
    <div>
      <h4>{e(t["footer_gallery"])}</h4>
      <ul>
        <li><a href="{url(lang, "/gallery/")}">{e(t["footer_browse"])}</a></li>
        <li><a href="{url(lang, "/docs/gallery/")}#{"submitting-a-mod" if lang == "en" else "proposer-un-mod"}">{e(t["footer_send"])}</a></li>
        <li><a href="{GALLERY_REPO}">{e(t["footer_repo"])}</a></li>
      </ul>
    </div>
  </div>
</footer>"""


def page(lang: str, *, path: str, other_path: str, title: str, description: str, body: str, current: str, kind: str, scripts: tuple[str, ...] = ()) -> str:
    t = T[lang]
    alternates = {lang: url(lang, path) if not path.startswith("/fr") else path, t["other"]: other_path}
    links = "\n".join(f'<link rel="alternate" hreflang="{code}" href="{SITE_URL}{href}">' for code, href in alternates.items())
    script_tags = "\n".join(f'<script type="module" src="/js/{s}"></script>' for s in ("site.js", *scripts))
    # Outside an <svg>, the HTML parser ignores "/>": close each shape explicitly.
    def closed(shapes: str) -> str:
        return re.sub(r"<(\w+)([^>]*)/>", r"<\1\2></\1>", shapes)

    sprite = "".join(f'<template id="icon-{name}">{closed(ICONS[name])}</template>' for name in ("x", "shield"))
    copy_icons = f'<template id="copy-icons">{icon("copy", "icon idle")}{icon("check", "icon done")}</template>'
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<meta name="theme-color" content="#0e0e0f">
<link rel="icon" href="/img/logo.svg" type="image/svg+xml">
<link rel="icon" href="/img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/img/icon-256.png">
<link rel="canonical" href="{SITE_URL}{alternates[lang]}">
{links}
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:image" content="{SITE_URL}/img/social.png">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/fonts/plus-jakarta-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/css/site.css">
</head>
<body data-page="{kind}">
{header(lang, current, other_path)}
<main id="content">
{body}
</main>
{footer(lang)}
{sprite}{copy_icons}
{script_tags}
</body>
</html>
"""


# ---------------------------------------------------------------- home page


def home(lang: str) -> str:
    t = T[lang]
    images = "".join(
        f'<img src="/img/themes/{tid}.webp" alt="" width="1280" height="720"{" class=\"on\"" if i == 0 else " loading=\"lazy\""} decoding="async">'
        for i, (tid, _, _) in enumerate(SHOWCASE)
    )
    swatches = "".join(
        f'<button class="swatch" type="button" aria-pressed="{"true" if i == 0 else "false"}" data-name="{e(name)}"><i style="background:{color}"></i>{e(name.split(" · ")[-1])}</button>'
        for i, (_, name, color) in enumerate(SHOWCASE)
    )
    steps = "".join(f'<li><span class="dot {tone}"></span><span><strong>{e(a)}</strong>: {e(b)}</span></li>' for tone, a, b in t["steps"]) if lang == "en" else "".join(
        f'<li><span class="dot {tone}"></span><span><strong>{e(a)}</strong> : {e(b)}</span></li>' for tone, a, b in t["steps"]
    )
    points = "".join(f'<div class="point">{icon(ic)}<div><h3>{e(h)}</h3><p>{p}</p></div></div>' for ic, h, p in t["points"])
    compare = "".join(f"<div><span>{e(a)}</span><span>{e(b)}</span></div>" for a, b in t["compare"])
    rows = "".join(f'<div class="row"><span>{e(c)}</span><span>{e(d)}</span></div>' for c, d in t["commands"])
    more = t["more_themes"].replace("{themes}", '<span data-count="theme">130</span>')
    arrow = icon("arrow")

    body = f"""
<section class="hero">
  <div class="wrap">
    <div>
      <p class="status"><span class="dot warn"></span>{e(t["status"])}</p>
      <h1>{e(t["h1"])}</h1>
      <p class="lead">{e(t["lead"])}</p>
      {install_box(lang, "hero")}
      <div class="hero-actions">
        <a class="text-link" href="{url(lang, "/docs/install/")}">{e(t["other_ways"])}{arrow}</a>
        <a class="text-link" href="{url(lang, "/gallery/")}">{e(t["browse"])}{arrow}</a>
      </div>
    </div>
    <figure class="switcher" aria-label="{e(t["switcher_label"])}" style="margin:0">
      <div class="window">
        <div class="window-bar"><span class="lights"><i></i><i></i><i></i></span>Spotify · <span class="theme-name">{e(SHOWCASE[0][1])}</span></div>
        <div class="screen">{images}</div>
      </div>
      <div class="swatches">{swatches}<a class="text-link more" href="{url(lang, "/gallery/?kind=theme")}">{more}{arrow}</a></div>
    </figure>
  </div>
</section>

<section class="section">
  <div class="wrap split flip">
    <div class="split-text">
      <h2>{e(t["repair_h2"])}</h2>
      <p>{e(t["repair_p"])}</p>
      <ol class="steps">{steps}</ol>
      <a class="text-link" href="{url(lang, "/docs/repair/")}">{e(t["repair_link"])}{arrow}</a>
    </div>
    <div class="shot"><img src="/img/app/{lang}-repair.webp" alt="{e(t["repair_alt"])}" width="1600" height="748" loading="lazy" decoding="async"></div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <h2>{e(t["why_h2"])}</h2>
      <p>{e(t["why_p"])}</p>
    </div>
    <div class="points">{points}</div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="gallery-head">
      <div class="section-head">
        <h2>{e(t["gallery_h2"])}</h2>
        <p>{t["gallery_p"]}</p>
      </div>
      <a class="button" href="{url(lang, "/gallery/")}">{e(t["browse"])}</a>
    </div>
    <div class="cards preview" data-gallery-preview="{PREVIEW_MODS}"></div>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="split-text">
      <h2>{e(t["spicetify_h2"])}</h2>
      <p>{e(t["spicetify_p"])}</p>
      <div class="compare">{compare}</div>
      <a class="text-link" href="{url(lang, "/docs/spicetify/")}">{e(t["spicetify_link"])}{arrow}</a>
    </div>
    <div class="shot"><img src="/img/app/{lang}-home.webp" alt="{e(t["spicetify_alt"])}" width="1600" height="653" loading="lazy" decoding="async"></div>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="split-text">
      <h2>{e(t["terminal_h2"])}</h2>
      <p>{t["terminal_p"]}</p>
      <a class="text-link" href="{url(lang, "/docs/usage/")}">{e(t["all_commands"])}{arrow}</a>
    </div>
    <div class="terminal">
      <div class="terminal-bar">{icon("chevron")}spacetify</div>
      <div class="terminal-body">{rows}</div>
    </div>
  </div>
</section>

<section class="closing">
  <div class="wrap">
    <div>
      <h2>{e(t["closing_h2"])}</h2>
      <p>{e(t["closing_p"])}</p>
    </div>
    {install_box(lang, "end")}
  </div>
</section>
"""
    other = "/fr/" if lang == "en" else "/"
    return page(lang, path="/", other_path=other, title=t["title"], description=t["description"], body=body, current="home", kind="home", scripts=("gallery.js",))


def gallery(lang: str) -> str:
    t = T[lang]
    body = f"""
<div class="wrap">
  <div class="page-head">
    <h1>{e(t["gallery_title"])}</h1>
    <p>{e(t["gallery_lead"])}</p>
  </div>
  <div class="filters">
    <div class="segmented" role="group">
      <button type="button" data-kind="all" aria-pressed="true">{e(t["all"])}<span class="count" data-count="all"></span></button>
      <button type="button" data-kind="theme" aria-pressed="false">{e(t["themes"])}<span class="count" data-count="theme"></span></button>
      <button type="button" data-kind="extension" aria-pressed="false">{e(t["extensions"])}<span class="count" data-count="extension"></span></button>
    </div>
    <label class="search">{icon("search")}<input type="search" placeholder="{e(t["search"])}" aria-label="{e(t["search"])}"></label>
  </div>
  <div class="gallery-page">
    <div class="cards" data-gallery><p class="empty">{e(t["loading"])}</p></div>
    <noscript><p class="empty">{e(t["noscript"])}</p></noscript>
  </div>
</div>
"""
    other = "/fr/gallery/" if lang == "en" else "/gallery/"
    title = f'{t["gallery_title"]} · spacetify'
    return page(lang, path="/gallery/", other_path=other, title=title, description=t["gallery_lead"], body=body, current="gallery", kind="gallery", scripts=("gallery.js",))


def not_found(lang: str) -> str:
    t = T[lang]
    body = f"""
<div class="wrap">
  <div class="page-head" style="padding-bottom:160px">
    <h1>{e(t["not_found"])}</h1>
    <p>{e(t["not_found_p"])}</p>
    <p style="margin-top:24px"><a class="button" href="{url(lang, "/")}">{e(t["home"])}</a></p>
  </div>
</div>"""
    return page(lang, path="/404.html", other_path="/" if lang == "fr" else "/fr/", title=f'{t["not_found"]} · spacetify', description=t["description"], body=body, current="", kind="404")


# --------------------------------------------------------------------- docs

DOC_TITLES: dict[str, dict[str, str]] = {"en": {}, "fr": {}}


def read_doc(lang: str, slug: str) -> tuple[dict[str, str], str]:
    text = (ROOT / "content" / lang / f"{slug}.md").read_text(encoding="utf-8")
    meta: dict[str, str] = {}
    if text.startswith("---\n"):
        head, text = text[4:].split("\n---\n", 1)
        for line in head.splitlines():
            key, _, value = line.partition(":")
            meta[key.strip()] = value.strip()
    return meta, text


def slugify(value: str, separator: str) -> str:
    import unicodedata

    value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode("ascii")
    value = re.sub(r"[^\w\s-]", "", value).strip().lower()
    return re.sub(r"[-\s]+", separator, value)


def render_markdown(text: str) -> tuple[str, list[dict]]:
    md = markdown.Markdown(
        extensions=["tables", "fenced_code", "toc", "attr_list", "sane_lists"],
        extension_configs={"toc": {"slugify": slugify, "permalink": "#", "permalink_class": "anchor", "toc_depth": "2-3"}},
    )
    out = md.convert(text)
    out = out.replace("<table>", '<div class="table"><table>').replace("</table>", "</table></div>")
    # Shell comments look quieter, and stay out of what the copy button copies.
    out = re.sub(
        r'(<code class="language-(?:sh|powershell)">)(.*?)(</code>)',
        lambda m: m.group(1) + re.sub(r"(^|\s)(#[^\n]*)", r'\1<span class="comment">\2</span>', m.group(2), flags=re.M) + m.group(3),
        out,
        flags=re.S,
    )
    # The first paragraph is the page's introduction.
    out = re.sub(r"<p>", '<p class="intro">', out, count=1)
    return out, md.toc_tokens


def docs_pages(lang: str) -> dict[str, str]:
    t = T[lang]
    metas = {slug: read_doc(lang, slug) for slug, _ in DOCS}
    pages = {}
    for i, (slug, group) in enumerate(DOCS):
        meta, text = metas[slug]
        content, toc = render_markdown(f"# {meta['title']}\n\n{text}")

        nav_parts = []
        for g in ("start", "features", "make"):
            items = "".join(
                f'<li><a href="{url(lang, f"/docs/{s}/")}"{" aria-current=\"page\"" if s == slug else ""}>{e(metas[s][0]["title"])}</a></li>'
                for s, gg in DOCS
                if gg == g
            )
            nav_parts.append(f'<h4>{e(t["groups"][g])}</h4><ul>{items}</ul>')
        options = "".join(
            f'<option value="{url(lang, f"/docs/{s}/")}"{" selected" if s == slug else ""}>{e(metas[s][0]["title"])}</option>' for s, _ in DOCS
        )

        toc_items = []
        # toc_depth "2-3" leaves the page title out: the top level is the h2s.
        for h2 in toc:
            toc_items.append(f'<li><a href="#{h2["id"]}">{h2["name"]}</a></li>')
            for h3 in h2.get("children", []):
                toc_items.append(f'<li class="sub"><a href="#{h3["id"]}">{h3["name"]}</a></li>')
        toc_html = f'<aside class="toc"><h4>{e(t["on_page"])}</h4><ul>{"".join(toc_items)}</ul></aside>' if toc_items else "<aside class=\"toc\"></aside>"

        prev = DOCS[i - 1][0] if i > 0 else None
        nxt = DOCS[i + 1][0] if i + 1 < len(DOCS) else None
        pager = '<nav class="pager">'
        if prev:
            pager += f'<a class="prev" href="{url(lang, f"/docs/{prev}/")}"><small>{e(t["prev"])}</small>{e(metas[prev][0]["title"])}</a>'
        if nxt:
            pager += f'<a class="next" href="{url(lang, f"/docs/{nxt}/")}"><small>{e(t["next"])}</small>{e(metas[nxt][0]["title"])}</a>'
        pager += "</nav>"

        body = f"""
<div class="wrap docs">
  <nav class="docs-nav" aria-label="{e(t["docs"])}">{"".join(nav_parts)}</nav>
  <div>
    <label class="docs-picker"><span class="sr" style="position:absolute;left:-9999px">{e(t["pick_page"])}</span><select>{options}</select>{icon("chevron")}</label>
    <article class="prose">{content}</article>
    {pager}
  </div>
  {toc_html}
</div>"""
        other = (f"/fr/docs/{slug}/" if lang == "en" else f"/docs/{slug}/")
        pages[slug] = page(
            lang,
            path=f"/docs/{slug}/",
            other_path=other,
            title=f'{meta["title"]} · spacetify',
            description=meta.get("description", t["description"]),
            body=body,
            current="docs",
            kind="docs",
        )
    return pages


def redirect(to: str) -> str:
    return f'<!doctype html><meta charset="utf-8"><title>spacetify</title><meta http-equiv="refresh" content="0; url={to}"><link rel="canonical" href="{SITE_URL}{to}"><a href="{to}">{to}</a>\n'


def build() -> None:
    for lang in ("en", "fr"):
        for slug, _ in DOCS:
            DOC_TITLES[lang][slug] = read_doc(lang, slug)[0]["title"]

    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(ROOT / "static", DIST)

    def write(path: str, text: str) -> None:
        target = DIST / path.lstrip("/")
        if path.endswith("/"):
            target = target / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")

    for lang in ("en", "fr"):
        p = T[lang]["prefix"]
        write(f"{p}/", home(lang))
        write(f"{p}/gallery/", gallery(lang))
        write(f"{p}/docs/", redirect(f"{p}/docs/install/"))
        for slug, text in docs_pages(lang).items():
            write(f"{p}/docs/{slug}/", text)
    write("/404.html", not_found("en"))
    (DIST / ".nojekyll").write_text("", encoding="utf-8")
    count = sum(1 for _ in DIST.rglob("*.html"))
    print(f"Built {count} pages into {DIST}")


def serve(port: int = 4173) -> None:
    import functools
    import http.server

    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(DIST))
    print(f"Serving on http://localhost:{port}")
    http.server.ThreadingHTTPServer(("127.0.0.1", port), handler).serve_forever()


if __name__ == "__main__":
    build()
    if "--serve" in sys.argv:
        serve()
