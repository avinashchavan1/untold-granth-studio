// ===== Reel P02 — "Ganesha's Head: Not Lord Shiva's Trident, but Shani's Glance" — SHORT40, 8 shots =====
// Shiva Purana 2.4.16.34 (the trident) vs Brahmavaivarta 3.11.31 (the wife's curse), 3.12.2-6 (the glance), 3.12.10-21 (Lord Vishnu, Garuda, the elephant).
// Looks: Ganesha A (vermilion) + Mata Parvati A (red sari) = owner's picks, Dec 17 2026; Lord Shiva A, Lord Vishnu A = owner's picks (P01).
// Minor, Claude's picks: Shani Dev (deep-blue skin, indigo dhoti, gold crown and sash); his wife (purple sari, gold border);
// Garuda as a great golden-red eagle; the elephant king asleep by the river (grey, one tusk shown).
// No gore: the cut is a flash of light; after the glance the child is shown wrapped in Mata Parvati's red pallu.
function buildScenes() { BG.kl = buildSnowRange(); BG.her = buildHermitage('night'); BG.riv = buildWideRiver('night'); BG.sky = buildSkyHigh(); }
Object.assign(CH, {
  shani: { kind: 'man', god: true, skin: '#46507a', skinSh: '#2a3050', cloth: '#22307a', clothSh: '#141c4a', sash: '#e0b040', hair: '#0a0a14' },
  bal: { kind: 'man', skin: '#e8823e', skinSh: '#a8501e', cloth: '#f2c22a', clothSh: '#b0861a', sash: '#c41e1e', hair: '#120c10' },   // the boy at the door (before): Ganesha A's colours
  shani_wife: { kind: 'woman', skin: '#e0b088', skinSh: '#a07a6a', cloth: '#7a2a9a', clothSh: '#4a1660', border: '#f0c040', blouse: '#c42a5a', hair: '#0d0a12' },
});
const G_WARM = { rim: '#ffe2a8', rimA: 0.85, dir: 1, tint: '#2a2040', tintA: 0.05 };
const G_WARML = { rim: '#ffe2a8', rimA: 0.85, dir: -1, tint: '#2a2040', tintA: 0.05 };
const G_NIGHT = { rim: '#b8c8ff', rimA: 0.7, dir: 1, tint: '#141a3a', tintA: 0.08 };
const G_NIGHTL = { rim: '#b8c8ff', rimA: 0.7, dir: -1, tint: '#141a3a', tintA: 0.08 };
const cards = (c, sh, u, st, y0 = 250, gap = 120, size = 100) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const label = (c, s, y, q, col = C_GOLD, size = 64) => { if (q > 0) textFit(c, s, 540, y + (1 - q) * 14, { size, weight: 900, color: col, ls: 5, alpha: q, stroke: 8, shadow: 24 }, 900); };
const fig = (c, key, pose, x, y, s, face, light) => drawFigure(c, CH[key], P(Object.assign({ eye: 1 }, pose)), { x, y, s, face }, light);
const set = (ctx, bg, cam, t, mid) => { bg.layers.forEach(L => { if (L !== bg.fg) drawLayer(ctx, cam, L); }); if (mid) withCam(ctx, cam, 0.6, mid); drawLayer(ctx, cam, bg.fg); };
const flash = (ctx, a, col = '#fff6d8') => { if (a > 0) { ctx.fillStyle = rgba(col, Math.min(1, a)); ctx.fillRect(0, 0, W, H); } };

