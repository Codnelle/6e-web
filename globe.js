// Presence globe: dotted land, the 18 countries lit in green, slow rotation, hover a country pill to fly to it.
(()=>{const host=document.getElementById('globe');if(!host)return;
const cv=document.createElement('canvas');host.appendChild(cv);const x=cv.getContext('2d');
const lab=document.createElement('div');lab.className='gl-lab';host.appendChild(lab);
const rm=matchMedia('(prefers-reduced-motion:reduce)').matches;
let D=null,W=0,R=0,dpr=1,rot=-75,tilt=16,target=null,vis=false,drag=null,cur=0,lastSwitch=0,hover=-1;
const rad=Math.PI/180;
function size(){const r=host.getBoundingClientRect();dpr=Math.min(devicePixelRatio||1,2);W=r.width;cv.width=W*dpr;cv.height=W*dpr;cv.style.width=cv.style.height=W+'px';R=W*.46}
function proj(lat,lon){const l=(lon+rot)*rad,p=lat*rad,t=tilt*rad;
  let X=Math.cos(p)*Math.sin(l),Y=Math.sin(p),Z=Math.cos(p)*Math.cos(l);
  const y2=Y*Math.cos(t)-Z*Math.sin(t),z2=Y*Math.sin(t)+Z*Math.cos(t);return [W/2+X*R,W/2-y2*R,z2]}
function draw(ts){requestAnimationFrame(draw);if(!D||!vis)return;
  if(target){const d=((target-rot+540)%360)-180;rot+=d*.06;if(Math.abs(d)<.3)target=null}else if(!drag&&!rm)rot+=.05;
  if(!drag&&hover<0&&ts-lastSwitch>2600){cur=(cur+1)%D.pins.length;lastSwitch=ts;
    const p=D.pins[cur];const [,,z]=proj(p[1],p[2]);if(z<.25)target=-p[2]}
  x.setTransform(dpr,0,0,dpr,0,0);x.clearRect(0,0,W,W);
  const g=x.createRadialGradient(W*.42,W*.38,R*.1,W/2,W/2,R);g.addColorStop(0,'rgba(40,70,170,.35)');g.addColorStop(1,'rgba(10,22,80,.15)');
  x.fillStyle=g;x.beginPath();x.arc(W/2,W/2,R,0,7);x.fill();x.strokeStyle='rgba(120,150,230,.18)';x.lineWidth=1;x.stroke();
  const s=Math.max(1,R/150);
  for(const d of D.dots){const [px,py,z]=proj(d[0],d[1]);if(z<=0)continue;const a=.25+z*.75;
    if(d[2]>=0){x.fillStyle=d[2]===(hover>=0?hover:cur)?`rgba(140,255,160,${a})`:`rgba(82,213,106,${a*.9})`;x.fillRect(px-s*.9,py-s*.9,s*1.8,s*1.8)}
    else{x.fillStyle=`rgba(150,170,230,${a*.6})`;x.fillRect(px-s*.6,py-s*.6,s*1.2,s*1.2)}}
  const k=hover>=0?hover:cur,p=D.pins[k],[px,py,z]=proj(p[1],p[2]);
  if(z>0){const ph=(ts%1600)/1600;x.strokeStyle=`rgba(82,213,106,${(1-ph)*.9})`;x.lineWidth=1.5;x.beginPath();x.arc(px,py,4+ph*18,0,7);x.stroke();
    x.fillStyle='#fff';x.beginPath();x.arc(px,py,3,0,7);x.fill();
    lab.textContent=p[0];lab.style.transform=`translate(${px+12}px,${py-12}px)`;lab.style.opacity=1}else lab.style.opacity=0;
  document.querySelectorAll('.crow-t span').forEach(sp=>sp.classList.toggle('lit',sp.textContent===p[0]))}
fetch(host.dataset.src).then(r=>r.json()).then(j=>{D=j;size();requestAnimationFrame(draw)});
addEventListener('resize',()=>{if(D)size()});
new IntersectionObserver(e=>{vis=e[0].isIntersecting},{threshold:.05}).observe(host);
cv.addEventListener('pointerdown',e=>{drag={x:e.clientX,y:e.clientY,r:rot,t:tilt};cv.setPointerCapture(e.pointerId);target=null});
cv.addEventListener('pointermove',e=>{if(!drag)return;rot=drag.r+(e.clientX-drag.x)*.35;tilt=Math.max(-40,Math.min(40,drag.t-(e.clientY-drag.y)*.25))});
cv.addEventListener('pointerup',()=>drag=null);
document.querySelectorAll('.crow-t span').forEach(sp=>{sp.addEventListener('mouseenter',()=>{if(!D)return;const i=D.pins.findIndex(p=>p[0]===sp.textContent);if(i<0)return;hover=i;target=-D.pins[i][2]});
  sp.addEventListener('mouseleave',()=>{if(hover>=0){cur=hover;lastSwitch=performance.now()}hover=-1})});
})();
