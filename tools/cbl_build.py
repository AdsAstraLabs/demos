import re, random, pathlib, html
ROOT = pathlib.Path(r'C:/Users/Luke Ahern/demos/cbl')
SP = pathlib.Path(__file__).parent
src = (SP / 'index.orig.html').read_text(encoding='utf8')

# ---------- canopy edge mask: overlapping crown puffs like the logo's tree ----------
random.seed(11)
W, H = 1200, 44
els=[f'<rect x="0" y="{H-8}" width="{W}" height="8"/>']
x=-10
while x < W+10:
    r=random.uniform(7,17); cy=H-6-random.uniform(0,r*1.1)
    els.append(f'<circle cx="{x:.1f}" cy="{cy:.1f}" r="{r:.1f}"/>')
    if random.random()<.55:
        r2=r*random.uniform(.45,.7); els.append(f'<circle cx="{x+random.uniform(-r*.6,r*.6):.1f}" cy="{cy-r*.75:.1f}" r="{r2:.1f}"/>')
    x+=r*random.uniform(1.0,1.5)
(ROOT / 'assets/canopy.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">'+''.join(els)+'</svg>')

# ---------- logo layers (traced) ----------
svg = (SP / 'trace/logo.svg').read_text()
paths = dict(re.findall(r'id="(\w)" fill="[^"]+" fill-rule="evenodd" d="([^"]+)"', svg))
SPRITE = ('<svg class="sdefs" width="0" height="0" aria-hidden="true" focusable="false"><defs>'
          f'<path id="lg-g" fill-rule="evenodd" d="{paths["g"]}"/>'
          f'<path id="lg-k" fill-rule="evenodd" d="{paths["k"]}"/>'
          f'<path id="lg-w" fill-rule="evenodd" d="{paths["w"]}"/>'
          '</defs></svg>')
TREE = '<svg viewBox="0 0 816 572" aria-hidden="true"><use href="#lg-g" fill="currentColor"/></svg>'

# ---------- shared bits ----------
STAR1 = '<svg viewBox="0 0 24 24" aria-hidden="true"><path class="sp" d="M12 2.5l2.9 6.2 6.8.8-5 4.6 1.4 6.7L12 17.4l-6 3.4 1.3-6.7-5-4.6 6.8-.8z"/><g clip-path="url(#cbl-sc)"><rect class="gl" x="-12" y="-2" width="10" height="28" transform="skewX(-22)"/></g></svg>'
STARS = f'<span class="stars" role="img" aria-label="5 out of 5 stars">{STAR1*5}</span>'
PH = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>'
ARR = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="square" d="M4 12h15m-6-6 6 6-6 6"/></svg>'
CHK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="3" d="m5 12.5 4.5 4.5L19 7.5"/></svg>'
G = '<img src="img/google-g.svg" width="22" height="22" alt="Google">'
TEL = 'tel:+17059312227'
NUM = '705-931-2227'
GMAPS = 'https://www.google.com/maps/place/CBL+Tree+Service/@44.2452249,-78.1461625,17z/data=!4m6!3m5!1s0x89d5f10e2e0bb371:0xc0d571aa9fef58d1!8m2!3d44.2452249!4d-78.1461625'
COUNT = 265

def call(cls='', label=NUM):
    return f'<a class="btn call {cls}" href="{TEL}">{PH}<span>{label}</span></a>'
def quote(cls='', label='Free on-site quote'):
    return f'<a class="btn quote {cls}" href="#contact"><span>{label}</span>{ARR}</a>'
def kick(t):
    return f'<p class="c-kick" data-rv>{TREE}{t}</p>'
def pic(base, sizes, w, h, alt, widths, pos=None, lazy=True, cls=''):
    st = f' style="object-position:{pos}"' if pos else ''
    ws = ', '.join(f'img/{base}-{x}.webp {x}w' for x in widths)
    js = ', '.join(f'img/{base}-{x}.jpg {x}w' for x in widths)
    ld = ' loading="lazy" decoding="async"' if lazy else ''
    return (f'<picture><source type="image/webp" srcset="{ws}" sizes="{sizes}">'
            f'<img{st} src="img/{base}-{widths[0]}.jpg" srcset="{js}" sizes="{sizes}" width="{w}" height="{h}" alt="{html.escape(alt)}"{ld}></picture>')

# ---------- header / hero: keep as is ----------
head_hero = src.split('</section><section class="intro')[0] + '</section>'
head_hero = head_hero.replace('<link rel="stylesheet" href="assets/cbl.css">', '<link rel="stylesheet" href="assets/cbl.css?v=1219">\n<link rel="stylesheet" href="assets/cbl2.css?v=1219">')
head_hero = head_hero.replace('data-count="261">261<', f'data-count="{COUNT}">{COUNT}<')
navs = '<a href="#reviews">Reviews</a><a href="#services">Services</a><a href="#work">Our work</a><a href="#process">How it works</a><a href="#about">About</a><a href="#areas">Areas</a>'
head_hero = re.sub(r'(<nav class="hd-nav" aria-label="Main">).*?(</nav>)', lambda m: m.group(1) + navs + m.group(2), head_hero)
head_hero = re.sub(r'(<nav aria-label="Mobile">).*?(</nav>)', lambda m: m.group(1) + navs + '<a href="#faq">FAQs</a><a href="#contact">Request a quote</a>' + m.group(2), head_hero)
head_hero = head_hero.replace('<a class="hero-cue" href="#about">', '<a class="hero-cue" href="#process">')
# add sprite after the existing defs svg
head_hero = head_hero.replace('</defs></svg><header', '</defs></svg>' + SPRITE + '<header', 1)

