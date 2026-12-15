const {chromium}=require('playwright');const fs=require('fs');
const [,,mode,out,secs]=process.argv;const FPS=25;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:1920,height:1080}});
p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>console.log('console',m.text()));
await p.goto('file://'+__dirname+'/hero-city.html');
const n=mode==='preview'?1:Math.round(+secs*FPS);const times=mode==='preview'?[+secs]:[...Array(n).keys()].map(i=>i/FPS);
fs.mkdirSync(out,{recursive:true});const t0=Date.now();
for(let i=0;i<times.length;i++){const d=await p.evaluate(t=>{draw(t);return document.getElementById('c').toDataURL('image/jpeg',.95)},times[i]);
fs.writeFileSync(`${out}/f${String(i).padStart(4,'0')}.jpg`,Buffer.from(d.split(',')[1],'base64'));
if(i===0)console.log('first frame ms',Date.now()-t0);}
await b.close();})();
