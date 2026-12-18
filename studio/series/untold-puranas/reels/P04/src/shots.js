// ===== Reel P04 — "Shri Krishna's Friend Is Never Named Sudama in the Bhagavata" — SHORT40, 7 shots =====
// Bhagavata 10.80.6 (a certain brahmana friend of Krishna), 10.80.7 (kuchela, the poorly clothed one), 10.80-10.81 (86 verses, no name),
// 10.41.43 (Sudama the garland-maker of Mathura), payoff: his one identity, Shri Krishna's friend (10.81.40 भगवत्सुहृत्).
// Looks: Shri Krishna = the owner's locked Mahabharata look (krishna_a + peacock feather, series art). Minor, Claude's picks: the friend, a
// young-ish brahmana householder, black beard, warm brown skin, a faded ivory dhoti with a saffron uttariya (poor but dignified, peaceful:
// 10.80.6 प्रशान्तात्मा); the garland-maker in leaf green with a marigold sash and a flower garland. Balarama ji is named, not drawn
// (a major look the owner has not picked yet).
function buildScenes() { BG.court = buildCourt(); BG.road = buildGlade(); BG.her = buildHermitage('dusk'); BG.ms = buildManuscript(); BG.ghat = buildGhat(); }
Object.assign(CH, {
  vipra: { kind: 'man', sage: true, poor: true, skin: '#b07a52', skinSh: '#72503e', cloth: '#eee2c6', clothSh: '#b0a088', sash: '#d0682a', hair: '#141018' },   // the friend
  mali: { kind: 'man', plain: true, skin: '#a87450', skinSh: '#6a4a3c', cloth: '#2a8a5a', clothSh: '#165a38', sash: '#e8902a', hair: '#0e0c14' },   // Sudama the garland-maker
});
const G_DAY = { rim: '#fff0c8', rimA: 0.8, dir: 1, tint: '#3a2a20', tintA: 0.04 };
const G_DAYL = { rim: '#fff0c8', rimA: 0.8, dir: -1, tint: '#3a2a20', tintA: 0.04 };
const cards = (c, sh, u, st, y0 = 250, gap = 120, size = 100) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const label = (c, s, y, q, col = C_GOLD, size = 64) => { if (q > 0) textFit(c, s, 540, y + (1 - q) * 14, { size, weight: 900, color: col, ls: 5, alpha: q, stroke: 8, shadow: 24 }, 900); };
const fig = (c, key, pose, x, y, s, face, light) => drawFigure(c, CH[key], P(Object.assign({ eye: 1 }, pose)), { x, y, s, face }, light);
const dim = (ctx, a) => { ctx.fillStyle = rgba('#000000', a); ctx.fillRect(0, 0, W, H); };
const set = (ctx, bg, cam, t, mid) => { bg.layers.forEach(L => { if (L !== bg.fg) drawLayer(ctx, cam, L); }); if (mid) withCam(ctx, cam, 0.6, mid); drawLayer(ctx, cam, bg.fg); };
const krishna = (c, x, y, s, face, t, pose = {}, light = G_DAYL) => { const f = fig(c, 'krishna', Object.assign({ smile: 0.5, eye: blink(t, 4) }, pose), x, y, s, face, light); peacockFeather(c, f.HC, s, t); return f; };
const friend = (c, x, y, s, face, t, pose = {}, light = G_DAY) => fig(c, 'vipra', Object.assign({ smile: 0.35, eye: blink(t + 1.7, 4.4) }, pose), x, y, s, face, light);
const mali = (c, x, y, s, face, t, pose = {}, light = G_DAY) => fig(c, 'mali', Object.assign({ smile: 0.55, eye: blink(t + 0.9, 4.1) }, pose), x, y, s, face, light);
// the handful of flattened rice, tied in a corner of cloth (10.80.14: चतुरो मुष्टीन् ... पृथुकान्, the popular "handful of rice")
function bundle(c, h, s) { const [x, y] = h; dab(c, x, y + s * 0.03, s * 0.04, s * 0.032, 0, '#d8cbb0'); dab(c, x - s * 0.01, y + s * 0.022, s * 0.022, s * 0.016, 0, '#f2ead8', 0.8); stroke(c, x - s * 0.012, y, x + s * 0.012, y - s * 0.012, s * 0.006, '#a8562a'); }
// garlands hanging from a hand: a loop of marigold + jasmine dabs
function garlands(c, h, s, t) { const [x, y] = h; for (let g = 0; g < 2; g++) for (let i = 0; i <= 12; i++) { const a = i / 12, sw = Math.sin(t * 1.3 + g) * s * 0.004;
  dab(c, x + (g - 0.5) * s * 0.03 + Math.sin(a * Math.PI) * s * 0.05 * (g ? -1 : 1) + sw, y + Math.sin(a * Math.PI * 0.5) * s * 0.0 + a * s * 0.16, s * 0.011, s * 0.011, 0, i % 3 ? '#f0902a' : '#fff6e0', 0.95); } }
