// PDF44LL offline copy. Keeps the files this site has used (the app, the PDF decoders, the OCR engine once
// it has been used) in this browser, so PDF44LL opens and works without a connection. It always asks the
// network first, so a new version arrives as soon as it is published; the saved copy is used only when the
// network fails, or when the page itself takes more than a few seconds to arrive on a weak connection.
// Your PDFs are never stored here: they are opened from your device and never requested from the network.
const CACHE = "pdf44ll-offline-v1";
const SLOW_MS = 4000;

self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", e => e.waitUntil((async () => {
  for (const k of await caches.keys()) if (k.startsWith("pdf44ll-") && k !== CACHE) await caches.delete(k);
  await self.clients.claim();
})()));

self.addEventListener("fetch", e => {
  const req = e.request, url = new URL(req.url);
  if (req.method !== "GET" || url.origin !== location.origin || req.headers.has("range")) return;
  e.respondWith(handle(e, req, url));
});

async function handle(e, req, url) {
  const cache = await caches.open(CACHE);
  const page = req.mode === "navigate";
  // one saved copy per page, whatever its ?query (deep links like ?tool=compress)
  const key = page ? url.origin + url.pathname : req.url;
  const net = fetch(req).then(r => {
    if (r.status === 200 && r.type === "basic") e.waitUntil(cache.put(key, r.clone()).catch(() => {}));
    return r;
  });
  e.waitUntil(net.catch(() => {}));
  const saved = async () => (await cache.match(key)) || (page && url.pathname.endsWith("/") ? await cache.match(key + "index.html") : undefined);
  if (page) {
    const old = await saved();
    if (old) {
      // weak signal: show the saved copy after a few seconds; the fresh one is saved for next time
      const slow = new Promise(res => setTimeout(() => res(old), SLOW_MS));
      return Promise.race([net.catch(() => old), slow]);
    }
  }
  try { return await net; }
  catch (err) { const old = await saved(); if (old) return old; throw err; }
}
