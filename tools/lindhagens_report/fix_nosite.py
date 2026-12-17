import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
p = 'build_report.py'; s = open(p, encoding='utf8').read()
def R(a, b, n=1):
    global s
    assert s.count(a) == n, ('MISS', s.count(a), a[:70]); s = s.replace(a, b)
# hide the "website already built" card unless SITE_LINK
a = s.index('<div class="card"><span class="bigv">94</span>'); b = s.index('<div class="card wide">')
card = s[a:b]
s = s[:a] + "{(f'''" + card.replace("{(f'<a class=\"btn\" href=\"../\">{e(t[\"seesite\"])} →</a>' if SITE_LINK else '')}", "<a class=\"btn\" href=\"../\">{e(t['seesite'])} →</a>") + "''' if SITE_LINK else '')}" + s[b:]
R('<div class="card wide">', '<div class="card{(" wide" if SITE_LINK else "")}">')
# gap 1 fix text: future tense, no "new website already built"
R("'Vi lanserar den nya webbplatsen på din domän och kopplar den till profilen och Search Console dag ett.'", "'Vi bygger en webbplats på din domän och kopplar den till profilen och Search Console från dag ett.'")
R("'We launch the new website on your domain and connect it to the profile and Search Console on day one.'", "'We build a website on your domain and connect it to the profile and Search Console from day one.'")
R("'Vecka 1–2', 'Lansering', ['Webbplatsen på lindhagensmaleriab.se (mejlen påverkas inte)', 'Webbplatsen in på Google-profilen',", "'Vecka 1–2', 'Lansering', ['En webbplats på lindhagensmaleriab.se (mejlen påverkas inte)', 'Webbplatsen in på Google-profilen',")
R("'Weeks 1–2', 'Launch', ['The website on lindhagensmaleriab.se (email is not affected)',", "'Weeks 1–2', 'Launch', ['A website on lindhagensmaleriab.se (email is not affected)',")
open(p, 'w', encoding='utf8').write(s); print('ok')
