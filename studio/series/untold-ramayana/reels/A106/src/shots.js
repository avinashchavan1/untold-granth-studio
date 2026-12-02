// ===== Reel A106 — "Rama Said No" — 11 shots, part 1 of 2 (CE Ayodhya 2.23-2.26); part 2 = A15 =====
// Coronation day: Rama comes home head bowed (2.23.5); "stay here" (2.23.34); Sita angry "out of love itself" (2.24.1), will walk ahead
// trampling kusha (2.24.5); Rama lists the forest's terrors (2.25); "your faults are virtues to me" (2.26.2); still no (2.26.20);
// "from love and pride" she reproaches him (2.27.2): "a woman in a man's form?" (2.27.3), then praise (2.27.4); "with you heaven,
// without you hell" (2.27.17); tears (2.27.21); Rama: "without knowing your whole heart... be my companion in dharma" (2.27.26, 30);
// she gives away her wealth (2.27.32). Rama, Sita: locked series looks (art/chars.js). Minor: a Brahmin receiving gifts (Claude's pick).
const SLOKA = {"lines": ["यदि त्वं प्रस्थितो दुर्गं वनमद्यैव राघव ।", "अग्रतस्ते गमिष्यामि मृद्नन्ती कुशकण्टकान् ॥"], "ref": "AYODHYA KANDA 2.24.5", "en": "“Raghava, if you set out today for the hard forest, I will go ahead of you, trampling the kusha thorns.”"};

Object.assign(CH, {
  gifted: { kind: 'monk', sage: true, skin: '#b07e5a', skinSh: '#6e4a40', cloth: '#efe2c4', clothSh: '#b0a088', hair: '#d8d0c4' },   // an elder Brahmin receiving Sita's gifts (minor)
});

function buildScenes() { BG.pal = buildPalace(); BG.forest = buildForest(); BG.dawn = buildDawn(); BG.ms = buildManuscript(); }
const L_LAMP15 = { rim: '#ffc878', rimA: 0.9, dir: 1, tint: '#3a1830', tintA: 0.14 };
const L_COLD15 = { rim: '#c8d0ff', rimA: 0.7, dir: -1, tint: '#141a3a', tintA: 0.3 };
const L_WARM15 = { rim: '#ffe0a0', rimA: 1.0, dir: 1, tint: '#5a3010', tintA: 0.06 };
const L_DAWN15 = { rim: '#ffd8a0', rimA: 0.9, dir: 1, tint: '#4a2a3a', tintA: 0.1 };
const PF = PAL_FLOOR, RS = 640, SS = 560;
const dim = (ctx, a = 0.3) => { ctx.fillStyle = rgba('#05061a', a); ctx.fillRect(0, 0, W, H); };
const label = (c, s, y, q, col = C_GOLD, size = 110) => { if (q > 0) textFit(c, s, 540, y + (1 - q) * 18, { size, weight: 900, color: col, ls: 8, alpha: q, stroke: 10, shadow: 32 }, 980); };
const sub = (c, s, y, q, col = C_IVORY) => { if (q > 0) text(c, s, 540, y, { size: 40, font: 'Montserrat', weight: 800, color: col, ls: 5, alpha: q, stroke: 6, shadow: 20 }); };
const cards = (c, sh, u, st, y0 = 470, gap = 124, size = 104) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const rama = (c, pose, x, s = RS, face = 1, light = L_LAMP15) => drawFigure(c, CH.rama, P(Object.assign({ eye: 1, gaze: [0.4, 0] }, pose)), { x, y: PF, s, face }, light);
const sita = (c, pose, x, s = SS, face = -1, light = L_LAMP15) => drawFigure(c, CH.sita, P(Object.assign({ eye: 1, gaze: [-0.4, 0] }, pose)), { x, y: PF - 8, s, face }, light);
const pal = (ctx, cam, t, mid, fest = 0) => { const bg = BG.pal; palace(ctx, bg, cam, t, c => { if (fest > 0) petals(c, t, 15, 22, fest); mid(c); }); drawLayer(ctx, cam, bg.fg); };
const fwd = (c, x, y, s, t) => { for (let i = 0; i < 3; i++) { const k = (t * 0.8 + i / 3) % 1; c.save(); c.globalAlpha = 0.5 * (1 - k); c.strokeStyle = '#ffd890'; c.lineWidth = 6; c.beginPath(); c.arc(x, y, s * (0.3 + k), -0.6, 0.6); c.stroke(); c.restore(); } };

