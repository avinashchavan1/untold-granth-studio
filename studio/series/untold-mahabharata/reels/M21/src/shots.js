// ===== Reel M21 — "Karna Was Not Born From Kunti's Ear" — SHORT40, 8 shots =====
// Mahabharata CE Adi 1.104.4-21 and Vana 3.290-3.294: Kunti calls the Sun god with Durvasa's mantra, conceives, hides it, gives birth in time
// (3.292.4) to a son born with armour and earrings; the Sun god gives her back her maidenhood (1.104.12); his first name Vasushena; by cutting
// off and giving his armour and earrings he became Vaikartana, Karna (1.104.21). Research: research/M21_karna_birth.md.
// Looks: Kunti (kunti_a), Surya (surya_a), Karna (karna_a) = locked. Minor, Claude's picks: the newborn (swaddled, gold breastplate + earrings),
// the brahmana (Indra in disguise: elderly, saffron robe, white beard).
Object.assign(CH, {
  brahmana: { kind: 'monk', sage: true, elder: true, plain: true, skin: '#b07a54', skinSh: '#74503e', cloth: '#e8862a', clothSh: '#a85a18', hair: '#ece6dc' },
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

const lamp = (c, x, y, s, t) => { c.save(); c.globalCompositeOperation = 'lighter'; glow(c, x, y - s * 0.6, s * 3, '#ffc070', 0.22); c.restore(); dab(c, x, y, s * 0.5, s * 0.18, 0, '#c89a40'); dab(c, x, y - s * 0.45, s * 0.12, s * 0.3, 0, '#ffd070', 0.95); dab(c, x, y - s * 0.4, s * 0.06, s * 0.16, 0, '#fff6d0'); stroke(c, x, y, x, y + s * 4, s * 0.16, '#8a6020'); };
const hall = (ctx, cam, t, mid) => set(ctx, BG.court, cam, t, c => { lamp(c, 120, 1180, 46, t); lamp(c, 960, 1180, 46, t); mid(c); });
const ku = (c, x, y, s, face, t, pose = {}) => fc(c, 'kunti', Object.assign({ eye: blink(t + 0.5, 4.2), smile: 0.1 }, pose), x, y, s, face);
const su = (c, x, y, s, face, t, pose = {}) => { c.save(); c.globalCompositeOperation = 'lighter'; glow(c, x, y - s * 0.8, s * 0.6, '#ffd070', 0.45); c.restore(); return fc(c, 'surya', Object.assign({ eye: blink(t + 2, 4.5), smile: 0.35 }, pose), x, y, s, face); };
const ka = (c, x, y, s, face, t, pose = {}) => fc(c, 'karna', Object.assign({ eye: blink(t + 1.1, 3.8), smile: 0.3 }, pose), x, y, s, face);
// the newborn: swaddled, a gold breastplate and two gold earrings, a soft gold light (born with armour and earrings, 1.104.10-11)
function baby(c, x, y, s, k = 1) {
  c.save(); c.globalCompositeOperation = 'lighter'; glow(c, x, y, s * 0.12, '#ffe08a', 0.35 * k); c.restore();
  dab(c, x - s * 0.022, y + s * 0.018, s * 0.062, s * 0.03, -0.1, '#6a401c', 1); dab(c, x - s * 0.022, y + s * 0.016, s * 0.058, s * 0.026, -0.1, '#9a6430', 1); for (let i = -3; i <= 3; i++) stroke(c, x + s * (-0.022 + i * 0.016), y + s * 0.0, x + s * (-0.022 + i * 0.016), y + s * 0.04, s * 0.002, '#6a401c', 0.7); dab(c, x - s * 0.02, y + s * 0.004, s * 0.048, s * 0.016, -0.1, '#f2e2c0', 1); stroke(c, x - s * 0.02, y + s * 0.03, x + s * 0.04, y + s * 0.008, s * 0.003, '#c8a878', 0.9); stroke(c, x + s * 0.0, y + s * 0.036, x + s * 0.046, y + s * 0.02, s * 0.003, '#c8a878', 0.9);
  dab(c, x - s * 0.016, y + s * 0.008, s * 0.018, s * 0.014, -0.2, '#e6b450'); stroke(c, x - s * 0.03, y + s * 0.004, x - s * 0.004, y - s * 0.004, s * 0.003, '#fff0b0', 0.8);
  dab(c, x - s * 0.045, y - s * 0.012, s * 0.03, s * 0.029, 0, '#d9a47c'); dab(c, x - s * 0.05, y - s * 0.03, s * 0.026, s * 0.012, 0, '#2a1a14');
  dab(c, x - s * 0.054, y - s * 0.01, s * 0.004, s * 0.002, 0, '#3a2018'); dab(c, x - s * 0.038, y - s * 0.01, s * 0.004, s * 0.002, 0, '#3a2018');
  stroke(c, x - s * 0.05, y + s * 0.002, x - s * 0.042, y + s * 0.002, s * 0.002, '#a0505a', 0.8);
  dab(c, x - s * 0.072, y - s * 0.004, s * 0.006, s * 0.007, 0, '#f6c244'); dab(c, x - s * 0.018, y - s * 0.004, s * 0.006, s * 0.007, 0, '#f6c244');
}
// gold earrings + a small gold breastplate held out in the hand (the gift)
function gift(c, x, y, s) { c.save(); c.globalCompositeOperation = 'lighter'; glow(c, x, y, s * 0.08, '#ffe08a', 0.5); c.restore();
  dab(c, x, y, s * 0.04, s * 0.03, 0, '#e6b450'); dab(c, x - s * 0.03, y - s * 0.03, s * 0.011, s * 0.013, 0, '#f6c244'); dab(c, x + s * 0.03, y - s * 0.03, s * 0.011, s * 0.013, 0, '#f6c244'); }
const held = f => [(f.handN[0] + f.handF[0]) / 2, (f.handN[1] + f.handF[1]) / 2];
const CRADLE = { aN: [0.15, 0.13], aF: [0.17, 0.11], handN: 'relaxed', handF: 'relaxed' };

const SHOTS = {
  // 1 — hook (also the loop target): Kunti, close, holding the newborn with his gold earrings. Card from frame 1.
  1(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.03, 1.08, p), x: 0, y: 30 - 20 * p }; post.ownCam = true;
    hall(ctx, cam, t, c => { const f = ku(c, 520, 2000, 1320, 1, t, Object.assign({}, CRADLE, { gaze: [0.4, 0.5], brow: 0.45, smile: 0.2, head: 0.08 })); const h = held(f); baby(c, h[0] - 10, h[1] - 40, 2000); });
    post.ui = c => cards(c, sh, u, TL.short ? [-1, -1] : [0.15, 0.45]);
  },
  // 2 — the popular story: Kunti puzzled, a hand raised near her ear
  2(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.02, 1.07, p), x: 10 * p, y: 30 }; post.ownCam = true;
    hall(ctx, cam, t, c => { ku(c, 560, 2040, 1380, -1, t, { aN: [0.26, 0.05], handN: 'palm', gaze: [-0.3, -0.3], brow: 0.6, smile: 0, head: 0.04 }); });
  },
  // 3 — the maiden Kunti, hands joined, says the mantra; the Sun god appears in a gold light
  3(ctx, u, p, sh, t, post) {
    const a = ease(u, 1.5, 3.0);
    const cam = { z: lerp(1.0, 1.06, p), x: 20 * p, y: 40 - 30 * p }; post.ownCam = true;
    hall(ctx, cam, t, c => {
      ku(c, 300, 1830, 1000, 1, t, Object.assign({}, ACT.namaste, { gaze: [0.6, -0.2], brow: lerp(0.3, 0.6, a), eye: blink(t + 0.5, 4.2) * lerp(0.6, 1.05, a) }));
      if (a > 0) { c.save(); c.globalAlpha = a; su(c, 790, 1810, 1000, -1, t, Object.assign({}, ACT.bless, { bless: 0, gaze: [-0.5, 0.1] })); c.restore(); } });
  },
  // 4 — 3.292.4 (band): she hid it, a hand on her heart; then in time she gave birth: the newborn in her arms
  4(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), b = ease(u, st[1] - 0.4, st[1] + 0.4);
    const cam = { z: lerp(1.04, 1.1, p), x: -20 * p, y: 40 - 30 * p }; post.ownCam = true;
    hall(ctx, cam, t, c => { ku(c, 540, 1900, 1150, 1, t, Object.assign({}, ACT.heart, { gaze: [0.4, 0.1], brow: 0.7, smile: -0.2, eye: blink(t + 0.5, 4.2) * 0.9 })); });
    over(ctx, b, o => hall(o, cam, t, c => { const f = ku(c, 540, 1900, 1150, 1, t, Object.assign({}, CRADLE, { gaze: [0.4, 0.5], brow: 0.3, smile: 0.35, head: 0.08 })); const h = held(f); baby(c, h[0] - 8, h[1] - 34, 1750); }));
  },
  // 5 — 1.104.12 (band), the reveal: the Sun god blesses her: a maiden again; light falls on Kunti
  5(ctx, u, p, sh, t, post) {
    const lit = ease(u, 0.8, 2.2);
    const cam = { z: lerp(1.03, 1.09, p), x: 20 * p, y: 30 }; post.ownCam = true;
    hall(ctx, cam, t, c => {
      su(c, 780, 1830, 1040, -1, t, Object.assign({}, ACT.bless, { gaze: [-0.5, 0.15], smile: 0.4 }));
      if (lit > 0) { c.save(); c.globalCompositeOperation = 'lighter'; glow(c, 300, 1000, 380, '#ffe6a0', 0.3 * lit); c.restore(); }
      ku(c, 290, 1840, 1000, 1, t, Object.assign({}, ACT.namaste, { gaze: [0.6, -0.15], brow: lerp(0.5, 0.15, lit), smile: lerp(0, 0.35, lit) })); });
  },
  // 6 — 1.104.15-21 (band): his name was Vasushena; he cut off his armour and earrings and gave them to the brahmana (Indra in disguise)
  6(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), g = ease(u, st[1] - 0.2, st[1] + 0.8);
    const cam = { z: lerp(1.03, 1.08, p), x: -20 * p, y: 30 }; post.ownCam = true;
    hall(ctx, cam, t, c => {
      fc(c, 'brahmana', { gaze: [-0.55, 0.1], brow: 0.3, smile: 0.2, aN: [0.2, 0.02], handN: 'palm', eye: blink(t + 2.2, 4) }, 800, 1850, 960, -1);
      const f = ka(c, 320, 1840, 1040, 1, t, { aN: [lerp(0.12, 0.3, g), lerp(0.12, 0.04, g)], handN: 'palm', gaze: [0.6, 0.05], brow: 0.2, smile: 0.35 });
      gift(c, f.handN[0], f.handN[1] - 24, 1040); });
  },
  // 7 — the payoff: Karna, close, the giver: his name comes from his giving (loops back to the hook)
  7(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.08, 1.03, p), x: 0, y: 30 }; post.ownCam = true;
    hall(ctx, cam, t, c => {
      c.save(); c.globalCompositeOperation = 'lighter'; glow(c, 560, 900, 520, '#ffe0a0', 0.25); c.restore();
      const f = ka(c, 560, 2040, 1380, -1, t, { aN: [0.26, 0.0], handN: 'palm', gaze: [-0.2, 0.05], brow: 0.1, smile: 0.5 });
      gift(c, f.handN[0], f.handN[1] - 30, 1380); });
  },
  8(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
