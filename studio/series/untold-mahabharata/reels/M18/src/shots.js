// ===== Reel M18 — "Lord Krishna's Most Famous Verse Has a Missing Half" — SHORT40, 8 shots =====
// Bhagavad Gita = Mahabharata CE Bhishma 6.23-6.24: 1.47 (Arjuna sits down in the chariot, casting aside bow and arrows, shaken by grief),
// 2.47 (your right is to the action alone, never to its fruits; do not make the fruit your motive; let there be no attachment to inaction),
// 2.48 (steady in yoga, do your work, the same in success and failure). Looks: Lord Krishna (krishna_a), Arjuna (arjuna_b) = owner's picks;
// Hanuman ji on the flag = the Ramayana series' look (as M05/M13). Minor, Claude's picks: the soldiers of the ranks and their banners (as M13).
// Set, chariot and ranks: as M13 (Kurukshetra at sunrise). Arjuna never picks the bow up here (he says करिष्ये वचनं तव only at 18.73).
function buildScenes() {
  // the plain of Kurukshetra at sunrise, before the first arrow: a clear dawn sky, low far hills, a wide dusty field
  const r = rng(1313), sky = newLayer(0.05), far = newLayer(0.25), mid = newLayer(0.6), fg = newLayer(1.25);
  wash(sky.x, r, -M, -M, W + 2 * M, HORIZON + M + 60, [[0, '#18204a'], [.35, '#3e3a78'], [.6, '#9a5a7a'], [.8, '#e48a5a'], [.93, '#f8b868'], [1, '#ffe0a0']], { n: 520, alpha: 0.45, th: [26, 80], len: [240, 700] });
  for (let i = 0; i < 9; i++) { const cy = 220 + r() * (HORIZON - 380), cx = r() * W, L = 300 + r() * 420, k0 = cy / HORIZON; for (let k = 0; k < 4; k++) stroke(sky.x, cx - L / 2 + r() * 60, cy + k * 8, cx + L / 2 - r() * 60, cy + k * 8, 14 + r() * 12, k > 1 ? mix('#ffb07a', '#ffe2b8', k0) : '#5a4a7a', 0.28, (r() - .5) * .04); }
  glow(sky.x, 780, HORIZON - 30, 300, '#ffe6a8', 0.5); dab(sky.x, 780, HORIZON - 30, 56, 56, 0, '#fff2c8', 0.95);   // the sun just up
  [['#7a5a7a', 70, 0.8, 0], ['#5a4466', 40, 1.2, -6]].forEach(([col, amp, rough, k]) => { const pts = ridge(r, -M, W + M, HORIZON + 10 - k, amp, 24, rough), x = far.x; x.beginPath(); x.moveTo(-M, HORIZON + 90); pts.forEach(q => x.lineTo(q[0], q[1])); x.lineTo(W + M, HORIZON + 90); x.closePath(); x.fillStyle = col; x.fill(); });
  wash(mid.x, r, -M, HORIZON + 30, W + 2 * M, H + M - HORIZON, [[0, '#c08a5e'], [.25, '#946048'], [.6, '#603e32'], [1, '#2c1e1c']], { n: 420, alpha: 0.5, th: [14, 44], len: [120, 420] });
  for (let i = 0; i < 50; i++) { const px = -M + r() * (W + 2 * M), py = HORIZON + 120 + Math.pow(r(), 0.8) * 800; dab(mid.x, px, py, 40 + r() * 70, 8 + r() * 10, 0, jit('#6a4232', r, 8), 0.35); }
  const f = fg.x; for (let i = 0; i < 140; i++) { const px = -M + r() * (W + 2 * M), py = H + 40 + r() * 60, hh = 50 + r() * 110; stroke(f, px, py, px + (r() - .5) * 80, py - hh, 6 + r() * 9, jit('#1a120e', r, 6), 1, (r() - .5) * .5); }
  BG.kuru = { layers: [sky, far, mid, fg], sky, far, mid, fg };
}
// the low sun is on the right: every figure takes its rim light from that side
const K_SUN = { rim: '#ffd8a8', rimA: 0.9, dir: 1, tint: '#4a2a3a', tintA: 0.08 };
const dim = (ctx, a = 0.3, col = '#05061a') => { ctx.fillStyle = rgba(col, a); ctx.fillRect(0, 0, W, H); };
const cards = (c, sh, u, st, y0 = 250, gap = 120, size = 100) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const fig = (c, key, pose, x, y, s, face, light = K_SUN) => drawFigure(c, CH[key], P(Object.assign({ eye: 1 }, pose)), { x, y, s, face }, light);
const set = (ctx, bg, cam, t, mid) => { bg.layers.forEach(L => { if (L !== bg.fg) drawLayer(ctx, cam, L); }); if (mid) withCam(ctx, cam, 0.6, mid); drawLayer(ctx, cam, bg.fg); };
const krishna = (c, x, y, s, face, t, pose = {}) => { const f = fig(c, 'krishna', Object.assign({ smile: 0.3, eye: blink(t, 4) }, pose), x, y, s, face); peacockFeather(c, f.HC, s, t); return f; };
const arjuna = (c, x, y, s, face, t, pose = {}) => fig(c, 'arjuna', Object.assign({ eye: blink(t + 1.3, 3.6) }, pose), x, y, s, face);
// the Gandiva on its own (laid down, 1.47): the rig's bow at figure scale s
function freeBow(c, x, y, s, ang) { c.save(); c.translate(x, y); c.scale(s, s); drawBow(c, [0, 0], ang); c.restore(); }
// a banner on a pole
function banner(c, x, y, s, t, seed, col = '#b8261e') { stroke(c, x, y + s * 0.9, x, y - s * 0.9, s * 0.04, '#3a2a1a', 1); const w = Math.sin(t * 2 + seed) * s * 0.04; blob(c, [[x, y - s * 0.9], [x + s * 0.7, y - s * 0.82 + w], [x + s * 0.62, y - s * 0.56 + w], [x, y - s * 0.5]], col, 0.95, 0.2); }
// a rank of the Kaurava army across the field (y = their feet, s = soldier size: smaller = further), a banner every few soldiers
function ranks(c, y, n, s, t, seed, o = {}) {
  for (let i = 0; i < n; i++) { const x = -60 + (i + 0.5) * (W + 120) / n + (hash(seed + i) - 0.5) * 24, yy = y + (hash(seed + i * 3) - 0.5) * 12;
    soldier(c, x, yy, s, t, seed + i, { col: o.col || '#3a2430', shield: o.shield || '#9a6a3a', helm: '#8a7a6a' });
    if (i % (o.every || 6) === 3) banner(c, x + s * 0.3, yy - s * 1.9, s, t, seed + i, o.flag || (i % 2 ? '#b8261e' : '#d8782a')); }
}
const army = (c, t, k = 1) => { ranks(c, 990, 34, 46 * k, t, 3); ranks(c, 1040, 28, 60 * k, t, 9, { every: 4 }); };
// Arjuna's chariot facing right (as M05): Lord Krishna sits in front with the reins, Arjuna stands behind, Hanuman ji on the flag (Gita 1.20)
function arjunaChariot(c, x, y, s, t, o = {}) {
  chariot(c, x, y, s, 1, '#b08a3a', '#e6b450');
  const fx = x - s * 0.78, fy = y - s * 1.9;
  glow(c, fx, fy - s * 0.25, s * 0.55, '#ffd890', 0.3);
  fig(c, 'hanuman', { sit: 1, smile: 0.35, gaze: [0.4, 0.2], aN: [0.12, 0.12], aF: [0.12, 0.14], handN: 'namaste', handF: 'namaste', eye: blink(t + 3, 3) }, fx, fy + s * 0.05, s * 0.8, 1);
  krishna(c, x + s * 0.5, y - s * 0.52, s * 1.75, 1, t, Object.assign({ sit: 1, aN: [0.3, 0.05], aF: [0.3, 0.08], handN: 'hold', handF: 'hold', gaze: [0.6, 0] }, o.kpose || {}));
  return fig(c, 'arjuna', Object.assign({ bow: 'N', aN: [0.18, -0.02], aF: [0.2, -0.05], handF: 'fist', eye: blink(t, 5), brow: 0.2, gaze: [0.6, 0] }, o.apose || {}), x - s * 0.12, y - s * 0.5, s * 1.75, 1);
}


