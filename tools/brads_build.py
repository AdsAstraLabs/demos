# Brad's demo: build inner pages from ~/demos/tools/brads_content/*.json
# Usage: python -X utf8 brads_build.py <assettag>
import json, os, re, sys, glob, html
from datetime import date

ROOT = os.path.expanduser('~/demos/brads')
CONTENT = os.path.expanduser('~/demos/tools/brads_content')
BASE = 'https://adsastralabs.github.io/demos/brads/'
TAG = sys.argv[1] if len(sys.argv) > 1 else 'x'
CID = 'https://maps.google.com/?cid=12201210754367564112'
PHONE = '(705) 607-2684'
TEL = 'tel:+17056072684'

home = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()

def grab(start, end_tag, src=home):
    i = src.index(start); j = src.index(end_tag, i) + len(end_tag)
    return src[i:j]

SPRITE = grab('<svg width="0" height="0"', '</svg>')
# pristine copies of the home chrome (home gets rewritten links after the first run)
_ORIG = os.path.join(CONTENT, '_chrome_orig.json')
if os.path.exists(_ORIG):
    _o = json.load(open(_ORIG, encoding='utf-8')); HEADER, FOOTER = _o['header'], _o['footer']
else:
    HEADER = grab('<header id="hd">', '</header>'); FOOTER = grab('<footer class="ft2">', '</footer>')
    json.dump({'header': HEADER, 'footer': FOOTER}, open(_ORIG, 'w', encoding='utf-8'))
MBAR = grab('<div class="mbar">', '</div>')
GBIG = grab('<a class="gbig"', '</a>')
SOC = grab('<div class="soc">', '</div>', FOOTER)

# ---------- pages ----------
pages = {}
for f in sorted(glob.glob(os.path.join(CONTENT, '[!_]*.json'))):
    d = json.load(open(f, encoding='utf-8'))
    pages[d['slug']] = d

SERVICE_ORDER = ['services/tree-removal', 'services/dangerous-tree-removal', 'services/crane-merlo-tree-removal',
                 'services/tree-pruning-hedge-trimming', 'services/stump-grinding', 'services/emergency-storm-tree-service',
                 'services/ash-tree-removal-emerald-ash-borer', 'firewood']
TOWN_ORDER = ['service-areas/barrie-on', 'service-areas/innisfil-on', 'service-areas/bradford-on',
              'service-areas/oro-medonte-on', 'service-areas/essa-angus-on']
POST_ORDER = ['blog/barrie-tree-removal-permit', 'blog/storm-damaged-tree-what-to-do-ontario',
              'blog/emerald-ash-borer-simcoe-county', 'blog/hiring-a-tree-service-checklist-ontario',
              'blog/spongy-moth-barrie', 'blog/merlo-vs-climber-vs-crane-tree-removal']

def esc(s): return html.escape(s, quote=True)

def rel(depth): return '../' * depth

# link rewrites for the shared chrome on inner pages
NAV_MAP = {'#services': 'services/', '#merlo': 'services/crane-merlo-tree-removal/', '#crew': 'about/',
           '#reviews': '#reviews', '#roots': 'roots-of-kindness/', '#areas': 'service-areas/', '#top': '', '#quote': '#quote',
           '#storm': 'services/emergency-storm-tree-service/', '#process': '#process', '#work': '#work'}

def chrome_links(block, r, footer=False):
    def sub(m):
        h = m.group(1)
        return 'href="' + r + NAV_MAP.get(h, h) + '"'
    out = re.sub(r'href="(#[a-z]+)"', sub, block)
    return out

def header_for(r, current=''):
    h = chrome_links(HEADER, r)
    # nav: add Blog, mark current
    h = h.replace('<a href="' + r + '#reviews">Reviews</a>', '<a href="' + r + '#reviews">Reviews</a><a href="' + r + 'blog/">Blog</a>')
    for slug_prefix, label in [('services', 'Services'), ('about', 'Our Family'), ('roots-of-kindness', 'Roots of Kindness'), ('service-areas', 'Areas'), ('blog', 'Blog')]:
        if current.startswith(slug_prefix):
            h = re.sub(r'(<a href="[^"]*")(>' + re.escape(label) + r'</a>)', r'\1 aria-current="page"\2', h, count=1)
    return h

