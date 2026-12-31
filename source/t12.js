// challenge : trois téléphones dans le même salon
const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch();const U='file:///tmp/w/out/tst/index.html',P={};
const S=(n,k)=>P[n].screenshot({path:`/tmp/w/sh/s${k}.png`});const O=async w=>{for(const n in P)if(await P[n].evaluate(()=>[...document.querySelectorAll('.scr,.play,.sheet>div,.fly,.pass')].some(e=>e.scrollWidth>e.clientWidth+1)))console.log(w,n,'déborde')};
for(const n of ['Arthur','Léa','Tom']){const c=await b.newContext({viewport:{width:390,height:852}});const p=P[n]=await c.newPage();p.on('pageerror',e=>console.log(n,'ERR',e.message));p.setDefaultTimeout(12000);await p.goto(U)}
const {Arthur:A,'Léa':B,Tom:C}=P;await S('Arthur','00');console.log('accueil tient',await A.evaluate(()=>{const s=document.querySelector('.scr')||document.querySelector('#app');return s.scrollHeight<=s.clientHeight+1}));
await A.click('[data-a=cha]');await S('Arthur','01');await A.fill('#sp','Arthur');await A.click('[data-a=snew]');await A.waitForSelector('.scd');const code=await A.innerText('.scd div b');console.log('code',code);
await B.click('[data-a=cha]');await B.fill('#sp','Léa');await B.fill('#sc','QQQQ');await B.click('[data-a=sjoin]');await B.waitForTimeout(500);console.log('mauvais :',await B.innerText('.toast'));
for(const p of [B,C]){if(p===C){await p.click('[data-a=cha]');await p.fill('#sp','Tom')}await p.fill('#sc',code.toLowerCase());await p.click('[data-a=sjoin]');await p.waitForSelector('.scd')}
await A.waitForFunction(()=>document.querySelectorAll('.spl>div').length===3);await S('Arthur','02');await O('salon');
const all=[A,B,C],play=async(p,how,brk)=>{const g=await p.evaluate(()=>E('M').sl.p.g);
 if(g[0]==='g'){if(g[2]===2){for(let i=0;i<8;i++){await p.locator('[data-a=chip]:not(.used)').first().click();await p.locator('[data-a=slot]:not(.done)').nth(how%2?0:7-i).click()}await p.click('[data-a=valid]')}
  else for(let i=0;i<8;i++){if(brk&&i===3){await p.reload();await p.click('[data-a=cha]');await p.click('[data-a=sres1]');await p.waitForTimeout(600)}const L=p.locator('button.slot');await L.nth(how===1?(await L.count())-1:0).click();await p.waitForTimeout(1900)}}
 else if(g[0]==='q')for(let i=0,n=await p.evaluate(()=>E('M').sg.q.length);i<n;i++){if(brk&&i===4){await p.click('.top .ic,[data-a=squit]');await p.click('[data-a=sres1]')}const t=await p.evaluate(()=>{const g=E('M').sg;return g.q[g.a.length].t});if(await p.locator('#jy').count()){if(how===2&&i%3===0)await p.click('[data-a=jans]');else{const l=await p.evaluate(t=>E('Q')[E('M').sg.k].lab(t),t);await p.fill('#jy',l);if(i===1&&how===1)await S('Léa','6'+k);await p.locator(`#sg [data-t="${t}"]`).click()}}else await p.locator(how===2&&i%3===0?`[data-a=jans]:not([data-t="${t}"])`:`[data-a=jans][data-t="${t}"]`).first().click();await p.waitForTimeout(80+how*300);await p.click('[data-a=jnext]')}
 else for(let i=0;i<7;i++){const n=await p.evaluate(h=>{const g=E('M').sg,F=FUS[E('D').u],q=F.q[g.q[g.a.length]];return F.n[q[3][h*3%q[3].length]][0]},how);await p.fill('#fi',n);await p.keyboard.press('Enter');await p.waitForTimeout(150);await p.click('[data-a=fnext]')}
 await p.waitForFunction(()=>E('V').s==='sres')};
