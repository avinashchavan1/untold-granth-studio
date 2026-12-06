// ===== Reel M07 — "Abhimanyu Did Not Learn the Chakravyuha in the Womb" — SHORT40, 8 shots, painted (M05 look; was a Flow cut) =====
// MBh CE: 1.213.65 (archery from his father as a boy); 7.33.12 (Drona sets up the chakra formation); 7.34.14-15 (Yudhishthira: none of us can break it);
// 7.34.19 (Abhimanyu: my father taught me to break in, not to get out); 7.34.22 (Bhima will follow); 7.41.6-18 (Jayadratha, Shiva's boon, holds the Pandavas).
// Looks: abhimanyu, drona, yudhishthira = approved looks (series.json → character_looks), painted; arjuna, bhima = owner's picks;
// minor, Claude's picks: Subhadra (saffron-gold sari, red border), Jayadratha (king of Sindhu, dark green + gold).
function buildScenes() { BG.war = buildBattlefield(); BG.dawn = buildDawn(); BG.pal = buildPalace(); BG.for = buildForest(); }
const K_WAR = { rim: '#ffb070', rimA: 0.9, dir: 1, tint: '#3a1020', tintA: 0.14 };
const K_WAR_L = { rim: '#ffb070', rimA: 0.9, dir: -1, tint: '#3a1020', tintA: 0.14 };
const K_DAWN = { rim: '#ffd0a0', rimA: 0.9, dir: -1, tint: '#4a2a3a', tintA: 0.12 };
const K_DAWN_R = { rim: '#ffd0a0', rimA: 0.9, dir: 1, tint: '#4a2a3a', tintA: 0.12 };
const K_LAMP = { rim: '#ffc878', rimA: 0.9, dir: 1, tint: '#3a1830', tintA: 0.18 };
const K_LAMP_L = { rim: '#ffc878', rimA: 0.9, dir: -1, tint: '#3a1830', tintA: 0.18 };
const K_FOR = { rim: '#d8f0b0', rimA: 0.7, dir: 1, tint: '#1a3a2a', tintA: 0.15 };
const K_FOR_L = { rim: '#d8f0b0', rimA: 0.7, dir: -1, tint: '#1a3a2a', tintA: 0.15 };
const dim = (ctx, a = 0.3, col = '#05061a') => { ctx.fillStyle = rgba(col, a); ctx.fillRect(0, 0, W, H); };
const cards = (c, sh, u, st, y0 = 250, gap = 120, size = 100) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const label = (c, s, y, q, col = C_GOLD, size = 64) => { if (q > 0) textFit(c, s, 540, y + (1 - q) * 14, { size, weight: 900, color: col, ls: 5, alpha: q, stroke: 8, shadow: 24 }, 900); };
const fig = (c, key, pose, x, y, s, face, light) => drawFigure(c, CH[key], P(Object.assign({ eye: 1 }, pose)), { x, y, s, face }, light);
const set = (ctx, bg, cam, t, mid) => { bg.layers.forEach(L => { if (L !== bg.fg) drawLayer(ctx, cam, L); }); if (mid) withCam(ctx, cam, 0.6, mid); drawLayer(ctx, cam, bg.fg); };
const war = (ctx, cam, t, mid) => { battlefield(ctx, BG.war, cam, t, mid); drawLayer(ctx, cam, BG.war.fg); };
const pal = (ctx, cam, t, mid) => { palace(ctx, BG.pal, cam, t, mid); drawLayer(ctx, cam, BG.pal.fg); };
const abhi = (c, x, y, s, face, t, pose = {}, light = K_WAR) => fig(c, 'abhimanyu', Object.assign({ eye: blink(t, 2), brow: 0.2, smile: 0.1 }, pose), x, y, s, face, light);
// a straw archery target on a post
function target(c, x, y, s, hit = 0) {
  stroke(c, x, y + s * 0.9, x, y, s * 0.06, '#5a3a1a'); [['#e8d8a8', 1], ['#b8261e', 0.72], ['#e8d8a8', 0.48], ['#b8261e', 0.25]].forEach(([col, k]) => dab(c, x, y, s * 0.42 * k, s * 0.42 * k, 0, col));
  if (hit > 0) { stroke(c, x - s * 0.5, y + s * 0.04, x, y, s * 0.02, '#4a2a14'); dab(c, x - s * 0.5, y + s * 0.04, s * 0.05, s * 0.02, 0, '#e8e0d0'); }
}

