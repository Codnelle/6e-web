// Homepage problem section: scattered app windows converge into one UNiLENZ view as you scroll
(()=>{const sec=document.querySelector('[data-pq]');if(!sec)return;
const stage=sec.querySelector('.pq-stage'),frame=sec.querySelector('.pq-frame'),ws=[...sec.querySelectorAll('.pq-w')],
  phs=[...sec.querySelectorAll('.pq-ph')],lines=[...sec.querySelectorAll('.pq-lines span')],steps=[...sec.querySelectorAll('.pq-steps li')];
const rm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const ease=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2,cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));
let G=null;
function geo(){const S=stage.getBoundingClientRect(),w0=ws[0].offsetWidth,h0=ws[0].offsetHeight,mob=innerWidth<=900;
  const cols=mob?3:4,rows=Math.ceil(ws.length/cols),pad=mob?8:14,hd=mob?40:46,gap=mob?6:10;
  const cw=(S.width-pad*2-gap*(cols-1))/cols,ch=(S.height-hd-pad*2-gap*(rows-1))/rows;
  G=ws.map((w,i)=>{const k=mob?1:1.22,x=((+w.dataset.x/100)*k-(k-1)/2)*(S.width-w0),y=((+w.dataset.y/100)*k-(k-1)/2)*(S.height-h0);
    return{x,y,r:+w.dataset.r,tx:pad+(i%cols)*(cw+gap),ty:hd+pad+Math.floor(i/cols)*(ch+gap),sx:cw/w0,sy:ch/h0}})}
function draw(){if(!G)geo();const r=sec.getBoundingClientRect(),tot=sec.offsetHeight-innerHeight;
  const p=rm?1:cl(-r.top/Math.max(1,tot));
  const m=ease(cl((p-.46)/.26));             // 0 scattered → 1 unified
  const jit=1-cl(p/.46);                       // windows drift slightly while scattered
  ws.forEach((w,i)=>{const g=G[i],dx=Math.sin(i*1.7)*14*jit,dy=Math.cos(i*1.3)*10*jit;
    const x=g.x+dx+(g.tx-g.x-dx)*m,y=g.y+dy+(g.ty-g.y-dy)*m,sx=1+(g.sx-1)*m,sy=1+(g.sy-1)*m,rot=g.r*(1-m);
    const ap=rm?1:ease(cl((p-i*.022)/.06)),pop=.85+.15*ap;w.style.opacity=ap;w.style.transform=`translate(${x}px,${y+(1-ap)*30}px) rotate(${rot}deg) scale(${sx*(m>0?1:pop)},${sy*(m>0?1:pop)})`;w.style.zIndex=m>.5?2:(i%5)+2});
  frame.style.opacity=cl((p-.5)/.16);frame.style.transform=`scale(${.94+.06*cl((p-.5)/.16)})`;
  sec.classList.toggle('uni',m>.85);
  const ph=p<.3?0:p<.46?1:p<.74?2:3;lines.forEach((e,k)=>{e.classList.toggle('on',p>=k*.1);e.classList.toggle('dim',p>=(k+1)*.1)});phs.forEach((e,k)=>{e.classList.toggle('on',k===ph);e.classList.toggle('past',k<ph)});
  const st=p<.46?0:p<.6?1:p<.74?2:p<.86?3:4;steps.forEach((e,k)=>e.classList.toggle('on',k<st))}
let q=0;const tick=()=>{q=0;draw()};addEventListener('scroll',()=>{if(!q)q=requestAnimationFrame(tick)},{passive:true});
addEventListener('resize',()=>{G=null;draw()});draw()})();
