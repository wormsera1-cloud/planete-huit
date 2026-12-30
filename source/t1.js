const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch();
const run=async(tag,fn)=>{const c=await b.newContext({viewport:{width:390,height:760}});const p=await c.newPage();p.on('pageerror',e=>console.log(tag,'ERR',e.message));p.setDefaultTimeout(6000);
 const S=n=>p.screenshot({path:`/tmp/w/sh/${tag}${n}.png`});try{await p.goto('file:///tmp/w/out/art/index.html');await p.click('[data-a=gu][data-u=geo]');await fn(p,S)}catch(e){console.log(tag,e.message.split('\n')[0]);await S('X')}
 if(await p.evaluate(()=>document.documentElement.scrollWidth>390||[...document.querySelectorAll('.scr,.play,.sheet>div')].some(e=>e.scrollWidth>e.clientWidth+1)))console.log(tag,'déborde');await c.close()};
const st=p=>p.evaluate(()=>JSON.parse(localStorage.planete8));
await Promise.all([
run('1day',async(p,S)=>{await p.click('[data-a=opts]');await p.click('[data-k=style][data-v="2"]');await p.click('.sheet .ic');await p.click('[data-a=opts]');await p.click('[data-k=more]');await p.click('[data-k=hide][data-v="1"]');await p.click('[data-k=mode][data-v="1"]');await p.click('.sheet .ic');await p.click('[data-a=day]');await S(1);await p.click('[data-a=start]');await p.waitForTimeout(700);
 const g=(await st(p)).game;console.log('jour',g.style,g.hide,g.joker,g.names.length,g.lvl);await S(2);
 for(let i=0;i<3;i++){await p.locator('button.slot').first().click();if(i==1){await p.waitForTimeout(1200);await S(3)}await p.waitForTimeout(1800)}
 await p.reload();await p.click('[data-a=gu][data-u=geo]');if(await p.locator('text=En cours, à terminer').count()!==1)console.log('pas en cours');
 // autre partie entre-temps
 await p.click('[data-a=rnd]');await p.click('[data-a=start]');await p.waitForTimeout(700);await p.click('[data-a=gr]');await p.click('[data-a=day]');await p.waitForTimeout(700);console.log('reprise pos',(await st(p)).dgs.geo.runs[0].pos,(await st(p)).game.day);
 for(let i=3;i<8;i++){await p.locator('button.slot').first().click();await p.waitForTimeout(i==7?2500:1800)}await S(4);console.log('fin',await p.locator('.foot').innerText());await p.locator('.scr').evaluate(e=>e.scrollTop=9999);await S(5);
 await p.click('.top [data-a=gr]');await p.click('[data-a=day]');console.log('retour jour ->',await p.locator('.foot').innerText());await p.click('[data-a=sendday]');await p.waitForTimeout(200);console.log(await p.locator('.sheet textarea').count()?await p.inputValue('.sheet textarea'):await p.evaluate(()=>navigator.clipboard.readText().catch(e=>'copié ?')))}),
run('1fav',async(p,S)=>{await p.click('[data-a=rnd]');await S(1);await p.locator('.ib').first().click();await p.waitForTimeout(300);await S(2);await p.locator('.sheet [data-v="-1"]').click();await p.waitForTimeout(200);await S(3);await p.click('.sheet .ic');
 await p.locator('.ib').nth(1).click();await p.locator('.sheet [data-v="1"]').click();await p.click('.sheet .ic');const f=(await st(p)).fav;console.log(f);
 const r=await p.evaluate(()=>1);await p.click('[data-a=start]');await p.waitForTimeout(700);await S(4);await p.locator('.ib').nth(2).click();await p.waitForTimeout(300);await S(5);await p.click('.sheet .ic');
 for(let i=0;i<8;i++){await p.locator('button.slot').first().click();await p.waitForTimeout(i==7?2500:1800)}await p.locator('.scr').evaluate(e=>e.scrollTop=9999);await S(6);await p.click('.top [data-a=gr]');await S(7);await p.click('[data-a=mycats]');await p.waitForTimeout(300);await S(8);
 // statistiques de tirage
 await p.click('.sheet .ic');const ex=Object.keys(f);let nf=0,ne=0;for(let k=0;k<150;k++){await p.evaluate(()=>{document.querySelector('[data-a=rnd]')?.click();document.querySelector('[data-a=reroll]')?.click()});const ids=await p.evaluate(()=>[...document.querySelectorAll('.cat')].map(e=>DATA.cats[e.dataset.c].id));for(const i of ids){if(f[i]===1)nf++;if(f[i]===-1)ne++}}console.log('sur 150 tirages : favorite',nf,'exclue',ne)}),
run('1inv',async(p,S)=>{await p.click('[data-a=opts]');await p.click('[data-k=style][data-v="1"]');await p.click('.sheet .ic');await p.click('[data-a=grilles]');await p.click('[data-a=pre]');await p.click('[data-a=start]');await p.waitForTimeout(700);await S(1);await p.click('.hud [data-a=gr]');await p.click('[data-a=opts]');await p.click('[data-k=style][data-v="2"]');await p.click('.sheet .ic');await p.click('[data-a=grilles]');await p.click('[data-a=pre]');await p.click('[data-a=start]');await S(2);await p.click('.hud [data-a=gr]');await p.click('[data-a=pick]');await S(3)})
]);await b.close()})()
