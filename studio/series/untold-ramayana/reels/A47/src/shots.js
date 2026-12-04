// ===== Reel A47 — "Hanuman Ji's Worst Fear in Burning Lanka" — SHORT40, 8 shots (CE Sundara 5.53; vulgate 5.55) =====
// 5.53.1-2 fear and self-reproach; 4-7 "if Lanka burned, Janaki burned; I ruined my master's mission"; 8-9 thinks of giving up life (one line, never shown);
// 17-23 the turn: "the fire did not burn my tail: how will it burn the noble lady?" (22); 24-26 the Charanas: Janaki not burned; 28 sees her again.
// Locked looks: hanuman, sita (series.json → character_looks). Sets: a burning Lanka skyline (drawn here) + the forest at night as the Ashoka grove.

function buildScenes() { BG.forest = buildForest(); }
const ROOF = 1500;                       // the rooftop Hanuman ji stands on (foreground ledge)
const A47_FIRE = { rim: '#ffb060', rimA: 1.0, dir: 1, tint: '#4a140a', tintA: 0.22 };
const A47_GROVE = { rim: '#c8d8ff', rimA: 0.8, dir: -1, tint: '#0e1236', tintA: 0.3 };
const A47_DAWN = { rim: '#ffe0b0', rimA: 0.9, dir: 1, tint: '#3a2a40', tintA: 0.1 };
const dim = (ctx, a = 0.3, col = '#05061a') => { ctx.fillStyle = rgba(col, a); ctx.fillRect(0, 0, W, H); };
const cards = (c, sh, u, st, y0 = 400, gap = 124, size = 108) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const hanu = (c, pose, x, y, s, face, light) => drawFigure(c, CH.hanuman, P(Object.assign({ eye: 1 }, pose)), { x, y, s, face }, light);

// Lanka at night, burning: a sky lit red from below, golden towers and domes in three rows, fire along the roofs (burn 0..1)
function lankaCity(ctx, cam, t, burn = 1, smoke = 0.6) {
  withCam(ctx, cam, 0.1, c => { const g = c.createLinearGradient(0, -M, 0, H + M); g.addColorStop(0, '#07061a'); g.addColorStop(0.45, mix('#1a0e2a', '#5a1a10', burn)); g.addColorStop(0.8, mix('#2a1420', '#c8481a', burn)); g.addColorStop(1, '#1a0a0a'); c.fillStyle = g; c.fillRect(-M, -M, W + 2 * M, H + 2 * M);
    for (let i = 0; i < 70; i++) dab(c, hash(i * 5.1) * W, hash(i * 2.3) * 500, 2, 2, 0, '#fff4d8', 0.4 * (1 - burn * 0.7)); });
  [[0.3, 760, 0.55, '#3a2418'], [0.55, 900, 0.8, '#4a2c18'], [0.8, 1080, 1.0, '#5a341a']].forEach(([depth, base, sc, col], row) => withCam(ctx, cam, depth, c => {
    for (let i = 0; i < 9; i++) {
      const x = -120 + i * 170 + (row % 2) * 80 + hash(i + row * 9) * 40, w = (90 + hash(i * 3 + row) * 70) * sc, h = (220 + hash(i * 7 + row) * 360) * sc;
      c.fillStyle = col; c.fillRect(x - w / 2, base - h, w, h + 200);
      c.fillStyle = mix(col, '#c8962a', 0.5); c.beginPath(); c.ellipse(x, base - h, w * 0.55, w * 0.42, 0, Math.PI, 0); c.fill();   // dome
      stroke(c, x, base - h - w * 0.42, x, base - h - w * 0.8, 4 * sc, '#e6b450', 0.9);                                                // spire
      for (let k = 0; k < 4; k++) dab(c, x - w * 0.2 + (k % 2) * w * 0.4, base - h * (0.3 + 0.18 * Math.floor(k / 2)), 7 * sc, 10 * sc, 0, '#ffb040', 0.5 + 0.4 * burn);   // lit windows
      if (burn > 0.05 && hash(i * 11 + row) < 0.85) fire(c, x, base - h * (0.4 + 0.6 * hash(i + 4 * row)), w * 0.6, (120 + 160 * hash(i * 13 + row)) * sc * burn, t * (1 + row * 0.2), i + row * 10, 3, burn);
    }
  }));
  if (smoke > 0) withCam(ctx, cam, 0.5, c => { for (let i = 0; i < 16; i++) { const x = hash(i * 9.7) * W, y = 300 + hash(i * 4.1) * 500 - (t * 30 + i * 40) % 500; glow(c, x, y, 180 + hash(i) * 120, '#2a1a1a', 0.35 * smoke); } });
  withCam(ctx, cam, 1.1, c => { c.fillStyle = '#1a0e0a'; c.fillRect(-M, ROOF, W + 2 * M, H); stroke(c, -M, ROOF, W + M, ROOF, 10, '#6a3a1a', 1); for (let i = 0; i < 12; i++) stroke(c, -M + i * 110, ROOF + 4, -M + i * 110 + 60, ROOF + 4, 8, '#c8962a', 0.6); });   // our ledge
  withCam(ctx, cam, 1.0, c => { for (let i = 0; i < 40; i++) { const x = hash(i * 1.7) * W, y = H - ((t * (60 + hash(i) * 80) + i * 97) % (H + 200)); dab(c, x, y, 3, 3, 0, '#ffb040', 0.7 * burn); } });   // embers
}
// the tail's tip, still burning (but not burning him)
function tailFlame(c, f, s, face, t, a = 1) { const x = f.hip[0] - face * s * 0.34, y = f.hip[1] - s * 0.26; fire(c, x, y, s * 0.06, s * 0.12, t, 7, 2, a); }
// the Ashoka grove at night: the forest, a moonlit clearing
function grove(ctx, cam, t, mid) { const bg = BG.forest; drawLayer(ctx, cam, bg.layers[0]); bg.layers.slice(1, -1).forEach(l => drawLayer(ctx, cam, l)); withCam(ctx, cam, 0.9, mid); drawLayer(ctx, cam, bg.layers[bg.layers.length - 1]); }

