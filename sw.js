const CACHE = 'trem-de-bolso-v15';
const ASSETS = ['./', './index.html', './linha-8.html', './linha-9.html', './linha-11.html', './linha-12.html', './linha-13.html', './trens.html', './patios.html', './amv.html', './ddus.html', './reboque.html', './recolhe.html', './manual-2500-caracteristicas.html', './manual-2500-falhas.html', './manual-510-caracteristicas.html', './manual-510-falhas.html', './manual-5400-caracteristicas.html', './manual-5400-falhas.html', './manual-7000-caracteristicas.html', './manual-7000-falhas.html', './manual-8000-caracteristicas.html', './manual-8000-falhas.html', './manual-8500-caracteristicas.html', './manual-8500-falhas.html', './manual-8900-caracteristicas.html', './manual-8900-falhas.html', './manual-9000-caracteristicas.html', './manual-9000-falhas.html', './manual-9500-caracteristicas.html', './manual-9500-falhas.html', './manual-ac44-caracteristicas.html', './manual-ac44-falhas.html', './manual-g8-caracteristicas.html', './manual-g8-falhas.html', './manual-sd70-caracteristicas.html', './manual-sd70-falhas.html', './manual-u12-caracteristicas.html', './manual-u12-falhas.html', './manual-u20-caracteristicas.html', './manual-u20-falhas.html', './manifest.json', './icon.svg', './icon-192.png', './icon-512.png', './icon-maskable-512.png', './apple-touch-icon.png', './install.js'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
// HTML: rede primeiro (atualizações aparecem na hora); demais arquivos: cache primeiro
self.addEventListener('fetch', e => {
  const isHTML = e.request.mode === 'navigate' || (e.request.headers.get('accept') || '').includes('text/html');
  if (isHTML) {
    e.respondWith(fetch(e.request).then(r => { const copy = r.clone(); caches.open(CACHE).then(c => c.put(e.request, copy)); return r; }).catch(() => caches.match(e.request)));
  } else {
    e.respondWith(caches.match(e.request).then(r => r || fetch(e.request)));
  }
});
