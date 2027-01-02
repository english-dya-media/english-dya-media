/* =====================================================================
   جدولِ رکوردها: ده نفر اولِ همه‌ی بازیکن‌های یک بازی، بدون سرور
   فهرست روی سه رله‌ی عمومی و رایگانِ MQTT نگه داشته می‌شود و یک نسخه هم روی گوشیِ هر بازیکن هست. هر گوشی فهرست‌هایی را که می‌بیند
   یکی می‌کند و اگر رله‌ای چیزی کم داشت (یا پاکش کرده بود) کاملش را پس می‌فرستد؛ همان راهی که «شهر خانوما» از قبل داشت.
   فقط لقب، رکورد و قیافه فرستاده می‌شود. لقب و شناسه‌ی شانسیِ گوشی برای همه‌ی بازی‌ها یکی است (jadval-1).
   lib/kif.js باید قبل از این فایل باشد.

   const J = Jadval({ id: 'masoud', max: 6000, n: 1, look: 7 })
        id نامِ بازی، max بزرگ‌ترین رکوردِ ممکن، look چند قیافه هست، n شماره‌ی فهرست: یکی بالا ببری، جدول از صفر شروع می‌شود
   J.open()               وصل شو (یک بار)
   J.put(رکورد، قیافه)     رکوردِ تازه‌ی خودم؛ جایم را برمی‌گرداند (۰ یعنی بیرون از فهرست، یا هنوز لقب ندارم)
   J.list  J.ready  J.at   فهرست [{ i, n, s, k, me }]، جوابِ رله‌ها رسیده؟، جای خودم
   J.place(رکورد)          اگر همین الان با این رکورد بیاید چندم می‌شود
   J.on(f)                 فهرست عوض شد
   J.sheet({…})            برگه‌ی کشوییِ جدول: title، best رکوردِ خودم، unit و fmt برای نوشتنِ عدد، nick(رکورد) لقبِ زیرِ اسم، mine() رکوردهای خودم [[نوشته، توضیح]]، none نوشته‌ی وقتی رکوردی نیست، look قیافه
   J.ask(نوشته، done)      پرسیدنِ لقب، وقتی برای اولین بار به جدول رسیده
   برای پاک کردنِ یک نفر شناسه‌اش را در BANNED بگذار. مهر فقط جلوی خراب‌کاریِ اتفاقی را می‌گیرد، نه تقلبِ حرفه‌ای
   ===================================================================== */
