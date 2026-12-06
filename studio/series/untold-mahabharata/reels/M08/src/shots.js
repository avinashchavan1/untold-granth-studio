// ===== Reel M08 — "Draupadi Did Not Stop Karna at the Swayamvara" — SHORT40, 7 shots, painted (M05 look; was a Flow cut) =====
// Gita Press edition 1.186.23 (the popular verse); MBh CE 1.178.15-17 (the kings cannot string the bow); 1.179.4-5 (the brahmins: the bow
// Karna and Shalya could not bend); 1.179.1, 1.179.16 (Arjuna in a brahmin's guise strings it in a moment and pierces the target).
// Looks: draupadi, karna, arjuna = owner's picks (Arjuna here in a brahmin's guise: ivory + saffron, no crown, his approved colouring);
// minor, Claude's picks: Shalya (king of Madra, greying beard, indigo + gold), a suitor king (bronze + gold), the brahmins (ivory/ochre sages).
function buildScenes() { BG.court = buildCourt(); BG.ms = buildManuscript(); }
const K_DAY = { rim: '#fff0c8', rimA: 0.8, dir: 1, tint: '#3a2a20', tintA: 0.1 };
const K_DAY_L = { rim: '#fff0c8', rimA: 0.8, dir: -1, tint: '#3a2a20', tintA: 0.1 };
const dim = (ctx, a = 0.3, col = '#05061a') => { ctx.fillStyle = rgba(col, a); ctx.fillRect(0, 0, W, H); };
const cards = (c, sh, u, st, y0 = 250, gap = 120, size = 100) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const label = (c, s, y, q, col = C_GOLD, size = 64) => { if (q > 0) textFit(c, s, 540, y + (1 - q) * 14, { size, weight: 900, color: col, ls: 5, alpha: q, stroke: 8, shadow: 24 }, 900); };
const fig = (c, key, pose, x, y, s, face, light) => drawFigure(c, CH[key], P(Object.assign({ eye: 1 }, pose)), { x, y, s, face }, light);
const hall = (ctx, cam, t, mid) => court(ctx, BG.court, cam, t, mid);
const karna = (c, x, y, s, face, t, pose = {}, light = K_DAY) => { const f = fig(c, 'karna', Object.assign({ eye: blink(t, 2), brow: 0.2 }, pose), x, y, s, face, light); kavacha(c, x, y, s, face, t); return f; };
const draupadi = (c, x, y, s, face, t, pose = {}, light = K_DAY_L) => fig(c, 'draupadi', Object.assign({ eye: blink(t, 4), smile: 0.2 }, pose), x, y, s, face, light);
// the target high above the hall: a spinning wheel (the device) with the mark at its heart; hit = pierced
function wheelTarget(c, x, y, r, t, hit = 0) {
  stroke(c, x, y + r * 1.2, x, y + r * 6, r * 0.12, '#6a4a2a');
  c.save(); c.translate(x, y); c.rotate(t * 2.2 * (1 - hit)); c.strokeStyle = '#e6b450'; c.lineWidth = r * 0.12; c.beginPath(); c.arc(0, 0, r, 0, TAU); c.stroke();
  for (let i = 0; i < 8; i++) stroke(c, 0, 0, Math.cos(i / 8 * TAU) * r, Math.sin(i / 8 * TAU) * r, r * 0.05, '#c8962a'); c.restore();
  dab(c, x, y, r * 0.34, r * 0.34, 0, '#b8261e'); dab(c, x, y, r * 0.16, r * 0.16, 0, '#f0e0b0');
  if (hit > 0) { glow(c, x, y, r * 2, '#fff0b0', 0.5 * hit); stroke(c, x - r * 1.4, y + r * 1.2, x, y, r * 0.06, '#4a2a14'); }
}
// the great bow standing upright (ang = π/2), centre (x, y); bend 0..1 = how far someone has bent it toward the string
const bigBow = (c, x, y, L, t, strung = 0, tilt = 0) => greatBow(c, x, y, L, Math.PI / 2 + tilt, t, 0, strung);
const brahmins = (c, t, y = 1560, s = 560, o = {}) => { fig(c, 'sage', Object.assign({ gaze: [-0.4, -0.1], eye: blink(t, 1), smile: 0.2 }, o.a || {}), 860, y, s, -1, K_DAY_L); fig(c, 'ascetic', Object.assign({ gaze: [-0.4, -0.1], eye: blink(t, 3), smile: 0.1 }, o.b || {}), 980, y + 30, s * 1.05, -1, K_DAY_L); };

