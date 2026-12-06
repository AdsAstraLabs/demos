(function(){
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const phone=()=>innerWidth<=700;
const SUB=document.body.classList.contains('sub');const BASE=document.body.dataset.base||'';

/* ranger tabs: arched scroll kickers */
let tabN=0;
$$('.rtab').forEach(el=>{
  const t=el.dataset.t||el.textContent.trim();const fs=22;const W=+el.dataset.w||Math.round(t.length*fs*.62+70);const s=Math.max(12,W*.075);const T=34;
  const R=(W*W/4+s*s)/(2*s);const id='tp'+(tabN++);
  el.innerHTML=`<svg viewBox="-2 -2 ${W+4} ${s+T+4}" width="${W+4}" aria-label="${t}" role="img"><path class="band" d="M0,${s} A${R},${R} 0 0 1 ${W},${s} L${W},${s+T} A${R},${R} 0 0 0 0,${s+T} Z"/><path id="${id}" d="M0,${s+T/2+7} A${R},${R} 0 0 1 ${W},${s+T/2+7}" fill="none"/><text font-size="${fs}"><textPath href="#${id}" startOffset="50%" text-anchor="middle">${t}</textPath></text></svg>`;
});

/* header */
const hdr=$('#hdr'),mbar=$('#mbar');
const onScroll=()=>{const y=scrollY;mbar.classList.toggle('show',y>innerHeight*.7);if(!window.__fly)hdr.classList.toggle('solid',SUB||y>40)};
addEventListener('scroll',onScroll,{passive:true});onScroll();

/* logo flight: hero lockup glides into the header */
(function(){
  const lock=$('.hero .lockup'),slot=$('#slot');if(!lock||!slot)return;
  const fly=lock.cloneNode(true);fly.classList.add('fly');fly.removeAttribute('aria-label');fly.setAttribute('aria-hidden','true');
  document.body.appendChild(fly);lock.style.visibility='hidden';window.__fly=1;
  fly.addEventListener('click',()=>scrollTo({top:0,behavior:RM?'auto':'smooth'}));
  const L={};const ease=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;
  const measure=()=>{fly.style.transform='none';const r=lock.getBoundingClientRect();L.x=r.left;L.y=r.top+scrollY;L.w=r.width;
    const mk=fly.querySelector('.mark').offsetHeight/1.32;const sh=phone()?34:46;L.s=sh/mk;slot.style.width=Math.round(L.w*L.s)+'px';
    const sr=slot.getBoundingClientRect();L.ex=sr.left;L.ey=sr.top+(sh-mk*L.s)/2;L.D=Math.max(180,L.y*0.9);tick()};
  const tick=()=>{const y=scrollY;const p=Math.min(1,Math.max(0,y/L.D));const e=ease(p);
    const sy=L.y-y;const x=L.x+(L.ex-L.x)*e,yy=sy+(L.ey-sy)*e,sc=1+(L.s-1)*e;
    fly.style.transform='translate3d('+x.toFixed(1)+'px,'+yy.toFixed(1)+'px,0) scale('+sc.toFixed(4)+')';fly.style.setProperty('--p',p.toFixed(3));
    hdr.classList.toggle('solid',p>.5)};
  addEventListener('scroll',()=>requestAnimationFrame(tick),{passive:true});
  addEventListener('resize',measure);
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(measure);
  measure();
})();
/* subtle parallax */
const PX=$$('[data-par]');
if(!RM&&PX.length){const pt=()=>{const h=innerHeight;PX.forEach(el=>{const r=el.getBoundingClientRect();if(r.bottom<0||r.top>h)return;const c=(r.top+r.height/2-h/2)/h;el.style.transform='translateY('+(c*(+el.dataset.par)).toFixed(1)+'px)'})};addEventListener('scroll',()=>requestAnimationFrame(pt),{passive:true});pt()}


/* CTA aliveness: only one primary call button animates at a time */
$$('.btn-call').forEach(b=>{const r=document.createElement('i');r.className='pr';r.setAttribute('aria-hidden','true');b.prepend(r)});
$$('.btn-est').forEach(b=>{if(!b.querySelector('.na'))b.insertAdjacentHTML('beforeend','<svg class="na" aria-hidden="true"><use href="#arrow"/></svg>')});
if(!RM){const calls=$$('.btn-call');const vis=new Set();const pick=()=>{calls.forEach(c=>c.classList.remove('alive'));const mb=$('#mbar');if(mb&&getComputedStyle(mb).display!=='none'&&mb.classList.contains('show')){mb.querySelector('.btn-call').classList.add('alive');return}const v=calls.filter(c=>vis.has(c)&&!c.closest('.mbar')&&!c.closest('.hdr'));if(v.length)v[0].classList.add('alive');else{const h=$('.hdr .btn-call');h&&h.classList.add('alive')}};
const cio=new IntersectionObserver(es=>{es.forEach(e=>e.isIntersecting?vis.add(e.target):vis.delete(e.target));pick()},{threshold:.6});calls.forEach(c=>cio.observe(c));addEventListener('scroll',()=>{clearTimeout(window.__pk);window.__pk=setTimeout(pick,150)},{passive:true})}

/* hero stills: slow crossfade, no zoom */
(function(){const v=document.querySelector('.hvid');if(!v)return;if(RM){v.remove();return}const go=()=>{v.addEventListener('playing',()=>{v.classList.add('on');document.querySelector('.hshow').classList.add('vid')},{once:true});v.preload='auto';v.load();v.play().catch(()=>{})};const c=navigator.connection||{};if(c.saveData||/(^|-)2g|3g/.test(c.effectiveType||''))return;
let st=0;const once=()=>{if(st)return;st=1;go()};
['pointerdown','keydown','touchstart','scroll'].forEach(e=>addEventListener(e,once,{once:true,passive:true}));
const idle=window.requestIdleCallback||(f=>setTimeout(f,200));
const arm=()=>idle(()=>setTimeout(once,2500),{timeout:3000});
if(document.readyState==='complete')arm();else addEventListener('load',arm,{once:true})})();
(function(){const ps=$$('.hshow picture');if(RM||ps.length<2)return;
/* later stills load after the page has loaded, so they never compete with the first (LCP) photo */
const hyd=p=>{p.querySelectorAll('[data-srcset]').forEach(x=>{x.srcset=x.dataset.srcset;x.removeAttribute('data-srcset')});const im=p.querySelector('img[data-src]');if(im){im.src=im.dataset.src;im.removeAttribute('data-src')}};
const all=()=>ps.forEach(hyd);const idle=window.requestIdleCallback||(f=>setTimeout(f,300));
if(document.readyState==='complete')idle(all,{timeout:2500});else addEventListener('load',()=>idle(all,{timeout:2500}),{once:true});
let i=0;setInterval(()=>{const n=(i+1)%ps.length;hyd(ps[n]);const im=ps[n].querySelector('img');const sw=()=>{ps[i].classList.remove('on');i=n;ps[i].classList.add('on')};im.complete&&im.naturalWidth>1?sw():im.addEventListener('load',sw,{once:true})},6000)})();

/* credentials marquee: duplicate for loop */


/* reviews */
const GR={"count": 123, "rating": 5, "checkedOn": "2026-12-05", "source": "Hand-pulled verbatim from the Ranger Tree Care LLC Google Business Profile (cid 14013472372393034137). Same shape as tree-king src/data/google-reviews.json so it can be wired to the daily feed later. 'age' is Google's relative label on checkedOn; 'date' is left null because Google only shows relative ages.", "reviews": [{"id": "ja", "name": "J A.", "stars": 5, "date": null, "age": "a month ago", "text": "Adam at Ranger Tree Care treated this like a deliberate operation, not a routine work order.\nThe mission was three very large pines plus about ten other trees, all in a tight AO near the house. From the initial recon to final site clearance, the crew stayed locked in. They hit the ground on time, conducted a proper site survey, briefed the plan of attack, and executed with precision. PPE was squared away, the drop zones were controlled, and comms between the crew were tight. All three pines came down on target, and the remaining trees were cleared without collateral damage. Stumps were ground below grade, debris was policed up, and the AO was left cleaner than they found it.\nNo mission creep, no half measures, no after-action excuses. Disciplined, professional, and mission complete. If you need large tree removal and a full tree-clearing package handled by a crew that operates with Ranger standards, this is the call.\nFive stars. Would task them again without hesitation. Rangers Lead The Way in tree care."}, {"id": "liz", "name": "Liz S.", "stars": 5, "date": null, "age": "a month ago", "text": "We spoke with and received estimates from four different tree companies before choosing Ranger Tree Care, and we’re very glad we went with them. They were not the least expensive and not the most expensive, but they were absolutely the company we trusted the most.\nThis was a complicated job that affected three neighboring homes, and Ranger was respectful of everyone involved from start to finish. Stephanie was straightforward, responsive and incredibly patient with all of our questions. I tend to be very cautious with this kind of work, especially when large trees, multiple properties and liability are involved, and she never made me feel like I was being a nuisance.\nThe crew was just as impressive on the day of the job. They were professional, respectful of all three homes, and extremely accommodating. In fact, we all liked them so much that each household ended up asking for additional work here and there while they were on site, and they handled every request without a problem.\nTheir climber was amazing to watch. The level of skill and control he had working high in the tree was genuinely impressive.\nWhen you’re dealing with large trees close to homes and neighboring properties, trust, communication and professionalism matter just as much as price. Ranger Tree Care gave us the greatest confidence of all four companies we vetted, and we would absolutely recommend them."}, {"id": "deborah", "name": "Deborah D.", "stars": 5, "date": null, "age": "3 weeks ago", "text": "Ranger Tree Care removed a tree and ground out the stump at my Melbourne Beach property, and they handled everything professionally from start to finish. They were quick to respond, communicated clearly throughout the process, kept their pricing fair, and left the site spotless when they were done. The crew was friendly and careful with their work, showed up on time, and did quality work I'm completely satisfied with."}, {"id": "connie", "name": "Connie H.", "stars": 5, "date": null, "age": "4 weeks ago", "text": "We used Ranger today. They were absolutely amazing with our 5 massive oak trees. They love trees as much as we love our trees. Super professional and so good at what they do. Thank you for taking care of our trees quickly and the clean up was superb. They are now our Tree company!!!! Thank you again- Connie"}, {"id": "dwight", "name": "Dwight L.", "stars": 5, "date": null, "age": "a month ago", "text": "Really good experience with Ranger. As a veteran, their veteran status is what attracted me. Sales team didn't use any pressure tactics. Extremely professional. I had two trees trimmed and one removed. Work was efficient and well done. Displayed great integrity. Highly recommend!"}, {"id": "melissa", "name": "Melissa T.", "stars": 5, "date": null, "age": "3 months ago", "text": "Thank goodness for Ranger Tree Care! They were very professional and did an excellent job removing our poinciana tree from a tight spot. They were great to work with every step of the way–from answering the phone, having an estimator quickly to the house and getting a fast estimate, and finally to the whole crew showing up on time and working hard in very hot weather! Thanks again. I highly recommend Ranger Tree Care."}, {"id": "bill", "name": "Bill C.", "stars": 5, "date": null, "age": "3 months ago", "text": "Fantastic experience from start to finish! Ranger Tree Care was exceptionally professional, prompt, and easy to work with. They arrived on time (even a few minutes early) and handled the job with great efficiency and care. From my initial call to the completed service, the entire process took only 5 days. Their clean-up was thorough, and the crew went above and beyond. I couldn't be happier with the results and will definitely use them again for any future tree service needs. Highly recommended!"}, {"id": "kram", "name": "Kram R.", "stars": 5, "date": null, "age": "5 months ago", "text": "This is by far the premium tree service for this area of Brevard county. This team is incredibly professional and friendly. The price was also unbeatable. Use Ranger, you will be glad you did!"}, {"id": "greg", "name": "Greg H.", "stars": 5, "date": null, "age": "7 months ago", "text": "They can adapt and over come the challenges.\nProfessional crew. Excellent job and clean up.\nI would highly recommend this outstanding Ranger Tree care. LLC. \"Hooya!\""}, {"id": "karyl", "name": "Karyl D.", "stars": 5, "date": null, "age": "10 months ago", "text": "No need for second bids!\nRanger tree service led by Adam and Stephanie, provided excellent service, competitive rates, and the entire crew was an absolute pleasure to work with!\nDue to Brevard County permitting process, we had to delay Ranger Tree multiple times over an eight month period. Not only did they honor the original price, they were extremely accommodating and super friendly every time I called to change the schedule. Once on site, It was quite an interesting process, watching them clear our lot of over 60 trees in less than two days! They were personable, professional, and extremely experienced!\nAnd the best part of it all is that we loved working with a veteran owned company🇺🇸"}]};
const AVC=['#0f8a73','#b0255c','#c2611d','#2d5fa8','#7a4f9c','#5a5f1a','#4b6b2a','#1f6f8b','#8a3b2e','#2e3a22'];
const esc=t=>t.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const gstar='<svg><use href="#star"/></svg>'.repeat(5);
const HL={liz:"four different tree companies",deborah:"handled everything professionally",connie:"absolutely amazing",dwight:"their veteran status is what attracted me",melissa:"very professional",bill:"exceptionally professional",kram:"the premium tree service",greg:"adapt and over come",karyl:"honor the original price"};
const hl=(id,t)=>{const k=HL[id];return k&&t.includes(k)?t.replace(k,'<mark class="rhl">'+k+'</mark>'):t};
const gcard=(r,i)=>'<article class="r3c"><div class="r3s"><span class="gcirc sm"><svg><use href="#G"/></svg></span><span class="stars gold">'+gstar+'</span></div><p class="tx">'+hl(r.id,esc(r.text).replace(/\n/g,' '))+'</p><button type="button" class="more" hidden>Read more</button><p class="r3n"><b>'+esc(r.name)+'</b><em>Google review · '+r.age+'</em></p></article>';
if($('#greviews')){$('#greviews').innerHTML=['liz','dwight','bill','deborah','melissa','connie'].map(id=>GR.reviews.find(r=>r.id===id)).filter(Boolean).map(gcard).join('');
const fitMore=()=>$$('#greviews .r3c').forEach(c=>{const t=c.querySelector('.tx'),m=c.querySelector('.more');if(c.classList.contains('open'))return;m.hidden=!(t.scrollHeight>t.clientHeight+2)});
fitMore();addEventListener('resize',fitMore);if(document.fonts)document.fonts.ready.then(fitMore);

/* review highlighter draws in when the reviews come into view */
(function(){const g=document.getElementById('greviews');if(!g)return;if(RM){g.classList.add('hl-on');return}const o=new IntersectionObserver(es=>{if(es[0].isIntersecting){g.classList.add('hl-on');o.disconnect()}},{threshold:.2});o.observe(g)})();
$('#greviews').addEventListener('click',e=>{const m=e.target.closest('.more');if(!m)return;const c=m.closest('.r3c');c.classList.toggle('open');m.textContent=c.classList.contains('open')?'Show less':'Read more'});}

/* gallery strip */
const G=[["crane-tree-removal-brevard","Crane removal in a Brevard back yard"],["climber-rigging-melbourne","Climber rigging a limb in Melbourne"],["ranger-dump-trailer-brevard","Ranger Tree Care dump trailer loaded with brush"],["grapple-saw-over-oak-melbourne","Grapple saw working over an oak in Melbourne"],["storm-limb-cutting-melbourne","Crew cutting storm-damaged limbs"],["land-clearing-logs-brevard","Loader moving logs on a land clearing job"],["climber-high-in-live-oak-pensacola","Climber high in a live oak"],["chainsaw-crew-melbourne","Ranger crew member with a chainsaw"],["palm-removal-climber-satellite-beach","Climber removing a palm in Satellite Beach"],["crane-and-loader-storm-job-brevard","Crane and loader on a storm job"],["ranger-crew-saws-brevard","Ranger crew with their saws"]];
const st=$('#strip');if(st){const imgs=G.map(g=>`<img class="ch" src="${BASE}img/${g[0]}-800.webp" alt="${g[1]}" loading="lazy" height="300">`).join('');st.innerHTML=imgs+imgs;}

/* reveals */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('vis');io.unobserve(e.target)}}),{rootMargin:'0px 0px 45% 0px',threshold:0});
$$('.rv').forEach((el,i)=>{el.style.transitionDelay=((i%4)*.08)+'s';io.observe(el)});
const wo=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){[...e.target.querySelectorAll('.wipe')].forEach((w,i)=>{w.style.transitionDelay=(i*.09)+'s';w.classList.add('vis')});wo.unobserve(e.target)}}),{threshold:.05});
$$('.mosaic').forEach(m=>wo.observe(m));

