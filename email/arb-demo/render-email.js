// Renders the Arb Astra demo email as IG-style image sections (so phone dark modes can't recolour it).
// Usage: node render-email.js   (run with NODE_PATH pointing at a node_modules that has playwright)
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const OUT = __dirname;
const CLIENTS = [
  { key: 'bgtc', first: 'Chris', company: 'Big Green Tree Care', town: 'Bowmanville', email: 'biggreen-client@demo.arbastra.invalid', pw: 'Biggreencl-Demo-5567' },
  { key: 'treeking', first: 'Tom', company: 'Tree King', town: 'Ottawa', email: 'treeking-client@demo.arbastra.invalid', pw: 'Treekingcl-Demo-6749' },
  { key: 'allgreen', first: 'Liam', company: 'All Green Tree Care', town: 'Halifax', email: 'allgreen-client@demo.arbastra.invalid', pw: 'Allgreencl-Demo-1103' },
  { key: 'bisson', first: 'Philippe', company: 'Bisson Services', town: 'Embrun', email: 'bisson-client@demo.arbastra.invalid', pw: 'Bissonclie-Demo-1332' },
  { key: 'cbl', first: 'Joe', company: 'CBL Tree Service', town: 'Peterborough', email: 'cbl-client@demo.arbastra.invalid', pw: 'Cblclient-Demo-8665' },
  { key: 'nightingale', first: 'Steven', company: 'Nightingale Tree Service', town: 'Quispamsis', email: 'nightingale-client@demo.arbastra.invalid', pw: 'Nightingal-Demo-4956' },
];

const MARK = (s) => `<svg viewBox='0 0 32 32' style='height:${s}px;width:${s}px'><path d='M7,25L16,8L25,25' fill='none' stroke='#3fb950' stroke-width='5' stroke-linejoin='round' stroke-linecap='round'/></svg>`;
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');

