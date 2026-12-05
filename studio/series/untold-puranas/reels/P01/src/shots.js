// ===== Reel P01 — "Ketaki: Not Just a Curse" — SHORT40, 9 shots (Shiva Purana, Vidyeshvara Samhita 6–8) =====
// The quarrel (6.9); the pillar of fire (7.11); boar down, swan up (7.16-18); the falling Ketaki's false "yes" (7.19-27);
// Lord Shiva sends it from his worship (8.15); it begs, and he makes it a canopy above him, worn by his devotees (8.17-20).
// Looks: Shiva A, Vishnu A, Brahma A = owner's picks (Dec 5 2026). The Ketaki is shown as the flower itself (Claude's choice: no personified figure).
function buildScenes() {
  const r = rng(907), sky = newLayer(0.05), mid = newLayer(0.4), fg = newLayer(1.0);
  wash(sky.x, r, -M, -M, W + 2 * M, H + 2 * M, [[0, '#06061a'], [.4, '#1a1440'], [.7, '#3a1e4a'], [1, '#120a1a']], { n: 600, alpha: 0.45, th: [30, 90], len: [240, 700] });
  for (let i = 0; i < 160; i++) dab(sky.x, -M + r() * (W + 2 * M), -M + r() * (H + 2 * M), 1 + r() * 2.4, 1 + r() * 2.4, 0, '#e6e0ff', 0.15 + r() * 0.5);
  for (let i = 0; i < 60; i++) dab(mid.x, -M + r() * (W + 2 * M), 1500 + r() * 600, 140 + r() * 160, 40 + r() * 40, 0, jit(r() < .5 ? '#3a2a5a' : '#2a1e44', r, 8), 0.5);
  for (let i = 0; i < 18; i++) dab(fg.x, -M + r() * (W + 2 * M), 1820 + r() * 260, 200 + r() * 140, 60 + r() * 30, 0, '#1a1230', 0.7);
  BG.cos = { layers: [sky, mid, fg], sky, mid, fg };
  BG.high = buildSkyHigh();
}
const L_FIRE = { rim: '#ffb060', rimA: 0.9, dir: 1, tint: '#3a1020', tintA: 0.12 };
const L_FIRE_L = { rim: '#ffb060', rimA: 0.9, dir: -1, tint: '#3a1020', tintA: 0.12 };
const L_HIGH = { rim: '#ffe0c0', rimA: 0.7, dir: -1, tint: '#2a2a5a', tintA: 0.12 };
const dim = (ctx, a = 0.3, col = '#05061a') => { ctx.fillStyle = rgba(col, a); ctx.fillRect(0, 0, W, H); };
const cards = (c, sh, u, st, y0 = 250, gap = 120, size = 100) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const label = (c, s, y, q, col = C_GOLD, size = 64) => { if (q > 0) textFit(c, s, 540, y + (1 - q) * 14, { size, weight: 900, color: col, ls: 5, alpha: q, stroke: 8, shadow: 24 }, 900); };
const set = (ctx, bg, cam, t, mid) => { bg.layers.forEach(L => { if (L !== bg.fg) drawLayer(ctx, cam, L); }); if (mid) withCam(ctx, cam, 0.6, mid); drawLayer(ctx, cam, bg.fg); };