/* counters */
const co=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;co.unobserve(e.target);const el=e.target,n=+el.dataset.count;if(RM)return;const t0=performance.now(),d=1400;const f=t=>{const p=Math.min(1,(t-t0)/d);el.textContent=Math.round(n*(1-Math.pow(1-p,3)));if(p<1)requestAnimationFrame(f)};el.textContent='0';requestAnimationFrame(f)}),{threshold:.6});
$$('[data-count]').forEach(el=>co.observe(el));

/* in-view video */
const gv=$('#gsVid');if(gv){if(gv.dataset.poster){const po=new IntersectionObserver(es=>{if(es[0].isIntersecting){gv.poster=gv.dataset.poster;po.disconnect()}},{rootMargin:'600px'});po.observe(gv)}
const vo=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){if(!gv.src)gv.src='media/grapple-saw-palm-oak-removal-brevard.mp4';if(!RM)gv.play().catch(()=>{})}else gv.pause()}),{threshold:.3});vo.observe(gv);}

/* SIGNATURE: the rappel */
if($('#mission')){const sec=$('#mission'),rope=$('#rope'),cl=$('#climber'),done=$('#ropeDone'),steps=$$('#steps .step');
const NAMES=['Recon','Brief','Execute','Police the area'];const CPF=[0.1,0.32,0.54,0.76];
let cps=[];
const build=()=>{cps.forEach(c=>c.remove());cps=[];const rh=rope.offsetHeight;
  CPF.forEach((f,i)=>{const c=document.createElement('div');c.className='cp';c.style.top=(rope.offsetTop+rh*f)+'px';c.innerHTML=`<span class="mono">${String(i+1).padStart(2,'0')} ${NAMES[i]}</span>`;rope.parentNode.appendChild(c);cps.push(c)})};

/* typewriter for the opened mission step */
const typeStep=st=>{const p=st&&st.querySelector('p');if(!p)return;
  if(!p.dataset.full){p.dataset.full=p.textContent.trim();p.textContent='';const g=document.createElement('span');g.className='tw-ghost';g.textContent=p.dataset.full;const t=document.createElement('span');t.className='tw-typed';t.setAttribute('aria-hidden','true');p.append(g,t)}
  const t=p.querySelector('.tw-typed'),full=p.dataset.full;clearInterval(p._iv);let i=0;t.textContent='';t.classList.add('typing');
  p._iv=setInterval(()=>{i+=1;t.textContent=full.slice(0,i);if(i>=full.length){clearInterval(p._iv);setTimeout(()=>t.classList.remove('typing'),900)}},13)};
let last=-1;
const tick=()=>{
  if(RM)return;
  const r=sec.getBoundingClientRect();const total=sec.offsetHeight-innerHeight;let p=Math.min(1,Math.max(0,-r.top/total));
  const rh=rope.offsetHeight;const ch=cl.offsetHeight;const y=rope.offsetTop+rh*(0.04+p*0.72)-ch*0.3;
  cl.style.transform=`translate(-36%,${y}px)`;done.style.height=Math.max(0,(y-rope.offsetTop)+ch*.05)+'px';
  const pos=0.04+p*0.72;let idx=0;CPF.forEach((f,i)=>{if(pos>=f-0.01)idx=i});
  cps.forEach((c,i)=>c.classList.toggle('on',pos>=CPF[i]-0.01));
  if(idx!==last){last=idx;$$('.mbg img').forEach((m,i)=>m.classList.toggle('on',i===idx));steps.forEach((s,i)=>s.classList.toggle('on',i===idx));typeStep(steps[idx]);$('#phase').textContent='0'+(idx+1);$('#status').textContent=idx===3?'Mission complete':NAMES[idx]}
};
if(!RM){build();addEventListener('resize',()=>{build();tick()});addEventListener('scroll',()=>requestAnimationFrame(tick),{passive:true});tick()}
else steps.forEach(s=>s.classList.add('on'));}

