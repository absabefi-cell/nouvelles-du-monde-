// Service worker : l'app s'ouvre même hors ligne avec les derniers jours chargés.
const CACHE = "nouvelles-v3";
const BASE = ["./", "index.html", "manifest.json", "icones/icone-192.png", "icones/icone-512.png", "data/pays.json", "data/liens.json"];

self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(BASE)));
  self.skipWaiting();
});

self.addEventListener("activate", (e) => {
  e.waitUntil(
    caches.keys().then((cles) => Promise.all(cles.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
  );
  self.clients.claim();
});

// Réseau d'abord (pour avoir les nouvelles du jour), cache si pas de connexion.
self.addEventListener("fetch", (e) => {
  const url = new URL(e.request.url);
  if (e.request.method !== "GET" || url.origin !== location.origin) return;
  const cle = url.pathname.endsWith("jours.json") ? new Request(url.origin + url.pathname) : e.request;
  e.respondWith(
    fetch(e.request)
      .then((rep) => {
        const copie = rep.clone();
        caches.open(CACHE).then((c) => c.put(cle, copie));
        return rep;
      })
      .catch(() => caches.match(cle))
  );
});
