# Working notes for AI agents

## Do not read generated single-file builds

`brands/kinu/nopcommerce/dist/kinu-nopcommerce-topic.html` and `brands/kinu/nopcommerce/dist/kinu-standalone.html` are build artifacts. They are generated from `topic.html` / `topic.css` / `build.py`; images load from Webimage URLs and fonts load from Google Fonts. Opening them or showing a full `git diff` provides no useful source information.

Rules:

- Never `cat`, `read`, or dump the generated HTML in full.
- Never paste base64 data into chat.
- To inspect a generated file, use the source files or a browser screenshot.
- Use `git diff --stat` / `git diff --cached --stat`; do not show full diffs of files under `brands/kinu/nopcommerce/dist/`.
- If a text search is necessary, strip data URIs first, for example:

```bash
python3 - <<'PY'
from pathlib import Path
import re
s = Path("brands/kinu/nopcommerce/dist/kinu-nopcommerce-topic.html").read_text()
s = re.sub(r"data:[^\"']+", "data:[embedded]", s)
print(s[:12000])
PY
```

## Edit the source, then build

The editable source is small:

- `brands/kinu/nopcommerce/topic.html` — markup and copy
- `brands/kinu/nopcommerce/topic.css` — layout and styles
- `brands/kinu/nopcommerce/build.py` — assembles the two output files (external images and Google Fonts)
- `brands/kinu/nopcommerce/assets/` — local fallback images
- `source-assets/` — master source images, packaging concepts and references

After editing:

```bash
cd brands/kinu/nopcommerce
python3 build.py
```

Then verify with a screenshot or the live preview. Do not read the generated output to verify it.

## Other context rules

- Prefer `grep` with a narrow pattern over reading large files.
- Prefer screenshots over printing HTML.
- Avoid fetching nopCommerce pages with `curl` without stripping `data:` payloads; the live page also includes the embedded build.
- Treat `archive/experiments/` as small standalone studies; they do not contain large inline assets except the hero seal.

## Tobomomo main site

- Tobomomo is the parent website; KINU and OkiOki are its brands.
- Main site source: `tobomomo-site/`. Build with `python3 tobomomo-site/build.py`.
- KINU source: `brands/kinu/nopcommerce/`; OkiOki source: `brands/okioki/website/`.
- `tobomomo-site/dist/` and every brand/archive `dist/` directory are generated: do not dump HTML or show full diffs.
- Historical studies and the old brand hub are in `archive/`.
