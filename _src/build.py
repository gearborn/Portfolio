#!/usr/bin/env python3
"""Builds the static site. No dependencies beyond Python 3.

  CONTACT_EMAIL=<your address> python3 _src/build.py

Edit the words in _src/content.py, run this, commit the result.
Without CONTACT_EMAIL, contact buttons go to LinkedIn and no address is printed.
--preview DIR writes a copy whose links name index.html, for hosts without folder indexes."""
import html, json, os, re, shutil, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
import content as C

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PREVIEW = sys.argv[sys.argv.index('--preview')+1] if '--preview' in sys.argv else None
OUT = PREVIEW or ROOT
SIZES = {}
for f in os.listdir(f'{ROOT}/assets/img'):
    if f.endswith('.webp'):
        b = open(f'{ROOT}/assets/img/{f}', 'rb').read(64)
        k = b[12:16]
        if k == b'VP8 ':
            w, h = (int.from_bytes(b[i:i+2], 'little') & 0x3fff for i in (26, 28))
        elif k == b'VP8L':
            n = int.from_bytes(b[21:25], 'little'); w, h = (n & 0x3fff)+1, ((n >> 14) & 0x3fff)+1
        else:
            w, h = int.from_bytes(b[24:27], 'little')+1, int.from_bytes(b[27:30], 'little')+1
        SIZES[f] = (w, h)


def img(name, alt, sizes='100vw', eager=False, cls=''):
    fs = sorted((SIZES[f][0], f) for f in SIZES if re.fullmatch(re.escape(name)+r'(-\d+)?\.webp', f))
    w, h = SIZES[fs[-1][1]]
    ss = f' srcset="{", ".join(f"[[/assets/img/{f}]] {n}w" for n, f in fs)}" sizes="{sizes}"' if len(fs) > 1 else ''
    return (f'<img src="[[/assets/img/{fs[-1][1]}]]"{ss} width="{w}" height="{h}" alt="{html.escape(alt)}"'
            + (f' class="{cls}"' if cls else '') + (' fetchpriority="high"' if eager else ' loading="lazy"') + '>')


def mail(subject, body=''):
    if not C.EMAIL:
        return C.LINKEDIN
    q = urllib.parse.urlencode({'subject': subject, **({'body': body} if body else {})}, quote_via=urllib.parse.quote)
    return html.escape(f'mailto:{C.EMAIL}?{q}')


def address(cls='mail'):
    """The visible contact line: the address, or LinkedIn when none is configured."""
    if C.EMAIL:
        return f'<a class="{cls}" href="mailto:{C.EMAIL}">{C.EMAIL}</a>'
    return f'<a class="{cls}" href="{C.LINKEDIN}">Message me on LinkedIn</a>'


def ld(o):
    return '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + '</script>'


NAV = [('/entertainment/', 'Entertainment'), ('/work/', 'Selected work'), ('/services/', 'Services'),
       ('/ventures/', 'Ventures'), ('/about/', 'About'), ('/contact/', 'Contact')]


def page(path, title, desc, body, og='home', extra='', index=True):
    def cur(p):
        return ' aria-current="page"' if path == p else (' aria-current="true"' if path.startswith(p) else '')
    links = ''.join(f'<a href="[[{p}]]"{cur(p)}>{t}</a>' for p, t in NAV)
    url = C.SITE + path
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{html.escape(desc)}">
{f'<link rel="canonical" href="{url}">' if index else '<meta name="robots" content="noindex">'}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Corey Hanley">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{C.SITE}/assets/og/{og}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="[[/assets/favicon.svg]]" type="image/svg+xml">
<link rel="preload" href="[[/assets/fonts/newsreader-latin-wght-normal.woff2]]" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="[[/assets/site.css]]">
<script>document.documentElement.className="js"</script>
{extra}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
<a class="name" href="[[/]]"{' aria-current="page"' if path == '/' else ''}>Corey Hanley</a>
<button class="menu" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
<nav class="nav" id="nav" aria-label="Main">{links}<a class="cv" href="[[/resume/]]"{cur('/resume/')}>Résumé</a></nav>
</div></header>
<main id="main" tabindex="-1">
{body}
</main>
<footer class="foot"><div class="wrap">
{'' if path == '/contact/' else '<h2>Have a role, a project or a question?</h2>'}
{'' if path == '/contact/' else address()}
<nav aria-label="Footer"{' class="only"' if path == '/contact/' else ''}>{links}<a href="[[/resume/]]">Résumé</a><a href="{C.LINKEDIN}">LinkedIn</a><a href="{C.IMDB}">IMDb</a></nav>
<small>© 2026 Corey Hanley. Film, television and podcast artwork belongs to its respective owners and is shown to identify work I contributed to.</small>
</div></footer>
<script src="[[/assets/site.js]]" defer></script>
</body>
</html>
'''
    up = '' if path == '/' else '../' * (path.strip('/').count('/') + 1)
    if path == '/404.html':  # served at any depth, so it needs absolute links
        up = '' if PREVIEW else C.SITE_PATH + '/'

    def rel(m):
        t = m[1]
        if PREVIEW and t.endswith('/'):
            t += 'index.html'
        return (up + t.lstrip('/')) or './'
    doc = re.sub(r'\[\[(.*?)\]\]', rel, doc)
    f = OUT + (path if path.endswith('.html') else path + 'index.html')
    os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, 'w', encoding='utf-8').write(doc)


if PREVIEW:
    shutil.rmtree(OUT, ignore_errors=True)
    shutil.copytree(f'{ROOT}/assets', f'{OUT}/assets')
urls = C.build(page, img, mail, ld, address)
if not PREVIEW:
    open(f'{OUT}/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + ''.join(f'<url><loc>{C.SITE}{u}</loc></url>\n' for u in urls) + '</urlset>\n')
    open(f'{OUT}/robots.txt', 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {C.SITE}/sitemap.xml\n')
print(len(urls), 'pages.', '' if C.EMAIL else 'CONTACT_EMAIL is not set: contact buttons go to LinkedIn.')
