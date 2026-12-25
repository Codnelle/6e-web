// Homepage problem section: every system in one UNiLENZ view, drawn once. Nothing moves with the scroll.
// In the unified view, enterprise IT systems sit in a top lane as software, physical (OT) systems
// become the machines themselves in a bottom lane, and both wire into the UNiLENZ hub between them.
(()=>{const sec=document.querySelector('[data-pq]');if(!sec)return;
const stage=sec.querySelector('.pq-stage'),frame=sec.querySelector('.pq-frame'),ws=[...sec.querySelectorAll('.pq-w')],
  hub=sec.querySelector('.pq-hub'),wires=sec.querySelector('.pq-wires'),lIT=sec.querySelector('.l-it'),lOT=sec.querySelector('.l-ot');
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
function draw(){geo();ws.forEach((w,i)=>{const t=G[i].t;Object.assign(w.style,{width:t.w+'px',height:t.h+'px',transform:`translate(${t.x}px,${t.y}px)`,opacity:1,zIndex:3})});
  [frame,hub,lIT,lOT,wires].forEach(e=>e.style.opacity=1);frame.style.transform='none'}
let q=0;addEventListener('resize',()=>{cancelAnimationFrame(q);q=requestAnimationFrame(draw)});draw();addEventListener('load',draw)})();