FOOT_SERV = {'Tree removal': 'services/tree-removal/', 'Pruning &amp; hedges': 'services/tree-pruning-hedge-trimming/',
             'Stump grinding': 'services/stump-grinding/', '24/7 emergency': 'services/emergency-storm-tree-service/',
             'Merlo removals': 'services/crane-merlo-tree-removal/', 'Firewood': 'firewood/'}
FOOT_TOWN = {'Barrie': 'service-areas/barrie-on/', 'Innisfil': 'service-areas/innisfil-on/', 'Shanty Bay': 'service-areas/oro-medonte-on/',
             'Oro-Medonte': 'service-areas/oro-medonte-on/', 'Bradford': 'service-areas/bradford-on/', 'Essa &amp; Utopia': 'service-areas/essa-angus-on/'}

def footer_for(r):
    f = FOOTER
    for label, url in list(FOOT_SERV.items()) + list(FOOT_TOWN.items()):
        f = re.sub(r'<li><a href="#[a-z]+">' + re.escape(label) + '</a></li>', '<li><a href="' + r + url + '">' + label + '</a></li>', f)
    f = f.replace('<a class="f-more" href="#areas">', '<a class="f-more" href="' + r + 'service-areas/">')
    f = f.replace('href="mailto:info@bradstreeservice.ca?subject=Job%20application">Apply', 'href="' + r + 'careers/">Apply')
    f = chrome_links(f, r)
    links = ('<nav class="ft-links" aria-label="More pages"><a href="{r}about/">About</a><a href="{r}services/">Services</a>'
             '<a href="{r}service-areas/">Service areas</a><a href="{r}blog/">Blog</a><a href="{r}careers/">Careers</a>'
             '<a href="{r}roots-of-kindness/">Roots of Kindness</a><a href="{r}firewood/">Firewood</a></nav>').format(r=r)
    f = f.replace('<div class="copy2">', links + '<div class="copy2">', 1)
    return f.replace('src="img/', 'src="' + r + 'img/')

def fix_assets(block, r):
    block = re.sub(r'(src|href|srcset)="(img/|media/|assets/|favicon)', lambda m: m.group(1) + '="' + r + m.group(2), block)
    return block

def img_pair(path):
    # img/x-1600.webp -> (800 variant, 1600)
    if path.endswith('-1600.webp'):
        return path.replace('-1600.webp', '-800.webp'), path
    return path, path

def img_size(path):
    try:
        from PIL import Image
        return Image.open(os.path.join(ROOT, path)).size
    except Exception:
        return (1600, 1067)

# ---------- reviews (verbatim from home) ----------
REVIEWS = [
    ("Frank B.", "We had a large maple tree that had suffered some major structural damage. Brad prioritized the removal, provided a quote on the spot, and was back two days later with a full crew. Incredibly professional, punctual, and did exactly what we agreed to leaving no mess behind."),
    ("Paul M.", "Brad and crew arrived when they said they would. Crew of seven dropped 15 trees and walked it all off the property (400 ft) and cleaned up in less than three hours. You can't tell they were here. The price was very competitive. I highly recommend Brad's Tree Service."),
    ("Andreia S.", "They were very busy because of the storms, but as soon as they found a spot available, they came and did the job. It was faster than we were expecting honestly. Very professional. They left all the wood as per our request but kept it organized."),
    ("Jennie F.", "The crew did a great job removing the tree and cleaning up all debris. They took great care not to damage the structures surrounding it. I had many quotes and theirs was the best. I would recommend this company to anyone needing trees removed."),
]
GSVG = re.search(r'<svg class="g gw" viewBox="0 0 48 48"[^>]*>.*?</svg>', GBIG, re.S).group(0).replace('class="g gw"', 'class="g"').replace(' aria-label="Google"', ' aria-hidden="true"')
STARS = '<span class="ip-stars" aria-hidden="true">★★★★★</span>'

