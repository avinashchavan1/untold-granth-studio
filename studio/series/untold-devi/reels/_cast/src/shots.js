// ===== D01 look audition (owner picks): the Devi's battle form A/B/C on her lion; Mahishasura A/B/C =====
function buildScenes() {}
const L_PORT = { rim: '#ffe0a0', rimA: 0.6, dir: 1 };
function backdrop(c, col) { const r = rng(7); wash(c, r, -M, -M, W + 2 * M, H + 2 * M, [[0, '#14122e'], [.45, '#2a2048'], [.75, col || '#6a4a5a'], [1, '#2a1e2a']], { n: 420, alpha: 0.45, th: [30, 90], len: [200, 600] }); glow(c, 540, 1000, 620, '#ffd890', 0.28); dab(c, 540, 1585, 330, 40, 0, '#0a0814', 0.45); }
const onLion = (key, arms) => (c, t) => { const L = drawLion(c, 500, 1600, 900, 1, t, { roar: 0.6 }); drawDevi(c, key, L.back[0] + 10, L.back[1] + 60, 720, 1, L_PORT, { t, arms, dy: 0.36 * 720, pose: { sit: 1 } }); };
const ASK = [
  onLion('durga_a', 8), onLion('devi_a', 8), onLion('durga_c', 18),
  (c, t) => drawMahisha(c, 'man', 540, 1580, 980, -1, L_PORT, { sword: 1 }),
  (c, t) => drawMahisha(c, 'head', 540, 1580, 980, -1, L_PORT, { sword: 1 }),
  (c, t) => drawMahisha(c, 'beast', 640, 1560, 900, -1, L_PORT, { t, breath: 1 }),
];
const SHOTS = {}; ASK.forEach((draw, i) => { SHOTS[i + 1] = (ctx, u, p, sh, t) => { backdrop(ctx, i > 2 ? '#5a2a2a' : null); draw(ctx, 1.0); }; });
