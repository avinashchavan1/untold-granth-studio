// ===== M03 look audition (owner picks): Kunti A/B/C, Karna A/B/C, Surya A/B/C =====
// (M01's goddess/Kansa/Devaki panels are in git history; their picks are locked in series.json → character_looks)
function buildScenes() {}
const L_PORT = { rim: '#ffe0a0', rimA: 0.6, dir: 1 };
function backdrop(c, col) { const r = rng(7); wash(c, r, -M, -M, W + 2 * M, H + 2 * M, [[0, '#14122e'], [.45, '#2a2048'], [.75, col || '#6a4a5a'], [1, '#2a1e2a']], { n: 420, alpha: 0.45, th: [30, 90], len: [200, 600] }); glow(c, 540, 1000, 620, '#ffd890', 0.28); dab(c, 540, 1585, 330, 40, 0, '#0a0814', 0.45); }
const fig = (key, pose, o = {}) => (c, t) => drawFigure(c, CH[key], P(Object.assign({ eye: 1, smile: 0.25, gaze: [0.25, 0] }, pose || {})), { x: o.x || 540, y: o.y || 1580, s: o.s || 980, face: o.face || 1 }, L_PORT);
const sun = key => (c, t) => { sunHalo(c, 540, 700, 190, t); fig(key, { smile: 0.35 })(c, t); };
const ASK = [
  fig('kunti_a', { gaze: [0.2, 0] }, { s: 900 }), fig('kunti_b', { gaze: [0.2, 0] }, { s: 900 }), fig('kunti_c', { gaze: [0.2, 0] }, { s: 900 }),
  ...['karna_a', 'karna_b', 'karna_c'].map(k => (c, t) => { fig(k, { brow: 0.2 })(c, t); kavacha(c, 540, 1580, 980, 1, t); }),
  sun('surya_a'), sun('surya_b'), sun('surya_c'),
];
const SHOTS = {}; ASK.forEach((draw, i) => { SHOTS[i + 1] = (ctx, u, p, sh, t) => { backdrop(ctx); draw(ctx, 1.0); }; });