/* form (demo) */
if($('#estForm'))$('#estForm').addEventListener('submit',e=>{e.preventDefault();const f=e.target;if(!f.first.value||!f.phone.value){(f.first.value?f.phone:f.first).focus();return}$('#ok').style.display='block';$('#ok').scrollIntoView({behavior:'smooth',block:'nearest'})});


/* other demo forms */
$$('form[data-demo]').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();const req=[...f.querySelectorAll('[required]')].find(x=>!x.value.trim());if(req){req.focus();return}const ok=f.querySelector('.form-ok');if(ok){ok.hidden=false;ok.scrollIntoView({behavior:RM?'auto':'smooth',block:'nearest'})}}));

/* card tilt */
if(!RM&&matchMedia('(hover:hover)').matches){$$('.tilt').forEach(el=>{el.addEventListener('mousemove',e=>{const r=el.getBoundingClientRect();const x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;el.style.setProperty('--ry',(x*5).toFixed(2)+'deg');el.style.setProperty('--rx',(-y*5).toFixed(2)+'deg')});el.addEventListener('mouseleave',()=>{el.style.setProperty('--ry','0deg');el.style.setProperty('--rx','0deg')})})}

/* footer column reveal */
(function(){const g=document.querySelector('.ft-grid');if(!g)return;const o=new IntersectionObserver(es=>{if(es[0].isIntersecting){[...g.children].forEach(c=>c.classList.add('vis'));o.disconnect()}},{rootMargin:'0px 0px 10% 0px'});o.observe(g)})();

