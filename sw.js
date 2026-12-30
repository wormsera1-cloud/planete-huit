const C='planete8-403f5c669b',F=["./", "index.html", "manifest.webmanifest", "icon-180.png", "icon-512.png", "d-c4070848.js", "f-ad7dd422.js"],P=["p-an.6fac8af3.js", "p-sp.84dbd5f4.js", "p-vi.c4d3ebdf.js"],D='planete8photos';
/* le jeu (F) est tout de suite disponible ; les photos (P) se téléchargent ensuite et ne changent que si leur nom change */
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F.map(f=>new Request(f,{cache:'reload'})))).then(()=>self.skipWaiting())));
const photos=async()=>{const c=await caches.open(D);for(const k of await c.keys())if(!P.some(p=>k.url.endsWith(p)))await c.delete(k);for(const p of P)if(!await c.match(p))await c.add(p).catch(()=>{})};
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('planete8-')&&x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('message',e=>{if(e.data==='photos')e.waitUntil(photos())});
self.addEventListener('fetch',e=>{if(e.request.method==='GET')e.respondWith(caches.match(e.request,{ignoreSearch:true}).then(r=>r||fetch(e.request)))});