const SHOTS = {
  // 1 — hook: the swayamvara; Karna grips the great bow, Draupadi watches. Card from frame 1; "so how did Karna lose?" pushes in on Karna.
  1(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), q = ease(u, st[1] - 0.2, st[1] + 1.4), strain = 0.5 + 0.5 * Math.sin(u * 5);
    const cam = { z: lerp(1.04, 1.08, p) + 0.12 * q, x: -70 * q, y: 50 - 80 * q }; post.ownCam = true;
    hall(ctx, cam, t, c => { wheelTarget(c, 820, 620, 70, t);
      const f = karna(c, 340, 1700, 900, 1, t, { aN: [0.32, -0.08], handN: 'fist', aF: [0.3, 0.02], handF: 'fist', lean: 0.06, brow: 0.5 + 0.3 * q, mouth: 0.15 * strain, gaze: [0.5, -0.3] }); bigBow(c, f.handN[0], f.handN[1], 330, t, 0, 0.04 * strain);
      draupadi(c, 880, 1640, 700, -1, t, { gaze: [-0.5, -0.1], aN: [0.1, 0.18], aF: [0.1, 0.2], handN: 'namaste', handF: 'namaste', garland: 'flowers' }); });
    dim(ctx, 0.06);
    post.ui = c => cards(c, sh, u, TL.short ? [-1, -1] : [0.15, 0.45]);
  },
  // 2 — the popular telling (Gita Press 1.186.23, band): Draupadi raises her hand, "I will not choose a charioteer's son"
  2(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), say = ease(u, 3.1, 3.6), gp = ease(u, st[1], st[1] + 0.5);
    const cam = { z: lerp(1.02, 1.08, p) + 0.06 * say, x: 30 * say, y: 60 }; post.ownCam = true;
    hall(ctx, cam, t, c => { wheelTarget(c, 820, 620, 70, t);
      const lift = ease(u, 0.6, 2.4);
      const f = karna(c, 300, 1700, 880, 1, t, { aN: [0.3, lerp(-0.02, -0.18, lift)], handN: 'fist', aF: [0.28, -0.05], handF: 'fist', gaze: [0.5, -0.2 * (1 - say)], brow: 0.3 + 0.4 * say, smile: -0.2 * say }); bigBow(c, f.handN[0], f.handN[1], 330, t, 0, -0.1 * lift);
      draupadi(c, 840, 1660, 760, -1, t, act([[0, 'stand', { gaze: [-0.5, 0], aN: [0.1, 0.18], handN: 'namaste', aF: [0.1, 0.2], handF: 'namaste' }], [2.9, 'stand', { aN: [0.3, -0.12], handN: 'palm', gaze: [-0.5, 0], brow: 0.3, speak: true, smile: 0 }]], u)); });
    if (gp > 0) dim(ctx, 0.1 * gp, '#3a2410');
    dim(ctx, 0.06);
    post.ui = c => { label(c, 'THE POPULAR VERSE', 420, ease(u, 0.4, 0.9) * (1 - gp), C_IVORY, 52); label(c, 'GITA PRESS EDITION', 420, gp, C_IVORY, 52); };
  },
  // 3 — the Critical Edition has no such verse; there, the kings cannot even string the bow (1.178.15-17)
  3(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), x = ease(u, st[1] - 0.4, st[1] + 0.2); post.ownCam = true;
    if (x < 1) set(ctx, BG.ms, { z: lerp(1.02, 1.08, p), y: 0 }, t);
    if (x > 0) { ctx.save(); ctx.globalAlpha = x; hall(ctx, { z: lerp(1.06, 1.1, p), y: 60 }, t, c => {
      const k = (u - st[1]) % 1.9, fling = k > 1.2 ? Math.exp(-(k - 1.2) * 6) : 0, push = ease(k, 0.1, 1.2);
      wheelTarget(c, 820, 620, 70, t);
      const f = fig(c, 'suitor', { aN: [0.3, -0.1], handN: 'fist', aF: [0.3, 0.0], handF: 'fist', lean: 0.1 * push - 0.25 * fling, brow: 0.7, mouth: 0.25 * push, gaze: [0.5, -0.2], eye: blink(t, 2) }, 360 - 60 * fling, 1700, 860, 1, K_DAY); bigBow(c, f.handN[0], f.handN[1], 330, t, 0, 0.06 * push - 0.3 * fling);
      fig(c, 'shalya', { gaze: [-0.4, 0], brow: 0.4, eye: blink(t, 5), aN: [0.08, 0.2] }, 900, 1640, 680, -1, K_DAY_L); }); ctx.restore(); }
    dim(ctx, 0.05);
    post.ui = c => { label(c, 'CRITICAL EDITION', 420, ease(u, 0.3, 0.7) * (1 - x)); label(c, 'VERSE NOT THERE', 510, ease(u, 1.6, 2.0) * (1 - x), C_IVORY, 52); label(c, 'NO KING COULD STRING IT', 420, ease(u, st[1] + 0.4, st[1] + 0.8), C_IVORY, 50); };
  },
  // 4 — the brahmins (1.179.4-5, band): "the bow Karna and Shalya could not bend, how will this boy string it?" — so Karna did try
  4(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), mem = ease(u, 2.5, 3.0) * (1 - ease(u, 5.2, 5.7)), tri = ease(u, st[1] - 0.2, st[1] + 0.4); post.ownCam = true;
    hall(ctx, { z: lerp(1.04, 1.08, p) + 0.08 * tri, x: -60 * tri, y: 60 }, t, c => {
      wheelTarget(c, 820, 620, 70, t); if (tri <= 0) bigBow(c, 600, 1150, 330, t, 0, 0);
      if (tri > 0) { c.save(); c.globalAlpha = tri; const f = karna(c, 330, 1700, 880, 1, t, { aN: [0.32, -0.08], handN: 'fist', aF: [0.3, 0.02], handF: 'fist', lean: 0.07, brow: 0.7, mouth: 0.2, gaze: [0.5, -0.3] }); bigBow(c, f.handN[0], f.handN[1], 330, t, 0, 0.03 * Math.sin(u * 5)); c.restore(); }
      if (tri < 1) { c.save(); c.globalAlpha = 1 - tri; fig(c, 'arjuna_brahmin', { gaze: [0.4, -0.3], eye: blink(t, 3), smile: 0.3, aN: [0.08, 0.2] }, 300, 1700, 820, 1, K_DAY); c.restore(); }
      brahmins(c, t, 1640, 640, { a: { speak: u < st[1], aN: [0.32, -0.05], handN: lerp(0, 1, mem) > 0.5 ? 'palm' : 'point', brow: 0.4 } });
      if (mem > 0) { c.save(); c.globalAlpha = 0.55 * mem; karna(c, 420, 1300, 380, 1, t, { aN: [0.3, -0.05], handN: 'fist', brow: 0.6 }); fig(c, 'shalya', { aN: [0.3, -0.05], handN: 'fist', brow: 0.6, gaze: [-0.5, 0] }, 650, 1300, 380, -1, K_DAY_L); c.restore(); } });
    dim(ctx, 0.05);
    post.ui = c => { label(c, 'KARNA AND SHALYA', 420, mem); label(c, 'KARNA TRIED', 420, tri); label(c, 'THE BOW DID NOT BEND', 510, ease(u, st[1] + 1.4, st[1] + 1.8), C_IVORY, 50); };
  },
  // 5 — the boy was Arjuna in a brahmin's guise: strung in a moment, the target pierced (1.179.1, 1.179.16)
  5(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), str = ease(u, st[1], st[1] + 0.5), fly = clamp((u - st[1] - 1.4) / 0.5), hit = ease(u, st[1] + 1.9, st[1] + 2.2);
    const cam = { z: lerp(1.04, 1.08, p) + 0.1 * ease(u, 0.3, 2.0) - 0.06 * hit, x: -40 * (1 - hit), y: 60 - 60 * hit }; post.ownCam = true;
    if (hit > 0 && hit < 1) post.flash = 0.25 * (1 - hit); if (u > st[1] + 1.4 && u < st[1] + 1.5) sfxAt(st[1] + 1.4, 'cut', { cut: 'whip' });
    hall(ctx, cam, t, c => {
      wheelTarget(c, 820, 620, 70, t, hit);
      if (fly > 0 && fly < 1) arrowTrail(c, 560, 1100, 820, 620, fly, t);
      const f = fig(c, 'arjuna_brahmin', { aN: [0.3, -0.12], handN: 'fist', aF: [lerp(0.28, 0.12, str * (fly > 0 ? 0 : 1)), -0.1], handF: 'fist', gaze: [0.6, -0.5], brow: 0.3, smile: 0.2 + 0.4 * hit, eye: blink(t, 3) }, 300, 1700, 880, 1, K_DAY); bigBow(c, f.handN[0], f.handN[1], 330, t, str * (fly > 0 ? 0.2 : 1), 0);
      draupadi(c, 900, 1650, 700, -1, t, { gaze: [-0.4, -0.4 * (1 - hit)], smile: 0.2 + 0.4 * hit, aN: [0.1, 0.18], aF: [0.1, 0.2], handN: 'namaste', handF: 'namaste', garland: 'flowers' }); });
    dim(ctx, 0.05);
    post.ui = c => label(c, 'ARJUNA', 420, ease(u, 1.2, 1.6) * (1 - ease(u, st[1] + 1.4, st[1] + 1.8)));
  },
  // 6 — the payoff: the bow stopped Karna, not a taunt; both tellings are told with devotion
  6(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), q = ease(u, st[1], st[1] + 1.6);
    const cam = { z: lerp(1.08, 1.14, p), x: -40, y: 70 }; post.ownCam = true;
    hall(ctx, cam, t, c => {
      const f = karna(c, 360, 1700, 920, 1, t, { aN: [0.2, 0.1], handN: 'fist', aF: [0.1, 0.22], gaze: [0.5, -0.25], brow: 0.3, smile: 0.1 + 0.2 * q, eye: blink(t, 2) }); bigBow(c, f.handN[0] + 20, f.handN[1] - 40, 330, t, 0, 0.1);
      glow(c, 540, 900, 600, '#ffe8b0', 0.12 * q); });
    dim(ctx, 0.05);
    post.ui = c => { label(c, 'THE BOW STOPPED HIM', 420, ease(u, 0.5, 0.9)); label(c, 'BOTH TOLD WITH DEVOTION', 510, q, C_IVORY, 46); };
  },
  7(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
const set = (ctx, bg, cam, t, mid) => { bg.layers.forEach(L => { if (L !== bg.fg) drawLayer(ctx, cam, L); }); if (mid) withCam(ctx, cam, 0.6, mid); if (bg.fg) drawLayer(ctx, cam, bg.fg); };
