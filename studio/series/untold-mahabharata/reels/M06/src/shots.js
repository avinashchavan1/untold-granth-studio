// ===== Reel M06 — "Yada Yada: The Verse After" — SHORT40, 8 shots (Bhagavad Gita 4.1-9 = Mahabharata CE 6.26.1-9) =====
// Lord Krishna: "I first taught this yoga to Vivasvan (Surya Dev)" (4.1); Arjuna's question (4.4); "many births, I know them all" (4.5);
// the promise (4.7-8); the verse after: whoever truly knows his divine birth and deeds is not born again, he comes to me (4.9).
// Looks: krishna, arjuna = owner's picks (Dec 5 2026); surya = owner's pick (M03).
function buildScenes() { BG.dawn = buildDawn(); BG.sky = buildSkyHigh(); }
const K_DAWN = { rim: '#ffd0a0', rimA: 0.9, dir: -1, tint: '#4a2a3a', tintA: 0.12 };
const K_DAWN_R = { rim: '#ffd0a0', rimA: 0.9, dir: 1, tint: '#4a2a3a', tintA: 0.12 };
const K_DIV = { rim: '#fff0c0', rimA: 1.0, dir: 1, tint: '#3a3a6a', tintA: 0.08 };
const dim = (ctx, a = 0.3, col = '#05061a') => { ctx.fillStyle = rgba(col, a); ctx.fillRect(0, 0, W, H); };
const cards = (c, sh, u, st, y0 = 250, gap = 120, size = 96) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const label = (c, s, y, q, col = C_GOLD, size = 64) => { if (q > 0) textFit(c, s, 540, y + (1 - q) * 14, { size, weight: 900, color: col, ls: 5, alpha: q, stroke: 8, shadow: 24 }, 900); };
const fig = (c, key, pose, x, y, s, face, light) => drawFigure(c, CH[key], P(Object.assign({ eye: 1 }, pose)), { x, y, s, face }, light);
const set = (ctx, bg, cam, t, mid) => { bg.layers.forEach(L => { if (L !== bg.fg) drawLayer(ctx, cam, L); }); if (mid) withCam(ctx, cam, 0.6, mid); drawLayer(ctx, cam, bg.fg); };
const talk = t => 0.2 * Math.abs(Math.sin(t * 5));
const krishna = (c, x, y, s, face, t, pose = {}, light = K_DAWN) => { const f = fig(c, 'krishna', Object.assign({ smile: 0.4, eye: blink(t, 4) }, pose), x, y, s, face, light); peacockFeather(c, f.HC, s, t); return f; };
const arjuna = (c, x, y, s, face, t, pose = {}, light = K_DAWN_R) => fig(c, 'arjuna', Object.assign({ eye: blink(t, 5), smile: 0.15 }, pose), x, y, s, face, light);
const aura = (c, x, y, r, t, a = 1) => { glow(c, x, y, r, '#fff0b0', 0.35 * a); for (let i = 0; i < 24; i++) { const an = i / 24 * TAU + t * 0.15; stroke(c, x + Math.cos(an) * r * 0.35, y + Math.sin(an) * r * 0.35, x + Math.cos(an) * r * (0.6 + 0.08 * Math.sin(t * 2 + i)), y + Math.sin(an) * r * (0.6 + 0.08 * Math.sin(t * 2 + i)), 5, '#ffe8a0', 0.35 * a); } };

