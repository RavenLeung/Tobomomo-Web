# KINU — project workspace

KINU 絹 的品牌、网页和包装素材工作区。

## 目錄

```text
kinu/
├── nopcommerce/              English single-file page for nopCommerce Topic
│   ├── topic.html            editable markup
│   ├── topic.css             editable styles
│   ├── build.py              builds the two single-file outputs
│   ├── assets/               local fallback images
│   ├── dist/                 generated HTML (do not read wholesale; see AGENTS.md)
│   └── preview-*.jpg         rendered previews
├── kinu-site/                earlier Chinese multi-file landing page
│   ├── index.html
│   ├── styles.css
│   ├── script.js
│   └── assets/
├── experiments/              silk-line background studies
│   ├── silk-lines.html       SVG version
│   └── silk-lines-canvas.html Canvas fluid version
├── docs/                     copy / image-prompt notes
├── other-brands/             non-KINU brand pages and assets
│   ├── tobomomo-brand-hub/
│   ├── okioki-page/
│   └── okioki-assets/
├── source-assets/            master source library
│   ├── gelato/white/         white-background gelato originals
│   ├── gelato/transparent/   transparent gelato originals
│   ├── packaging/v1/         first packaging concept round
│   ├── packaging/v2/         second packaging concept round
│   ├── references/           reference photos and sample tins
│   └── brand/                KINU logo source
├── release/                  local build archives (gitignored)
├── AGENTS.md                 context/token working notes
└── README.md
```

## Active pages

- **nopCommerce / English**: `nopcommerce/dist/kinu-nopcommerce-topic.html`
  - paste-ready fragment for a nopCommerce Topic
  - `nopcommerce/dist/kinu-standalone.html` is the full-document version
- **Chinese landing page**: `kinu-site/index.html`
  - self-contained multi-file page; open through a local server
- **Experiments**: `experiments/silk-lines.html` and `experiments/silk-lines-canvas.html`
- **Other brand work**: `other-brands/tobomomo-brand-hub/` and `other-brands/okioki-page/`

## Other brand work

`other-brands/` is intentionally separate from KINU:

- `tobomomo-brand-hub/` — `/en/our-brands` navigation page
- `okioki-page/` — OkiOki product page
- `okioki-assets/` — OkiOki source photos

These are self-contained projects with their own build scripts and READMEs.

## Build / preview

nopCommerce page:

```bash
cd nopcommerce
python3 build.py
```

Chinese page:

```bash
cd kinu-site
python3 -m http.server 4173
```

Experiments can be opened directly, or served the same way.

## Source asset notes

- `source-assets/` is the master library. It is not loaded directly by either page.
- `kinu-site/assets/` and `nopcommerce/assets/` contain optimized/build-time copies.
- `nopcommerce` product photos load from `https://ja2square.com.au/webimage/`; fonts load from Google Fonts.
- `release/` is for local `.tar.gz` builds and is intentionally gitignored.

## Branches

- `main` — KINU
- `tobomomo/site-v1` — separate tobomomo static site prototype (10 pages)

Use `git switch <branch>` to move between them.

## Context note

The generated single-file builds in `nopcommerce/dist/` can be large. Do not dump them into chat; edit `topic.html` / `topic.css` and rebuild instead. See [AGENTS.md](AGENTS.md).
