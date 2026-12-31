'use strict';
// خط شهر: دیدن آدم‌های آنلاین و حرف زدن دونفره. سرور خودمان نداریم؛ پیام‌ها از رله‌های عمومی و رایگان MQTT رد می‌شود.
// چیزی که همه می‌بینند: اسم مستعار، ظاهر آدمک و جایش در شهر. صدای گفت‌وگو قبل از بیرون رفتن از گوشی رمز می‌شود
// (ECDH + AES-GCM) و دو طرف مستقیم به هم وصل نمی‌شوند، پس نشانی اینترنتی (IP) کسی به آن یکی نمی‌رسد.
const Khat = (() => {
const VER = '4', ROOT = 'porharf/' + VER + '/', CAP = 22;
const BROKERS = [['wss://public.cloud.shiftr.io', 'public', 'public'], ['wss://broker.emqx.io:8084/mqtt'], ['wss://broker.hivemq.com:8884/mqtt']];
const E = new TextEncoder, U = new TextDecoder, code = n => { const a = crypto.getRandomValues(new Uint8Array(n)); return [...a].map(v => 'abcdefghijklmnopqrstuvwxyz234567'[v & 31]).join('') };
const b64 = u => btoa(String.fromCharCode(...u)), un64 = s => Uint8Array.from(atob(s), c => c.charCodeAt(0));

function link(no, [url, user, pass], topics, will, busy, got, change) { // MQTT 3.1.1 روی وب‌سوکت
  const L = { up: false, pub, sub, kick, check, rt: 0 }; let ws, ping, n = 0, pid = 0, timer, heard = 0;
  const st = s => { const b = E.encode(s); return [b.length >> 8, b.length & 255, ...b] };
  const pkt = (h, a, b = []) => { const l = [], all = a.length + b.length; let r = all; do { const d = r % 128; r = Math.floor(r / 128); l.push(r ? d | 128 : d) } while (r); const o = new Uint8Array(1 + l.length + all); o[0] = h; o.set(l, 1); o.set(a, 1 + l.length); o.set(b, 1 + l.length + a.length); return o };
  const send = p => { if (ws?.readyState === 1) ws.send(p) };
  function pub(t, b) { if (L.up) send(pkt(0x30, st(t), typeof b === 'string' ? E.encode(b) : b)) }
  function sub(t, on) { if (L.up) { pid = pid % 65000 + 1; send(pkt(on ? 0x82 : 0xa2, [pid >> 8, pid & 255, ...st(t), ...(on ? [0] : [])])) } }
  function later() { clearTimeout(timer); timer = setTimeout(open, Math.min(busy() < 10 ? 2500 : 15000, 900 * 2 ** Math.min(n++, 5)) + Math.random() * 600) }
  function kick() { if (!ws || ws.readyState > 1) { clearTimeout(timer); n = 0; open() } else heard = Math.min(heard, Date.now() - busy() * 1000 + 4000) }
  function check() { // پیام‌های خودم هم به خودم برمی‌گردد؛ اگر برنگشت یعنی خط مرده است
    if (!L.up || Date.now() - heard < busy() * 1000) return; const w = ws; ws = null; clearInterval(ping); L.up = false; try { w.close() } catch {} change(); later() }
  function open() {
    let w, buf = new Uint8Array(0); try { w = ws = new WebSocket(url, 'mqtt') } catch { return later() }
    w.binaryType = 'arraybuffer';
    w.onopen = () => w.send(pkt(0x10, [...st('MQTT'), 4, user ? 198 : 6, 0, 60, ...st('sh' + code(16)), ...st(will()[0]), ...st(will()[1]), ...(user ? [...st(user), ...st(pass)] : [])]));
    w.onclose = () => { if (w !== ws) return; clearInterval(ping); if (L.up) { L.up = false; change() } later() };
    w.onmessage = e => {
      if (w !== ws) return; heard = Date.now();
      const a = new Uint8Array(e.data), j = new Uint8Array(buf.length + a.length); j.set(buf); j.set(a, buf.length); buf = j;
      for (;;) {
        let i = 1, len = 0, m = 1, c; if (buf.length < 2) return;
        do { if (i >= buf.length) return; c = buf[i++]; len += (c & 127) * m; m *= 128 } while (c & 128 && i < 5);
        if (buf.length < i + len) return;
        const h = buf[0], b = buf.slice(i, i + len); buf = buf.slice(i + len);
        if (h >> 4 === 2) { if (b[1] !== 0) { w.close(); return } L.up = true; n = 0; for (const t of topics) sub(t, 1); clearInterval(ping); ping = setInterval(() => send(new Uint8Array([0xc0, 0])), 30000); change() }
        else if (h >> 4 === 3) { const tl = b[0] << 8 | b[1], o = 2 + tl + (h & 6 ? 2 : 0); if (len < 16384) got(no, U.decode(b.subarray(2, 2 + tl)), b.subarray(o)) }
      }
    };
  }
  open(); return L;
}

// ---- هر چه از گوشی دیگران می‌رسد اول این‌جا تمیز می‌شود
const clean = s => [...String(s ?? '').replace(/[^\p{L}\p{M}\p{N}\u200c ]/gu, '').replace(/\p{N}{3,}/gu, '').replace(/\s+/g, ' ').trim()].slice(0, 14).join('').trim();
const int = (v, a, b) => Number.isInteger(v) && v >= a && v <= b ? v : a, num = (v, m) => Number.isFinite(v) ? Math.max(-m, Math.min(m, v)) : 0;
function norm(d) {
  if (!d || typeof d !== 'object' || !Array.isArray(d.l) || !Array.isArray(d.p)) return null;
  return { n: clean(d.n) || 'مسافر', l: [int(d.l[0], 0, 3), int(d.l[1], 0, 10), int(d.l[2], 0, 6), int(d.l[3], 0, 9), int(d.l[4], 0, 11), int(d.l[5], 0, 4), int(d.l[6], 0, 4)], p: [num(d.p[0], 150), num(d.p[1], 160), num(d.p[2], 7), num(d.p[3], 16), num(d.p[4], 16)], s: int(d.s, 0, 2), o: d.o === 1, b: int(d.b, 0, 99), f: int(d.f, 0, 999), a: int(d.a, 0, 499), e: int(d.e, 0, 999) };
}

function start(uid, cb) { // cb: change(), ask(call), open می‌گوید الان می‌شود دعوت گرفت یا نه
  const id = uid + '-' + code(5), topics = new Set, P = new Map, sentAt = new Map, away = new Set, left = new Map; let my = null, c = 0, sent = 0, shard = 0, joined = 0, hello = 0, call = null, seen = new Map;
  const shardT = () => ROOT + 'c' + shard, inbox = i => ROOT + 'u/' + i, busy = () => call ? 8 : 21; // چند ثانیه بی‌خبری یعنی خط مرده
  const links = BROKERS.map((u, n) => link(n, u, topics, () => [shardT(), JSON.stringify({ i: id, w: 1 })], busy, got, () => { if (links.some(l => l.up)) { joined ||= Date.now(); send() } cb.change() }));
  const put = (t, o) => { const s = JSON.stringify(o); for (const l of links) l.pub(t, s) };
  const add = t => { topics.add(t); for (const l of links) l.sub(t, 1) }, del = t => { topics.delete(t); for (const l of links) l.sub(t) };
  const ballT = () => shardT() + '/b'; // توپِ گل‌کوچیک
  function enter(n) { if (shard) { put(shardT(), { i: id, c: ++c, bye: 1 }); del(shardT()); del(ballT()) } shard = n; P.clear(); add(shardT()); add(ballT()); joined = links.some(l => l.up) ? Date.now() : 0; send(); cb.change() }
  function send() { if (!my || !shard) return; sent = Date.now(); sentAt.set(++c, sent); if (sentAt.size > 40) sentAt.delete(sentAt.keys().next().value); put(shardT(), { i: id, c, d: my }) }
  function got(n, t, b) {
    if (call && t === call.topic) return call.got(n, b);
    if (b.length > 1500) return; let m; try { m = JSON.parse(U.decode(b)) } catch { return }
    if (!m || typeof m.i !== 'string' || m.i.length > 24) return;
    if (m.i === id) { const s = sentAt.get(m.c); if (s) { const r = Date.now() - s, l = links[n]; l.rt = l.rt ? l.rt * .7 + r * .3 : r } return }
    if (away.has(m.i.split('-')[0])) return;
    if (t === inbox(id)) return letter(m);
    if (t === ballT()) return P.has(m.i) ? cb.cast?.(m.i, m) : 0;
    if (t !== shardT()) return; const o = P.get(m.i);
    if (m.w === 1) { if (o) o.t = Math.min(o.t, Date.now() - 20000); return }
    if (!Number.isInteger(m.c) || m.c <= (o || left.get(m.i) || { c: -1 }).c) return;
    if (m.bye) { left.set(m.i, { c: m.c }); if (left.size > 60) left.delete(left.keys().next().value); P.delete(m.i); return cb.change() } // پیامِ قدیمی‌اش از رله‌ی کندتر دیرتر می‌رسد؛ نباید دوباره «اومد تو شهر» شود
    const d = norm(m.d); if (!d) return; P.set(m.i, { id: m.i, c: m.c, d, t: Date.now() });
    if (!o) { if (!hello) hello = setTimeout(() => { hello = 0; send() }, 80 + Math.random() * 400); cb.change() } else cb.moved?.(m.i, d);
  }
  setInterval(() => { const now = Date.now(); for (const l of links) l.check(); if (my && now - sent > 8000) send();
    let gone = 0; for (const [k, p] of P) if (now - p.t > 24000) { P.delete(k); gone = 1 } if (gone) cb.change();
    if (joined && joined > 0 && now - joined > 1800) { joined = -1; if (P.size >= CAP && shard < 12) enter(shard + 1) } }, 500);
  addEventListener('pagehide', () => { call?.end('bye'); if (shard) put(shardT(), { i: id, c: ++c, bye: 1 }) }); // اول تماس: بستنش یک بار دیگر حالم را می‌فرستد، خداحافظی باید آخرین حرف باشد
  addEventListener('visibilitychange', () => { if (!document.hidden) { for (const l of links) l.kick(); send() } });
  addEventListener('online', () => { for (const l of links) l.kick() });

  // ---- دعوت: از یکی خواسته می‌شود، تا قبول نکند هیچ صدایی رد و بدل نمی‌شود
  async function letter(m) {
    if (typeof m.t !== 'string' || !/^[a-z2-7]{12}$/.test(m.t)) return;
    if (m.k === 'ask') { if (seen.get(m.t)) { if (seen.get(m.t) === 'no') put(inbox(m.i), { i: id, k: 'no', t: m.t }); return } const p = P.get(m.i); if (!p || typeof m.pk !== 'string' || m.pk.length > 120) return;
      if (call || !cb.open()) { put(inbox(m.i), { i: id, k: 'busy', t: m.t }); return } seen.set(m.t, 'ring'); call = make(1, m.i, m.t, p.d); call.pk = m.pk; cb.ask(call); return }
    if (!call || call.id !== m.t || call.peer !== m.i) return;
    if (m.k === 'yes' && call.role === 0 && call.st === 'ring' && typeof m.pk === 'string') { call.st = 'key'; await call.secret(m.pk); call.live() }
    else if (m.k === 'no' || m.k === 'busy' || m.k === 'bye') call.end(m.k, 1);
  }
  function make(role, peer, tid, who) {
    const T = { role, peer, id: tid, who, topic: ROOT + 't/' + tid, st: 'ring', on: null, rx: 0, prt: [], all: false }; let key, mine, seq = 0, last = Date.now(), timer, kept = new Map, seenQ = new Set, asks = 0;
    const pair = crypto.subtle.generateKey({ name: 'ECDH', namedCurve: 'P-256' }, false, ['deriveBits']);
    T.pub = async () => mine ||= b64(new Uint8Array(await crypto.subtle.exportKey('raw', (await pair).publicKey)));
    T.secret = async pk => { const pub = await crypto.subtle.importKey('raw', un64(pk), { name: 'ECDH', namedCurve: 'P-256' }, false, []), bits = await crypto.subtle.deriveBits({ name: 'ECDH', public: pub }, (await pair).privateKey, 256), h = await crypto.subtle.importKey('raw', bits, 'HKDF', false, ['deriveKey']); key = await crypto.subtle.deriveKey({ name: 'HKDF', hash: 'SHA-256', salt: E.encode(tid), info: E.encode('shahr') }, h, { name: 'AES-GCM', length: 128 }, false, ['encrypt', 'decrypt']) };
    const best = () => { let b = -1, v = 1e9; links.forEach((l, i) => { if (!l.up || T.prt[i] === 0) return; const c = (l.rt || 400) + (T.prt[i] || 400); if (c < v) { v = c; b = i } }); return b };
    async function post(type, body, wide) { // [طرف، نوع، شماره] + محتوا، همه رمزشده
      if (!key) return; const q = ++seq, p = new Uint8Array(6 + body.length); p[0] = role; p[1] = type; new DataView(p.buffer).setUint32(2, q); p.set(body, 6);
      const iv = crypto.getRandomValues(new Uint8Array(12)), x = new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, key, p)), o = new Uint8Array(12 + x.length); o.set(iv); o.set(x, 12);
      if (type === 1) { kept.set(q, o); if (kept.size > 90) kept.delete(kept.keys().next().value) } const b = best(); if (wide || T.all || b < 0) for (const l of links) l.pub(T.topic, o); else links[b].pub(T.topic, o) }
    T.say = o => post(0, E.encode(JSON.stringify(o)), 1); T.voice = u => post(1, u);
    T.got = async (n, b) => { if (!key || b.length < 34) return; let p; try { p = new Uint8Array(await crypto.subtle.decrypt({ name: 'AES-GCM', iv: b.slice(0, 12) }, key, b.slice(12))) } catch { return }
      if (T.st === 'end' || p[0] === role) return; const q = new DataView(p.buffer).getUint32(2); if (seenQ.has(q)) return; seenQ.add(q); if (seenQ.size > 4000) seenQ = new Set([...seenQ].slice(-1500)); last = Date.now(); if (T.st !== 'on') { T.st = 'on'; clearInterval(asks); T.on?.('live') }
      if (p[1] === 1) return T.on?.('voice', p.slice(6), q); let m; try { m = JSON.parse(U.decode(p.subarray(6))) } catch { return } if (Array.isArray(m.rt)) T.prt = m.rt.slice(0, 3).map(v => Number.isFinite(v) ? v : 0); if (m.re) { T.all = true; for (const [k, o] of kept) if (k >= m.re) for (const l of links) l.pub(T.topic, o) } if (m.bye) return T.end('bye', 1); T.on?.('msg', m) };
    const beat = () => T.say({ rt: links.map(l => l.up ? Math.round(l.rt || 400) : 0) });
    T.live = () => { add(T.topic); if (T.st === 'key') T.st = 'join'; beat(); setTimeout(beat, 500); timer = setInterval(() => { if (Date.now() - last > 15000) return T.end('lost'); beat() }, 2500); last = Date.now() };
    T.end = (why, remote) => { if (T.st === 'end') return; const was = T.st; T.st = 'end'; clearInterval(timer); clearInterval(asks); if (!remote) { if (key) T.say({ bye: 1 }); put(inbox(peer), { i: id, k: role === 1 && was === 'ring' ? 'no' : 'bye', t: tid }) } if (role === 1) seen.set(tid, 'no'); setTimeout(() => del(T.topic), 600); if (call === T) call = null; T.on?.('end', why, was) };
    T.accept = async () => { if (T.st !== 'ring') return; T.st = 'key'; try { await T.secret(T.pk) } catch { return T.end('bye') } T.live(); const pk = await T.pub(), yes = () => { if (T.st === 'on' || T.st === 'end') return clearInterval(asks); put(inbox(peer), { i: id, k: 'yes', t: tid, pk }) }; yes(); asks = setInterval(yes, 1500) };
    T.ring = async () => { const pk = await T.pub(), t0 = Date.now(), r = () => { if (T.st !== 'ring') return clearInterval(asks); if (Date.now() - t0 > 45000) return T.end('noanswer'); put(inbox(peer), { i: id, k: 'ask', t: tid, pk }) }; r(); asks = setInterval(r, 2500) };
    // ۴۵ ثانیه زنگ: طرف شاید اول باید اخطار ۱۸ سال را بخواند
    if (role === 1) setTimeout(() => { if (T.st === 'ring') T.end('noanswer') }, 47000);
    return T;
  }
  add(inbox(id)); enter(1);
  return { id, links, peers: () => P, state: () => links.some(l => l.up) ? 'on' : 'wait', busy: () => !!call,
    set(d, now) { my = d; if (now) send() }, cast(m) { if (shard) put(ballT(), { i: id, ...m }) }, since: () => Date.now() - sent,
    invite(i) { const p = P.get(i); if (!p || call) return null; call = make(0, i, code(12), p.d); call.ring(); return call },
    block(i) { const u = i.split('-')[0]; away.add(u); for (const k of P.keys()) if (k.startsWith(u + '-')) P.delete(k); cb.change(); return u }, away };
}