const SHOTS = {
  // 1 — hook: Lord Krishna and Arjuna at dawn on the field; card from frame 1
  1(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.06, 1.12, p), y: 70 };
    set(ctx, BG.dawn, cam, t, c => { aura(c, 720, 900, 520, t, 0.7);
      arjuna(c, 300, 1660, 860, 1, t, { gaze: [0.5, -0.1], aN: [0.12, 0.12], aF: [0.12, 0.14], handN: 'namaste', handF: 'namaste' });
      krishna(c, 740, 1660, 920, -1, t, { gaze: [0.4, 0], aN: [0.3, -0.25], handN: 'palm', mouth: talk(t) }); });
    dim(ctx, 0.1);
    post.ui = c => cards(c, sh, u, TL.short ? [-1, -1] : [0.15, 0.45]);
  },
  // 2 — "I first taught this yoga to Surya Dev" (4.1): Surya Dev appears in the sun, listening
  2(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.02, 1.08, p), y: 60 }, s = ease(u, 1.5, 3.5);
    set(ctx, BG.dawn, cam, t, c => {
      if (s > 0) { c.save(); c.globalAlpha = s; sunHalo(c, 760, 560, 150, t, 1); fig(c, 'surya', { smile: 0.4, eye: 0.9, gaze: [-0.3, 0.2], aN: [0.12, 0.12], aF: [0.12, 0.14], handN: 'namaste', handF: 'namaste' }, 760, 1230, 560, -1, K_DIV); c.restore(); }
      krishna(c, 330, 1660, 900, 1, t, { gaze: [0.4, -0.4], aN: [0.35, -0.3], handN: 'palm', mouth: talk(t) }); });
    dim(ctx, 0.06);
    post.ui = c => label(c, 'FIRST, TO SURYA DEV', 420, ease(u, 2.0, 2.5), C_GOLD, 58);
  },
  // 3 — Arjuna asks: "you were born just now, Surya Dev long ago. How?" (4.4, band)
  3(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.08, 1.14, p), y: 90 }, st = sentenceStarts(sh, 2);
    set(ctx, BG.dawn, cam, t, c => {
      krishna(c, 760, 1660, 880, -1, t, { gaze: [0.4, 0], smile: 0.5 });
      arjuna(c, 340, 1660, 920, 1, t, { brow: 0.45, gaze: [0.5, -0.1], mouth: talk(t), aN: [0.32, -0.08], handN: 'palm', head: 0.05 }); });
    dim(ctx, 0.06);
    post.ui = c => label(c, 'HOW?', 420, ease(u, st[1], st[1] + 0.3), C_IVORY, 80);
  },
  // 4 — "I have had many births; I know them all" (4.5): faint echoes of Lord Krishna behind him
  4(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.04, 1.1, p), y: 60 }, e = ease(u, 0.8, 3.0);
    set(ctx, BG.sky, cam, t, c => {
      for (let i = 4; i >= 1; i--) { c.save(); c.globalAlpha = 0.22 * e * (1 - i * 0.12); krishna(c, 540 + (i % 2 ? -1 : 1) * i * 110, 1600 - i * 40, 900 - i * 90, i % 2 ? 1 : -1, t, { smile: 0.4, eye: 0.8 }, K_DIV); c.restore(); }
      krishna(c, 540, 1660, 960, 1, t, { gaze: [-0.2, 0], smile: 0.45, mouth: talk(t), aN: [0.2, -0.1], handN: 'bless' }, K_DIV); });
    dim(ctx, 0.05);
    post.ui = c => label(c, 'MANY BIRTHS', 420, e);
  },
  // 5 — the promise: whenever dharma declines, I come, in every age (4.7-8, band)
  5(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.04, 1.14, p), y: 90 }, st = sentenceStarts(sh, 2), g = ease(u, st[1] - 0.3, st[1] + 1.0);
    set(ctx, BG.sky, cam, t, c => { aura(c, 540, 820, 700 + 160 * g, t, 0.6 + 0.4 * g);
      krishna(c, 540, 1680, 1000, 1, t, { gaze: [0, 0.1], smile: 0.35, aN: [0.3, -0.3], handN: 'bless', aF: [0.12, 0.1] }, K_DIV); });
    dim(ctx, 0.04);
    post.ui = c => label(c, 'AGE AFTER AGE', 420, g);
  },
  // 6 — the verse after (4.9): whoever truly knows him is not born again; he comes to him (a small light rises to Lord Krishna)
  6(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.02, 1.08, p), y: 60 }, st = sentenceStarts(sh, 2), r = ease(u, st[1] + 1.0, st[1] + 4.2);
    set(ctx, BG.dawn, cam, t, c => { aura(c, 740, 900, 420, t, 0.6);
      krishna(c, 740, 1660, 900, -1, t, { smile: 0.55, gaze: [0.3, 0.3 - 0.4 * r], aN: [0.3, -0.15], handN: 'palm' });
      arjuna(c, 300, 1660, 860, 1, t, { gaze: [0.4, -0.3 * r], smile: 0.3, aN: [0.12, 0.12], aF: [0.12, 0.14], handN: 'namaste', handF: 'namaste' });
      if (r > 0) { const lx = lerp(520, 700, r), ly = lerp(1500, 760, r) + Math.sin(t * 3) * 12; glow(c, lx, ly, 70, '#fff4d0', 0.9); dab(c, lx, ly, 12, 12, 0, '#ffffff'); } });
    dim(ctx, 0.05);
    post.ui = c => label(c, 'NOT BORN AGAIN', 420, ease(u, st[1] + 2.4, st[1] + 2.9));
  },
  // 7 — the meaning: this promise is for each one of us
  7(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.1, 1.16, p), y: 90 };
    set(ctx, BG.dawn, cam, t, c => { aura(c, 540, 900, 640, t, 0.8);
      krishna(c, 680, 1660, 900, -1, t, { smile: 0.6, gaze: [0, 0.1], aN: [0.3, -0.25], handN: 'bless' });
      arjuna(c, 330, 1660, 860, 1, t, { smile: 0.5, gaze: [0.4, -0.15], aN: [0.12, 0.12], aF: [0.12, 0.14], handN: 'namaste', handF: 'namaste' }); });
    dim(ctx, 0.05);
    post.ui = c => label(c, 'FOR EACH ONE OF US', 420, ease(u, 0.8, 1.3), C_GOLD, 58);
  },
  8(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