// ---- the gods (owner's locked looks, drawn as in the audition) ----
const shiva = (c, x, y, s, face, t, pose = {}, light = L_FIRE) => { const f = drawFourArmed(c, 'shiva', x, y, s, face, light, { t, items: ['trishula', 'rosary'], haloCol: '#cfe6ff', pose: Object.assign({ smile: 0.25, eye: 0.75 }, pose) }); shivaMarks(c, f, s, face, t); return f; };
const vishnu = (c, x, y, s, face, t, pose = {}, light = L_FIRE) => { const f = drawFourArmed(c, 'vishnu', x, y, s, face, light, { t, items: ['chakra', 'conch'], front: 'lotus', pose: Object.assign({ smile: 0.4 }, pose) }); vishnuMarks(c, f, s, face); return f; };
const brahma = (c, x, y, s, face, t, pose = {}, light = L_FIRE) => {
  divineHalo(c, [x + face * s * 0.01, y - 0.9 * s], s * 1.25, '#ffd890', t);
  const f = drawFourArmed(c, 'brahma', x, y, s, face, light, { t, halo: false, items: ['book', 'vessel'], pose: Object.assign({ smile: 0.3 }, pose) });
  brahmaHeads(c, f, CH.brahma, s, face);
  const g = drawFigure(c, CH.brahma, P(Object.assign({ eye: 1, smile: 0.3, gaze: [0.15, 0], handN: 'palm', aN: [0.13, 0.07] }, pose)), { x, y, s, face }, light);
  godItem(c, 'rosary', g.handF[0], g.handF[1], s * 0.8, t); return g;
};