// ---- صدا روی خط: ۱۶ کیلوهرتز، هر نمونه ۴ بیت (IMA ADPCM)؛ هر تکه جداگانه باز می‌شود
const STEP = [7, 8, 9, 10, 11, 12, 13, 14, 16, 17, 19, 21, 23, 25, 28, 31, 34, 37, 41, 45, 50, 55, 60, 66, 73, 80, 88, 97, 107, 118, 130, 143, 157, 173, 190, 209, 230, 253, 279, 307, 337, 371, 408, 449, 494, 544, 598, 658, 724, 796, 876, 963, 1060, 1166, 1282, 1411, 1552, 1707, 1878, 2066, 2272, 2499, 2749, 3024, 3327, 3660, 4026, 4428, 4871, 5358, 5894, 6484, 7132, 7845, 8630, 9493, 10442, 11487, 12635, 13899, 15289, 16818, 18500, 20350, 22385, 24623, 27086, 29794, 32767], IX = [-1, -1, -1, -1, 2, 4, 6, 8];
const next = (s, c) => { const t = STEP[s.i]; let d = t >> 3; if (c & 4) d += t; if (c & 2) d += t >> 1; if (c & 1) d += t >> 2; s.p = Math.max(-32768, Math.min(32767, s.p + (c & 8 ? -d : d))); s.i = Math.max(0, Math.min(88, s.i + IX[c & 7])) };
function pack(x, burst, no, last, s) { // سر تکه: شماره‌ی نوبت، آخرین تکه؟، پیش‌بینی، گام، شماره‌ی تکه
  const o = new Uint8Array(6 + Math.ceil(x.length / 2)); o[0] = burst & 255; o[1] = last ? 1 : 0; new DataView(o.buffer).setInt16(2, s.p); o[4] = s.i; o[5] = (no & 127) << 1 | x.length & 1;
  for (let n = 0; n < x.length; n++) { const v = Math.max(-32768, Math.min(32767, Math.round(x[n] * 32767))), t = STEP[s.i]; let d = v - s.p, c = 0, k = t; if (d < 0) { c = 8; d = -d } if (d >= k) { c |= 4; d -= k } k >>= 1; if (d >= k) { c |= 2; d -= k } k >>= 1; if (d >= k) c |= 1; next(s, c); o[6 + (n >> 1)] |= n & 1 ? c << 4 : c }
  return o }
function unpack(o) { if (o.length < 6) return null; const s = { p: new DataView(o.buffer, o.byteOffset).getInt16(2), i: Math.min(88, o[4]) }, n = (o.length - 6) * 2 - (o[5] & 1), x = new Float32Array(Math.max(0, n)); for (let k = 0; k < n; k++) { next(s, k & 1 ? o[6 + (k >> 1)] >> 4 : o[6 + (k >> 1)] & 15); x[k] = s.p / 32768 } return { burst: o[0], no: o[5] >> 1, last: o[1] === 1, x } }
return { start, pack, unpack, clean, code, norm };
})();
