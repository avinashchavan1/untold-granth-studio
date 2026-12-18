// ===== Reel M20 — "The Gita's First Verse Is Not Lord Krishna's" — SHORT40, 8 shots =====
// Mahabharata CE Bhishma 6.2.9-10 (Vyasa gives Sanjaya divine sight), 6.14.1-3 (Sanjaya comes back from the battle to tell Dhritarashtra),
// Gita 1.1 = 6.23.1 (Dhritarashtra's question: his only verse), 1.25 = 6.23.25 (Lord Krishna's one line in chapter 1, quoted by Sanjaya),
// 6.23-6.40: 574 of 700 verses under 'Shri Bhagavan uvacha'. Research: research/M20_gita_speakers.md.
// Looks: Lord Krishna (krishna_a), Arjuna (arjuna_b) = owner's picks; Dhritarashtra = the blind king as M05/M17; Hanuman ji on the flag as M13.
// Minor, Claude's pick: Sanjaya (dark hair, teal dhoti, saffron sash, no crown).
Object.assign(CH, {
  sanjaya: { kind: 'man', plain: true, skin: '#c49270', skinSh: '#86604c', cloth: '#1f8a86', clothSh: '#125a58', sash: '#e8902a', hair: '#1c1612' },
});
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
  BG.court = buildCourt();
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
function banner(c, x, y, s, t, seed, col = '#b8261e') { stroke(c, x, y + s * 0.9, x, y - s * 0.9, s * 0.04, '#3a2a1a', 1); const w = Math.sin(t * 2 + seed) * s * 0.04; blob(c, [[x, y - s * 0.9], [x + s * 0.7, y - s * 0.82 + w], [x + s * 0.62, y - s * 0.56 + w], [x, y - s * 0.5]], col, 0.95, 0.2); }
// a rank of the Kaurava army across the field (y = their feet, s = soldier size: smaller = further), a banner every few soldiers
function ranks(c, y, n, s, t, seed, o = {}) {
  for (let i = 0; i < n; i++) { const x = -60 + (i + 0.5) * (W + 120) / n + (hash(seed + i) - 0.5) * 24, yy = y + (hash(seed + i * 3) - 0.5) * 12;
    soldier(c, x, yy, s, t, seed + i, { col: o.col || '#3a2430', shield: o.shield || '#9a6a3a', helm: '#8a7a6a' });
    if (i % (o.every || 6) === 3) banner(c, x + s * 0.3, yy - s * 1.9, s, t, seed + i, o.flag || (i % 2 ? '#b8261e' : '#d8782a')); }
}
const army = (c, t, k = 1) => { ranks(c, 990, 34, 46 * k, t, 3); ranks(c, 1040, 28, 60 * k, t, 9, { every: 4 }); };
const L_COURT = { rim: '#ffe6b0', rimA: 0.8, dir: 1, tint: '#3a2a14', tintA: 0.05 };
const fc = (c, key, pose, x, y, s, face) => fig(c, key, pose, x, y, s, face, L_COURT);
const kc = (c, x, y, s, face, t, pose = {}) => { const f = fc(c, 'krishna', Object.assign({ smile: 0.3, eye: blink(t, 4) }, pose), x, y, s, face); peacockFeather(c, f.HC, s, t); return f; };
const ac = (c, x, y, s, face, t, pose = {}) => fc(c, 'arjuna', Object.assign({ eye: blink(t + 1.3, 3.6) }, pose), x, y, s, face);
const XF = {};
function over(ctx, a, draw, key = 'a') {
  if (a <= 0) return; if (a >= 1) { draw(ctx); return; }
  const cv = ctx.canvas; let b = XF[key]; if (!b || b.width !== cv.width || b.height !== cv.height) b = XF[key] = mk(cv.width, cv.height);
  const o = b.getContext('2d'); o.setTransform(1, 0, 0, 1, 0, 0); o.globalAlpha = 1; o.globalCompositeOperation = 'source-over'; o.clearRect(0, 0, b.width, b.height); o.setTransform(ctx.getTransform()); draw(o);
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = a; ctx.drawImage(b, 0, 0); ctx.restore();
}

