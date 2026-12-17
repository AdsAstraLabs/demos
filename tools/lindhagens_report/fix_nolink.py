import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
p = 'build_report.py'; s = open(p, encoding='utf8').read()
def R(a, b):
    global s
    assert s.count(a) == 1, ('MISS', s.count(a), a[:70]); s = s.replace(a, b)
# switch
R("IG = 'https://www.instagram.com/lindhagensmaleri/'", "IG = 'https://www.instagram.com/lindhagensmaleri/'\nSITE_LINK = False  # Luke 12-17: hide website links until he says; set True to restore")
# header brand: link or plain
R('<a class="brand" href="../"><span class="em">{LOGO}</span><span>LINDHAGENS <b>MÅLERI</b></span></a>',
  '{(\'<a class="brand" href="../">\' if SITE_LINK else \'<span class="brand">\')}<span class="em">{LOGO}</span><span>LINDHAGENS <b>MÅLERI</b></span>{(\'</a>\' if SITE_LINK else \'</span>\')}')
# see-site button in strengths
R("<ul class=\"ticks\">{done}</ul><a class=\"btn\" href=\"../\">{e(t['seesite'])} →</a>", "<ul class=\"ticks\">{done}</ul>{(f'<a class=\"btn\" href=\"../\">{e(t[\"seesite\"])} →</a>' if SITE_LINK else '')}")
# final CTA button -> WhatsApp-style reply line when hidden
R("<p>{e(t['finalp'])}</p><a class=\"btn\" href=\"../\">{e(t['finalbtn'])} →</a>", "<p>{e(t['finalp'])}</p>{(f'<a class=\"btn\" href=\"../\">{e(t[\"finalbtn\"])} →</a>' if SITE_LINK else '')}")
open(p, 'w', encoding='utf8').write(s); print('ok')