def reviews_band(r, idx):
    picks = [REVIEWS[(idx + k) % len(REVIEWS)] for k in range(3)]
    cols = ''.join('<figure class="ip-rq">{g}{s}<blockquote>{t}</blockquote><figcaption><b>{n}</b> · Google review</figcaption></figure>'.format(g=GSVG, s=STARS, t=esc(t), n=esc(n)) for n, t in picks)
    return ('<section class="dk ip-revs" aria-labelledby="rv-h"><div class="wrap">'
            '<div class="ip-revs-top"><div><span class="kick">Reviews</span><h2 id="rv-h">811 homeowners on Google.<br><em>4.9 out of 5.</em></h2></div>'
            '<a class="ip-rcard" href="' + CID + '" rel="noopener">' + GSVG + '<b>4.9</b>' + STARS + '<small>811 Google reviews</small><span class="ip-rlink">Read them on Google &rarr;</span></a></div>'
            '<div class="ip-rcols">' + cols + '</div></div></section>')

# ---------- building blocks ----------
def cta_box(r, title="Not sure what your tree needs?", text="Brad comes out, looks at it with you and gives you a straight price. Free, no obligation."):
    return ('<aside class="ip-cta"><div><p class="ip-cta-h">' + title + '</p><p>' + text + '</p></div>'
            '<div class="ip-cta-b"><a class="btn btn-call" href="' + TEL + '"><svg><use href="#i-phone"/></svg>' + PHONE + '</a>'
            '<a class="btn btn-quote" href="' + r + '#quote">Free estimate</a></div></aside>')

def hero(d, r, crumbs, extra=''):
    sm, lg = img_pair(d['hero'])
    w, h = img_size(lg)
    bc = ''.join(('<li><a href="{u}">{t}</a></li>'.format(u=u, t=esc(t)) if u is not None else '<li aria-current="page">{t}</li>'.format(t=esc(t))) for t, u in crumbs)
    return ('<section class="ip-hero dk">'
            '<img class="ip-hbg" src="{r}{lg}" srcset="{r}{sm} 800w, {r}{lg} {w}w" sizes="(max-width:700px) 300px, 100vw" alt="{alt}" width="{w}" height="{h}" fetchpriority="high" decoding="async">'
            '<div class="wrap ip-hin">'
            '<nav class="ip-bc" aria-label="Breadcrumb"><ol>{bc}</ol></nav>'
            '<span class="kick">{k}</span><h1>{h1}</h1><p class="ip-lede">{lede}</p>'
            '<div class="ip-hcta"><a class="btn btn-call cta2" href="' + TEL + '"><span class="ci"><svg><use href="#i-phone"/></svg></span><span class="ct"><b>' + PHONE + '</b><small>Free estimates · Answered 24/7</small></span></a>'
            '<a class="btn btn-quote cta2" href="{r}#quote"><span class="ci"><svg><use href="#i-clip"/></svg></span><span class="ct"><b>Get a free estimate</b><small>Quick form, photos welcome</small></span></a>'
            + fix_assets(GBIG, r) + '</div>'
            '<ul class="ip-trust"><li><img src="{r}img/isa-seal-s.webp" alt="" width="74" height="120">ISA Certified Arborists</li><li><svg><use href="#i-shield"/></svg>$5M liability + WSIB</li><li><svg><use href="#i-clock"/></svg>24/7 emergency service</li><li><svg><use href="#i-shield"/></svg>Family-run since 2017</li></ul>'
            '{extra}</div></section><div class="hivis" aria-hidden="true"></div>').format(
        r=r, lg=lg, sm=sm, w=w, h=h, alt=esc(d.get('hero_alt', '')), bc=bc, k=esc(d['kicker']), h1=esc(d['h1']), lede=esc(d['lede']), extra=extra)

def toc_from(body):
    hs = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
    if len(hs) < 3: return ''
    return '<nav class="ip-toc" aria-label="On this page"><p class="ip-toc-h">On this page</p><ol>' + ''.join('<li><a href="#{}">{}</a></li>'.format(i, re.sub('<[^>]+>', '', t)) for i, t in hs) + '</ol></nav>'

def body_with_cta(body, r):
    body = body.replace('{root}', r)
    # remove any em/en dashes that slipped in
    body = body.replace('—', ', ').replace('–', '-')
    hs = [m.start() for m in re.finditer(r'<h2 ', body)]
    if len(hs) >= 3:
        i = hs[2]
        body = body[:i] + cta_box(r) + body[i:]
    return body

def faq_html(faq):
    if not faq: return ''
    items = ''.join('<details class="ip-q"><summary>{}</summary><p>{}</p></details>'.format(esc(q), esc(a)) for q, a in faq)
    return '<section class="ip-faq" aria-labelledby="faq-h"><h2 id="faq-h">Questions we get asked</h2>' + items + '</section>'

