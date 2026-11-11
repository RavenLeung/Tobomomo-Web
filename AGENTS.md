# Working notes for AI agents

## Do not read generated single-file builds

`nopcommerce/dist/kinu-nopcommerce-topic.html` and `nopcommerce/dist/kinu-standalone.html` are build artifacts. They contain every image and font as a base64 data URI. Opening them, printing them, or showing a full `git diff` consumes a large amount of context and provides no useful source information.

Rules:

- Never `cat`, `read`, or dump the generated HTML in full.
- Never paste base64 data into chat.
- To inspect a generated file, use the source files or a browser screenshot.
- Use `git diff --stat` / `git diff --cached --stat`; do not show full diffs of files under `nopcommerce/dist/`.
- If a text search is necessary, strip data URIs first, for example:

```bash
python3 - <<'PY'
from pathlib import Path
import re
s = Path("nopcommerce/dist/kinu-nopcommerce-topic.html").read_text()
s = re.sub(r"data:[^\"']+", "data:[embedded]", s)
print(s[:12000])
PY
```

## Edit the source, then build

The editable source is small:

- `nopcommerce/topic.html` — markup and copy
- `nopcommerce/topic.css` — layout and styles
- `nopcommerce/build.py` — inlines assets into the two output files
- `nopcommerce/assets/` — source images and fonts

After editing:

```bash
cd nopcommerce
python3 build.py
```

Then verify with a screenshot or the live preview. Do not read the generated output to verify it.

## Other context rules

- Prefer `grep` with a narrow pattern over reading large files.
- Prefer screenshots over printing HTML.
- Avoid fetching nopCommerce pages with `curl` without stripping `data:` payloads; the live page also includes the embedded build.
- Treat `experiments/` as small standalone studies; they do not contain large inline assets except the hero seal.
