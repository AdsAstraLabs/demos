# Brad's demo inner pages: content spec

One JSON file per page in this folder, named `<slug with / replaced by __>.json`
(e.g. `services__stump-grinding.json`). UTF-8. The generator `~/demos/tools/brads_build.py`
turns each into `~/demos/brads/<slug>/index.html` using the home header/footer.

## Fields
```json
{
  "slug": "services/stump-grinding",          // folder path under /brads/, no slashes at ends
  "type": "service",                           // service | town | post | about | careers | roots | firewood
  "title": "Stump Grinding in Barrie & Simcoe County | Brad's",   // <= 60 chars
  "description": "...",                        // 120-160 chars, includes a call to action
  "kicker": "Stump grinding",                  // short eyebrow above H1
  "h1": "Stump grinding in Barrie, ground below grade.",  // one H1, sentence case
  "lede": "1-2 sentences under the H1.",
  "hero": "img/big-stump-crew-1600.webp",      // must exist in ~/demos/brads/img (use a -1600 file; generator adds the -800 srcset)
  "hero_alt": "Brad's crew grinding a large stump in Barrie",
  "answer": "2-3 sentence direct answer to the page's main question, written so an AI answer engine can quote it verbatim. Name Brad's Tree Service, the place, and the key facts.",
  "body": "<h2 id=\"...\">...</h2><p>...</p>...",
  "faq": [["Question?", "Answer in 1-3 sentences."]],   // 4-6 items, real buyer questions
  "sources": [["City of Barrie: Tree by-law", "https://..."]], // official/authoritative only, links you actually opened
  "related": ["services/tree-removal", "service-areas/barrie-on"],  // 3-4 other slugs from the page list
  "card": {"title": "Stump grinding", "blurb": "<= 110 chars for hub cards", "img": "img/big-stump-crew-800.webp"},
  "service": {"name": "Stump grinding", "serviceType": "Stump grinding"},   // service + town + firewood pages only
  "date": "2026-12-07"
}
```

## Body HTML rules
- Allowed tags: h2 (with id), h3, p, ul, ol, li, strong, em, a, table/thead/tbody/tr/th/td, blockquote, figure/img/figcaption.
- 900-1300 words for service, town and post pages; 500-900 for about/careers/roots/firewood.
- Internal links use the literal prefix `{root}`: `<a href="{root}services/stump-grinding/">`. Home estimate form: `{root}#quote`. Phone: `tel:+17056072684`.
- Images in body: `<figure><img src="{root}img/NAME-800.webp" alt="..." width="800" height="533" loading="lazy"><figcaption>...</figcaption></figure>`. Check real dimensions with python PIL (`Image.open(p).size`) and use them. Max 2 figures per page. Never cover or crop a person awkwardly; never reuse the page's own hero image.
- Answer-first: the first h2 section answers the main question plainly. Buyer intent: write for someone ready to hire, not DIY. End sections with natural next steps (call / free estimate), but the generator already adds CTA boxes, so at most 1 inline CTA sentence.
- No em dashes anywhere (use commas, colons, periods). No emojis. Canadian spelling (neighbour, colour, metre). Sentence case headings.
- Never invent facts, prices, numbers, staff names, certifications, awards, years or towns. Only use the fact sheet below, Brad's real site (bradstreeservice.ca, fetch it: /our-services, /emerald-ash-borer, /gypsy-moths, /firewood, /roots-of-kindness, /job-applicants, /reviews-%26-testimonials, /contact) and official sources you open. No quotes from reviews except the 7 verbatim ones on the demo home page (~/demos/brads/index.html, section #reviews).
- Never ask about or state Brad's prices, except the firewood prices that are on his site.
- Do not mention AI, Ads Astra, or that this is a demo.

## Fact sheet (verified, from Brad's site/GBP/IG and the approved demo)
- Brad's Tree Service Ltd. Owners Brad and his wife Eden; family-run since 2017; three kids; business grown more than 60 percent; Brad does estimates personally.
- Phone (705) 607-2684 (call or text). Emails: info@, estimates@, eden@bradstreeservice.ca. Yard: 5413 County Road 90, Essa, ON (just outside Barrie).
- Office Mon to Fri 9:00 to 3:30, Saturday and Sunday by appointment; emergency calls 24 hours, 7 days.
- ISA Certified Arborists on every crew; 30+ years combined arborist experience; $5 million liability insurance plus WSIB; certificates on request.
- Equipment: Merlo Roto with grapple saw (takes trees apart from the ground: reach, grip, cut, lower), crane work, bucket truck, chippers, stump grinder, climbing and rigging gear.
- Services: tree removal, dangerous/hazardous tree removal (leaners over houses, pools, power lines), pruning to ISA standards, hedge trimming, stump grinding below grade, 24/7 emergency and storm work, wood and brush chipping, Merlo removals, firewood, emerald ash borer ash removal, spongy (gypsy) moth info.
- Google: 4.9 stars from 811 reviews (Maps cid 12201210754367564112).
- Awards: Three Best Rated Top 3 tree services in Barrie, every year 2017 to 2024 (badges 2017-2022 and 2024); Barrie Advance Readers' Choice 2019 (favourite tree service and overall customer service) and 2020 winner.
- Roots of Kindness: one free tree job every month for a family who needs it, within about an hour of Barrie; nominate a friend, neighbour, family member or yourself.
- Firewood (seasoned, from their own jobs): $10 big bag, $170 face cord, $450 bush cord; bags at the end of the driveway on County Road 90 in Essa; cords for pick-up or delivery.
- Hiring: grounds crew and climbing arborists; full benefits after 3 months; promote from within.
- Service area: Barrie and all of Simcoe County: Barrie, Innisfil, Shanty Bay, Oro-Medonte, Gilford, Bradford, Thornton, Stroud, Essa, Utopia, Angus. Urban lots or rural acreage.
- Process: call/text/send photos -> free on-site estimate with Brad (never quote blind) -> crew day (full crew, chippers, trucks, climbing/rigging, Merlo when it suits) -> clean yard (brush chipped, wood hauled or stacked on request, raked; stumps ground below grade on request).
- Social: instagram.com/bradstreeservicebarrie, facebook, YouTube, X, Linktree (see demo footer for URLs).

## Page list (slug -> owner)
Services (agent A): services/tree-removal, services/dangerous-tree-removal, services/crane-merlo-tree-removal, services/tree-pruning-hedge-trimming, services/stump-grinding, services/emergency-storm-tree-service, services/ash-tree-removal-emerald-ash-borer, firewood
Towns (agent B): service-areas/barrie-on, service-areas/innisfil-on, service-areas/bradford-on, service-areas/oro-medonte-on, service-areas/essa-angus-on  (each built on that town's own real tree rules / by-laws / local conditions so it passes the swap test; cite the municipal source)
Blog (agent C): blog/barrie-tree-removal-permit, blog/emerald-ash-borer-simcoe-county, blog/spongy-moth-barrie, blog/storm-damaged-tree-what-to-do-ontario, blog/hiring-a-tree-service-checklist-ontario, blog/merlo-vs-climber-vs-crane-tree-removal
Company (agent D): about, careers, roots-of-kindness
Hubs (services/, service-areas/, blog/) are generated by the script from the cards.
