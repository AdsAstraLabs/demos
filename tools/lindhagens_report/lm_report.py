import json, os, html
ROOT = os.path.expanduser('~/demos/lindhagens')
grid = json.load(open(os.path.expanduser('~/Downloads/lindhagens-media/grid-målare.json'), encoding='utf8'))
pts = [{'lat': p['lat'], 'lng': p['lng'], 'r': p.get('rank')} for p in grid['points']]

SEARCH_CORE = [('målare örebro', 390), ('målerifirma örebro', 30), ('måleriföretag örebro', 20), ('fasadmålning örebro', 20),
               ('tapetsering örebro', 10), ('takmålning örebro', 10), ('måla köksluckor örebro', 10), ('sprutmålning örebro', 10)]
SEARCH_BUY = [('målare', 40), ('måleri', 30), ('målerifirma', 10), ('målare offert', 10), ('billig målare', 10), ('målare pris per kvm', 10),
              ('fasadmålning pris', 10), ('takmålning pris', 10), ('tapetsera pris', 10), ('måla om hus pris', 10),
              ('måla om lägenhet pris', 10), ('måla plåttak pris', 10), ('måla fönster pris', 10)]
TOWNS = [('målare karlskoga', 50), ('målare kumla', 30), ('målare nora', 20), ('målare lindesberg', 20), ('målare hallsberg', 10), ('målare askersund', 10), ('målare degerfors', 10)]
CORE = sum(v for _, v in SEARCH_CORE); BUY = sum(v for _, v in SEARCH_BUY); TOWN = sum(v for _, v in TOWNS); BASE = CORE + BUY
lo = BASE * 0.11 * 0.22 * 0.40; hi = BASE * 0.18 * 0.22 * 0.40
JOB = 15000
MON = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'monthly.json'), encoding='utf8'))
MO = [sum(v[i] for v in MON['orebro'].values()) for i in range(12)]
MT = [sum(v[i] for v in MON['towns'].values()) for i in range(12)]
MALL = [a + b for a, b in zip(MO, MT)]
COMP = [('Krafft Måleri AB', '4,4', 67, True), ('Örebro Måleri', '4,9', 7, True), ('EBL Måleri AB', '5,0', 21, True), ('TH:s Måleri AB', '4,5', 15, True),
        ('Hedström Måleri AB', '5,0', 3, True), ('MG Måleri i Örebro', '5,0', 7, True), ('Kaefer måleri', '5,0', 9, True), ('Björks Måleritjänst', '5,0', 1, False),
        ('Forsberg Måleri AB', '3,9', 7, True), ('Sandå Örebro AB', '4,0', 16, True)]
ORGANIC = [('orebromaleri.se', 1), ('krafft-maleri.se', 2), ('sanda.se', 3), ('thsmaleri.se', 4), ('zebra-maleri.se', 5), ('hitta.se', 7), ('maleriorebro.se', 8)]

def kr(n):
    return f"{int(round(n, -3)):,}".replace(',', ' ')