const SHOTS = {
  // 1 — hook: everyone knows Sita insisted; in Valmiki Rama refused her three times. Three "NO" beats over Rama turning away
  1(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 3), cam = { z: lerp(1.28, 1.36, p), x: 0, y: 240 }, no = ease(u, st[1] - 0.2, st[1] + 0.6);
    pal(ctx, cam, t, c => {
      rama(c, { head: 0.06 * no, brow: 0.4, eye: blink(t, 4), smile: -0.05, gaze: [lerp(0.5, -0.3, no), 0.2] }, 380);
      sita(c, { aN: [0.2, 0.06], handN: 'palm', aF: [0.08, 0.1], brow: lerp(-0.2, 0.5, no), eye: blink(t, 3), smile: lerp(0.15, -0.15, no), gaze: [-0.5, 0] }, 720);
    });
    dim(ctx, 0.3);
    post.flash = 0.25 * ease(u, st[1] + 0.4, st[1] + 0.6) * (1 - ease(u, st[1] + 0.6, st[1] + 1.2)); post.flashCol = '#fff0c0';
    post.ui = c => cards(c, sh, u, [0.15, st[1] + 0.5], 440, 124, 108);
  },
  2(ctx, u, p, sh, t, post) { slokaSource(ctx, u, p, sh, t, post, SLOKA); },
  3(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), cam = { z: lerp(1.12, 1.22, p), x: 0, y: 180 }, bow = ease(u, st[1] - 0.3, st[1] + 0.8);
    pal(ctx, cam, t, c => {
      drawFigure(c, CH.rama, walkPose(u * 3.2, 0.26, { head: lerp(0, 0.16, bow), brow: 0.5 * bow, smile: lerp(0.1, -0.1, bow), eye: blink(t, 4) * lerp(1, 0.75, bow), gaze: [0.4, lerp(0, 0.5, bow)] }), { x: lerp(160, 480, p), y: PF, s: RS, face: 1 }, L_LAMP15);
    }, 1);
    dim(ctx, 0.15);
    post.ui = c => { label(c, 'CORONATION DAY', 440, ease(u, 0.2, 0.6) * (1 - ease(u, st[1], st[1] + 0.4)), C_GOLD, 96); sub(c, 'AYODHYA KANDA · 2.23', 520, ease(u, 0.4, 0.8) * (1 - ease(u, st[1], st[1] + 0.4))); };
  },
  4(ctx, u, p, sh, t, post) {
    const m = mouthEnv(sh, u), cam = { z: lerp(1.32, 1.4, p), x: 60, y: 280 }, tr = Math.sin(t * 22) * 0.006;
    pal(ctx, cam, t, c => {
      rama(c, { head: 0.14, brow: 0.5, smile: -0.1, eye: blink(t, 4) * 0.8, gaze: [0.4, 0.4] }, 400);
      sita(c, { aN: [0.2, 0.06], handN: 'palm', aF: [0.08, 0.1], head: -0.02 + tr, brow: 0.6, eye: blink(t, 3) * 1.05, smile: -0.15, mouth: m * 0.8, gaze: [-0.5, 0] }, 700);
    });
    dim(ctx, 0.12);
  },
  5(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), m = mouthEnv(sh, u), cam = { z: lerp(1.3, 1.36, p), x: -60, y: 280 }, hit = ease(u, st[0] + 0.6, st[0] + 1.6);
    pal(ctx, cam, t, c => {
      rama(c, { aN: [0.2, 0.1], handN: 'palm', brow: 0.35, smile: 0, eye: blink(t, 4), mouth: m * 0.8, gaze: [0.5, 0] }, 400);
      sita(c, { head: 0.06 * hit, brow: 0.6 * hit, eye: blink(t, 3) * lerp(1, 1.15, hit), smile: -0.2 * hit, tear: 0.6 * ease(u, st[1], st[1] + 1.5), gaze: [-0.5, 0] }, 700);
    });
    dim(ctx, 0.15);
    post.ui = c => sub(c, '14 YEARS · 2.23.22', 440, ease(u, st[0] + 1.0, st[0] + 1.4) * (1 - ease(u, st[1], st[1] + 0.4)), C_GOLD);
  },
  6(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), cam = { z: lerp(1.4, 1.5, p), x: 160, y: 300 }, love = ease(u, st[1] - 0.2, st[1] + 0.8);
    pal(ctx, cam, t, c => {
      glow(c, 700, PF - 340, 420, '#ff9a70', 0.22 * love);
      sita(c, { head: -0.04, brow: -0.5, eye: blink(t, 3) * 1.05, smile: lerp(-0.25, 0.05, love), gaze: [-0.5, 0] }, 700);
    });
    dim(ctx, 0.2);
    post.ui = c => { label(c, 'ANGRY', 440, ease(u, 0.2, 0.6), '#ff9a70', 112); label(c, 'OUT OF LOVE', 560, love, C_GOLD, 96); sub(c, 'AYODHYA 2.24.1', 640, love); };
  },
  7(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), m = mouthEnv(sh, u), cam = { z: lerp(1.28, 1.34, p), x: 0, y: 260 }, step = ease(u, st[1], st[1] + 1.2);
    pal(ctx, cam, t, c => {
      rama(c, { brow: 0.3, eye: blink(t, 4), smile: 0, gaze: [0.5, 0] }, 360);
      sita(c, { aN: [0.24, -0.02], handN: 'palm', aF: [0.06, 0.12], brow: -0.3, eye: blink(t, 3), smile: 0.05, mouth: m * 0.8, gaze: [-0.5, 0] }, lerp(720, 640, step));
    });
    dim(ctx, 0.12);
    post.ui = c => sub(c, 'AHEAD OF YOU · 2.24.5', 440, ease(u, st[1] + 0.4, st[1] + 0.8), C_GOLD);
  },
  8(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 3), bg = BG.forest, cam = { x: lerp(-40, 60, p), z: lerp(1.05, 1.12, p) }, a = st[1], b = st[2];
    drawLayer(ctx, cam, bg.back); drawLayer(ctx, cam, bg.l1); drawLayer(ctx, cam, bg.l2);
    withCam(ctx, cam, 0.6, c => mist(c, t, 5, 6, [-200, 1050, 1500, 240], '#8a6ab8', 0.25, 22));
    drawLayer(ctx, cam, bg.l3); drawLayer(ctx, cam, bg.fg);
    ctx.fillStyle = rgba('#05061a', 0.45 + 0.15 * ease(u, a, a + 1)); ctx.fillRect(0, 0, W, H);
    const W4 = ['LIONS', 'SNAKES', 'SCORPIONS', 'THORNS'], span = Math.max(2.4, b - a - 0.4);
    post.ui = c => {
      label(c, 'RAMA SAID NO', 420, ease(u, 0.2, 0.6) * (1 - ease(u, a - 0.2, a + 0.2)), C_IVORY, 96);
      W4.forEach((w, i) => { const at = a + 0.3 + i * span / 4, q = ease(u, at, at + 0.3); label(c, w, 420 + i * 120, q, i % 2 ? C_IVORY : '#ff9a70', 96); });
      sub(c, 'AYODHYA 2.25.6–13', 920, ease(u, a + 0.6, a + 1.0));
      label(c, 'WAS SITA AFRAID?', 1060, ease(u, b - 0.1, b + 0.3), C_GOLD, 84);
    };
  },
  9(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), m = mouthEnv(sh, u), cam = { z: lerp(1.32, 1.38, p), x: 80, y: 280 };
    pal(ctx, cam, t, c => {
      rama(c, { brow: 0.35, eye: blink(t, 4), smile: 0, gaze: [0.5, 0] }, 380);
      sita(c, { aN: [0.2, 0.06], handN: 'palm', aF: [0.08, 0.1], head: -0.06, brow: -0.2, eye: blink(t, 3), smile: 0.25, mouth: m * 0.8, gaze: [-0.5, -0.05] }, 700);
    });
    dim(ctx, 0.12);
    post.ui = c => { sub(c, 'FAULTS = VIRTUES · 2.26.2', 440, ease(u, 0.6, 1.0) * (1 - ease(u, st[1], st[1] + 0.4)), C_GOLD); sub(c, 'FORETOLD · 2.26.6', 440, ease(u, st[1] + 0.4, st[1] + 0.8), C_GOLD); };
  },
  // 10 — still no, a third time (2.26.20); what she said next is in part 2
  10(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 3), cam = { z: lerp(1.25, 1.4, p), x: 40, y: 260 }, rise = ease(u, st[1], st[1] + 1.2);
    pal(ctx, cam, t, c => {
      rama(c, { head: 0.1, brow: 0.45, eye: blink(t, 4), smile: -0.05, gaze: [lerp(0.5, -0.2, ease(u, 0.2, 1.2)), 0.3] }, 380);
      glow(c, 700, PF - 360, 460, '#ff8a50', 0.25 * rise);
      sita(c, { head: -0.04 * rise, brow: lerp(0.5, -0.5, rise), eye: blink(t, 3) * lerp(1, 1.08, rise), smile: lerp(-0.1, -0.2, rise), gaze: [-0.6, 0] }, 700);
    });
    dim(ctx, 0.3);
    post.ui = c => { label(c, 'NO. A THIRD TIME.', 440, ease(u, 0.3, 0.7) * (1 - ease(u, st[1] - 0.2, st[1] + 0.2)), C_IVORY, 88); sub(c, 'AYODHYA 2.26.20', 520, ease(u, 0.6, 1.0) * (1 - ease(u, st[1] - 0.2, st[1] + 0.2))); cards(c, sh, u, [st[2], st[2] + 0.5], 440, 124, 100); };
  },
  11(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
