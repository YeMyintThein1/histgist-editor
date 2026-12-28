// HistGist Editor — offline support. Version 5a3a5df81f (changes on every update, so phones pick up new versions).
const CACHE = "histgist-5a3a5df81f";
const SHELL = ["./", "index.html", "manifest.webmanifest", "icon-192.png", "icon-512.png", "icon-maskable-512.png", "apple-touch-icon.png"];
self.addEventListener("install", e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting())); });
self.addEventListener("activate", e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith("histgist-") && k !== CACHE && k !== "histgist-fonts").map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener("fetch", e => {
  const req = e.request; if (req.method !== "GET") return;
  const url = new URL(req.url);
  // the caption font: keep a copy so captions look right offline
  if (url.hostname === "fonts.googleapis.com" || url.hostname === "fonts.gstatic.com") {
    e.respondWith(caches.open("histgist-fonts").then(async c => { const hit = await c.match(req); if (hit) return hit;
      const res = await fetch(req); if (res.ok || res.type === "opaque") c.put(req, res.clone()); return res; }));
    return;
  }
  if (url.origin !== location.origin) return;
  // the app page: newest version when online, saved copy when offline
  if (req.mode === "navigate") {
    e.respondWith((async () => { try { const ctl = new AbortController(), t = setTimeout(() => ctl.abort(), 4000);
        const res = await fetch(req, { signal: ctl.signal, cache: "no-store" }); clearTimeout(t);
        if (res.ok) { const c = await caches.open(CACHE); c.put("index.html", res.clone()); } return res;
      } catch (err) { return (await caches.match("index.html")) || (await caches.match("./")); } })());
    return;
  }
  e.respondWith(caches.match(req).then(hit => hit || fetch(req)));
});
