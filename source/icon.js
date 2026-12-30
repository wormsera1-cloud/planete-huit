const {chromium}=require('/opt/node22/lib/node_modules/playwright'),fs=require('fs');
(async()=>{const h=fs.readFileSync('/tmp/w/build/app.js','utf8').match(/const HERO=`(.*?)`;/s)[1].replace('viewBox="0 0 390 212" preserveAspectRatio="xMidYMid slice"','viewBox="178 -2 228 228"').replace('M0 0h390v212H0z','M0 -20h420v260H0z');
const b=await chromium.launch();for(const s of[180,512]){const p=await b.newPage({viewport:{width:s,height:s}});await p.setContent(`<body style="margin:0;font-family:sans-serif">${h.replace('<svg','<svg style="display:block;width:100vw;height:100vh"')}`);await p.screenshot({path:`/tmp/w/out/pwa/icon-${s}.png`});await p.close()}
const http=require('http'),path=require('path');const T={'.html':'text/html','.js':'text/javascript','.png':'image/png','.webmanifest':'application/manifest+json'};
const srv=http.createServer((q,r)=>{const f='/tmp/w/out/pwa'+(q.url==='/'?'/index.html':q.url.split('?')[0]);if(!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':T[path.extname(f)]});r.end(fs.readFileSync(f))}).listen(8123);
const c=await b.newContext({viewport:{width:390,height:760}}),p=await c.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('http://localhost:8123/');await p.evaluate(()=>navigator.serviceWorker.ready);await p.waitForTimeout(800);
srv.closeAllConnections();await new Promise(r=>srv.close(r));await c.setOffline(true);await p.reload();console.log('hors ligne:',await p.locator('h1').innerText());
await p.click('[data-a=pre]');await p.click('[data-a=start]');await p.waitForTimeout(700);console.log('partie hors ligne:',await p.locator('button.slot').count());
// force brute contre l'optimal affiché
await p.addScriptTag({content:'0'});
const src=fs.readFileSync('/tmp/w/build/app.js','utf8');const d=JSON.parse(fs.readFileSync('/tmp/w/out/pwa/index.html','utf8').match(/const DATA=(.*?);<\/script>/s)[1]);
const CA=d.cats;for(const c of CA){const l=c.v.map((v,i)=>[v,i]).filter(x=>x[0]!=null&&!(c.z&&x[0]<=0)).sort((a,b)=>c.asc?a[0]-b[0]:b[0]-a[0]);c.r=Array(197).fill(null);l.forEach(([v,i],k)=>c.r[i]=k&&l[k-1][0]===v?c.r[l[k-1][1]]:k+1)}
const pts=(c,t)=>Math.min(100,CA[c].r[t]??100);const optimal=eval('('+src.match(/function optimal[\s\S]*?\n}/)[0]+')');
let ok=0;for(let n=0;n<60;n++){const sh=(m)=>{const a=[...Array(m).keys()];for(let i=m-1;i>0;i--){const j=Math.random()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a.slice(0,8)};const cs=sh(CA.length),ct=sh(197);let best=1e9;const rec=(i,u,s)=>{if(s>=best)return;if(i>7){best=s;return}for(let j=0;j<8;j++)if(!(u>>j&1))rec(i+1,u|1<<j,s+pts(cs[j],ct[i]))};rec(0,0,0);const o=optimal(cs,ct);if(o.score===best&&new Set(o.at).size===8&&o.at.reduce((s,j,i)=>s+pts(cs[j],ct[i]),0)===best)ok++}
console.log('optimal vérifié',ok,'/ 60');await b.close()})()
