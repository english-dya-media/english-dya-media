'use strict';
// حرف‌های هر نفر. متن: goftogu/<id>.txt (دست‌کم ۵۰ گفت‌وگو)؛ صدا: goftogu/seda/<id>-<n>.mp3 (همه‌ی جمله‌های یک گفت‌وگو پشت سر هم) و <id>.json (جای هر جمله، صدم ثانیه).
// سلام‌ها و واکنش‌های کوتاه: goftogu/kootah.txt و seda/<id>-<کلید>_<n>.mp3.
// شماره‌ی گفت‌وگوهایی که هر کس شنیده روی گوشی‌اش می‌ماند؛ پس گفت‌وگوی تازه همیشه ته فایل اضافه شود.
window.Goft = ({ ME, save, any, rnd, clip, Say }) => {
const LV = ['A1', 'A2', 'B1', 'B2', 'C1', 'C2'], TX = {}, KT = {}, said = {}, MILE = { 5: 10, 10: 20, 25: 50, 50: 100 }; ME.gap ||= {}; ME.gapN ||= {};
const get = (u, j) => fetch(u).then(r => { if (!r.ok) throw Error(r.status); return j ? r.json() : r.text() });
function parse(t) { const C = []; let c; for (const r of t.split('\n')) { if (!r.trim()) continue; const f = r.slice(1).split('|').map(x => x.trim()); if (r[0] === '#') C.push(c = { i: C.length, l: LV.indexOf(f[0]), t: f[1], q: [], k: [] }); else if (r[0] === '?') c.q.push([f[0], f[1], []]); else if (r[0] === '-') c.q[c.q.length - 1][2].push(f); else if (r[0] === '!') c.f = f; else if (r[0] === '~') c.k.push(f) } return C }
const load = (id, tx = id) => TX[id] ||= Promise.all([get(`goftogu/${tx}.txt`), get(`goftogu/seda/${id}.json`, 1).catch(() => [])]).then(([t, X]) => parse(t).map(c => ({ ...c, id, ix: X[c.i] || [] }))).catch(e => { delete TX[id]; throw e });
// صدای یک جمله: سؤال‌ها هر کدام ۷ تا (سؤال، بعد جواب و واکنشش سه بار)، بعد سؤال آزاد، واکنشش، و واکنش‌های کلمه‌ای
const file = c => `goftogu/seda/${c.id}-${c.i}.mp3`, say = (c, j, man, len) => c.ix[j * 2 + 1] ? Say.play(file(c), man, len, c.ix[j * 2] / 100, c.ix[j * 2 + 1] / 100) : Say.play('', man, len), pre = c => { if (c.ix.length) clip(file(c), 1).catch(() => {}) };
const all = T => T.every(c => ME.gap[T[0].id]?.includes(c.i));
function pick(T, n = 3) { // چند موضوع که هنوز نشنیده‌ای: بیشترشان هم‌سطحِ خودت، یکی یک پله بالاتر
  const id = T[0].id; if (all(T)) ME.gap[id] = []; const U = ME.gap[id] ||= [], F = T.filter(c => !U.includes(c.i)).map(c => [c, Math.random()]), near = (lv, L) => [...L].sort((a, b) => Math.abs(a[0].l - lv) - Math.abs(b[0].l - lv) || a[1] - b[1]);
  if (ME.lv > 5) return F.sort((a, b) => a[1] - b[1]).slice(0, n).map(x => x[0]).sort((a, b) => a.l - b.l); const out = near(ME.lv, F).slice(0, n - 1), up = near(ME.lv + 1, F.filter(x => !out.includes(x)))[0]; if (up) out.push(up); return out.map(x => x[0]).sort((a, b) => a.l - b.l) }
function heard(c) { const U = ME.gap[c.id] ||= []; if (!U.includes(c.i)) U.push(c.i); const n = ME.gapN[c.id] = (ME.gapN[c.id] | 0) + 1; save(); return { n, gift: MILE[n] || 0, next: +Object.keys(MILE).find(k => k > n) || 0 } }
// حرفِ کوتاه با رهگذر (rahgozar.txt: یک سؤال، سه جواب). هر صدا نصفشان را دارد و چیزی که از یکی شنیدی از دیگری هم نمی‌شنوی
async function street(v) { const T = (await load(v, 'rahgozar')).filter(c => c.ix.length); if (!T.length) return null; let U = ME.gap.rah ||= [], F = T.filter(c => !U.includes(c.i)); if (!F.length) { const D = new Set(T.map(c => c.i)); ME.gap.rah = U = U.filter(i => !D.has(i)); F = T } if (ME.lv > 5) return any(F); const d = c => Math.abs(c.l - Math.min(ME.lv, 3)), m = Math.min(...F.map(d)); return any(F.filter(c => d(c) <= Math.max(m, 1))) }
// یک جمله از چند تا، بدون تکرارِ آخری‌ها
get('goftogu/kootah.txt').then(t => { let w = ''; for (const r of t.split('\n')) { if (!r) continue; if (r[0] === '#') { w = r.slice(1).trim(); continue } const [k, e, f] = r.split('|'), L = (KT[w] ||= {})[k] ||= []; L.push([e, f, k + '_' + L.length]) } }).catch(() => {});
function short(o, k, base) { const L = [...base, ...(KT[o.seda]?.[k] || []), ...(KT[o.kind === 'rov' ? 'rov' : o.kind === 'bot' ? '*' : '']?.[k] || [])], h = said[o.seda + k] ||= [], F = L.filter(x => !h.includes(x[2])), x = any(F.length ? F : L); h.push(x[2]); while (h.length >= L.length * .75) h.shift(); return x }
return { load, say, pre, pick, heard, short, street, parse, MILE, LV, n: id => ME.gapN[id] | 0 };
};