T = {
 'sv': dict(
  lang='sv', path='seo-rapport', other='../seo-report/', otherlbl='English version',
  title='SEO-rapport | Lindhagens Måleri', kicker='SEO-rapport · 17 december 2026', h1='Så syns Lindhagens Måleri på Google idag',
  lede='Vi har gått igenom Google-kartan, sökresultaten, din Google-profil och vad folk i Örebro faktiskt söker efter. Här är läget, vad det kostar dig och vad vi gör åt det.',
  forwho='Gjord för Rasmus',
  stats=[('5,0', 'Betyg från 25 recensioner. Näst flest av alla målare i Örebro.', 'up'),
         ('#17', 'Din plats på Google-kartan för ”målare örebro”', 'down'),
         ('0 av 49', 'Punkter i Örebro där du syns bland de 3 första på kartan', 'down'),
         (f'{BASE}', 'Köpsökningar i månaden där du inte syns idag', 'down')],
  steps=['Läget idag', 'Kartan', 'Vad folk söker', 'Vad det kostar dig', 'Det som håller dig tillbaka', 'Det här gör vi åt dig'],
  s1h='Kunderna älskar dig. Google visar dig inte.', s1p='Du har 25 recensioner med 5,0 i snitt. Bara Krafft har fler. Ändå hamnar du på plats 17 när någon söker ”målare örebro” på kartan, bakom firmor med 1 till 21 recensioner. Det är inte kvaliteten det hänger på. Det är signalerna Google läser.',
  tcols=['Plats', 'Företag', 'Betyg', 'Recensioner', 'Webbplats'], yes='Ja', no='Nej', you='Lindhagens Måleri AB (du)',
  s1note='Sökt på Google Maps från Örebro centrum, 17 december 2026.',
  s2h='Du syns i ett smalt band. Resten av stan ser dig inte.', s2p=f'Vi sökte ”målare” från 49 punkter jämnt fördelade över Örebro, precis som en kund som sitter hemma i sitt kök. Du kom bland de 3 första på 0 av 49 punkter. På 34 punkter syns du inte ens bland de 20 första.',
  leg=['Topp 3', 'Plats 4 till 10', 'Plats 11 till 20', 'Inte bland 20 första'], s2note='Google Maps via DataForSEO, svenska resultat, rutnät 7 × 7 med 1,4 km mellan punkterna.',
  gstat=[('0 av 49', 'punkter där du är bland de 3 första', 'down'), ('34 av 49', 'punkter där du inte syns alls', 'down'), ('9,5', 'din snittplats där du syns', 'down')],
  s3h='Folk letar efter dig varje dag.', s3p=f'Siffrorna kommer från Googles sökordsplanerare för Örebro län. Det här är sökningar från folk som vill anlita en målare, inte gör det själv-frågor.',
  g1='Sökningar med Örebro i', g2='Pris- och offertsökningar i länet', g3='Grannorterna (om du tar jobb där)', permonth='i månaden', total='Totalt, Örebro',
  s3note='Googles sökordsplanerare, Örebro län, snitt per månad. Små sökord avrundas till 10. ”Tapetserare örebro” (70 i månaden) räknas inte in, eftersom det oftast gäller möbeltapetsering.',
  mh='Månad för månad', mp='Alla köpsökningar ihop, Örebro och grannorterna, de senaste 12 månaderna. Håll muspekaren eller fingret över en stapel för att se fördelningen.', mnames=['dec','jan','feb','mar','apr','maj','jun','jul','aug','sep','okt','nov'], mo='Örebro', mt='Grannorter', mtot='Totalt', mpeak='Toppmånad', mlow='Lägst', mavg='Snitt per månad', mnote='Googles sökordsplanerare, Örebro län, december 2025 till november 2026. Hösten 2026 sökte fler än någonsin efter målare i Örebro.',
  s4h='Det här går du miste om varje månad.', s4p='Vi räknar försiktigt, med samma modell som vi använder för alla våra kunder. Andelarna kommer från riktiga förfrågningar och jobb hos våra kunder.',
  calc=[(f'{BASE}', 'köpsökningar i månaden i Örebro'), ('11–18 %', 'väljer någon av de 3 första på kartan'), ('22 %', 'av dem hör av sig'), ('40 %', 'av förfrågningarna blir jobb')],
  result=f'{lo:.0f}–{hi:.0f}', resultlbl='extra jobb i månaden', money=f'{kr(lo*JOB)}–{kr(hi*JOB)} kr', moneylbl='i månaden', year=f'{lo*JOB*12/1e6:.1f}–{hi*JOB*12/1e6:.1f} miljoner kr'.replace('.',','), yearlbl='om året',
  s4note=f'Räknat på {kr(JOB)} kr per jobb i snitt. Säg till om ditt snitt är ett annat, så räknar vi om. Grannorterna ({TOWN} sökningar i månaden till) ingår inte.',
  s5h='Det som håller dig tillbaka', s5p='Störst problem först. Allt nedan är sådant vi kan jobba med.',
  probs=[
   ('Ingen webbplats kopplad till din Google-profil', 'Din profil visar ”Lägg till webbplats”. 10 av de 11 målare som syns först på kartan har en webbplats. Google litar mer på en profil som har en riktig sida bakom sig. Din domän lindhagensmaleriab.se finns och mejlen fungerar, men ingen sida ligger där. Utan webbplats finns heller ingen Search Console-data, så ingen kan se vad folk söker innan de hittar dig.', 'Kritiskt'),
   ('Du syns inte på kartan där kunderna söker', 'Plats 17 för ”målare örebro” från centrum, och aldrig bland de 3 första på någon av 49 punkter. Norr och söder om centrum syns du inte alls. De 3 första platserna får nästan alla samtal.', 'Kritiskt'),
   ('Inte med i de vanliga sökresultaten', 'På sida 1 för ”målare örebro” ligger Örebro Måleri, Krafft, Sandå, TH:s, Zebra, Hitta och MG Måleri. Lindhagens finns inte bland de 100 första träffarna, eftersom det inte finns någon sida att visa.', 'Högt'),
   ('Olika uppgifter i katalogerna', 'Eniro visar två olika adresser för företaget, och du saknas på flera kataloger som rankar högt i Örebro (Hitta ligger på sida 1). Spretiga uppgifter gör att Google litar mindre på profilen.', 'Medel'),
   ('Profilen säger för lite', 'Ingen företagsbeskrivning syns, och dina bästa jobb (verandan, köksluckorna, väggmålningen, taket) finns inte på profilen. Google och kunderna ser bara en bråkdel av vad du gör.', 'Medel'),
  ],
  prob_tag_cls={'Kritiskt': 'c', 'Högt': 'h', 'Medel': 'm'},
  doneh='Redan klart: din nya webbplats', donep='Vi har redan byggt sidan. Den är snabbare än de två som ligger överst på Google idag, och har allt Google och kunderna letar efter.',
  speed=[('94', 'Lindhagens (ny)', 'up'), ('82', 'Örebro Måleri, #1 på Google', 'n'), ('67', 'Krafft Måleri, #2 på Google', 'n')], speedlbl='Hastighet i mobilen, Google PageSpeed (0 till 100)',
  donelist=['Alla 8 tjänster, med dina egna bilder och filmer', 'Före och efter, med riktiga jobb', 'Dina 25 Google-recensioner, ordagrant', 'Offertformulär, samtalsknappar och din e-post', 'Strukturerad data som berättar för Google vad du gör och var', 'Vanliga frågor, bland annat om ROT-avdrag'],
  doneCTA='Se webbplatsen',
  s6h='Det här gör vi åt dig', s6p='Du fortsätter måla. Vi sköter resten. Det enda vi behöver från dig är tillgång till domänen och din Google-profil.',
  plan=[('Lanserar webbplatsen på lindhagensmaleriab.se', 'Vi flyttar in sidan på din egen domän. Mejlen påverkas inte.'),
        ('Kopplar ihop allt med Google', 'Webbplatsen läggs in på Google-profilen, och vi kopplar Search Console och statistik från dag ett.'),
        ('Bygger ut Google-profilen', 'Beskrivning, alla tjänster, dina bästa bilder och filmer, och nya inlägg varje vecka.'),
        ('Egna sidor för det folk söker på', 'Fasadmålning, takmålning, tapetsering, köksluckor och mer, skrivna för sökningarna i Örebro.'),
        ('Samma uppgifter överallt', 'Vi rättar och skapar dina profiler i Hitta, Eniro, Reco och andra kataloger, med exakt samma namn, telefon och område.'),
        ('Fler recensioner, hela tiden', 'En enkel recensionslänk efter varje jobb, så att försprånget växer.'),
        ('Rapport varje månad', 'Du ser kartan, sökningarna, samtalen och förfrågningarna, så att du vet vad som händer.')],
  need='Det vi behöver från dig', needlist=['Inloggning till domänen (eller att William lämnar över den till dig)', 'Att du lägger till oss som ansvarig på din Google-profil'],
  honest='Ingen kan lova en viss plats på Google. Det vi lovar är jobbet: varje vecka, och med rapport varje månad.',
  ctah='Ska vi sätta igång?', ctap='Svara bara i WhatsApp, så tar vi det därifrån.', cta1='Se din nya webbplats',
  sources='Källor: Google Maps (sökt 17 dec 2026), DataForSEO (Google Maps-rutnät och sökresultat, svenska, Örebro), Googles sökordsplanerare (Örebro län), Google PageSpeed Insights (mobil), din Google-profil.',
 ),
 'en': dict(
  lang='en', path='seo-report', other='../seo-rapport/', otherlbl='Svensk version',
  title='SEO report | Lindhagens Måleri', kicker='SEO report · 17 December 2026', h1='How Lindhagens Måleri shows up on Google today',
  lede='We went through the Google map, the search results, your Google profile and what people in Örebro actually search for. Here is where you stand, what it costs you and what we do about it.',
  forwho='Made for Rasmus',
  stats=[('5.0', 'Rating from 25 reviews. Second most of any painter in Örebro.', 'up'),
         ('#17', 'Your spot on the Google map for “målare örebro”', 'down'),
         ('0 of 49', 'Points in Örebro where you are in the map’s top 3', 'down'),
         (f'{BASE}', 'Buyer searches a month where you do not show today', 'down')],
  steps=['Where you stand', 'The map', 'What people search', 'What it costs you', 'What holds you back', 'What we do for you'],
  s1h='Customers love you. Google does not show you.', s1p='You have 25 reviews averaging 5.0. Only Krafft has more. Yet you land at #17 when someone searches “målare örebro” on the map, behind firms with 1 to 21 reviews. It is not about the quality of your work. It is the signals Google reads.',
  tcols=['Spot', 'Company', 'Rating', 'Reviews', 'Website'], yes='Yes', no='No', you='Lindhagens Måleri AB (you)',
  s1note='Searched on Google Maps from central Örebro, 17 December 2026.',
  s2h='You show in a narrow band. The rest of town never sees you.', s2p='We searched “målare” (painter) from 49 points spread evenly across Örebro, just like a customer at home in their kitchen. You were in the top 3 at 0 of 49 points. At 34 points you are not even in the top 20.',
  leg=['Top 3', 'Spot 4 to 10', 'Spot 11 to 20', 'Not in top 20'], s2note='Google Maps via DataForSEO, Swedish results, 7 × 7 grid, 1.4 km between points.',
  gstat=[('0 of 49', 'points where you are in the top 3', 'down'), ('34 of 49', 'points where you do not show at all', 'down'), ('9.5', 'your average spot where you show', 'down')],
  s3h='People look for you every day.', s3p='These numbers come from Google’s Keyword Planner for Örebro County. These are searches from people looking to hire a painter, not do-it-yourself questions.',
  g1='Searches that name Örebro', g2='Price and quote searches in the county', g3='Nearby towns (if you take jobs there)', permonth='a month', total='Total, Örebro',
  s3note='Google Keyword Planner, Örebro County, monthly average. Small terms are rounded to 10. “Tapetserare örebro” (70 a month) is left out, since it mostly means furniture upholstery.',
  mh='Month by month', mp='All buyer searches combined, Örebro and the nearby towns, over the last 12 months. Hover or tap a bar to see the split.', mnames=['Dec','Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov'], mo='Örebro', mt='Nearby towns', mtot='Total', mpeak='Peak month', mlow='Lowest', mavg='Average a month', mnote='Google Keyword Planner, Örebro County, December 2025 to November 2026. Autumn 2026 saw more people than ever searching for a painter in Örebro.',
  s4h='This is what you miss every month.', s4p='We count conservatively, with the same model we use for all our clients. The shares come from real enquiries and jobs at our clients.',
  calc=[(f'{BASE}', 'buyer searches a month in Örebro'), ('11–18%', 'pick one of the map’s top 3'), ('22%', 'of them get in touch'), ('40%', 'of enquiries become jobs')],
  result=f'{lo:.0f}–{hi:.0f}', resultlbl='extra jobs a month', money=f'{kr(lo*JOB)}–{kr(hi*JOB)} SEK', moneylbl='a month', year=f'{lo*JOB*12/1e6:.1f}–{hi*JOB*12/1e6:.1f} million SEK', yearlbl='a year',
  s4note=f'Based on an average job of {kr(JOB)} SEK. Tell us your real average and we will recalculate. Nearby towns ({TOWN} more searches a month) are not included.',
  s5h='What holds you back', s5p='Biggest problem first. Everything below is something we can work on.',
  probs=[
   ('No website linked to your Google profile', 'Your profile shows “Add website”. 10 of the 11 painters shown first on the map have a website. Google trusts a profile more when there is a real site behind it. Your domain lindhagensmaleriab.se exists and email works, but no site lives there. Without a website there is also no Search Console data, so nobody can see what people search before they find you.', 'Critical'),
   ('You do not show on the map where customers search', '#17 for “målare örebro” from the city centre, and never in the top 3 at any of 49 points. North and south of the centre you do not show at all. The top 3 spots get almost all the calls.', 'Critical'),
   ('Not in the regular search results', 'Page 1 for “målare örebro” holds Örebro Måleri, Krafft, Sandå, TH:s, Zebra, Hitta and MG Måleri. Lindhagens is not in the first 100 results, because there is no page to show.', 'High'),
   ('Different details in the directories', 'Eniro shows two different addresses for the company, and you are missing from several directories that rank well in Örebro (Hitta is on page 1). Mixed details make Google trust the profile less.', 'Medium'),
   ('The profile says too little', 'No business description shows, and your best jobs (the veranda, kitchen units, the mural, the roof) are not on the profile. Google and customers only see a fraction of what you do.', 'Medium'),
  ],
  prob_tag_cls={'Critical': 'c', 'High': 'h', 'Medium': 'm'},
  doneh='Already done: your new website', donep='We have already built the site. It is faster than the two sites at the top of Google today, and it has everything Google and customers look for.',
  speed=[('94', 'Lindhagens (new)', 'up'), ('82', 'Örebro Måleri, #1 on Google', 'n'), ('67', 'Krafft Måleri, #2 on Google', 'n')], speedlbl='Mobile speed, Google PageSpeed (0 to 100)',
  donelist=['All 8 services, with your own photos and videos', 'Before and after, with real jobs', 'Your 25 Google reviews, word for word', 'Quote form, call buttons and your email', 'Structured data that tells Google what you do and where', 'FAQ, including the ROT tax deduction'],
  doneCTA='See the website',
  s6h='What we do for you', s6p='You keep painting. We handle the rest. All we need from you is access to the domain and your Google profile.',
  plan=[('Launch the website on lindhagensmaleriab.se', 'We move the site onto your own domain. Email is not affected.'),
        ('Connect everything to Google', 'The website goes on your Google profile, and we connect Search Console and analytics from day one.'),
        ('Build out the Google profile', 'Description, every service, your best photos and videos, and new posts every week.'),
        ('Pages for what people search', 'Facade painting, roof painting, wallpapering, kitchen units and more, written for the searches in Örebro.'),
        ('The same details everywhere', 'We fix and create your listings on Hitta, Eniro, Reco and other directories, with the exact same name, phone and area.'),
        ('More reviews, all the time', 'A simple review link after every job, so your lead keeps growing.'),
        ('A report every month', 'You see the map, the searches, the calls and the enquiries, so you know what is happening.')],
  need='What we need from you', needlist=['Login to the domain (or William handing it over to you)', 'Adding us as a manager on your Google profile'],
  honest='Nobody can promise a set spot on Google. What we promise is the work: every week, with a report every month.',
  ctah='Shall we get started?', ctap='Just reply on WhatsApp and we will take it from there.', cta1='See your new website',
  sources='Sources: Google Maps (searched 17 Dec 2026), DataForSEO (Google Maps grid and search results, Swedish, Örebro), Google Keyword Planner (Örebro County), Google PageSpeed Insights (mobile), your Google profile.',
 )}