function page(c) {
  return `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{width:1200px;background:#0a0f0a;font-family:'Public Sans',Inter,sans-serif;color:#f4f7f4;background:#0a0f0a}
.sec{width:1200px;padding:0 84px;background:#0d160e}
.hero{padding:84px 84px 70px;background:radial-gradient(ellipse 90% 75% at 50% 0%,#1b4224 0%,#0f2414 45%,#0d160e 100%)}
.top{display:flex;align-items:center;gap:18px;color:#a9b8ab;font-weight:700;font-size:34px;letter-spacing:.32em}
.kick{margin-top:70px;color:#6ee7a0;font-weight:800;font-size:30px;letter-spacing:.22em;text-transform:uppercase}
h1{margin-top:22px;font-size:${c.company.length > 20 ? 88 : 104}px;line-height:1.02;font-weight:900;letter-spacing:-.02em}
.g{background:linear-gradient(100deg,#b6f5cb,#3fb950 60%,#2f9a42);-webkit-background-clip:text;background-clip:text;color:transparent}
.sub{margin-top:14px;font-size:52px;font-weight:800;color:#f4f7f4}
.rule{margin-top:44px;width:160px;height:10px;border-radius:6px;background:linear-gradient(90deg,#6ee7a0,#3fb950)}
p{font-size:44px;line-height:1.5;color:#dbe5dc;font-weight:500}
.body{padding:64px 84px 20px}
.body p+p{margin-top:30px}
b{color:#fff;font-weight:800}
.card{margin:44px 84px 0;padding:46px 52px;border:3px solid rgba(63,185,80,.45);border-radius:34px;background:#122015}
.lab{color:#6ee7a0;font-weight:800;font-size:28px;letter-spacing:.2em;text-transform:uppercase;margin-bottom:26px}
ul{list-style:none}
li{display:flex;align-items:center;gap:28px;font-size:46px;font-weight:700;color:#f4f7f4;padding:16px 0}
li i{flex:0 0 58px;height:58px;border-radius:50%;background:#3fb950;color:#06140a;font-style:normal;font-weight:900;font-size:32px;display:flex;align-items:center;justify-content:center}
.ctaw{padding:60px 84px 10px;text-align:center}
.cta{display:inline-flex;align-items:center;gap:26px;background:#3fb950;color:#06140a;font-weight:900;font-size:52px;padding:40px 70px;border-radius:999px;box-shadow:0 0 60px rgba(63,185,80,.35)}
.cta span{display:inline-flex;align-items:center;justify-content:center;width:72px;height:72px;border-radius:50%;background:#06140a;color:#6ee7a0;font-size:42px}
.login .k{font-size:30px;color:#a9b8ab;font-weight:700;letter-spacing:.06em;margin-top:18px}
.login .v{font-size:44px;color:#fff;font-weight:800;word-break:break-all;line-height:1.3}
.ask{padding:66px 84px 10px}
.ask p.lead{font-size:46px;font-weight:800;color:#fff;margin-bottom:22px}
.sig{margin-top:60px;padding:56px 84px 80px;border-top:3px solid #1f3323;background:radial-gradient(ellipse 80% 90% at 0% 100%,#14301b 0%,#0d160e 70%)}
.sig .name{font-size:52px;font-weight:900;color:#fff}
.sig .role{font-size:38px;color:#a9b8ab;font-weight:600;margin-top:6px}
.sig .brand{display:flex;align-items:center;gap:18px;margin-top:40px;color:#f4f7f4;font-weight:800;font-size:40px;letter-spacing:.3em}
.sig .tag{margin-top:16px;font-size:34px;color:#a9b8ab;font-weight:600}
.sig .tag em{font-style:normal;color:#6ee7a0;font-weight:800}
</style></head><body>
<div id="s1" style="padding-bottom:44px">
  <div class="hero">
    <div class="top">${MARK(56)}<span>&Lambda;RB &Lambda;STR&Lambda;</span></div>
    <div class="kick">Your demo is ready</div>
    <h1 class="g">${esc(c.company)}</h1>
    <div class="sub">on Arb Astra</div>
    <div class="rule"></div>
  </div>
  <div class="body">
    <p>Hi ${esc(c.first)},</p>
    <p>I set up a demo of Arb Astra for ${esc(c.company)}. It is filled with a sample week of made-up customers, quotes and jobs on real <b>${esc(c.town)}</b> streets.</p>
  </div>
  <div class="card">
    <div class="lab">Try anything. Nobody gets messaged.</div>
    <ul><li><i>1</i>Add a lead</li><li><i>2</i>Send a quote</li><li><i>3</i>Book a job</li><li><i>4</i>Mark an invoice paid</li></ul>
  </div>
</div>
<div id="s2"><div class="ctaw"><span class="cta">Open your demo <span>&#8594;</span></span></div></div>
<div id="s3" style="padding-top:20px">
  <div class="card login">
    <div class="lab">Your demo login</div>
    <div class="k">EMAIL</div><div class="v">${esc(c.email)}</div>
    <div class="k">PASSWORD</div><div class="v">${esc(c.pw)}</div>
  </div>
  <div class="ask">
    <p class="lead">Then hit reply and tell me:</p>
    <ul><li><i>1</i>What would you use every day?</li><li><i>2</i>What is missing or confusing?</li><li><i>3</i>What would stop you from switching?</li></ul>
    <p style="margin-top:26px">A few lines is plenty.</p>
  </div>
  <div class="sig">
    <div class="name">Luke Ahern</div>
    <div class="role">Founder &middot; 873-660-0174</div>
    <div class="brand">${MARK(52)}<span>&Lambda;RB &Lambda;STR&Lambda;</span></div>
    <div class="tag">The CRM built for tree companies &middot; <em>arbastra.com</em></div>
  </div>
</div>
</body></html>`;
}

(async () => {
  const browser = await chromium.launch();
  const pg = await browser.newPage({ viewport: { width: 1200, height: 900 }, deviceScaleFactor: 1 });
  for (const c of CLIENTS) {
    await pg.setContent(page(c), { waitUntil: 'networkidle' });
    await pg.evaluate(() => document.fonts.ready);
    for (const s of ['s1', 's2', 's3']) {
      const el = await pg.$('#' + s);
      await el.screenshot({ path: path.join(OUT, `${c.key}-${s}.jpg`), type: 'jpeg', quality: 84 });
    }
    console.log('rendered', c.key);
  }
  await browser.close();
})();