// the two friends: Shri Krishna (right) holds out his arms; the friend (left) folds his hands (hook + payoff, same picture: the loop)
function friends(ctx, u, p, t, k = 1) {
  const cam = { z: lerp(1.04, 1.1, p), y: 40 };
  set(ctx, BG.court, cam, t, c => { glow(c, 560, 880, 560, '#fff0c0', 0.25);
    friend(c, 330, 1850, 1000, 1, t, { gaze: [0.6, -0.05], smile: 0.6, aN: [0.1, 0.12], aF: [0.11, 0.12], handN: 'namaste', handF: 'namaste', lean: 0.04 });
    krishna(c, 760, 1850, 1080, -1, t, Object.assign({}, ACT.embrace, { gaze: [0.55, 0.05], smile: 0.65, eye: blink(t, 4), lean: 0.06 * k })); });
  return cam;
}

const SHOTS = {
  // 1 — hook (card from frame 1): Shri Krishna welcomes his friend in Dwarka
  1(ctx, u, p, sh, t, post) { post.ownCam = true; friends(ctx, u, p, t); post.ui = c => cards(c, sh, u, TL.short ? [-1, -1] : [0.15, 0.45]); },
  // 2 — the story everyone knows: the poor friend walks to Dwarka with a handful of rice
  2(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), cam = { z: lerp(1.03, 1.1, p), x: lerp(-20, 30, p), y: 30 }; post.ownCam = true;
    set(ctx, BG.road, cam, t, c => { const f = friend(c, 470, 1860, 1060, 1, t, Object.assign(walkPose(t * 1.1, 0.3), { gaze: [0.7, -0.15], smile: 0.4, aN: [0.12, 0.12], handN: 'palm' })); bundle(c, f.handN, 1060); });
    post.ui = c => label(c, 'THE STORY WE KNOW', 420, ease(u, 0.3, 0.7), C_GOLD, 66);
  },
  // 3 — the Bhagavata (10.80.6, band): only "a friend of Krishna, a certain brahmana": calm, peaceful, at his hut
  3(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), cam = { z: lerp(1.05, 1.12, p), y: 30 }; post.ownCam = true;
    set(ctx, BG.her, cam, t, c => { glow(c, 540, 860, 520, '#fff0c8', 0.2); friend(c, 540, 1880, 1160, 1, t, { gaze: [0.2, 0.1], eye: lerp(1, 0.55, ease(u, st[1], st[1] + 0.6)), smile: 0.45, aN: [0.1, 0.12], aF: [0.11, 0.12], handN: 'namaste', handF: 'namaste' }); });
    post.ui = c => { label(c, 'THE BHAGAVATA PURANA', 420, ease(u, 0.2, 0.6) * (1 - ease(u, st[1] - 0.3, st[1])), C_GOLD, 60); label(c, 'A BRAHMIN FRIEND', 420, ease(u, st[1] + 0.1, st[1] + 0.5), C_IVORY, 80); };
  },
  // 4 — Kuchela, "the poorly clothed one" (10.80.7, band); then the text itself: two chapters, 86 verses, no "Sudama"
  4(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), cut = u >= st[1] - 0.15; post.ownCam = true;
    if (!cut) { const cam = { z: lerp(1.1, 1.16, ease(u, 0, st[1])), y: 10 };
      set(ctx, BG.her, cam, t, c => friend(c, 540, 1960, 1300, 1, t, { gaze: [0.1, 0.15], smile: 0.3, aN: [0.08, 0.16], aF: [0.1, 0.16], handN: 'relaxed', handF: 'relaxed' }));
      post.ui = c => { label(c, 'KUCHELA', 420, ease(u, 0.5, 0.9), C_GOLD, 110); label(c, 'THE POORLY CLOTHED ONE', 540, ease(u, 1.1, 1.5), C_IVORY, 52); }; return; }
    const bg = BG.ms, cam = { z: lerp(1.04, 1.1, ease(u, st[1], sh.dur || 8)), y: 10 };
    drawLayer(ctx, cam, bg.bg); drawLayer(ctx, cam, bg.ms); withCam(ctx, cam, 0.8, c => flame(c, bg.lamp[0], bg.lamp[1], 26, t, 3)); dim(ctx, 0.35);
    post.ui = c => { label(c, '2 CHAPTERS · 86 VERSES', 420, ease(u, st[1] + 0.1, st[1] + 0.5), C_IVORY, 66); label(c, 'NO "SUDAMA"', 560, ease(u, st[1] + 2.2, st[1] + 2.6), C_GOLD, 110); };
  },
  // 5 — the twist (10.41.43, band): there IS a Sudama: the garland-maker of Mathura, whom Shri Krishna visited
  5(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), cut = u >= st[1] - 0.15; post.ownCam = true;
    if (!cut) { const bg = BG.ms, cam = { z: lerp(1.1, 1.14, ease(u, 0, st[1])), y: 10 };
      drawLayer(ctx, cam, bg.bg); drawLayer(ctx, cam, bg.ms); withCam(ctx, cam, 0.8, c => flame(c, bg.lamp[0], bg.lamp[1], 26, t, 3)); dim(ctx, 0.4);
      post.ui = c => label(c, 'NO SUDAMA AT ALL?', 440, ease(u, 0.2, 0.6), C_IVORY, 76); return; }
    const cam = { z: lerp(1.04, 1.12, ease(u, st[1], sh.dur || 8)), y: 30 };
    set(ctx, BG.ghat, cam, t, c => { glow(c, 360, 900, 520, '#ffe6b0', 0.25);
      const m = mali(c, 300, 1850, 1060, 1, t, { gaze: [0.6, -0.05], smile: 0.7, aN: [0.2, 0.06], handN: 'palm', aF: [0.08, 0.16], handF: 'relaxed', lean: 0.05 }); garlands(c, m.handN, 1060, t);
      krishna(c, 820, 1850, 1060, -1, t, Object.assign({}, ACT.bless, { gaze: [0.6, 0.0], smile: 0.6 })); });
    post.ui = c => label(c, 'SUDAMA, THE GARLAND-MAKER', 420, ease(u, st[1] + 0.3, st[1] + 0.7), C_GOLD, 62);
  },
  // 6 — payoff: the name came later; for the Bhagavata he is one thing: Shri Krishna's friend (the same picture as the hook: the loop)
  6(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2); post.ownCam = true; friends(ctx, u, p, t);
    post.ui = c => { label(c, 'A LATER NAME', 420, ease(u, 0.2, 0.6) * (1 - ease(u, st[1] - 0.3, st[1])), C_IVORY, 76); label(c, "SHRI KRISHNA'S FRIEND", 420, ease(u, st[1] + 0.6, st[1] + 1.0), C_GOLD, 78); };
  },
  7(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
