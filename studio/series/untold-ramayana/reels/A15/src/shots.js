// ===== Reel A15 — "Sita's Words to Rama" — 12 shots, part 2 of 2 (CE Ayodhya 2.27; Ramcharitmanas Ayodhya doha 64); part 1 = A106 =====
// Coronation day: Rama comes home head bowed (2.23.5); "stay here" (2.23.34); Sita angry "out of love itself" (2.24.1), will walk ahead
// trampling kusha (2.24.5); Rama lists the forest's terrors (2.25); "your faults are virtues to me" (2.26.2); still no (2.26.20);
// "from love and pride" she reproaches him (2.27.2): "a woman in a man's form?" (2.27.3), then praise (2.27.4); "with you heaven,
// without you hell" (2.27.17); tears (2.27.21); Rama: "without knowing your whole heart... be my companion in dharma" (2.27.26, 30);
// she gives away her wealth (2.27.32). Rama, Sita: locked series looks (art/chars.js). Minor: a Brahmin receiving gifts (Claude's pick).
const SLOKA = {"lines": ["किं त्वामन्यत वैदेहः पिता मे मिथिलाधिपः ।", "राम जामातरं प्राप्य स्त्रियं पुरुषविग्रहम् ॥"], "ref": "AYODHYA KANDA 2.27.3", "en": "“Rama, what would my father, Videha's king, lord of Mithila, have thought, getting you as his son-in-law: a woman in a man's form?”"};
const VAL = { source: 'VALMIKI RAMAYANA', ref: 'AYODHYA KANDA 2.27.3 · CRITICAL EDITION', lines: SLOKA.lines,
  translit: 'kiṃ tvāmanyata vaidehaḥ pitā me mithilādhipaḥ, rāma jāmātaraṃ prāpya striyaṃ puruṣavigraham',
  en: '“Rama, what would my father, lord of Mithila, have thought, getting you as son-in-law: a woman in a man\'s form?”' };
const MANAS = { source: 'RAMCHARITMANAS', ref: 'AYODHYA KAND · DOHA 64 · TULSIDAS', lines: ['प्राननाथ करुनायतन सुंदर सुखद सुजान।', 'तुम्ह बिनु रघुकुल कुमुद बिधु सुरपुर नरक समान॥'],
  translit: 'prānanātha karunāyatana sundara sukhada sujāna, tumha binu raghukula kumuda bidhu surapura naraka samāna',
  en: '“Lord of my life, home of compassion, moon of the Raghu lotus: without you, the city of the gods is like hell.”' };

Object.assign(CH, {
  gifted: { kind: 'monk', sage: true, skin: '#b07e5a', skinSh: '#6e4a40', cloth: '#efe2c4', clothSh: '#b0a088', hair: '#d8d0c4' },   // an elder Brahmin receiving Sita's gifts (minor)
});

