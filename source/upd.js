// vérifie qu'un téléphone resté sur l'ancienne version (dossier A) passe à la nouvelle (dossier B), puis marche hors connexion
const http=require('http'),fs=require('fs'),{chromium}=require('/opt/node22/lib/node_modules/playwright');
const [,,A,B]=process.argv;let dir=A;const T={html:'text/html',js:'text/javascript',png:'image/png',webmanifest:'application/json'};
const s=http.createServer((q,r)=>{let f=q.url.split('?')[0].slice(1)||'index.html';try{const d=fs.readFileSync(dir+'/'+f);r.writeHead(200,{'content-type':T[f.split('.').pop()],'cache-control':'max-age=600'});r.end(d)}catch{r.writeHead(404);r.end()}}).listen(8123);
(async()=>{const b=await chromium.launch(),c=await b.newContext(),p=await c.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
const h=()=>p.evaluate(async()=>(await caches.keys()).join()+' page='+document.documentElement.outerHTML.length+' '+Object.keys(JSON.parse(localStorage.planete8||'{}').best||{}).length);
await p.goto('http://localhost:8123/');await p.waitForTimeout(1500);await p.evaluate(()=>{localStorage.planete8=JSON.stringify({best:{classique:200},names:['A','B'],hist:[],own:[],day:{},qb:{}})});await p.reload();console.log('ancienne',await h());
dir=B;await p.reload();await p.waitForTimeout(2500);console.log('1re ouverture',await h());await p.reload();await p.waitForTimeout(800);console.log('2e ouverture',await h(), fs.readFileSync(B+'/sw.js','utf8').slice(0,30));
s.close();await c.setOffline(true);await p.reload();await p.waitForTimeout(500);console.log('hors connexion :',await p.locator('.hero h1').innerText());await b.close();process.exit()})()
