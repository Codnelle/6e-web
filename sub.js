// Interactive modules for the stand-alone pages (content/signature.py).
(function(){
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const onView=(el,fn)=>{const io=new IntersectionObserver(e=>{if(e[0].isIntersecting){fn();io.disconnect()}},{threshold:.25});io.observe(el)};

// SCALE X: link-down simulation
$$('[data-sim]').forEach(box=>{
  const log=$('[data-log]',box),st=$('[data-st]',box),buf=$('[data-buf]',box),btn=$('[data-cut]',box);
  const EV=[['Battery room at 34°C','Exhaust fan switched on'],['Grid supply lost','Generator start command sent'],
    ['Door opened outside hours','Camera snapshot taken, alert raised'],['UPS load at 82%','Non-critical load switched off'],
    ['Chiller return water high','Setpoint stepped down'],['Diesel level dropped 6% in 10 min','Possible theft flagged']];
  let on=true,n=0,held=0,i=0,t;
  const add=(a,b,k)=>{const li=document.createElement('li');li.className=k||'';
    const d=new Date();li.innerHTML=`<time>${d.toTimeString().slice(0,8)}</time><b>${a}</b><span>${b}</span><em>${k==='sync'?'Synced':on?'Local rule · sent to ScaleData':'Local rule · held on device'}</em>`;
    log.prepend(li);requestAnimationFrame(()=>li.classList.add('in'));while(log.children.length>5)log.lastChild.remove()};
  const tick=()=>{const e=EV[i++%EV.length];add(e[0],e[1]);if(!on){held+=Math.floor(180+Math.random()*90);buf.textContent=held.toLocaleString()}};
  const tickR=()=>{if(!on){held+=Math.floor(20+Math.random()*30);buf.textContent=held.toLocaleString()}};
  btn.addEventListener('click',()=>{on=!on;box.classList.toggle('off',!on);
    if(on){st.textContent='Connected';btn.textContent='Cut the connection';add('Connection restored',`${held.toLocaleString()} held readings synced to ScaleData, in order`,'sync');held=0;buf.textContent='0'}
    else{st.textContent='Offline';btn.textContent='Restore the connection'}});
  onView(box,()=>{tick();t=setInterval(tick,2600);setInterval(tickR,400)});
});

// SCALE X: wiring map (curves from each input to the gateway)
$$('[data-wire]').forEach(w=>{
  const svg=$('.sx-svg',w),core=$('.sx-dev',w);
  const draw=()=>{const R=w.getBoundingClientRect(),C=core.getBoundingClientRect();if(innerWidth<900){svg.innerHTML='';return}
    svg.setAttribute('viewBox',`0 0 ${R.width} ${R.height}`);let p='';
    $$('li',w).forEach((li,k)=>{const b=li.getBoundingClientRect(),s=li.dataset.w;let x1,y1,x2,y2,d;
      if(s==='l'){x1=b.right-R.left+6;y1=b.top+b.height/2-R.top;x2=C.left-R.left;y2=C.top+C.height/2-R.top+(y1-(C.top+C.height/2-R.top))*.25;d=`M${x1},${y1} C${(x1+x2)/2},${y1} ${(x1+x2)/2},${y2} ${x2},${y2}`}
      else if(s==='r'){x1=b.left-R.left-6;y1=b.top+b.height/2-R.top;x2=C.right-R.left;y2=C.top+C.height/2-R.top+(y1-(C.top+C.height/2-R.top))*.25;d=`M${x1},${y1} C${(x1+x2)/2},${y1} ${(x1+x2)/2},${y2} ${x2},${y2}`}
      else{x1=b.left+b.width/2-R.left;y1=b.top-R.top-6;x2=C.left+C.width/2-R.left+(x1-(C.left+C.width/2-R.left))*.3;y2=C.bottom-R.top;d=`M${x1},${y1} C${x1},${(y1+y2)/2} ${x2},${(y1+y2)/2} ${x2},${y2}`}
      p+=`<path d="${d}" style="--k:${k}"/>`});
    svg.innerHTML=p};
  draw();addEventListener('resize',draw);onView(w,()=>{draw();w.classList.add('lit')});
});

// Banking: floor plan <-> list
$$('[data-bk]').forEach(w=>{
  const sec=w.closest('.bk'),tabs=$$('.bk-tog button',sec);
  const show=k=>{w.dataset.k=k;tabs.forEach(b=>{const o=b.dataset.k===k;b.classList.toggle('on',o);b.setAttribute('aria-selected',o)})};
  tabs.forEach(b=>b.addEventListener('click',()=>show(b.dataset.k)));show('branch');
  const hi=(plan,i,o)=>{$$(`[data-plan="${plan}"] [data-i="${i}"]`,w).forEach(e=>e.classList.toggle('hi',o))};
  $$('[data-plan] [data-i]',w).forEach(e=>{const plan=e.closest('[data-plan]').dataset.plan,i=e.dataset.i;
    ['mouseenter','focus'].forEach(v=>e.addEventListener(v,()=>hi(plan,i,true)));
    ['mouseleave','blur'].forEach(v=>e.addEventListener(v,()=>hi(plan,i,false)))});
});

// Solar: two ways to run the same day
$$('[data-sl]').forEach(box=>{
  const bs=$$('.sl-tog button',box);
  const set=m=>{bs.forEach(b=>b.classList.toggle('on',b.dataset.m===m));box.dataset.m=m;
    $$('path[data-a]',box).forEach(p=>p.setAttribute('d',p.dataset[m]));$$('.sl-read b',box).forEach(b=>b.textContent=b.dataset[m])};
  bs.forEach(b=>b.addEventListener('click',()=>set(b.dataset.m)));
  onView(box,()=>setTimeout(()=>{if(box.dataset.m!=='b'&&!box.dataset.touched)set('b')},2200));
  bs.forEach(b=>b.addEventListener('click',()=>box.dataset.touched=1));
});
})();
