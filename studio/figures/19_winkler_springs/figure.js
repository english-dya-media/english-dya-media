'use strict';
// Concept figure: the Winkler spring model. Facts used (checked on the web, 20 Dec 2026):
//   Emil Winkler, 1867 (Prague): the reaction of the ground at a point is proportional to the settlement at that point and does not
//     depend on the settlement of neighbouring points, p = k_s * w: a bed of independent springs
//     (Wikipedia "Emil Winkler"; Dillard et al. 2018, review for the 150th anniversary; Dietrich, "On the validity of Winkler's principle",
//     ISSMGE online library; Boudaa, Khalfallah & Bilotta 2019)
//   k_s = pressure / settlement: the modulus (coefficient) of subgrade reaction, force / length^3, so kN/m3 with p in kPa and w in m
//     (LUSAS note "Winkler spring models"; STRUCTURE magazine, "Subgrade modulus revisited")
//   no shear passes between neighbouring springs: only the loaded area deflects and the surface steps at its edge; a continuum carries
//     shear, so the ground beside the footing settles too and there is no step (LUSAS note; Boudaa et al. 2019; Chalmers thesis no. 160481)
//   uniform load on a flexible raft: Winkler springs give a uniform settlement, an elastic continuum a dish (LUSAS note; STRUCTURE magazine)
//   k_s is not a soil property: it depends on the size of the loaded area (Terzaghi 1955, as reported by STRUCTURE magazine; LUSAS note)
//   Pasternak (1954): the springs are linked by a layer that deforms only in shear (Selvadurai 1976; Pantelidis 2020)
//   The settlements in the picture are schematic and exaggerated: nothing is computed and there are no numbers on the figure.
const f = require('../../lib/fig');
const { C, FW, MX, card, text, lines, heading, keep, scene, ground, surface, arrow, figure } = f;
const SY = 306, SH = 442, MID = FW / 2, XL = (MX + MID) / 2, XR = (MID + FW - MX) / 2;        // the scene and the middle of its two halves
const Y0 = 548, W = 30, BF = 148, HF = 48, BASE = 694;                                         // ground level, settlement, footing width (its edges fall between two springs) and height, foot of the springs
const GREY = '#C9D3DC', BROWN = '#7A5A2E', WHITE = 'rgba(255,253,248,0.95)', SOIL = 'rgba(222,198,150,0.92)', SKY = 'rgba(240,244,246,0.92)';
const bowl = d => (d <= BF / 2 ? 1 : 1 / (1 + Math.pow((d - BF / 2) / 50, 1.5)));             // a continuum beside a footing: the settlement fades with distance
const sL = x => Y0 + W * bowl(Math.abs(x - XL));
const SPR = [-203.5, -166.5, -129.5, -92.5, -55.5, -18.5, 18.5, 55.5, 92.5, 129.5, 166.5, 203.5];   // spring positions, measured from the middle of the footing

function footing(ctx, xc) {
  const top = Y0 + W - HF;
  ctx.fillStyle = GREY; ctx.strokeStyle = C.ink; ctx.lineWidth = 4; ctx.lineJoin = 'round'; ctx.beginPath(); ctx.rect(xc - BF / 2, top, BF, HF); ctx.fill(); ctx.stroke();
  ctx.strokeStyle = 'rgba(19,32,44,0.6)'; ctx.lineWidth = 2; ctx.setLineDash([7, 5]); ctx.beginPath(); ctx.moveTo(xc - BF / 2 + 5, Y0); ctx.lineTo(xc + BF / 2 - 5, Y0); ctx.stroke(); ctx.setLineDash([]);   // where the ground was
  arrow(ctx, xc + 30, Y0 + 13, xc + 30, Y0 + W - 3, { w: 2.5, head: 8 }); arrow(ctx, xc + 30, Y0 + 13, xc + 30, Y0 + 3, { w: 2.5, head: 8 });
  text(ctx, '<m>w</m>', xc + 40, Y0 + W - 7, 25);
  arrow(ctx, xc, SY + 112, xc, top - 7, { w: 15, head: 38, color: C.eff, outline: WHITE, outlineW: 5 });
}
function spring(ctx, x, top, col) {                        // a coil from its cap down to the rigid base
  const a = top + 9, b = BASE - 8, n = 6, h = (b - a) / n;
  ctx.strokeStyle = col; ctx.lineWidth = 3.6; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(x, top); ctx.lineTo(x, a);
  for (let i = 0; i < n; i++) { ctx.lineTo(x + 11, a + (i + 0.25) * h); ctx.lineTo(x - 11, a + (i + 0.75) * h); }
  ctx.lineTo(x, b); ctx.lineTo(x, BASE); ctx.stroke();
}
function lead(ctx, x1, y1, x2, y2) {
  ctx.strokeStyle = C.ink; ctx.fillStyle = C.ink; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke(); ctx.beginPath(); ctx.arc(x2, y2, 4.5, 0, 6.2832); ctx.fill();
}