// ---- the gods (locked looks) ----
const shiva = (c, x, y, s, face, t, pose = {}, light = G_WARM) => { const f = drawFourArmed(c, 'shiva', x, y, s, face, light, { t, items: ['trishula', 'damaru'], haloCol: '#cfe6ff', pose: Object.assign({ smile: 0.2, eye: blink(t, 4.5) }, pose) }); shivaMarks(c, f, s, face, t); return f; };
const vishnu = (c, x, y, s, face, t, pose = {}, light = G_WARM) => { const f = drawFourArmed(c, 'vishnu', x, y, s, face, light, { t, items: ['chakra', 'conch'], front: 'lotus', pose: Object.assign({ smile: 0.45, eye: blink(t + 1, 4) }, pose) }); vishnuMarks(c, f, s, face); return f; };
const parvati = (c, x, y, s, face, t, pose = {}, light = G_WARM) => { const f = fig(c, 'parvati', Object.assign({ smile: 0.5, eye: blink(t + 2, 4.2) }, pose), x, y, s, face, light); return f; };
const shani = (c, x, y, s, face, t, pose = {}, light = G_NIGHT) => fig(c, 'shani', Object.assign({ smile: 0, eye: 0.35, head: 0.18, gaze: [0.4, 0.7] }, pose), x, y, s, face, light);
const ganesha = (c, x, y, s, face, t, o = {}) => drawGanesha(c, x, y, s, face, t, Object.assign({ look: 'ganesha_a' }, o));
// Lord Shiva's great trident in his near hand (shot 2): a tall trident held up
function bigTrident(c, x, y, s, a = 1) {
  c.save(); c.globalAlpha = a; stroke(c, x, y + s * 0.55, x, y - s * 0.2, s * 0.018, '#c8c8d8');
  [-1, 0, 1].forEach(d => line(c, [[x + d * s * 0.07, y - s * 0.18], [x + d * s * 0.08, y - s * 0.3], [x + d * s * 0.05, y - s * 0.38]], s * 0.016, '#e8e8f6'));
  stroke(c, x - s * 0.08, y - s * 0.18, x + s * 0.08, y - s * 0.18, s * 0.016, '#e8e8f6'); dab(c, x, y - s * 0.12, s * 0.03, s * 0.024, 0, '#a87a4a'); c.restore();
}
// a palace doorway on Kailasa (shot 2): two white pillars, a carved arch, a hanging bell
function doorway(c, x, y, w, h) {
  [-1, 1].forEach(k => { blob(c, [[x + k * w / 2 - 34, y], [x + k * w / 2 + 34, y], [x + k * w / 2 + 28, y - h], [x + k * w / 2 - 28, y - h]], '#e8e4f0', 1, 0.1); stroke(c, x + k * w / 2 + 14, y, x + k * w / 2 + 12, y - h, 10, '#b8b4cc', 0.6); });
  blob(c, [[x - w / 2 - 50, y - h], [x - w / 2 - 40, y - h - 70], [x, y - h - 150], [x + w / 2 + 40, y - h - 70], [x + w / 2 + 50, y - h], [x, y - h - 60]], '#f0ecf6', 1, 0.4);
  line(c, [[x - w / 2, y - h - 20], [x, y - h - 100], [x + w / 2, y - h - 20]], 8, '#e6b450'); dab(c, x, y - h - 90, 16, 18, 0, '#e6b450');
}
// a throne for Mata Parvati: keeps her face and lap above the subtitles
function throne(c, x, y) { blob(c, [[x - 250, y - 20], [x + 250, y - 20], [x + 270, 1960], [x - 270, 1960]], '#8a1e2a', 1, 0.1); stroke(c, x - 255, y - 18, x + 255, y - 18, 18, '#f0c040'); for (let i = 0; i < 7; i++) dab(c, x - 210 + i * 70, y + 60, 14, 14, 0, '#f0c040', 0.9); blob(c, [[x - 280, y - 30], [x - 300, y - 300], [x - 240, y - 340], [x - 220, y - 30]], '#c8962a', 1, 0.3); }
// the wrapped child after the glance: Mata Parvati's red pallu over him (no wound shown)
function wrapped(c, x, y, s) { blob(c, [[x - s * 0.16, y], [x - s * 0.12, y - s * 0.12], [x + s * 0.02, y - s * 0.16], [x + s * 0.16, y - s * 0.06], [x + s * 0.14, y + s * 0.06], [x - s * 0.06, y + s * 0.08]], '#c41e2a', 1, 0.45); line(c, [[x - s * 0.13, y - s * 0.02], [x + s * 0.12, y - s * 0.04]], s * 0.014, '#f0c040'); }
// Shani Dev's glance: a thin cold ray from the corner of his eye toward the child
function glanceRay(c, x0, y0, x1, y1, k, t) {
  if (k <= 0) return; c.save(); c.globalCompositeOperation = 'lighter';
  const x = lerp(x0, x1, k), y = lerp(y0, y1, k);
  for (let i = 0; i < 3; i++) line(c, [[x0, y0], [lerp(x0, x, 0.5), lerp(y0, y, 0.5) + Math.sin(t * 9 + i) * 4], [x, y]], 14 - i * 5, i ? '#e0ecff' : '#6a8aff', 0.55);
  glow(c, x0, y0, 70, '#9ab0ff', 0.7); glow(c, x, y, 90, '#c8d8ff', 0.6 * k); c.restore();
}
// Garuda: a great golden-red eagle, wings spread; Lord Vishnu rides on his back. face -1 = flying left
function garuda(c, x, y, s, t, face = -1) {
  const fl = Math.sin(t * 5) * 0.18;
  c.save(); c.translate(x, y); c.scale(s * face, s);
  [-1, 1].forEach(k => { const f2 = fl * (k < 0 ? 0.8 : 1), dx = k < 0 ? -0.12 : 0.05, col = k < 0 ? '#7a2e10' : '#b8501a', tip = k < 0 ? '#4a1a08' : '#f0c040';
    blob(c, [[dx - 0.16, -0.08], [dx - 0.3, -0.45 - f2], [dx - 0.2, -0.85 - f2 * 1.6], [dx + 0.02, -1.02 - f2 * 2], [dx + 0.1, -0.7 - f2], [dx + 0.14, -0.08]], col, 1, 0.35);
    for (let i = 0; i < 6; i++) { const q = i / 5; line(c, [[dx - 0.22 + q * 0.18, -0.4 - q * 0.45 - f2 * (0.6 + q)], [dx - 0.3 + q * 0.2, -0.55 - q * 0.45 - f2 * (0.8 + q)]], 0.03, tip, 0.85); } });

  dab(c, 0, 0, 0.38, 0.12, 0, '#a8461a'); dab(c, 0.04, 0.04, 0.26, 0.06, 0, '#d0702a', 0.8);   // Brahminy-kite colours: red-brown body
  blob(c, [[-0.32, 0.0], [-0.66, 0.1], [-0.68, 0.0], [-0.64, -0.06], [-0.3, -0.06]], '#8a3410', 1, 0.3);   // tail
  blob(c, [[0.26, -0.02], [0.3, -0.16], [0.42, -0.24], [0.52, -0.2], [0.5, -0.06], [0.4, 0.02]], '#f4ece0', 1, 0.4);   // white head and neck
  blob(c, [[0.5, -0.2], [0.62, -0.19], [0.66, -0.13], [0.6, -0.1], [0.58, -0.14], [0.5, -0.12]], '#f0b030', 1, 0.3);   // hooked beak
  dab(c, 0.46, -0.18, 0.018, 0.018, 0, '#1a1018'); dab(c, 0.465, -0.185, 0.006, 0.006, 0, '#fff');
  blob(c, [[0.36, -0.23], [0.38, -0.33], [0.42, -0.36], [0.46, -0.33], [0.47, -0.22]], '#f0c040', 1, 0.3); dab(c, 0.42, -0.29, 0.015, 0.018, 0, '#c41e1e');   // crown
  c.restore();
}
// the elephant king asleep by the river (3.12.11-12): lying down, eyes shut, trunk curled; one tusk
function sleepingElephant(c, x, y, s, t) {
  const g = '#8a8ea0', gs = '#5c6070', br = Math.sin(t * 1.1) * 0.01;
  c.save(); c.translate(x, y); c.scale(s, s);
  dab(c, 0, -0.3, 0.62, 0.3 + br, 0, g); dab(c, -0.05, -0.18, 0.58, 0.14, 0, gs, 0.5);
  [-0.4, 0.2].forEach(lx => blob(c, [[lx - 0.16, -0.06], [lx + 0.2, -0.06], [lx + 0.22, 0], [lx - 0.16, 0]], gs, 1, 0.3));
  dab(c, 0.62, -0.22, 0.26, 0.22, 0, g); blob(c, [[0.5, -0.38], [0.34, -0.3], [0.36, -0.08], [0.52, -0.04], [0.58, -0.2]], gs, 1, 0.4);
  line(c, [[0.82, -0.2], [0.95, -0.08], [0.92, 0.0], [0.8, 0.0]], 0.11, gs); line(c, [[0.82, -0.2], [0.95, -0.08], [0.92, 0.0], [0.8, 0.0]], 0.085, g); line(c, [[0.5, -0.38], [0.34, -0.3], [0.36, -0.08], [0.52, -0.04]], 0.012, '#3a3c48', 0.8); dab(c, 0.66, -0.36, 0.03, 0.02, 0, '#c41e1e', 0.8); blob(c, [[0.75, -0.12], [0.92, -0.1], [0.9, -0.06]], '#f6eedc', 1, 0.3);
  line(c, [[0.62, -0.28], [0.67, -0.26], [0.72, -0.28]], 0.012, '#1a1018');   // eye shut
  c.restore();
}
// a burst of golden light (the revival)
function lifeGlow(c, x, y, k, t) { if (k <= 0) return; glow(c, x, y, 520, '#fff0b0', 0.6 * k); for (let i = 0; i < 16; i++) { const a = i / 16 * TAU + t * 0.4; stroke(c, x + Math.cos(a) * 160, y + Math.sin(a) * 160, x + Math.cos(a) * (240 + 60 * k), y + Math.sin(a) * (240 + 60 * k), 6, '#ffe6a0', 0.5 * k); } }

