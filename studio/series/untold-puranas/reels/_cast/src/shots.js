// ===== P01 look audition (owner picks Dec 5 2026: Shiva A, Vishnu A, Brahma A, the standing halo versions) =====
// (a front-facing seated "murti" version was tried and the owner preferred these; drawMurti stays in art/chars.js for later use)
function buildScenes() {}
const L_PORT = { rim: '#ffe0a0', rimA: 0.6, dir: 1 };
function backdrop(c, col) { const r = rng(7); wash(c, r, -M, -M, W + 2 * M, H + 2 * M, [[0, '#14122e'], [.45, '#2a2048'], [.75, col || '#6a4a5a'], [1, '#2a1e2a']], { n: 420, alpha: 0.45, th: [30, 90], len: [200, 600] }); glow(c, 540, 1000, 620, '#ffd890', 0.28); dab(c, 540, 1585, 330, 40, 0, '#0a0814', 0.45); }
const shiva = k => (c, t) => { const f = drawFourArmed(c, k, 540, 1580, 980, 1, L_PORT, { t, items: ['trishula', 'rosary'], haloCol: '#cfe6ff', pose: { smile: 0.25, eye: 0.75 } }); shivaMarks(c, f, 980, 1, t); };
const vishnu = k => (c, t) => { const f = drawFourArmed(c, k, 540, 1580, 980, 1, L_PORT, { t, items: ['chakra', 'conch'], front: 'lotus', pose: { smile: 0.4 } }); vishnuMarks(c, f, 980, 1); };
const brahma = k => (c, t) => { divineHalo(c, [550, 1580 - 0.9 * 980], 980 * 1.25, '#ffd890', t); const f = drawFourArmed(c, k, 540, 1580, 980, 1, L_PORT, { t, halo: false, items: ['book', 'vessel'], pose: { smile: 0.3 } }); brahmaHeads(c, f, CH[k], 980, 1); const g = drawFigure(c, CH[k], P({ eye: 1, smile: 0.3, gaze: [0.15, 0], handN: 'palm', aN: [0.13, 0.07] }), { x: 540, y: 1580, s: 980, face: 1 }, L_PORT); godItem(c, 'rosary', g.handF[0], g.handF[1], 780, t); };
const ASK = [...['shiva_a', 'shiva_b', 'shiva_c'].map(shiva), ...['vishnu_a', 'vishnu_b', 'vishnu_c'].map(vishnu), ...['brahma_a', 'brahma_b', 'brahma_c'].map(brahma)];
const SHOTS = {}; ASK.forEach((draw, i) => { SHOTS[i + 1] = (ctx, u, p, sh, t) => { backdrop(ctx); draw(ctx, 1.0); }; });