const SHOTS = {
  // 1 — hook: Hanuman ji on a rooftop, Lanka burning behind; his face turns to fear; the card from frame 1
  1(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), cam = { z: lerp(1.12, 1.2, p), y: 160 }, fear = ease(u, st[1] - 0.3, st[1] + 0.6);
    lankaCity(ctx, cam, t, 1, 0.6);
    withCam(ctx, cam, 1.1, c => { const f = hanu(c, { gaze: [lerp(0.5, -0.2, fear), -0.1], brow: lerp(0.1, -0.5, fear), eye: lerp(1, 1.25, fear) * blink(t, 3), smile: lerp(0.3, -0.35, fear), mouth: 0.25 * fear, aN: [0.1, 0.12], aF: [0.12, 0.1], tail: Math.sin(t * 2) }, 600, ROOF + 60, 620, -1, A47_FIRE); tailFlame(c, f, 620, -1, t); });
    dim(ctx, 0.2);
    post.ui = c => cards(c, sh, u, TL.short ? [-1, -1] : [0.15, 0.45], 250, 120, 104);
  },
  // 2 — what we remember: the great victory (a proud Hanuman ji before the blaze)
  2(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.0, 1.08, p), y: 80 };
    lankaCity(ctx, cam, t, 1, 0.3);
    withCam(ctx, cam, 1.1, c => { const f = hanu(c, { lean: -0.05, head: -0.08, gaze: [0.3, -0.4], brow: 0.2, smile: 0.7, aN: [0.5, -0.35], aF: [0.1, 0.15], handN: 'fist', tail: Math.sin(t * 3) * 1.4, eye: blink(t, 4) }, 520, ROOF, 700, 1, A47_FIRE); tailFlame(c, f, 700, 1, t); });
    dim(ctx, 0.1);
  },
  // 3 — but Valmiki: seeing it burn, fear (band 5.53.2)
  3(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.25, 1.35, p), x: -40, y: 260 }, k = ease(u, 0.3, 1.8);
    lankaCity(ctx, cam, t, 1, 0.8);
    withCam(ctx, cam, 1.1, c => hanu(c, { gaze: [0.6, 0.05], brow: lerp(0.1, -0.6, k), eye: lerp(1, 1.3, k) * blink(t, 3), smile: lerp(0.2, -0.4, k), mouth: 0.2 * k, aN: [0.18, 0.02], aF: [0.16, 0.06], handN: 'palm', head: 0.04 * k, tail: Math.sin(t * 1.5) * 0.4 }, 400, ROOF, 780, 1, A47_FIRE));
    dim(ctx, 0.18);
  },
  // 4 — "if Lanka burned, she burned too": he stares toward the grove, smoke rising over it (band 5.53.4)
  4(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), cam = { z: lerp(1.15, 1.22, p), x: 30, y: 200 }, k = ease(u, st[1] - 0.3, st[1] + 0.6);
    lankaCity(ctx, cam, t, 1, 1.0);
    withCam(ctx, cam, 0.55, c => { for (let i = 0; i < 4; i++) glow(c, 820 + i * 30, 760 - i * 90 - (t * 20) % 60, 200, '#1a1212', 0.6); });   // smoke over the grove
    withCam(ctx, cam, 1.1, c => hanu(c, { gaze: [0.7, -0.15], brow: lerp(-0.4, -0.8, k), eye: blink(t, 3) * 1.2, smile: -0.5, mouth: 0.15, aN: [lerp(0.1, 0.3, k), lerp(0.12, -0.2, k)], aF: [lerp(0.12, 0.28, k), lerp(0.1, -0.18, k)], handN: 'palm', handF: 'palm', head: lerp(0, 0.1, k), tail: 0 }, 360, ROOF, 760, 1, A47_FIRE));
    dim(ctx, 0.22);
  },
  // 5 — grief: he sinks down on the ledge, head bowed (the thought of giving up his life is only spoken, never shown)
  5(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.2, 1.28, p), y: 240 }, k = ease(u, 0.2, 1.4);
    lankaCity(ctx, cam, t, 0.8, 1.0);
    withCam(ctx, cam, 1.1, c => hanu(c, { sit: k, head: lerp(0.05, 0.22, k), gaze: [0.1, 0.5], brow: -0.7, eye: 0.5, smile: -0.5, aN: [0.08, 0.3], aF: [0.06, 0.32], tail: 0 }, 540, ROOF - 110, 720, 1, A47_FIRE));
    dim(ctx, 0.38, '#0a0410');
  },
  // 6 — the turn: his tail still burns, and does not burn him (band 5.53.22)
  6(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), cam = { z: lerp(1.2, 1.3, p), x: -20, y: 220 }, up = ease(u, 0.2, 1.0), joy = ease(u, st[1] + 0.6, st[1] + 2.0);
    lankaCity(ctx, cam, t, 0.7, 0.6);
    withCam(ctx, cam, 1.1, c => { glow(c, 380, ROOF - 500, 380, '#ffd890', 0.25 * up);
      const f = hanu(c, { sit: lerp(1, 0.3, up), head: lerp(0.2, -0.05, up), gaze: [lerp(0.1, -0.7, up), lerp(0.5, -0.1, up)], brow: lerp(-0.6, 0.3, joy), eye: lerp(0.6, 1.3, up) * blink(t, 4), smile: lerp(-0.4, 0.6, joy), aN: [0.1, 0.12], aF: [0.12, 0.1], tail: 0.8 + Math.sin(t * 2) * 0.3 }, 440, ROOF, 760, 1, A47_FIRE);
      tailFlame(c, f, 760, 1, t, 1); });
    dim(ctx, 0.15);
  },
  // 7 — the Ashoka grove at dawn light: Mata Sita, safe; Hanuman ji bows with joined palms; peace
  7(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), cam = { z: lerp(1.1, 1.16, p), y: 160 }, bow = ease(u, st[1] - 0.2, st[1] + 0.8);
    grove(ctx, cam, t, c => {
      glow(c, 640, 1000, 520, '#ffe0b0', 0.3);
      drawFigure(c, CH.sita, P({ sit: 1, eye: blink(t, 4), smile: lerp(0.3, 0.6, bow), gaze: [-0.5, 0.05], aN: [0.1, 0.2], aF: [0.08, 0.22] }), { x: 700, y: 1500, s: 640, face: -1 }, A47_DAWN);
      hanu(c, { lean: 0.12 * bow, head: 0.12 * bow, gaze: [0.5, 0.1], brow: -0.1, eye: blink(t + 1, 4), smile: lerp(0.3, 0.8, bow), aN: [0.32, -0.02], aF: [0.3, 0.0], handN: 'palm', handF: 'palm', tail: Math.sin(t * 2) * 0.6 }, 240, 1520, 660, 1, A47_DAWN);
      petals(c, t, 11, 22, ease(u, 0.4, 1.4));
    });
    dim(ctx, 0.08);
  },
  8(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
