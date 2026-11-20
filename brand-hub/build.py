#!/usr/bin/env python3
"""Build the Tobomomo "Our Brands" page and its nopCommerce topic fragment."""
from __future__ import annotations

import base64
import mimetypes
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
SEAL = ROOT / "assets" / "kinu-seal.png"

GOOGLE_FONTS = (
    "https://fonts.googleapis.com/css2?"
    "family=DM+Sans:opsz,wght@9..40,300..700"
    "&family=Fraunces:ital,opsz,wght,SOFT,WONK@0,9..144,300..700,0..100,0..1;"
    "1,9..144,300..700,0..100,0..1"
    "&display=swap"
)

TOPIC_RULES = """@import url("{url}");

/* nopCommerce topic page: use the full viewport and hide the duplicate page title. */
.page.topic-page > .page-title {{
  display: none;
}}

#ph-topic .page-title {{
  display: none;
}}

.page.topic-page > .page-body {{
  width: 100%;
  max-width: none;
  margin: 0;
  padding: 0;
}}

/* tobomomo wraps topics in a centred 1200px card; remove it for this page. */
#ph-topic.tobomomo-topic-panel {{
  width: 100%;
  max-width: none;
  min-height: 0;
  margin: 0;
  padding: 0;
  display: block;
  background: transparent;
  box-shadow: none;
  text-align: left;
}}
""".format(url=GOOGLE_FONTS)


def data_uri(path: Path) -> str:
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    payload = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{payload}"


def check_images(html: str) -> None:
    image_sources = re.findall(r'<img[^>]+src="([^"]+)"', html)
    if len(image_sources) != 2:
        raise SystemExit(f"Expected 2 images, found {len(image_sources)}.")
    if not all(src.startswith(("https://", "data:image")) for src in image_sources):
        raise SystemExit("Images should be remote or inlined, not local files.")


def main() -> None:
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    css = (ROOT / "styles.css").read_text(encoding="utf-8")
    seal = data_uri(SEAL)

    html = html.replace('src="assets/kinu-seal.png"', f'src="{seal}"')

    # Standalone document: inline the CSS, keep the remote logo and Google Fonts.
    standalone = html.replace(
        '<link rel="stylesheet" href="styles.css">',
        "<style>\n" + css + "\n</style>",
    )
    if "assets/" in standalone or "assets/" in css:
        raise SystemExit("Local asset reference found in standalone build.")
    check_images(standalone)

    standalone_content = (
        "<!-- Tobomomo — Our Brands, standalone preview.\n"
        "     Do not paste this file into nopCommerce; use the topic fragment instead. -->\n"
        + standalone
    )

    # Topic fragment: <style> + #our-brands, no html/head/body or scripts.
    start = html.index('<div id="our-brands">')
    end = html.index("</body>")
    body = html[start:end].strip()

    topic_css = re.sub(r"html,\s*body\s*\{[^}]*\}\s*", "", css, count=1)
    topic_css = topic_css.replace(
        "/* =========================================================\n"
        "   Tobomomo — Our Brands\n"
        "   A two-card brand index for KINU and OkiOki.\n"
        "   ========================================================= */",
        "/* Tobomomo — Our Brands. Loaded from the topic fragment. */",
    )

    topic = (
        "<!-- Tobomomo — Our Brands, nopCommerce topic fragment.\n"
        "     Paste this file (not the standalone) into Content management → Topics → HTML/source view. -->\n"
        "<style>\n"
        + TOPIC_RULES
        + "\n"
        + topic_css
        + "\n</style>\n\n"
        + body
        + "\n"
    )

    if re.search(r"<\s*(html|head|body)\b", topic, re.I):
        raise SystemExit("Topic fragment must not contain html/head/body tags.")
    if "<link" in topic or "<script" in topic:
        raise SystemExit("Topic fragment must not contain link/script tags.")
    if "assets/" in topic:
        raise SystemExit("Topic fragment must not reference local assets.")
    check_images(topic)

    DIST.mkdir(exist_ok=True)
    (DIST / "our-brand-standalone.html").write_text(standalone_content, encoding="utf-8")
    (DIST / "our-brand-nopcommerce-topic.html").write_text(topic, encoding="utf-8")

    for name in ("our-brand-standalone.html", "our-brand-nopcommerce-topic.html"):
        path = DIST / name
        print(f"{name}: {path.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