const key=p=>p.evaluate(()=>{const g=E('M').sg;return JSON.stringify([g.cats||g.q,g.runs&&g.runs[0].ct])});
let k=+process.argv[3];const press=(w,t)=>w.click(t);
for(const pick of [process.argv[2]]){const who=all[k%3];const [u,how,x]=pick.split(':');
 if(u==='x')await who.click('[data-a=shas]');else{await who.click(u==='f'?'[data-a=sfu]':`[data-a=sgu][data-u=${u}]`);await who.waitForTimeout(150);await S(['Arthur','Léa','Tom'][k%3],'7'+k);
 if(u==='f'){await who.click(`[data-a=uni][data-u=${how}]`);await who.click('[data-a=sfl]')}
 else{if(x)await who.click(`[data-a=deck][data-d=${x}]`);
  if(how==='pick'){await who.click('[data-a=opt][data-k=style][data-v="1"]');await who.click('[data-a=opts]');if(await who.locator('[data-k=more][data-v="1"]').count())await who.click('[data-k=more]');await who.click('[data-a=opt][data-k=reg][data-v="1"]');await S(['Arthur','Léa','Tom'][k%3],'8'+k);await who.click('.sheet .ic');await who.click('[data-a=pick]');for(let i=0;i<8;i++)await who.locator('[data-a=tog]').nth(i*3).click()}
  else if(how==='pre'){await who.click('[data-a=opt][data-k=style][data-v="2"]');await who.click('[data-a=grilles]');await who.locator('[data-a=pre]').nth(1).click()}
  else if(how==='rnd')await who.click('[data-a=rnd]');
  else{await who.click('[data-a=jeux]');if(how==='flag'){await who.click('[data-k=qtype][data-v="1"]');await who.click('[data-k=qlen][data-v="1"]')}}
  await S(['Arthur','Léa','Tom'][k%3],'9'+k);if(['pick','pre','rnd'].includes(how))await who.click('.foot [data-a=start]');else await who.click(`[data-a=quiz][data-k=${how}]`)}}
 const g=['x'];const t=[];await Promise.all(all.map(async(p,i)=>{await p.waitForFunction(()=>E('V').s==='sgo');if(i===2&&k===3)await S('Tom','04');await p.waitForFunction(()=>E('SL')&&E('M').sg);t[i]=Date.now()}));console.log(pick,'écart départ',Math.max(...t)-Math.min(...t),'ms, même partie',new Set(await Promise.all(all.map(key))).size===1);
 await A.waitForTimeout(500);await S('Léa','1'+k);
 await play(B,1);await S('Léa','2'+k);await Promise.all([play(A,0,true),play(C,2)]);await A.waitForTimeout(4500);
 const R=await Promise.all(all.map(p=>p.evaluate(()=>[document.querySelector('.verdict').textContent,...[...document.querySelector('.res').querySelectorAll('.li')].map(e=>e.innerText.replace(/ \(toi\)/,'').replace(/\s+/g,' '))].join(' | '))));console.log(R[0]);if(new Set(R).size>1)console.log('DIFFERENT',R);
 await S('Arthur','3'+k);await A.evaluate(()=>document.querySelector('.scr').scrollTop=430);await S('Arthur','4'+k);await O(pick);
 if(await A.locator('[data-a=smine]').count()){await A.click('[data-a=smine]');await A.waitForTimeout(200);await S('Arthur','5'+k);await A.locator('.foot [data-a=sres]').click()}k++}
if(process.argv[3]!=='3')return b.close();
// rejouer, relance pendant une partie, départ d'un joueur
await C.click('[data-a=sagain]');await A.waitForFunction(()=>E('SL'));await B.waitForFunction(()=>E('SL'));await A.click('[data-a=squit]');await A.waitForTimeout(4200);await A.click('[data-a=shas]');await A.waitForTimeout(300);console.log('prévient :',await A.locator('.sheet').count()&&(await A.innerText('.sheet p')));await S('Arthur','60');await A.click('[data-a=sforce]');await B.waitForFunction(()=>E('V').s==='sgo');console.log('relancé pour tous');
await B.waitForFunction(()=>E('SL'));await B.context().setOffline(true);await B.waitForTimeout(500);await B.context().setOffline(false);
await A.waitForFunction(()=>E('SL'));await A.evaluate(()=>E('ACT').squit());await A.click('[data-a=sout]');await A.click('[data-a=soutok]');console.log('quitté',await A.locator('[data-a=cha]').count());await S('Arthur','61');await b.close()})().catch(e=>{console.log(e.message);process.exit(1)})
