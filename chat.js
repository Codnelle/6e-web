// Site chat. Answers come from knowledge.js (edit content/knowledge.py, then run content/build.py).
// To use a real LLM, set CHAT_ENDPOINT to a server route that takes {question, page} and returns {answer}. Never put an API key in this file.
(()=>{
const CHAT_ENDPOINT='';
const KB=window.KNOWLEDGE||[],byId=id=>KB.find(e=>e.id===id);

// ---- matching: rare words count for more, small typos are forgiven, unknown words lower the confidence
const STOP=new Set('a an the is are was am do does did done i we you us our your my me it this that these those of to for in on at and or with can could will would should how what whats which who when why be have has had there any about please tell give show if ok okay so just get need want like some from by as not no dont keep keeps too using use used up them they their s t re ll ve im'.split(' '));
const SYN={stored:'datahome',installation:'install',center:'centre',centers:'centre',centres:'centre',datacenter:'datacentre',datacenters:'datacentre',aircon:'ac',acs:'ac',conditioner:'ac',conditioners:'ac',genset:'generator',gensets:'generator',cost:'price',costs:'price',pricing:'price',cctv:'camera',electric:'electricity',colour:'color',shops:'store',supermarket:'store',supermarkets:'store',outlet:'store',outlets:'store',shop:'store',factories:'factory',batteries:'battery',facilities:'facility',industries:'industry',companies:'company',countries:'country',vacancies:'vacancy',deliveries:'delivery'};
const stem=w=>{w=SYN[w]||w;const r=w.length>4?w.replace(/(ings?|ed|es|s)$/,''):w.length>3?w.replace(/s$/,''):w;return r.length>2?r.replace(/e$/,''):w};
const words=t=>t.toLowerCase().replace(/[’']/g,'').replace(/\bscale x\b/g,'scalex').replace(/\bdata cent(?:re|er)s?\b/g,'datacentre').replace(/[^\p{L}\p{N} ]+/gu,' ').split(/\s+/).filter(Boolean);
const toks=t=>[...new Set(words(t).filter(w=>!STOP.has(w)&&!/^\d+$/.test(w)).map(stem))];
const IDX=KB.map(e=>({e,kw:new Set(e.kw.flatMap(toks)),ph:[e.q,...e.alt].map(x=>({raw:words(x).join(' '),t:toks(x)}))}));
const df={};IDX.forEach(d=>new Set([...d.kw,...d.ph.flatMap(p=>p.t)]).forEach(t=>df[t]=(df[t]||0)+1));
const VOC=Object.keys(df),idf=t=>df[t]?Math.log(1+KB.length/df[t]):2.6;
const near=(a,b)=>{if(Math.abs(a.length-b.length)>1||a[0]!==b[0])return false;let i=0;while(i<a.length&&a[i]===b[i])i++;const x=a.slice(i),y=b.slice(i);return x.slice(1)===y.slice(1)||x===y.slice(1)||x.slice(1)===y||(x[0]===y[1]&&x[1]===y[0]&&x.slice(2)===y.slice(2))};
const fix=t=>df[t]||t.length<4?t:(VOC.filter(v=>v.length>3&&near(t,v)).sort((a,b)=>df[b]-df[a])[0]||t);
function rank(q){const raw=' '+words(q).join(' ')+' ',qt=toks(q).map(fix);
  const total=qt.reduce((s,t)=>s+idf(t),0);
  return IDX.map(d=>{let sc=0,hit=0;
    qt.forEach(t=>{const k=d.kw.has(t),p=d.ph.some(x=>x.t.includes(t));if(k||p){hit+=idf(t);sc+=idf(t)*(k&&p?1.25:k?1:.8)}});
    let bonus=0;d.ph.forEach(p=>{if(raw.trim()===p.raw)bonus=Math.max(bonus,50);else if(raw.includes(' '+p.raw+' ')&&p.t.length)bonus=Math.max(bonus,2+p.t.length*2);
      else if(p.t.length>1&&p.t.every(t=>qt.includes(t)))bonus=Math.max(bonus,1+p.t.length*1.5)});
    return {e:d.e,s:sc+bonus,cover:bonus>=50?1:total?hit/total:0,bonus}}).filter(r=>r.s>0).sort((a,b)=>b.s-a.s)}
function findKB(q){const r=rank(q)[0];return r&&(r.bonus>0||r.cover>=.36)?r.e:null}
window.findKB=findKB;window.rankKB=rank;

// ---- which page the visitor is on: [name, nudge, questions to offer (ids in knowledge.py)]
const SECTIONS={
 home:['the homepage','Want a 30-second overview of UNiLENZ?',['what','products','who','book']],
 numbers:['our numbers','Want to know more about these numbers?',['scale','results','cases']],
 platform:['How it works','Stuck on a step? Ask me.',['how','scalex','hardware']],
 portfolio:['the product tour','Ask me about any product.',['products','scalex','scaledata']],
 solutions:['Solutions','Not sure which solution fits you?',['who','banking','retail']],
 'business-systems':['Business systems','Want to connect your ERP?',['bizsys','integrate','itot']],
 'command-centre':['the command centre','Questions about our 24x7 team?',['commandcentre','response','visits']],
 industries:['Industries','Is your industry covered?',['who','textile','health']],
 resources:['the blog','Want a quick read?',['resources','energy','battery']],
 book:['Book a free demo','Want to know what the call covers?',['callwhat','price','contact']]};
const PAGES={
 'solutions':['All solutions','Not sure which solution fits?',['solutions','who','products','bizsys']],
 'micro-data-centres':['Micro data centres','Planning a micro data centre?',['microdc','offline','commandcentre']],
 'smart-racks':['Smart racks','Questions about smart racks?',['microdc','protocols','access']],
 'container-data-centres':['Container data centres','Questions about containers?',['microdc','offline','generators']],
 'products':['Products','Looking for a device?',['products','microdc','spec','hardware']],
 'business-systems':['Business systems','Want to connect your ERP?',['bizsys','integrate','itot']],
 'platform':['How it works','Stuck on a step? Ask me.',['how','scalex','scaledata']],
 'scale-x':['SCALE X','Questions about SCALE X?',['scalex','protocols','offline','spec']],
 'scaledata':['ScaleData','Questions about ScaleData?',['scaledata','security','integrate']],
 'command-centre':['the command centre','Questions about our 24x7 team?',['commandcentre','response','support']],
 'energy-sustainability':['Energy and sustainability','Want to cut the energy bill?',['energy','solar','esg']],
 'buildings-data-centres':['Buildings and data centres','Already have a BMS?',['bmsdiff','buildings','datacentre']],
 'safety-security':['Safety and security','Can we use your existing cameras?',['cameras','fire','access']],
 'solar-bess-dg':['Solar, storage and generators','Running solar and diesel?',['solar','generators','energy']],
 'battery-ups':['Battery and UPS monitoring','Worried about a battery bank?',['battery','datacentre','telecom']],
 'banking':['Banking and ATMs','Running branches or ATMs?',['banking','cameras','energy']],
 'data-centres':['Data centres','Looking at a micro data centre?',['microdc','datacentre','battery']],
 'retail':['Multi-site retail','Running a chain of stores?',['retail','irac','energy']],
 'telecom':['Telecom tower sites','Losing fuel at tower sites?',['telecom','generators','offline']],
 'enterprise-buildings':['Enterprise buildings','Already have a BMS?',['buildings','water','bmsdiff']],
 'airport-energy-billing':['Airport energy billing','Billing tenants for energy?',['airports','integrate','book']],
 'highway-generators':['Generators at highway tolls','Running generators at many sites?',['generators','visits','solar']],
 'about':['About 6th Energy','Want to know more about us?',['company','where','careers']],
 'careers':['Careers','Looking for a role?',['careers','company','where']],
 'careers-embedded-systems-engineer':['this role','Questions before you apply?',['careers','company','where']],
 'customers':['Customers','Want to see results?',['cases','results','scale']],
 'contact':['Contact','Want to know what the call covers?',['callwhat','price','contact']]};
const file=(location.pathname.split('/').pop()||'index.html').replace(/\.html$/,'')||'index';
function page(){if(PAGES[file])return {key:file,p:PAGES[file]};
  let cur='home';document.querySelectorAll('section[id]').forEach(x=>{if(SECTIONS[x.id]&&x.getBoundingClientRect().top<innerHeight*.5)cur=x.id});
  return {key:cur,p:SECTIONS[cur]}}

const $=id=>document.getElementById(id);
const fab=$('chat-fab'),box=$('chat'),msgs=$('msgs'),sugg=$('sugg'),tip=$('chat-tip'),ctx=$('ctx');if(!fab)return;
msgs.setAttribute('aria-live','polite');$('cin').setAttribute('aria-label','Your question');box.inert=true;
const shut=()=>{box.classList.remove('open');box.inert=true};
const open=()=>{box.inert=false;box.classList.add('open');fab.classList.remove('nudge');tip.classList.remove('show');if(!msgs.children.length)add('Hello. Ask me about our products, your type of location or what it costs, or pick a question below.','bot');refresh();$('cin').focus()};
const add=(t,who,html)=>{const d=document.createElement('div');d.className='m '+who;html?d.innerHTML=t:d.textContent=t;msgs.appendChild(d);msgs.scrollTop=1e9;return d};
// after the buttons are drawn: show the end of the answer, or its start if it is taller than the window
const settle=()=>{const d=msgs.lastElementChild;if(d)msgs.scrollTop=d.offsetHeight>msgs.clientHeight?d.offsetTop-8:1e9};
const goBook=()=>{const b=$('book');if(b){shut();b.scrollIntoView({behavior:'smooth'})}else location.href='contact.html'};
let last=null,lastQ='',busy=false;const asked=new Set();
function chips(ids){sugg.innerHTML='';[...new Set(ids)].map(byId).filter(Boolean).slice(0,4).forEach(e=>{const b=document.createElement('button');b.type='button';b.textContent=e.q;
  if(e.id==='book'){b.className='go';b.onclick=goBook}else b.onclick=()=>ask(e.q,e);sugg.appendChild(b)});settle()}
const fresh=ids=>{const f=ids.filter(i=>i==='book'||!asked.has(i));return f.length?f:['book']};
function refresh(){const {p}=page();ctx.textContent='You’re viewing: '+p[0];if(!last)chips(p[2])}
async function ask(q,e){if(busy)return;busy=true;lastQ=q;add(q,'me');sugg.innerHTML='';const {p}=page();
  const t=document.createElement('div');t.className='m bot typing';t.innerHTML='<i></i><i></i><i></i>';msgs.appendChild(t);msgs.scrollTop=1e9;
  let a='';
  if(CHAT_ENDPOINT){try{const r=await fetch(CHAT_ENDPOINT,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({question:q,page:p[0]})});a=(await r.json()).answer||''}catch(x){}}
  await new Promise(r=>setTimeout(r,450));t.remove();busy=false;
  if(a){add(a,'bot');chips(p[2]);return}
  // "tell me more" carries on from the last answer
  if(!e&&last&&/^(yes|yeah|sure|more|tell me more|go on|continue|and)\W*$/i.test(q)){const l=/<a href="(?!mailto|contact)[^"]*"[^>]*>.*?<\/a>/.exec(last.a);
    if(l&&!last.more){last.more=1;add('There is more detail here: '+l[0]+'.','bot',true);chips([...fresh(last.next).slice(0,2),'book']);return}
    e=byId(fresh(last.next)[0])}
  e=e||findKB(q);
  if(e){last=e;asked.add(e.id);add(e.a,'bot',true);chips([...fresh(e.next).slice(0,2),'book'])}
  else{add(window.KNOWLEDGE_FALLBACK||'Our team can answer that on a call.','bot',true);const near=rank(q).slice(0,3).map(r=>r.e.id);chips([...[...new Set([...near,...p[2]])].filter(i=>i!=='book').slice(0,2),'book'])}}
msgs.addEventListener('click',ev=>{const g=ev.target.closest('[data-go]');if(g){ev.preventDefault();goBook();return}
  if(ev.target.closest('[data-mail]')){ev.preventDefault();location.href='mailto:sales@6thenergy.com?subject='+encodeURIComponent('Question from the website')+'&body='+encodeURIComponent(lastQ)}});
$('cform').addEventListener('submit',ev=>{ev.preventDefault();const v=$('cin').value.trim();if(v&&!busy){$('cin').value='';ask(v)}});
fab.onclick=()=>box.classList.contains('open')?shut():open();$('chat-x').onclick=()=>{shut();fab.focus()};tip.onclick=open;
box.addEventListener('keydown',ev=>{if(ev.key==='Escape'){shut();fab.focus()}});
// one nudge per page or home section, after a pause
let lastKey='',nt;const seen=new Set(['home']);
const nudge=()=>{const {key,p}=page();if(key===lastKey)return;lastKey=key;if(box.classList.contains('open')){refresh();return}clearTimeout(nt);
  if(!seen.has(key))nt=setTimeout(()=>{seen.add(key);tip.textContent=p[1];tip.classList.add('show');fab.classList.add('nudge');setTimeout(()=>tip.classList.remove('show'),6000)},5000)};
addEventListener('scroll',nudge,{passive:true});
})();
