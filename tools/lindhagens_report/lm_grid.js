// 7x7 DataForSEO Maps grid for Lindhagens Maleri, Orebro (Swedish results)
const fs = require('fs');
const path = require('path');
process.chdir(path.join(process.env.USERPROFILE, 'ads-astra-app'));
const mg = require(path.join(process.env.USERPROFILE, 'ads-astra-app', 'map_grid'));
const C = { lat: 59.2741, lng: 15.2066 };
const N = 7, STEP_KM = 1.4, ZOOM = 14;
const KW = process.argv[2] || 'målare';
const dLat = STEP_KM / 111.32, dLng = STEP_KM / (111.32 * Math.cos(C.lat * Math.PI / 180));
const pts = [];
for (let r = 0; r < N; r++) for (let c = 0; c < N; c++) pts.push({ r, c, lat: +(C.lat + (3 - r) * dLat).toFixed(5), lng: +(C.lng + (c - 3) * dLng).toFixed(5) });
async function one(p) {
  const res = await fetch('https://api.dataforseo.com/v3/serp/google/maps/live/advanced', {
    method: 'POST', headers: { Authorization: mg.authHeader(), 'Content-Type': 'application/json' },
    body: JSON.stringify([{ keyword: KW, location_coordinate: `${p.lat},${p.lng},${ZOOM}z`, language_code: 'sv', depth: 20 }]),
  });
  const d = await res.json();
  const t = d.tasks && d.tasks[0];
  if (!t || t.status_code !== 20000) return { ...p, err: (t && t.status_message) || 'fail', cost: 0 };
  const items = ((t.result && t.result[0] && t.result[0].items) || []).filter(i => i.type === 'maps_search');
  const idx = items.findIndex(i => /lindhagen/i.test(i.title || ''));
  return { ...p, rank: idx >= 0 ? idx + 1 : null, top: items.slice(0, 3).map(i => ({ t: i.title, r: i.rating && i.rating.value, n: i.rating && i.rating.votes_count })), cost: Number(t.cost) || 0 };
}
(async () => {
  const out = [];
  for (let i = 0; i < pts.length; i += 7) out.push(...await Promise.all(pts.slice(i, i + 7).map(one)));
  const cost = out.reduce((a, b) => a + b.cost, 0);
  const ranks = out.map(o => o.rank);
  const found = ranks.filter(r => r != null);
  const top3 = found.filter(r => r <= 3).length;
  const freq = {};
  out.forEach(o => (o.top || []).forEach(x => { freq[x.t] = (freq[x.t] || 0) + 1; }));
  const summary = { kw: KW, cost: +cost.toFixed(4), points: out.length, found: found.length, top3, avg: found.length ? +(found.reduce((a, b) => a + b, 0) / found.length).toFixed(1) : null, best: found.length ? Math.min(...found) : null, competitorsTop3: Object.entries(freq).sort((a, b) => b[1] - a[1]).slice(0, 6) };
  const file = path.join(process.env.USERPROFILE, 'Downloads', 'lindhagens-media', `grid-${KW.replace(/\s+/g, '-')}.json`);
  fs.writeFileSync(file, JSON.stringify({ summary, points: out }, null, 1));
  console.log(JSON.stringify(summary));
  for (let r = 0; r < N; r++) console.log(out.filter(o => o.r === r).map(o => o.err ? ' E' : (o.rank == null ? ' -' : String(o.rank).padStart(2))).join(' '));
})();