CSS = open(os.path.join(os.path.dirname(__file__), 'lm_report.css'), encoding='utf8').read()
LOGO = open(os.path.join(ROOT, 'favicon.svg'), encoding='utf8').read()

def chart(t):
    W, H, PL, PR, PT, PB = 760, 300, 46, 10, 26, 34
    mx = max(MALL); top = 2500 if mx <= 2500 else ((mx // 500) + 1) * 500
    cw = (W - PL - PR) / 12; bw = cw * 0.56
    y = lambda v: PT + (H - PT - PB) * (1 - v / top)
    g = ''
    for tv in range(0, top + 1, 500):
        g += f'<line x1="{PL}" x2="{W-PR}" y1="{y(tv):.1f}" y2="{y(tv):.1f}" class="gl"/><text x="{PL-8}" y="{y(tv)+4:.1f}" class="ax" text-anchor="end">{tv:,}</text>'.replace(',', '\u00a0')
    bars = ''
    ip = MALL.index(max(MALL)); il = MALL.index(min(MALL))
    for i, v in enumerate(MALL):
        x = PL + i * cw + (cw - bw) / 2; yy = y(v); h = (H - PB) - yy
        r = min(4, h / 2)
        path = f'M{x:.1f},{H-PB} V{yy+r:.1f} Q{x:.1f},{yy:.1f} {x+r:.1f},{yy:.1f} H{x+bw-r:.1f} Q{x+bw:.1f},{yy:.1f} {x+bw:.1f},{yy+r:.1f} V{H-PB} Z'
        cls = 'b pk' if i == ip else 'b'
        bars += f'<g class="bg" data-m="{t["mnames"][i]}" data-o="{MO[i]}" data-t="{MT[i]}" data-a="{v}"><rect x="{PL+i*cw:.1f}" y="{PT}" width="{cw:.1f}" height="{H-PT-PB}" class="hit"/><path d="{path}" class="{cls}"/></g>'
        bars += f'<text x="{PL+i*cw+cw/2:.1f}" y="{H-PB+20}" class="ax" text-anchor="middle">{t["mnames"][i]}</text>'
        if i in (ip, il):
            bars += f'<text x="{PL+i*cw+cw/2:.1f}" y="{yy-8:.1f}" class="vl" text-anchor="middle">{v:,}</text>'.replace(',', '\u00a0')
    avg = round(sum(MALL) / 12)
    tiles = f'<div class="mt"><div><b>{MALL[ip]:,}</b><span>{t["mpeak"]} ({t["mnames"][ip]})</span></div><div><b>{avg:,}</b><span>{t["mavg"]}</span></div><div><b>{MALL[il]:,}</b><span>{t["mlow"]} ({t["mnames"][il]})</span></div></div>'.replace(',', '\u00a0')
    return f'<div class="mon"><h3>{t["mh"]}</h3><p>{t["mp"]}</p>{tiles}<div class="chart" data-lo="{t["mo"]}" data-lt="{t["mt"]}" data-ltot="{t["mtot"]}"><svg viewBox="0 0 {W} {H}" role="img" aria-label="{t["mh"]}">{g}{bars}</svg><div class="tip" hidden></div></div><details class="tv"><summary>{"Visa som tabell" if t["lang"]=="sv" else "Show as table"}</summary><table><thead><tr><th></th><th>{t["mo"]}</th><th>{t["mt"]}</th><th>{t["mtot"]}</th></tr></thead><tbody>' + ''.join(f'<tr><td>{t["mnames"][i]}</td><td>{MO[i]}</td><td>{MT[i]}</td><td><b>{MALL[i]}</b></td></tr>' for i in range(12)) + f'</tbody></table></details><p class="note">{t["mnote"]}</p></div>'

def page(t):
    e = html.escape
    stats = ''.join(f'<div class="st {c}"><b>{e(v)}</b><span>{e(l)}</span></div>' for v, l, c in t['stats'])
    steps = ''.join(f'<a href="#s{i+1}"><i>{i+1}</i>{e(s)}</a>' for i, s in enumerate(t['steps']))
    rows = ''
    for i, (n, r, c, w) in enumerate(COMP):
        rr = r if t['lang'] == 'sv' else r.replace(',', '.')
        rows += f'<tr><td>{i+1}</td><td>{e(n)}</td><td>★ {rr}</td><td>{c}</td><td class="{"ok" if w else "bad"}">{t["yes"] if w else t["no"]}</td></tr>'
    rows += f'<tr class="gap"><td colspan="5">…</td></tr><tr class="you"><td>17</td><td>{e(t["you"])}</td><td>★ {"5,0" if t["lang"]=="sv" else "5.0"}</td><td>25</td><td class="bad">{t["no"]}</td></tr>'
    gstat = ''.join(f'<div class="st {c}"><b>{e(v)}</b><span>{e(l)}</span></div>' for v, l, c in t['gstat'])
    mx = max(v for _, v in SEARCH_CORE + SEARCH_BUY + TOWNS)
    def bars(lst):
        return ''.join(f'<div class="bar"><span class="k">{e(k)}</span><span class="t"><i style="width:{max(3, v / mx * 100):.1f}%"></i></span><span class="v">{v}</span></div>' for k, v in lst)
    calc = ''.join(f'<div class="cs"><b>{e(v)}</b><span>{e(l)}</span></div>' + ('<em>→</em>' if i < 3 else '') for i, (v, l) in enumerate(t['calc']))
    probs = ''.join(f'<article class="pb"><span class="tag {t["prob_tag_cls"][s]}">{e(s)}</span><h3><i>{i+1}</i>{e(h)}</h3><p>{e(p)}</p></article>' for i, (h, p, s) in enumerate(t['probs']))
    speed = ''.join(f'<div class="sp {c}"><b>{v}</b><span class="t"><i style="width:{v}%"></i></span><span>{e(l)}</span></div>' for v, l, c in t['speed'])
    donelist = ''.join(f'<li>{e(x)}</li>' for x in t['donelist'])
    plan = ''.join(f'<li><i>{i+1}</i><div><b>{e(h)}</b><span>{e(p)}</span></div></li>' for i, (h, p) in enumerate(t['plan']))
    need = ''.join(f'<li>{e(x)}</li>' for x in t['needlist'])
    leg = ''.join(f'<span><i class="l{i}"></i>{e(x)}</span>' for i, x in enumerate(t['leg']))
    org = ''.join(f'<li><b>{p}</b>{e(d)}</li>' for d, p in ORGANIC)
    return f'''<!doctype html><html lang="{t['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t['title'])}</title><meta name="robots" content="noindex,nofollow"><link rel="icon" href="../favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,500..900&family=Manrope:wght@400..800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"><style>{CSS}</style></head><body>
<header class="top"><div class="wrap"><a class="brand" href="../"><span class="em">{LOGO}</span><span>LINDHAGENS <b>MÅLERI</b></span></a><a class="lng" href="{t['other']}">{e(t['otherlbl'])}</a></div></header>
<section class="hero"><div class="wrap"><span class="chip">{e(t['forwho'])}</span><p class="kick">{e(t['kicker'])}</p><h1>{e(t['h1'])}</h1><p class="lede">{e(t['lede'])}</p>
<div class="stats">{stats}</div><nav class="steps">{steps}</nav></div></section>
<section id="s1" class="sec"><div class="wrap"><p class="num">1 · {e(t['steps'][0])}</p><h2>{e(t['s1h'])}</h2><p class="lede d">{e(t['s1p'])}</p>
<div class="tbl"><table><thead><tr>{''.join(f'<th>{e(c)}</th>' for c in t['tcols'])}</tr></thead><tbody>{rows}</tbody></table></div><p class="note">{e(t['s1note'])}</p></div></section>
<section id="s2" class="sec dark"><div class="wrap"><p class="num">2 · {e(t['steps'][1])}</p><h2>{e(t['s2h'])}</h2><p class="lede">{e(t['s2p'])}</p>
<div class="mapwrap"><div id="map"></div><div class="legend">{leg}</div></div><div class="stats three">{gstat}</div><p class="note">{e(t['s2note'])}</p></div></section>
<section id="s3" class="sec"><div class="wrap"><p class="num">3 · {e(t['steps'][2])}</p><h2>{e(t['s3h'])}</h2><p class="lede d">{e(t['s3p'])}</p>
<div class="demand"><div class="big"><b>{BASE}</b><span>{e(t['total'])} · {e(t['permonth'])}</span></div>
<div class="grp"><h4>{e(t['g1'])} <em>{CORE}</em></h4>{bars(SEARCH_CORE)}</div>
<div class="grp"><h4>{e(t['g2'])} <em>{BUY}</em></h4>{bars(SEARCH_BUY)}</div>
<div class="grp soft"><h4>{e(t['g3'])} <em>+{TOWN}</em></h4>{bars(TOWNS)}</div></div><p class="note">{e(t['s3note'])}</p>{chart(t)}</div></section>
<section id="s4" class="sec dark"><div class="wrap"><p class="num">4 · {e(t['steps'][3])}</p><h2>{e(t['s4h'])}</h2><p class="lede">{e(t['s4p'])}</p>
<div class="calc">{calc}</div><div class="res"><div><b>{e(t['result'])}</b><span>{e(t['resultlbl'])}</span></div><div><b>{e(t['money'])}</b><span>{e(t['moneylbl'])}</span></div><div><b>{e(t['year'])}</b><span>{e(t['yearlbl'])}</span></div></div><p class="note">{e(t['s4note'])}</p></div></section>
<section id="s5" class="sec"><div class="wrap"><p class="num">5 · {e(t['steps'][4])}</p><h2>{e(t['s5h'])}</h2><p class="lede d">{e(t['s5p'])}</p><div class="probs">{probs}</div>
<div class="serp"><h4>{'Sida 1 för ”målare örebro” idag' if t['lang']=='sv' else 'Page 1 for “målare örebro” today'}</h4><ol>{org}</ol><p class="miss">{'Lindhagens Måleri: inte bland de 100 första' if t['lang']=='sv' else 'Lindhagens Måleri: not in the first 100'}</p></div></div></section>
<section class="sec done"><div class="wrap two"><div><p class="num">✓</p><h2>{e(t['doneh'])}</h2><p class="lede d">{e(t['donep'])}</p><ul class="ticks">{donelist}</ul><a class="btn" href="../">{e(t['doneCTA'])} →</a></div>
<div class="speed"><h4>{e(t['speedlbl'])}</h4>{speed}<a class="shot" href="../"><img src="../img/og-lindhagens-maleri-orebro.jpg" alt="Lindhagens Måleri webbplats" loading="lazy"></a></div></div></section>
<section id="s6" class="sec dark"><div class="wrap"><p class="num">6 · {e(t['steps'][5])}</p><h2>{e(t['s6h'])}</h2><p class="lede">{e(t['s6p'])}</p><ol class="plan">{plan}</ol>
<div class="need"><h4>{e(t['need'])}</h4><ul>{need}</ul></div><p class="honest">{e(t['honest'])}</p></div></section>
<section class="cta"><div class="wrap"><span class="em big">{LOGO}</span><h2>{e(t['ctah'])}</h2><p>{e(t['ctap'])}</p><a class="btn" href="../">{e(t['cta1'])} →</a></div></section>
<footer class="ft"><div class="wrap"><p>{e(t['sources'])}</p><p>Ads Astra Labs · {'för' if t['lang']=='sv' else 'for'} Lindhagens Måleri AB</p></div></footer>
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script><script>
document.querySelectorAll('.chart').forEach(function(c){{var tip=c.querySelector('.tip');c.querySelectorAll('.bg').forEach(function(g){{function show(){{var r=g.getBoundingClientRect(),cr=c.getBoundingClientRect();tip.innerHTML='<b>'+g.dataset.m+'</b><span>'+c.dataset.lo+': '+g.dataset.o+'</span><span>'+c.dataset.lt+': '+g.dataset.t+'</span><span class="tt">'+c.dataset.ltot+': '+g.dataset.a+'</span>';tip.hidden=false;var x=r.left-cr.left+r.width/2;tip.style.left=Math.min(Math.max(x,70),cr.width-70)+'px';c.querySelectorAll('.bg').forEach(function(o){{o.classList.toggle('dim',o!==g)}})}}function hide(){{tip.hidden=true;c.querySelectorAll('.bg').forEach(function(o){{o.classList.remove('dim')}})}}g.addEventListener('mouseenter',show);g.addEventListener('mouseleave',hide);g.addEventListener('click',show)}})}});
var P={json.dumps(pts)};var m=L.map('map',{{scrollWheelZoom:false}}).setView([59.2741,15.2066],12);
L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png',{{maxZoom:18,attribution:'&copy; OpenStreetMap'}}).addTo(m);
var b=[];P.forEach(function(p){{var r=p.r,c=r==null?'#6b6460':r<=3?'#2fae5a':r<=10?'#e8a23a':'#d9482b';var t=r==null?'20+':String(r);
L.marker([p.lat,p.lng],{{icon:L.divIcon({{className:'pin',html:'<span style="background:'+c+'">'+t+'</span>',iconSize:[30,30],iconAnchor:[15,15]}})}}).addTo(m);b.push([p.lat,p.lng]);}});
setTimeout(function(){{m.invalidateSize();m.fitBounds(b,{{padding:[24,24]}})}},250);m.fitBounds(b,{{padding:[24,24]}});
</script></body></html>'''

for k, t in T.items():
    d = os.path.join(ROOT, t['path']); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf8').write(page(t))
print('built', BASE, CORE, BUY, TOWN, round(lo, 1), round(hi, 1))