# ---------- reviews (verbatim Google, pulled 12-19) ----------
REV = [
 ("Laura E.", "a week ago", "Joe and his crew are very professional and a pleasure to deal with. Joe was out the same day I called, to assess the situation of our fallen tree. The crew was back the next morning to clear it and did a great job. This is the second time they have done work for us. Highly recommend."),
 ("Richard B.", "3 months ago", "CBL has taken a few trees down for us over the years. Their work is always top quality with accurate fall locations in tight situations. We highly recommend CBL."),
 ("Linda N.", "3 months ago", "In the dead of winter CBL came and cut down a leaning birch that would be too dangerous for us to do ourselves. Walked in thru 2ft+ snow and cut it to lengths. We just had to stack in the spring. My family was safer because of their tree cutting expertise."),
 ("Mark S.", "2 months ago", "Extremely Professional!! Came by walked around the yard and made suggestions, for trimming and removing trees to protect our property. Got an accurate quote the next day. They came today and completed the work and cleaned up. They were gone before 1pm. Highly recommend their services."),
 ("Donald G.", "3 months ago", "Owner and operator Joe Corkery walks our property, listens to our needs, advises, sees things we have missed, and formulates a mutually upon agreed upon plan complete with a competitive quote. He is approachable, and knowledgable. This is a well-run business by an experienced arborist who takes pride in his work. A gem."),
 ("Gregg P.", "3 months ago", "Joe and his team are excellent! We had substantial ice storm damage. Joe took down the damaged trees and did an excellent clean up job. Highly recommend their work."),
]
def rcol(n, a, t):
    return f'<article class="c-rcol"><div class="rt">{G}{STARS}</div><p>{html.escape(t)}</p><b>{n}</b><span>Google review · {a}</span></article>'
rcols = ''.join(rcol(*r) for r in REV[:3])
REVJS = str([[n, a, t] for n, a, t in REV]).replace("'", '"')

reviews = f'''<section class="c-sec c-dark c-rv" id="reviews" aria-labelledby="rv-h"><div class="c-ghost" style="top:30px;right:-120px">{TREE}</div><div class="c-wrap">
<div class="c-rv-top"><div>{kick('Google reviews')}
<h2 class="c-h2" id="rv-h" data-rv>{COUNT} reviews. <em>A perfect 5.0.</em></h2>
<blockquote class="c-feat" data-rv><p>He applied for a license and had my tree down and cleaned up by 2:30 Wednesday. His team was fantastic and extremely quick with the removal.</p><cite>{G}Hannah S. · Google review</cite></blockquote></div>
<aside class="c-rcard" data-rv aria-label="Google rating"><div class="gl1"><img src="img/google-g.svg" width="52" height="52" alt="Google"><b class="big cnt" data-count="5.0" data-dec="1">5.0</b></div>
{STARS}<span class="cnt-l"><b class="cnt" data-count="{COUNT}">{COUNT}</b> Google reviews, and counting</span>
{call('', 'Call ' + NUM)}<a class="btn ghost" href="{GMAPS}" target="_blank" rel="noopener"><span>Read them on Google</span>{ARR}</a>
<small>Family-owned in Keene since 2014</small></aside></div>
<div class="c-rcols-wrap" data-rv><div class="c-rcols" id="rcols">{rcols}</div>
<div class="c-rnav"><div class="c-acts">{quote()}</div><div class="ctl"><span id="rpos">1-3 of 6</span><button class="c-arw" id="rprev" type="button" aria-label="Previous reviews"><svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2.6"/></svg></button><button class="c-arw" id="rnext" type="button" aria-label="Next reviews"><svg viewBox="0 0 24 24"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2.6"/></svg></button></div></div></div>
</div></section>'''

# ---------- trust bar ----------
ICON_CLOCK = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" d="M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zm0 4v5l3.5 2"/></svg>'
ICON_SHIELD = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" d="M12 3 4 6v6c0 4.4 3.4 8.1 8 9 4.6-.9 8-4.6 8-9V6zm-3.5 9 2.5 2.5 4.5-5"/></svg>'
ICON_HOME = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" d="M4 11 12 4l8 7v9h-5v-6H9v6H4z"/></svg>'
trust = f'''<section class="c-trust" aria-label="Why CBL"><ul class="c-wrap">
<li><img class="gg" src="img/google-g.svg" width="24" height="24" alt=""><span><b>5.0</b> · {COUNT} Google reviews</span></li>
<li><img class="isa" src="img/isa-logo.png" width="63" height="106" alt=""><span>ISA Certified Arborist</span></li>
<li>{ICON_SHIELD}<span><b>$5M</b> liability + WSIB</span></li>
<li>{ICON_CLOCK}<span><b>24/7</b> emergency</span></li>
<li class="hide-md">{ICON_HOME}<span>Family-owned since <b>2014</b></span></li>
</ul></section>'''

