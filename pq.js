// Homepage problem section: scattered app windows converge into one UNiLENZ view as you scroll.
// In the unified view, enterprise IT systems sit in a top lane as software, physical (OT) systems
// become the machines themselves in a bottom lane, and both wire into the UNiLENZ hub between them.
(()=>{const sec=document.querySelector('[data-pq]');if(!sec)return;
const stage=sec.querySelector('.pq-stage'),frame=sec.querySelector('.pq-frame'),ws=[...sec.querySelectorAll('.pq-w')],
  phs=[...sec.querySelectorAll('.pq-ph')],lines=[...sec.querySelectorAll('.pq-lines span')],steps=[...sec.querySelectorAll('.pq-steps li')],
  hub=sec.querySelector('.pq-hub'),wires=sec.querySelector('.pq-wires'),lIT=sec.querySelector('.l-it'),lOT=sec.querySelector('.l-ot');
const rm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const ease=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2,cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));
const NS='http://www.w3.org/2000/svg';
let G=null,W0=0,H0=0;
function geo(){
  ws.forEach(w=>{w.style.width='';w.style.height=''});
  const S=stage.getBoundingClientRect(),mob=innerWidth<=900;W0=ws[0].offsetWidth;H0=ws[0].offsetHeight;
  const pad=mob?8:16,hd=mob?40:46,gap=mob?6:10,lab=mob?16:20,W=S.width,H=S.height;
  const it=ws.filter(w=>w.classList.contains('it')),ot=ws.filter(w=>w.classList.contains('ot'));
  // IT lane
  const itY=hd+pad+lab,itH=mob?24:Math.round(H*.19),itW=(W-pad*2-gap*(it.length-1))/it.length;
  // hub
  const hubH=mob?34:44,hubY=itY+itH+(mob?12:24),hubW=Math.min(W-pad*2,mob?W-pad*2:W*.62),hubX=(W-hubW)/2;
  // OT lane
  const oc=mob?3:5,orows=Math.ceil(ot.length/oc),otY=hubY+hubH+(mob?12:24)+lab,
    otH=(H-otY-pad-gap*(orows-1))/orows,otW=(W-pad*2-gap*(oc-1))/oc;
  const T=new Map();
  it.forEach((w,i)=>T.set(w,{x:pad+i*(itW+gap),y:itY,w:itW,h:itH}));
  ot.forEach((w,i)=>{const r=Math.floor(i/oc),c=i%oc,n=Math.min(oc,ot.length-r*oc),off=(oc-n)*(otW+gap)/2;
    T.set(w,{x:pad+off+c*(otW+gap),y:otY+r*(otH+gap),w:otW,h:otH})});
  Object.assign(hub.style,{left:hubX+'px',top:hubY+'px',width:hubW+'px',height:hubH+'px'});
  lIT.style.left=lOT.style.left=pad+'px';lIT.style.top=(itY-lab)+'px';lOT.style.top=(otY-lab)+'px';
  // wires: IT bottoms → hub top, OT tops (first row) / row gaps → hub bottom
  wires.setAttribute('viewBox',`0 0 ${W} ${H}`);wires.innerHTML='';
  const path=(d,cls)=>{const p=document.createElementNS(NS,'path');p.setAttribute('d',d);if(cls)p.setAttribute('class',cls);wires.appendChild(p)};
  it.forEach((w,i)=>{const t=T.get(w),x1=t.x+t.w/2,y1=t.y+t.h,x2=hubX+hubW*(i+1)/(it.length+1),y2=hubY,my=(y1+y2)/2;
    path(`M${x1} ${y1}C${x1} ${my} ${x2} ${my} ${x2} ${y2}`)});
  ot.forEach((w,i)=>{const t=T.get(w),x1=t.x+t.w/2,y1=t.y,x2=hubX+hubW*(i+1)/(ot.length+1),y2=hubY+hubH,my=(y1+y2)/2;
    const fire=/Fire/.test(w.textContent);
    if(t.y>otY+1){ // second-row tiles route up the gutter beside their column
      const gx=t.x-gap/2;path(`M${x1} ${y1}V${y1-gap/2}H${gx}V${otY-gap}C${gx} ${my} ${x2} ${my} ${x2} ${y2}`,fire?'fire':'')}
    else path(`M${x1} ${y1}C${x1} ${my} ${x2} ${my} ${x2} ${y2}`,fire?'fire':'')});
  G=ws.map((w,i)=>{const k=mob?1:1.22,x=((+w.dataset.x/100)*k-(k-1)/2)*(W-W0),y=((+w.dataset.y/100)*k-(k-1)/2)*(H-H0);
    return{x,y,r:+w.dataset.r,t:T.get(w)}})}
function draw(){if(!G)geo();const r=sec.getBoundingClientRect(),tot=sec.offsetHeight-innerHeight;
  const p=rm?1:cl(-r.top/Math.max(1,tot));
  const m=ease(cl((p-.46)/.26));             // 0 scattered → 1 unified
  const jit=1-cl(p/.46);
  ws.forEach((w,i)=>{const g=G[i],t=g.t,dx=Math.sin(i*1.7)*14*jit,dy=Math.cos(i*1.3)*10*jit;
    const x=g.x+dx+(t.x-g.x-dx)*m,y=g.y+dy+(t.y-g.y-dy)*m,rot=g.r*(1-m);
    const ap=rm?1:ease(cl((p-i*.022)/.06)),pop=m>0?1:.85+.15*ap;
    w.style.width=(W0+(t.w-W0)*m)+'px';w.style.height=(H0+(t.h-H0)*m)+'px';
    w.style.opacity=ap;w.style.transform=`translate(${x}px,${y+(1-ap)*30}px) rotate(${rot}deg) scale(${pop})`;w.style.zIndex=m>.5?3:(i%5)+3});
  const f=cl((p-.5)/.16);frame.style.opacity=f;frame.style.transform=`scale(${.94+.06*f})`;
  const lane=cl((m-.55)/.35);[hub,lIT,lOT].forEach(e=>e.style.opacity=lane);wires.style.opacity=lane;
  sec.classList.toggle('ot',m>.55);sec.classList.toggle('uni',m>.85);sec.classList.toggle('act',p>.8);
  const ph=p<.3?0:p<.46?1:p<.74?2:3;lines.forEach((e,k)=>{e.classList.toggle('on',p>=k*.1);e.classList.toggle('dim',p>=(k+1)*.1)});phs.forEach((e,k)=>{e.classList.toggle('on',k===ph);e.classList.toggle('past',k<ph)});
  const st=p<.46?0:p<.6?1:p<.74?2:p<.86?3:4;steps.forEach((e,k)=>e.classList.toggle('on',k<st))}
let q=0;const tick=()=>{q=0;draw()};addEventListener('scroll',()=>{if(!q)q=requestAnimationFrame(tick)},{passive:true});
addEventListener('resize',()=>{G=null;draw()});draw()})();
