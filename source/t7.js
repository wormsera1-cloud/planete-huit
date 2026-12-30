// équipes : deux téléphones, hors connexion, mauvais code
const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch();const ph=async n=>{const c=await b.newContext({viewport:{width:390,height:760}});const p=await c.newPage();p.on('pageerror',e=>console.log(n,'ERR',e.message));p.setDefaultTimeout(5000);await p.goto('file:///tmp/w/out/tst/index.html');await p.click('[data-a=jour]');return p};
const S=(p,n)=>p.screenshot({path:`/tmp/w/sh/e${n}.png`});const A=await ph('A'),B=await ph('B');await S(A,0);
await A.click('[data-a=tnew]');await A.fill('#tn','Les copains');await A.fill('#tp','Arthur');await S(A,1);await A.click('[data-a=tok]');await A.waitForSelector('.tcode');const code=await A.innerText('.tcode');console.log('code',code);await S(A,2);await A.click('.sheet .ic');
await B.click('[data-a=tjoin]');await B.fill('#tc','ZZZZZZ');await B.fill('#tp','Léa');await B.click('[data-a=tok]');await B.waitForTimeout(400);console.log('mauvais code :',await B.innerText('.toast'));await B.fill('#tc',code.toLowerCase());await B.click('[data-a=tok]');await B.waitForTimeout(600);
const done=(p,s)=>p.evaluate(s=>{E('jdone')(s,'🟩');E("go({s:'jour'})")},s);
await done(A,734);await A.waitForTimeout(500);console.log('B avant de jouer :',await (async()=>{await B.click('[data-a=tsync]');await B.waitForTimeout(500);return (await B.locator('.res').first().innerText()).replace(/\n/g,' ')})());await S(B,3);
await B.context().setOffline(true);await done(B,810);await B.waitForTimeout(500);console.log('B hors ligne :',await B.locator('text=Classement injoignable').count());await B.context().setOffline(false);await B.waitForTimeout(900);console.log('B en ligne :',(await B.locator('.res').first().innerText()).replace(/\n/g,' '));
await A.click('[data-a=tsync]');await A.waitForTimeout(500);await A.click('[data-a=twk][data-v="1"]');await S(A,4);console.log('A semaine :',(await A.locator('.res').first().innerText()).replace(/\n/g,' '));
// deuxième envoi du même téléphone refusé sans bloquer
await A.evaluate(()=>{E('M').eq.ok={};E('sync')(1)});await A.waitForTimeout(500);console.log('renvoi :',await A.innerText('.toast'),JSON.stringify(await A.evaluate(()=>E('M').eq.ok)));
await A.click('[data-a=tset]');await A.click('[data-a=tout]');await A.click('[data-a=toutok]');console.log('quitté',await A.locator('[data-a=tnew]').count());await b.close()})()