# ---------- services ----------
SVC = [
 ('removal', 'Tree Removal', 'Trees of all sizes taken down safely, with minimal disruption to your property.', 'Felled trunk cut into sections on a lawn beside a house'),
 ('emergency', 'Emergency Tree Services', 'Fallen trees and hazardous limbs, 24/7. We work with insurance carriers on storm damage.', 'Large tree fallen onto a white house after a storm'),
 ('crane', 'Crane Assisted Removal', 'Large or hazardous trees lifted out of tight spots and away from structures.', 'Yellow crane lifting a tall tree section over the treeline'),
 ('lot', 'Lot Clearing', 'Land cleared of trees, shrubs and debris for building, landscaping or upkeep.', 'Cleared, graded lot with tall trees left standing at the edge'),
 ('stump', 'Stump Removal', 'Stumps ground out completely so you can reclaim the yard.', 'Stump grinder wheel chewing into a stump'),
 ('deadwood', 'Deadwood Removal', 'Dead or diseased branches removed before they fall or spread pests.', 'Tracked loader moving a pile of dead branches'),
 ('storm', 'Storm Cleanup', 'Fallen trees and debris cleared fast so your property is safe again.', 'Storm-snapped tree lying across a lawn'),
 ('pruning', 'Tree Pruning', 'Deadwood out, healthy growth in, trees shaped for safety and looks.', 'Climber in a hi-vis shirt roped into a tree canopy'),
 ('hedge', 'Hedge & Shrub Pruning', 'Hedges and shrubs shaped for healthy growth and a tidy yard.', 'Hedge trimmer squaring off a boxwood hedge'),
]
cards = ''
for i, (k, t, p, alt) in enumerate(SVC, 1):
    cards += (f'<article class="c-sc" data-rv><div class="c-ph c-inl">{pic("svc-"+k, "(max-width:760px) 90vw, (max-width:999px) 45vw, 380px", 540, 651, alt, [540], pos="50% 45%")}<span class="num">{i:02d}</span></div>'
              f'<div class="bd"><h3>{t}</h3><p>{p}</p><div class="mini"><a class="m1" href="{TEL}">{PH}Call</a><a class="m2" href="#contact">Quote{ARR}</a></div></div></article>')
WHO = ['Homeowners', 'Cottage owners', 'Property managers', 'Developers', 'Real estate investors']
services = f'''<section class="c-sec c-white" id="services" aria-labelledby="sv-h"><div class="c-wrap">
<div class="c-head"><div>{kick('Services')}<h2 class="c-h2" id="sv-h" data-rv>Tree work, <em>start to finish.</em></h2></div>
<p class="c-lede" data-rv>From permit to clean-up. Every job starts with a free, in-person quote from an ISA Certified Arborist.</p></div>
<div class="c-svc-grid">{cards}</div>
<div class="c-who" data-rv><p>Who we work for</p><ul>{''.join(f'<li>{CHK}{w}</li>' for w in WHO)}</ul><div class="c-acts">{call('sm')}</div></div>
</div></section>'''

# ---------- work gallery ----------
GAL = [
 ('g1', 'job-aerial', [800, 1600], 800, 450, 'Bucket truck and a red tracked lift working a roadside willow, seen from a drone', 'Bucket truck and tracked lift on a roadside willow', '50% 50%'),
 ('g2', 'crane-cut', [800, 1025], 800, 946, 'Yellow crane beside a tall tree it is taking down in sections', 'Crane removal, piece by piece', '50% 40%'),
 ('g3', 'climber-tree', [800, 1025], 800, 951, 'Climber in a yellow shirt and orange helmet roped high in a tree', 'Climbing in to rig the top', '50% 30%'),
 ('g4', 'log-cut', [800, 1025], 800, 950, 'Log section hanging from a rope over a cleared yard', 'Lowering a log on the rope', '50% 40%'),
 ('g5', 'job-fell', [800, 1536], 800, 562, 'CBL crew member in an orange helmet cutting the felling notch in a willow trunk', 'Cutting the felling notch', '40% 50%'),
 ('g6', 'hero-skidsteer', [800, 1600], 800, 399, 'Tracked skid steer with a grapple moving a big log', 'Skid steer and grapple on the log', '50% 50%'),
 ('g7', 'road-cut', [800, 1025], 800, 1047, 'Drone view of a crew cutting up a tree that fell across a road', 'Tree across the road, cleared', '50% 50%'),
 ('g8', 'job-haul', [800, 1536], 800, 562, 'Crew dragging willow branches to the chipper on a closed road', 'Dragging brush to the chipper', '50% 50%'),
]
gal = ''.join(f'<figure class="{c}" data-rv>{pic(b, "(max-width:760px) 90vw, 700px", w, h, alt, ws, pos=pos)}<figcaption>{cap}</figcaption></figure>' for c, b, ws, w, h, alt, cap, pos in GAL)
KIT = ['Crane', 'Bucket truck', 'Tracked lift', 'Skid steer + grapple', 'Stump grinder', 'Chipper', 'Rigging gear']
work = f'''<section class="c-sec c-green c-edge c-wk" id="work" aria-labelledby="wk-h"><div class="c-ghost">{TREE}</div><div class="c-wrap">
<div class="c-head"><div>{kick('On the job')}<h2 class="c-h2" id="wk-h" data-rv>Big trees. <em>Tight spots.</em></h2></div>
<p class="c-lede" data-rv>Over roofs, roads, fences and lakeshores. Modern equipment means it gets done safely and on schedule.</p></div>
<div class="c-gal">{gal}</div>
<div class="c-kit" data-rv><span class="lbl">The kit</span>{''.join(f'<span>{k}</span>' for k in KIT)}</div>
<div class="c-band" data-rv><p>Tricky tree? <em>Joe will tell you how he'd take it down.</em></p><div class="c-acts">{call()}{quote('', 'Request a quote')}</div></div>
</div></section>'''

