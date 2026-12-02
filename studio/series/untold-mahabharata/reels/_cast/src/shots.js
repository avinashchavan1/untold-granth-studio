// ===== M01 look audition (owner picks): goddess A/B/C (+ eight-armed B), Kansa A/B/C, Devaki + Vasudeva A/B =====
function buildScenes() {}
const L_PORT = { rim: '#ffe0a0', rimA: 0.6, dir: 1 };
function backdrop(c, col) { const r = rng(7); wash(c, r, -M, -M, W + 2 * M, H + 2 * M, [[0, '#14122e'], [.45, '#2a2048'], [.75, col || '#6a4a5a'], [1, '#2a1e2a']], { n: 420, alpha: 0.45, th: [30, 90], len: [200, 600] }); glow(c, 540, 1000, 620, '#ffd890', 0.28); dab(c, 540, 1585, 330, 40, 0, '#0a0814', 0.45); }
const fig = (key, pose, o = {}) => (c, t) => drawFigure(c, CH[key], P(Object.assign({ eye: 1, smile: 0.25, gaze: [0.25, 0] }, pose || {})), { x: o.x || 540, y: o.y || 1580, s: o.s || 980, face: o.face || 1 }, L_PORT);
const ASK = [
  (c, t) => drawDevi(c, 'devi_a', 540, 1560, 900, 1, L_PORT, { t, arms: 4 }),
  (c, t) => drawDevi(c, 'devi_b', 540, 1560, 900, 1, L_PORT, { t, arms: 4 }),
  (c, t) => drawDevi(c, 'devi_c', 540, 1560, 900, 1, L_PORT, { t, arms: 4 }),
  (c, t) => drawDevi(c, 'devi_a', 540, 1560, 900, 1, L_PORT, { t, arms: 8 }),
  fig('kansa_a', { brow: 0.5, smile: -0.1 }), fig('kansa_b', { brow: 0.5, smile: -0.1 }), fig('kansa_c', { brow: 0.6, smile: -0.1 }),
  (c, t) => { fig('vasudeva_a', {}, { x: 360, s: 900 })(c, t); fig('devaki_a', { gaze: [-0.3, 0] }, { x: 720, s: 800, face: -1 })(c, t); },
  (c, t) => { fig('vasudeva_b', {}, { x: 360, s: 900 })(c, t); fig('devaki_b', { gaze: [-0.3, 0] }, { x: 720, s: 800, face: -1 })(c, t); },
];
const SHOTS = {}; ASK.forEach((draw, i) => { SHOTS[i + 1] = (ctx, u, p, sh, t) => { backdrop(ctx); draw(ctx, 1.0); }; });
