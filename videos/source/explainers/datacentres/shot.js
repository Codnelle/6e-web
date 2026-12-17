const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.goto('file://'+__dirname+'/frames.html');await p.waitForTimeout(2500);
for(let i=1;i<=6;i++){await p.locator('#f'+i).screenshot({path:__dirname+'/f'+i+'.png'})}await b.close()})();