# ---------- signature: how it works ----------
STEPS = [
 ('Call or send photos', 'Tell us what\u2019s going on.', f'Call <a href="{TEL}">{NUM}</a> any time, or send a few photos with the form. Storm damage and fallen trees get priority, day or night.', 'hero-crew', [800, 1440], 800, 539, 'Three CBL crew members in hi-vis beside the CBL bucket truck and chipper in the snow', '50% 45%'),
 ('Joe walks the property', 'A real quote, in person.', 'Owner and ISA Certified Arborist Joe Corkery visits every site himself, explains your options and gives you accurate pricing. Not a generic estimate.', 'worker-saw', [800, 956], 800, 872, 'CBL arborist in an orange helmet walking a stone path between trees', '50% 30%'),
 ('Permit and plan', 'We handle the paperwork.', 'Need a permit? In the City of Peterborough you do for trees 7.5 cm or wider, and we take care of it. Then we plan the safest way down, with rigging or a crane if it\u2019s tight.', 'crane-cut', [800, 1025], 800, 946, 'Yellow crane beside a tall tree it is taking down in sections', '50% 88%'),
 ('Cut, chip, clean up', 'Cleaner than we found00a0it.', 'The tree comes down exactly as planned. We chip and haul the brush, or leave the wood for your fire, and rake up before we go.', 'job-haul', [800, 1536], 800, 562, 'Crew dragging willow branches to the chipper on a closed road', '50% 50%'),
]
steps = ''
for i, (lbl, h, p, b, ws, w, hh, alt, pos) in enumerate(STEPS, 1):
    extra = f'<div class="c-acts">{call("sm")}{quote("sm", "Send photos")}</div>' if i == 1 else ''
    steps += f'<li class="c-step" data-i="{i-1}"><p class="n"><b>{i}</b>{lbl}</p><h3>{h}</h3><p>{p}</p>{extra}<div class="c-ph c-inl">{pic(b, "(max-width:999px) 90vw, 560px", w, hh, alt, ws, pos=pos)}</div></li>'
L = lambda i: f'<svg class="l{i}" viewBox="0 0 816 572" aria-hidden="true"><use href="#lg-{i}" fill="{ {"g":"#367d21","k":"#0b0d0a","w":"#fff"}[i] }"/></svg>'
process = f'''<section class="c-sec c-white c-pr" id="process" aria-labelledby="pr-h"><div class="c-wrap">
<div class="c-pr-head">{kick('How it works')}<h2 class="c-h2" id="pr-h" data-rv>Permit to clean-up. <em>We handle it all.</em></h2></div>
<div class="c-pr-in"><div class="c-stage" aria-hidden="true"><div class="c-build" id="build"><svg class="lb" viewBox="0 0 816 572" aria-hidden="true"><use href="#lg-g" fill="#e7ede3"/><use href="#lg-k" fill="#dbe2d6"/></svg>{L("g")}{L("k")}{L("w")}</div><div class="c-meter"><i></i><i></i><i></i><i></i></div><p class="c-stage-cap">Every job, the same four steps</p></div>
<ol class="c-steps" id="steps">{steps}</ol></div>
</div></section>'''

