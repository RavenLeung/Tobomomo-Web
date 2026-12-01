"""Build shared brand navigation and new introductory pages from brands.json."""
import json
from html import escape

def generate(root, dist):
    data=json.loads((root/'brands.json').read_text(encoding="utf-8"))
    links=lambda prefix: ''.join(f'<a href="{prefix}brands/{b["path"]}/">{b["name"]}</a>' for b in data)
    header=(root/'header.html').read_text(encoding="utf-8")
    import re
    header=re.sub(r'(<div class="tm-brand-links"[^>]*>).*?(</div>)',lambda m:m[1]+links('')+m[2],header,flags=re.S)
    (dist/'brands.js').write_text('const brands='+json.dumps(data)+';', encoding="utf-8")
    for b in data:
        if 'sections' not in b:continue
        target=dist/'brands'/b['path'];target.mkdir(parents=True,exist_ok=True)
        sections=''
        for key,label,title,copy in b['sections']:
            content=''.join(f'<p>{escape(part.strip())}</p>' for part in copy.split('|'))
            sections+=f'<section class="nb-section" id="{key}"><p class="nb-eyebrow">{label}</p><h2>{title}</h2><div class="'+('nb-food' if key=='food' else 'nb-copy')+'">'+content+'</div></section>'
        sections+='<section class="nb-section" id="visit"><p class="nb-eyebrow">Visit Tobomomo</p><h2>Find us in Melbourne.</h2><address>237 Swanston St, Melbourne VIC 3000</address><p>Monday–Sunday · 11:00 am–11:00 pm</p><a class="nb-button" href="https://www.google.com/maps/search/?api=1&amp;query=237%20Swanston%20St%20Melbourne%20VIC%203000">Get directions ↗</a></section>'
        chapters=''.join(f'<a href="#{x[0]}">{x[1]}</a>' for x in b['sections'])+'<a href="#visit">Visit Us</a>'
        localheader=header.replace('href="./"','href="../../"').replace('href="#','href="../../#').replace('href="brands/','href="../../brands/')
        page=f'''<!doctype html><html lang="en-AU"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{b['name']} | Tobomomo</title><meta name="description" content="{escape(b['description'],quote=True)}"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600&amp;family=Fraunces:ital,wght@0,400;1,400&amp;display=swap"><link rel="stylesheet" href="../../new-brand.css"><link rel="stylesheet" href="../../navigation.css"><link rel="stylesheet" href="../../intro.css"><script src="../../intro.js" defer></script><script src="../../navigation.js" defer></script></head><body>{localheader}<div class="tm-layout"><aside class="tm-chapters"><strong>{b['name']}</strong><button class="tm-chapters-toggle" aria-expanded="false" aria-controls="chapters">Chapters</button><nav id="chapters" aria-label="Brand chapters">{chapters}</nav></aside><main class="tm-content new-brand {b['tone']}"><section class="nb-hero"><div><p class="nb-eyebrow">A Tobomomo brand</p><h1>{b['name']}</h1><p>{b['description']}</p><a class="nb-button" href="#story">Discover the brand ↓</a></div><div class="nb-logo"><img src="../../assets/{b['image']}" alt="{b['name']}"></div></section>{sections}</main></div><footer class="nb-footer"><p>TOBOMOMO / OUR BRANDS</p><nav aria-label="Our brands">{links('../../')}</nav><p>© 2026 Tobomomo</p></footer></body></html>'''
        (target/'index.html').write_text(page, encoding="utf-8")
    # Keep the maintained header template as the single shared markup source;
    # generated navigation entries come from the catalogue.
    for path in [dist/'index.html',dist/'brands/kinu/index.html',dist/'brands/okioki/index.html']:
        page=path.read_text(encoding="utf-8");prefix='' if path.parent==dist else '../../'
        page=re.sub(r'(<div class="tm-brand-links"[^>]*>).*?(</div>)',lambda m:m[1]+links(prefix)+m[2],page,flags=re.S)
        if path.parent==dist:
            page=page.replace('<a href="brands/kinu/">KINU</a><a href="brands/okioki/">OkiOki</a></nav><p>©',links('')+'</nav><p>©')
        path.write_text(page, encoding="utf-8")
