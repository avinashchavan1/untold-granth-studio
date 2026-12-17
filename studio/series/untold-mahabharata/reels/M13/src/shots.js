// ===== Reel M13 — "Arjuna Did Not Put Down His Bow Out of Fear" — SHORT40, 7 shots =====
// Bhagavad Gita = Mahabharata CE Bhishma 6.23-6.24: 1.25-26 (the chariot set before Bhishma and Drona; Arjuna sees fathers, grandfathers,
// teachers, brothers, sons), 1.28 (filled with deep compassion), 1.29-30 (his body trembles, the Gandiva slips), 1.46 (better they kill me
// unarmed), 1.47 (he sits down, casting aside bow and arrows, shaken by grief), 2.35 (Lord Krishna: the great warriors will think you withdrew
// out of fear). Looks: Lord Krishna (krishna_a), Arjuna (arjuna_b), Drona, Duryodhana = owner's picks; Hanuman ji on the flag = the Ramayana
// series' look (as M05). Bhishma is named, not drawn (major character, no approved look). Minor, Claude's picks: the soldiers of the ranks
// (small, dark, round shields) and their red and saffron banners. Shot 2 shows the POPULAR telling (Arjuna afraid): the narration says "कहते हैं".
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

const SHOTS = {
  // 1 — hook: Arjuna, bow lowered, eyes down in sorrow; Lord Krishna turned to him. Card from frame 1; one slow push toward Arjuna.
  1(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), q = ease(u, st[1] - 0.4, sh.dur);
    const cam = { z: lerp(1.04, 1.07, p) + 0.07 * q, x: -60 * q, y: 50 - 50 * q }; post.ownCam = true;
    set(ctx, BG.kuru, cam, t, c => {
      army(c, t);
      krishna(c, 800, 1770, 1000, -1, t, { gaze: [-0.55, 0], brow: 0.3, smile: 0.05, eye: blink(t + 2, 4.5), aN: [0.08, 0.2], aF: [0.1, 0.22] });
      arjuna(c, 310, 1790, 1040, 1, t, { bow: 'N', bowAng: 0.4, aN: [0.11, 0.27], aF: [0.07, 0.3], head: 0.14, gaze: [0.25, 0.6], brow: 0.8, smile: -0.35, eye: 0.5, tear: 0.6 }); });
    dim(ctx, 0.06);
    post.ui = c => cards(c, sh, u, TL.short ? [-1, -1] : [0.15, 0.45]);
  },
  // 2 — what people say: Arjuna, wide-eyed before the great army, trembles; "so he put down his bow" (the popular telling)
  2(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), dn = ease(u, st[1], st[1] + 1.2), shk = Math.sin(t * 38) * 3 * (1 - 0.6 * dn);
    const cam = { z: lerp(1.0, 1.05, p), x: 30 * p, y: 30 }; post.ownCam = true;
    set(ctx, BG.kuru, cam, t, c => {
      army(c, t); ranks(c, 1110, 18, 84, t, 21, { every: 5 });
      arjunaChariot(c, 540 + shk, 1640, 380, t, { kpose: { gaze: [0.4, -0.1] }, apose: { bowAng: lerp(0, 0.3, dn), aN: [lerp(0.18, 0.06, dn), lerp(-0.02, 0.34, dn)], aF: [0.05, 0.15], handF: 'palm', eye: 1.15, brow: 0.75, mouth: 0.3, smile: -0.3, lean: -0.06, gaze: [0.6, -0.05] } }); });
    dim(ctx, 0.06);
  },
  // 3 — the other side (1.25-26, band): his own people. Guru Drona and Duryodhana in front of the ranks; each glows softly as he is named
  3(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), gD = ease(u, st[1] + 0.9, st[1] + 1.4), gY = ease(u, st[1] + 2.0, st[1] + 2.5);
    const cam = { z: lerp(1.02, 1.1, p), x: -40 * p, y: 40 - 40 * p }; post.ownCam = true;
    set(ctx, BG.kuru, cam, t, c => {
      army(c, t); ranks(c, 1150, 14, 104, t, 27, { every: 4 });
      if (gD > 0) glow(c, 330, 980, 320, '#ffe0a0', 0.32 * gD);
      if (gY > 0) glow(c, 770, 980, 320, '#ffe0a0', 0.32 * gY);
      fig(c, 'drona', { bow: 'N', bowAng: 0, aN: [0.16, 0.04], aF: [0.08, 0.28], gaze: [0.5, 0], brow: 0.35, smile: -0.05, eye: blink(t + 1, 4.3) }, 330, 1720, 900, -1);
      fig(c, 'duryodhana', { gaze: [0.5, 0], brow: -0.25, smile: 0.15, eye: blink(t + 2.4, 3.8) }, 770, 1720, 920, -1); });
    dim(ctx, 0.06);
  },
  // 4 — not fear but deep compassion (1.28, band): a warm light at his heart, tears; then the trembling and the Gandiva slipping (1.29-30)
  4(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), hg = ease(u, 0.6, 2.4), sl = ease(u, st[1] + 0.8, sh.dur - 0.3), tr = u > st[1] ? Math.min(1, (u - st[1]) / 0.4) : 0;
    const cam = { z: lerp(1.06, 1.13, p), x: -40 * p, y: 40 - 60 * p }; post.ownCam = true;
    const dx = tr * Math.sin(t * 31) * 2.5;
    set(ctx, BG.kuru, cam, t, c => {
      army(c, t);
      const s = 1250, f = arjuna(c, 470 + dx, 1880, s, 1, t, { bow: 'N', bowAng: lerp(0.1, 1.05, sl), aN: [lerp(0.14, 0.09, sl), lerp(0.12, 0.33, sl)], aF: [0.05, 0.1], handF: 'palm', head: 0.08 + 0.06 * sl, gaze: [0.5, 0.1 + 0.3 * sl], brow: 0.8, smile: -0.3, eye: 0.7 - 0.15 * sl, tear: ease(u, 1.2, 3.0) });
      if (hg > 0) { c.save(); c.globalCompositeOperation = 'lighter'; glow(c, f.N[0] + s * 0.02, f.N[1] + s * 0.13, s * 0.2, '#ffd890', 0.32 * hg); c.restore(); } });
    dim(ctx, 0.05);
  },
  // 5 — "better they kill me unarmed" (1.46, band): he speaks to Lord Krishna, lays the Gandiva down and sits, shaken by grief (1.47)
  5(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 3), sp = ease(u, st[1] - 0.2, st[1] + 0.5), cast = ease(u, st[1] + 2.6, st[1] + 3.4), sit = ease(u, st[2] - 0.3, st[2] + 1.0);
    const cam = { z: lerp(1.04, 1.1, p), x: -30 * p, y: 60 - 40 * p }; post.ownCam = true;
    set(ctx, BG.kuru, cam, t, c => {
      army(c, t);
      chariot(c, 560, 1740, 440, 1, '#b08a3a', '#e6b450');
      krishna(c, 770, 1500, 760, -1, t, { sit: 1, gaze: [-0.5, 0.05 + 0.2 * sit], brow: 0.3, smile: 0.1, aN: [0.1, 0.2], aF: [0.12, 0.22] });
      const pose = Object.assign({ bow: cast > 0 ? 0 : 'N', bowAng: 0.6, speak: u > st[1] && u < st[2], gaze: [0.5, 0.05], brow: 0.7, smile: -0.25, eye: 0.75, tear: 0.5 },
        sit > 0 ? { sit, head: 0.2 * sit, gaze: [0.4, 0.5 * sit], aN: [0.1, lerp(0.2, 0.3, sit)], aF: [0.08, 0.3], handN: 'relaxed', handF: 'relaxed', eye: lerp(0.75, 0.45, sit) }
          : sp > 0 ? { aN: [0.22, 0.04], aF: [0.18, 0.1], handN: cast > 0 ? 'palm' : 'hold', handF: 'palm' } : ACT.heart);
      const f = arjuna(c, 330, 1520, 800, 1, t, pose);
      if (cast > 0) freeBow(c, lerp(f.handN[0], 470, cast), lerp(f.handN[1], 1482, cast), 700, lerp(0.6, Math.PI / 2, cast)); });
    dim(ctx, 0.05);
  },
  // 6 — Lord Krishna (2.35, band): "the great warriors will think you withdrew out of fear"; then he turns to us: "and today we all believe it"
  6(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), l2 = ease(u, st[1] - 0.1, st[1] + 0.8);
    const cam = { z: lerp(1.05, 1.12, p), x: 50 * p, y: 50 - 60 * p }; post.ownCam = true;
    set(ctx, BG.kuru, cam, t, c => {
      army(c, t);
      arjuna(c, 280, 1720, 1000, 1, t, { sit: 1, head: 0.2, gaze: [0.4, 0.5 - 0.3 * l2], brow: 0.7, smile: -0.2, eye: 0.5 + 0.2 * l2, aN: [0.1, 0.3], aF: [0.08, 0.3] });
      krishna(c, 760, 1770, 1020, -1, t, Object.assign({}, ACT.explain, { speak: u < st[1], aN: [lerp(0.24, 0.1, l2), lerp(0.02, 0.2, l2)], gaze: [lerp(-0.5, 0.1, l2), lerp(0.2, 0, l2)], brow: lerp(0.45, 0.1, l2), smile: lerp(0.05, 0.4, l2) })); });
    dim(ctx, 0.05);
  },
  7(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
