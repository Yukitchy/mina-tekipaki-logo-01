// 撮影: (python3 -m http.server 8841 --bind 127.0.0.1 &) ; node tools/shot.js
const {chromium}=require(process.env.HOME+'/.dev-browser/node_modules/playwright-core');
const U='http://127.0.0.1:8841/';
(async()=>{const b=await chromium.launch({channel:'chrome'});
for(const [w,h,d] of [[1440,900,'pc'],[390,844,'sp']]){const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});
 await p.goto(U,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);
 console.log(d,'横はみ出し',await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth));
 await p.screenshot({path:`shots/board-${d}.png`,fullPage:true});
 if(d==='pc')for(let i=1;i<=10;i++)await p.locator('#a'+i).screenshot({path:`shots/${i}.png`});
 await p.close()}
const p=await b.newPage({viewport:{width:1200,height:630}});await p.goto(U,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);
await p.screenshot({path:'shots/og.jpg',type:'jpeg',quality:88});await b.close()})();