function buildScenes() { BG.pal = buildPalace(); BG.forest = buildForest(); BG.dawn = buildDawn(); BG.ms = buildManuscript(); }
const L_LAMP15 = { rim: '#ffc878', rimA: 0.9, dir: 1, tint: '#3a1830', tintA: 0.14 };
const L_COLD15 = { rim: '#c8d0ff', rimA: 0.7, dir: -1, tint: '#141a3a', tintA: 0.3 };
const L_WARM15 = { rim: '#ffe0a0', rimA: 1.0, dir: 1, tint: '#5a3010', tintA: 0.06 };
const MEMORY = { tint: '#c89a5a', tintA: 0.5, rim: '#ffe0a0', rimA: 0.7, dir: 1, shadow: 0.3 };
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
  1(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 3), m = mouthEnv(sh, u), turn = ease(u, st[1] - 0.2, st[1] + 0.6), cam = { z: lerp(1.3, 1.38, p), x: 0, y: 240 };
    pal(ctx, cam, t, c => {
      rama(c, { brow: 0.3, smile: 0, eye: blink(t, 4), gaze: [0.5, 0.1] }, 380);
      sita(c, turn < 0.5 ? { handN: 'namaste', handF: 'none', aN: [0.115, 0.1], aF: [0.115, 0.1], head: 0.08, brow: 0.4, eye: blink(t, 3), smile: -0.05, gaze: [-0.5, 0.3] }
                         : { aN: [0.24, -0.02], handN: 'palm', aF: [0.06, 0.12], head: -0.04, brow: -0.45, eye: blink(t, 3) * 1.05, smile: -0.2, mouth: m * 0.7, gaze: [-0.6, 0] }, 720);
    });
    ctx.fillStyle = rgba('#c89a5a', 0.16 * (1 - turn)); ctx.fillRect(0, 0, W, H); dim(ctx, 0.3);
    post.flash = 0.25 * ease(u, st[1], st[1] + 0.2) * (1 - ease(u, st[1] + 0.2, st[1] + 0.8)); post.flashCol = '#fff0c0';
    post.ui = c => cards(c, sh, u, TL.short ? [-0.4, -0.4] : [0.15, st[1]], 440, 124, 108);   // SHORT40: whole hook card from frame 1
  },
  2(ctx, u, p, sh, t, post) { slokaSource(ctx, u, p, sh, t, post, SLOKA); },
  // 3 — last time: Rama told her to stay; she answered every fear of the forest (A106; 2.23.34; 2.24-2.26). Memory gold
  3(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 3), cam = { z: lerp(1.22, 1.3, p), x: 0, y: 220 };
    pal(ctx, cam, t, c => {
      rama(c, { aN: [0.2, 0.1], handN: 'palm', brow: 0.35, eye: blink(t, 4), smile: 0, gaze: [0.5, 0] }, 380, RS, 1, MEMORY);
      sita(c, { aN: [0.2, 0.06], handN: st[2] < u ? 'palm' : 'relaxed', aF: [0.08, 0.1], brow: -0.2, eye: blink(t, 3), smile: 0.15, gaze: [-0.5, 0] }, 720, SS, -1, MEMORY);
    });
    ctx.fillStyle = rgba('#c89a5a', 0.18); ctx.fillRect(0, 0, W, H); dim(ctx, 0.2);
    post.ui = c => label(c, TL.short ? 'STAY HERE' : 'PART 1', 440, ease(u, 0.2, 0.6), C_GOLD, 96);
  },
  4(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), cam = { z: lerp(1.25, 1.45, p), x: 40, y: 260 }, rise = ease(u, st[1], st[1] + 1.2);
    pal(ctx, cam, t, c => {
      rama(c, { head: 0.1, brow: 0.45, eye: blink(t, 4), smile: -0.05, gaze: [lerp(0.5, -0.2, ease(u, 0.2, 1.2)), 0.3] }, 380);
      glow(c, 700, PF - 360, 460, '#ff8a50', 0.25 * rise);
      sita(c, { aN: [lerp(0.08, 0.26, rise), lerp(0.1, -0.04, rise)], handN: rise > 0.3 ? 'palm' : 'relaxed', aF: [0.06, 0.12], head: -0.05 * rise, brow: lerp(0.5, -0.6, rise), eye: blink(t, 3) * lerp(1, 1.1, rise), smile: lerp(-0.1, -0.25, rise), gaze: [-0.6, 0] }, 700);
    });
    dim(ctx, 0.28);
    post.flash = 0.3 * ease(u, st[1] + 0.5, st[1] + 0.7) * (1 - ease(u, st[1] + 0.7, st[1] + 1.3)); post.flashCol = '#ffd0a0';
    post.ui = c => { cards(c, sh, u, [st[1] + 0.6, st[1] + 1.4], 440, 124, 108); sub(c, 'AYODHYA 2.27.2', 700, ease(u, st[1] + 1.6, st[1] + 2.0)); };
  },
  5(ctx, u, p, sh, t, post) { const st = sentenceStarts(sh, 4); quoteCard(ctx, u, sh, t, post, Object.assign({ enAt: TL.short ? 0.4 : st[2] }, VAL)); },
  6(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 3), m = mouthEnv(sh, u), cam = { z: lerp(1.25, 1.32, p), x: 0, y: 240 }, sun = ease(u, st[2] - 0.2, st[2] + 1.2);
    pal(ctx, cam, t, c => {
      if (sun > 0) { sunDisc(c, 380, PF - 760, 120, t, sun); glow(c, 380, PF - 420, 520, '#ffd890', 0.3 * sun); }
      rama(c, { brow: lerp(0.4, 0, sun), eye: blink(t, 4), smile: lerp(0, 0.15, sun), gaze: [0.5, 0] }, 380, RS, 1, sun > 0.5 ? L_WARM15 : L_LAMP15);
      sita(c, { aN: [0.2, 0.06], handN: 'palm', aF: [0.08, 0.1], brow: lerp(-0.3, 0.2, sun), eye: blink(t, 3), smile: lerp(0, 0.4, sun), gaze: [-0.5, -0.05] }, 700);
    });
    dim(ctx, 0.2);
    post.ui = c => { cards(c, sh, u, [st[1], st[2]], 430, 124, 104); sub(c, 'AYODHYA 2.27.4', 690, ease(u, st[2] + 0.5, st[2] + 0.9)); };
  },
  7(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), m = mouthEnv(sh, u), cam = { z: lerp(1.5, 1.6, p), x: 160, y: 330 };
    pal(ctx, cam, t, c => {
      glow(c, 700, PF - 360, 420, '#ffd890', 0.2);
      sita(c, { aN: [0.16, 0.08], handN: 'palm', aF: [0.1, 0.1], head: 0.04, brow: 0.45, eye: blink(t, 3), smile: 0.1, mouth: m * 0.8, tear: ease(u, st[1], st[1] + 1.2), gaze: [-0.5, 0] }, 700);
    });
    dim(ctx, 0.2);
    post.ui = c => { label(c, 'HEAVEN', 420, ease(u, 0.4, 0.8), C_GOLD, 104); label(c, 'WITHOUT YOU: HELL', 540, ease(u, st[1], st[1] + 0.4), C_IVORY, 88); sub(c, 'AYODHYA 2.27.17', 620, ease(u, st[1] + 0.5, st[1] + 0.9)); };
  },
  8(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), cam = { z: lerp(1.35, 1.45, p), x: 40, y: 290 }, near = ease(u, 0.2, 1.6);
    pal(ctx, cam, t, c => {
      rama(c, { aN: [0.2, 0.16], aF: [0.18, 0.14], head: 0.06, brow: 0.5, eye: blink(t, 4) * 0.9, smile: 0, gaze: [0.5, 0.3] }, 470);
      sita(c, { aN: [0.22, 0.12], aF: [0.2, 0.14], head: 0.12, brow: 0.7, eye: 0.35, smile: -0.2, tear: 1, gaze: [-0.5, 0.4] }, lerp(720, 600, near));
    });
    dim(ctx, 0.25);
    post.ui = c => label(c, 'WHAT WILL RAMA SAY?', 440, ease(u, st[1], st[1] + 0.4), C_GOLD, 84);
  },
  9(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), m = mouthEnv(sh, u), cam = { z: lerp(1.3, 1.38, p), x: -40, y: 270 }, yes = ease(u, st[1] - 0.2, st[1] + 1.0);
    pal(ctx, cam, t, c => {
      glow(c, 540, PF - 380, 600, '#ffd890', 0.22 * yes);
      rama(c, { aN: [0.2, 0.1], handN: 'palm', brow: lerp(0.3, -0.1, yes), eye: blink(t, 4), smile: lerp(0.1, 0.5, yes), mouth: m * 0.8, gaze: [0.5, 0] }, 400, RS, 1, yes > 0.5 ? L_WARM15 : L_LAMP15);
      sita(c, { brow: lerp(0.5, -0.1, yes), eye: blink(t, 3) * lerp(0.8, 1.1, yes), smile: lerp(-0.1, 0.7, yes), tear: 0.6 * (1 - yes), gaze: [-0.5, 0] }, 680, SS, -1, yes > 0.5 ? L_WARM15 : L_LAMP15);
    });
    dim(ctx, 0.12);
    post.ui = c => { label(c, 'FOLLOW ME', 440, yes, C_GOLD, 108); sub(c, 'AYODHYA 2.27.26 · 2.27.30', 520, ease(u, st[1] + 0.6, st[1] + 1.0)); };
  },
  10(ctx, u, p, sh, t, post) { const st = sentenceStarts(sh, 3); quoteCard(ctx, u, sh, t, post, Object.assign({ enAt: st[2] }, MANAS)); },
  11(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), cam = { z: lerp(1.05, 1.12, p), x: 0, y: 150 }, bg = BG.dawn;
    drawLayer(ctx, cam, bg.sky); drawLayer(ctx, cam, bg.far); drawLayer(ctx, cam, bg.mid);
    withCam(ctx, cam, 0.6, c => {
      const x0 = lerp(260, 620, p);
      drawFigure(c, CH.sita, walkPose(u * 3.0 + 1.2, 0.26, { eye: blink(t, 3), smile: 0.5, gaze: [0.4, 0] }), { x: x0 + 150, y: 1400, s: 520, face: 1 }, L_DAWN15);
      drawFigure(c, CH.rama, walkPose(u * 3.0, 0.28, { eye: blink(t, 4), smile: 0.4, gaze: [0.4, 0] }), { x: x0, y: 1405, s: 600, face: 1 }, L_DAWN15);
    });
    drawLayer(ctx, cam, bg.fg);
    dim(ctx, 0.28);
    post.ui = c => { cards(c, sh, u, [st[0] + 0.3, st[0] + 1.4], 430, 124, 104); sub(c, 'BOTH TOLD WITH DEVOTION', 700, ease(u, st[1], st[1] + 0.4), C_GOLD); };
  },
  12(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
