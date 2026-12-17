# Lindhagens Maleri SEO report v2 (sv + en), full client-report structure.
import json, os, glob, html, collections
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.expanduser('~/demos/lindhagens')
e = html.escape
J = lambda f: json.load(open(os.path.join(HERE, f), encoding='utf8'))

# ---------- data ----------
GRIDS = {}
for f in glob.glob(os.path.join(HERE, 'grid-*.json')):
    d = json.load(open(f, encoding='utf8')); GRIDS[d['summary']['kw']] = d
KWS = ['målare', 'målerifirma', 'fasadmålning', 'tapetsering', 'takmålning']
TOT = sum(len(GRIDS[k]['points']) for k in KWS)
TOP3 = sum(1 for k in KWS for p in GRIDS[k]['points'] if p.get('rank') and p['rank'] <= 3)
FOUND = sum(1 for k in KWS for p in GRIDS[k]['points'] if p.get('rank'))
share = collections.Counter(); meta = {}
for k in KWS:
    for p in GRIDS[k]['points']:
        for x in p.get('top', []): share[x['t']] += 1; meta[x['t']] = (x.get('r'), x.get('n'))
RIVALS = [(n, c, meta[n]) for n, c in share.most_common(8)]
CENTRE = {k: [p for p in GRIDS[k]['points'] if p['r'] == 3 and p['c'] == 3][0].get('rank') for k in KWS}
GPTS = [{'lat': p['lat'], 'lng': p['lng'], 'r': p.get('rank')} for p in GRIDS['målare']['points']]
MON = J('monthly.json')
MO = [sum(v[i] for v in MON['orebro'].values()) for i in range(12)]
MT = [sum(v[i] for v in MON['towns'].values()) for i in range(12)]
MALL = [a + b for a, b in zip(MO, MT)]
AIM = J('ai_matrix.json')
ENGINES = ['ChatGPT', 'Gemini', 'Perplexity', 'Google AI Mode', 'Google AI Overview']
def cell(c):
    if c.get('err'): return ('err', '–')
    a = c.get('a') or {}; b = c.get('b')
    if a.get('none'): return ('none', None)
    n = (1 if a.get('L') else 0) + (1 if b and b.get('L') else 0); of = 2 if b is not None else 1
    return ('yes' if n == of else 'part' if n else 'no', f'{n}/{of}')
AI_ROWS = [(r['query'], [cell(next(c for c in r['cells'] if c['engine'] == en)) for en in ENGINES]) for r in AIM['rows']]
AI_ASKS = sum(int(v[1].split('/')[1]) for _, cs in AI_ROWS for v in cs if v[1] and '/' in v[1])
AI_YES = sum(int(v[1].split('/')[0]) for _, cs in AI_ROWS for v in cs if v[1] and '/' in v[1])
AI_RIVAL = collections.Counter()
for r in AIM['rows']:
    for c in r['cells']:
        for side in ('a', 'b'):
            x = c.get(side)
            if isinstance(x, dict): AI_RIVAL.update(x.get('named', []))

DEMAND = [('målare örebro', 390, 17, 'Chrome'), ('målerifirma örebro', 30, CENTRE['målerifirma'], None), ('fasadmålning örebro', 20, CENTRE['fasadmålning'], None),
          ('måleriföretag örebro', 20, None, None), ('tapetsering örebro', 10, CENTRE['tapetsering'], None), ('takmålning örebro', 10, CENTRE['takmålning'], None),
          ('måla köksluckor örebro', 10, None, None), ('sprutmålning örebro', 10, None, None), ('målare karlskoga', 50, None, None), ('målare kumla', 30, None, None)]
BASE = 680; TOWN = 150
lo = BASE * 0.11 * 0.22 * 0.40; hi = BASE * 0.18 * 0.22 * 0.40; JOB = 8000  # Rasmus 12-17: small jobs 2-3k kr, full summer exterior 10-20k kr; ~4 in 10 jobs exteriors -> ~8k avg
REV = [('Krafft Måleri AB', 67), ('EBL Måleri AB', 21), ('Sandå Örebro AB', 16), ('TH:s Måleri AB', 15), ('Kaefer måleri', 9), ('Örebro Måleri', 7), ('MG Måleri i Örebro', 7)]
ORGANIC = [('orebromaleri.se', 1), ('krafft-maleri.se', 2), ('sanda.se', 3), ('thsmaleri.se', 4), ('zebra-maleri.se', 5), ('hitta.se', 7), ('maleriorebro.se', 8)]
IG = 'https://www.instagram.com/lindhagensmaleri/'
SITE_LINK = False  # Luke 12-17: hide website links until he says; set True to restore
def nb(n): return f'{int(n):,}'.replace(',', ' ')

