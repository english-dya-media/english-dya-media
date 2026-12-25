'use strict';
// Concept figure: three stages of creep, displacement and velocity one under the other. Schematic, no numbers.
//   primary (rate falls), secondary (steady, lowest rate), tertiary (rate rises to failure): Varnes 1978; Terzaghi 1950 on creep before slides; used in TRB Special Report 247
const K = require('../../lib/figkit'), { C, X0, X1, text, line, card, cards, chart, RED, GREEN, AMBER } = K;
const v = x => 0.10 + 0.42 * Math.exp(-x / 0.07) + (x > 0.6 ? 0.085 * (0.4 / (1.035 - x) - 0.92) * K.clamp((x - 0.6) / 0.06) : 0), N = 400, D = [0]; for (let i = 1; i <= N; i++) D.push(D[i - 1] + v((i - 0.5) / N) / N);
const d = x => { const i = Math.min(N - 1, Math.floor(x * N)); return (D[i] + (D[i + 1] - D[i]) * (x * N - i)) / D[N]; }, vm = v(1);
K.figure({ dir: __dirname, chip: 'CREEP', title: ['Before many slopes fail,', 'they pass through <o>three stages</o>'], draw: ctx => {
  card(ctx, X0, 290, 940, 610); const Z = [[0, 0.24, 'rgba(63,138,60,0.10)', 'slows down', '1'], [0.24, 0.62, 'rgba(201,135,24,0.11)', 'steady', '2'], [0.62, 1, 'rgba(210,64,42,0.12)', 'speeds up', '3']];
  const x = 130, w = 820; for (const [a, b, c, s, n] of Z) { ctx.fillStyle = c; ctx.fillRect(x + w * a, 312, w * (b - a), 560); text(ctx, s, x + w * a + 56, 345, 24, { font: 'TB', color: n === '1' ? GREEN : n === '2' ? AMBER : RED }); K.disc(ctx, x + w * a + 30, 337, n, n === '1' ? GREEN : n === '2' ? AMBER : RED, 15); }
  const A = chart(ctx, { x, y: 385, w, h: 235, yl: 'displacement' }); A.line(d, C.eff, 7); const B = chart(ctx, { x, y: 680, w, h: 170, yl: 'velocity', xl: 'time', xly: 877 }); B.line(q => v(q) / vm, C.ink, 7); line(ctx, [[x + w, 385], [x + w, 850]], RED, 4, { dash: [10, 8] }); text(ctx, 'failure', x + w - 12, 662, 24, { font: 'TB', color: RED, align: 'right' }); A.dot(1, 1, 11, RED); B.dot(1, 1, 11, RED);
  cards(ctx, 918, 178, [{ n: 1, nc: GREEN, t: 'Primary', big: 25, l: ['The slope adjusts. Every', 'day it moves a little <gr>less</gr>', 'than the day before.'].map(s => s.replace(/<\/?gr>/g, '')), size: 22 }, { n: 2, nc: AMBER, t: 'Secondary', big: 25, l: ['It creeps at a steady', 'rate, sometimes for', 'years or decades.'] }, { n: 3, nc: RED, t: 'Tertiary', big: 25, l: ['It speeds up, day after', 'day. This is the time', '<o>to act</o>.'] }]);
  cards(ctx, 1114, 142, [{ t: 'THE POINT', l: ['Total movement hides the stage.', '<o>The velocity shows it.</o>'], size: 23, lh: 33 }, { t: 'KEEP IN MIND', hc: C.eff, l: ['Real curves are bumpy: rain can start', 'a stage, and some slopes calm down.'], size: 22, lh: 32 }]);
} });