// Arjuna seated on the chariot floor (1.47), the Gandiva and the arrows laid down beside him
const seated = (c, x, y, s, t, pose = {}) => arjuna(c, x, y, s, 1, t, Object.assign({ sit: 1, head: 0.16, gaze: [0.4, 0.4], brow: 0.65, smile: -0.2, eye: 0.6, aN: [0.1, 0.3], aF: [0.08, 0.3], handN: 'relaxed', handF: 'relaxed' }, pose));
const laidBow = (c, x, y, s, glowA = 0) => { if (glowA > 0) { c.save(); c.globalCompositeOperation = 'lighter'; glow(c, x, y, s * 0.5, '#ffe0a0', 0.45 * glowA); c.restore(); }
  freeBow(c, x, y, s, Math.PI / 2 - 0.08); for (let i = 0; i < 3; i++) stroke(c, x - s * 0.32 + i * 10, y + s * 0.06 + i * 6, x + s * 0.26 + i * 10, y + s * 0.02 + i * 6, 5, '#7a5430', 1); };
const SHOTS = {
  // 1 — hook: Lord Krishna teaching, Arjuna seated below him with the bow laid down; card from frame 1 (also the loop target)
  1(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.03, 1.08, p), x: -20 * p, y: 40 - 30 * p }; post.ownCam = true;
    set(ctx, BG.kuru, cam, t, c => {
      army(c, t);
      laidBow(c, 330, 1700, 640);
      seated(c, 300, 1640, 900, t, { head: 0.02, gaze: [0.6, -0.25], brow: 0.45, eye: blink(t + 1, 4) * 0.9 });
      krishna(c, 770, 1800, 1060, -1, t, Object.assign({}, ACT.explain, { gaze: [-0.5, 0.2], brow: 0.2, smile: 0.35, eye: blink(t + 2, 4.5) })); });
    dim(ctx, 0.05);
    post.ui = c => cards(c, sh, u, TL.short ? [-1, -1] : [0.15, 0.45]);
  },
  // 2 — what everyone says: "do your work, don't wish for the fruit" (the first line only): Lord Krishna close, an open palm, the dawn behind
  2(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.02, 1.06, p), x: 10 * p, y: 30 }; post.ownCam = true;
    set(ctx, BG.kuru, cam, t, c => {
      army(c, t);
      c.save(); c.globalCompositeOperation = 'lighter'; glow(c, 560, 820, 520, '#ffd890', 0.2); c.restore();
      krishna(c, 560, 2050, 1400, -1, t, Object.assign({}, ACT.explain, { aN: [0.24, 0.0], gaze: [-0.1, 0.05], brow: 0.15, smile: 0.4, eye: blink(t + 2, 4.5) })); });
    dim(ctx, 0.04);
  },
  // 3 — the setting (1.47): the chariot between the armies; Arjuna has put his bow down and sat; Lord Krishna, seated in front, turns to him
  3(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.03, 1.09, p), x: -30 * p, y: 50 - 40 * p }; post.ownCam = true;
    set(ctx, BG.kuru, cam, t, c => {
      army(c, t); ranks(c, 1110, 18, 84, t, 21, { every: 5 });
      chariot(c, 560, 1740, 440, 1, '#b08a3a', '#e6b450');
      krishna(c, 770, 1500, 760, -1, t, { sit: 1, gaze: [-0.5, 0.25], brow: 0.3, smile: 0.1, aN: [0.1, 0.2], aF: [0.12, 0.22] });
      laidBow(c, 470, 1482, 560);
      seated(c, 330, 1520, 800, t, { tear: 0.4 }); });
    dim(ctx, 0.05);
  },
  // 4 — 2.47, line 1 (band): Lord Krishna, standing, speaks: your right is to the action, never the fruit; then a palm turned down: not your motive
  4(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), dn = ease(u, st[1] - 0.2, st[1] + 0.5);
    const cam = { z: lerp(1.04, 1.1, p), x: 40 * p, y: 50 - 50 * p }; post.ownCam = true;
    set(ctx, BG.kuru, cam, t, c => {
      army(c, t);
      laidBow(c, 320, 1660, 600);
      seated(c, 290, 1590, 930, t, { head: 0.05, gaze: [0.55, -0.2], brow: 0.5, eye: blink(t + 1, 4) * 0.85 });
      krishna(c, 760, 1770, 1020, -1, t, Object.assign({}, ACT.explain, { speak: u > 0.9 && u < sh.speech, aN: [lerp(0.24, 0.2, dn), lerp(0.02, 0.1, dn)], handN: 'palm', gaze: [-0.5, 0.2], brow: 0.3, smile: 0.25 })); });
    dim(ctx, 0.05);
  },
  // 5 — 2.47, line 2 (band): "and then the last part": he points at the Gandiva lying on the floor: no attachment to inaction (a soft light on it)
  5(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), pt = ease(u, st[1] - 0.4, st[1] + 0.3), lit = ease(u, st[1], st[1] + 0.8);
    const cam = { z: lerp(1.05, 1.11, p), x: 30 * p, y: 40 - 40 * p }; post.ownCam = true;
    set(ctx, BG.kuru, cam, t, c => {
      army(c, t);
      laidBow(c, 350, 1680, 640, lit);
      seated(c, 280, 1600, 920, t, { head: lerp(0.05, 0.18, pt), gaze: [lerp(0.55, 0.3, pt), lerp(-0.2, 0.55, pt)], brow: lerp(0.5, 0.7, pt), eye: blink(t + 1, 4) * 0.85 });
      krishna(c, 760, 1770, 1020, -1, t, Object.assign({}, ACT.explain, { speak: u > 0.1 && u < sh.speech, aN: [lerp(0.24, 0.22, pt), lerp(0.02, 0.3, pt)], handN: pt > 0.5 ? 'point' : 'palm', gaze: [-0.5, lerp(0.2, 0.45, pt)], brow: lerp(0.3, 0.5, pt), smile: lerp(0.25, 0.15, pt) })); });
    dim(ctx, 0.05);
  },
  // 6 — the meaning, then 2.48 (band): let go of the worry, not the work; win or lose, the same: Arjuna's face clears, Lord Krishna blesses
  6(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), cl = ease(u, st[1], st[1] + 2.5);
    const cam = { z: lerp(1.03, 1.08, p), x: -20 * p, y: 40 - 30 * p }; post.ownCam = true;
    set(ctx, BG.kuru, cam, t, c => {
      army(c, t);
      if (cl > 0) { c.save(); c.globalCompositeOperation = 'lighter'; glow(c, 700, 900, 560, '#ffe0a0', 0.22 * cl); c.restore(); }
      laidBow(c, 330, 1670, 620);
      seated(c, 290, 1600, 930, t, { head: lerp(0.08, -0.02, cl), gaze: [0.55, lerp(0.0, -0.25, cl)], brow: lerp(0.55, 0.1, cl), smile: lerp(-0.15, 0.2, cl), eye: blink(t + 1, 4) * lerp(0.75, 0.95, cl) });
      krishna(c, 760, 1770, 1020, -1, t, Object.assign({}, cl > 0 ? ACT.bless : ACT.explain, { bless: 0, speak: u > 0.1 && u < sh.speech, gaze: [-0.5, 0.15], brow: 0.15, smile: 0.35 + 0.15 * cl })); });
    dim(ctx, 0.04);
  },
  // 7 — the payoff: giving up and sitting down is not what the Gita teaches: the sun climbs behind them, Arjuna looks up (the loop goes back to shot 1)
  7(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.1, 1.04, p), x: -20 + 10 * p, y: 30 }; post.ownCam = true;
    set(ctx, BG.kuru, cam, t, c => {
      army(c, t);
      c.save(); c.globalCompositeOperation = 'lighter'; glow(c, 780, 980, 700, '#ffd890', 0.25 + 0.1 * p); c.restore();
      laidBow(c, 330, 1700, 640);
      seated(c, 300, 1640, 900, t, { head: -0.04, gaze: [0.6, -0.3], brow: 0.2, smile: 0.2, eye: blink(t + 1, 4) * 0.95 });
      krishna(c, 770, 1800, 1060, -1, t, Object.assign({}, ACT.explain, { aN: [0.22, -0.08], gaze: [-0.5, 0.2], brow: 0.1, smile: 0.5, eye: blink(t + 2, 4.5) })); });
    dim(ctx, 0.04);
  },
  8(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