// ---- the pillar of fire (7.11): no top, no bottom ----
function firePillar(c, x, t, a = 1, w = 200, y0 = -M, y1 = H + M) {
  if (a <= 0) return; c.save(); c.globalAlpha = a; c.globalCompositeOperation = 'lighter';
  glow(c, x, (y0 + y1) / 2, w * 3.2, '#ff8a30', 0.35);
  const g = c.createLinearGradient(x - w / 2, 0, x + w / 2, 0); g.addColorStop(0, 'rgba(255,90,20,0)'); g.addColorStop(0.25, 'rgba(255,140,40,0.75)'); g.addColorStop(0.5, 'rgba(255,240,190,0.95)'); g.addColorStop(0.75, 'rgba(255,140,40,0.75)'); g.addColorStop(1, 'rgba(255,90,20,0)');
  c.fillStyle = g; c.fillRect(x - w / 2, y0, w, y1 - y0);
  for (let i = 0; i < 26; i++) { const k = ((i / 26) + t * 0.35) % 1, yy = lerp(y1, y0, k), side = i % 2 ? 1 : -1, fl = Math.sin(t * 7 + i * 1.7);
    stroke(c, x + side * w * 0.42, yy, x + side * (w * 0.62 + fl * 14), yy - 70, 10 + 6 * Math.abs(fl), '#ffb050', 0.55); }
  for (let i = 0; i < 14; i++) { const k = ((i * 0.137) + t * 0.5) % 1; dab(c, x + Math.sin(i * 3.1 + t * 2) * w * 0.3, lerp(y1, y0, k), 6, 6, 0, '#fff4c0', 0.8); }
  c.restore();
}
// ---- the Ketaki flower: long cream-gold spathes around a golden spike (Claude's drawing) ----
function ketaki(c, x, y, s, rot, t, a = 1, tint = 0) {
  if (a <= 0) return; c.save(); c.globalAlpha = a; c.translate(x, y); c.rotate(rot);
  glow(c, 0, -s * 0.3, s * 1.1, tint > 0 ? '#ff9a7a' : '#fff0b0', 0.35 + 0.1 * Math.sin(t * 3));
  const sp = [[-0.55, 0.9], [-0.3, 1.0], [-0.08, 1.08], [0.14, 1.0], [0.4, 0.92], [0.62, 0.8]];
  sp.forEach(([ang, L], i) => { c.save(); c.rotate(ang * 0.7 + Math.sin(t * 1.5 + i) * 0.03);
    const col = i % 2 ? '#f4ead0' : '#e8d8a8';
    blob(c, [[-s * 0.07, 0], [-s * 0.1, -s * L * 0.5], [0, -s * L], [s * 0.1, -s * L * 0.5], [s * 0.07, 0]], col, 1, 0.4);
    stroke(c, 0, -s * 0.05, 0, -s * L * 0.92, s * 0.008, '#b8a070', 0.6); c.restore(); });
  dab(c, 0, -s * 0.35, s * 0.07, s * 0.32, 0, '#e6b030'); dab(c, -s * 0.02, -s * 0.4, s * 0.03, s * 0.22, 0, '#fff0a0', 0.7);
  for (let i = 0; i < 10; i++) dab(c, (Math.sin(i * 2.3) * 0.05) * s, -s * (0.1 + i * 0.05), s * 0.012, s * 0.012, 0, '#8a5a10', 0.5);
  stroke(c, 0, 0, 0, s * 0.3, s * 0.03, '#6a8a3a');
  if (tint > 0) { c.globalCompositeOperation = 'source-atop'; c.fillStyle = rgba('#ff5a4a', 0.35 * tint); c.fillRect(-s, -s * 1.3, s * 2, s * 1.8); }
  c.restore();
}
// the hamsa (Brahma ji's swan form) and the boar (Lord Vishnu's form), simple silhouettes in light
function hamsa(c, x, y, s, t, a = 1) {
  if (a <= 0) return; c.save(); c.globalAlpha = a; c.translate(x, y); glow(c, 0, 0, s * 1.4, '#ffe8c0', 0.4);
  const fl = Math.sin(t * 6) * 0.5;
  blob(c, [[-s * 0.5, 0], [-s * 0.1, -s * 0.18], [s * 0.4, -s * 0.1], [s * 0.5, s * 0.05], [0, s * 0.18]], '#f4f0ea', 1, 0.4);
  blob(c, [[-s * 0.2, -s * 0.05], [-s * 0.6, -s * (0.6 + fl * 0.4)], [-s * 0.05, -s * 0.15]], '#e8e4f0', 1, 0.4);
  blob(c, [[s * 0.05, -s * 0.08], [s * 0.3, -s * (0.65 + fl * 0.4)], [s * 0.25, -s * 0.05]], '#dcd8e8', 1, 0.4);
  stroke(c, s * 0.4, -s * 0.05, s * 0.55, -s * 0.45, s * 0.07, '#f4f0ea', 1, -0.3); dab(c, s * 0.58, -s * 0.48, s * 0.07, s * 0.06, 0, '#f4f0ea');
  dab(c, s * 0.68, -s * 0.47, s * 0.05, s * 0.022, 0, '#f0a030'); dab(c, s * 0.6, -s * 0.5, s * 0.012, s * 0.012, 0, '#1a1a2a');
  c.restore();
}
function boar(c, x, y, s, t, a = 1) {
  if (a <= 0) return; c.save(); c.globalAlpha = a; c.translate(x, y); glow(c, 0, 0, s * 1.3, '#a0c0ff', 0.35);
  blob(c, [[-s * 0.6, -s * 0.1], [-s * 0.2, -s * 0.35], [s * 0.35, -s * 0.3], [s * 0.62, -s * 0.05], [s * 0.55, s * 0.12], [-s * 0.5, s * 0.15]], '#3a4a7a', 1, 0.4);
  stroke(c, s * 0.58, s * 0.0, s * 0.7, -s * 0.14, s * 0.03, '#f4f0ea', 1, 0.2);
  [-0.4, -0.15, 0.2, 0.42].forEach((k, i) => stroke(c, s * k, s * 0.1, s * k + Math.sin(t * 8 + i) * s * 0.03, s * 0.38, s * 0.06, '#2a3660'));
  dab(c, s * 0.42, -s * 0.12, s * 0.025, s * 0.02, 0, '#c8e0ff');
  c.restore();
}
// the canopy (vitana) of Ketaki flowers above Lord Shiva (8.20)
function canopy(c, cx, y, w, t, a = 1) {
  if (a <= 0) return; c.save(); c.globalAlpha = a;
  stroke(c, cx - w / 2, y + 520, cx - w / 2, y - 10, 12, '#c89030'); stroke(c, cx + w / 2, y + 520, cx + w / 2, y - 10, 12, '#c89030');
  blob(c, [[cx - w / 2 - 30, y], [cx, y - 90], [cx + w / 2 + 30, y], [cx + w / 2, y + 40], [cx - w / 2, y + 40]], '#6a1a2a', 0.9, 0.3);
  stroke(c, cx - w / 2 - 30, y, cx + w / 2 + 30, y, 10, GOLD, 1);
  for (let i = 0; i < 9; i++) { const k = i / 8, fx = lerp(cx - w / 2, cx + w / 2, k); ketaki(c, fx, y + 70 + Math.sin(i * 1.3) * 8, 70, Math.PI + Math.sin(t * 1.2 + i) * 0.08, t, 1); }
  for (let i = 0; i < 5; i++) ketaki(c, lerp(cx - w * 0.35, cx + w * 0.35, i / 4), y - 20 - Math.abs(i - 2) * -16, 80, Math.sin(i) * 0.2, t, 1);
  c.restore();
}