const SHOTS = {
  // 1 — hook: the boy-warrior at the edge of the great spiral formation. Card from frame 1; "so who taught him?" pushes in to his face.
  1(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), q = ease(u, st[1] - 0.2, st[1] + 1.4);
    const cam = { z: lerp(1.04, 1.08, p) + 0.12 * q, x: -60 * q, y: 40 - 90 * q }; post.ownCam = true;
    war(ctx, cam, t, c => { vyuha(c, 690, 1080, 400, t, 1, { s: 44 });
      abhi(c, 300, 1720, 900, 1, t, { bow: 'N', aN: [0.1, 0.18], bowAng: 0.1, gaze: [0.6, -0.15], brow: 0.3 + 0.2 * q }); });
    dim(ctx, 0.08);
    post.ui = c => cards(c, sh, u, TL.short ? [-1, -1] : [0.15, 0.45]);
  },
  // 2 — the popular story: Arjuna draws the spiral for Subhadra at night; at "she fell asleep" her eyes close and the drawing stops halfway
  2(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), sl = ease(u, st[1], st[1] + 1.4), k = clamp((u - 1.0) / (st[1] - 0.6)) * 0.55;
    const cam = { z: lerp(1.02, 1.07, p), x: 20 * sl, y: 50 }; post.ownCam = true;
    pal(ctx, cam, t, c => {
      spiralGlyph(c, 560, 760, 210, k, t, { ghost: 0.35 * sl });
      fig(c, 'arjuna', { sit: 1, speak: u < st[1] + 0.4, aN: [0.34, -0.22], handN: 'point', aF: [0.14, 0.12], gaze: [0.4, -0.5], smile: 0.3 }, 300, 1560, 760, 1, K_LAMP);
      glow(c, 790, 1260, 90, '#ffe8b0', 0.25 + 0.08 * Math.sin(t * 2));   // the child in the womb: a soft glow
      fig(c, 'subhadra', { sit: 1, eye: lerp(blink(t, 4), 0.02, sl), head: 0.12 * sl, lean: -0.04 * sl, gaze: [-0.3, -0.4 * (1 - sl)], smile: 0.3, aN: [0.08, 0.22], aF: [0.09, 0.24] }, 790, 1580, 760, -1, K_LAMP_L); });
    dim(ctx, 0.12, '#1a1030');
    post.ui = c => label(c, 'THE POPULAR STORY', 420, ease(u, 0.4, 0.9), C_IVORY, 52);
  },
  // 3 — the text: a boy learning archery from his father (1.213.65); the arrow flies on "from his father Arjuna"
  3(ctx, u, p, sh, t, post) {
    const fly = clamp((u - 3.4) / 0.5), drawn = ease(u, 1.2, 2.4) * (fly > 0 ? 0 : 1);
    const cam = { z: lerp(1.0, 1.06, p), x: 30 * p, y: 70 }; post.ownCam = true;
    set(ctx, BG.for, cam, t, c => {
      target(c, 900, 1240, 220, fly >= 1); if (fly > 0 && fly < 1) arrowTrail(c, 560, 1250, 880, 1245, fly, t);
      fig(c, 'arjuna', act([[0, 'stand', { smile: 0.45, gaze: [0.4, 0.3] }], [1.0, 'point', { gaze: [0.5, 0.2], smile: 0.4 }], [3.6, 'stand', { smile: 0.6, gaze: [0.4, 0.3] }], [4.4, 'bless', { gaze: [0.4, 0.3] }]], u), 270, 1660, 880, 1, K_FOR);
      fig(c, 'abhimanyu_boy', { bow: 'N', aN: [0.2, -0.02], aF: [lerp(0.2, 0.05, drawn), -0.05], handF: 'fist', bowAng: 0, gaze: [0.6, 0], brow: 0.3, eye: blink(t, 3), smile: fly >= 1 ? 0.6 : 0.1 }, 540, 1660, 560, 1, K_FOR); });
    dim(ctx, 0.05);
    post.ui = c => label(c, 'FROM HIS FATHER', 420, ease(u, 3.6, 4.0));
  },
  // 4 — Drona forms the spiral (7.33.12); then, in the camp, Yudhishthira: "none of us knows how to break it" (7.34.14-15)
  4(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), x = ease(u, st[1] - 0.3, st[1] + 0.3), form = ease(u, 0.3, st[1] - 0.2); post.ownCam = true;
    if (x < 1) war(ctx, { z: lerp(1.04, 1.1, p), y: 40 }, t, c => { vyuha(c, 640, 1060, 430, t, 0.15 + 0.85 * form, { s: 46, ring: 0.6 * form });
      fig(c, 'drona', act([[0, 'stand', { bow: 'B', gaze: [0.5, -0.1], brow: 0.4 }], [0.6, 'point', { bow: 'B', aN: [0.36, -0.2], gaze: [0.6, -0.2], brow: 0.5, speak: true }]], u), 250, 1700, 860, 1, K_WAR); });
    if (x > 0) { ctx.save(); ctx.globalAlpha = x; set(ctx, BG.dawn, { z: lerp(1.06, 1.1, p), y: 60 }, t, c => {
      fig(c, 'yudhishthira', { speak: u > st[1], gaze: [0.5, 0], brow: 0.7, smile: -0.2, aN: [0.3, -0.05], handN: 'palm', aF: [0.1, 0.2], eye: blink(t, 1) }, 330, 1660, 900, 1, K_DAWN_R);
      abhi(c, 790, 1680, 820, -1, t, { gaze: [0.5, 0], brow: 0.4, aN: [0.08, 0.2], bow: 'N', bowAng: 0.05 }, K_DAWN); }); ctx.restore(); }
    dim(ctx, 0.05);
    post.ui = c => { label(c, 'DRONACHARYA', 420, ease(u, 0.4, 0.8) * (1 - x)); label(c, '"NONE OF US CAN BREAK IT"', 420, ease(u, st[1] + 0.3, st[1] + 0.7), C_IVORY, 50); };
  },
  // 5 — Abhimanyu in his own words, hand on heart (7.34.19, band): "...but I can't get out" — the glyph shows the way in, never the way out
  5(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), cu = ease(u, 0.4, st[1]), out = ease(u, st[1], st[1] + 1.2);
    const cam = { z: lerp(1.08, 1.12, p) + 0.18 * cu, x: -20 * cu, y: 90 - 130 * cu }; post.ownCam = true;   // close-up while he speaks
    set(ctx, BG.dawn, cam, t, c => {
      spiralGlyph(c, 760, 640, 150, ease(u, 1.4, st[1] - 0.3), t, { ghost: 0.5 * out, flat: 0.7 });
      abhi(c, 450, 1700, 1000, 1, t, { speak: true, aN: [0.1, -0.05], handN: 'palm', aF: [0.08, 0.2], gaze: [0.4, lerp(-0.1, 0.3, out)], brow: 0.2 + 0.4 * out, smile: 0.25 * (1 - out) - 0.1 * out, head: 0.06 * out }, K_DAWN); });
    dim(ctx, 0.05);
    post.ui = c => label(c, 'IN, BUT NOT OUT', 420, out);
  },
  // 6 — half a lesson (7.34.22); Bhima ready to follow; then Jayadratha, Lord Shiva's boon, holds the Pandavas at the gate (7.41.6-18, band)
  6(ctx, u, p, sh, t, post) {
    const jay = 5.18, boon = 6.35, gate = 8.31, x = ease(u, jay - 0.3, jay + 0.4), hold = ease(u, gate - 0.2, gate + 0.8); post.ownCam = true;
    if (x < 1) war(ctx, { z: lerp(1.04, 1.1, p), y: 50 }, t, c => {
      vyuha(c, 760, 1050, 330, t, 1, { s: 40 });
      spiralGlyph(c, 520, 560, 130, 0.55, t, { ghost: 0.5 * (1 - ease(u, 3.0, 3.6)), flat: 0.7 });
      const up = ease(u, 3.4, 4.2);
      fig(c, 'bhima', { aN: [lerp(0.08, 0.18, up), lerp(0.2, -0.36, up)], handN: 'fist', aF: [0.1, 0.2], gaze: [0.6, -0.1], brow: 0.5, mouth: 0.2 * up, smile: 0.2, speak: false }, 330, 1700, 880, 1, K_WAR); });
    if (x > 0) { ctx.save(); ctx.globalAlpha = x; war(ctx, { z: lerp(1.08, 1.12, p) + 0.06 * hold, y: 60 }, t, c => {
      const b = ease(u, boon, boon + 1.0);
      if (b > 0) { glow(c, 760, 760, 360, '#b8d0ff', 0.3 * b); c.save(); c.globalAlpha = b * 0.8; heldItem(c, 'trishula', 760, 820, 900); c.restore(); }
      divineAura(c, 760, 1150, 520, t, 0.5 * b);
      fig(c, 'jayadratha', { aN: [lerp(0.1, 0.34, hold), lerp(0.2, -0.1, hold)], aF: [lerp(0.1, 0.3, hold), lerp(0.2, -0.05, hold)], handN: 'palm', handF: 'palm', gaze: [0.6, 0], brow: 0.5, smile: 0.2, lean: -0.02 }, 740, 1700, 900, -1, K_WAR_L);
      const back = 40 * hold;
      fig(c, 'yudhishthira', { gaze: [0.6, 0], brow: 0.7, smile: -0.2, lean: -0.08 * hold }, 300 - back, 1720, 760, 1, K_WAR);
      fig(c, 'bhima', { gaze: [0.6, 0], brow: 0.8, aN: [0.3, -0.1], handN: 'fist', lean: 0.1 - 0.16 * hold, mouth: 0.2 }, 170 - back, 1740, 820, 1, K_WAR); });
      ctx.restore(); }
    dim(ctx, 0.05);
    post.ui = c => { label(c, 'HALF A LESSON', 420, ease(u, 0.4, 0.9) * (1 - ease(u, 3.0, 3.4))); label(c, 'JAYADRATHA', 420, ease(u, jay + 0.2, jay + 0.6)); label(c, "LORD SHIVA'S BOON", 500, ease(u, boon, boon + 0.4), C_IVORY, 46); };
  },
  // 7 — the payoff: alone inside the ring, fighting
  7(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.04, 1.12, p), y: 40 }; post.ownCam = true;
    const shot = u % 1.6, k = clamp(shot / 0.4);
    war(ctx, cam, t, c => {
      const foe = (x, y, sc, face, i) => { const lunge = 0.5 + 0.5 * Math.sin(t * 2.2 + i * 1.7);
        fig(c, 'kaurava', { aN: [0.3, lerp(-0.05, -0.25, lunge)], handN: 'fist', aF: [0.12, 0.15], gaze: [0.6, 0], brow: 0.7, smile: -0.3, lean: 0.06 * lunge, eye: blink(t, i) }, x, y, sc, face, face > 0 ? K_WAR : K_WAR_L);
        stroke(c, x + face * sc * 0.18, y - sc * 0.62, x + face * sc * (0.5 + 0.08 * lunge), y - sc * (0.95 + 0.05 * lunge), sc * 0.012, '#3a2a1a'); dab(c, x + face * sc * (0.52 + 0.08 * lunge), y - sc * (0.97 + 0.05 * lunge), sc * 0.012, sc * 0.03, face * 0.9, '#e0dcd0'); };
      [[140, 1500, 520, 1], [930, 1500, 520, -1], [330, 1430, 420, 1], [770, 1430, 420, -1]].forEach(([x, y, sc, f], i) => foe(x, y, sc, f, i));   // the ring closing in behind
      abhi(c, 540, 1720, 820, 1, t, { bow: 'N', aN: [0.2, -0.05], aF: [shot < 0.3 ? 0.06 : 0.2, -0.05], handF: 'fist', gaze: [0.6, -0.1], brow: 0.6, smile: -0.1 });
      if (shot > 0.3) arrowTrail(c, 720, 1080, 1100, 1000, clamp((shot - 0.3) / 0.4), t);
      sparks(c, 640, 1200, u, 3, 18, 0.6);
      foe(-20, 1900, 760, 1, 7); foe(1100, 1900, 760, -1, 8);   // two in front, at the frame's edges
    });
    dim(ctx, 0.06);
    post.ui = c => label(c, 'ALONE', 420, ease(u, 0.6, 1.0));
  },
  8(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
