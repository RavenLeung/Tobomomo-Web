#!/usr/bin/env python3
"""Build the KINU nopCommerce topic embed and standalone page.

Fonts come from Google Fonts (loaded via <link> in the standalone page and
@import at the top of the topic stylesheet). Images come from Webimage.
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"

CORMORANT_URL = (
    "https://fonts.googleapis.com/css2?"
    "family=Cormorant+Garamond:ital,wght@0,300..700;1,300..700"
    "&display=swap"
)
NOTO_URL = (
    "https://fonts.googleapis.com/css2?"
    "family=Noto+Serif+SC:wght@200..600"
    "&display=swap"
)
FONT_IMPORT = (
    f'@import url("{CORMORANT_URL}");\n'
    f'@import url("{NOTO_URL}");\n\n'
)
FONT_LINKS = (
    '  <link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    f'  <link rel="stylesheet" href="{CORMORANT_URL.replace("&", "&amp;")}">\n'
    f'  <link rel="stylesheet" href="{NOTO_URL.replace("&", "&amp;")}">\n'
)

# All images are served from the Webimage folder on the store host.
REMOTE_IMAGES = {
    "__IMG_SEAL_INK__": "https://ja2square.com.au/webimage/KINU.PNG",
    "__IMG_SEAL_CREAM__": "https://ja2square.com.au/webimage/KINU.PNG",
    "__IMG_HERO__": "https://ja2square.com.au/webimage/matcha-tofu-gelato-transparent.png",
    "__IMG_PACKAGING__": "https://ja2square.com.au/webimage/matcha-packaging.webp",
    "__IMG_HOJICHA__": "https://ja2square.com.au/webimage/red-miso-tofu-gelato-transparent.png",
    "__IMG_MATCHA__": "https://ja2square.com.au/webimage/matcha-tofu-gelato-transparent.png",
    "__IMG_BLACK_SESAME__": "https://ja2square.com.au/webimage/black-sesame-ice-cream-transparent.png",
    "__IMG_YUZU__": "https://ja2square.com.au/webimage/yuzu-tofu-gelato-transparent.png",
    "__IMG_STRAWBERRY__": "https://ja2square.com.au/webimage/strawberry-tofu-gelato-transparent.png",
    "__IMG_WHITE_MISO__": "https://ja2square.com.au/webimage/white-miso-tofu-gelato-transparent.png",
    "__IMG_RED_MISO__": "https://ja2square.com.au/webimage/red-miso-tofu-gelato-transparent.png",
    "__IMG_DARK_CHOCOLATE__": "https://ja2square.com.au/webimage/dark-chocolate-tofu-gelato-transparent.png",
}


def main() -> None:
    css = (ROOT / "topic.css").read_text(encoding="utf-8")
    body = (ROOT / "topic.html").read_text(encoding="utf-8")

    for token, url in REMOTE_IMAGES.items():
        body = body.replace(token, url)

    leftovers = [token for token in REMOTE_IMAGES if token in css or token in body]
    if leftovers:
        raise SystemExit(f"Unreplaced image tokens: {leftovers}")
    if "@font-face" in css or "data:font" in css or "__FONT" in css:
        raise SystemExit("Fonts must not be embedded in topic.css.")
    if "assets/fonts" in css or "assets/fonts" in body:
        raise SystemExit("Local font reference found.")

    DIST.mkdir(exist_ok=True)

    fragment = (
        "<!-- KINU / 絹 — nopCommerce topic embed.\n"
        "     Paste this whole file into the topic HTML/source view.\n"
        "     Google Fonts via @import. Images load from Webimage. -->\n"
        "<style>\n" + FONT_IMPORT + css + "\n</style>\n" + body
    )
    (DIST / "kinu-nopcommerce-topic.html").write_text(fragment, encoding="utf-8")

    standalone = (
        "<!DOCTYPE html>\n"
        '<html lang="en-AU">\n'
        "<head>\n"
        '  <meta charset="utf-8">\n'
        '  <meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '  <title>KINU 絹 — Softness, made visible. | Silken Tofu Gelato &amp; Japanese Matcha</title>\n'
        '  <meta name="description" content="KINU is a Japanese-inspired, plant-based dessert brand. Silken tofu gelato in eight flavours, and premium Japanese matcha. Vegan and dairy-free.">\n'
        '  <meta property="og:locale" content="en_AU">\n'
        '  <meta property="og:title" content="KINU 絹 — Softness, made visible.">\n'
        '  <meta property="og:description" content="Silken tofu gelato in eight flavours, and premium Japanese matcha. Vegan and dairy-free.">\n'
        '  <meta name="theme-color" content="#f2eee5">\n'
        + FONT_LINKS
        + "  <style>\n"
        "    html, body { margin: 0; padding: 0; background: #f2eee5; }\n"
        + css
        + "\n  </style>\n"
        "</head>\n"
        "<body>\n"
        + body
        + "\n</body>\n</html>\n"
    )
    (DIST / "kinu-standalone.html").write_text(standalone, encoding="utf-8")

    for name in ("kinu-nopcommerce-topic.html", "kinu-standalone.html"):
        path = DIST / name
        print(f"{name}: {path.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
