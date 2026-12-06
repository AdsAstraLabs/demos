"""Per-page CSS for the Ranger demo: keep only rules whose classes/ids exist in that page or in site.js.
Writes assets/p/<page>.css and points the page's <link rel=stylesheet> at it (site.css stays the editable source).
Re-run after any CSS/HTML change:  python purge.py"""
import re, os, glob, gzip, sys
root = os.path.expanduser('~/demos/ranger'); os.chdir(root)
CSS = open('assets/site.css', encoding='utf-8').read()
JS = open('assets/site.js', encoding='utf-8').read()
js_tokens = set(re.findall(r'[A-Za-z_][\w-]*', JS))
TAG = sys.argv[1] if len(sys.argv) > 1 else '1206w'

def strip_comments(s): return re.sub(r'/\*.*?\*/', '', s, flags=re.S)

def parse(s):
    """Return list of (prelude, body) at this level; body is a string (declarations) or nested list for @media/@supports."""
    out, i, n = [], 0, len(s)
    while i < n:
        j = s.find('{', i)
        if j < 0: break
        pre = s[i:j].strip()
        depth, k = 1, j + 1
        while k < n and depth:
            if s[k] == '{': depth += 1
            elif s[k] == '}': depth -= 1
            k += 1
        body = s[j + 1:k - 1]
        if pre.startswith(('@media', '@supports', '@container', '@layer')): out.append((pre, parse(body)))
        else: out.append((pre, body))
        i = k
    return out

def sel_ok(sel, tokens):
    core = re.sub(r'::?[\w-]+(\([^)]*\))?', '', sel)            # drop pseudos (incl. :is(...) args conservatively)
    core = re.sub(r'\[[^\]]*\]', '', core)
    for c in re.findall(r'\.([\w-]+)', core):
        if c not in tokens and not c.startswith('leaflet'): return False  # Leaflet adds its own classes at runtime
    for d in re.findall(r'#([\w-]+)', core):
        if d not in tokens: return False
    return True

def keep(pre, tokens):
    if pre.startswith(('@font-face', '@keyframes', '@-webkit-keyframes', '@property', '@import', '@charset', '@page', ':root', 'html', 'body', '*')):
        return True
    if ':is(' in pre or ':where(' in pre or ':has(' in pre or ':not(' in pre:
        # check the plain part plus each alternative inside
        parts = [p.strip() for p in pre.split(',')]
        return any(sel_ok(p, tokens) for p in parts)
    return any(sel_ok(p.strip(), tokens) for p in pre.split(','))

def emit(rules, tokens):
    o = []
    for pre, body in rules:
        if isinstance(body, list):
            inner = emit(body, tokens)
            if inner: o.append(pre + '{' + inner + '}')
        elif keep(pre, tokens):
            # also trim non-matching selectors from a kept selector list
            if not pre.startswith('@') and ',' in pre and ':is(' not in pre and ':where(' not in pre:
                sels = [p.strip() for p in pre.split(',') if sel_ok(p.strip(), tokens)]
                pre = ','.join(sels) or pre
            o.append(pre + '{' + body.strip() + '}')
    return ''.join(o)

def minify(s):
    s = re.sub(r'\s+', ' ', s); s = re.sub(r'\s*([{};,>])\s*', r'\1', s)
    return s.replace(';}', '}')

rules = parse(strip_comments(CSS))
os.makedirs('assets/p', exist_ok=True)
for f in sorted(glob.glob('**/index.html', recursive=True)):
    rel = f.replace(os.sep, '/'); up = '../' * rel.count('/')
    page = open(f, encoding='utf-8').read()
    tokens = set(js_tokens)
    for cls in re.findall(r'class="([^"]*)"', page): tokens.update(cls.split())
    tokens.update(re.findall(r'id="([^"]+)"', page))
    tokens.update(re.findall(r'[A-Za-z_][\w-]*', ' '.join(re.findall(r'<script(?![^>]*ld\+json)[^>]*>(.*?)</script>', page, re.S))))
    css = minify(emit(rules, tokens))
    css = css.replace('url(../', 'url(../../').replace("url('../", "url('../../").replace('url("../', 'url("../../')  # files live in assets/p/, one level deeper
    name = (rel.replace('index.html', '').strip('/').replace('/', '_') or 'home') + '.css'
    open('assets/p/' + name, 'w', encoding='utf-8', newline='\n').write(css)
    new_link = f'<link rel="stylesheet" href="{up}assets/p/{name}?v={TAG}">'
    page2 = re.sub(r'<link rel="stylesheet" href="(?:\.\./)*assets/(?:site|p/[\w-]+)\.css\?v=[\w]+">', new_link, page, count=1)
    if page2 != page: open(f, 'w', encoding='utf-8', newline='').write(page2)
    print(f'{name:45} {len(css)//1024:4} KB  gz {len(gzip.compress(css.encode()))//1024} KB')
