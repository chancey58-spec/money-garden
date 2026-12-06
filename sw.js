/* 金錢的秘密基地：首頁（年段選擇）的離線快取。只處理首頁本身，不碰 elementary/、jh/、parent/（它們各有自己的 sw.js）。
   改了首頁要把 VERSION 改掉；VERSION 要以 mgroot- 開頭，才不會清到國小版（mg-）或國中版（mgjh-）、家長版（mgpa-）的快取。 */
const VERSION = 'mgroot-2026-12-06j';
const CORE = ['./', './index.html', './elementary/garden.webp', './jh/greenhouse.webp', './parent/harbor.webp', './elementary/icon-192.png'];
const ROOT = new URL('./', self.location).pathname;
self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(CORE)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('mgroot-') && k !== VERSION).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== location.origin) return;
  const p = url.pathname;
  // 年段資料夾交給它們自己的 sw.js；這裡只管首頁與首頁用到的幾個檔案
  if (req.mode === 'navigate') {
    if (p !== ROOT && p !== ROOT + 'index.html') return;
    e.respondWith(fetch(req).then(r => { const c = r.clone(); caches.open(VERSION).then(x => x.put(req, c)); return r; })
      .catch(() => caches.match(req, {cacheName: VERSION}).then(r => r || caches.match('./index.html', {cacheName: VERSION}))));
    return;
  }
  if (!CORE.some(f => new URL(f, self.location).pathname === p)) return;
  e.respondWith(caches.match(req).then(hit => hit || fetch(req)));
});