# ---------- about ----------
about = f'''<section class="c-sec c-dark c-edge c-ab" id="about" aria-labelledby="ab-h"><div class="c-ghost">{TREE}</div><div class="c-wrap">
<div class="c-ab-in"><figure class="c-ph c-joe c-inl" data-rv>{pic('joe', '(max-width:999px) 90vw, 560px', 800, 804, 'Joe Corkery, owner of CBL Tree Service, arms crossed in front of a CBL truck', [800, 1075], pos='58% 28%')}</figure>
<div>{kick('Family-owned since 2014')}<h2 class="c-h2" id="ab-h" data-rv>Every quote starts <em>with Joe.</em></h2>
<p class="tx" data-rv>CBL is built on word of mouth. Joe Corkery, owner and ISA Certified Arborist, brings over 12 years of tree work to every job. He walks your property, listens, sees what you missed, and charts the safest, most budget-friendly way to get it done.</p>
<dl class="c-facts" data-rv><div><dt>Owner</dt><dd>Joe Corkery</dd></div><div><dt>Certification</dt><dd>ISA Certified Arborist ON2077A</dd></div><div><dt>Insurance</dt><dd>$5 million liability + WSIB</dd></div><div><dt>Hours</dt><dd>24/7 for emergencies</dd></div></dl>
<div class="c-acts" data-rv>{call()}{quote('', 'Book Joe\u2019s visit')}</div></div></div>
<div class="c-crew"><figure data-rv><div class="c-ph c-inl">{pic('team', '(max-width:760px) 90vw, (max-width:999px) 45vw, 460px', 800, 940, 'Five CBL crew members in orange helmets standing on a lakeshore lawn', [800, 976], pos='50% 62%')}</div><figcaption>The CBL crew on a lakeshore job</figcaption></figure>
<figure data-rv><div class="c-ph c-inl">{pic('hero-crew', '(max-width:760px) 90vw, (max-width:999px) 45vw, 380px', 800, 539, 'Three CBL crew members in hi-vis beside the CBL bucket truck and chipper in the snow', [800, 1440], pos='45% 50%')}</div><figcaption>Winter work, same crew</figcaption></figure>
<div class="c-prom" data-rv><div><b>A personal quote</b><span>Joe visits each site and gives accurate pricing.</span></div><div><b>Quick, clear answers</b><span>Easy to reach, quick to respond. No chasing.</span></div><div><b>Safety first</b><span>Modern equipment and ongoing training on every job.</span></div></div></div>
</div></section>'''

# ---------- FAQ ----------
FAQ = [
 ('Is your team insured?', 'Yes. We carry $5 million in liability insurance and are registered with WSIB. Safety is our top priority.'),
 ('How do I get a quote?', 'Call <a href="tel:+17059312227">705-931-2227</a> or fill out <a href="#contact">the form</a>. Owner and ISA Certified Arborist Joe Corkery assesses your trees in person. Quotes are free and there\u2019s no obligation.'),
 ('How much does tree removal cost?', 'It depends on the tree\u2019s size, location and condition. That\u2019s why Joe quotes in person, so the price you get is accurate.'),
 ('Do I need a permit to remove my tree?', 'In the City of Peterborough, yes, for trees 7.5 cm or wider in diameter. We handle the whole permit process.'),
 ('Can you remove trees near buildings or fences?', 'Yes. Tight removals are our speciality. We use rigging or a crane to keep everything around the tree safe.'),
 ('What happens to the wood and branches?', 'We chip and haul away all debris, unless you\u2019d like to keep the wood for firewood or mulch.'),
 ('How fast can you come for a fallen tree?', 'Emergency calls come first, and we\u2019re available 24/7. Call and we\u2019ll tell you how soon we can be there.'),
 ('Can my tree be saved?', 'Often, yes. Pruning or deadwood removal may be enough. If a tree is too damaged or unsafe, Joe will tell you straight.'),
]
faqs = ''.join(f'<details class="c-q" data-rv><summary><span>{q}</span><i aria-hidden="true"></i></summary><p>{a}</p></details>' for q, a in FAQ)
faq = f'''<section class="c-sec c-mist" id="faq" aria-labelledby="fq-h"><div class="c-wrap c-faq-in">
<div class="c-faq-hd">{kick('FAQs')}<h2 class="c-h2" id="fq-h" data-rv>Got questions? <em>Ask Joe.</em></h2><p class="c-lede" data-rv>Don\u2019t see yours? Call and ask. You\u2019ll get a straight answer.</p><div class="c-acts" data-rv>{call()}</div></div>
<div class="c-qlist">{faqs}</div></div></section>'''

# ---------- quote ----------
TILES = ['Tree removal', 'Emergency', 'Crane removal', 'Lot clearing', 'Stump removal', 'Pruning', 'Storm cleanup', 'Deadwood', 'Hedges']
tiles = ''.join(f'<label><input type="checkbox" name="svc" value="{t}"><span>{t}</span></label>' for t in TILES)
CAM = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" d="M4 8h3l2-3h6l2 3h3v11H4zM12 17a4 4 0 1 0 0-8 4 4 0 0 0 0 8z"/></svg>'
contact = f'''<section class="c-sec c-dark c-edge c-qt" id="contact" aria-labelledby="qt-h"><div class="c-ghost">{TREE}</div><div class="c-wrap c-qt-in">
<div>{kick('Free quote')}<h2 class="c-h2" id="qt-h" data-rv>Tell us about <em>your trees.</em></h2>
<ol class="c-qsteps" data-rv><li><b>1</b><span><strong>Fill this in.</strong> It takes a minute. Photos help.</span></li><li><b>2</b><span><strong>Joe gets back to you</strong> and books a time to walk the property.</span></li><li><b>3</b><span><strong>You get a clear quote,</strong> in person, with no obligation.</span></li></ol>
<div class="c-callcard" data-rv>{PH}<div><p class="t">Emergency? Call 24/7</p><a href="{TEL}">{NUM}</a></div></div></div>
<form class="c-form qf" id="qf" novalidate data-rv><h3>Request a quote</h3><p class="sub">Or email <a href="mailto:joe@cbltreeservice.ca">joe@cbltreeservice.ca</a></p>
<fieldset><legend>What do you need?</legend><div class="c-tiles">{tiles}</div></fieldset>
<div class="c-row"><label class="c-fl"><span>First name *</span><input name="first" autocomplete="given-name" required></label><label class="c-fl"><span>Last name</span><input name="last" autocomplete="family-name"></label></div>
<div class="c-row"><label class="c-fl"><span>Phone *</span><input name="phone" type="tel" autocomplete="tel" required></label><label class="c-fl"><span>Email</span><input name="email" type="email" autocomplete="email"></label></div>
<div class="c-row"><label class="c-fl"><span>Town or road</span><input name="where" autocomplete="address-level2"></label><label class="c-fl"><span>How soon?</span><select name="priority"><option>Emergency</option><option>Within a week</option><option selected>Within a month</option><option>Just planning</option></select></label></div>
<label class="c-fl"><span>Tell us about the job</span><textarea name="msg" rows="4" maxlength="600"></textarea></label>
<label class="c-file">{CAM}<span>Add photos (optional, up to 5)</span><input name="photos" type="file" accept="image/*" multiple></label>
<button class="btn call lg" type="submit"><span>Send request</span>{ARR}</button>
<p class="gnote">{G.replace('22','18')}{STARS}<span>5.0 from {COUNT} Google reviews</span></p>
<p class="c-ok qf-ok" tabindex="-1" hidden><b>Demo form: nothing was sent.</b> This preview isn\u2019t connected yet. To book now, call <a href="{TEL}">{NUM}</a>.</p></form>
</div></section>'''

