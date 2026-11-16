#!/usr/bin/env python3
"""Build the self-contained KINU nopCommerce topic embed."""
from __future__ import annotations

import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
ASSETS = ROOT / "assets"
FONTS = ASSETS / "fonts"

FONT_FILES = {
    "__FONT_CORMORANT__": ("font/woff2", FONTS / "cormorant-garamond.woff2"),
    "__FONT_CORMORANT_ITALIC__": ("font/woff2", FONTS / "cormorant-garamond-italic.woff2"),
    "__FONT_NOTO__": ("font/woff2", FONTS / "noto-serif-sc.woff2"),
}

# All images are served from the Webimage folder on the store host.
# Local assets remain in the repo as source fallbacks, but are not inlined.
IMAGE_FILES = {}

# Temporary mappings are intentional until the missing files are uploaded.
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


def data_uri(mime: str, path: Path) -> str:
    payload = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{payload}"


def main() -> None:
    css = (ROOT / "topic.css").read_text(encoding="utf-8")
    body = (ROOT / "topic.html").read_text(encoding="utf-8")

    for token, (mime, path) in {**FONT_FILES, **IMAGE_FILES}.items():
        css = css.replace(token, data_uri(mime, path))
        body = body.replace(token, data_uri(mime, path))

    for token, url in REMOTE_IMAGES.items():
        body = body.replace(token, url)

    leftovers = [t for t in [*FONT_FILES, *IMAGE_FILES, *REMOTE_IMAGES] if t in css or t in body]
    if leftovers:
        raise SystemExit(f"Unreplaced tokens: {leftovers}")

    DIST.mkdir(exist_ok=True)

    fragment = (
        "<!-- KINU / 絹 — nopCommerce topic embed.\n"
        "     Paste this whole file into the topic HTML/source view.\n"
        "     Inline Canvas with SVG fallback. Images load from Webimage. -->\n"
        "<style>\n" + css + "\n</style>\n" + body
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
        "  <style>\n"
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
        print(f"{name}: {path.stat().st_size / 1024 / 1024:.2f} MB")


if __name__ == "__main__":
    main()
