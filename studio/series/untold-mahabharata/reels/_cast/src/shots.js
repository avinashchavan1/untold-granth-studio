// ===== M04–M06 look audition (owner picks): Krishna A/B/C, Arjuna A/B/C, Draupadi A/B/C, Bhima A/B/C =====
// (earlier auditions are in git history; their picks are locked in series.json → character_looks)
function buildScenes() {}
const L_PORT = { rim: '#ffe0a0', rimA: 0.6, dir: 1 };
function backdrop(c, col) { const r = rng(7); wash(c, r, -M, -M, W + 2 * M, H + 2 * M, [[0, '#14122e'], [.45, '#2a2048'], [.75, col || '#6a4a5a'], [1, '#2a1e2a']], { n: 420, alpha: 0.45, th: [30, 90], len: [200, 600] }); glow(c, 540, 1000, 620, '#ffd890', 0.28); dab(c, 540, 1585, 330, 40, 0, '#0a0814', 0.45); }
const fig = (key, pose, o = {}) => (c, t) => drawFigure(c, CH[key], P(Object.assign({ eye: 1, smile: 0.25, gaze: [0.25, 0] }, pose || {})), { x: o.x || 540, y: o.y || 1580, s: o.s || 980, face: o.face || 1 }, L_PORT);
const krishna = k => (c, t) => { const f = fig(k, { smile: 0.45 })(c, t); peacockFeather(c, f.HC, 980, t); };
const bhima = k => (c, t) => { const f = fig(k, { brow: 0.25, handN: 'fist', aN: [0.2, -0.12], mace: 0 })(c, t); gada(c, f.handN, 980); };
const ASK = [
  ...['krishna_a', 'krishna_b', 'krishna_c'].map(krishna),
  ...['arjuna_a', 'arjuna_b', 'arjuna_c'].map(k => fig(k, { brow: 0.15 })),
  ...['draupadi_a', 'draupadi_b', 'draupadi_c'].map(k => fig(k, { gaze: [0.2, 0], smile: 0.15 }, { s: 900 })),
  ...['bhima_a', 'bhima_b', 'bhima_c'].map(bhima),
];
const SHOTS = {}; ASK.forEach((draw, i) => { SHOTS[i + 1] = (ctx, u, p, sh, t) => { backdrop(ctx); draw(ctx, 1.0); }; });