# ---------- areas ----------
REG = [('Peterborough County', 'Home base in Keene'), ('Kawartha Lakes', 'Cottage and lakeshore lots'), ('Northumberland County', 'Homes, farms and rural lots')]
regs = ''.join(f'<div class="c-reg">{TREE}<div><b>{a}</b><span>{b}</span></div></div>' for a, b in REG)
areas = f'''<section class="c-sec c-green c-edge c-ar" id="areas" aria-labelledby="ar-h"><div class="c-wrap c-ar-in">
<div class="c-ar-tx">{kick('Where we work')}<h2 class="c-h2" id="ar-h" data-rv>Close <em>to home.</em></h2>
<p class="c-lede" data-rv>We focus on a 40-minute drive from our base in Keene, so we can respond fast and stay dependable.</p>
<div class="c-regs" data-rv>{regs}</div>
<p class="c-proof" data-rv>Further out? Call anyway. <b>Bigger and specialty jobs are looked at case by case.</b></p>
<div class="c-acts" data-rv>{call('', 'Check your area')}</div></div>
<div class="c-mapw" data-rv><div id="map" role="img" aria-label="Map of the CBL Tree Service area around Keene, Ontario"></div><p class="map-at">Map © OpenStreetMap contributors</p></div>
</div></section>'''

# ---------- closing band + footer ----------
IG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" d="M7 3h10a4 4 0 0 1 4 4v10a4 4 0 0 1-4 4H7a4 4 0 0 1-4-4V7a4 4 0 0 1 4-4zm5 5a4 4 0 1 0 0 8 4 4 0 0 0 0-8zm5.5-1.5v.01"/></svg>'
FB = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M14 8V6.3c0-.8.2-1.3 1.4-1.3H17V2h-2.6C11.5 2 10.5 3.6 10.5 6v2H8v3h2.5v11H14V11h2.6l.4-3z"/></svg>'
YT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M22 8.2c-.2-1.6-1-2.6-2.6-2.8C17 5 12 5 12 5s-5 0-7.4.4C3 5.6 2.2 6.6 2 8.2 1.8 9.7 1.8 12 1.8 12s0 2.3.2 3.8c.2 1.6 1 2.6 2.6 2.8C7 19 12 19 12 19s5 0 7.4-.4c1.6-.2 2.4-1.2 2.6-2.8.2-1.5.2-3.8.2-3.8s0-2.3-.2-3.8zM10 15V9l5.2 3z"/></svg>'
footer = f'''<section class="c-cta" aria-label="Get a quote"><div class="c-ghost">{TREE}</div><div class="c-wrap c-cta-in">
<h2 data-rv>Tree on your mind? <em>Joe will come take a look.</em></h2><div class="c-acts" data-rv>{call('lg')}{quote('lg')}</div></div></section>
</main><footer class="c-ft"><div class="c-wrap"><div class="c-ft-top">
<div><a class="c-ft-logo" href="#top" aria-label="CBL Tree Service, back to top"><img src="img/cbl-logo-halo.png" width="844" height="600" alt="CBL Tree Service" loading="lazy"></a>
<p>Certified and insured tree care in Peterborough and the Kawarthas since 2014.</p>
<a class="c-gchip" href="{GMAPS}" target="_blank" rel="noopener"><img src="img/google-g.svg" width="22" height="22" alt="">{STARS}<span>5.0 · {COUNT} reviews</span></a></div>
<div><p class="fh">Services</p><ul>{''.join(f'<li><a href="#services">{s[1]}</a></li>' for s in SVC[:7])}</ul></div>
<div><p class="fh">Company</p><ul><li><a href="#reviews">Reviews</a></li><li><a href="#work">Our work</a></li><li><a href="#process">How it works</a></li><li><a href="#about">About Joe</a></li><li><a href="#faq">FAQs</a></li><li><a href="#areas">Areas we serve</a></li><li><a href="#contact">Request a quote</a></li></ul></div>
<div><p class="fh">Contact</p><ul class="nb"><li><a class="ph" href="{TEL}">{NUM}</a></li><li>24/7 for emergencies</li><li><a href="mailto:joe@cbltreeservice.ca">joe@cbltreeservice.ca</a></li><li>Keene, Ontario</li></ul>
<div class="c-soc"><a href="https://www.instagram.com/cbltree/" target="_blank" rel="noopener" aria-label="Instagram">{IG}</a><a href="https://www.facebook.com/people/CBL-Tree-Service/61584951410641/" target="_blank" rel="noopener" aria-label="Facebook">{FB}</a><a href="https://www.youtube.com/@cbltreeservice631" target="_blank" rel="noopener" aria-label="YouTube">{YT}</a></div></div>
</div><div class="c-ft-bot"><span>© 2026 CBL Tree Service</span><span>ISA Certified Arborist ON2077A · WSIB registered</span></div></div></footer>'''

