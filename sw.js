const CACHE = 'trem-de-bolso-v20';
// Páginas, dados e mapas guardados no aparelho na primeira abertura com
// internet, para o site abrir e dar zoom nos mapas também sem conexão.
// As imagens dos manuais entram no cache conforme forem abertas.
const ASSETS = ["./", "./index.html", "./linha-8.html", "./linha-9.html", "./linha-11.html", "./linha-12.html", "./linha-13.html", "./trens.html", "./patios.html", "./amv.html", "./ddus.html", "./reboque.html", "./recolhe.html", "./manual-2500-caracteristicas.html", "./manual-2500-falhas.html", "./manual-510-caracteristicas.html", "./manual-510-falhas.html", "./manual-5400-caracteristicas.html", "./manual-5400-falhas.html", "./manual-7000-caracteristicas.html", "./manual-7000-falhas.html", "./manual-8000-caracteristicas.html", "./manual-8000-falhas.html", "./manual-8500-caracteristicas.html", "./manual-8500-falhas.html", "./manual-8900-caracteristicas.html", "./manual-8900-falhas.html", "./manual-9000-caracteristicas.html", "./manual-9000-falhas.html", "./manual-9500-caracteristicas.html", "./manual-9500-falhas.html", "./manual-ac44-caracteristicas.html", "./manual-ac44-falhas.html", "./manual-g8-caracteristicas.html", "./manual-g8-falhas.html", "./manual-sd70-caracteristicas.html", "./manual-sd70-falhas.html", "./manual-u12-caracteristicas.html", "./manual-u12-falhas.html", "./manual-u20-caracteristicas.html", "./manual-u20-falhas.html", "./manifest.json", "./icon.svg", "./icon-192.png", "./icon-512.png", "./icon-maskable-512.png", "./apple-touch-icon.png", "./install.js", "./estacoes.json", "./mapas/bas.jpg", "./mapas/bcb.jpg", "./mapas/bfu.jpg", "./mapas/cvn.jpg", "./mapas/dbo.jpg", "./mapas/est.jpg", "./mapas/frr.jpg", "./mapas/gua.jpg", "./mapas/itq.jpg", "./mapas/jbo.jpg", "./mapas/jpb.jpg", "./mapas/l12-bas.jpg", "./mapas/l12-cvn.jpg", "./mapas/l12-ego.jpg", "./mapas/l12-emf.jpg", "./mapas/l12-erm.jpg", "./mapas/l12-iqc.jpg", "./mapas/l12-smp.jpg", "./mapas/l12-tat.jpg", "./mapas/l12-usl.jpg", "./mapas/l13-agu.jpg", "./mapas/l13-bfu.jpg", "./mapas/l13-ego.jpg", "./mapas/l13-gce.jpg", "./mapas/l13-luz.jpg", "./mapas/l8-abu.jpg", "./mapas/l8-ajo.jpg", "./mapas/l8-bfu.jpg", "./mapas/l8-bru.jpg", "./mapas/l8-cpb.jpg", "./mapas/l8-csa.jpg", "./mapas/l8-dmo.jpg", "./mapas/l8-ecd.jpg", "./mapas/l8-gmc.jpg", "./mapas/l8-ile.jpg", "./mapas/l8-ipv.jpg", "./mapas/l8-jdi.jpg", "./mapas/l8-jpr.jpg", "./mapas/l8-lap.jpg", "./mapas/l8-osa.jpg", "./mapas/l8-pal.jpg", "./mapas/l8-srt.jpg", "./mapas/l8-ste.jpg", "./mapas/l9-aut.jpg", "./mapas/l9-brr.jpg", "./mapas/l9-cea.jpg", "./mapas/l9-cjd.jpg", "./mapas/l9-gjt.jpg", "./mapas/l9-gra.jpg", "./mapas/l9-hbr.jpg", "./mapas/l9-int.jpg", "./mapas/l9-jag.jpg", "./mapas/l9-jod.jpg", "./mapas/l9-jur.jpg", "./mapas/l9-mrb.jpg", "./mapas/l9-mvn.jpg", "./mapas/l9-osa.jpg", "./mapas/l9-pal.jpg", "./mapas/l9-pin.jpg", "./mapas/l9-sam.jpg", "./mapas/l9-soc.jpg", "./mapas/l9-usp.jpg", "./mapas/l9-vag.jpg", "./mapas/l9-vol.jpg", "./mapas/luz.jpg", "./mapas/mog.jpg", "./mapas/patio-calmon.jpg", "./mapas/patio-carapicuiba.jpg", "./mapas/patio-ceasa.jpg", "./mapas/patio-engsp.jpg", "./mapas/patio-jundiapeba.jpg", "./mapas/patio-lavador-bfu.jpg", "./mapas/patio-luz.jpg", "./mapas/patio-manoel-feio.jpg", "./mapas/patio-ppa.jpg", "./mapas/patio-roosevelt.jpg", "./mapas/patio-santa-terezinha.jpg", "./mapas/suz.jpg", "./mapas/tat.jpg", "./img/loco-510.jpg", "./img/loco-ac44.jpg", "./img/loco-g8.jpg", "./img/loco-sd70.jpg", "./img/loco-u12c.jpg", "./img/loco-u20c.jpg", "./img/serie-2500.jpg", "./img/serie-5400.jpg", "./img/serie-7000.jpg", "./img/serie-8500.jpg", "./img/serie-8900.jpg", "./img/serie-9000.jpg", "./img/serie-9500.jpg"];

self.addEventListener('install', e => {
  e.waitUntil(
    caches.open(CACHE)
      // Guarda arquivo a arquivo: se um item falhar numa conexão ruim,
      // o restante continua disponível offline (antes era tudo ou nada).
      .then(c => Promise.allSettled(ASSETS.map(a => c.add(a))))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys()
      // Apaga só os caches antigos do Trem de Bolso, sem tocar nos de
      // outros sites da mesma conta (ex.: o Diagrama Unifilar).
      .then(ks => Promise.all(ks.filter(k => k.startsWith('trem-de-bolso-') && k !== CACHE).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

// HTML: rede primeiro (atualizações aparecem na hora), com reserva offline.
// Demais arquivos: cache primeiro, atualizando em segundo plano e guardando
// no aparelho tudo o que for aberto (mapas, imagens dos manuais, dados).
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;
  const isHTML = req.mode === 'navigate' || (req.headers.get('accept') || '').includes('text/html');
  if (isHTML) {
    e.respondWith(
      fetch(req)
        .then(r => {
          const copy = r.clone();
          caches.open(CACHE).then(c => c.put(req, copy));
          return r;
        })
        .catch(() => caches.match(req, { ignoreSearch: true }).then(r => r || caches.match('./index.html')))
    );
  } else {
    e.respondWith(
      caches.match(req, { ignoreSearch: true }).then(cached => {
        const network = fetch(req)
          .then(r => {
            if (r && r.ok) {
              const copy = r.clone();
              caches.open(CACHE).then(c => c.put(req, copy));
            }
            return r;
          })
          .catch(() => cached);
        return cached || network;
      })
    );
  }
});
