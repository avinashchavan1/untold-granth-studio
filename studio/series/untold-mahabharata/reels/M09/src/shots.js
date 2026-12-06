// ===== Reel M09 — "Arjuna Forgot the Gita" — SHORT40, 8 shots, painted (M05 look; was a Flow cut) =====
// MBh CE Ashvamedhika 14.16.1-4 (after the war, Arjuna and Lord Krishna in the assembly hall); 14.16.5-7 (Arjuna: I have forgotten, tell it again);
// 14.16.9-10 (Lord Krishna displeased: you did not hold it with faith); 14.16.11-12 (spoken united in yoga, cannot be told again the same);
// 14.16.12-13, 1.2.66 (he tells it as an old story: the Anugita). Looks: krishna, arjuna = owner's picks.
function buildScenes() { BG.pal = buildPalace(); BG.dawn = buildDawn(); }
const K_LAMP = { rim: '#ffc878', rimA: 0.9, dir: 1, tint: '#3a1830', tintA: 0.18 };
const K_LAMP_L = { rim: '#ffc878', rimA: 0.9, dir: -1, tint: '#3a1830', tintA: 0.18 };
const K_DAWN = { rim: '#ffd0a0', rimA: 0.9, dir: -1, tint: '#4a2a3a', tintA: 0.12 };
const K_DAWN_R = { rim: '#ffd0a0', rimA: 0.9, dir: 1, tint: '#4a2a3a', tintA: 0.12 };
const dim = (ctx, a = 0.3, col = '#05061a') => { ctx.fillStyle = rgba(col, a); ctx.fillRect(0, 0, W, H); };
const cards = (c, sh, u, st, y0 = 250, gap = 120, size = 100) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const label = (c, s, y, q, col = C_GOLD, size = 64) => { if (q > 0) textFit(c, s, 540, y + (1 - q) * 14, { size, weight: 900, color: col, ls: 5, alpha: q, stroke: 8, shadow: 24 }, 900); };
const fig = (c, key, pose, x, y, s, face, light) => drawFigure(c, CH[key], P(Object.assign({ eye: 1 }, pose)), { x, y, s, face }, light);
const set = (ctx, bg, cam, t, mid) => { bg.layers.forEach(L => { if (L !== bg.fg) drawLayer(ctx, cam, L); }); if (mid) withCam(ctx, cam, 0.6, mid); drawLayer(ctx, cam, bg.fg); };
const pal = (ctx, cam, t, mid) => { palace(ctx, BG.pal, cam, t, mid); drawLayer(ctx, cam, BG.pal.fg); };
const krishna = (c, x, y, s, face, t, pose = {}, light = K_LAMP_L) => { const f = fig(c, 'krishna', Object.assign({ smile: 0.3, eye: blink(t, 4) }, pose), x, y, s, face, light); peacockFeather(c, f.HC, s, t); return f; };
const arjuna = (c, x, y, s, face, t, pose = {}, light = K_LAMP) => fig(c, 'arjuna', Object.assign({ eye: blink(t, 2) }, pose), x, y, s, face, light);
const FORGOT = { aN: [0.11, -0.1], handN: 'palm', head: 0.12, brow: 0.7, smile: -0.25, gaze: [0.2, 0.5], eye: 0.6 };   // hand at the brow, eyes down
// wisdom as light: golden motes streaming from (x0,y0) into (x1,y1); a = strength
function wisdom(c, x0, y0, x1, y1, t, a = 1) {
  c.save(); c.globalCompositeOperation = 'lighter';
  for (let i = 0; i < 26; i++) { const k = (t * 0.45 + i / 26) % 1, x = lerp(x0, x1, k) + Math.sin(k * 9 + i) * 26 * (1 - k), y = lerp(y0, y1, k) - Math.sin(k * Math.PI) * 120;
    dab(c, x, y, 7, 7, 0, i % 3 ? '#ffd27a' : '#fff4d0', 0.75 * a * Math.sin(k * Math.PI)); }
  c.restore();
}
// a palm-leaf manuscript bundle (the old story), glowing
function palmLeaf(c, x, y, s, t, a = 1) {
  c.save(); c.globalAlpha = a; glow(c, x, y, s * 1.4, '#ffe0a0', 0.35 + 0.08 * Math.sin(t * 2));
  for (let i = 0; i < 5; i++) blob(c, [[x - s, y - s * 0.16 + i * s * 0.07], [x + s, y - s * 0.18 + i * s * 0.07], [x + s, y - s * 0.1 + i * s * 0.07], [x - s, y - s * 0.08 + i * s * 0.07]], i % 2 ? '#d8b878' : '#e8cc90', 1, 0.1);
  for (let k = 0; k < 7; k++) stroke(c, x - s * 0.8 + k * s * 0.08, y - s * 0.12, x - s * 0.5 + k * s * 0.18, y - s * 0.12, 3, '#5a3a1a', 0.6);
  stroke(c, x - s * 0.55, y - s * 0.22, x - s * 0.55, y + s * 0.26, 5, '#b8261e'); stroke(c, x + s * 0.55, y - s * 0.22, x + s * 0.55, y + s * 0.26, 5, '#b8261e');
  c.restore();
}

