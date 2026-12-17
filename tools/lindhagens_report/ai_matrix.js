// AI matrix: does each AI name Lindhagens? 4 Swedish buyer questions x 5 engines, via DataForSEO
const fs = require('fs'), path = require('path');
const mg = require(path.join(process.env.USERPROFILE, 'ads-astra-app', 'map_grid'));
const H = { Authorization: mg.authHeader(), 'Content-Type': 'application/json' };
const Q = [['målare i Örebro', 'målare örebro'], ['fasadmålning i Örebro', 'fasadmålning örebro'], ['takmålning i Örebro', 'takmålning örebro'], ['tapetsering i Örebro', 'tapetsering örebro']];
const prompt = s => `Vilket företag är bäst för ${s}? Ge mig några namn att ringa.`;
const NAMES = ['lindhagen', 'krafft', 'örebro måleri', 'sandå', 'th:s', 'zebra', 'ebl', 'mg måleri', 'hedström', 'forsberg', 'kaefer'];
const low = o => JSON.stringify(o || '').toLowerCase();
async function post(url, body) { const r = await fetch(url, { method: 'POST', headers: H, body: JSON.stringify([body]) }); const d = await r.json(); const t = d.tasks && d.tasks[0]; if (!t || t.status_code !== 20000) throw new Error((t && t.status_message) || d.status_message || r.status); return t; }
async function llm(engine, model, q) {
  const t = await post(`https://api.dataforseo.com/v3/ai_optimization/${engine}/llm_responses/live`, { user_prompt: prompt(q), model_name: model, web_search: true, web_search_country_iso_code: 'SE' });
  const txt = low(t.result); return { cost: +t.cost || 0, L: txt.includes('lindhagen'), named: NAMES.filter(n => txt.includes(n)) };
}
async function aimode(k) {
  const t = await post('https://api.dataforseo.com/v3/serp/google/ai_mode/live/advanced', { keyword: prompt(k), location_coordinate: '59.2741,15.2066,12z', language_code: 'sv' });
  const txt = low(t.result); return { cost: +t.cost || 0, L: txt.includes('lindhagen'), named: NAMES.filter(n => txt.includes(n)) };
}
async function overview(k) {
  const t = await post('https://api.dataforseo.com/v3/serp/google/organic/live/advanced', { keyword: k, location_coordinate: '59.2741,15.2066,12z', language_code: 'sv', device: 'mobile', depth: 10, load_async_ai_overview: true });
  const items = (t.result && t.result[0] && t.result[0].items) || []; const ai = items.find(i => i.type === 'ai_overview');
  if (!ai) return { cost: +t.cost || 0, none: true }; const txt = low(ai); return { cost: +t.cost || 0, L: txt.includes('lindhagen'), named: NAMES.filter(n => txt.includes(n)) };
}
const ENG = [['ChatGPT', q => llm('chat_gpt', 'gpt-4o-mini', q[0])], ['Gemini', q => llm('gemini', 'gemini-2.5-flash', q[0])], ['Perplexity', q => llm('perplexity', 'sonar', q[0])], ['Google AI Mode', q => aimode(q[0])], ['Google AI Overview', q => overview(q[1])]];
(async () => {
  const rows = []; let cost = 0;
  for (const q of Q) {
    const cells = await Promise.all(ENG.map(async ([n, f]) => { try { const a = await f(q); const b = n === 'Google AI Overview' ? null : await f(q).catch(() => null); cost += (a.cost || 0) + ((b && b.cost) || 0); return { engine: n, a, b }; } catch (e) { return { engine: n, err: String(e.message || e) }; } }));
    rows.push({ query: q[0], cells });
  }
  fs.writeFileSync(path.join(__dirname, 'ai_matrix.json'), JSON.stringify({ when: new Date().toISOString(), cost, rows }, null, 1));
  console.log('cost', cost.toFixed(3));
  rows.forEach(r => console.log(r.query, '|', r.cells.map(c => c.engine + ':' + (c.err ? 'ERR ' + c.err.slice(0, 40) : c.a.none ? 'none' : ((c.a.L ? 1 : 0) + (c.b && c.b.L ? 1 : 0)) + ' [' + c.a.named.join(',') + ']')).join(' ; ')));
})();
