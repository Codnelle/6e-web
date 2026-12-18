// Shared behaviour for sub-pages
const header=document.getElementById('top');addEventListener('scroll',()=>header.classList.toggle('scrolled',scrollY>40),{passive:true});header.classList.toggle('scrolled',scrollY>40);
const mn=document.getElementById('menu'),nv=document.getElementById('nav');if(mn)mn.onclick=()=>nv.classList.toggle('open');
document.querySelectorAll('.nb').forEach(b=>b.addEventListener('click',()=>{if(innerWidth<=960)b.parentElement.classList.toggle('open')}));
function openEx(src,label){let d=document.getElementById('exbox');
  if(!d){d=document.createElement('dialog');d.id='exbox';d.innerHTML='<button class="exx" aria-label="Close">&times;</button><video controls playsinline></video>';document.body.appendChild(d);
    d.addEventListener('click',e=>{if(e.target===d||e.target.classList.contains('exx'))d.close()});d.addEventListener('close',()=>{const m=d.querySelector('video');m.pause();m.removeAttribute('src');m.load()})}
  const m=d.querySelector('video');m.src=src;m.setAttribute('aria-label',label);d.showModal();m.play().catch(()=>{})}
document.querySelectorAll('.vph').forEach(v=>{
  if(v.dataset.explainer){v.classList.add('ex');v.tabIndex=0;v.setAttribute('role','button');v.setAttribute('aria-label','Play the explainer: '+v.dataset.label);
    v.innerHTML='<img src="'+v.dataset.poster+'" alt="" loading="lazy" decoding="async"><i class="tone"></i><div class="exl"><span class="exp"></span><span><b>Watch the explainer</b><small>'+(v.dataset.dur||'')+'</small></span></div>';
    if(matchMedia('(hover:hover)').matches){let pv;
      v.addEventListener('mouseenter',()=>{if(!pv){pv=document.createElement('video');pv.className='pv';pv.src=v.dataset.src;pv.muted=true;pv.playsInline=true;pv.loop=true;pv.preload='auto';v.insertBefore(pv,v.querySelector('.tone'))}v.classList.add('hov');pv.play().catch(()=>{})});
      v.addEventListener('mouseleave',()=>{v.classList.remove('hov');if(pv)pv.pause()})}
    const go=e=>{e&&e.preventDefault();v.classList.remove('hov');v.querySelector('.pv')?.pause();openEx(v.dataset.src,v.dataset.label)};v.addEventListener('click',go);v.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' ')go(e)});return}
  v.innerHTML='<div><div class="play"></div><small>Product video</small><span class="t">'+v.dataset.label+'</span></div>'});
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});
document.querySelectorAll('.reveal').forEach(el=>io.observe(el));
const bar=document.getElementById('bar');addEventListener('scroll',()=>{bar.style.transform='scaleX('+(scrollY/Math.max(1,document.documentElement.scrollHeight-innerHeight))+')'},{passive:true});
