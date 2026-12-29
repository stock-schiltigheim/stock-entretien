/* Mes tiroirs : ouverture hors connexion. Ne garde que les fichiers de ce dossier, jamais les documents. */
const C='mes-tiroirs-25',F=['./','lib/pdf.js','lib/pdfw.js','lib/msg.js','icone-192.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('mes-tiroirs-')&&n!==C).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||!u.href.startsWith(self.registration.scope))return;e.respondWith((e.request.mode==='navigate'||/version\.json/.test(u.pathname)?fetch(u.href,{cache:'no-store',credentials:'same-origin'}):fetch(e.request)).then(r=>{if(r.ok&&!/version\.json/.test(u.pathname)){const k=r.clone();caches.open(C).then(c=>c.put(e.request,k))}return r}).catch(()=>caches.match(e.request,{ignoreSearch:true})))});