# ---------- copy ----------
L = {}
L['sv'] = dict(
 lang='sv', path='seo-rapport', other='../seo-report/', otherlbl='English version', dec=',',
 title='SEO-rapport | Lindhagens Måleri', months=['dec', 'jan', 'feb', 'mar', 'apr', 'maj', 'jun', 'jul', 'aug', 'sep', 'okt', 'nov'],
 eyebrow='Google-scorecard · Lindhagens Måleri, Örebro', h1a='Bäst betyg i stan.', h1b='Osynlig på kartan.',
 sub=f'Du har 25 femstjärniga recensioner, näst flest av alla målare i Örebro. Ändå är du bland de 3 första på Google-kartan i bara <b>{TOP3} av {TOT}</b> sökningar, och ingen webbplats syns när folk söker.',
 lede='Rasmus, vi körde samma kontroller som vi gör för alla våra kunder: 5 målarsökningar från 49 punkter i Örebro, webbresultaten, din Google-profil, vad folk söker varje månad och vad AI-assistenterna svarar. Här är allt, med källor.',
 when='Kontrollerat 17 december 2026 · gjord för Rasmus Lindhagen',
 steps=['Scorecard', 'Sökningarna', 'Kartan', 'AI', 'Dina styrkor', 'Dina luckor', 'Vad det kostar', 'Resultat', 'Planen'],
 scoreh='Din Google-scorecard', scorep='När någon söker efter en målare visar Google en karta med 3 företag överst. Vilka 3 beror på var telefonen är. Därför sökte vi 5 målarsökningar från 49 punkter och räknade hur ofta du hamnar bland de 3 första.',
 meters=[(TOP3, TOT, 'sökningar där du är bland de 3 första på kartan', f'{round(TOP3/TOT*100)} %. Du syns inte alls i {TOT-FOUND} av {TOT}.'),
         (0, BASE, 'köpsökningar i månaden där din webbplats syns', 'Ingen webbplats ligger på din domän än.'),
         (AI_YES, AI_ASKS, 'AI-svar som nämner dig', 'ChatGPT, Gemini, Perplexity och Googles AI.'),
         (None, None, 'samtal från Google-profilen i månaden', 'Syns bara för ägaren eller en ansvarig på profilen.')],
 verdict='Kvaliteten finns redan, det visar recensionerna. Det som saknas är signalerna Google och AI läser: en webbplats, sidor för varje tjänst, samma uppgifter överallt och en profil som visar vad du gör.',
 dh='Var <em>sökningarna</em> finns', dp='Varje rad är en sökning folk i Örebro län gör på Google. Siffran är sökningar i månaden enligt Googles sökordsplanerare. Kartan visar din plats från Örebro centrum, webben din plats i webbresultaten.',
 dcols=['Sökning', 'I månaden', 'Kartan', 'Webben'], notfound='Inte topp 20', noweb='Ingen sida',
 dtot=f'Totalt {BASE} köpsökningar i månaden med Örebro- och prissökningar, plus {TOT and TOWN} i grannorterna.',
 mh='Månad för månad', mp='Alla köpsökningar ihop, Örebro och grannorterna, de senaste 12 månaderna. Håll muspekaren eller fingret över en stapel för att se fördelningen.',
 mo='Örebro', mt='Grannorter', mtot='Totalt', mpeak='Toppmånad', mlow='Lägst', mavg='Snitt per månad', mtable='Visa som tabell',
 mnote='Googles sökordsplanerare, Örebro län, december 2025 till november 2026. Hösten 2026 sökte fler än någonsin efter målare i Örebro.',
 maph='Vem som <em>vinner</em> kartan', mapp=f'Kartan nedan är sökningen ”målare” från 49 punkter, 1,4 km isär. Du syns i ett smalt band genom centrum och aldrig bland de 3 första. För målerifirma, fasadmålning och takmålning syns du inte på någon av punkterna.',
 leg=['Topp 3', 'Plats 4 till 10', 'Plats 11 till 20', 'Inte bland 20 första'],
 gridrows=[('målare', 'Målare'), ('målerifirma', 'Målerifirma'), ('fasadmålning', 'Fasadmålning'), ('tapetsering', 'Tapetsering'), ('takmålning', 'Takmålning')],
 gcols=['Sökning', 'Topp 3', 'Syns alls', 'Din plats i centrum'],
 rivh='Andel av alla kartsökningar bland de 3 första', rivp=f'Alla 5 sökningar på alla 49 punkter ({TOT} sökningar). Så ofta hamnar varje företag bland de 3 första.',
 rcols=['', 'Företag', 'Betyg', 'Recensioner', 'Bland 3 första'], you='Lindhagens Måleri AB (du)',
 aih='Vad <em>AI</em> säger till dina kunder', aip='Allt fler hoppar över sökresultaten och frågar ChatGPT, Gemini, Perplexity eller Googles AI vem de ska ringa. Vi frågade var och en två gånger, som en kund i Örebro skulle göra.',
 aiq='”Vilket företag är bäst för [sökning]? Ge mig några namn att ringa.”', aicells={'yes': 'Ja', 'part': 'Ibland', 'no': 'Nej', 'none': 'Inget AI-svar', 'err': '–'},
 airiv='De här nämns istället', aitake=f'<b>{AI_YES} av {AI_ASKS}</b> AI-svar nämner dig. Alla tre kom från Googles AI-läge. ChatGPT, Gemini, Perplexity och Googles AI-översikt nämner dig aldrig.',
 strh='Dina <em>styrkor</em>', strp='Riktiga styrkor att bygga vidare på.',
 str1h='Fler recensioner än nästan alla på kartan', str1p='25 recensioner med 5,0 i snitt. Bara Krafft har fler, och de har 4,4. Företagen som tar kartan idag har 3 till 21.',
 revh='Google-recensioner, målarna som syns mest på kartan', revyou='Lindhagens Måleri (du)',
 str2h='En webbplats som är redo att lanseras', str2p='Vi har redan byggt den. Den är snabbare i mobilen än de två som ligger överst på Google idag, och har allt Google och kunderna letar efter.',
 speedlbl='Hastighet i mobilen, Google PageSpeed (0 till 100)', speed=[('94', 'Lindhagens (ny)', 'up'), ('82', 'Örebro Måleri, #1 på Google', 'n'), ('67', 'Krafft Måleri, #2 på Google', 'n')],
 donelist=['Alla 8 tjänster, med dina egna bilder och filmer', 'Före och efter, med riktiga jobb', 'Dina 25 recensioner, ordagrant', 'Offertformulär, samtalsknappar och e-post', 'Strukturerad data om vad du gör och var', 'Kopplad till din Instagram och Facebook'],
 seesite='Se webbplatsen',
 str3h='Massor av riktigt material', str3p='Över 60 bilder och filmer från dina egna jobb, plus Instagram och Facebook. Det är precis vad Google och AI vill se, och det mesta har aldrig visats på din Google-profil.',
 gaph='Dina <em>luckor</em>', gapp='Störst först. Varje lucka visar vad den kostar dig och vad vi gör åt den.',
 gaps=[
  ('680 i mån', 'Ingen webbplats kopplad till din Google-profil', 'Profilen visar ”Lägg till webbplats”. 10 av de 11 målare som syns först på kartan har en webbplats. Din domän lindhagensmaleriab.se finns och mejlen fungerar, men ingen sida ligger där. Därför finns heller ingen Search Console-data att läsa: ingen kan se vad folk söker innan de hittar dig.', 'Vi bygger en webbplats på din domän och kopplar den till profilen och Search Console från dag ett.'),
  (f'{TOP3} av {TOT}', 'Örebro hittar dig inte på kartan', f'Bland de 3 första i {TOP3} av {TOT} kartsökningar. Ingen träff alls för målerifirma, fasadmålning eller takmålning på någon av 49 punkter. Norr och söder om centrum syns du inte ens för ”målare”.', 'Tjänstesidor för varje sökning, en starkare profil och samma uppgifter i alla kataloger.'),
  ('0 av 100', 'Inte med i de vanliga sökresultaten', 'På sida 1 för ”målare örebro” ligger sju målare och Hitta. Lindhagens finns inte bland de 100 första träffarna, eftersom det inte finns någon sida att visa.', 'Webbplatsen och tjänstesidorna ger Google något att visa.'),
  (f'{AI_YES} av {AI_ASKS}', 'AI rekommenderar dina konkurrenter', 'ChatGPT, Gemini och Perplexity nämner Krafft, EBL, Sandå och andra, men aldrig dig. AI läser webbplatser, kataloger och recensioner, och du har bara recensionerna.', 'Vi gör webbplatsen AI-redo med vanliga frågor, strukturerad data och tydliga svar om vad du gör och var.'),
  ('?', 'Vi ser inte dina samtal från Google', 'De flesta ringer direkt från Google-profilen. Google räknar varje samtal men visar det bara för ägaren eller en ansvarig.', 'Lägg till oss som ansvarig på profilen, så blir samtalen första siffran i varje rapport.'),
  ('2 adresser', 'Olika uppgifter i katalogerna', 'Eniro visar två olika adresser för företaget, och du saknas i flera kataloger som rankar högt i Örebro. Hitta ligger på sida 1 för ”målare örebro”.', 'Vi rättar och skapar profilerna med exakt samma namn, telefon och område.'),
 ],
 costh='Vad det <em>kostar</em> dig', costp='Vi räknar försiktigt, med samma modell som vi använder för alla våra kunder. Andelarna kommer från riktiga förfrågningar och jobb hos våra kunder.',
 calc=[(f'{BASE}', 'köpsökningar i månaden i Örebro'), ('11–18 %', 'väljer någon av de 3 första på kartan'), ('22 %', 'av dem hör av sig'), ('40 %', 'av förfrågningarna blir jobb')],
 res=[(f'{lo:.0f}–{hi:.0f}', 'extra jobb i månaden'), (f'{nb(round(lo*JOB,-3))}–{nb(round(hi*JOB,-3))} kr', 'i månaden'), (f'{lo*JOB*12/1e6:.1f}–{hi*JOB*12/1e6:.1f} miljoner kr'.replace('.', ','), 'om året')],
 costnote=f'Räknat på dina egna siffror: 2 000–3 000 kr för mindre jobb och 10 000–20 000 kr för en hel fasad på sommaren. Med ungefär 4 av 10 jobb som fasader över året blir snittet runt {nb(JOB)} kr per jobb. Grannorterna ({TOWN} sökningar i månaden till) ingår inte, och inte heller att större fasadjobb ofta leder till fler jobb genom rekommendationer.',
 proofh='Resultat hos <em>våra kunder</em>', proofp='Riktiga före- och eftersiffror från Googles Search Console, samma kartkontroller som ovan och förfrågningsspårningen på webbplatserna. Kunderna är trädfirmor i Kanada och visas utan namn.',
 pcols=['Kund', 'Vad vi mätte', 'Före', 'Efter'],
 prows=[('Häckfirma, Ottawa', 'Punkter där de är bland de 3 första på kartan för ”cedar hedge trimming”', '0 av 8', '8 av 8'),
        ('Trädfirma, Ottawa', 'Gånger webbplatsen visades på Google, samma 30 dagar i fjol och i år', 'Samma period i fjol', '+86 %'),
        ('Trädfirma, Ottawa', 'Besök från Google, samma 30 dagar i fjol och i år', 'Samma period i fjol', '+48 %'),
        ('Trädfirma, Orleans', 'Visningar på Google per dag, första 11 dagarna mot senaste 30', 'Första 11 dagarna', '5 gånger fler'),
        ('Trädfirma, Bowmanville', 'Sökningar där de är på Googles första sida, senaste 30 dagarna mot de 30 innan', '30 dagarna innan', '+83 %')],
 planh='Det här <em>gör vi åt dig</em>', planp='Du fortsätter måla. Vi sköter varje steg. Det enda vi behöver är tillgång till domänen och att du lägger till oss som ansvarig på Google-profilen.',
 phases=[('Vecka 1–2', 'Lansering', ['En webbplats på lindhagensmaleriab.se (mejlen påverkas inte)', 'Webbplatsen in på Google-profilen', 'Search Console, statistik och spårning av förfrågningar', 'Beskrivning, alla tjänster, bilder och filmer på profilen', 'Instagram och Facebook kopplade till webbplatsen']),
         ('Vecka 3–6', 'Sidorna', ['Egna sidor: fasadmålning, takmålning, tapetsering, köksluckor, invändig målning, dekor', 'En Örebro-sida som matchar ”målare örebro”', 'Samma uppgifter i Hitta, Eniro, Reco och fler', 'AI-redo: vanliga frågor och strukturerad data']),
         ('Vecka 7–12', 'Bygga försprång', ['Nya inlägg på profilen varje vecka', 'Recensionslänk efter varje jobb', 'Före och efter från nya jobb', 'Sidor för grannorterna där du tar jobb']),
         ('Varje månad', 'Mäta och rapportera', [f'Samma {TOT} kartkontroller från samma punkter', 'Samma AI-frågor till alla assistenter', 'Rapport med kartan, sökningarna, samtalen och förfrågningarna', 'Förfrågningar från Google varje vardag, när spårningen är igång'])],
 meash='Så mäter vi', measp='Varje månad kör vi exakt samma kontroller och skickar dem till dig.',
 meas=[f'På kartan idag: <b>{TOP3} av {TOT}</b> sökningar bland de 3 första', f'Syns alls på kartan: <b>{FOUND} av {TOT}</b>', f'Webbplatsen: <b>0 av {BASE}</b> köpsökningar i månaden', f'AI-svar som nämner dig: <b>{AI_YES} av {AI_ASKS}</b>', 'Samtal från Google-profilen: syns när vi blir ansvariga', '25 recensioner, 5,0'],
 need='Det vi behöver från dig', needlist=['Inloggning till domänen (eller att William lämnar över den till dig)', 'Att du lägger till oss som ansvarig på din Google-profil'],
 finalh='Recensionerna är klara.', finalh2='Nu tar vi kartan.', finalp='Du har redan gjort det svåra: 25 femstjärniga recensioner. Vi tar hela listan ovan, rapporterar varje månad och visar dig varje förfrågan. Svara bara i WhatsApp så sätter vi igång.',
 finalbtn='Se din nya webbplats', finalnote='Den här sidan är privat och listas inte på Google. Kontrollerat 17 december 2026 med riktiga Google-resultat. Placeringar skiftar från dag till dag och beroende på var man söker från, därför använder vi 49 punkter och inte en. Ingen kan lova en viss plats på Google.',
 srch='Källor',
 srcs=[('Google-kartan från 49 punkter (via DataForSEO)', 'Målare, målerifirma, fasadmålning, tapetsering och takmålning från 49 punkter 1,4 km isär, centrerat på Örebro centrum, svenska resultat.', '17 december 2026'),
       ('Google-kartan från Örebro centrum', 'Sökningarna ”målare” och ”målare örebro” i Google Maps.', '17 december 2026'),
       ('Googles webbresultat (via DataForSEO)', 'De 100 första träffarna för ”målare örebro”, ”målerifirma örebro”, ”målare kumla” med flera, Sverige.', '17 december 2026'),
       ('Googles sökordsplanerare', 'Sökningar i månaden och 12 månaders historik, Örebro län.', 'December 2025 till november 2026'),
       ('AI-assistenter (via DataForSEO)', 'ChatGPT, Gemini, Perplexity, Googles AI-läge och AI-översikt, samma fråga två gånger.', '17 december 2026'),
       ('Google PageSpeed Insights', 'Mobil, en laddning på Googles hårdvara.', '17 december 2026'),
       ('Din Google-profil, Eniro, Allabolag', 'Profilens uppgifter, recensioner och kataloguppgifter.', '17 december 2026')],
 foot='Ads Astra Labs för Lindhagens Måleri AB',
)
L['en'] = dict(
 lang='en', path='seo-report', other='../seo-rapport/', otherlbl='Svensk version', dec='.',
 title='SEO report | Lindhagens Måleri', months=['Dec', 'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov'],
 eyebrow='Google scorecard · Lindhagens Måleri, Örebro', h1a='Best rated in town.', h1b='Invisible on the map.',
 sub=f'You have 25 five-star reviews, the second most of any painter in Örebro. Yet you are in the Google map’s top 3 in just <b>{TOP3} of {TOT}</b> searches, and no website shows when people search.',
 lede='Rasmus, we ran the same checks we run for all our clients: 5 painter searches from 49 spots in Örebro, the web results, your Google profile, what people search every month and what the AI assistants say. Here is all of it, with sources.',
 when='Checked 17 December 2026 · made for Rasmus Lindhagen',
 steps=['Scorecard', 'The searches', 'The map', 'AI', 'Your strengths', 'Your gaps', 'What it costs', 'Results', 'The plan'],
 scoreh='Your Google scorecard', scorep='When someone searches for a painter, Google shows a map with 3 companies at the top. Which 3 depends on where the phone is. So we ran 5 painter searches from 49 spots and counted how often you make the top 3.',
 meters=[(TOP3, TOT, 'searches where you are in the map’s top 3', f'{round(TOP3/TOT*100)}%. You do not show at all in {TOT-FOUND} of {TOT}.'),
         (0, BASE, 'buyer searches a month where your website shows', 'No website lives on your domain yet.'),
         (AI_YES, AI_ASKS, 'AI answers that name you', 'ChatGPT, Gemini, Perplexity and Google’s AI.'),
         (None, None, 'calls from your Google profile a month', 'Only visible to the owner or a manager of the profile.')],
 verdict='The quality is already there, the reviews prove it. What is missing are the signals Google and AI read: a website, pages for each service, the same details everywhere and a profile that shows what you do.',
 dh='Where the <em>searches</em> are', dp='Each row is a search people in Örebro County make on Google. The number is searches a month from Google’s Keyword Planner. Map shows your spot from central Örebro, web your spot in the web results.',
 dcols=['Search', 'A month', 'Map', 'Web'], notfound='Not top 20', noweb='No page',
 dtot=f'{BASE} buyer searches a month in total across Örebro and price searches, plus {TOWN} in the nearby towns.',
 mh='Month by month', mp='All buyer searches combined, Örebro and the nearby towns, over the last 12 months. Hover or tap a bar to see the split.',
 mo='Örebro', mt='Nearby towns', mtot='Total', mpeak='Peak month', mlow='Lowest', mavg='Average a month', mtable='Show as table',
 mnote='Google Keyword Planner, Örebro County, December 2025 to November 2026. Autumn 2026 saw more people than ever searching for a painter in Örebro.',
 maph='Who is <em>winning</em> the map', mapp='The map below is the search “målare” (painter) from 49 spots, 1.4 km apart. You show in a narrow band through the centre and never in the top 3. For målerifirma, fasadmålning and takmålning you do not show at any spot.',
 leg=['Top 3', 'Spot 4 to 10', 'Spot 11 to 20', 'Not in top 20'],
 gridrows=[('målare', 'Painter (målare)'), ('målerifirma', 'Painting firm (målerifirma)'), ('fasadmålning', 'Facade painting'), ('tapetsering', 'Wallpapering'), ('takmålning', 'Roof painting')],
 gcols=['Search', 'Top 3', 'Shows at all', 'Your spot, centre'],
 rivh='Share of all map searches in the top 3', rivp=f'All 5 searches at all 49 spots ({TOT} searches). How often each company makes the top 3.',
 rcols=['', 'Company', 'Rating', 'Reviews', 'In top 3'], you='Lindhagens Måleri AB (you)',
 aih='What <em>AI</em> tells your customers', aip='More and more people skip the results and ask ChatGPT, Gemini, Perplexity or Google’s AI who to call. We asked each one twice, the way a customer in Örebro would.',
 aiq='“Which company is best for [search]? Give me a few names to call.” (asked in Swedish)', aicells={'yes': 'Yes', 'part': 'Sometimes', 'no': 'No', 'none': 'No AI answer', 'err': '–'},
 airiv='These get named instead', aitake=f'<b>{AI_YES} of {AI_ASKS}</b> AI answers name you. All three came from Google’s AI Mode. ChatGPT, Gemini, Perplexity and Google’s AI Overview never name you.',
 strh='Your <em>strengths</em>', strp='Real strengths to build on.',
 str1h='More reviews than almost anyone on the map', str1p='25 reviews averaging 5.0. Only Krafft has more, and they sit at 4.4. The companies taking the map today have 3 to 21.',
 revh='Google reviews, the painters that show most on the map', revyou='Lindhagens Måleri (you)',
 str2h='A website ready to launch', str2p='We have already built it. It is faster on phones than the two sites at the top of Google today, and it has everything Google and customers look for.',
 speedlbl='Mobile speed, Google PageSpeed (0 to 100)', speed=[('94', 'Lindhagens (new)', 'up'), ('82', 'Örebro Måleri, #1 on Google', 'n'), ('67', 'Krafft Måleri, #2 on Google', 'n')],
 donelist=['All 8 services, with your own photos and videos', 'Before and after, with real jobs', 'Your 25 reviews, word for word', 'Quote form, call buttons and email', 'Structured data on what you do and where', 'Linked to your Instagram and Facebook'],
 seesite='See the website',
 str3h='Plenty of real material', str3p='Over 60 photos and videos from your own jobs, plus Instagram and Facebook. That is exactly what Google and AI want to see, and most of it has never been shown on your Google profile.',
 gaph='Your <em>gaps</em>', gapp='Biggest first. Each one shows what it costs you and what we do about it.',
 gaps=[
  ('680 a month', 'No website linked to your Google profile', 'Your profile shows “Add website”. 10 of the 11 painters shown first on the map have a website. Your domain lindhagensmaleriab.se exists and email works, but no site lives there. That is also why there is no Search Console data to read: nobody can see what people search before they find you.', 'We build a website on your domain and connect it to the profile and Search Console from day one.'),
  (f'{TOP3} of {TOT}', 'Örebro cannot find you on the map', f'In the top 3 in {TOP3} of {TOT} map searches. No result at all for målerifirma, fasadmålning or takmålning at any of 49 spots. North and south of the centre you do not even show for “målare”.', 'Service pages for each search, a stronger profile and the same details in every directory.'),
  ('0 of 100', 'Not in the regular search results', 'Page 1 for “målare örebro” holds seven painters and Hitta. Lindhagens is not in the first 100 results, because there is no page to show.', 'The website and service pages give Google something to show.'),
  (f'{AI_YES} of {AI_ASKS}', 'AI recommends your competitors', 'ChatGPT, Gemini and Perplexity name Krafft, EBL, Sandå and others, but never you. AI reads websites, directories and reviews, and you only have the reviews.', 'We make the website AI-ready with FAQs, structured data and clear answers on what you do and where.'),
  ('?', 'We cannot see your calls from Google', 'Most people call straight from the Google profile. Google counts every call but only shows it to the owner or a manager.', 'Add us as a manager on the profile and calls become the first number in every report.'),
  ('2 addresses', 'Different details in the directories', 'Eniro shows two different addresses for the company, and you are missing from several directories that rank well in Örebro. Hitta is on page 1 for “målare örebro”.', 'We fix and create the listings with the exact same name, phone and area.'),
 ],
 costh='What it <em>costs</em> you', costp='We count conservatively, with the same model we use for all our clients. The shares come from real enquiries and jobs at our clients.',
 calc=[(f'{BASE}', 'buyer searches a month in Örebro'), ('11–18%', 'pick one of the map’s top 3'), ('22%', 'of them get in touch'), ('40%', 'of enquiries become jobs')],
 res=[(f'{lo:.0f}–{hi:.0f}', 'extra jobs a month'), (f'{nb(round(lo*JOB,-3))}–{nb(round(hi*JOB,-3))} SEK', 'a month'), (f'{lo*JOB*12/1e6:.1f}–{hi*JOB*12/1e6:.1f} million SEK', 'a year')],
 costnote=f'Based on your own numbers: 2,000–3,000 SEK for smaller jobs and 10,000–20,000 SEK for a full exterior in summer. With about 4 in 10 jobs being exteriors over the year, the average comes to around {nb(JOB)} SEK a job. The nearby towns ({TOWN} more searches a month) are not included, nor are the referrals bigger exterior jobs often bring.',
 proofh='Results at <em>our clients</em>', proofp='Real before-and-after numbers from Google’s Search Console, the same map checks as above and the enquiry tracking on each website. The clients are tree companies in Canada and are shown without their names.',
 pcols=['Client', 'What we measured', 'Before', 'After'],
 prows=[('Hedge company, Ottawa', 'Spots in the map’s top 3 for “cedar hedge trimming”', '0 of 8', '8 of 8'),
        ('Tree company, Ottawa', 'Times the website was shown on Google, same 30 days last year vs this year', 'Same period last year', '+86%'),
        ('Tree company, Ottawa', 'Visits from Google, same 30 days last year vs this year', 'Same period last year', '+48%'),
        ('Tree company, Orleans', 'Times shown on Google per day, first 11 days vs last 30', 'First 11 days', '5 times more'),
        ('Tree company, Bowmanville', 'Searches where they are on Google’s first page, last 30 days vs the 30 before', 'The 30 days before', '+83%')],
 planh='What we <em>do for you</em>', planp='You keep painting. We handle every step. All we need is access to the domain and to be added as a manager on your Google profile.',
 phases=[('Weeks 1–2', 'Launch', ['A website on lindhagensmaleriab.se (email is not affected)', 'The website on your Google profile', 'Search Console, analytics and enquiry tracking', 'Description, every service, photos and videos on the profile', 'Instagram and Facebook connected to the website']),
         ('Weeks 3–6', 'The pages', ['Pages for facade painting, roof painting, wallpapering, kitchen units, interior painting, decor', 'An Örebro page that matches “målare örebro”', 'The same details on Hitta, Eniro, Reco and more', 'AI-ready: FAQs and structured data']),
         ('Weeks 7–12', 'Build the lead', ['New posts on the profile every week', 'A review link after every job', 'Before and after from new jobs', 'Pages for the nearby towns where you take jobs']),
         ('Every month', 'Measure and report', [f'The same {TOT} map checks from the same spots', 'The same AI questions to every assistant', 'A report with the map, searches, calls and enquiries', 'Enquiries from Google every weekday, once tracking is on'])],
 meash='How we measure it', measp='Every month we re-run these exact checks and send them to you.',
 meas=[f'On the map today: <b>{TOP3} of {TOT}</b> searches in the top 3', f'Shows on the map at all: <b>{FOUND} of {TOT}</b>', f'Website: <b>0 of {BASE}</b> buyer searches a month', f'AI answers that name you: <b>{AI_YES} of {AI_ASKS}</b>', 'Calls from the Google profile: visible once we are managers', '25 reviews, 5.0'],
 need='What we need from you', needlist=['Login to the domain (or William handing it over to you)', 'Adding us as a manager on your Google profile'],
 finalh='The reviews are done.', finalh2='Let’s take the map.', finalp='You have already done the hard part: 25 five-star reviews. We take the whole list above off your plate, report every month and show you every enquiry. Just reply on WhatsApp and we will get started.',
 finalbtn='See your new website', finalnote='This page is private and not listed on Google. Checked 17 December 2026 with live Google results. Positions shift day to day and by where the searcher is, which is why we use 49 spots, not one. Nobody can promise a set spot on Google.',
 srch='Sources',
 srcs=[('Google map from 49 spots (via DataForSEO)', 'Målare, målerifirma, fasadmålning, tapetsering and takmålning from 49 spots 1.4 km apart, centred on central Örebro, Swedish results.', '17 December 2026'),
       ('Google map from central Örebro', 'The searches “målare” and “målare örebro” in Google Maps.', '17 December 2026'),
       ('Google web results (via DataForSEO)', 'The first 100 results for “målare örebro”, “målerifirma örebro”, “målare kumla” and more, Sweden.', '17 December 2026'),
       ('Google Keyword Planner', 'Searches a month and 12-month history, Örebro County.', 'December 2025 to November 2026'),
       ('AI assistants (via DataForSEO)', 'ChatGPT, Gemini, Perplexity, Google AI Mode and AI Overview, same question twice.', '17 December 2026'),
       ('Google PageSpeed Insights', 'Mobile, one load on Google hardware.', '17 December 2026'),
       ('Your Google profile, Eniro, Allabolag', 'Profile details, reviews and directory details.', '17 December 2026')],
 foot='Ads Astra Labs for Lindhagens Måleri AB',
)

