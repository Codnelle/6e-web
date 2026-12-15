// Shared behaviour for sub-pages
const LEAD_ENDPOINT=''; // set to a server route that accepts JSON lead data (CRM, form service). Leave empty to store locally only.
window.sendLead=async lead=>{lead.page=location.pathname;lead.at=new Date().toISOString();
  try{const all=JSON.parse(localStorage.getItem('leads')||'[]');all.push(lead);localStorage.setItem('leads',JSON.stringify(all))}catch(e){}
  if(LEAD_ENDPOINT){try{await fetch(LEAD_ENDPOINT,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(lead)})}catch(e){}}};
const header=document.getElementById('top');addEventListener('scroll',()=>header.classList.toggle('scrolled',scrollY>40),{passive:true});header.classList.toggle('scrolled',scrollY>40);
const mn=document.getElementById('menu'),nv=document.getElementById('nav');if(mn)mn.onclick=()=>nv.classList.toggle('open');
document.querySelectorAll('.nb').forEach(b=>b.addEventListener('click',()=>{if(innerWidth<=960)b.parentElement.classList.toggle('open')}));
document.querySelectorAll('.vph').forEach(v=>{v.innerHTML='<div><div class="play"></div><small>Product video</small><span class="t">'+v.dataset.label+'</span></div>'});
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});
document.querySelectorAll('.reveal').forEach(el=>io.observe(el));
const bar=document.getElementById('bar');addEventListener('scroll',()=>{bar.style.transform='scaleX('+(scrollY/Math.max(1,document.documentElement.scrollHeight-innerHeight))+')'},{passive:true});