function throneSeat(c, x, y, s) {
  blob(c, [[x - s * 0.22, y], [x - s * 0.24, y - s * 0.9], [x, y - s * 1.08], [x + s * 0.24, y - s * 0.9], [x + s * 0.22, y]], '#8a5a1a', 1, 0.2);
  blob(c, [[x - s * 0.17, y - s * 0.3], [x - s * 0.18, y - s * 0.84], [x, y - s * 0.98], [x + s * 0.18, y - s * 0.84], [x + s * 0.17, y - s * 0.3]], '#b4201c', 1, 0.2);
  stroke(c, x - s * 0.22, y - s * 0.9, x + s * 0.22, y - s * 0.9, s * 0.02, GOLD); dab(c, x, y - s * 1.02, s * 0.05, s * 0.05, 0, GOLD);
  c.fillStyle = '#6a4416'; c.fillRect(x - s * 0.3, y - s * 0.32, s * 0.6, s * 0.08); stroke(c, x - s * 0.3, y - s * 0.32, x + s * 0.3, y - s * 0.32, s * 0.012, GOLD);
}
function arjunaChariot(c, x, y, s, t, o = {}) {
  chariot(c, x, y, s, 1, '#b08a3a', '#e6b450');
  const fx = x - s * 0.78, fy = y - s * 1.9;
  glow(c, fx, fy - s * 0.25, s * 0.55, '#ffd890', 0.3);
  fig(c, 'hanuman', { sit: 1, smile: 0.35, gaze: [0.4, 0.2], aN: [0.12, 0.12], aF: [0.12, 0.14], handN: 'namaste', handF: 'namaste', eye: blink(t + 3, 3) }, fx, fy + s * 0.05, s * 0.8, 1);
  krishna(c, x + s * 0.5, y - s * 0.52, s * 1.75, 1, t, Object.assign({ sit: 1, aN: [0.3, 0.05], aF: [0.3, 0.08], handN: 'hold', handF: 'hold', gaze: [0.6, 0] }, o.kpose || {}));
  return fig(c, 'arjuna', Object.assign({ bow: 'N', aN: [0.18, -0.02], aF: [0.2, -0.05], handF: 'fist', eye: blink(t, 5), brow: 0.2, gaze: [0.6, 0] }, o.apose || {}), x - s * 0.12, y - s * 0.5, s * 1.75, 1);
}
const lamp = (c, x, y, s, t) => { c.save(); c.globalCompositeOperation = 'lighter'; glow(c, x, y - s * 0.6, s * 3, '#ffc070', 0.22); c.restore(); dab(c, x, y, s * 0.5, s * 0.18, 0, '#c89a40'); dab(c, x, y - s * 0.45, s * 0.12, s * 0.3, 0, '#ffd070', 0.95); dab(c, x, y - s * 0.4, s * 0.06, s * 0.16, 0, '#fff6d0'); stroke(c, x, y, x, y + s * 4, s * 0.16, '#8a6020'); };
const hall = (ctx, cam, t, mid) => set(ctx, BG.court, cam, t, c => { lamp(c, 120, 1180, 46, t); lamp(c, 960, 1180, 46, t); mid(c); });
const dhr = (c, x, y, s, face, t, pose = {}) => { throneSeat(c, x, y, s); return fc(c, 'dhrita', Object.assign({ sit: 1, aN: [0.1, 0.16], aF: [0.1, 0.18], handN: 'relaxed', handF: 'relaxed', eye: 0.05, gaze: [0.3, 0], brow: 0.35, smile: 0 }, pose), x, y, s, face); };
const san = (c, x, y, s, face, t, pose = {}) => fc(c, 'sanjaya', Object.assign({ eye: blink(t + 0.7, 3.9), smile: 0.15 }, pose), x, y, s, face);
const sight = (c, f, s, k) => { if (k <= 0) return; c.save(); c.globalCompositeOperation = 'lighter'; glow(c, f.HC[0], f.HC[1] - s * 0.01, s * 0.22, '#ffe6a0', 0.35 * k); c.restore(); };

