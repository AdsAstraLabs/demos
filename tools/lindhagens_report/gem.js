const fs=require('fs'),path=require('path');const mg=require(path.join(process.env.USERPROFILE,'ads-astra-app','map_grid'));
const H={Authorization:mg.authHeader(),'Content-Type':'application/json'};
const NAMES=['lindhagen','krafft','örebro måleri','sandå','th:s','zebra','ebl','mg måleri','hedström','forsberg','kaefer'];
const Q=['målare i Örebro','fasadmålning i Örebro','takmålning i Örebro','tapetsering i Örebro'];
async function ask(q){const r=await fetch('https://api.dataforseo.com/v3/ai_optimization/gemini/llm_responses/live',{method:'POST',headers:H,body:JSON.stringify([{user_prompt:`Vilket företag är bäst för ${q}? Ge mig några namn att ringa.`,model_name:'gemini-3.8-flash',web_search:true}])});const d=await r.json();const t=d.tasks&&d.tasks[0];if(!t||t.status_code!==20000)throw new Error((t&&t.status_message)||'fail');const x=JSON.stringify(t.result).toLowerCase();return{cost:+t.cost||0,L:x.includes('lindhagen'),named:NAMES.filter(n=>x.includes(n))};}
(async()=>{const f=path.join(__dirname,'ai_matrix.json');const m=JSON.parse(fs.readFileSync(f,'utf8'));let c=0;
for(const row of m.rows){const cell=row.cells.find(x=>x.engine==='Gemini');try{const a=await ask(row.query.replace(/ i Örebro$/,' i Örebro'));const b=await ask(row.query).catch(()=>null);c+=a.cost+((b&&b.cost)||0);Object.assign(cell,{a,b,err:undefined});console.log(row.query,(a.L?1:0)+(b&&b.L?1:0),a.named.join(','));}catch(e){console.log(row.query,'ERR',e.message)}}
m.cost+=c;fs.writeFileSync(f,JSON.stringify(m,null,1));console.log('gemini cost',c.toFixed(3));})();