window.Jadval = (() => {
  'use strict';
  const BROKERS = [['wss://broker.emqx.io:8084/mqtt'], ['wss://broker.hivemq.com:8884/mqtt'], ['wss://public.cloud.shiftr.io', 'public', 'public']], BANNED = new Set([]), KEEP = 25, TOP = 10;
  const el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x !== undefined) e.textContent = x; if (t === 'button') e.type = 'button'; return e; }, fa = Kif.fa;
  const js = k => { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }, code = n => { let s = ''; while (s.length < n) s += Math.random().toString(36).slice(2); return s.slice(0, n); };
  /* لقب‌های زشت نشان داده نمی‌شود؛ همان فهرستِ «شهر خانوما» */
  const BADW = ['kos', 'kir', 'jende', 'fuck', 'dick', 'porn', 'sex', 'bitch', 'nigg', '\u06a9\u06cc\u0631', '\u06a9\u0633\u200c', '\u06a9\u0633\u06a9', '\u06a9\u0635', '\u062c\u0646\u062f\u0647', '\u06a9\u0648\u0646', '\u06af\u0627\u06cc\u06cc\u062f', '\u062d\u0631\u0648\u0645', '\u0633\u06a9\u0633', '\u062f\u06cc\u0648\u062b', '\u0646\u0646\u062a'];
  const clean = s => { s = String(s || '').normalize('NFC').replace(/[^\p{L}\p{N}\u200c \-_.]/gu, '').replace(/\s+/g, ' ').trim().slice(0, 14).trim(); const q = s.toLowerCase().replace(/[\s\-_.ـ]/g, ''); return !q || BADW.some(w => q.includes(w)) ? '' : s; };

  /* ---------- خودم: شناسه و لقب ---------- */
  let my = null; const KEY = 'jadval-1', save = () => { try { localStorage.setItem(KEY, JSON.stringify(my)); } catch (e) {} };
  function me() { if (my) return my; const o = js(KEY) || {}; my = { id: /^[a-z0-9]{8}$/.test(o.id) ? o.id : code(8), n: clean(o.n), no: o.no ? 1 : 0 }; if (my.id !== o.id) save(); return my; }
  const guess = () => clean(me().n || js('pg.n') || (js('shahr-v1') || {}).name || (js('porharf-2') || {}).n); // لقبی که در بازیِ دیگری نوشته

  /* ---------- MQTT 3.1.1 روی وب‌سوکت، فقط برای یک موضوع ---------- */
  function link([url, user, pass], topic, got, change) {
    const E = new TextEncoder(), D = new TextDecoder(), L = { up: false, pub, kick }; let ws, ping = 0, n = 0, timer = 0, heard = 0;
    const st = s => { const b = E.encode(s); return [b.length >> 8, b.length & 255, ...b]; }, pkt = (h, b) => { const l = []; let r = b.length; do { const d = r % 128; r = Math.floor(r / 128); l.push(r ? d | 128 : d); } while (r); return new Uint8Array([h, ...l, ...b]); }, send = p => { if (ws && ws.readyState === 1) ws.send(p); };
    function pub(s) { if (L.up) send(pkt(0x31, [...st(topic), ...E.encode(s)])); } // ۳۱: رله آخرین پیام را نگه می‌دارد و به هر کس وصل شود می‌دهد
    function later() { clearTimeout(timer); timer = setTimeout(open, Math.min(60000, 1500 * 2 ** Math.min(n++, 6)) + Math.random() * 800); }
    function down() { clearInterval(ping); if (L.up) { L.up = false; change(); } later(); }
    function kick() { if (!ws || ws.readyState > 1) { clearTimeout(timer); n = 0; open(); } }
    function open() {
      let w, buf = new Uint8Array(0); try { w = ws = new WebSocket(url, 'mqtt'); } catch (e) { return later(); } w.binaryType = 'arraybuffer';
      w.onopen = () => w.send(pkt(0x10, [...st('MQTT'), 4, user ? 194 : 2, 0, 60, ...st('jd' + code(14)), ...(user ? [...st(user), ...st(pass)] : [])]));
      w.onclose = () => { if (w === ws) down(); };
      w.onmessage = e => {
        if (w !== ws) return; heard = Date.now(); const a = new Uint8Array(e.data), j = new Uint8Array(buf.length + a.length); j.set(buf); j.set(a, buf.length); buf = j;
        for (;;) {
          let i = 1, len = 0, m = 1, c; if (buf.length < 2) return; do { if (i >= buf.length) return; c = buf[i++]; len += (c & 127) * m; m *= 128; } while (c & 128 && i < 5); if (buf.length < i + len) return;
          const h = buf[0], b = buf.subarray(i, i + len); buf = buf.slice(i + len);
          if (h >> 4 === 2) { if (b[1] !== 0) { w.close(); return; } L.up = true; n = 0; send(pkt(0x82, [0, 1, ...st(topic), 0])); clearInterval(ping); ping = setInterval(() => { if (Date.now() - heard > 75000) { w.close(); return; } send(new Uint8Array([0xc0, 0])); }, 30000); change(); }
          else if (h >> 4 === 3) { const tl = b[0] << 8 | b[1], o = 2 + tl + (h & 6 ? 2 : 0); if (len < 8000 && D.decode(b.subarray(2, 2 + tl)) === topic) got(D.decode(b.subarray(o))); }
        }
      };
    }
    open(); return L;
  }

  const CSS = `
.jdv .kif{display:none}.jdv .tb{display:flex;gap:8px;margin-bottom:10px}.jdv .tb button{flex:1;min-height:44px;padding:2px 8px 4px;border:0;border-radius:13px;background:#00000012;color:inherit;font:400 20px/1.2 Lalezar,Vazirmatn,Tahoma,sans-serif;cursor:pointer;touch-action:manipulation}.jdv .tb button[aria-selected=true]{background:var(--kif-pill,#34122e);color:var(--kif-num,#ffe27a)}
.jdv ol{list-style:none;margin:0;padding:0;display:grid;gap:5px}.jdv li{display:flex;align-items:center;gap:11px;min-height:44px;padding:2px 13px 3px 9px;border-radius:13px;background:var(--kif-card,#fff);font:800 16px/1.35 Vazirmatn,Tahoma,sans-serif;text-align:right}
.jdv li i{flex:none;display:grid;place-items:center;width:31px;height:31px;border-radius:50%;background:#00000014;font:400 18px/1 Lalezar,Vazirmatn,Tahoma,sans-serif;font-style:normal;padding-top:2px}.jdv .ja li:nth-child(1) i{background:#e39b00;color:#fff}.jdv .ja li:nth-child(2) i{background:#8795a6;color:#fff}.jdv .ja li:nth-child(3) i{background:#bb6a34;color:#fff}
.jdv li span{flex:1;min-width:0}.jdv li small{display:block;font:600 13px/1.4 Vazirmatn,Tahoma,sans-serif;opacity:.75}.jdv li b{flex:none;font:400 23px/1 Lalezar,Vazirmatn,Tahoma,sans-serif;padding-top:3px}.jdv li.me{box-shadow:inset 0 0 0 3px var(--kif-acc,#ffc21a)}
.jdv .hc{min-height:96px;display:grid;place-items:center;padding:12px 18px;border-radius:13px;background:var(--kif-card,#fff);font:700 16px/1.7 Vazirmatn,Tahoma,sans-serif;text-align:center;text-wrap:balance}
.jdv .kif-b>.vz,.jdv .kif-b .vz{margin:11px 2px 9px;font:800 16px/1.6 Vazirmatn,Tahoma,sans-serif;text-align:center;text-wrap:balance}.jdv form{display:flex;gap:8px;margin:0}.jdv input{flex:1;min-width:0;min-height:50px;padding:0 14px;border:2px solid #0000002e;border-radius:14px;background:#fff;color:#1d1d1f;font:700 17px/1.3 Vazirmatn,Tahoma,sans-serif;text-align:right;user-select:text;-webkit-user-select:text}.jdv input:focus{outline:3px solid var(--kif-acc,#ffc21a);border-color:#0000}
.jdv form button,.jdv .ba{flex:none;min-height:50px;padding:2px 20px 5px;border:0;border-radius:14px;background:var(--kif-acc,#ffc21a);color:var(--kif-acc-ink,var(--kif-ink,#34122e));font:400 22px/1.1 Lalezar,Vazirmatn,Tahoma,sans-serif;box-shadow:inset 0 -4px 0 #0000002e;cursor:pointer;touch-action:manipulation}.jdv form button:active{transform:translateY(2px)}
.jdv .kif-b .rz{margin:9px 2px 0;font:600 13px/1.6 Vazirmatn,Tahoma,sans-serif;text-align:center;opacity:.8;text-wrap:balance}.jdv .na{display:block;margin:8px auto 0;min-height:44px;padding:4px 16px;border:0;background:none;color:inherit;font:700 15px/1.4 Vazirmatn,Tahoma,sans-serif;text-decoration:underline;text-underline-offset:5px;cursor:pointer}`;
  let css = false; const dress = () => { if (css) return; css = true; const s = el('style'); s.textContent = CSS; document.head.append(s); };

  return Object.assign(function Jadval({ id, max, n = 1, look = 1 }) {
    const TEST = /test$/.test(location.hash) ? '-test' : '', TOPIC = `bazikhoone/jadval/${id}${n}${TEST}`, LS = `jadval-${id}${n}${TEST}`, fns = new Set(), held = [], since = [], sent = [], cnt = []; let l = [], links = [], t = 0, opened = 0;
    /* هر ردیف: [شناسه، لقب، رکورد، قیافه، دقیقه، مهر] */
    const mohr = a => { let h = 2166136261, g = 5381; for (const c of a.slice(0, 5).join('|') + '|' + id + '|دمپایی') { const k = c.codePointAt(0); h = Math.imul(h ^ k, 16777619); g = Math.imul(g, 33) + k | 0; } return (h >>> 0).toString(36) + (g >>> 0).toString(36); };
    const ok = e => Array.isArray(e) && /^[a-z0-9]{8}$/.test(e[0]) && typeof e[1] === 'string' && e[1] && clean(e[1]) === e[1] && Number.isInteger(e[2]) && e[2] > 0 && e[2] <= max && Number.isInteger(e[3]) && e[3] >= 0 && e[3] < look && Number.isInteger(e[4]) && e[4] > 29e6 && e[4] < Date.now() / 6e4 + 1500 && e[5] === mohr(e) && !BANNED.has(e[0]);
    const cur = () => JSON.stringify(l), better = (a, b) => a[2] !== b[2] ? a[2] > b[2] : a[4] !== b[4] ? a[4] > b[4] : JSON.stringify(a) > JSON.stringify(b); // همان رکورد: تازه‌ترین لقب. ترتیب باید همه‌جا یکی باشد، وگرنه گوشی‌ها حرفِ هم را پس می‌فرستند
    const tell = () => fns.forEach(f => f());
    function merge(x) { const old = cur(), m = new Map(l.map(e => [e[0], e])); for (const e of x) if (ok(e)) { const q = m.get(e[0]); if (!q || better(e, q)) m.set(e[0], e.slice(0, 6)); } l = [...m.values()].sort((a, b) => b[2] - a[2] || a[4] - b[4] || (a[0] < b[0] ? -1 : 1)).slice(0, KEEP); if (cur() === old) return false; try { localStorage.setItem(LS, cur()); } catch (e) {} return true; }
    const later = (ms = 300 + Math.random() * 1200) => { clearTimeout(t); t = setTimeout(sync, ms); };
    function sync() { const c = cur(); if (!l.length) return; let again = false; for (let k = 0; k < links.length; k++) { if (!since[k] || held[k] === c) continue; if (Date.now() - since[k] < 2600 || Date.now() - (sent[k] || 0) < 4000) { again = true; continue; } if ((cnt[k] = (cnt[k] || 0) + 1) < 60) { held[k] = c; sent[k] = Date.now(); links[k].pub(JSON.stringify({ v: 1, l })); } } if (again) later(1500); }
    function take(s, k) { let m; try { m = JSON.parse(s); } catch (e) {} if (!m || !Array.isArray(m.l) || m.l.length > 60) { held[k] = '-'; if (l.length) later(1500 + Math.random() * 3000); return; } const x = m.l.filter(ok), was = J.ready; held[k] = JSON.stringify(x); if (merge(x) || !was) tell(); if (held[k] !== cur()) later(); } // خراب شده؟ از روی نسخه‌ی خودم درستش می‌کنم
    const J = {
      get list() { const q = me().id; return l.map((e, i) => ({ i: i + 1, n: e[1], s: e[2], k: e[3], me: e[0] === q })); },
      get ready() { return held.some(h => h && h !== '-') || since.some(s => s && Date.now() - s > 2700); }, // جوابِ دستِ‌کم یک رله رسیده
      get at() { return l.findIndex(e => e[0] === me().id) + 1; }, get name() { return me().n; }, get nope() { return !!me().no; },
      on(f) { fns.add(f); return () => fns.delete(f); },
      open() { if (opened) return; opened = Date.now(); merge(js(LS) || []); tell(); links = BROKERS.map((b, k) => link(b, TOPIC, s => take(s, k), () => { const up = links[k] && links[k].up; since[k] = up ? since[k] || Date.now() : 0; if (up) { later(2800); setTimeout(tell, 2750); } else held[k] = ''; })); const kick = () => links.forEach(q => q.kick()); addEventListener('online', kick); document.addEventListener('visibilitychange', () => { if (!document.hidden) kick(); }); },
      place(s) { const q = me().id; return l.filter(e => e[0] !== q && e[2] >= s).length + 1; },
      put(s, k = 0) {
        s = Math.min(max, Math.floor(s)); const o = me(); if (!(s > 0) || !o.n) return 0; const q = l.find(e => e[0] === o.id); if (q && q[2] >= s && q[1] === o.n && q[3] === k) return J.at;
        const e = [o.id, o.n, q ? Math.max(q[2], s) : s, k, Math.floor(Date.now() / 6e4)]; e.push(mohr(e)); if (merge([e])) { tell(); later(200); } return J.at;
      },
      setName(n) { n = clean(n); if (!n) return false; my = { ...me(), n, no: 0 }; save(); return true; }, no() { my = { ...me(), no: 1 }; save(); },

      /* ---------- برگه‌ها. رنگ‌ها از همان متغیرهای --kif-… که هر بازی برای مغازه‌اش داده ---------- */
      form(label, done) { const f = el('form'), i = el('input'), b = el('button', '', label); i.maxLength = 14; i.value = guess(); i.placeholder = 'یه لقب بنویس'; i.autocomplete = 'off'; i.enterKeyHint = 'done'; i.setAttribute('aria-label', 'لقبت توی جدول'); b.type = 'submit'; f.append(i, b); for (const k of ['keydown', 'keyup']) i.addEventListener(k, e => e.stopPropagation()); /* بازیِ پشتِ برگه با حرف‌ها راه نیفتد */ f.onsubmit = e => { e.preventDefault(); if (!J.setName(i.value)) { i.value = ''; i.placeholder = 'یه لقبِ دیگه بنویس'; i.focus(); return; } i.blur(); done(); }; return f; },
      sheet(o) {
        dress(); J.open(); let tab = 0, edit = !me().n; const S = Kif.sheet(o.title, () => { off(); clearTimeout(w); if (o.done) o.done(); }), B = S.body, T = el('div', 'tb'), A = el('button', '', 'ده نفر اول'), M = el('button', '', 'رکوردهای من'), box = el('div'); S.el.classList.add('jdv'); T.setAttribute('role', 'tablist');
        for (const [b, k] of [[A, 0], [M, 1]]) { b.setAttribute('role', 'tab'); b.onclick = () => { tab = k; if (o.tap) o.tap(); draw(); }; T.append(b); } B.append(...(o.mine ? [T] : []), box);
        const row = (i, a, s, v, c) => { const q = el('li', c), x = el('span'), n = el('bdi', '', a); x.append(n); if (s) x.append(el('small', '', s)); q.append(el('i', '', fa(i)), x, el('b', '', v)); return q; }, best = Math.floor(o.best || 0);
        function draw() {
          A.setAttribute('aria-selected', !tab); M.setAttribute('aria-selected', !!tab); box.replaceChildren();
          if (tab) { const R = o.mine(); if (!R.length) box.append(el('p', 'hc', o.none)); else { const L = el('ol'); L.append(...R.map((r, i) => row(i + 1, r[1], r[2], r[0], ''))); box.append(L); } return; }
          const R = J.list.slice(0, TOP), at = J.at, wait = Date.now() - opened < 8000, put = k => { const s = best ? J.put(best, o.look || 0) : 0; if (k || s) edit = false; draw(); };
          if (!R.length) box.append(el('p', 'hc', J.ready ? 'هنوز کسی توی جدول نیست؛ اولین نفر تو باش!' : wait ? 'دارم رکوردها رو می‌گیرم…' : 'اینترنت وصل نیست؛ یه کم دیگه دوباره نگاه کن.')); else { const L = el('ol', 'ja'); L.append(...R.map(r => row(r.i, r.n, o.nick && o.nick(r.s), o.fmt(r.s), r.me ? 'me' : ''))); box.append(L); }
          const need = R.length < TOP ? 1 : R[TOP - 1].s + 1, far = need - best;
          box.append(el('p', 'vz', R.length && !J.ready && !wait ? 'اینترنت وصل نیست؛ این‌ها رکوردهای آخرین باریه که وصل بودی.' : !best ? o.none : edit ? `رکوردت: ${o.fmt(best)} ${o.unit}. لقبت رو بنویس تا بیای توی جدول.` : at === 1 ? 'نفرِ اولِ همه تویی!' : at && at <= TOP ? `تو نفرِ ${fa(at)} هستی.` : far > 0 ? `با ${o.fmt(far)} ${o.unit} بیشتر می‌ری تو ده نفر اول!` : 'رکوردت داره ثبت می‌شه…'));
          if (best || me().n) { if (edit) box.append(J.form('ثبت کن', () => put(1)), el('p', 'rz', 'این جدول رو همه می‌بینن؛ به جای اسمِ کاملت یه لقب بنویس.')); else { const b = el('button', 'na', `لقبت «${me().n}» رو عوض کن`); b.onclick = () => { edit = true; draw(); const i = box.querySelector('input'); if (i) i.focus(); }; box.append(b); } }
        }
        if (best && me().n) J.put(best, o.look || 0); const calm = () => { if (!box.querySelector('input:focus')) draw(); }, off = J.on(calm), w = setTimeout(calm, 8200); draw(); return S; // تا دارد می‌نویسد چیزی زیرِ دستش عوض نشود
      },
      ask(title, text, done) { dress(); const S = Kif.sheet(title), B = S.body; S.el.classList.add('jdv'); const no = el('button', 'na', 'نه، مرسی'); no.onclick = () => { J.no(); S.close(); }; B.append(el('p', 'vz', text), J.form('ثبت کن', () => { S.close(); done(); }), el('p', 'rz', 'این جدول رو همه می‌بینن؛ به جای اسمِ کاملت یه لقب بنویس.'), no); return S; },
    };
    return J;
  }, { clean });
})();
