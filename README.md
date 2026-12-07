# spacetify-mod.github.io

The home page, the gallery and the docs of [spacetify](https://github.com/spacetify-mod/spacetify),
in English (`/`) and French (`/fr/`). Static pages: no server, no framework.

## Build and preview

Needs Python 3.10 or newer and the `markdown` package:

```sh
pip install markdown
python build.py            # writes dist/
python build.py --serve    # writes dist/ and serves it on http://localhost:4173
```

`dist/` is what gets published. It is rebuilt from scratch each time and is
not kept in the repository.

## Where things are

| Path              | What                                                                 |
| ----------------- | -------------------------------------------------------------------- |
| `build.py`        | The page templates, the home and gallery texts (EN and FR), the build |
| `content/en/*.md` | The docs in English, one file per page                               |
| `content/fr/*.md` | The same pages in French, with the same file names                   |
| `static/css/`     | The stylesheet: the desktop app's "Corail" colours and spacing       |
| `static/js/`      | Copy buttons, install tabs, theme previews, the gallery              |
| `static/img/`     | Logo, theme previews from the gallery, screens of the app            |
| `static/fonts/`   | Plus Jakarta Sans (SIL Open Font License, see `OFL.txt`)             |

The gallery page reads the live list, `gallery/index.json` of
[spacetify-mod/gallery](https://github.com/spacetify-mod/gallery), and its
pictures through jsDelivr, so it never needs a rebuild when a mod is added.

To add a docs page, write it in both `content/en` and `content/fr` with a
`title` and a `description` at the top, then add it to `DOCS` in `build.py`.

The screens of the app in `static/img/app` come from the desktop app's demo
mode (`npm run dev` in `apps/desktop`), never from a real Spotify account.

## Publishing

The site is online at <https://spacetify-mod.github.io>. Every push to `main`
rebuilds it and publishes it on GitHub Pages
([`.github/workflows/pages.yml`](.github/workflows/pages.yml)): nothing to
do by hand, and no server to run. If the site moves to its own domain one
day, change `SITE_URL` in `build.py` and add the domain in the repository's
*Settings > Pages*.

## License

Code under [GPL-3.0-or-later](LICENSE). The font is under the SIL Open Font
License 1.1.