CSS = open(os.path.join(HERE, 'lm_report.css'), encoding='utf8').read() + open(os.path.join(HERE, 'report2.css'), encoding='utf8').read()
LOGO = open(os.path.join(ROOT, 'favicon.svg'), encoding='utf8').read()

def chart(t):
    W, H, PL, PR, PT, PB = 760, 300, 46, 10, 26, 34
    top = 2500; cw = (W - PL - PR) / 12; bw = cw * 0.56
    y = lambda v: PT + (H - PT - PB) * (1 - v / top)
    g = ''.join(f'<line x1="{PL}" x2="{W-PR}" y1="{y(tv):.1f}" y2="{y(tv):.1f}" class="gl"/><text x="{PL-8}" y="{y(tv)+4:.1f}" class="ax" text-anchor="end">{nb(tv)}</text>' for tv in range(0, top + 1, 500))
    ip = MALL.index(max(MALL)); il = MALL.index(min(MALL)); bars = ''
    for i, v in enumerate(MALL):
        x = PL + i * cw + (cw - bw) / 2; yy = y(v); r = min(4, ((H - PB) - yy) / 2)
        path = f'M{x:.1f},{H-PB} V{yy+r:.1f} Q{x:.1f},{yy:.1f} {x+r:.1f},{yy:.1f} H{x+bw-r:.1f} Q{x+bw:.1f},{yy:.1f} {x+bw:.1f},{yy+r:.1f} V{H-PB} Z'
        bars += f'<g class="bg" data-m="{t["months"][i]}" data-o="{MO[i]}" data-t="{MT[i]}" data-a="{v}"><rect x="{PL+i*cw:.1f}" y="{PT}" width="{cw:.1f}" height="{H-PT-PB}" class="hit"/><path d="{path}" class="b{" pk" if i == ip else ""}"/></g><text x="{PL+i*cw+cw/2:.1f}" y="{H-PB+20}" class="ax" text-anchor="middle">{t["months"][i]}</text>'
        if i in (ip, il): bars += f'<text x="{PL+i*cw+cw/2:.1f}" y="{yy-8:.1f}" class="vl" text-anchor="middle">{nb(v)}</text>'
    avg = round(sum(MALL) / 12)
    tiles = f'<div class="mt"><div><b>{nb(MALL[ip])}</b><span>{t["mpeak"]} ({t["months"][ip]})</span></div><div><b>{nb(avg)}</b><span>{t["mavg"]}</span></div><div><b>{nb(MALL[il])}</b><span>{t["mlow"]} ({t["months"][il]})</span></div></div>'
    rows = ''.join(f'<tr><td>{t["months"][i]}</td><td>{MO[i]}</td><td>{MT[i]}</td><td><b>{MALL[i]}</b></td></tr>' for i in range(12))
    return f'<div class="mon"><h3>{t["mh"]}</h3><p>{t["mp"]}</p>{tiles}<div class="chart" data-lo="{t["mo"]}" data-lt="{t["mt"]}" data-ltot="{t["mtot"]}"><svg viewBox="0 0 {W} {H}" role="img" aria-label="{t["mh"]}">{g}{bars}</svg><div class="tip" hidden></div></div><details class="tv"><summary>{t["mtable"]}</summary><table><thead><tr><th></th><th>{t["mo"]}</th><th>{t["mt"]}</th><th>{t["mtot"]}</th></tr></thead><tbody>{rows}</tbody></table></details><p class="note">{t["mnote"]}</p></div>'

