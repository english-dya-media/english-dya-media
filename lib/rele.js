/* =====================================================================
   رله: فهرست‌های مشترک بینِ همه‌ی گوشی‌ها، بدون سرور
   سه رله‌ی عمومی و رایگانِ MQTT هر کدام آخرین نسخه‌ی فهرست را نگه می‌دارند و یک نسخه هم روی گوشیِ هر بازیکن هست. هر گوشی فهرست‌هایی را که می‌بیند
   یکی می‌کند و اگر رله‌ای چیزی کم داشت (یا پاکش کرده بود) کاملش را پس می‌فرستد؛ همان راهی که «شهر خانوما» از قبل داشت.
   جدول‌ها (lib/jadval.js) و تبلیغ با سکه (lib/agahi.js) روی همین کار می‌کنند و باید بعد از این فایل بیایند.

   const R = Rele(موضوع، { cur, got, tell })
        cur()       فهرستِ خودم به شکلِ متنِ JSON؛ '[]' یعنی هنوز چیزی برای فرستادن ندارم
        got(فهرست)  نسخه‌ی یک رله رسید: با مالِ خودم یکی‌اش کن و همان نسخه‌ی رله را، تمیزشده و به شکلِ متن، پس بده
                    دو گوشی با هر ترتیبی که یکی کنند باید به یک متن برسند، وگرنه حرفِ هم را پس می‌فرستند
        tell()      چیزی عوض شد
   R.open()  R.close()   وصل شو، قطع کن (بعداً باز هم می‌شود open کرد)
   R.later(میلی‌ثانیه)     مالِ خودم عوض شد؛ کمی بعد بفرست
   R.ready               جوابِ دستِ‌کم یک رله رسیده
   R.has(متن)            دستِ‌کم یک رله همین را پس داده؛ یعنی واقعاً رسیده و همه می‌بینند
   Rele.id()             شناسه‌ی شانسیِ همین گوشی، برای همه‌ی فهرست‌ها یکی (jadval-1)
   ===================================================================== */
window.Rele = (() => {
  'use strict';
  const BROKERS = [['wss://broker.emqx.io:8084/mqtt'], ['wss://broker.hivemq.com:8884/mqtt'], ['wss://public.cloud.shiftr.io', 'public', 'public']];
  const code = n => { let s = ''; while (s.length < n) s += Math.random().toString(36).slice(2); return s.slice(0, n); };
  let mine = ''; function id() {
    if (mine) return mine; let o = null; try { o = JSON.parse(localStorage.getItem('jadval-1')); } catch (e) {} if (!o || typeof o !== 'object') o = {}; if (/^[a-z0-9]{8}$/.test(o.id)) return mine = o.id;
    mine = code(8); try { localStorage.setItem('jadval-1', JSON.stringify({ n: '', no: 0, ...o, id: mine })); } catch (e) {} return mine;
  }

  /* ---------- MQTT 3.1.1 روی وب‌سوکت، فقط برای یک موضوع ---------- */
  function link([url, user, pass], topic, got, change) {
    const E = new TextEncoder(), D = new TextDecoder(), L = { up: false, pub, kick, stop }; let ws, ping = 0, n = 0, timer = 0, heard = 0, off = false;
    const st = s => { const b = E.encode(s); return [b.length >> 8, b.length & 255, ...b]; }, pkt = (h, b) => { const l = []; let r = b.length; do { const d = r % 128; r = Math.floor(r / 128); l.push(r ? d | 128 : d); } while (r); return new Uint8Array([h, ...l, ...b]); }, send = p => { if (ws && ws.readyState === 1) ws.send(p); };
    function pub(s) { if (L.up) send(pkt(0x31, [...st(topic), ...E.encode(s)])); } // ۳۱: رله آخرین پیام را نگه می‌دارد و به هر کس وصل شود می‌دهد
    function later() { clearTimeout(timer); if (!off) timer = setTimeout(open, Math.min(60000, 1500 * 2 ** Math.min(n++, 6)) + Math.random() * 800); }
    function down() { clearInterval(ping); if (off) return; if (L.up) { L.up = false; change(); } later(); }
    function kick() { if (!off && (!ws || ws.readyState > 1)) { clearTimeout(timer); n = 0; open(); } }
    function stop() { off = true; L.up = false; clearTimeout(timer); clearInterval(ping); send(new Uint8Array([0xe0, 0])); try { ws.close(); } catch (e) {} }
    function open() {
      let w, buf = new Uint8Array(0); try { w = ws = new WebSocket(url, 'mqtt'); } catch (e) { return later(); } w.binaryType = 'arraybuffer';
      w.onopen = () => w.send(pkt(0x10, [...st('MQTT'), 4, user ? 194 : 2, 0, 60, ...st('jd' + code(14)), ...(user ? [...st(user), ...st(pass)] : [])]));
      w.onclose = () => { if (w === ws) down(); };
      w.onmessage = e => {
        if (w !== ws || off) return; heard = Date.now(); const a = new Uint8Array(e.data), j = new Uint8Array(buf.length + a.length); j.set(buf); j.set(a, buf.length); buf = j;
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

  /* held: آخرین چیزی که هر رله دارد ('-' یعنی خراب)، seen: آخرین چیزی که خودش فرستاده، since: از کی وصل است */
  return Object.assign(function Rele(topic, { cur, got, tell }) {
    let links = [], held = [], seen = [], since = [], sent = [], cnt = [], t = 0, on = false;
    const later = (ms = 300 + Math.random() * 1200) => { clearTimeout(t); t = setTimeout(sync, ms); };
    function sync() {
      const c = cur(); if (!on || c === '[]') return; let again = false;
      for (let k = 0; k < links.length; k++) { if (!since[k] || held[k] === c) continue; if (Date.now() - since[k] < 2600 || Date.now() - (sent[k] || 0) < 4000) { again = true; continue; } if ((cnt[k] = (cnt[k] || 0) + 1) < 60) { held[k] = c; sent[k] = Date.now(); links[k].pub('{"v":1,"l":' + c + '}'); } }
      if (again) later(1500);
    }
    function take(s, k) {
      let m = null; try { m = JSON.parse(s); } catch (e) {} const was = R.ready, old = cur(); seen[k] = s;
      if (!m || !Array.isArray(m.l) || m.l.length > 60) { held[k] = '-'; if (old !== '[]') later(1500 + Math.random() * 3000); return; } // خراب شده؟ از روی نسخه‌ی خودم درستش می‌کنم
      held[k] = got(m.l); if (cur() !== old || !was) tell(); if (held[k] !== cur()) later();
    }
    const R = {
      get ready() { return held.some(h => h && h !== '-') || since.some(s => s && Date.now() - s > 2700); }, has: x => seen.some(s => s && s.includes(x)), later,
      open() { if (on) return; on = true; links = BROKERS.map((b, k) => link(b, topic, s => take(s, k), () => { const up = links[k] && links[k].up; since[k] = up ? since[k] || Date.now() : 0; if (up) { later(2800); setTimeout(tell, 2750); } else held[k] = ''; })); },
      close() { if (!on) return; on = false; clearTimeout(t); links.forEach(q => q.stop()); links = []; held = []; seen = []; since = []; sent = []; },
    };
    const kick = () => links.forEach(q => q.kick()); addEventListener('online', kick); document.addEventListener('visibilitychange', () => { if (!document.hidden) kick(); });
    return R;
  }, { id });
})();
