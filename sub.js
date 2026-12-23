// Interactive modules for the stand-alone pages (content/signature.py).
(function(){
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const onView=(el,fn)=>{const io=new IntersectionObserver(e=>{if(e[0].isIntersecting){fn();io.disconnect()}},{threshold:.25});io.observe(el)};

// SCALE X: link-down simulation
$$('[data-sim]').forEach(box=>{
  const log=$('[data-log]',box),st=$('[data-st]',box),buf=$('[data-buf]',box),btn=$('[data-cut]',box),K=k=>$(`[data-k="${k}"]`,box);
  // trigger, action, KPI it moved
  const EV=[['Battery room at 34°C','Exhaust fan switched on','Room temp 34 → 29°C'],['Grid supply lost','Generator start command sent','DG on load in 11 s'],
    ['Door opened outside hours','Camera snapshot taken, alert raised','Alert in 1.8 s'],['UPS load at 82%','Non-critical load switched off','UPS load 82 → 64%'],
    ['Chiller return water high','Setpoint stepped down','Return water 14.2 → 12.6°C'],['Diesel level dropped 6% in 10 min','Possible theft flagged','42 L at risk']];
  let on=true,held=0,sent=0,fired=0,ms=0,i=0,t;
  const f=n=>n.toLocaleString();
  const kpis=()=>{K('fired').textContent=f(fired);K('ms').textContent=(ms/Math.max(fired,1)/1000).toFixed(2)+' s';K('sent').textContent=f(sent);buf.textContent=f(held)};
  const add=(a,b,c,k)=>{const li=document.createElement('li');li.className=k||'';
    const d=new Date();li.innerHTML=`<time>${d.toTimeString().slice(0,8)}</time><b>${a}</b><span>${b}</span><strong>${c}</strong><em>${k==='sync'?'Synced':on?'Local rule · sent to ScaleData':'Local rule · held on device'}</em>`;
    log.prepend(li);requestAnimationFrame(()=>li.classList.add('in'));while(log.children.length>6)log.lastChild.remove()};
  const tick=()=>{const e=EV[i++%EV.length];fired++;ms+=180+Math.random()*320;add(e[0],e[1],e[2]);kpis()};
  const tickR=()=>{const n=Math.floor(20+Math.random()*30);if(on)sent+=n;else held+=n;kpis()};
  btn.addEventListener('click',()=>{on=!on;box.classList.toggle('off',!on);
    if(on){st.textContent='Connected';btn.textContent='Cut the connection';add('Connection restored','Held readings synced to ScaleData, in order',`${f(held)} readings, 0 lost`,'sync');sent+=held;held=0;kpis()}
    else{st.textContent='Offline';btn.textContent='Restore the connection'}});
  onView(box,()=>{tick();t=setInterval(tick,1000);setInterval(tickR,150)});
});

// SCALE X: wiring map (curves from each input to the gateway)
$$('[data-wire]').forEach(w=>{
  const svg=$('.sx-svg',w),core=$('.sx-dev',w);
  const draw=()=>{const R=w.getBoundingClientRect(),C=core.getBoundingClientRect();if(innerWidth<900&&!w.hasAttribute('data-wire-m')){svg.innerHTML='';return}
    svg.setAttribute('viewBox',`0 0 ${R.width} ${R.height}`);let p='';
    $$('li',w).forEach((li,k)=>{const b=li.getBoundingClientRect(),s=li.dataset.w;let x1,y1,x2,y2,d;
      if(s==='l'){x1=b.right-R.left+6;y1=b.top+b.height/2-R.top;x2=C.left-R.left;y2=C.top+C.height/2-R.top+(y1-(C.top+C.height/2-R.top))*.25;d=`M${x1},${y1} C${(x1+x2)/2},${y1} ${(x1+x2)/2},${y2} ${x2},${y2}`}
      else if(s==='r'){x1=b.left-R.left-6;y1=b.top+b.height/2-R.top;x2=C.right-R.left;y2=C.top+C.height/2-R.top+(y1-(C.top+C.height/2-R.top))*.25;d=`M${x1},${y1} C${(x1+x2)/2},${y1} ${(x1+x2)/2},${y2} ${x2},${y2}`}
      else{x1=b.left+b.width/2-R.left;y1=b.top-R.top-6;x2=C.left+C.width/2-R.left+(x1-(C.left+C.width/2-R.left))*.3;y2=C.bottom-R.top;d=`M${x1},${y1} C${x1},${(y1+y2)/2} ${x2},${(y1+y2)/2} ${x2},${y2}`}
      p+=`<path d="${d}" style="--k:${k}"/>`});
    svg.innerHTML=p};
  draw();addEventListener('resize',draw);onView(w,()=>{draw();w.classList.add('lit')});
});

// Business systems: example questions -> where the answer comes from
$$('[data-bq]').forEach(w=>{const bs=$$('.bq-l button',w),ps=$$('.bq-p',w);
  const set=k=>{bs.forEach(b=>{const o=b.dataset.q===k;b.classList.toggle('on',o);b.setAttribute('aria-selected',o)});ps.forEach(p=>p.classList.toggle('on',p.dataset.q===k))};
  bs.forEach((b,i)=>{b.addEventListener('click',()=>set(b.dataset.q));
    b.addEventListener('keydown',e=>{const d=e.key==='ArrowDown'?1:e.key==='ArrowUp'?-1:0;if(d){e.preventDefault();const n=bs[(i+d+bs.length)%bs.length];n.focus();set(n.dataset.q)}})})});

// Smart rack: numbered points and list share one panel
$$('[data-mdx]').forEach(w=>{const bs=$$('button[data-i]',w),ps=$$('[data-p]',w);
  bs.forEach(b=>b.addEventListener('click',()=>{const i=b.dataset.i;bs.forEach(x=>x.setAttribute('aria-pressed',x.dataset.i===i));ps.forEach(p=>p.classList.toggle('on',p.dataset.p===i))}))});
// Container: show one system at a time
$$('[data-mdxg]').forEach(w=>{const bs=$$('.mdx-tog button',w);
  bs.forEach(b=>b.addEventListener('click',()=>{const g=b.dataset.g;bs.forEach(x=>{const o=x===b;x.classList.toggle('on',o);x.setAttribute('aria-pressed',o)});$$('.mdx-draw [data-g],.mdx-cl [data-g]',w).forEach(e=>e.classList.toggle('dim',!!g&&e.dataset.g!==g))}))});
// PUE worked example: 100 kW of IT, 12 kW of other load
$$('[data-pue]').forEach(w=>{const r=$('input',w),o=k=>$('[data-o='+k+']',w);const f=()=>{const c=+r.value,t=112+c;o('pue').textContent=(t/100).toFixed(2);o('cool').textContent=c+' kW';o('tot').textContent=t+' kW';
  $('.it',w).style.flexGrow=100;$('.co',w).style.flexGrow=c;$('.ot',w).style.flexGrow=12};r.addEventListener('input',f);f()});
// Micro data centre: pick an event, the sample screen reacts
$$('[data-mdsim]').forEach(w=>{const bs=$$('.mdx-ev button',w);bs.forEach(b=>b.addEventListener('click',()=>{const k=b.dataset.e;bs.forEach(x=>{const o=x===b;x.classList.toggle('on',o);x.setAttribute('aria-pressed',o)});
  $$('[data-t]',w).forEach(t=>{const o=t.dataset.t===k,v=$('b',t);t.classList.toggle('al',o);v.textContent=o?v.dataset.x:v.dataset.n});$$('[data-m]',w).forEach(m=>m.classList.toggle('on',m.dataset.m===k))}))});

// Solutions: filter by type of site
$$('[data-sln]').forEach(w=>{const bs=$$('.sln-f button',w),n=$('.sln-n',w);
  bs.forEach(b=>b.addEventListener('click',()=>{const k=b.dataset.w;let c=0;bs.forEach(x=>{const o=x===b;x.classList.toggle('on',o);x.setAttribute('aria-pressed',o)});
    $$('.sln-c',w).forEach(x=>{const o=!k||x.dataset.w.split(' ').includes(k);x.hidden=!o;if(o)c++});$$('.sln-g',w).forEach(g=>g.hidden=!$('.sln-c:not([hidden])',g));n.textContent=k?c+' solutions used at '+b.textContent.replace(/^(?!ATM)./,c=>c.toLowerCase())+'.':''}))});

// Products: browse by product or by location type
$$('[data-pd]').forEach(w=>{const ms=$$('.pd-sw button',w),ls=$$('.pd-loc button',w);
  const upd=()=>{const m=w.dataset.mode,l=w.dataset.loc;
    ms.forEach(b=>{const o=b.dataset.m===m;b.classList.toggle('on',o);b.setAttribute('aria-pressed',o)});
    ls.forEach(b=>{const o=b.dataset.l===l;b.classList.toggle('on',o);b.setAttribute('aria-pressed',o)});
    $$('.pd-sum p',w).forEach(p=>p.classList.toggle('on',p.dataset.l===l));
    $$('.pd-c',w).forEach(c=>{let hit=false;$$('.pd-u',c).forEach(u=>{const o=u.dataset.l===l;u.classList.toggle('on',o);hit=hit||o});c.classList.toggle('off',m==='location'&&!hit)});
    $$('.pd-g',w).forEach(g=>g.classList.toggle('none',m==='location'&&!$('.pd-c:not(.off)',g)))};
  ms.forEach(b=>b.addEventListener('click',()=>{w.dataset.mode=b.dataset.m;upd()}));ls.forEach(b=>b.addEventListener('click',()=>{w.dataset.loc=b.dataset.l;upd()}));upd()});

// Banking: floor plan <-> list
$$('[data-bk]').forEach(w=>{
  const sec=w.closest('.bk'),tabs=sec?$$('.bk-tog button',sec):[];
  const show=k=>{w.dataset.k=k;$$('[data-plan]',w).forEach(e=>e.classList.toggle('cur',e.dataset.plan===k));tabs.forEach(b=>{const o=b.dataset.k===k;b.classList.toggle('on',o);b.setAttribute('aria-selected',o)})};
  tabs.forEach(b=>b.addEventListener('click',()=>show(b.dataset.k)));
  const hk=location.hash.slice(1),ok=tabs.some(b=>b.dataset.k===hk);show(ok?hk:(w.dataset.k||'branch'));
  if(ok)setTimeout(()=>sec.scrollIntoView({block:'start'}),300);
  addEventListener('hashchange',()=>{const k=location.hash.slice(1);if(tabs.some(b=>b.dataset.k===k)){show(k);sec.scrollIntoView({block:'start'})}});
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

// Generic tabs (also lights up a matching floor in an svg next to it)
$$('[data-tabs]').forEach(t=>{const bs=$$('.tb-b button',t),ps=$$('.tb-p',t),host=t.parentElement;
  const set=k=>{bs.forEach(b=>b.classList.toggle('on',b.dataset.t===k));ps.forEach(p=>p.classList.toggle('on',p.dataset.p===k));
    $$('[data-f]',host).forEach(g=>g.classList.toggle('on',g.dataset.f===k))};
  bs.forEach(b=>b.addEventListener('click',()=>set(b.dataset.t)));
  $$('[data-f]',host).forEach(g=>g.addEventListener('click',()=>set(g.dataset.f)));set(bs[0].dataset.t)});

// Stepper: auto-advances until someone clicks
$$('[data-stp]').forEach(w=>{const bs=$$('.stp-n button',w),ps=$$('.stp-p',w),bar=$('.stp-bar i',w);let i=0,t,man=false;
  const set=n=>{i=n;bs.forEach((b,k)=>{b.classList.toggle('on',k===n);b.classList.toggle('done',k<n)});ps.forEach((p,k)=>p.classList.toggle('on',k===n));
    if(bar)bar.style.width=((n+1)/bs.length*100)+'%'};
  bs.forEach((b,k)=>b.addEventListener('click',()=>{man=true;clearInterval(t);set(k)}));set(0);
  onView(w,()=>{t=setInterval(()=>{if(!man)set((i+1)%bs.length)},4200)})});

// Switchboard
$$('[data-sw]').forEach(w=>{const bs=$$('.sw-b button',w),c=$('[data-c]',w);
  const upd=()=>{const n=bs.filter(b=>b.classList.contains('on')).length;c.textContent=n+(n===1?' application on':' applications on')};
  bs.forEach(b=>b.addEventListener('click',()=>{b.classList.toggle('on');$(`.sw-g [data-a="${b.dataset.a}"]`,w).classList.toggle('on',b.classList.contains('on'));upd()}));
  onView(w,()=>{let k=2;const t=setInterval(()=>{if(k>=bs.length||w.dataset.touched){clearInterval(t);return}bs[k].click();k++},700)});
  w.addEventListener('pointerdown',()=>w.dataset.touched=1,{capture:true})});

// A/B toggles with positioned bars (retail schedule)
$$('[data-ab]').forEach(box=>{const bs=$$('.sl-tog button',box);
  const set=m=>{bs.forEach(b=>b.classList.toggle('on',b.dataset.m===m));
    $$('.gt-t i[data-a]',box).forEach(i=>{const [l,w]=i.dataset[m].split(',');i.style.left=l;i.style.width=w});
    $$('.sl-read b',box).forEach(b=>b.textContent=b.dataset[m])};
  bs.forEach(b=>b.addEventListener('click',()=>{box.dataset.touched=1;set(b.dataset.m)}));
  onView(box,()=>setTimeout(()=>{if(!box.dataset.touched)set('b')},2000))});

// Highway route
$$('[data-route]').forEach(w=>{const ns=$$('.pz',w),ds=$$('.pz-d',w);
  const set=k=>{ns.forEach(n=>n.classList.toggle('sel',n.dataset.z===k));ds.forEach(d=>d.classList.toggle('on',d.dataset.z===k))};
  ns.forEach(n=>{n.addEventListener('click',()=>set(n.dataset.z));n.addEventListener('keydown',e=>{if(e.key==='Enter')set(n.dataset.z)})});set('2')});

// Battery string
$$('[data-cells]').forEach(w=>{const o=k=>$(`[data-o="${k}"]`,w);
  const show=c=>{$$('.cl',w).forEach(x=>x.classList.toggle('sel',x===c));o('n').textContent='Battery '+c.dataset.n;o('v').textContent=c.dataset.v+' V';
    o('z').textContent=c.dataset.z+' mΩ';o('t').textContent=c.dataset.t+' °C';const s=o('s');
    s.className=c.classList.contains('bad')?'bad':c.classList.contains('mid')?'mid':'';
    s.textContent=c.classList.contains('bad')?'Replace soon. Impedance is nearly double the string average.':c.classList.contains('mid')?'Watch. Impedance is rising.':'Healthy.'};
  $$('.cl',w).forEach(c=>{c.addEventListener('mouseenter',()=>show(c));c.addEventListener('click',()=>show(c))});show($('.cl.bad',w))});
})();