const SHOTS = {
  // 1 — hook: Lord Shiva in the fire; the Ketaki drifts away from him. Card from frame 1.
  1(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.04, 1.1, p), y: 60 }, d = ease(u, 0.3, 3.0);
    set(ctx, BG.cos, cam, t, c => { firePillar(c, 540, t, 0.55, 360);
      shiva(c, 540, 1640, 900, 1, t, { brow: 0.25, smile: 0.05, gaze: [-0.3, 0.1] });
      ketaki(c, lerp(380, 120, d), lerp(1180, 1320, d), 120, -0.5 - 0.6 * d, t, 1 - 0.5 * d); });
    dim(ctx, 0.1);
    post.ui = c => cards(c, sh, u, TL.short ? [-1, -1] : [0.15, 0.45]);
  },
  // 2 — what everyone knows: the Ketaki lied, so it was cursed (the flower close, a question)
  2(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.0, 1.06, p), y: 30 }, st = sentenceStarts(sh, 2);
    set(ctx, BG.cos, cam, t, c => { ketaki(c, 540, 1350, 520, Math.sin(t * 0.8) * 0.05, t, 1, ease(u, 0.3, 1.5)); });
    dim(ctx, 0.12);
    post.ui = c => { label(c, 'A LIE?', 420, ease(u, 0.4, 0.9)); label(c, 'AND THEN WHAT?', 520, ease(u, st[1], st[1] + 0.4), C_IVORY, 56); };
  },
  // 3 — Brahma ji and Lord Vishnu argue "who is greater?" (6.9); the pillar of fire rises between them (7.11)
  3(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.02, 1.08, p), y: 80 }, st = sentenceStarts(sh, 2), f = ease(u, st[1] - 0.1, st[1] + 1.2);
    set(ctx, BG.cos, cam, t, c => {
      if (f > 0) firePillar(c, 540, t, f, 220, lerp(1700, -M, f), 1800);
      brahma(c, 250, 1640, 760, 1, t, { brow: 0.35 * (1 - f), mouth: 0.25 * (1 - f), gaze: [0.4, f * -0.4] });
      vishnu(c, 830, 1640, 760, -1, t, { brow: 0.35 * (1 - f), mouth: 0.25 * (1 - f), gaze: [0.4, f * -0.4] }, L_FIRE_L); });
    dim(ctx, 0.06);
    post.ui = c => label(c, 'WHO IS GREATER?', 420, ease(u, 0.5, 1.0) * (1 - f));
  },
  // 4 — boar down, swan up (7.16-17); Lord Vishnu returns and tells the truth: no end (7.18; 7.31)
  4(ctx, u, p, sh, t, post) {
    const cam = { z: 1.0, y: 0 }, st = sentenceStarts(sh, 2), m = ease(u, 0.2, st[1] - 0.2), back = ease(u, st[1] - 0.1, st[1] + 0.8);
    set(ctx, BG.cos, cam, t, c => { firePillar(c, 540, t, 1, 220);
      hamsa(c, 760, lerp(900, 150, m), 150, t, 1 - back * 0.7);
      boar(c, 320, lerp(1300, 2050, m), 150, t, 1 - back);
      if (back > 0) { c.save(); c.globalAlpha = back; vishnu(c, 300, 1660, 800, 1, t, { smile: 0.3, gaze: [0.3, -0.2], aN: [0.12, 0.12], aF: [0.12, 0.14], handN: 'namaste', handF: 'namaste' }); c.restore(); } });
    dim(ctx, 0.05);
    post.ui = c => { label(c, 'UP AS A SWAN', 300, ease(u, 0.4, 0.8) * (1 - back), C_IVORY, 52); label(c, 'DOWN AS A BOAR', 1440, ease(u, 0.8, 1.2) * (1 - back), C_IVORY, 52); label(c, 'NO END', 420, back); };
  },
  // 5 — high in the sky, Brahma ji meets the falling Ketaki; asks it to witness; it says "yes" (7.19-27, band 7.27)
  5(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.04, 1.1, p), y: 60 }, st = sentenceStarts(sh, 3), fall = ease(u, 0, st[1]), yes = ease(u, st[2] + 0.6, st[2] + 1.4);
    set(ctx, BG.high, cam, t, c => {
      brahma(c, 740, 1660, 820, -1, t, { gaze: [0.4, 0.1], smile: 0.2 + 0.2 * ease(u, st[1], st[2]), aN: [0.3, -0.05], handN: 'point' }, L_HIGH);
      ketaki(c, 300, lerp(500, 1000, fall) + Math.sin(t * 2) * 10, 220, 0.3 + Math.sin(t) * 0.1, t, 1, yes);
      if (yes > 0) glow(c, 300, 900, 240 + 40 * Math.sin(t * 6), '#ff7a5a', 0.4 * yes); });
    dim(ctx, 0.05);
    post.ui = c => label(c, 'FALSE WITNESS', 420, ease(u, st[1], st[1] + 0.4), '#ff9a8a', 64);
  },
  // 6 — Lord Shiva: "you lied; go far away; though I love your flower, it will not be in my worship" (8.15)
  6(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.06, 1.12, p), y: 90 }, st = sentenceStarts(sh, 2), go = ease(u, st[1] - 0.3, st[1] + 2.4);
    set(ctx, BG.cos, cam, t, c => { firePillar(c, 540, t, 0.45, 340);
      shiva(c, 620, 1660, 900, -1, t, { brow: 0.45, smile: 0, gaze: [0.4, 0.15], aN: [0.42, -0.05], handN: 'point' });
      ketaki(c, lerp(260, 60, go), lerp(1100, 1250, go), 170, -0.4 - go, t, 1 - 0.6 * go, 0.4); });
    dim(ctx, 0.08);
    post.ui = c => label(c, 'NOT IN MY WORSHIP', 420, ease(u, st[1] + 0.6, st[1] + 1.0), '#ff9a8a', 60);
  },
  // 7 — the twist: it begs; "my devotees will wear you, and as a canopy you will be above me" (8.17-20, band 8.20)
  7(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.04, 1.1, p), y: 70 }, st = sentenceStarts(sh, 2), can = ease(u, st[1] + 1.6, st[1] + 3.2);
    set(ctx, BG.cos, cam, t, c => { firePillar(c, 540, t, 0.3, 320);
      canopy(c, 540, lerp(-200, 560, can), 560, t, can);
      shiva(c, 540, 1660, 880, 1, t, { smile: 0.15 + 0.4 * ease(u, st[1], st[1] + 1), brow: 0, gaze: [-0.35, 0.2 - 0.4 * can] });
      if (can < 1) ketaki(c, 230, 1250, 150, -0.2, t, 1 - can, 0); });
    dim(ctx, 0.05);
    post.ui = c => label(c, 'ABOVE HIM', 420, can);
  },
  // 8 — the meaning: punished, and forgiven too. A curse, or a blessing?
  8(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.1, 1.16, p), y: 90 };
    set(ctx, BG.cos, cam, t, c => { firePillar(c, 540, t, 0.3, 320); canopy(c, 540, 560, 560, t, 1);
      shiva(c, 540, 1660, 880, 1, t, { smile: 0.5, gaze: [-0.2, -0.1] }); });
    dim(ctx, 0.05);
    post.ui = c => { label(c, 'CURSED', 400, ease(u, 0.6, 1.0), '#ff9a8a', 60); label(c, 'OR BLESSED?', 490, ease(u, 1.2, 1.6), C_GOLD, 64); };
  },
  9(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
