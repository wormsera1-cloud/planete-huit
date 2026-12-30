// jeu du jour : un parcours complet par genre, plus équipes ; node t6.js
const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch();const U='file:///tmp/w/out/tst/index.html';
const ctx=async(tag,time)=>{const c=await b.newContext({viewport:{width:390,height:760}});if(time)await c.clock.install({time});const p=await c.newPage();p.on('pageerror',e=>console.log(tag,'ERR',e.message));p.setDefaultTimeout(5000);await p.goto(U);return p};
const S=(p,n)=>p.screenshot({path:`/tmp/w/sh/j${n}.png`});const O=async(p,w)=>{if(await p.evaluate(()=>[...document.querySelectorAll('.scr,.play,.sheet>div,.fly')].some(e=>e.scrollWidth>e.clientWidth+1)))console.log(w,'déborde')};
const p0=await ctx('cal');
const cal=await p0.evaluate(()=>{const o=[];for(let i=0;i<72;i++){const d=new Date(2026,11,30+i,12);const t=d.getFullYear()*1e4+(d.getMonth()+1)*100+d.getDate();const j=E('jour')(t);o.push([+d,j.join('-'),E('JU')(j)])}return o});
console.log(cal.slice(0,14).map(x=>x[1]).join(' | '));let rep=0;for(let i=1;i<cal.length;i++)if(cal[i][2]===cal[i-1][2]&&cal[i][1][0]===cal[i-1][1][0])rep++;console.log('72 jours, jeux distincts',new Set(cal.map(x=>x[1])).size,'voisins trop semblables',rep);
const seen={};for(const c of cal){seen[c[1]]=seen[c[1]]||c[0]}
const one=async([id,time],k)=>{const p=await ctx(id,new Date(time));try{await p.click('[data-a=jour]');await O(p,id+' avant');if(k<3)await S(p,id+'0');await p.click('[data-a=jplay]');await p.waitForTimeout(500);
 if(id[0]==='q'){for(let i=0;i<10;i++){const good=await p.evaluate(()=>{const g=E('M').jq;return[g.q.length,g.q[g.a.length].t,g.q[g.a.length].o.length]});if(i===0&&good[0]!==10)console.log(id,'questions',good[0]);if(good[2]<2)console.log(id,'choix',good[2]);
   if(i===4){await p.reload();await p.click('[data-a=jour]');await p.click('[data-a=jplay]')}
   if(i===2){await S(p,id+'1');await p.locator(`[data-a=jans]:not([data-t="${good[1]}"])`).first().click()}else await p.click(`[data-a=jans][data-t="${good[1]}"]`);await O(p,id);await p.waitForTimeout(50);await p.click('[data-a=jnext]')}}
 else if(id[0]==='f'){for(let i=0;i<7;i++){const n=await p.evaluate(()=>{const g=E('M').jf,F=FUS[E('D').u],q=F.q[g.q[g.a.length]];return F.n[q[3][q[3].length>>1]][0]});await p.fill('#fi',n);await p.keyboard.press('Enter');await p.waitForTimeout(100);if(i===2){await p.reload();await p.click('[data-a=jour]');await p.click('[data-a=jplay]');continue}await p.click('[data-a=fnext]')}}
 else{const st=+id.slice(-1);if(st===2){for(let i=0;i<8;i++){await p.locator('[data-a=chip]:not(.used)').first().click();await p.locator('[data-a=slot]:not(.done)').first().click()}await p.click('[data-a=valid]');await p.waitForTimeout(400)}else for(let i=0;i<8;i++){if(i===3){await p.reload();await p.click('[data-a=jour]');await p.click('[data-a=jplay]');await p.waitForTimeout(700)}await p.locator('button.slot').first().click();await p.waitForTimeout(i===7?2600:1900)}
  await S(p,id+'1');await p.click('.foot [data-a=jour]')}
 const r=await p.evaluate(()=>{const h=E('M').jh,k=Object.keys(h);return[k.length,h[k[0]].p,h[k[0]].x]});console.log(id,r.join(' '));await O(p,id+' fin');await S(p,id+'2');if(await p.locator('[data-a=jplay]').count())console.log(id,'rejouable !');
 const rv=p.locator('[data-a=jgrid],[data-a=jfus]');if(await rv.count()){await rv.click();await p.waitForTimeout(100);await O(p,id+' revoir');await p.click('.top .ic')}
 await p.reload();await p.click('[data-a=jour]');if(await p.locator('[data-a=jplay]').count())console.log(id,'rejouable après relance !')}catch(e){console.log(id,e.message.split('\n')[0]);await S(p,'X'+id)}await p.context().close()};
const L=Object.entries(seen);const W=async()=>{for(let k;L.length;){k=L.length;await one(L.shift(),24-k)}};await Promise.all([1,2,3,4,5,6].map(W));await b.close()})()
