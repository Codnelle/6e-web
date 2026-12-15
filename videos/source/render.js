const {chromium}=require('playwright');const fs=require('fs');
const [,,mode,out]=process.argv;const FPS=30;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.goto('file://'+__dirname+'/hero-scene.html');
const times=mode==='preview'?[0,3,6.5,9]:[...Array(12*FPS).keys()].map(i=>i/FPS);
fs.mkdirSync(out,{recursive:true});
for(let i=0;i<times.length;i++){const d=await p.evaluate(t=>{draw(t);return document.getElementById('c').toDataURL('image/png')},times[i]);
fs.writeFileSync(`${out}/f${String(i).padStart(4,'0')}.png`,Buffer.from(d.split(',')[1],'base64'));}
await b.close();})();