def sources_html(src):
    if not src: return ''
    return '<section class="ip-src" aria-labelledby="src-h"><h2 id="src-h" class="ip-src-h">Sources</h2><ol>' + ''.join('<li><a href="{}" rel="noopener">{}</a></li>'.format(esc(u), esc(t)) for t, u in src) + '</ol></section>'

def card(slug, r, big=False):
    d = pages.get(slug)
    if not d: return ''
    c = d['card']; im = c.get('img') or img_pair(d['hero'])[0]
    w, h = img_size(im)
    return ('<a class="ip-card{b}" href="{r}{s}/"><span class="ip-cimg"><img src="{r}{im}" alt="" width="{w}" height="{h}" loading="lazy" decoding="async"></span>'
            '<span class="ip-cb"><b>{t}</b><span>{bl}</span><i>Read more &rarr;</i></span></a>').format(b=' big' if big else '', r=r, s=slug, im=im, w=w, h=h, t=esc(c['title']), bl=esc(c['blurb']))

def related_html(d, r):
    rel_ = [s for s in d.get('related', []) if s in pages][:3]
    if not rel_: return ''
    return '<section class="ip-rel" aria-labelledby="rel-h"><div class="wrap"><h2 id="rel-h">Keep reading</h2><div class="ip-grid">' + ''.join(card(s, r) for s in rel_) + '</div></div></section>'

def aside(r, d):
    return ('<aside class="ip-side"><div class="ip-sc">'
            '<p class="ip-sc-h">Talk to Brad\'s crew</p>'
            '<a class="btn btn-call" href="' + TEL + '"><svg><use href="#i-phone"/></svg>' + PHONE + '</a>'
            '<a class="btn btn-quote" href="' + r + '#quote">Free estimate</a>'
            '<ul class="ip-facts"><li><b>Office</b><span>Mon to Fri, 9:00 to 3:30</span></li><li><b>Emergencies</b><span>24 hours, 7 days</span></li><li><b>Estimates</b><span>Free, on site, with Brad</span></li><li><b>Insured</b><span>$5M liability + WSIB</span></li></ul>'
            '<a class="ip-sg" href="' + CID + '" rel="noopener">' + GSVG + '<span><b>4.9</b> ' + STARS + '<small>811 Google reviews</small></span></a>'
            '<div class="ip-isa"><img src="' + r + 'img/isa-seal-s.webp" alt="ISA Certified Arborist seal" width="74" height="120" loading="lazy"><span><b>ISA Certified Arborists</b><small>On every crew</small></span></div>'
            '</div></aside>')

def fmt_date(s):
    y, m, d_ = s.split('-'); months = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
    return '{} {}, {}'.format(months[int(m) - 1], int(d_), y)

