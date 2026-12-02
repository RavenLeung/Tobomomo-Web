#!/usr/bin/env python3
"""Assemble the local Tobomomo site from maintained brand sources."""
from pathlib import Path
import runpy
import shutil

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
DIST = ROOT / "dist"

def main():
    # Build from source; never parse or edit generated brand HTML.
    brands = {
        "kinu": (REPO / "brands/kinu/nopcommerce", "kinu-standalone.html"),
        "okioki": (REPO / "brands/okioki/website", "okioki-standalone.html"),
    }
    for name, (source, output) in brands.items():
        runpy.run_path(str(source / "build.py"), run_name="__main__")
        target = DIST / "brands" / name
        target.mkdir(parents=True, exist_ok=True)
        import re
        if name == "kinu":
            body = (source / "topic.html").read_text(encoding="utf-8")
            for token, url in runpy.run_path(str(source / "build.py"))["REMOTE_IMAGES"].items():
                body = body.replace(token, url)
            body = re.sub(r'<div class="kn-bar">.*?</div>', '', body, count=1, flags=re.S)
            page = '<!doctype html><html lang="en-AU"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>KINU | Tobomomo</title><style>' + (source / "topic.css").read_text(encoding="utf-8") + '</style></head><body>' + body + '</body></html>'
            chapters = [("kinu-name","The name"),("kinu-gelato","Gelato"),("kinu-matcha","Matcha"),("kinu-next","Next chapter")]
        else:
            page = (source / "index.html").read_text(encoding="utf-8")
            page = re.sub(r'<header class="ok-bar".*?</header>', '', page, count=1, flags=re.S)
            page = page.replace('href="styles.css"', 'href="brand.css"').replace('src="script.js"', 'src="brand.js"')
            shutil.copyfile(source / "styles.css", target / "brand.css")
            shutil.copyfile(source / "script.js", target / "brand.js")
            shutil.copyfile(source / "favicon.svg", target / "favicon.svg")
            chapters = [("story","Story"),("candy","Kohakutou"),("can-cake","Can cake"),("ritual","How to eat")]
        head = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600&amp;family=Fraunces:ital,wght@0,400;1,400&amp;family=Cormorant+Garamond:ital,wght@0,300..700;1,300..700&amp;family=Noto+Serif+SC:wght@200..600&amp;display=swap"><link rel="stylesheet" href="../../navigation.css"><link rel="stylesheet" href="../../intro.css"><script src="../../intro.js" defer></script><script src="../../navigation.js" defer></script>'
        header = (ROOT / "header.html").read_text(encoding="utf-8").replace('href="./"', 'href="../../"').replace('href="#', 'href="../../#').replace('href="brands/', 'href="../../brands/')
        sidebar = '<aside class="tm-chapters"><strong>' + ("KINU" if name == "kinu" else "OkiOki") + '</strong><button class="tm-chapters-toggle" aria-expanded="false" aria-controls="chapters">Chapters</button><nav id="chapters" aria-label="Brand chapters">' + ''.join(f'<a href="#{key}">{label}</a>' for key,label in chapters) + '</nav></aside>'
        page = page.replace('</head>', head + '</head>').replace('<body>', '<body>' + header + '<div class="tm-layout">' + sidebar + '<div class="tm-content">').replace('</body>', '</div></div></body>')
        if name == "kinu":
            page = page.replace('<body>', '<body class="tm-kinu">').replace('</head>', '<link rel="stylesheet" href="../../kinu.css"></head>')
            page = page.replace('<h2 class="kn-hero__title"', '<h1 class="kn-hero__title"', 1)
            title_start = page.index('<h1 class="kn-hero__title"')
            title_end = page.index('</h2>', title_start)
            page = page[:title_end] + '</h1>' + page[title_end + 5:]
        (target / "index.html").write_text(page, encoding="utf-8")
    DIST.mkdir(exist_ok=True)
    for name in ("index.html", "styles.css", "script.js", "navigation.css", "navigation.js", "kinu.css", "intro.js", "intro.css", "new-brand.css", "social.css"):
        shutil.copyfile(ROOT / name, DIST / name)
    index = (ROOT / "index.html").read_text(encoding="utf-8").replace('<!-- TOBOMOMO_HEADER -->', (ROOT / "header.html").read_text(encoding="utf-8")).replace('</head>', '<link rel="stylesheet" href="navigation.css"><link rel="stylesheet" href="intro.css"></head>')
    (DIST / "index.html").write_text(index, encoding="utf-8")
    shutil.copytree(ROOT / "assets", DIST / "assets", dirs_exist_ok=True)
    from build_brands import generate
    generate(ROOT, DIST)
    # Explicit document links support both file:// preview and HTTP hosting.
    from urllib.parse import urlsplit
    import re
    def document_link(match):
        href = match.group(1)
        parts = urlsplit(href)
        if not parts.scheme and not parts.netloc and parts.path.endswith("/"):
            href = parts.path + "index.html" + ("?" + parts.query if parts.query else "") + ("#" + parts.fragment if parts.fragment else "")
        return 'href="' + href + '"'
    for document in DIST.rglob("*.html"):
        content = document.read_text(encoding="utf-8")
        prefix = "" if document.parent == DIST else "../../"
        content = content.replace("</head>", '<link rel="stylesheet" href="' + prefix + 'social.css"></head>')
        content = content.replace("</footer>", (ROOT / "social.html").read_text(encoding="utf-8") + "</footer>", 1)
        document.write_text(re.sub(r'href="([^"]*)"', document_link, content), encoding="utf-8")
    print("Tobomomo ready: tobomomo-site/dist/")

if __name__ == "__main__":
    main()