/* alert bar */
(function(){const ab=$('#abar');if(!ab)return;let off=false;try{off=localStorage.getItem('rtc_alert_off')==='1'}catch(e){}
const set=v=>{document.documentElement.style.setProperty('--ab',v?ab.offsetHeight+'px':'0px');ab.hidden=!v;dispatchEvent(new Event('resize'))};
set(!off);ab.querySelector('.ab-x').addEventListener('click',()=>{try{localStorage.setItem('rtc_alert_off','1')}catch(e){}set(false)})})();
/* FAQ accordion */
$$('.fq-q').forEach(b=>b.addEventListener('click',()=>{const a=b.nextElementSibling,open=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',String(!open));if(open){a.style.height=a.scrollHeight+'px';requestAnimationFrame(()=>{a.style.height='0px'});setTimeout(()=>{a.hidden=true;a.style.height=''},RM?0:320)}else{a.hidden=false;const h=a.scrollHeight;a.style.height='0px';requestAnimationFrame(()=>{a.style.height=h+'px'});setTimeout(()=>{a.style.height=''},RM?0:320)}}));

/* service title lines: draw once on scroll-in (stagger); on hover devices retract after */
(function(){const cards=$$('.svc');const hov=matchMedia('(hover:hover)').matches;const o=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;o.unobserve(e.target);const i=cards.indexOf(e.target)%3;setTimeout(()=>{e.target.classList.add('lit');if(hov)setTimeout(()=>e.target.classList.remove('lit'),1400)},i*140)}),{threshold:.55});cards.forEach(c=>o.observe(c))})();
/* review headline brush: reveal with heading */
(function(){const b=$('.brush');if(!b)return;const o=new IntersectionObserver(es=>{if(es[0].isIntersecting){b.classList.add('vis');o.disconnect()}},{threshold:.6});o.observe(b)})();
/* map */
const TOWNS=[
 ["Brevard County",[["Melbourne",28.0836,-80.6081,1],["West Melbourne",28.0717,-80.6534],["Palm Bay",28.0345,-80.5887],["Malabar",28.0036,-80.5656],["Grant-Valkaria",27.9395,-80.5612],["Micco",27.8806,-80.5003],["Barefoot Bay",27.8925,-80.5203],["Indialantic",28.0897,-80.5656],["Melbourne Beach",28.0681,-80.5603],["Indian Harbour Beach",28.1489,-80.5884],["Satellite Beach",28.1761,-80.5901],["Cocoa Beach",28.32,-80.6076],["Cape Canaveral",28.4058,-80.6048],["Palm Shores",28.1956,-80.6639],["Suntree",28.234,-80.693],["Viera",28.2486,-80.7337],["Rockledge",28.3505,-80.7253],["Cocoa",28.3861,-80.742],["Merritt Island",28.3581,-80.6823],["Port St. John",28.4769,-80.7884],["Titusville",28.6122,-80.8076],["Mims",28.665,-80.8448]]],
 ["Greater Orlando",[["Orlando",28.5383,-81.3792],["Winter Park",28.5999,-81.3392],["Maitland",28.6278,-81.3631],["Oviedo",28.67,-81.2081],["Sanford",28.8001,-81.2731],["Lake Nona",28.395,-81.26],["Dr. Phillips",28.4497,-81.4923],["Windermere",28.4956,-81.5348],["Kissimmee",28.292,-81.4076],["Celebration",28.3189,-81.5412],["Ocoee",28.5692,-81.544],["Apopka",28.6934,-81.5322],["College Park",28.57,-81.394],["Baldwin Park",28.565,-81.329],["Thornton Park",28.542,-81.365],["Bay Hill",28.463,-81.51]]]
];
if($('#map')){TOWNS.forEach((g,gi)=>{$('#towns'+gi).innerHTML=g[1].map(t=>'<button type="button" data-t="'+t[0]+'" data-g="'+gi+'">'+t[0]+'</button>').join('')});
const hull=pts=>{pts=pts.slice().sort((a,b)=>a[0]-b[0]||a[1]-b[1]);const cr=(o,a,b)=>(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]);const lo=[],up=[];
  for(const p of pts){while(lo.length>=2&&cr(lo[lo.length-2],lo[lo.length-1],p)<=0)lo.pop();lo.push(p)}
  for(const p of pts.slice().reverse()){while(up.length>=2&&cr(up[up.length-2],up[up.length-1],p)<=0)up.pop();up.push(p)}
  return lo.slice(0,-1).concat(up.slice(0,-1))};