# ---------- schema ----------
BIZ = BASE + '#biz'
def schema(d, url, crumbs):
    g = [{"@type": "WebPage", "@id": url + '#webpage', "url": url, "name": d['title'], "description": d['description'],
          "isPartOf": {"@id": BASE + '#website'}, "about": {"@id": BIZ}, "inLanguage": "en-CA",
          "primaryImageOfPage": BASE + d['hero']},
         {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": t, "item": (BASE + (u_ or '')) if u_ is not None else url} for i, (t, u_) in enumerate(crumbs_abs(crumbs))]}]
    t = d['type']
    if t in ('service', 'town', 'firewood') and d.get('service'):
        s = {"@type": "Service", "@id": url + '#service', "name": d['service']['name'], "serviceType": d['service']['serviceType'],
             "provider": {"@id": BIZ}, "url": url, "description": d['description'], "image": BASE + d['hero'],
             "areaServed": [{"@type": "City", "name": n} for n in (['Barrie', 'Innisfil', 'Bradford West Gwillimbury', 'Oro-Medonte', 'Essa'] if t != 'town' else [d['h1'].split(' in ')[-1].split(',')[0].rstrip('.')])] + [{"@type": "AdministrativeArea", "name": "Simcoe County"}]}
        if t == 'firewood':
            s["offers"] = [{"@type": "Offer", "name": n, "price": p, "priceCurrency": "CAD"} for n, p in [("Big bag of seasoned firewood", "10"), ("Face cord", "170"), ("Bush cord", "450")]]
        g.append(s)
    if t == 'post':
        g.append({"@type": "BlogPosting", "@id": url + '#article', "headline": d['h1'], "description": d['description'], "image": BASE + d['hero'],
                  "datePublished": d['date'], "dateModified": d['date'], "author": {"@id": BIZ}, "publisher": {"@id": BIZ},
                  "mainEntityOfPage": {"@id": url + '#webpage'}, "inLanguage": "en-CA"})
    if t == 'about':
        g[0]["@type"] = ["WebPage", "AboutPage"]
    if d.get('faq'):
        g.append({"@type": "FAQPage", "@id": url + '#faq', "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d['faq']]})
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False)

def crumbs_abs(crumbs):
    out = []
    for t, u in crumbs:
        out.append((t, CRUMB_ABS.get(t, None) if u is not None else None))
    return out
CRUMB_ABS = {}

# ---------- page shell ----------
def shell(d, slug, r, main, crumbs, extra_head=''):
    url = BASE + (slug + '/' if slug else '')
    hero_lg = img_pair(d['hero'])[1]; hero_sm = img_pair(d['hero'])[0]
    head = ('<!doctype html>\n<html lang="en-CA">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
            '<meta name="robots" content="noindex,nofollow">\n'
            '<title>{t}</title>\n<meta name="description" content="{de}">\n<link rel="canonical" href="{url}">\n'
            '<link rel="icon" href="{r}favicon.ico" sizes="any"><link rel="apple-touch-icon" href="{r}img/apple-touch.png">\n<meta name="theme-color" content="#0f2416">\n'
            '<meta property="og:type" content="{ogt}"><meta property="og:title" content="{t}"><meta property="og:description" content="{de}"><meta property="og:url" content="{url}"><meta property="og:image" content="{base}{hl}"><meta property="og:site_name" content="Brad\'s Tree Service">\n'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
            '<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@500;600;700;800&family=Figtree:wght@400;500;600;700;800&display=swap" rel="stylesheet">\n'
            '<link rel="preload" as="image" href="{r}{hl}" imagesrcset="{r}{hs} 800w, {r}{hl} 1600w" imagesizes="(max-width:700px) 300px, 100vw" fetchpriority="high">\n'
            '<link rel="stylesheet" href="{r}assets/site.css?v={tag}">\n<link rel="stylesheet" href="{r}assets/inner.css?v={tag}">\n'
            '<link rel="alternate" type="text/plain" href="{r}llms.txt" title="LLM summary">\n'
            '<script type="application/ld+json">{sch}</script>\n{extra}</head>\n').format(
        t=esc(d['title']), de=esc(d['description']), url=url, r=r, ogt='article' if d['type'] == 'post' else 'website',
        base=BASE, hl=hero_lg, hs=hero_sm, tag=TAG, sch=schema(d, url, crumbs), extra=extra_head)
    body = ('<body class="sub">\n' + fix_assets(SPRITE, r) + '\n' + fix_assets(header_for(r, slug), r) + '\n<main id="main">\n' + main +
            '\n</main>\n' + footer_for(r) + '\n' + chrome_links(MBAR, r) + '\n<script src="' + r + 'assets/inner.js?v=' + TAG + '" defer></script>\n</body>\n</html>\n')
    return head + body

def write(slug, htmltext):
    p = os.path.join(ROOT, slug, 'index.html') if slug else os.path.join(ROOT, 'index.html')
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8', newline='\n').write(htmltext)

# ---------- detail pages ----------
SECTION = {'service': ('Services', 'services/'), 'firewood': ('Services', 'services/'), 'town': ('Service areas', 'service-areas/'),
           'post': ('Blog', 'blog/')}
CRUMB_ABS.update({'Home': '', 'Services': 'services/', 'Service areas': 'service-areas/', 'Blog': 'blog/'})

def build_detail(slug, d, idx):
    depth = slug.count('/') + 1; r = rel(depth)
    crumbs = [('Home', r)]
    if d['type'] in SECTION:
        n, u = SECTION[d['type']]; crumbs.append((n, r + u))
    crumbs.append((d['kicker'] if d['type'] != 'post' else d['card']['title'], None))
    byline = ''
    if d['type'] == 'post':
        byline = '<p class="ip-by">By the Brad\'s Tree Service crew, ISA Certified Arborists · Updated <time datetime="{0}">{1}</time></p>'.format(d['date'], fmt_date(d['date']))
    elif d['type'] in ('service', 'town', 'firewood'):
        byline = '<p class="ip-by">Brad\'s Tree Service · ISA Certified Arborists · Updated <time datetime="{0}">{1}</time></p>'.format(d['date'], fmt_date(d['date']))
    answer = '<div class="ip-ans"><p class="ip-ans-h">The short answer</p><p>' + esc(d['answer']) + '</p></div>' if d.get('answer') else ''
    art = ('<article class="ip-art">' + byline + answer + toc_from(d['body']) + '<div class="ip-prose">' + body_with_cta(d['body'], r) + '</div>' +
           faq_html(d.get('faq')) + cta_box(r, 'Ready when you are.', 'Call or text ' + PHONE + ', or send photos with the estimate form. Emergencies are answered 24/7.') +
           sources_html(d.get('sources')) + '</article>')
    main = (hero(d, r, crumbs) + '<section class="ip-body"><div class="wrap ip-cols">' + art + aside(r, d) + '</div></section>' +
            reviews_band(r, idx) + related_html(d, r))
    write(slug, shell(d, slug, r, main, crumbs))

# ---------- hubs ----------
def build_hub(slug, meta, cards_html, intro_html='', crumbs_name=''):
    r = rel(1)
    d = dict(meta); d.setdefault('faq', []); d['body'] = ''
    crumbs = [('Home', r), (crumbs_name, None)]
    main = (hero(d, r, crumbs) + '<section class="ip-body ip-hub"><div class="wrap">' + intro_html + cards_html + cta_box(r) + '</div></section>' + reviews_band(r, 1))
    write(slug, shell(d, slug, r, main, crumbs))

HOME_CARD_LINKS = {'Dangerous tree removal': 'services/dangerous-tree-removal/', 'Pruning &amp; hedge trimming': 'services/tree-pruning-hedge-trimming/',
                   'Stump grinding': 'services/stump-grinding/', 'Emergency &amp; storm work': 'services/emergency-storm-tree-service/',
                   'Wood &amp; brush chipping': 'services/tree-removal/', 'Merlo removals': 'services/crane-merlo-tree-removal/'}

def update_home():
    p = os.path.join(ROOT, 'index.html'); s = open(p, encoding='utf-8').read()
    # service card titles link to their pages
    for label, url in HOME_CARD_LINKS.items():
        s = s.replace('<h3>' + label + '</h3>', '<h3><a class="sv-l" href="' + url + '">' + label + '</a></h3>')
    # nav: Blog
    if '>Blog</a>' not in s.split('</nav>')[0]:
        s = s.replace('<a href="#reviews">Reviews</a>', '<a href="#reviews">Reviews</a><a href="blog/">Blog</a>', 1)
    # footer -> real pages (idempotent)
    i = s.index('<footer class="ft2">'); j = s.index('</footer>', i) + len('</footer>')
    f = s[i:j]
    s = s[:i] + footer_for('') + s[j:]
    # schema graph
    biz = {"@type": ["TreeService", "LocalBusiness"], "@id": BIZ, "name": "Brad's Tree Service Ltd.", "alternateName": "Brad's Tree Service",
           "url": BASE, "telephone": "+1-705-607-2684", "email": "info@bradstreeservice.ca", "foundingDate": "2017",
           "logo": BASE + "img/logo-dark.png", "image": [BASE + "img/crew-team-1600.webp", BASE + "img/ig-merlo-street-1600.webp"],
           "description": "Family-run tree service in Essa, just outside Barrie, since 2017. ISA Certified Arborists, $5 million liability plus WSIB. Tree removal, dangerous trees, Merlo and crane removals, pruning, stump grinding and 24/7 storm work across Simcoe County.",
           "founder": [{"@type": "Person", "name": "Brad"}, {"@type": "Person", "name": "Eden"}],
           "address": {"@type": "PostalAddress", "streetAddress": "5413 County Road 90", "addressLocality": "Essa", "addressRegion": "ON", "addressCountry": "CA"},
           "hasMap": "https://maps.google.com/?cid=12201210754367564112",
           "areaServed": [{"@type": "City", "name": n} for n in ["Barrie", "Innisfil", "Shanty Bay", "Oro-Medonte", "Gilford", "Bradford", "Thornton", "Stroud", "Essa", "Utopia", "Angus"]] + [{"@type": "AdministrativeArea", "name": "Simcoe County"}],
           "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "00:00", "closes": "23:59", "description": "Emergency calls 24/7"},
                                         {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "09:00", "closes": "15:30", "description": "Office"}],
           "award": ["Three Best Rated: Top 3 tree services in Barrie, 2017 to 2024", "Barrie Advance Readers' Choice 2019", "Barrie Advance Readers' Choice 2020"],
           "knowsAbout": ["Tree removal", "Hazardous tree removal", "Crane tree removal", "Grapple saw tree removal", "Tree pruning", "Hedge trimming", "Stump grinding", "Storm damage", "Emerald ash borer", "Spongy moth", "Firewood"],
           "slogan": "Barrie's crew for the tough trees.",
           "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": pages[s_]['service']['name'], "url": BASE + s_ + '/'}} for s_ in SERVICE_ORDER if s_ in pages and pages[s_].get('service')],
           "sameAs": ["https://bradstreeservice.ca/", "https://www.instagram.com/bradstreeservicebarrie/", "https://www.facebook.com/bradstreeservicebarrie/", "https://twitter.com/brad_tree", "https://www.youtube.com/channel/UCx8ilhJ-i3uNWnZGsx5Sebg", "https://linktr.ee/bradstreeservice", "https://maps.google.com/?cid=12201210754367564112"]}
    site = {"@type": "WebSite", "@id": BASE + '#website', "url": BASE, "name": "Brad's Tree Service", "publisher": {"@id": BIZ}, "inLanguage": "en-CA"}
    wp = {"@type": "WebPage", "@id": BASE + '#webpage', "url": BASE, "name": "Tree Removal Barrie | ISA Certified Arborists | Brad's Tree Service", "isPartOf": {"@id": BASE + '#website'}, "about": {"@id": BIZ}, "inLanguage": "en-CA"}
    js = json.dumps({"@context": "https://schema.org", "@graph": [biz, site, wp]}, ensure_ascii=False)
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + js + '</script>', s, count=1, flags=re.S)
    if 'rel="canonical"' not in s:
        s = s.replace('<link rel="icon"', '<link rel="canonical" href="' + BASE + '">\n<link rel="alternate" type="text/plain" href="llms.txt" title="LLM summary">\n<link rel="icon"', 1)
    s = re.sub(r'assets/site\.css\?v=[a-z0-9]+', 'assets/site.css?v=' + TAG, s)
    open(p, 'w', encoding='utf-8', newline='').write(s)

