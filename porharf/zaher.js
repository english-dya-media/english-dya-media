'use strict';
// ظاهر آدم‌ها: اهالی، دکان‌دارها، رهگذرها و لباس‌هایی که بازیکن می‌پوشد
window.Zaher = (() => {
const FOLK = {
  rahmat: { s: 1, k: 10, kc: 5, t: '#fff6e8', v: '#4a3a34', st: 'vest', p: '#3b3440', x: ['stache', 'long', 'thick'], i: 'tray' },
  abbas: { s: 1, k: 0, kc: 0, t: '#fbfaf4', st: 'tee', b: '#e0a83e', p: '#e9e4d8', h: 'nanva', x: ['stache', 'apron', 'thick'], i: 'bread', z: 1.05 },
  golab: { s: 1, k: 6, kc: 1, r: '#c8262e', rf: 1, t: '#1d8a55', st: 'dress', b: '#e0a83e', p: '#7b2a4a', x: ['apron', 'lash', 'lips'], a: '#fff1cf', i: 'anar', sh: '#f2b531' },
  varagh: { s: 0, k: 1, kc: 4, t: '#e0a12c', in: '#fff6e0', st: 'cardi', p: '#5a4334', x: ['glasses', 'beard'], i: 'book' },
  toranj: { s: 2, k: 6, kc: 0, r: '#e0a83e', t: '#8a2434', st: 'mant', p: '#2b2f4a', x: ['lash', 'lips', 'tag'], b: '#e0a83e' },
  mina: { s: 0, k: 8, kc: 1, r: '#1b4f8f', t: '#ffffff', in: '#17a2a0', st: 'coat', p: '#2b2f4a', x: ['glasses', 'lash'] },
  reza: { s: 2, k: 0, kc: 0, t: '#8a5230', in: '#f0e2c4', st: 'cardi', p: '#33405e', h: 'takht', x: ['stache', 'shades', 'thick'], i: 'tasbih' },
  masoud: { masoud: 1, x: [], i: 'slipper' },
  gol: { s: 0, k: 11, kc: 2, r: '#e23a4a', t: '#ff9a2e', st: 'dress', b: '#fff6e0', p: '#ffe3c8', sh: '#e23a4a', x: ['lash'], z: .76 },
  bibi: { s: 1, k: 6, kc: 5, r: '#ffffff', t: '#7a6a8a', st: 'dress', p: '#5a4a5a', x: ['chador', 'glasses'], i: 'knit', z: .96 },
};
const SHOP = {
  loghat: { s: 1, k: 10, kc: 0, t: '#fff6e8', v: '#c8262e', st: 'vest', p: '#3b3440', x: ['stache2', 'thick', 'bow'], r: '#1b3f94', i: 'spoon', z: 1.06 },
  gerammar: { s: 2, k: 10, kc: 0, t: '#f2efe2', v: '#1f5fb8', st: 'over', p: '#1f5fb8', x: ['beard', 'thick'], i: 'wrench', z: 1.08 },
  fel: { s: 1, k: 4, kc: 1, r: '#f0c04a', t: '#1d8a55', b: '#ffffff', st: 'stripe', p: '#22304e', sh: '#e23a4a', x: ['band', 'lash', 'sport', 'jog'] },
  emla: { s: 0, k: 3, kc: 2, r: '#e23a3f', t: '#f0c04a', in: '#ffffff', st: 'cardi', p: '#7a2a4a', x: ['glasses', 'lash', 'stick', 'lips'], i: 'pencil' },
  jomle: { s: 1, k: 10, kc: 5, t: '#eef0ea', v: '#0f7f86', st: 'vest', p: '#5a4a3a', h: 'araghchin', x: ['beard'] },
  estelah: { s: 0, k: 0, kc: 0, t: '#7a2a5a', st: 'aba', b: '#e0a83e', p: '#2b2030', h: 'ghajar', x: ['stache2', 'thick'], i: 'cane' },
  harf: { s: 1, k: 6, kc: 4, r: '#e08a1c', t: '#17a2a0', st: 'mant', b: '#e23a4a', p: '#5a3420', x: ['tape', 'glasses', 'lips'], i: 'spool', z: .92 },
  talaffoz: { s: 2, k: 12, kc: 6, t: '#2b2f4a', st: 'hood', p: '#e2557a', x: ['phones', 'sport'], i: 'mic', sh: '#ffd34a' },
  kolah: { s: 0, k: 0, kc: 4, t: '#fff6e8', v: '#7a4a2e', st: 'vest', p: '#4a3a34', h: 'se', x: ['stache', 'tape'], i: 'hatpin' },
  pej: { s: 1, k: 1, kc: 0, t: '#ffc62e', st: 'hood', p: '#1b2a6b', x: ['glasses', 'sport'], i: 'selfie', sh: '#e0243f' },
  jooje: { s: 1, k: 6, kc: 5, r: '#e0567a', t: '#17a2a0', f: 1, st: 'dress', b: '#e0a83e', p: '#5a4a5a', x: ['apron', 'glasses'], a: '#fff1cf', h: 'jooje', i: 'juj', z: .96 },
  charkh: { s: 2, k: 0, kc: 4, t: '#f2efe2', v: '#c8502a', st: 'over', p: '#c8502a', x: ['stache2', 'thick'], h: 'takht', i: 'charkh', z: 1.05 },
};
const ROV = [
  { s: 1, k: 6, kc: 0, r: '#e2557a', t: '#8a4fb0', st: 'mant', p: '#2b2f4a', x: ['lash', 'bag', 'lips'] }, { s: 0, k: 7, kc: 1, t: '#e8463a', st: 'hood', p: '#33405e', x: ['sport'] }, { s: 2, k: 8, kc: 0, r: '#0f7f86', t: '#f0c04a', st: 'mant', p: '#3b3440', x: ['lash', 'glasses'] },
  { s: 1, k: 1, kc: 0, t: '#17a2a0', b: '#fff6e0', st: 'stripe', p: '#5a4334', x: ['bag'] }, { s: 0, k: 2, kc: 3, t: '#e08a1c', f: 1, st: 'dress', p: '#fff1dc', x: ['lash', 'lips'] }, { s: 1, k: 10, kc: 4, t: '#5f7a4e', in: '#fff6e0', st: 'cardi', p: '#4a4f5e', x: ['stache', 'glasses'] } ];
// بازیکن: مدل مو، لباس
const HAIR = [0, 6, 1, 2, 3, 4, 5, 8, 7, 11, 12], HAIRN = ['کوتاه', 'روسری', 'فر', 'بلند', 'گوجه‌ای', 'دم‌اسبی', 'چتری', 'مقنعه', 'ریش‌دار', 'خرگوشی', 'سیخ‌سیخی'];
const WEAR = [ { t: '#12a79c', st: 'hood', p: '#3a3a66', x: ['sport'], r: '#e8463a' }, { t: '#e8463a', st: 'mant', b: '#f0bb3c', p: '#f3e4c8', r: '#17a2a0' }, { t: '#f0b02c', st: 'tee', b: '#c8262e', p: '#33508a', x: ['sport', 'short'], r: '#c8262e' }, { t: '#1f5fb8', b: '#fff6e0', st: 'stripe', p: '#f3e4c8', x: ['sport'], r: '#f0b02c' }, { t: '#c8262e', f: 1, st: 'dress', b: '#e0a83e', p: '#7b2a4a', r: '#f0b02c' }, { t: '#fff6e8', v: '#6a3f2a', st: 'vest', p: '#3b3440', r: '#8a2434' }, { t: '#8a4fb0', st: 'hood', p: '#2b2f4a', x: ['sport'], r: '#f0b02c' }, { t: '#0f7f86', st: 'mant', b: '#fff6e0', p: '#2b2f4a', r: '#e2557a' }, { t: '#333552', in: '#ffffff', b: '#c8262e', st: 'suit', p: '#333552', r: '#e0a83e' }, { t: '#e2557a', st: 'tee', b: '#ffffff', p: '#3b3440', x: ['sport', 'short'], r: '#12a79c' } ];
const HATK = ['', ...Object.keys(window.Mardom?.HATS || {})], N = [4, HAIR.length, 7, WEAR.length, HATK.length];
const me = l => ({ ...WEAR[l[3]], s: l[0], k: HAIR[l[1]], kc: l[2], h: HATK[l[4]] || undefined, x: [...(WEAR[l[3]].x || []), ...([1, 3, 4, 5, 6, 7, 9].includes(l[1]) ? ['lash'] : [])] });
const ALL = { ...FOLK, ...SHOP, ...Object.fromEntries(ROV.map((r, i) => ['r' + i, r])), ...Object.fromEntries(WEAR.map((_, i) => ['me' + i, me([i % 4, i % HAIR.length, i % 7, i, 0])])), ...Object.fromEntries(HATK.slice(1).map((h, i) => ['h' + i, me([i % 4, [0, 3, 2, 8, 5][i % 5], i % 6, (i * 3) % 10, i + 1])])) };
return { FOLK, SHOP, ROV, HAIRN, WEAR, HATK, N, me, ALL } })();