const buf=(ts,r)=>{const out=[];ts.forEach(t=>{for(let i=0;i<16;i++){const a=i/16*Math.PI*2;out.push([t[1]+r*Math.sin(a),t[2]+r*Math.cos(a)/Math.cos(t[1]*Math.PI/180)])}});return hull(out)};
const initMap=()=>{if(!document.getElementById('lfcss')){const l=document.createElement('link');l.id='lfcss';l.rel='stylesheet';l.href='https://unpkg.com/leaflet@1.9.4/dist/leaflet.css';document.head.appendChild(l)}if(!window.L){if(!document.getElementById('lfjs')){const sc=document.createElement('script');sc.id='lfjs';sc.src='https://unpkg.com/leaflet@1.9.4/dist/leaflet.js';sc.crossOrigin='';sc.onload=initMap;document.head.appendChild(sc)}return}
  const m=L.map('map',{scrollWheelZoom:false,zoomControl:true,attributionControl:true,zoomSnap:.25}).setView([28.35,-81.0],9);
  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:17,attribution:'&copy; OpenStreetMap'}).addTo(m);
  const COL=['#d2fd0d','#d2fd0d'];
  const AREAS=TOWNS.map((g,gi)=>L.polygon(buf(g[1],0.075),{color:COL[gi],weight:2,dashArray:'7 7',fillColor:COL[gi],fillOpacity:0.2,interactive:false,className:'zone'}).addTo(m));
  const mk={};const all=[];let n=0;
  TOWNS.forEach((g,gi)=>g[1].forEach(t=>{const hq=false;const ic=L.divIcon({className:'',html:'<div class="pin g'+gi+(hq?' hq':'')+'" style="animation-delay:'+(0.25+n++*0.07).toFixed(2)+'s"></div>',iconSize:hq?[20,20]:[14,14],iconAnchor:hq?[10,10]:[7,7]});
    const x=L.marker([t[1],t[2]],{icon:ic,keyboard:false}).addTo(m).bindTooltip(t[0]+(hq?' (home base)':''),{className:'tt',direction:hq?'left':'top',offset:hq?[-12,0]:[0,-10],permanent:false});mk[t[0]]=x;all.push([t[1],t[2]])}));
  const fit=()=>m.fitBounds(all,{padding:[46,46]});fit();setTimeout(()=>{m.invalidateSize();fit()},350);addEventListener('resize',()=>{m.invalidateSize()});
  $$('.towns button').forEach(b=>{
    b.addEventListener('click',()=>{$$('.towns button').forEach(x=>x.classList.remove('on'));b.classList.add('on');const x=mk[b.dataset.t];m.flyTo(x.getLatLng(),11,{duration:RM?0:.9});x.openTooltip()});
    b.addEventListener('mouseenter',()=>{const el=mk[b.dataset.t].getElement();el&&el.firstChild&&el.firstChild.classList.add('hot')});
    b.addEventListener('mouseleave',()=>{const el=mk[b.dataset.t].getElement();el&&el.firstChild&&el.firstChild.classList.remove('hot')});
  });
  $('#mapReset').addEventListener('click',()=>{$$('.towns button').forEach(x=>x.classList.remove('on'));fit()});
  const fitG=g=>m.flyToBounds(AREAS[g].getBounds(),{padding:[30,30],duration:RM?0:.9});
  $$('.ap-fit').forEach(b=>b.addEventListener('click',()=>fitG(+b.dataset.g)));
  $$('.ar-tabs button').forEach(b=>b.addEventListener('click',()=>{$$('.ar-tabs button').forEach(x=>x.classList.toggle('on',x===b));$$('.ar-panel').forEach(pn=>pn.classList.toggle('on',pn.dataset.g===b.dataset.g));fitG(+b.dataset.g)}));
};
const mo=new IntersectionObserver(es=>{if(es[0].isIntersecting){mo.disconnect();initMap()}},{rootMargin:'300px'});mo.observe($('#map'));}
})();
/* r12: mobile menu */
(function(){const b=document.getElementById('mnavBtn'),p=document.getElementById('mnav');if(!b||!p)return;
const set=o=>{b.setAttribute('aria-expanded',String(o));b.setAttribute('aria-label',o?'Close menu':'Open menu');p.hidden=!o;document.documentElement.classList.toggle('mnav-open',o)};
b.addEventListener('click',()=>set(b.getAttribute('aria-expanded')!=='true'));
p.addEventListener('click',e=>{if(e.target.closest('a'))set(false)});
addEventListener('keydown',e=>{if(e.key==='Escape'&&!p.hidden){set(false);b.focus()}});
addEventListener('resize',()=>{if(innerWidth>1100&&!p.hidden)set(false)})})();
/* r12: blog hub filter */
(function(){const bs=[...document.querySelectorAll('.bfilter button')];if(!bs.length)return;const cards=[...document.querySelectorAll('.bgrid .bcard')];
bs.forEach(b=>b.addEventListener('click',()=>{bs.forEach(x=>x.setAttribute('aria-pressed',String(x===b)));const c=b.dataset.cat;cards.forEach(k=>{k.hidden=!(c==='all'||k.dataset.cat===c)})}))})();
/* r12: article table of contents highlight */
(function(){const ls=[...document.querySelectorAll('.toc a')];if(!ls.length)return;const hs=ls.map(a=>document.getElementById(a.getAttribute('href').slice(1))).filter(Boolean);
const upd=()=>{let k=0;const y=(parseInt(getComputedStyle(document.documentElement).getPropertyValue('--hh'))||66)+120;hs.forEach((h,i)=>{if(h.getBoundingClientRect().top<y)k=i});ls.forEach((a,i)=>a.classList.toggle('on',i===k))};
addEventListener('scroll',()=>requestAnimationFrame(upd),{passive:true});upd()})();
/* r12: careers role buttons preselect the position */
(function(){const sel=document.getElementById('posSel');if(!sel)return;document.querySelectorAll('[data-role]').forEach(b=>b.addEventListener('click',()=>{sel.value=b.dataset.role}))})();