const SHOTS = {
  // 1 — hook: Arjuna, hand at his brow (forgotten); Lord Krishna turns, not pleased. Card from frame 1; the 2nd line pushes in on Lord Krishna.
  1(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), q = ease(u, st[1] - 0.2, st[1] + 1.2);
    const cam = { z: lerp(1.04, 1.08, p) + 0.1 * q, x: 70 * q, y: 50 - 60 * q }; post.ownCam = true;
    pal(ctx, cam, t, c => {
      arjuna(c, 320, 1700, 860, 1, t, FORGOT);
      krishna(c, 780, 1690, 880, -1, t, { gaze: [lerp(-0.4, 0.3, q), 0], brow: 0.2 + 0.5 * q, smile: 0.3 - 0.45 * q, aN: [0.08, 0.2], aF: [0.1, 0.22] }); });
    dim(ctx, 0.08);
    post.ui = c => cards(c, sh, u, TL.short ? [-1, -1] : [0.15, 0.45]);
  },
  // 2 — what we believe: on the chariot, the Gita's wisdom flowed into Arjuna for ever
  2(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.04, 1.1, p), y: 60 }; post.ownCam = true;
    set(ctx, BG.dawn, cam, t, c => {
      chariot(c, 520, 1700, 420, 1, '#b08a3a', '#e6b450');
      krishna(c, 700, 1480, 720, -1, t, { sit: 1, speak: true, aN: [0.3, -0.2], handN: 'palm', gaze: [0.5, -0.1], smile: 0.4 }, K_DAWN);
      const f = arjuna(c, 340, 1500, 760, 1, t, { aN: [0.1, 0.12], aF: [0.11, 0.12], handN: 'namaste', handF: 'namaste', gaze: [0.5, -0.1], smile: 0.3, eye: 0.85 }, K_DAWN_R);
      wisdom(c, 640, 1000, f.HC[0], f.HC[1], t, ease(u, 0.6, 1.6)); glow(c, f.HC[0], f.HC[1], 140, '#ffe8a0', 0.2 * ease(u, 2.0, 3.4)); });
    dim(ctx, 0.08);
    post.ui = c => label(c, 'WHAT WE BELIEVE', 420, ease(u, 0.3, 0.8), C_IVORY, 52);
  },
  // 3 — after the war, one day: the two walk together in the palace hall (14.16.1-4)
  3(ctx, u, p, sh, t, post) {
    const stop = 3.6, w = 1 - sm(clamp((u - stop + 0.5) / 0.5)), dx = 160 * sm(clamp(u / stop));
    const cam = { z: lerp(1.02, 1.08, p), x: 40 * p, y: 60 }; post.ownCam = true;
    pal(ctx, cam, t, c => {
      krishna(c, 560 + dx, 1690, 820, 1, t, u < stop ? walkPose(u * 5.8, 0.34 * w, { smile: 0.5, gaze: [-0.3, 0] }) : { smile: 0.55, gaze: [-0.5, 0], aN: [0.08, 0.2], aF: [0.1, 0.2] }, K_LAMP);
      arjuna(c, 260 + dx, 1700, 840, 1, t, u < stop ? walkPose(u * 5.8 + 1.5, 0.34 * w, { smile: 0.4, gaze: [0.4, 0] }) : { smile: 0.4, gaze: [0.5, 0], speak: false }); });
    dim(ctx, 0.06);
    post.ui = c => label(c, 'AFTER THE WAR', 420, ease(u, 0.6, 1.1));
  },
  // 4 — Arjuna (14.16.5-7, band): "everything you told me in the war, I have forgotten. Tell it to me again."
  4(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), cu = ease(u, 0.3, 2.6), ask = ease(u, st[1] - 0.2, st[1] + 0.6);
    const cam = { z: lerp(1.06, 1.1, p) + 0.14 * cu, x: -80 * cu, y: 80 - 110 * cu }; post.ownCam = true;   // close on Arjuna while he speaks
    pal(ctx, cam, t, c => {
      krishna(c, 820, 1700, 860, -1, t, { gaze: [-0.5, 0], smile: 0.35 - 0.2 * ask, aN: [0.08, 0.2], aF: [0.1, 0.22] });
      arjuna(c, 380, 1700, 900, 1, t, Object.assign({ speak: true }, ask > 0.5 ? { aN: [0.1, 0.12], aF: [0.11, 0.12], handN: 'namaste', handF: 'namaste', lean: 0.1, brow: 0.5, gaze: [0.5, -0.1], smile: 0 } : FORGOT, { eye: blink(t, 2) * (ask > 0.5 ? 1 : 0.7) })); });
    dim(ctx, 0.05);
    post.ui = c => label(c, '"I HAVE FORGOTTEN"', 420, ease(u, 2.0, 2.5), C_IVORY, 54);
  },
  // 5 — Lord Krishna, deeply displeased (14.16.9-10, band): "you did not hold that wisdom with faith"
  5(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), q = ease(u, 0.2, 1.4), sp = ease(u, st[1], st[1] + 0.6);
    const cam = { z: lerp(1.08, 1.12, p) + 0.14 * q, x: 90 * q, y: 70 - 100 * q }; post.ownCam = true;   // close on Lord Krishna
    pal(ctx, cam, t, c => {
      arjuna(c, 260, 1720, 820, 1, t, { head: 0.14 * sp, gaze: [0.3, 0.5], brow: 0.6, smile: -0.2, eye: 0.6, aN: [0.1, 0.12], aF: [0.11, 0.12], handN: 'namaste', handF: 'namaste' });
      krishna(c, 720, 1700, 940, -1, t, { gaze: [-0.4, 0.1], brow: 0.6, smile: -0.15, speak: u > st[1], aN: sp > 0.5 ? [0.32, -0.1] : [0.08, 0.2], handN: sp > 0.5 ? 'palm' : 'relaxed', aF: [0.1, 0.22] }); });
    dim(ctx, 0.08, '#140820');
    post.ui = c => label(c, 'NOT HELD WITH FAITH', 420, ease(u, st[1] + 1.4, st[1] + 1.8), C_IVORY, 52);
  },
  // 6 — "I spoke it united in yoga" (light round him), "now I cannot say it again the same way" (the light settles)
  6(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), yoga = ease(u, 0.3, 1.4) * (1 - 0.7 * ease(u, st[1], st[1] + 1.4));
    const cam = { z: lerp(1.06, 1.12, p), x: 30, y: 60 }; post.ownCam = true; post.divine = 0.7 * yoga;
    pal(ctx, cam, t, c => {
      cosmos(c, 560, 900, 520, t, 0.8 * yoga); divineAura(c, 560, 1150, 620, t, yoga);
      krishna(c, 560, 1700, 960, 1, t, { eye: lerp(blink(t, 4), 0.25, yoga), smile: 0.35, gaze: [0, -0.2 * yoga], aN: [0.16, -0.06], handN: 'palm', aF: [0.1, 0.22], speak: true, head: 0.05 * Math.sin(Math.max(0, u - st[1]) * 3) * ease(u, st[1], st[1] + 0.5) * (1 - ease(u, st[1] + 2, st[1] + 2.5)) }); });
    dim(ctx, 0.05);
    post.ui = c => { label(c, 'UNITED IN YOGA', 420, ease(u, 1.0, 1.5) * (1 - ease(u, st[1] - 0.2, st[1] + 0.2))); label(c, 'NOT THE SAME AGAIN', 420, ease(u, st[1] + 0.8, st[1] + 1.2), C_IVORY, 52); };
  },
  // 7 — the same wisdom again, as an old story: the Anugita (14.16.12-13; named in 1.2.66)
  7(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), name = ease(u, st[1], st[1] + 0.6);
    const cam = { z: lerp(1.04, 1.1, p) + 0.06 * name, y: 60 - 40 * name }; post.ownCam = true;
    pal(ctx, cam, t, c => {
      palmLeaf(c, 540, 820, 150 + 20 * name, t, ease(u, 0.6, 1.6));
      krishna(c, 740, 1600, 780, -1, t, { sit: 1, speak: true, smile: 0.55, gaze: [-0.5, 0], aN: [0.3, -0.12], handN: 'palm', aF: [0.1, 0.22] });
      const f = arjuna(c, 330, 1620, 760, 1, t, { sit: 1, smile: 0.45, gaze: [0.5, -0.1], aN: [0.1, 0.12], aF: [0.11, 0.12], handN: 'namaste', handF: 'namaste' });
      wisdom(c, 620, 1040, f.HC[0], f.HC[1], t, ease(u, 1.0, 2.0)); });
    dim(ctx, 0.05);
    post.ui = c => label(c, 'THE ANUGITA', 420, name);
  },
  8(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