# ---------- scripts ----------
JS = '''<script>
(()=>{const rm=matchMedia('(prefers-reduced-motion: reduce)').matches,v=document.querySelector('.hv');if(v)v.play().catch(()=>{});
const b=document.querySelector('.hd-menu'),d=document.getElementById('drawer');
b.addEventListener('click',()=>{const o=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',!o);d.hidden=o;document.body.classList.toggle('dr-open',!o)});
d.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{b.setAttribute('aria-expanded','false');d.hidden=true;document.body.classList.remove('dr-open')}));
const h=document.querySelector('.hd');const f=()=>h.classList.toggle('stuck',scrollY>40);addEventListener('scroll',f,{passive:true});f();
const IO=window.IntersectionObserver;
/* reveals */
if(IO&&!rm){const rv=[...document.querySelectorAll('[data-rv]')];rv.forEach(e=>{const sib=[...e.parentNode.children].filter(c=>c.hasAttribute('data-rv'));e.style.setProperty('--d',Math.min(sib.indexOf(e),5)*70+'ms')});
const io=new IO(es=>es.forEach(en=>{if(!en.isIntersecting)return;const e=en.target;io.unobserve(e);e.classList.add('in');setTimeout(()=>{e.removeAttribute('data-rv');e.classList.remove('in')},1500)}),{threshold:.08,rootMargin:'0px 0px -6% 0px'});rv.forEach(e=>io.observe(e));setTimeout(()=>rv.forEach(e=>{if(e.getBoundingClientRect().top<innerHeight)e.classList.add('in')}),60)}
else document.querySelectorAll('[data-rv]').forEach(e=>e.removeAttribute('data-rv'));
/* count-up */
if(IO&&!rm){const c2=new IO(es=>es.forEach(en=>{if(!en.isIntersecting)return;c2.unobserve(en.target);const el=en.target,to=+el.dataset.count,dec=+(el.dataset.dec||0),t0=performance.now();const tk=t=>{const k=Math.min(1,(t-t0)/1200);el.textContent=(to*(1-Math.pow(1-k,3))).toFixed(dec);if(k<1)requestAnimationFrame(tk)};requestAnimationFrame(tk)}),{threshold:.6});document.querySelectorAll('[data-count]').forEach(e=>c2.observe(e))}
/* reviews: cycle sets of three */
const R=__REV__,box=document.getElementById('rcols'),pos=document.getElementById('rpos');let ri=0;
const esc=s=>s.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));const st=document.querySelector('.c-rcol .stars').outerHTML,gi=document.querySelector('.c-rcol .rt img').outerHTML;
const show=n=>{ri=(n+R.length)%R.length;box.classList.add('swap');setTimeout(()=>{box.innerHTML=[0,1,2].map(k=>{const r=R[(ri+k)%R.length];return `<article class="c-rcol"><div class="rt">${gi}${st}</div><p>${esc(r[2])}</p><b>${r[0]}</b><span>Google review · ${r[1]}</span></article>`}).join('');pos.textContent=`${ri+1}-${ri+3} of ${R.length}`;requestAnimationFrame(()=>box.classList.remove('swap'))},rm?0:300)};
document.getElementById('rnext').onclick=()=>show(ri+3);document.getElementById('rprev').onclick=()=>show(ri-3);
if(innerWidth<=999){box.innerHTML=R.map(r=>`<article class="c-rcol"><div class="rt">${gi}${st}</div><p>${esc(r[2])}</p><b>${r[0]}</b><span>Google review · ${r[1]}</span></article>`).join('');box.style.gridTemplateColumns=`repeat(${R.length},minmax(${innerWidth<=760?'82vw':'280px'},1fr))`}
/* signature: the logo assembles as the four steps scroll past */
const bd=document.getElementById('build'),sl=document.getElementById('steps'),ss=[...sl.children],ms=[...document.querySelectorAll('.c-meter i')];
const cl=x=>Math.max(0,Math.min(1,x));
const upd=()=>{if(rm){bd.style.cssText='--pg:1;--pk:1;--pw:1';ss.forEach(s=>s.classList.add('on'));ms.forEach(m=>m.style.setProperty('--f',1));return}
const vh=innerHeight,ph=innerWidth<=999,anchor=ph?vh*.62:vh*.55;let p=0;
ss.forEach((s,i)=>{const r=s.getBoundingClientRect(),k=cl((anchor-r.top)/Math.max(1,r.height));ms[i].style.setProperty('--f',k.toFixed(3));p+=k;s.classList.toggle('on',r.top<anchor&&r.bottom>anchor*.5||(i==ss.length-1&&r.top<anchor))});
p/=ss.length;bd.style.setProperty('--pg',cl(p/.42).toFixed(3));bd.style.setProperty('--pk',cl((p-.42)/.26).toFixed(3));bd.style.setProperty('--pw',cl((p-.68)/.27).toFixed(3))};
let raf=0;addEventListener('scroll',()=>{if(!raf)raf=requestAnimationFrame(()=>{raf=0;upd()})},{passive:true});addEventListener('resize',upd);upd();
/* demo-safe form */
document.querySelectorAll('form.qf').forEach(fm=>fm.addEventListener('submit',e=>{e.preventDefault();const ok=fm.querySelector('.qf-ok');ok.hidden=false;ok.focus()}));
document.querySelectorAll('.c-file input').forEach(i=>i.addEventListener('change',()=>{i.previousElementSibling.textContent=i.files.length?i.files.length+' photo'+(i.files.length>1?'s':'')+' added':'Add photos (optional, up to 5)'}));
/* map */
(()=>{const el=document.getElementById('map');if(!el)return;let done=0;const go=()=>{if(done)return;done=1;const c=document.createElement('link');c.rel='stylesheet';c.href='assets/leaflet/leaflet.css';document.head.appendChild(c);const s=document.createElement('script');s.src='assets/leaflet/leaflet.js';s.onload=()=>{
const m=L.map(el,{zoomSnap:.25,scrollWheelZoom:false,dragging:!L.Browser.mobile,tap:false,doubleClickZoom:false,touchZoom:false,zoomControl:false,keyboard:false,boxZoom:false,attributionControl:false});
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png').addTo(m);
const A=__AREA__,ns='http://www.w3.org/2000/svg';m.setView([44.5,-78.3],8);
const fP=L.polygon(A,{stroke:false,fillColor:'#367d21',fillOpacity:.16,interactive:false}).addTo(m);
const wP=L.polygon(A,{color:'#ffffff',opacity:1,weight:10,fill:false,lineJoin:'round',interactive:false}).addTo(m);
const gP=L.polygon(A,{color:'#0b0d0a',opacity:1,weight:6,fill:false,lineJoin:'round',interactive:false}).addTo(m);
const sv=fP._path.ownerSVGElement,df=document.createElementNS(ns,'defs');df.innerHTML='<clipPath id=cbl-in><path/></clipPath><clipPath id=cbl-out><path clip-rule=evenodd /></clipPath>';sv.insertBefore(df,sv.firstChild);
const ci=df.querySelector('#cbl-in path'),co=df.querySelector('#cbl-out path');gP._path.setAttribute('clip-path','url(#cbl-in)');wP._path.setAttribute('clip-path','url(#cbl-out)');
const sync=()=>{const d=fP._path.getAttribute('d')||'';ci.setAttribute('d',d);co.setAttribute('d','M-99999 -99999H99999V99999H-99999Z'+d)};new MutationObserver(sync).observe(fP._path,{attributes:true,attributeFilter:['d']});sync();
const lz=innerWidth<=760?[96,68]:[124,88];L.marker([44.2452249,-78.1461625],{icon:L.icon({iconUrl:'img/cbl-logo-halo.png',iconSize:lz,iconAnchor:[lz[0]/2,lz[1]/2],className:'clogo'}),keyboard:false,title:'CBL Tree Service, Keene',alt:'CBL Tree Service, Keene'}).addTo(m);
const B=fP.getBounds();const fit=()=>{m.invalidateSize();if(el.clientWidth>40&&el.clientHeight>40)m.fitBounds(B,{padding:innerWidth<=760?[40,40]:[56,56],animate:false})};let ft;const fitL=()=>{clearTimeout(ft);ft=setTimeout(fit,120)};fit();setTimeout(fit,250);new ResizeObserver(fitL).observe(el);addEventListener('resize',fitL)};document.body.appendChild(s)};
new IO((es,o)=>{if(es[0].isIntersecting){o.disconnect();go()}},{rootMargin:'600px'}).observe(el);addEventListener('load',()=>setTimeout(go,2500))})();
})();
</script>'''
area = re.search(r'const A=(\[\[.*?\]\]),ns=', src).group(1)
JS = JS.replace('__REV__', REVJS).replace('__AREA__', area)

page = head_hero + trust + reviews + services + work + process + about + faq + contact + areas + footer + JS + '</body></html>'
page = page.replace('<main><section class="hero"', '<main><section class="hero"')
(ROOT / 'index.html').write_text(page, encoding='utf8')
print('bytes', len(page))
