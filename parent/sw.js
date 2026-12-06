/* 金錢的秘密基地・家長版：離線快取。更新家長版時把 VERSION 改掉，舊快取會自動清除。
   VERSION 要以 mgpa- 開頭，只清家長版自己的快取，不碰國小版（mg-）、國中版（mgjh-）和首頁（mgroot-）。 */
const VERSION = 'mgpa-2026-12-06l';
const CORE = ['./', './index.html', '../annual-numbers.js', './handbook.html', './manifest.webmanifest',
  './garden.webp', './greenhouse.webp', './harbor.webp', './icon-192.png', './icon-512.png'];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(CORE)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('mgpa-') && k !== VERSION).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  const isFont = /fonts\.(googleapis|gstatic)\.com$/.test(url.hostname);
  if (url.origin !== location.origin && !isFont) return;
  if (req.mode === 'navigate') {
    // 網頁本身：有網路就拿最新版，沒網路用快取
    e.respondWith(fetch(req).then(r => { const c = r.clone(); caches.open(VERSION).then(x => x.put(req, c)); return r; })
      .catch(() => caches.match(req, {cacheName: VERSION}).then(r => r || caches.match('./index.html', {cacheName: VERSION}))));
    return;
  }
  // 圖片、字型、指南 PDF：先用快取，沒有再下載並存起來
  e.respondWith(caches.match(req, {cacheName: VERSION}).then(hit => hit || fetch(req).then(r => {
    if (r && (r.ok || r.type === 'opaque')) { const c = r.clone(); caches.open(VERSION).then(x => x.put(req, c)); }
    return r;
  })));
});