/* reviews row: arrows + progress (Luke 12-05) */
(function(){const g=document.getElementById('greviews');if(!g)return;
  const arr='<svg viewBox="0 0 24 24"><path fill="currentColor" d="M13.3 5.3 12 6.6 16.4 11H4v2h12.4L12 17.4l1.3 1.3L20 12z"/></svg>';
  const nav=document.createElement('div');nav.className='r3-nav';
  nav.innerHTML='<button type="button" class="pv" aria-label="Previous reviews" style="transform:scaleX(-1)">'+arr+'</button><button type="button" class="nx" aria-label="Next reviews">'+arr+'</button><span class="bar" aria-hidden="true"><i></i></span><span class="ct"></span>';
  g.after(nav);const pv=nav.querySelector('.pv'),nx=nav.querySelector('.nx'),bar=nav.querySelector('.bar i'),ct=nav.querySelector('.ct');
  const cards=()=>[...g.querySelectorAll('.r3c')];
  const per=()=>{const c=cards()[0];return c?Math.max(1,Math.round(g.clientWidth/(c.getBoundingClientRect().width+parseFloat(getComputedStyle(g).columnGap||0)))):1};
  const upd=()=>{const n=cards().length,p=per(),max=g.scrollWidth-g.clientWidth;const first=Math.min(n-p,Math.round(g.scrollLeft/(max||1)*(n-p)))+1;
    pv.disabled=g.scrollLeft<4;nx.disabled=g.scrollLeft>max-4;bar.style.width=(p/n*100)+'%';bar.style.transform='translateX('+((first-1)/p*100)+'%)';ct.textContent=(p>1?first+'–'+Math.min(n,first+p-1):first)+' of '+n};
  const step=d=>{const c=cards()[0];if(!c)return;g.scrollBy({left:d*(c.getBoundingClientRect().width+parseFloat(getComputedStyle(g).columnGap||0))*per(),behavior:'smooth'})};
  pv.addEventListener('click',()=>step(-1));nx.addEventListener('click',()=>step(1));
  g.addEventListener('scroll',()=>requestAnimationFrame(upd),{passive:true});addEventListener('resize',upd);setTimeout(upd,300);upd();
})();

