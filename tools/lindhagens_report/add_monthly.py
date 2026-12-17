import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lm_report.py')
s = open(p, encoding='utf8').read()
def R(a, b):
    global s
    assert s.count(a) == 1, ('MISS', a[:80]); s = s.replace(a, b)

# data load
R("COMP = [", "MON = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'monthly.json'), encoding='utf8'))\nMO = [sum(v[i] for v in MON['orebro'].values()) for i in range(12)]\nMT = [sum(v[i] for v in MON['towns'].values()) for i in range(12)]\nMALL = [a + b for a, b in zip(MO, MT)]\nCOMP = [")
# labels
R("  s4h='Det här går du miste om varje månad.',", "  mh='Månad för månad', mp='Alla köpsökningar ihop, Örebro och grannorterna, de senaste 12 månaderna. Håll muspekaren eller fingret över en stapel för att se fördelningen.', mnames=['dec','jan','feb','mar','apr','maj','jun','jul','aug','sep','okt','nov'], mo='Örebro', mt='Grannorter', mtot='Totalt', mpeak='Toppmånad', mlow='Lägst', mavg='Snitt per månad', mnote='Googles sökordsplanerare, Örebro län, december 2025 till november 2026. Hösten 2026 sökte fler än någonsin efter målare i Örebro.',\n  s4h='Det här går du miste om varje månad.',")
R("  s4h='This is what you miss every month.',", "  mh='Month by month', mp='All buyer searches combined, Örebro and the nearby towns, over the last 12 months. Hover or tap a bar to see the split.', mnames=['Dec','Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov'], mo='Örebro', mt='Nearby towns', mtot='Total', mpeak='Peak month', mlow='Lowest', mavg='Average a month', mnote='Google Keyword Planner, Örebro County, December 2025 to November 2026. Autumn 2026 saw more people than ever searching for a painter in Örebro.',\n  s4h='This is what you miss every month.',")

# chart builder
R("def page(t):", '''def chart(t):
    W, H, PL, PR, PT, PB = 760, 300, 46, 10, 26, 34
    mx = max(MALL); top = 2500 if mx <= 2500 else ((mx // 500) + 1) * 500
    cw = (W - PL - PR) / 12; bw = cw * 0.56
    y = lambda v: PT + (H - PT - PB) * (1 - v / top)
    g = ''
    for tv in range(0, top + 1, 500):
        g += f'<line x1="{PL}" x2="{W-PR}" y1="{y(tv):.1f}" y2="{y(tv):.1f}" class="gl"/><text x="{PL-8}" y="{y(tv)+4:.1f}" class="ax" text-anchor="end">{tv:,}</text>'.replace(',', '\\u00a0')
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
            bars += f'<text x="{PL+i*cw+cw/2:.1f}" y="{yy-8:.1f}" class="vl" text-anchor="middle">{v:,}</text>'.replace(',', '\\u00a0')
    avg = round(sum(MALL) / 12)
    tiles = f'<div class="mt"><div><b>{MALL[ip]:,}</b><span>{t["mpeak"]} ({t["mnames"][ip]})</span></div><div><b>{avg:,}</b><span>{t["mavg"]}</span></div><div><b>{MALL[il]:,}</b><span>{t["mlow"]} ({t["mnames"][il]})</span></div></div>'.replace(',', '\\u00a0')
    return f'<div class="mon"><h3>{t["mh"]}</h3><p>{t["mp"]}</p>{tiles}<div class="chart" data-lo="{t["mo"]}" data-lt="{t["mt"]}" data-ltot="{t["mtot"]}"><svg viewBox="0 0 {W} {H}" role="img" aria-label="{t["mh"]}">{g}{bars}</svg><div class="tip" hidden></div></div><details class="tv"><summary>{"Visa som tabell" if t["lang"]=="sv" else "Show as table"}</summary><table><thead><tr><th></th><th>{t["mo"]}</th><th>{t["mt"]}</th><th>{t["mtot"]}</th></tr></thead><tbody>' + ''.join(f'<tr><td>{t["mnames"][i]}</td><td>{MO[i]}</td><td>{MT[i]}</td><td><b>{MALL[i]}</b></td></tr>' for i in range(12)) + f'</tbody></table></details><p class="note">{t["mnote"]}</p></div>'

def page(t):''')
# insert into section 3 after the demand note
R('''<p class="note">{e(t['s3note'])}</p></div></section>''', '''<p class="note">{e(t['s3note'])}</p>{chart(t)}</div></section>''')
# tooltip js
R("var P={json.dumps(pts)};", '''document.querySelectorAll('.chart').forEach(function(c){{var tip=c.querySelector('.tip');c.querySelectorAll('.bg').forEach(function(g){{function show(){{var r=g.getBoundingClientRect(),cr=c.getBoundingClientRect();tip.innerHTML='<b>'+g.dataset.m+'</b><span>'+c.dataset.lo+': '+g.dataset.o+'</span><span>'+c.dataset.lt+': '+g.dataset.t+'</span><span class="tt">'+c.dataset.ltot+': '+g.dataset.a+'</span>';tip.hidden=false;var x=r.left-cr.left+r.width/2;tip.style.left=Math.min(Math.max(x,70),cr.width-70)+'px';c.querySelectorAll('.bg').forEach(function(o){{o.classList.toggle('dim',o!==g)}})}}function hide(){{tip.hidden=true;c.querySelectorAll('.bg').forEach(function(o){{o.classList.remove('dim')}})}}g.addEventListener('mouseenter',show);g.addEventListener('mouseleave',hide);g.addEventListener('click',show)}})}});
var P={json.dumps(pts)};''')
open(p, 'w', encoding='utf8').write(s)

c = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lm_report.css')
css = open(c, encoding='utf8').read()
css += '''
.mon{margin-top:34px;background:#fff;border-radius:14px;padding:22px 22px 18px;box-shadow:0 18px 40px -20px rgba(40,30,20,.35)}
.mon h3{font-size:clamp(22px,2.2vw,28px)}.mon>p{margin:.4rem 0 0;color:#5a5148;font-size:15.5px}
.mt{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:16px 0 8px}
.mt div{background:#f7f2ea;border-radius:10px;padding:12px 14px}.mt b{display:block;font:900 26px/1 var(--fb);color:var(--ink)}.mt span{display:block;margin-top:.3rem;font:700 14px var(--fb);color:#5a5148}
.chart{position:relative}.chart svg{width:100%;height:auto;display:block;overflow:visible}
.chart .gl{stroke:#ece5da;stroke-width:1}.chart .ax{font:600 12.5px var(--fb);fill:#7a7066}.chart .vl{font:800 13.5px var(--fb);fill:var(--ink)}
.chart .b{fill:var(--or)}.chart .b.pk{fill:var(--ord)}.chart .hit{fill:transparent;cursor:pointer}
.chart .bg{transition:opacity .2s}.chart .bg.dim{opacity:.35}
.tip{position:absolute;top:0;transform:translateX(-50%);background:var(--ink);color:#fff;border-radius:8px;padding:8px 12px;font:600 13.5px/1.4 var(--fb);pointer-events:none;box-shadow:0 10px 24px -8px rgba(0,0,0,.5);white-space:nowrap}
.tip b{display:block;font-weight:900}.tip span{display:block;color:#ddd4c7}.tip .tt{color:#fff;font-weight:800}
.tv{margin-top:10px}.tv summary{cursor:pointer;font:700 14px var(--fb);color:var(--ord)}.tv table{min-width:0;margin-top:8px;font-size:14px}.tv td,.tv th{padding:6px 10px}
@media (max-width:560px){.mt{grid-template-columns:1fr 1fr 1fr}.mt b{font-size:20px}.mon{padding:16px 14px}}
'''
open(c, 'w', encoding='utf8').write(css)
print('ok')
