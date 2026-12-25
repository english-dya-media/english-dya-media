'use strict';
// Concept figure: movement of surface points and the shape of the slip surface. Schematic, no numbers.
//   rotational slides move along a concave surface: the head drops, the toe is pushed up; translational slides move along a more or less planar surface
//   (USGS Fact Sheet 2004-3072; Cruden & Varnes 1996); surface vectors run roughly parallel to the slip surface below them (kinematics of a block on a surface)
const K = require('../../lib/figkit'), { C, X0, X1, text, scene, line, area, ar, note, cards, bez, label, SURF } = K;
function slope(ctx, y0, kind) {
  const g = K.lin([[60, y0 + 250], [250, y0 + 250], [650, y0 + 96], [1020, y0 + 80]]); K.under(ctx, 'soil', g, X0, X1, y0 + 330, { seed: 4 });
  const S = kind === 'rot' ? bez([706, g(706)], [560, y0 + 350], [196, g(196)]) : [[706, g(706)], [672, y0 + 146], [300, y0 + 290], [214, g(214)]], top = K.pts(g, S[S.length - 1][0], 706, 60), P = [...top, ...S];
  area(ctx, 'slide', P, { seed: 8 }); line(ctx, S, SURF, 5, { dash: [15, 10] }); K.grass(ctx, g, X0, X1, { seed: 6 }); return { g, S };
}
K.figure({ dir: __dirname, chip: 'READING THE SURFACE', title: ['Surface movement shows', 'the shape of the <o>slip surface</o>'], draw: ctx => {
  const H = 330; scene(ctx, X0, 290, 940, H, () => { const { g } = slope(ctx, 290, 'rot'); for (const [x, a, l] of [[650, 62, 84], [560, 43, 84], [450, 24, 84], [340, 4, 84], [250, -22, 80]]) { const r = a * Math.PI / 180, y = g(x) - 3; ar(ctx, x, y, x - l * Math.cos(r), y + l * Math.sin(r), C.eff, { w: 9, head: 25 }); ctx.fillStyle = C.ink; ctx.beginPath(); ctx.arc(x, y, 8, 0, 6.2832); ctx.fill(); } });
  K.disc(ctx, 106, 326, 1, C.ink); text(ctx, 'Rotational: the vectors turn', 134, 335, 25, { font: 'TB' }); note(ctx, 'curved slip surface', 720, 560, 480, 519, { size: 23 }); text(ctx, 'down at the head', 740, 352, 23, { font: 'TB', color: C.eff }); text(ctx, 'up at the toe', 96, 482, 23, { font: 'TB', color: C.eff });
  scene(ctx, X0, 290 + H + 18, 940, H, () => { const { g } = slope(ctx, 290 + H + 18, 'tra'); for (const x of [650, 560, 470, 380, 290]) { const y = g(x) - 3, r = 21 * Math.PI / 180; ar(ctx, x, y, x - 84 * Math.cos(r), y + 84 * Math.sin(r), C.eff, { w: 9, head: 25 }); ctx.fillStyle = C.ink; ctx.beginPath(); ctx.arc(x, y, 8, 0, 6.2832); ctx.fill(); } });
  K.disc(ctx, 106, 674, 2, C.ink); text(ctx, 'Translational: the vectors stay parallel', 134, 683, 25, { font: 'TB' }); note(ctx, 'planar slip surface', 720, 908, 500, 866, { size: 23 }); text(ctx, 'the same direction everywhere', 134, 718, 23, { font: 'TB', color: C.eff });
  cards(ctx, 988, 268, [{ t: 'WHY IT WORKS', l: ['A block that slides moves', '<o>parallel to the surface</o>', '<o>below it</o>. So the arrow at', 'each point copies the tilt', 'of the slip surface under it.'] }, { t: 'WHAT YOU NEED', l: ['Points on the slope that', 'are measured again and', 'again, in plan <o>and in</o>', '<o>height</o>. Without height', 'the turn stays hidden.'] }, { t: 'KEEP IN MIND', hc: C.eff, w: 0.94, l: ['A first idea, no proof:', 'a moving mass bends', 'and breaks up, too.', 'Boreholes show the', 'real depth.'] }]);
} });