/* services slider: duplicate the list once for a seamless loop */
(function(){const l=document.querySelector('.sband .sb-list');if(!l||l.dataset.dup)return;l.dataset.dup=1;[...l.children].forEach(li=>{const c=li.cloneNode(true);c.setAttribute('aria-hidden','true');c.querySelectorAll('a').forEach(a=>a.tabIndex=-1);l.appendChild(c)})})();

/* in-page anchors: content-visibility placeholders make native jumps land in the wrong place.
   Render everything before the jump, offset by the live header, then correct once after it settles. */
(function(){
const R=document.documentElement,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const off=()=>{const h=document.querySelector('.hdr');return (h?Math.max(0,h.getBoundingClientRect().bottom):70)+8};
const go=(t,smooth)=>{R.classList.add('cvx');
  const y=()=>Math.max(0,t.getBoundingClientRect().top+scrollY-off());
  scrollTo({top:y(),behavior:smooth&&!RM?'smooth':'auto'});
  let n=0;const fix=()=>{const d=y()-scrollY;if(Math.abs(d)>3&&n++<3)scrollTo({top:y(),behavior:'auto'})};
  setTimeout(fix,smooth&&!RM?900:60);setTimeout(fix,1500)};
document.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href*="#"]');if(!a||e.defaultPrevented||e.button||e.metaKey||e.ctrlKey||e.shiftKey)return;
  const u=new URL(a.href,location.href);if(u.origin+u.pathname!==location.origin+location.pathname||!u.hash||u.hash==='#top')return;
  let t;try{t=document.querySelector(decodeURIComponent(u.hash))}catch(_){return}if(!t)return;
  e.preventDefault();history.pushState(null,'',u.hash);go(t,true)});
if(location.hash&&location.hash!=='#top'){let t;try{t=document.querySelector(decodeURIComponent(location.hash))}catch(_){}
  if(t){const run=()=>go(t,false);document.readyState==='complete'?run():addEventListener('load',run)}}
})();
