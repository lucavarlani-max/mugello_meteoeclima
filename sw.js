/* Mugello Meteo & Clima - service worker */
const CACHE = 'mmc-v114';
const SHELL = [
  './',
  './index.html',
  './media/cover-home.jpg',
  './menu.js',
  './tema.js',
  './contatti.js',
  './condividi.js',
  './stazioni.html',
  './stazioni.js',
  './stazioni-mugello.html',
  './stazioni-montagna.html',
  './data/sir/mugello.json',
  './meteogeek.html',
  './geek-gelo-1929.html',
  './data/geek/gelo-1929.json',
  './geek-gelo-1985.html',
  './data/geek/gelo-1985.json',
  './ecmwf-carte.js',
  './piogge-estreme.html',
  './piogge-estreme.js',
  './previsioni-allinea.js',
  './radar.html',
  './sinottica.js',
  './comune.html',
  './meteo-firenzuola.html',
  './meteo-palazzuolo-sul-senio.html',
  './meteo-marradi.html',
  './meteo-barberino-di-mugello.html',
  './meteo-scarperia-e-san-piero.html',
  './meteo-san-piero-a-sieve.html',
  './meteo-borgo-san-lorenzo.html',
  './meteo-vicchio.html',
  './meteo-dicomano.html',
  './meteo-londa.html',
  './meteo-san-godenzo.html',
  './neve.html',
  './neve-firenze.html',
  './neve-new-york.html',
  './clima-firenze.html',
  './mappe.html',
  './geek-capitali.html',
  './capitali.js',
  './capitali-dati.js',
  './proverbi.html',
  './temperature-toscana.html',
  './borgo-storico.html',
  './borgo-serie-lunghe.html',
  './borgo-storico.js',
  './serie-confronto.js',
  './effemeridi.html',
  './effemeridi-riepilogo.js',
  './effemeridi.js',
  './astro.js',
  './cielo.js',
  './serie-storiche.html',
  './archivio-climatico.html',
  './milano-brera.html',
  './new-york-central-park.html',
  './kremsmuenster.html',
  './kremsmuenster.js',
  './padova.html',
  './moncalieri.html',
  './san-francisco.html',
  './de-bilt.html',
  './genova.html',
  './mont-aigoual.html',
  './bangalore.html',
  './firenzuola.html',
  './oxford.html',
  './domodossola.html',
  './sodankyla.html',
  './hohenpeissenberg.html',
  './colle-san-bernardo.html',
  './palermo.html',
  './webcam.html',
  './webcam-panomax.html',
  './webcam-panomax.js',
  './italia-ghcn.html',
  './notizie.html',
  './notizie.js',
  './italia-ghcn.js',
  './serie-storica.js',
  './serie-storica.css',
  './stazioni-centenarie.html',
  './wmo-catalogo.js',
  './favicon.svg',
  './apple-touch-icon.png',
  './icon-192.png',
  './icon-512.png',
  './manifest.webmanifest'
];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);

  // Dati meteo/live (API esterne o data/*.json): sempre dalla rete, mai cache
  const isLiveData = /api\.open-meteo\.com|air-quality-api\.open-meteo\.com|api\.weather\.com|webservices\.ingv\.it|windy\.com/.test(url.href)
                     || url.pathname.endsWith('.json');
  if (isLiveData) {
    e.respondWith(fetch(req).catch(() => caches.match(req)));
    return;
  }

  // Pagine HTML: prima la rete (così si vede sempre l'ultima versione), la cache solo offline
  if (req.mode === 'navigate' && url.origin === location.origin) {
    e.respondWith(fetch(req).then(res => {
      if (res && res.status === 200) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); }
      return res;
    }).catch(() => caches.match(req).then(hit => hit || caches.match('./index.html'))));
    return;
  }

  // Shell del sito: cache-first, con aggiornamento in background
  e.respondWith(
    caches.match(req).then(hit => {
      const net = fetch(req).then(res => {
        if (res && res.status === 200 && url.origin === location.origin) {
          const copy = res.clone();
          caches.open(CACHE).then(c => c.put(req, copy));
        }
        return res;
      }).catch(() => hit);
      return hit || net;
    })
  );
});
