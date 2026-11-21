'use strict';

// Retire the previous Chirpy worker so returning visitors receive the new site.
self.addEventListener('install', event => {
  event.waitUntil(self.skipWaiting());
});

self.addEventListener('activate', event => {
  event.waitUntil((async () => {
    await caches.delete('chirpy-20220731.182205');
    const windows = await self.clients.matchAll({ type: 'window' });
    await self.registration.unregister();
    await Promise.allSettled(windows.filter(client => {
      const url = new URL(client.url);
      return url.origin === self.location.origin &&
        (url.pathname === '/' || url.pathname === '/index.html');
    }).map(client => client.navigate(client.url)));
  })());
});