def rk(v, t):
    if v is None: return f'<span class="ch bad">{t["notfound"]}</span>'
    return f'<span class="ch {"ok" if v <= 3 else "mid" if v <= 10 else "bad"}">#{v}</span>'

def page(t):
    dec = lambda s: s.replace('.', t['dec']) if isinstance(s, str) else s
    meters = ''
    for n, of, lbl, note in t['meters']:
        if n is None:
            meters += f'<div class="mtr q"><b>?</b><span class="lb">{e(lbl)}</span><span class="nt">{e(note)}</span></div>'
        else:
            pct = 0 if not of else n / of * 100
            meters += f'<div class="mtr"><b>{n}<small> / {nb(of)}</small></b><span class="bar"><i style="width:{max(pct,1.5):.1f}%"></i></span><span class="lb">{e(lbl)}</span><span class="nt">{e(note)}</span></div>'
    steps = ''.join(f'<a href="#s{i}"><i>{i}</i>{e(s)}</a>' for i, s in enumerate(t['steps'], 1))
    drows = ''.join(f'<tr><td><b>{e(k)}</b></td><td>{v}</td><td>{rk(m, t)}</td><td><span class="ch bad">{t["noweb"]}</span></td></tr>' for k, v, m, _ in DEMAND)
    grows = ''
    for k, lbl in t['gridrows']:
        s = GRIDS[k]['summary']; c = CENTRE[k]
        grows += f'<tr><td><b>{e(lbl)}</b></td><td class="{"bad" if s["top3"] == 0 else "mid"}">{s["top3"]} / 49</td><td class="{"bad" if s["found"] < 25 else "ok"}">{s["found"]} / 49</td><td>{rk(c, t)}</td></tr>'
    rivals = ''.join(f'<tr><td>{i}</td><td>{e(n)}</td><td>★ {dec(f'{r:.1f}')}</td><td>{c2}</td><td><span class="sb"><i style="width:{c/TOT*100*2.5:.0f}%"></i></span>{round(c/TOT*100)} %</td></tr>'.replace(' %', '%' if t['lang'] == 'en' else ' %') for i, (n, c, (r, c2)) in enumerate(RIVALS, 1))
    rivals += f'<tr class="you"><td>–</td><td>{e(t["you"])}</td><td>★ {dec("5.0")}</td><td>25</td><td><span class="sb"><i style="width:1%"></i></span>{dec(f'{TOP3/TOT*100:.1f}')}{"%" if t["lang"]=="en" else " %"}</td></tr>'
    leg = ''.join(f'<span><i class="l{i}"></i>{e(x)}</span>' for i, x in enumerate(t['leg']))
    aihead = ''.join(f'<th>{e(x)}</th>' for x in ENGINES)
    airows = ''
    for q, cs in AI_ROWS:
        airows += f'<tr><td><b>{e(q)}</b></td>' + ''.join(f'<td><span class="ai {k}">{e(t["aicells"][k])}{(" " + v) if v and k in ("part",) else ""}</span></td>' for k, v in cs) + '</tr>'
    NM = {'krafft': 'Krafft', 'örebro måleri': 'Örebro Måleri', 'sandå': 'Sandå', 'th:s': 'TH:s', 'zebra': 'Zebra', 'ebl': 'EBL', 'mg måleri': 'MG Måleri', 'hedström': 'Hedström', 'forsberg': 'Forsberg', 'kaefer': 'Kaefer'}
    airiv = ''.join(f'<li><b>{n}</b>{e(NM.get(x, x))}</li>' for x, n in AI_RIVAL.most_common(7) if x != 'lindhagen')
    mx = 70
    revbars = f'<div class="hb you"><span>{e(t["revyou"])}</span><span class="t"><i style="width:{25/mx*100:.0f}%"></i></span><b>25</b></div>' + ''.join(f'<div class="hb"><span>{e(n)}</span><span class="t"><i style="width:{v/mx*100:.0f}%"></i></span><b>{v}</b></div>' for n, v in REV)
    speed = ''.join(f'<div class="sp {c}"><b>{v}</b><span class="t"><i style="width:{v}%"></i></span><span>{e(l)}</span></div>' for v, l, c in t['speed'])
    done = ''.join(f'<li>{e(x)}</li>' for x in t['donelist'])
    gaps = ''.join(f'<article class="gp"><div class="cost">{e(c)}</div><div><h3><i>{i}</i>{e(h)}</h3><p>{e(p)}</p><p class="fix"><b>{"Vad vi gör:" if t["lang"]=="sv" else "What we do:"}</b> {e(f)}</p></div></article>' for i, (c, h, p, f) in enumerate(t['gaps'], 1))
    calc = ''.join(f'<div class="cs"><b>{e(v)}</b><span>{e(l)}</span></div>' + ('<em>→</em>' if i < 3 else '') for i, (v, l) in enumerate(t['calc']))
    res = ''.join(f'<div><b>{e(v)}</b><span>{e(l)}</span></div>' for v, l in t['res'])
    prows = ''.join(f'<tr><td>{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td><td><b class="up">{e(d)}</b></td></tr>' for a, b, c, d in t['prows'])
    phases = ''.join(f'<div class="ph"><span class="when">{e(w)}</span><h3>{e(h)}</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in items)}</ul></div>' for w, h, items in t['phases'])
    meas = ''.join(f'<li>{x}</li>' for x in t['meas'])
    need = ''.join(f'<li>{e(x)}</li>' for x in t['needlist'])
    srcs = ''.join(f'<li><b>{e(a)}</b> {e(b)} <span>{e(c)}</span></li>' for a, b, c in t['srcs'])
    org = ''.join(f'<li><b>{p}</b>{e(d)}</li>' for d, p in ORGANIC)
    return f'''<!doctype html><html lang="{t['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t['title'])}</title><meta name="robots" content="noindex,nofollow"><link rel="icon" href="../favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,500..900&family=Manrope:wght@400..800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"><style>{CSS}</style></head><body>
<header class="top"><div class="wrap">{('<a class="brand" href="../">' if SITE_LINK else '<span class="brand">')}<span class="em">{LOGO}</span><span>LINDHAGENS <b>MÅLERI</b></span>{('</a>' if SITE_LINK else '</span>')}<a class="lng" href="{t['other']}">{e(t['otherlbl'])}</a></div></header>
<section class="hero"><div class="wrap"><p class="kick">{e(t['eyebrow'])}</p><h1>{e(t['h1a'])} <span>{e(t['h1b'])}</span></h1><p class="sub">{t['sub']}</p><p class="lede">{e(t['lede'])}</p><p class="when">{e(t['when'])}</p><nav class="steps">{steps}</nav></div></section>
<section id="s1" class="sec dark"><div class="wrap"><p class="num">1 · {e(t['steps'][0])}</p><h2>{e(t['scoreh'])}</h2><p class="lede">{e(t['scorep'])}</p><div class="meters">{meters}</div><p class="verdict">{e(t['verdict'])}</p></div></section>
<section id="s2" class="sec"><div class="wrap"><p class="num">2 · {e(t['steps'][1])}</p><h2>{t['dh']}</h2><p class="lede d">{e(t['dp'])}</p>
<div class="tbl"><table><thead><tr>{''.join(f'<th>{e(c)}</th>' for c in t['dcols'])}</tr></thead><tbody>{drows}</tbody></table></div><p class="note">{e(t['dtot'])}</p>{chart(t)}</div></section>
<section id="s3" class="sec dark"><div class="wrap"><p class="num">3 · {e(t['steps'][2])}</p><h2>{t['maph']}</h2><p class="lede">{e(t['mapp'])}</p>
<div class="mapwrap"><div id="map"></div><div class="legend">{leg}</div></div>
<div class="tbl dk"><table><thead><tr>{''.join(f'<th>{e(c)}</th>' for c in t['gcols'])}</tr></thead><tbody>{grows}</tbody></table></div>
<h3 class="sh">{e(t['rivh'])}</h3><p class="lede">{e(t['rivp'])}</p><div class="tbl dk"><table><thead><tr>{''.join(f'<th>{e(c)}</th>' for c in t['rcols'])}</tr></thead><tbody>{rivals}</tbody></table></div></div></section>
<section id="s4" class="sec"><div class="wrap"><p class="num">4 · {e(t['steps'][3])}</p><h2>{t['aih']}</h2><p class="lede d">{e(t['aip'])}</p><p class="aiq">{e(t['aiq'])}</p>
<div class="tbl"><table class="aim"><thead><tr><th></th>{aihead}</tr></thead><tbody>{airows}</tbody></table></div>
<div class="aitake"><p>{t['aitake']}</p><div><h4>{e(t['airiv'])}</h4><ul class="riv">{airiv}</ul></div></div></div></section>
<section id="s5" class="sec green"><div class="wrap"><p class="num">5 · {e(t['steps'][4])}</p><h2>{t['strh']}</h2><p class="lede d">{e(t['strp'])}</p>
<div class="str"><div class="card"><span class="bigv">25</span><h3>{e(t['str1h'])}</h3><p>{e(t['str1p'])}</p><h4>{e(t['revh'])}</h4>{revbars}</div>
{(f'''<div class="card"><span class="bigv">94</span><h3>{e(t['str2h'])}</h3><p>{e(t['str2p'])}</p><h4>{e(t['speedlbl'])}</h4>{speed}<ul class="ticks">{done}</ul><a class="btn" href="../">{e(t['seesite'])} →</a></div>
''' if SITE_LINK else '')}<div class="card{(" wide" if SITE_LINK else "")}"><span class="bigv">60+</span><h3>{e(t['str3h'])}</h3><p>{e(t['str3p'])}</p><div class="thumbs"><img src="../img/veranda-inne-efter-orebro-560.webp" alt="" loading="lazy"><img src="../img/malade-koksluckor-orebro-700.webp" alt="" loading="lazy"><img src="../img/vaggmalning-motiv-orebro-700.webp" alt="" loading="lazy"><img src="../img/tapetsering-efter-oppen-spis-orebro-560.webp" alt="" loading="lazy"><img src="../vid/takmalning-svart-tak-orebro.jpg" alt="" loading="lazy"></div><a class="iglink" href="{IG}" target="_blank" rel="noopener">@lindhagensmaleri</a></div></div></div></section>
<section id="s6" class="sec"><div class="wrap"><p class="num">6 · {e(t['steps'][5])}</p><h2>{t['gaph']}</h2><p class="lede d">{e(t['gapp'])}</p><div class="gaps">{gaps}</div>
<div class="serp"><h4>{'Sida 1 för ”målare örebro” idag' if t['lang']=='sv' else 'Page 1 for “målare örebro” today'}</h4><ol>{org}</ol><p class="miss">{'Lindhagens Måleri: inte bland de 100 första' if t['lang']=='sv' else 'Lindhagens Måleri: not in the first 100'}</p></div></div></section>
<section id="s7" class="sec dark"><div class="wrap"><p class="num">7 · {e(t['steps'][6])}</p><h2>{t['costh']}</h2><p class="lede">{e(t['costp'])}</p><div class="calc">{calc}</div><div class="res">{res}</div><p class="note">{e(t['costnote'])}</p></div></section>
<section id="s8" class="sec"><div class="wrap"><p class="num">8 · {e(t['steps'][7])}</p><h2>{t['proofh']}</h2><p class="lede d">{e(t['proofp'])}</p><div class="tbl"><table><thead><tr>{''.join(f'<th>{e(c)}</th>' for c in t['pcols'])}</tr></thead><tbody>{prows}</tbody></table></div></div></section>
<section id="s9" class="sec dark"><div class="wrap"><p class="num">9 · {e(t['steps'][8])}</p><h2>{t['planh']}</h2><p class="lede">{e(t['planp'])}</p><div class="phases">{phases}</div>
<div class="two2"><div class="meas"><h3>{e(t['meash'])}</h3><p>{e(t['measp'])}</p><ul>{meas}</ul></div><div class="need"><h4>{e(t['need'])}</h4><ul>{need}</ul></div></div></div></section>
<section class="cta"><div class="wrap"><span class="em big">{LOGO}</span><h2>{e(t['finalh'])}<br><span>{e(t['finalh2'])}</span></h2><p>{e(t['finalp'])}</p>{(f'<a class="btn" href="../">{e(t["finalbtn"])} →</a>' if SITE_LINK else '')}<p class="fn">{e(t['finalnote'])}</p></div></section>
<section class="srcs"><div class="wrap"><h3>{e(t['srch'])}</h3><ol>{srcs}</ol></div></section>
<footer class="ft"><div class="wrap"><p>{e(t['foot'])}</p></div></footer>
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script><script>
document.querySelectorAll('.chart').forEach(function(c){{var tip=c.querySelector('.tip');c.querySelectorAll('.bg').forEach(function(g){{function show(){{var r=g.getBoundingClientRect(),cr=c.getBoundingClientRect();tip.innerHTML='<b>'+g.dataset.m+'</b><span>'+c.dataset.lo+': '+g.dataset.o+'</span><span>'+c.dataset.lt+': '+g.dataset.t+'</span><span class="tt">'+c.dataset.ltot+': '+g.dataset.a+'</span>';tip.hidden=false;var x=r.left-cr.left+r.width/2;tip.style.left=Math.min(Math.max(x,70),cr.width-70)+'px';c.querySelectorAll('.bg').forEach(function(o){{o.classList.toggle('dim',o!==g)}})}}function hide(){{tip.hidden=true;c.querySelectorAll('.bg').forEach(function(o){{o.classList.remove('dim')}})}}g.addEventListener('mouseenter',show);g.addEventListener('mouseleave',hide);g.addEventListener('click',show)}})}});
var P={json.dumps(GPTS)};var m=L.map('map',{{scrollWheelZoom:false}}).setView([59.2741,15.2066],12);
L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png',{{maxZoom:18,attribution:'&copy; OpenStreetMap'}}).addTo(m);
var b=[];P.forEach(function(p){{var r=p.r,c=r==null?'#6b6460':r<=3?'#2fae5a':r<=10?'#e8a23a':'#d9482b';L.marker([p.lat,p.lng],{{icon:L.divIcon({{className:'pin',html:'<span style="background:'+c+'">'+(r==null?'20+':r)+'</span>',iconSize:[30,30],iconAnchor:[15,15]}})}}).addTo(m);b.push([p.lat,p.lng]);}});
m.fitBounds(b,{{padding:[24,24]}});setTimeout(function(){{m.invalidateSize();m.fitBounds(b,{{padding:[24,24]}})}},250);
</script></body></html>'''

for k, t in L.items():
    d = os.path.join(ROOT, t['path']); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf8').write(page(t))
print('built', TOT, TOP3, FOUND, AI_YES, AI_ASKS, round(lo, 1), round(hi, 1))