figure({
  dir: __dirname, chip: 'SOIL–STRUCTURE INTERACTION',
  title: ['The Winkler model: the ground', 'as a bed of <o>independent springs</o>'],
  draw(ctx) {
    // ---------- the same footing on real ground and on Winkler springs ----------
    scene(ctx, MX, SY, FW - 2 * MX, SH, () => {
      ctx.beginPath(); ctx.moveTo(MX, Y0); ctx.lineTo(MID, Y0); for (let x = MID; x >= MX; x -= 4) ctx.lineTo(x, sL(x)); ctx.closePath(); ctx.fillStyle = 'rgba(221,78,14,0.24)'; ctx.fill();   // how far the surface went down
      ctx.strokeStyle = 'rgba(19,32,44,0.55)'; ctx.lineWidth = 2; ctx.setLineDash([8, 6]); ctx.beginPath(); ctx.moveTo(MX, Y0); ctx.lineTo(MID, Y0); ctx.stroke(); ctx.setLineDash([]);          // the ground before loading
      ground(ctx, sL, MX, MID, SY + SH, { seed: 19, speckles: 560 });
      surface(ctx, sL, MX, MID, { seed: 19, bare: [[MX, MID]] });
      for (const k of [-2, -1, 0, 1, 2]) { const a = k * 20 * Math.PI / 180, x0 = XL + k * 27, y0 = Y0 + W + 14; arrow(ctx, x0, y0, x0 + Math.sin(a) * 74, y0 + Math.cos(a) * 74, { w: 4.5, head: 14, color: BROWN }); }   // the load spreads
      footing(ctx, XL);
      ctx.fillStyle = 'rgba(223,195,142,0.30)'; ctx.fillRect(MID, Y0, FW - MX - MID, BASE - Y0);                                           // a faint hint of ground behind the springs
      for (const d of SPR) {
        const x = XR + d, loaded = Math.abs(d) < BF / 2, top = Y0 + (loaded ? W : 0);
        spring(ctx, x, top + 14, loaded ? C.eff : C.ink);
        ctx.fillStyle = '#DFC38E'; ctx.strokeStyle = '#54401F'; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(x - 16.5, top, 33, 15, 3); ctx.fill(); ctx.stroke();   // each spring carries its own piece of the surface
      }
      ctx.strokeStyle = C.ink; ctx.lineWidth = 5; ctx.lineCap = 'butt'; ctx.beginPath(); ctx.moveTo(MID + 14, BASE); ctx.lineTo(FW - MX - 14, BASE); ctx.stroke();       // the rigid base
      ctx.lineWidth = 2.5; for (let x = MID + 26; x < FW - MX - 14; x += 17) { ctx.beginPath(); ctx.moveTo(x, BASE + 3); ctx.lineTo(x - 11, BASE + 16); ctx.stroke(); }
      footing(ctx, XR);
      ctx.strokeStyle = 'rgba(19,32,44,0.35)'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(MID, SY); ctx.lineTo(MID, SY + SH); ctx.stroke();
    });
    for (const xc of [XL, XR]) keep(ctx, xc - 22, SY + 108, 44, Y0 + W - HF - SY - 108, 'the load arrow');
    heading(ctx, 'REAL GROUND', MX + 26, SY + 46); text(ctx, 'one continuous body', MX + 26, SY + 76, 21, { color: C.soft });
    heading(ctx, 'WINKLER MODEL', MID + 26, SY + 46); text(ctx, 'a row of separate springs', MID + 26, SY + 76, 21, { color: C.soft });
    text(ctx, '<o>load</o>', XL + 26, SY + 160, 23, { font: 'TB' }); text(ctx, '<o>load</o>', XR + 26, SY + 160, 23, { font: 'TB' });
    lines(ctx, ['the ground', 'beside it', '<o>settles too</o>'], MX + 26, SY + 142, 22, { font: 'TB', lh: 29 });
    lead(ctx, MX + 86, SY + 210, XL - 128, (Y0 + sL(XL - 128)) / 2);
    lines(ctx, ['the springs', 'beside it', '<o>do not move</o>'], MID + 26, SY + 142, 22, { font: 'TB', lh: 29 });
    lead(ctx, MID + 96, SY + 210, XR - 129.5, Y0 + 7);
    text(ctx, 'the soil spreads the load', XL, SY + SH - 34, 21, { font: 'TB', align: 'center', halo: SOIL, haloW: 7 });
    text(ctx, 'settlement exaggerated', FW - MX - 18, SY + SH - 12, 19, { color: C.soft, align: 'right' });
    // ---------- the model in one line / its weak point ----------
    const YA = SY + SH + 20, HA = 232, YB = YA + HA + 20, HB = 1248 - YB, X1 = MX, X2 = MX + 480;
    card(ctx, X1, YA, 460, HA); card(ctx, X2, YA, 460, HA);
    heading(ctx, 'THE MODEL (WINKLER, 1867)', X1 + 26, YA + 40);
    text(ctx, '<m>p</m><p> = </p><m>k</m><s>s</s><p> · </p><m>w</m>', X1 + 26, YA + 108, 56, { font: 'TB' });
    [['<m>p</m>', 'pressure under the footing, kPa'], ['<m>w</m>', 'settlement at that point, m'], ['<m>k</m><s>s</s>', 'modulus of subgrade reaction, kN/m³']].forEach(([sym, what], i) => {
      text(ctx, sym, X1 + 26, YA + 152 + i * 29, 23); text(ctx, what, X1 + 64, YA + 152 + i * 29, 21, { color: C.soft, maxWidth: 384 });
    });
    heading(ctx, 'ITS WEAK POINT', X2 + 26, YA + 40);
    lines(ctx, ['Each spring <o>works alone</o>.', 'No shear passes to its', 'neighbours, so the ground', 'beside the footing stays put.'], X2 + 26, YA + 86, 24, { lh: 35, maxWidth: 408 });
    // ---------- a second symptom / what to keep in mind ----------
    card(ctx, X1, YB, 460, HB); card(ctx, X2, YB, 460, HB);
    heading(ctx, 'UNIFORM LOAD, FLEXIBLE RAFT', X1 + 26, YB + 40);
    const cx = X1 + 230, L0 = YB + 94, half = 150, xa = X1 + 26, xb = X1 + 434, dish = x => L0 + 52 * Math.exp(-0.6 * Math.pow((x - cx) / half, 2));
    ctx.strokeStyle = C.ink; ctx.lineWidth = 3; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(cx - half, L0 - 38); ctx.lineTo(cx + half, L0 - 38); ctx.stroke();
    for (let i = 0; i <= 8; i++) { const x = cx - half + i * half / 4; arrow(ctx, x, L0 - 38, x, L0 - 9, { w: 3, head: 10 }); }
    ctx.strokeStyle = 'rgba(19,32,44,0.45)'; ctx.lineWidth = 2; ctx.setLineDash([7, 5]); ctx.beginPath(); ctx.moveTo(xa, L0); ctx.lineTo(xb, L0); ctx.stroke(); ctx.setLineDash([]);
    ctx.strokeStyle = BROWN; ctx.lineWidth = 5; ctx.lineJoin = 'round'; ctx.beginPath(); for (let x = xa; x <= xb; x += 3) (x === xa ? ctx.moveTo(x, dish(x)) : ctx.lineTo(x, dish(x))); ctx.stroke();
    ctx.strokeStyle = C.eff; ctx.lineWidth = 4.5; ctx.beginPath(); ctx.moveTo(xa, L0); ctx.lineTo(cx - half, L0); ctx.lineTo(cx - half, L0 + 37); ctx.lineTo(cx + half, L0 + 37); ctx.lineTo(cx + half, L0); ctx.lineTo(xb, L0); ctx.stroke();
    keep(ctx, xa, L0 - 40, xb - xa, 96, 'the two settlement lines');
    ctx.strokeStyle = C.eff; ctx.beginPath(); ctx.moveTo(xa, YB + 176); ctx.lineTo(xa + 34, YB + 176); ctx.stroke(); text(ctx, '<o>Winkler: uniform, with a step</o>', xa + 46, YB + 183, 20, { font: 'TB' });
    ctx.strokeStyle = BROWN; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(xa, YB + 204); ctx.lineTo(xa + 34, YB + 204); ctx.stroke(); text(ctx, 'elastic continuum: a wider dish', xa + 46, YB + 211, 20, { font: 'TB', color: BROWN });
    heading(ctx, 'KEEP IN MIND', X2 + 26, YB + 40);
    lines(ctx, ['<m>k</m><s>s</s> is <o>not a soil constant</o>:', 'it changes with the size', 'of the footing.'], X2 + 26, YB + 82, 24, { lh: 31, maxWidth: 408 });
    lines(ctx, ['Linking the springs with a shear', 'layer (Pasternak, 1954) helps.'], X2 + 26, YB + 184, 21, { color: C.soft, lh: 27, maxWidth: 408 });
  },
});