const SHOTS = {
  // 1 — hook (card from frame 1): Ganesha ji large in front of Kailasa; Shani Dev at the side, eyes lowered. Faces below the card.
  1(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.04, 1.1, p), y: 40 }; post.ownCam = true;
    set(ctx, BG.kl, cam, t, c => { glow(c, 400, 1150, 600, '#ffe6a0', 0.3);
      shani(c, 860, 1820, 980, -1, t, { gaze: [0.5, 0.6], aN: [0.12, 0.14], aF: [0.12, 0.14] });
      ganesha(c, 410, 1840, 900, 1, t, { aN: 'bless', smile: 0.6, glow: 0.6 }); });
    post.ui = c => cards(c, sh, u, TL.short ? [-1, -1] : [0.15, 0.45]);
  },
  // 2 — what we all know (Shiva Purana 2.4.16.34, band): the boy guards the door; Lord Shiva raises his trident; a flash
  2(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), r = ease(u, st[0] + 0.6, st[1] - 0.6), cam = { z: lerp(1.02, 1.08, p), y: 40 }; post.ownCam = true;
    const after = u > st[1] - 0.35;
    set(ctx, BG.kl, cam, t, c => { doorway(c, 300, 1720, 340, 900);
      if (!after) { const b = fig(c, 'bal', { gaze: [0.5, 0.0], smile: 0.1, brow: 0.3, aN: [0.2, -0.1], handN: 'hold', aF: [0.12, 0.14] }, 300, 1760, 860, 1, G_WARM); stroke(c, b.handN[0], b.handN[1] - 260, b.handN[0] + 10, b.handN[1] + 380, 16, '#8a5a2a'); }
      const f = shiva(c, 760, 1800, 1080, -1, t, { gaze: [0.5, 0.15], brow: 0.5 * r, aN: [lerp(0.15, 0.25, r), lerp(0.08, -0.35, r)], handN: 'fist' });
      bigTrident(c, f.handN[0], f.handN[1], 900);
      if (after) glow(c, 300, 1100, 380, '#fff0d0', 0.5); });
    flash(ctx, 0.9 * (ease(u, st[1] - 0.45, st[1] - 0.3) - ease(u, st[1] - 0.3, st[1] + 0.2)));
    post.ui = c => label(c, 'THE SHIVA PURANA', 420, ease(u, st[1], st[1] + 0.4), C_GOLD, 68);
  },
  // 3 — the Brahmavaivarta: everyone comes to see the newborn on Mata Parvati's lap; Shani Dev comes too, head bowed
  3(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), k = ease(u, st[1] - 0.2, st[1] + 1.6), cam = { z: lerp(1.02, 1.08, p), x: 40 * k, y: 40 }; post.ownCam = true;
    set(ctx, BG.kl, cam, t, c => {
      fig(c, 'sage', { gaze: [0.5, 0.2], smile: 0.5, aN: [0.1, 0.12], aF: [0.11, 0.12], handN: 'namaste', handF: 'namaste' }, 640, 1500, 640, -1, G_WARML);
      fig(c, 'king', { gaze: [0.5, 0.2], smile: 0.5, aN: [0.1, 0.12], aF: [0.11, 0.12], handN: 'namaste', handF: 'namaste' }, 860, 1520, 660, -1, G_WARML);
      throne(c, 330, 1330); const f = parvati(c, 330, 1330, 960, 1, t, { sit: 1, gaze: [0.5, 0.6], smile: 0.65, aN: [0.14, 0.2], handN: 'hold', aF: [0.12, 0.2], handF: 'hold' });
      ganesha(c, f.hip[0] + 70, f.hip[1] - 20, 260, 1, t, { human: true, sit: 1, aN: 'up', aF: 'up', smile: 0.7 });
      if (k > 0) shani(c, lerp(1250, 830, sm(k)), 1830, 1000, -1, t, k < 1 ? walkPose(u * 5.2, 0.25, { head: 0.2, gaze: [0.4, 0.7], eye: 0.35 }) : { aN: [0.12, 0.14], aF: [0.12, 0.14] }); });
    post.ui = c => { label(c, 'THE BRAHMAVAIVARTA', 400, ease(u, 0.3, 0.7) * (1 - ease(u, st[1] - 0.4, st[1])), C_GOLD, 64); label(c, 'SHANI DEV', 400, ease(u, st[1] + 0.8, st[1] + 1.2), C_IVORY, 70); label(c, 'EYES DOWN', 490, ease(u, st[1] + 1.8, st[1] + 2.2), C_GOLD, 56); };
  },
  // 4 — why? (3.11.31, band): long ago, lost in meditation, he did not look at his wife; she cursed him
  4(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), k = ease(u, st[1], st[1] + 0.8), cam = { z: lerp(1.04, 1.1, p), y: 50 }; post.ownCam = true;
    set(ctx, BG.her, cam, t, c => {
      // safe zone (Dec 17 2026): he meditates on a rock, so his face sits above the verse band (it covered his face at y 1800)
      blob(c, [[40, 1880], [70, 1700], [200, 1630], [460, 1625], [600, 1700], [640, 1880]], '#3a3448', 1, 0.4); blob(c, [[110, 1690], [220, 1640], [440, 1636], [560, 1690], [420, 1670], [220, 1672]], '#5a5270', 0.8, 0.4);
      fig(c, 'shani', { sit: 1, eye: 0.05, smile: 0.1, aN: [0.1, 0.18], aF: [0.11, 0.18], handN: 'palm', handF: 'palm' }, 330, 1660, 1050, 1, G_NIGHT);
      fig(c, 'shani_wife', { gaze: [0.5, 0.4], brow: 0.8 * k, smile: -0.4 * k, speak: k > 0, mouth: 0.15, aN: [lerp(0.12, 0.42, k), lerp(0.14, -0.18, k)], handN: k > 0.5 ? 'point' : 'palm', aF: [0.12, 0.14] }, 790, 1800, 980, -1, G_NIGHTL); });
    post.ui = c => { label(c, 'WHY?', 400, ease(u, 0.1, 0.4) * (1 - ease(u, st[1] - 0.3, st[1])), C_GOLD, 120); label(c, "HIS WIFE'S CURSE", 400, ease(u, st[1] + 0.4, st[1] + 0.8), C_GOLD, 68); };
  },
  // 5 — "look at my child" (3.12.2); one glance from the corner of the left eye (3.12.5); the head is severed (3.12.6, band): a flash, then the wrapped child
  5(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 3), g = ease(u, st[1] + 0.3, st[1] + 1.4), cut = u > st[2] + 0.1;
    const cam = cut ? { z: lerp(1.04, 1.08, p), y: 40 } : { z: lerp(1.04, 1.22, ease(u, st[1], st[2])), x: 120 * ease(u, st[1], st[2]), y: 40 - 120 * ease(u, st[1], st[2]) }; post.ownCam = true;
    set(ctx, BG.kl, cam, t, c => {
      throne(c, 330, 1330); const f = parvati(c, 330, 1330, 960, 1, t, cut ? { sit: 1, gaze: [0.4, 0.8], smile: -0.6, tear: 1, eye: 0.5, aN: [0.14, 0.2], handN: 'hold', aF: [0.12, 0.2], handF: 'hold' }
        : { sit: 1, gaze: [0.5, 0.1], smile: 0.6, speak: u < st[1], mouth: 0.1, aN: [0.24, 0.02], handN: 'palm', aF: [0.12, 0.2], handF: 'hold' });
      if (!cut) ganesha(c, f.hip[0] + 70, f.hip[1] - 20, 260, 1, t, { human: true, sit: 1, aN: 'up', aF: 'up', smile: 0.7 }); else wrapped(c, f.hip[0] + 70, f.hip[1] - 80, 520);
      const s = shani(c, 820, 1830, 1000, -1, t, cut ? { eye: 0.05, head: 0.25, aN: [0.12, 0.14], aF: [0.12, 0.14] } : { eye: u > st[1] ? 0.55 : 0.3, gaze: u > st[1] ? [1, 0.5] : [0.4, 0.7], head: 0.12, aN: [0.12, 0.14], aF: [0.12, 0.14] });
      if (!cut) glanceRay(c, s.HC[0] - 20, s.HC[1] - 8, f.hip[0] + 70, f.hip[1] - 260 * 0.86 - 20, g, t); });
    flash(ctx, 1.0 * (ease(u, st[2] - 0.1, st[2] + 0.05) - ease(u, st[2] + 0.1, st[2] + 0.6)), '#e8f0ff');
    post.ui = c => { label(c, '"LOOK AT MY CHILD"', 400, ease(u, 0.3, 0.7) * (1 - ease(u, st[1] - 0.3, st[1])), C_IVORY, 60); label(c, 'ONE GLANCE', 400, ease(u, st[1] + 0.5, st[1] + 0.9) * (1 - ease(u, st[2] - 0.2, st[2])), C_GOLD, 80); };
  },
  // 6 — Lord Vishnu on Garuda flies north (3.12.10); the elephant asleep by the river (3.12.11-13); the head joined, Ganesha ji alive (3.12.20-21, band)
  6(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 3), ph = u < st[1] ? 0 : u < st[2] ? 1 : 2; post.ownCam = true;
    if (ph === 0) { const q = clamp(u / Math.max(1, st[1])), cam = { z: 1.06, x: -60 * q, y: 0 };
      set(ctx, BG.sky, cam, t, c => { const x = lerp(900, 480, sm(q)), y = 1050 + Math.sin(t * 2) * 20;
        garuda(c, x, y + 90, 720, t, -1); vishnu(c, x + 30, y + 70, 640, -1, t, { gaze: [0.6, 0.0], aN: [0.14, 0.1], handN: 'palm' }); });
      post.ui = c => label(c, 'TO THE NORTH', 420, ease(u, 0.5, 0.9), C_GOLD, 72); }
    else if (ph === 1) { const v = u - st[1], cam = { z: lerp(1.02, 1.08, clamp(v / 3)), y: 40 };
      set(ctx, BG.riv, cam, t, c => { sleepingElephant(c, 110, 1360, 600, t);
        const f = vishnu(c, 880, 1820, 980, -1, t, { gaze: [0.6, 0.4], aN: [0.28, -0.2], handN: 'palm' }, G_NIGHTL); glow(c, f.handN[0], f.handN[1] - 40, 160, '#ffe08a', 0.6); godItem(c, 'chakra', f.handN[0], f.handN[1] - 20, 1600, t * 3); });
      flash(ctx, 0.8 * (ease(v, (st[2] - st[1]) - 0.4, (st[2] - st[1]) - 0.2) - ease(v, (st[2] - st[1]) - 0.2, (st[2] - st[1]) + 0.3)), '#fff6d8');
      post.ui = c => label(c, 'A SLEEPING ELEPHANT', 420, ease(v, 0.3, 0.7), C_IVORY, 60); }
    else { const v = u - st[2], k = ease(v, 0, 1.4), cam = { z: lerp(1.04, 1.1, clamp(v / 3)), y: 40 };
      set(ctx, BG.kl, cam, t, c => { lifeGlow(c, 470, 1200, 1 - 0.5 * k, t);
        vishnu(c, 860, 1800, 960, -1, t, { gaze: [0.5, 0.3], smile: 0.6, aN: [0.2, -0.05], handN: 'palm', bless: 0.7 });
        parvati(c, 200, 1800, 960, 1, t, { gaze: [0.5, 0.2], smile: 0.8, tear: 0.4, aN: [0.1, 0.12], aF: [0.11, 0.12], handN: 'namaste', handF: 'namaste' });
        ganesha(c, 500, 1770, 820, 1, t, { aN: 'bless', smile: 0.7, eye: lerp(0.2, 1, k), glow: 1 }); });
      post.ui = c => label(c, 'GANESHA JI LIVES!', 420, ease(v, 0.4, 0.8), C_GOLD, 72); }
  },
  // 7 — payoff: two Puranas side by side: Lord Shiva's trident | Shani Dev's glance; then back to Ganesha ji (leads into the hook)
  7(ctx, u, p, sh, t, post) {
    const D = Math.max(sh.dur || 4, 3), k = ease(u, D - 1.0, D - 0.3), cam = { z: lerp(1.04, 1.08, p), y: 40 }; post.ownCam = true;
    set(ctx, BG.kl, cam, t, c => {
      if (k < 1) { c.save(); c.globalAlpha = 1 - k;
        const f = shiva(c, 270, 1820, 900, 1, t, { gaze: [0.5, 0.1], aN: [0.2, -0.25], handN: 'fist' }); bigTrident(c, f.handN[0], f.handN[1], 760);
        shani(c, 810, 1820, 900, -1, t, { eye: 0.6, gaze: [1, 0.4], head: 0.1, aN: [0.12, 0.14], aF: [0.12, 0.14] });
        c.restore(); stroke(c, 540, 700, 540, 1900, 6, '#f0c040', 0.6 * (1 - k)); }
      if (k > 0) { c.save(); c.globalAlpha = k; glow(c, 540, 1150, 600, '#ffe6a0', 0.35); ganesha(c, 540, 1760, 1080, 1, t, { aN: 'bless', smile: 0.7, glow: 0.6 }); c.restore(); } });
    post.ui = c => { const a = 1 - k; if (a > 0) { textFit(c, 'SHIVA PURANA', 270, 560, { size: 50, weight: 900, color: C_GOLD, ls: 3, alpha: a * ease(u, 0.2, 0.6), stroke: 8, shadow: 20 }, 480); textFit(c, 'A TRIDENT', 270, 630, { size: 44, weight: 900, color: C_IVORY, ls: 3, alpha: a * ease(u, 0.4, 0.8), stroke: 8, shadow: 20 }, 480);
      textFit(c, 'BRAHMAVAIVARTA', 810, 560, { size: 50, weight: 900, color: C_GOLD, ls: 3, alpha: a * ease(u, 1.2, 1.6), stroke: 8, shadow: 20 }, 480); textFit(c, 'ONE GLANCE', 810, 630, { size: 44, weight: 900, color: C_IVORY, ls: 3, alpha: a * ease(u, 1.4, 1.8), stroke: 8, shadow: 20 }, 480); } };
  },
  8(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