def main():
    update_home()
    order =SERVICE_ORDER + TOWN_ORDER + POST_ORDER + ['about', 'careers', 'roots-of-kindness']
    built = []
    for i, s in enumerate(order):
        if s in pages:
            build_detail(s, pages[s], i); built.append(s)
    r = '../'
    # services hub
    svc = [s for s in SERVICE_ORDER if s in pages]
    build_hub('services', {'type': 'hub', 'title': "Tree Services in Barrie & Simcoe County | Brad's",
        'description': "Tree removal, dangerous trees, Merlo and crane work, pruning, stump grinding, 24/7 storm service and EAB ash removal across Barrie. Free estimates.",
        'kicker': 'Services', 'h1': 'Every tree job, start to clean-up.', 'lede': "ISA Certified Arborists, a Merlo, a full fleet and a family that answers the phone. Pick the job, or call and tell us what is going on.",
        'hero': 'img/crew-chipper-barrie-1600.webp', 'hero_alt': "Brad's crew feeding a chipper on a Barrie job"},
        '<h2 class="sr-only">Our services</h2><div class="ip-grid c4">' + ''.join(card(s, r) for s in svc) + '</div>', crumbs_name='Services')
    # areas hub
    towns = [s for s in TOWN_ORDER if s in pages]
    alltowns = '<div class="ip-towns"><h2>All of Simcoe County, urban lots and rural acreage.</h2><p>Our yard is on County Road 90 in Essa, just outside Barrie. We work across Barrie, Innisfil, Shanty Bay, Oro-Medonte, Gilford, Bradford, Thornton, Stroud, Essa, Utopia and Angus. Not listed? Call ' + PHONE + ' with your address and we will confirm.</p></div>'
    build_hub('service-areas', {'type': 'hub', 'title': "Tree Service Areas: Barrie & Simcoe County | Brad's",
        'description': "Brad's Tree Service works across Barrie, Innisfil, Bradford, Oro-Medonte, Essa and all of Simcoe County. Local tree rules by town. Free estimates.",
        'kicker': 'Service areas', 'h1': 'Barrie and all of Simcoe County.', 'lede': "Every town has its own tree rules. Pick yours to see what applies before a tree comes down.",
        'hero': 'img/bucket-truck-barrie-1600.webp', 'hero_alt': "Brad's bucket truck on a Barrie street"},
        '<h2 class="sr-only">Towns we serve</h2><div class="ip-grid s6">' + ''.join(card(s, r) for s in towns) + '</div>' + alltowns, crumbs_name='Service areas')
    # blog hub
    posts = [s for s in POST_ORDER if s in pages]
    if posts:
        build_hub('blog', {'type': 'hub', 'title': "Tree Care Advice for Barrie Homeowners | Brad's Blog",
            'description': "Straight answers from ISA Certified Arborists in Barrie: tree permits, storm damage, emerald ash borer, spongy moth and how to hire a tree service.",
            'kicker': 'Blog', 'h1': 'Straight answers before you hire.', 'lede': "Permits, storm damage, ash borer, insurance and what to ask any tree company, from the crew that does the work.",
            'hero': 'img/climber-sky-1600.webp', 'hero_alt': "A Brad's climbing arborist high in a tree against the sky"},
            '<h2 class="sr-only">Articles</h2><div class="ip-grid feat">' + card(posts[0], r, True) + ''.join(card(s, r) for s in posts[1:]) + '</div>', crumbs_name='Blog')
    print('built', len(built), 'detail pages + hubs')
    # sitemap + llms
    urls = [''] + ['services', 'service-areas', 'blog'] + built
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join('  <url><loc>{}{}</loc><lastmod>{}</lastmod></url>\n'.format(BASE, (u + '/') if u else '', date.today().isoformat()) for u in urls) + '</urlset>\n'
    open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8', newline='\n').write(sm)
    L = ["# Brad's Tree Service Ltd.", "",
         "> Family-run tree service based in Essa, just outside Barrie, Ontario, since 2017 (owners Brad and Eden). ISA Certified Arborists on every crew, $5 million liability insurance plus WSIB. Tree removal, dangerous tree removal, Merlo Roto grapple saw and crane removals, pruning and hedge trimming, stump grinding, 24/7 emergency storm work, emerald ash borer ash removal and seasoned firewood across Barrie and Simcoe County.",
         "", "## Key facts", "",
         "- Phone: (705) 607-2684 (call or text). Email: info@bradstreeservice.ca, estimates@bradstreeservice.ca",
         "- Yard: 5413 County Road 90, Essa, ON. Serves Barrie, Innisfil, Shanty Bay, Oro-Medonte, Gilford, Bradford, Thornton, Stroud, Essa, Utopia, Angus and all of Simcoe County.",
         "- Hours: office Monday to Friday 9:00 to 3:30; Saturday and Sunday by appointment; emergency calls 24 hours, 7 days.",
         "- Google rating 4.9 from 811 reviews.",
         "- ISA Certified Arborists on every crew; 30+ years combined experience; $5M liability + WSIB, certificates on request.",
         "- Awards: Three Best Rated Top 3 tree services in Barrie 2017 to 2024; Barrie Advance Readers' Choice 2019 and 2020.",
         "- Free on-site estimates with Brad; Brad's never quotes blind.",
         "- Roots of Kindness: one free tree job every month for a family in need within about an hour of Barrie.",
         "- Firewood: $10 big bag, $170 face cord, $450 bush cord (seasoned, from their own jobs).", "", "## Pages", ""]
    for s in ['services'] + svc + ['service-areas'] + towns + ['blog'] + posts + ['about', 'careers', 'roots-of-kindness']:
        if s in pages:
            L.append('- [{}]({}{}/): {}'.format(pages[s]['title'], BASE, s, pages[s]['description']))
        else:
            L.append('- [{}]({}{}/)'.format(s.replace('-', ' ').title(), BASE, s))
    open(os.path.join(ROOT, 'llms.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(L) + '\n')

if __name__ == '__main__':
    main()
