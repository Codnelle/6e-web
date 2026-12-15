// Flagship lead magnet popup: shows once per visitor (timed, scroll depth, or exit intent). Closes with the X, Esc or a click outside.
(()=>{
const FILE='downloads/unilenz-site-audit-playbook.pdf',TITLE='The Multi-Site Audit Playbook';
if(!window.sendLead){window.sendLead=async lead=>{lead.page=location.pathname;lead.at=new Date().toISOString();try{const a=JSON.parse(localStorage.getItem('leads')||'[]');a.push(lead);localStorage.setItem('leads',JSON.stringify(a))}catch(e){}}}
const get=k=>{try{return localStorage.getItem(k)}catch(e){return window['_'+k]}},set=(k,v)=>{try{localStorage.setItem(k,v)}catch(e){window['_'+k]=v}};
const el=document.createElement('div');el.className='pop';el.setAttribute('role','dialog');el.setAttribute('aria-modal','true');el.setAttribute('aria-label',TITLE);
el.innerHTML='<div class="pbox"><button class="px" aria-label="Close">×</button><div class="pside"><div class="book3d"><small>Free playbook</small><b>The Multi-Site Audit Playbook</b><span>UNiLENZ by 6th Energy</span></div></div><div class="pmain"><div id="p1"><span class="pill">Free · 8-page playbook</span><h3>Find where your locations lose money and uptime.</h3><p class="d">A 90-minute self-audit with scorecard, on-site checklist and a 30-60-90 day plan. No sales call required.</p><form id="pf"><label>Work email<input type="email" name="email" required autocomplete="email"></label><label>Name<input name="name" required autocomplete="name"></label><label>Company<input name="company" required autocomplete="organization"></label><button class="btn">Send me the playbook</button></form><p class="fine">We will email you the playbook and occasional relevant updates. Unsubscribe any time.</p></div><div id="p2" hidden><span class="pill">You are in</span><h3>Your playbook is ready.</h3><p class="d">Download it now, and bring your scorecard to a discovery call when you are ready.</p><a class="btn" id="pdl" href="'+FILE+'" download>Download the playbook</a> <a class="btn ghost" href="'+(location.pathname.includes('/')&&!/index\.html$|\/$/.test(location.pathname)?'discovery-call.html':'discovery-call.html')+'">Book a discovery call</a></div></div></div>';
document.body.appendChild(el);
let shown=false,prev=null;
function open(){if(shown||get('pop_done'))return;if(document.querySelector('.modal.open,#chat.open'))return;shown=true;prev=document.activeElement;el.classList.add('open');set('pop_seen','1');setTimeout(()=>{const i=el.querySelector('input');i&&i.focus()},300)}
function close(){el.classList.remove('open');set('pop_done','1');prev&&prev.focus&&prev.focus()}
el.querySelector('.px').onclick=close;el.addEventListener('click',e=>{if(e.target===el)close()});addEventListener('keydown',e=>{if(e.key==='Escape'&&el.classList.contains('open'))close()});
el.querySelector('#pf').addEventListener('submit',async e=>{e.preventDefault();await window.sendLead({type:'lead_magnet',resource:TITLE,source:'popup',...Object.fromEntries(new FormData(e.target))});set('pop_done','1');el.querySelector('#p1').hidden=true;el.querySelector('#p2').hidden=false});
// slim announcement bar instead of auto-popup; click opens the form modal
if(!get('bar_x')){const bar=document.createElement('div');bar.className='abar';
bar.innerHTML='<a href="#" data-open-playbook><b>Free playbook</b> The Multi-Site Audit Playbook: find where your locations lose money and uptime <span>Get it &rarr;</span></a><button aria-label="Dismiss">&times;</button>';
document.body.prepend(bar);document.body.classList.add('has-bar');
bar.querySelector('button').onclick=()=>{bar.remove();document.body.classList.remove('has-bar');set('bar_x','1')}}
// any element with data-open-playbook opens it on demand
document.querySelectorAll('[data-open-playbook]').forEach(b=>b.addEventListener('click',e=>{e.preventDefault();shown=false;set('pop_done','');open()}));
})();