const SHOTS = {
  // 1 — hook (also the loop target): the blind king Dhritarashtra on his throne, speaking the first verse. Card from frame 1.
  1(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.03, 1.08, p), x: 0, y: 30 - 20 * p }; post.ownCam = true;
    hall(ctx, cam, t, c => { dhr(c, 540, 1640, 1150, 1, t, { speak: u > 0.1 && u < sh.speech, aN: [0.24, 0.02], handN: 'palm', gaze: [0.1, 0], brow: 0.45 }); });
    post.ui = c => cards(c, sh, u, TL.short ? [-1, -1] : [0.15, 0.45]);
  },
  // 2 — the belief: the Gita = Lord Krishna speaking to Arjuna at Kurukshetra (Arjuna with folded hands, a golden light)
  2(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.02, 1.07, p), x: 20 * p, y: 30 }; post.ownCam = true;
    set(ctx, BG.kuru, cam, t, c => {
      army(c, t);
      c.save(); c.globalCompositeOperation = 'lighter'; glow(c, 540, 860, 620, '#ffd890', 0.24); c.restore();
      arjuna(c, 300, 1830, 1040, 1, t, Object.assign({}, ACT.namaste, { gaze: [0.6, -0.15], brow: 0.1, smile: 0.45 }));
      krishna(c, 780, 1830, 1060, -1, t, Object.assign({}, ACT.explain, { speak: u > 0.1 && u < sh.speech, gaze: [-0.5, 0.15], brow: 0.1, smile: 0.45 })); });
    dim(ctx, 0.04);
  },
  // 3 — the palace: Dhritarashtra on the throne, Sanjaya standing before him with folded hands
  3(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.0, 1.06, p), x: -20 * p, y: 40 - 30 * p }; post.ownCam = true;
    hall(ctx, cam, t, c => {
      dhr(c, 330, 1500, 900, 1, t, {});
      san(c, 790, 1820, 1000, -1, t, Object.assign({}, ACT.namaste, { gaze: [-0.55, 0.05], brow: 0.2 })); });
  },
  // 4 — 1.1 (band): "what did my sons and the Pandavas do?": he asks, a palm out; then a soft gold light on him: his only verse
  4(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), gl = ease(u, st[1] - 0.2, st[1] + 0.8);
    const cam = { z: lerp(1.04, 1.1, p), x: -30 * p, y: 50 - 40 * p }; post.ownCam = true;
    hall(ctx, cam, t, c => {
      if (gl > 0) { c.save(); c.globalCompositeOperation = 'lighter'; glow(c, 330, 980, 420, '#ffe0a0', 0.3 * gl); c.restore(); }
      dhr(c, 330, 1500, 900, 1, t, { speak: u > 0.1 && u < st[1] - 0.3, aN: [0.24, 0.02], handN: 'palm', gaze: [0.3, 0], brow: 0.5 });
      san(c, 800, 1830, 1000, -1, t, { gaze: [-0.55, 0.05], brow: 0.35, aN: [0.1, 0.12], aF: [0.11, 0.12], handN: 'namaste', handF: 'namaste' }); });
  },
  // 5 — Sanjaya, close, the divine sight a still light at his eyes; then the scene opens onto Kurukshetra: the chariot
  5(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), b = ease(u, st[1] - 0.5, st[1] + 0.4);
    const cam = { z: lerp(1.03, 1.08, p), x: 10 * p, y: 30 }; post.ownCam = true;
    hall(ctx, cam, t, c => {
      const f = san(c, 560, 2040, 1380, -1, t, Object.assign({}, ACT.explain, { speak: u > 0.1 && u < st[1], gaze: [-0.3, -0.1], brow: 0.15, smile: 0.25 }));
      sight(c, f, 1380, ease(u, 0.6, 1.6)); });
    over(ctx, b, o => set(o, BG.kuru, cam, t, c => { army(c, t); arjunaChariot(c, 560, 1800, 520, t, { kpose: { gaze: [0.6, 0], smile: 0.3 } }); }));
  },
  // 6 — 1.25 (band), the reveal: Lord Krishna's one line in chapter 1: "Partha, see these Kurus": he points across at the army
  6(ctx, u, p, sh, t, post) {
    const pt = ease(u, 0.2, 0.8);
    const cam = { z: lerp(1.05, 1.11, p), x: 30 * p, y: 30 }; post.ownCam = true;
    set(ctx, BG.kuru, cam, t, c => { army(c, t); arjunaChariot(c, 560, 1800, 520, t, { kpose: { speak: u > 0.1 && u < sh.speech, aN: [lerp(0.3, 0.34, pt), lerp(0.05, -0.08, pt)], handN: pt > 0.5 ? 'point' : 'hold', gaze: [0.7, -0.05], smile: 0.2, brow: 0.3 },
      apose: { gaze: [0.7, 0], brow: 0.45 } }); });
    dim(ctx, 0.04);
  },
  // 7 — the payoff: 574 of 700 are Lord Krishna's (him in the centre, a still gold light); then the other 126: Arjuna, Dhritarashtra, Sanjaya at the sides
  7(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), o2 = ease(u, st[1] - 0.3, st[1] + 0.5);
    const cam = { z: lerp(1.06, 1.02, p), x: 0, y: 30 }; post.ownCam = true;
    hall(ctx, cam, t, c => {
      c.save(); c.globalCompositeOperation = 'lighter'; glow(c, 540, 900, 520, '#ffe0a0', 0.28); c.restore();
      if (o2 > 0) { c.save(); c.globalAlpha = o2;
        arjuna(c, 150, 1700, 640, 1, t, Object.assign({}, ACT.namaste, { gaze: [0.6, 0], smile: 0.3 }));
        fc(c, 'dhrita', { eye: 0.05, gaze: [0.4, 0], brow: 0.3, smile: 0.05 }, 280, 1720, 600, 1);
        san(c, 900, 1700, 640, -1, t, Object.assign({}, ACT.namaste, { gaze: [-0.6, 0] })); c.restore(); }
      krishna(c, 540, 1880, 940, 1, t, Object.assign({}, ACT.bless, { bless: 0, gaze: [0, 0.1], brow: 0.05, smile: 0.5 }));
      { const a = ease(u, 0.2, 0.7);
      if (a > 0) { textFit(c, '574', 540, 560, { size: 120, weight: 900, color: '#f6c244', alpha: a, stroke: 10, shadow: 30 }, 600); textFit(c, 'OF 700', 540, 640, { size: 46, weight: 800, color: C_IVORY, alpha: a, stroke: 6, shadow: 20, ls: 4 }, 600); }
      if (o2 > 0) { textFit(c, '+ 126', 270, 860, { size: 72, weight: 900, color: C_IVORY, alpha: o2, stroke: 8, shadow: 24 }, 360); } } });
  },
  8(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
