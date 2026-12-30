/* فقط برای وقتی که اینترنت نیست: به‌جای صفحه‌ی خطای مرورگر، صفحه‌ی خودمان می‌آید و وقتی وصل شد خودش باز می‌شود.
   هیچ فایلی را نگه نمی‌دارد، پس بازی‌ها هیچ‌وقت قدیمی نمی‌مانند. کروم‌های قدیمی هم بدون این فایل اجازه‌ی نصب نمی‌دهند. */
const PAGE = `<!DOCTYPE html><html lang="fa" dir="rtl"><head><meta charset="utf-8"><title>بازی‌خونه</title><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="theme-color" content="#0d1136"><style>
*{box-sizing:border-box;margin:0}body{min-height:100vh;min-height:100svh;display:grid;place-content:center;justify-items:center;gap:14px;padding:24px;background:linear-gradient(#0d1136,#2a3190);color:#fff;font:500 17px/1.8 Vazirmatn,Tahoma,system-ui,sans-serif;text-align:center}
svg{width:150px;height:auto}h1{font-size:25px;line-height:1.5}button{margin-top:10px;min-height:56px;min-width:210px;border:0;border-radius:16px;background:#ffd43b;color:#14162e;font:800 20px/1 Vazirmatn,Tahoma,system-ui,sans-serif;box-shadow:inset 0 -5px 0 #dba70f}button:active{transform:translateY(2px)}
</style></head><body><svg viewBox="0 0 150 130" aria-hidden="true"><path d="M32 62h86v62H32z" fill="#3a41ad"/><path d="M14 64 75 14l61 50" fill="none" stroke="#f4f6ff" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/><rect x="47" y="70" width="56" height="42" rx="5" fill="#0d1136" stroke="#8a90d6" stroke-width="5"/><path d="M75 70v42M47 91h56" stroke="#8a90d6" stroke-width="4"/></svg><h1>به اینترنت وصل نشد</h1><p>وصل که شدی، خودش باز می‌شه.</p><button onclick="location.reload()">دوباره</button><script>addEventListener('online',()=>location.reload())</script></body></html>`;
addEventListener('install', () => skipWaiting());
addEventListener('activate', e => e.waitUntil((async () => { if (registration.navigationPreload) await registration.navigationPreload.enable(); await clients.claim(); })()));
addEventListener('fetch', e => {
  if (e.request.mode !== 'navigate') return;
  e.respondWith((async () => { try { return await e.preloadResponse || await fetch(e.request); } catch (x) { return new Response(PAGE, { headers: { 'Content-Type': 'text/html; charset=utf-8' } }); } })());
});
