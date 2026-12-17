
const SC=[[0,8.5],[8,17.5],[17,27.5],[27,36.5],[36,47.5],[47,56]];
const FADE=.5;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const eo=x=>1-Math.pow(1-x,3);
const eb=x=>{const c1=1.5,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const frames=[...document.querySelectorAll('.f')];
const tiles=[...document.querySelectorAll('#grid>div')];
const AMB=34*9+11;
tiles.forEach((d,i)=>{d.dataset.c=i==AMB?'#2db04b':d.style.background;d.style.boxShadow='none'});
const links=[...document.querySelectorAll('.lk')];
links.forEach(p=>{p.dataset.len=p.getTotalLength();p.dataset.dash=p.getAttribute('stroke-dasharray')||''});
const pk=[...document.querySelectorAll('#pkts circle')];
const rope=document.getElementById('rope'),rl=rope.getTotalLength();
const tl=document.getElementById('tline'),tll=tl.getTotalLength();
function pop(el,lt){const t0=parseFloat(el.dataset.in);const x=cl((lt-t0)/.5);
  el.style.opacity=eo(x);const s=.86+.14*eb(x);
  el.style.transform=`translateY(${(1-eo(x))*24}px) scale(${s})`;}
window.render=function(t){
  const stage=document.getElementById('stage');stage.style.transform=`scale(${innerWidth/1920})`;
  frames.forEach((f,i)=>{const [a,b]=SC[i];let o=0;
    if(t>=a&&t<=b){o=Math.min(cl((t-a)/FADE),i==SC.length-1?1:cl((b-t)/FADE));if(i==0)o=Math.min(1,cl((b-t)/FADE))}
    f.style.opacity=o;f.style.visibility=o>0?'visible':'hidden';
    const lt=t-a;f.querySelectorAll('[data-in]').forEach(el=>pop(el,lt));
    if(o>0)scene[i](lt,f)});
};
const blink=(t,k)=>(Math.sin(t*3+k*1.7)>-.2);
const scene=[
 (lt,f)=>{document.getElementById('pan1').style.transform=`scale(1.06) translateX(${40-lt*10}px)`;
   f.querySelectorAll('circle[fill="#2db04b"],g[fill="#2db04b"] circle').forEach((c,k)=>c.style.opacity=blink(lt,k)?1:.3)},
 (lt,f)=>{const x=cl((lt-2.4)/1.4);rope.style.strokeDashoffset=0;rope.style.opacity=eo(x);
   f.querySelectorAll('#u circle').forEach((c,k)=>c.style.opacity=blink(lt*1.3,k)?1:.35);
   f.querySelector('svg').style.transform=`scale(${1.02+lt*.004})`},
 (lt,f)=>{const x=cl((lt-1.5)/4.5);document.getElementById('temp').textContent=Math.round(23+8*io(x));
   tl.style.strokeDasharray=tll;tl.style.strokeDashoffset=tll*(1-io(x));
   const u=document.getElementById('upscard');const sh=cl((lt-5.2)/.8);if(lt>5.2&&lt<6)u.style.transform+=` translateX(${Math.sin(lt*60)*8*(1-sh)}px)`;
   const bz=document.getElementById('buzz');bz.style.opacity=lt>6.5?(Math.sin(lt*14)>0?1:.15):0;
   document.getElementById('eyesC').style.opacity=lt>7.8?0:1;document.getElementById('eyesO').style.opacity=lt>7.8?1:0;
   f.querySelector('svg').style.transform=`scale(${1+lt*.003})`},
 (lt,f)=>{links.forEach((p,k)=>{const L=+p.dataset.len,x=io(cl((lt-1.8-k*.35)/1));
     if(x<1){p.style.strokeDasharray=`${L*x} ${L}`}else{p.style.strokeDasharray=p.dataset.dash||'none'}});
   pk.forEach((c,k)=>{const p=links[[0,3,4,5][k]];const L=+p.dataset.len;const s=cl((lt-4.4)/.01);
     const u=((lt*.35+k*.27)%1);const pt=p.getPointAtLength(L*(1-u));c.setAttribute('cx',pt.x);c.setAttribute('cy',pt.y);c.style.opacity=s});},
 (lt,f)=>{tiles.forEach((d,i)=>{const r=Math.floor(i/34),c=i%34;const x=cl((lt-.4-(r+c)*.035)/.3);d.style.opacity=x;d.style.transform=`scale(${.6+.4*eo(x)})`;
     if(i==AMB){const a=lt>3.2;d.style.background=a?'#f2a93b':d.dataset.c;d.style.boxShadow=a?`0 0 0 ${4+4*Math.abs(Math.sin(lt*3))}px rgba(242,169,59,.35)`:'none'}});
   document.getElementById('bar').style.width=(72*io(cl((lt-4.7)/1.4)))+'%';
   document.getElementById('pue').textContent=(1.62-.14*io(cl((lt-7.2)/1.4))).toFixed(2);
   document.getElementById('panel').style.transform+=` scale(${1+lt*.002})`},
 (lt,f)=>{const z=document.getElementById('zz');z.style.transform=`translateY(${-((lt*20)%40)}px)`;z.style.opacity=.6+.4*Math.sin(lt*2)},
];
