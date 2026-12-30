const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch();const U='file:///tmp/w/out/art/index.html';
const run=async(tag,fn)=>{const c=await b.newContext({viewport:{width:390,height:760}});const p=await c.newPage();p.on('pageerror',e=>console.log(tag,'ERR',e.message));p.setDefaultTimeout(6000);
 const S=n=>p.screenshot({path:`/tmp/w/sh/${tag}${n}.png`});const O=async w=>{if(await p.evaluate(()=>document.documentElement.scrollWidth>390||[...document.querySelectorAll('.scr,.play,.sheet>div')].some(e=>e.scrollWidth>e.clientWidth+1)))console.log(tag,w,'déborde')};
 try{await p.goto(U);await p.waitForTimeout(300);await fn(p,S,O)}catch(e){console.log(tag,e.message.split('\n')[0]);await S('X')}await c.close()};
const D={mix:'an',mam:'an',oi:'an',foot:'sp',ten:'sp',bas:'sp',f1:'sp',vil:'geo'};
await Promise.all(Object.entries(D).map(([d,u],k)=>run('d'+d,async(p,S,O)=>{
 await p.click(`[data-a=gu][data-u=${u}]`);await p.click(`.dk [data-d=${d}]`);await S(0);await O('accueil');
 const st=k%3;await p.click('[data-a=opts]');await p.click(`[data-k=style][data-v="${st}"]`);await p.click('[data-k=more]');await O('reglages');await S('r');await p.click('.sheet .ic');await p.click('[data-a=grilles]');await S('g');await p.click('[data-a=pre]');await O('setup');await p.click('[data-a=start]');await p.waitForTimeout(700);await S(1);await O('jeu');
 if(st===2){for(let i=0;i<8;i++){await p.locator('[data-a=chip]:not(.used)').first().click();await p.locator('[data-a=slot]:not(.done)').first().click()}await p.click('[data-a=valid]');await p.waitForTimeout(300)}
 else for(let i=0;i<8;i++){await p.locator('button.slot').first().click();await p.waitForTimeout(i==7?2500:1800)}
 await S(2);await O('fin');await p.locator('.res [data-a=detail]').first().click();await p.waitForTimeout(300);await O('info');await p.click('.sheet .ic');await p.click('.top [data-a=gr]');
 await p.click('[data-a=pays]');await S(3);await O('liste');await p.locator('.cat[data-a=country]').nth(5).click();await p.waitForTimeout(300);await S(4);await O('fiche');await p.click('.sheet .ic');
 await p.click('.top [data-a=gr]');await p.click('[data-a=jeux]');await S(5);await O('jeux');for(const q of await p.locator('[data-a=quiz]').evaluateAll(l=>l.map(x=>x.dataset.k))){await p.click(`[data-a=quiz][data-k=${q}]`);await p.waitForTimeout(100);await S('q'+q);await O('q'+q);const n=await p.locator('.ansb,.duel button').count();if(n<2)console.log(d,q,'réponses',n);await p.locator('[data-a=ans]').first().click();await p.waitForTimeout(100);await O('r'+q);await p.click('.hud [data-a=jeux]')}
 await p.click('.top [data-a=gr]');await p.click('[data-a=ranks]');await O('ranks');await S('k');await p.click('.top [data-a=gr]');await p.click('[data-a=day]');await p.click('[data-a=start]');await p.waitForTimeout(700);const m=await p.evaluate(()=>{const s=JSON.parse(localStorage.planete8);return[s.game.deck,s.game.day,s.game.style,Object.keys(s.dgs).join()].join(' ')});console.log(d,'jour',m);await p.reload();await p.waitForTimeout(200);
})));await b.close()})()
