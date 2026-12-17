// Google AI answers (AI Overview) + ChatGPT check for Lindhagens Maleri, Swedish searches, via DataForSEO
const fs = require('fs'), path = require('path');
const mg = require(path.join(process.env.USERPROFILE, 'ads-astra-app', 'map_grid'));
const KW = ['målare örebro', 'målerifirma örebro', 'bästa målare i örebro', 'fasadmålning örebro', 'takmålning örebro', 'tapetsering örebro', 'måla köksluckor örebro', 'målare kumla'];
const H = { Authorization: mg.authHeader(), 'Content-Type': 'application/json' };
const flat = (o) => JSON.stringify(o || '').toLowerCase();
async function serp(k) {
  const r = await fetch('https://api.dataforseo.com/v3/serp/google/organic/live/advanced', { method: 'POST', headers: H,
    body: JSON.stringify([{ keyword: k, location_coordinate: '59.2741,15.2066,12z', language_code: 'sv', device: 'mobile', depth: 20, load_async_ai_overview: true }]) });
  const d = await r.json(); const t = d.tasks && d.tasks[0];
  if (!t || t.status_code !== 20000) return { k, err: t && t.status_message, cost: 0 };
  const items = (t.result && t.result[0] && t.result[0].items) || [];
  const ai = items.find(i => i.type === 'ai_overview');
  const aiTxt = ai ? flat(ai) : '';
  const names = ['lindhagen', 'krafft', 'örebro måleri', 'orebromaleri', 'sandå', 'sanda', 'th:s', 'thsmaleri', 'zebra', 'ebl', 'mg måleri', 'maleriorebro', 'hedström', 'forsberg', 'kaefer', 'hitta', 'reco', 'offerta'];
  return { k, cost: Number(t.cost) || 0, ai: !!ai, aiNames: ai ? names.filter(n => aiTxt.includes(n)) : [], lindhagens: aiTxt.includes('lindhagen'), types: [...new Set(items.map(i => i.type))] };
}
async function gpt(q) {
  const r = await fetch('https://api.dataforseo.com/v3/ai_optimization/chat_gpt/llm_responses/live', { method: 'POST', headers: H,
    body: JSON.stringify([{ user_prompt: q, model_name: 'gpt-4o-mini', web_search: true, web_search_country_iso_code: 'SE' }]) });
  const d = await r.json(); const t = d.tasks && d.tasks[0];
  if (!t || t.status_code !== 20000) return { q, err: (t && t.status_message) || d.status_message, cost: 0 };
  const txt = flat(t.result);
  const names = ['lindhagen', 'krafft', 'örebro måleri', 'sandå', 'th:s', 'zebra', 'ebl', 'mg måleri', 'hedström', 'forsberg', 'kaefer'];
  const res = t.result && t.result[0]; let answer = '';
  try { answer = (res.items || []).map(i => (i.sections || []).map(s => s.text).join(' ') || i.text || '').join(' ').slice(0, 600); } catch (e) {}
  return { q, cost: Number(t.cost) || 0, named: names.filter(n => txt.includes(n)), lindhagens: txt.includes('lindhagen'), answer };
}
(async () => {
  const s = await Promise.all(KW.map(serp));
  const g = [];
  for (const q of ['Vilken målare ska jag anlita i Örebro?', 'Rekommendera en bra målerifirma i Örebro', 'Which painter should I hire in Örebro, Sweden?']) g.push(await gpt(q));
  const cost = [...s, ...g].reduce((a, b) => a + (b.cost || 0), 0);
  const out = { when: new Date().toISOString(), cost, serp: s, chatgpt: g };
  fs.writeFileSync(path.join(__dirname, 'ai_check.json'), JSON.stringify(out, null, 1));
  console.log('cost', cost.toFixed(4));
  s.forEach(x => console.log('SERP', x.k, x.err || '', 'AI:', x.ai, 'names:', (x.aiNames || []).join(','), 'L:', x.lindhagens));
  g.forEach(x => console.log('GPT', x.q, x.err || '', 'named:', (x.named || []).join(','), 'L:', x.lindhagens, '|', (x.answer || '').slice(0, 300)));
})();
