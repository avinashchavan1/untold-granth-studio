// ===== Reel M12 — "Krishna's Friend Is Never Called Sudama" — SHORT40, 8 shots (Bhagavata 10.80–81, 10.41.43) =====
// 10.80.6 "Shri Krishna had a certain (kaścit) friend, a brahmin": no name; 10.80.7 "kucaila" (poorly clad); 10.80.14 four handfuls of poha;
// 10.81.8-10 Shri Krishna eats a handful ("these satisfy me and the universe"); 10.41.43 Sudama the garland-maker of Mathura.
// Looks: Shri Krishna = the locked krishna_a (crown) in Dwarka; the youth in Mathura = krishna_young (owner's pick, M11).
// Minor, Claude's picks: the friend (ivory dhoti with patches, saffron sash, tuft of hair, tilak); his wife (terracotta sari, ochre border);
// Sudama the garland-maker (green dhoti, marigold sash, flower garland, garlands on his arm).
function buildScenes() { BG.dw = buildGarden(); BG.hut = buildHermitage('dusk'); BG.ma = buildGhat(); }
Object.assign(CH, {
  mitra: { kind: 'man', plain: true, poor: true, skin: '#b98258', skinSh: '#7e5440', cloth: '#efe3c8', clothSh: '#b4a688', sash: '#d0802a', hair: '#1a1410' },
  patni: { kind: 'woman', plain: true, skin: '#c48c62', skinSh: '#8a5e4a', cloth: '#c0503a', clothSh: '#80301e', border: '#e0a030', blouse: '#7a2a5a', hair: '#0d0a12' },
  mali: { kind: 'man', plain: true, garland: 'flowers', skin: '#a87048', skinSh: '#6e4836', cloth: '#2f9a6a', clothSh: '#1c6444', sash: '#f2a81e', hair: '#120e10' },
});
const M_DAY = { rim: '#ffe2a8', rimA: 0.85, dir: 1, tint: '#3a2a1a', tintA: 0.05 };
const M_DAYL = { rim: '#ffe2a8', rimA: 0.85, dir: -1, tint: '#3a2a1a', tintA: 0.05 };
const M_DUSK = { rim: '#ffb070', rimA: 0.8, dir: 1, tint: '#2a1830', tintA: 0.1 };
const cards = (c, sh, u, st, y0 = 250, gap = 120, size = 100) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const label = (c, s, y, q, col = C_GOLD, size = 64) => { if (q > 0) textFit(c, s, 540, y + (1 - q) * 14, { size, weight: 900, color: col, ls: 5, alpha: q, stroke: 8, shadow: 24 }, 900); };
const fig = (c, key, pose, x, y, s, face, light) => drawFigure(c, CH[key], P(Object.assign({ eye: 1 }, pose)), { x, y, s, face }, light);
const set = (ctx, bg, cam, t, mid) => { bg.layers.forEach(L => { if (L !== bg.fg) drawLayer(ctx, cam, L); }); if (mid) withCam(ctx, cam, 0.6, mid); drawLayer(ctx, cam, bg.fg); };
const krishna = (c, x, y, s, face, t, pose = {}, light = M_DAYL) => fig(c, 'krishna_a', Object.assign({ smile: 0.5, eye: blink(t, 4) }, pose), x, y, s, face, light);
const youngKrishna = (c, x, y, s, face, t, pose = {}, light = M_DAY) => { const f = fig(c, 'krishna_young', Object.assign({ smile: 0.5, eye: blink(t, 4) }, pose), x, y, s * 0.9, face, light); peacockFeather(c, [f.HC[0] - s * 0.9 * 0.006 * face, f.HC[1] + s * 0.9 * 0.045], s * 0.9, t); return f; };
// the friend: patches on his dhoti (kucaila, 10.80.7)
const mitra = (c, x, y, s, face, t, pose = {}, light = M_DAY) => { const f = fig(c, 'mitra', Object.assign({ eye: blink(t + 1, 4.5), smile: 0.25 }, pose), x, y, s, face, light); patches(c, f, s); return f; };
function patches(c, f, s) {
  const h = f.hip, k = s / 1000;
  [[-30, 90, '#c8b890'], [36, 170, '#d8c49a'], [-10, 260, '#bca880']].forEach(([dx, dy, col], i) => { const x = h[0] + dx * k, y = h[1] + dy * k;
    blob(c, [[x - 26 * k, y - 18 * k], [x + 24 * k, y - 22 * k], [x + 28 * k, y + 16 * k], [x - 22 * k, y + 20 * k]], col, 0.95, 0.2);
    for (let j = 0; j < 4; j++) stroke(c, x - 24 * k + j * 16 * k, y - 22 * k, x - 22 * k + j * 16 * k, y - 14 * k, 2.2 * k, '#7a6a50', 0.7); });
}
// four handfuls of flattened rice tied in a piece of cloth (10.80.14): a small knotted bundle; open = rice spilling into the palm
function bundle(c, x, y, s, open = 0) {
  const k = s / 1000 * 1.15;
  blob(c, [[x - 46 * k, y], [x - 40 * k, y - 40 * k], [x, y - 52 * k], [x + 40 * k, y - 40 * k], [x + 46 * k, y], [x, y + 14 * k]], '#e8dcc0', 1, 0.45);
  blob(c, [[x - 44 * k, y - 4 * k], [x, y + 10 * k], [x + 44 * k, y - 4 * k], [x + 30 * k, y + 8 * k], [x - 30 * k, y + 8 * k]], '#bcae90', 0.8, 0.4);
  if (open < 0.5) { dab(c, x, y - 56 * k, 14 * k, 10 * k, 0, '#d8c8a8'); line(c, [[x - 4 * k, y - 60 * k], [x - 20 * k, y - 78 * k]], 6 * k, '#d8c8a8'); line(c, [[x + 4 * k, y - 60 * k], [x + 18 * k, y - 80 * k]], 6 * k, '#d8c8a8'); }
  else { dab(c, x, y - 40 * k, 36 * k, 12 * k, 0, '#f6eedc'); for (let i = 0; i < 16; i++) dab(c, x + Math.sin(i * 2.3) * 28 * k, y - 44 * k + Math.cos(i * 1.7) * 6 * k, 6 * k, 3.5 * k, i, i % 3 ? '#f8f0de' : '#e8d8b4'); }
}
function poha(c, x, y, s) { const k = s / 1000; for (let i = 0; i < 10; i++) dab(c, x + Math.sin(i * 2.1) * 16 * k, y + Math.cos(i * 1.3) * 8 * k, 6 * k, 3.5 * k, i, i % 3 ? '#f8f0de' : '#e8d8b4'); }
// a marigold + jasmine garland hanging from (x, y), length L
function garland(c, x, y, L, t, sw = 0) {
  const n = 18; for (let i = 0; i <= n; i++) { const a = i / n * Math.PI, px = x + Math.sin(a) * L * 0.32 + Math.sin(t * 1.5) * sw, py = y + (1 - Math.cos(a)) * L * 0.5 - (1 - Math.cos(a)) * L * 0.0; dab(c, px - L * 0.32 * (i / n < 0.5 ? 0 : 0), py, 11, 11, 0, i % 3 === 1 ? '#fff6e6' : i % 2 ? '#ff8a1e' : '#ffc21e'); }
}
function garlandLoop(c, x, y, r, t) { for (let i = 0; i < 22; i++) { const a = i / 22 * TAU; dab(c, x + Math.cos(a) * r, y + Math.sin(a) * r * 0.42, 10, 10, 0, i % 3 === 1 ? '#fff6e6' : i % 2 ? '#ff8a1e' : '#ffc21e'); } }
// the garland-maker's stall: a low wooden stand heaped with flowers + garlands hanging from a bamboo rail
function stall(c, x, y, t) {
  blob(c, [[x - 250, y], [x - 240, y - 120], [x + 240, y - 120], [x + 250, y]], '#8a5a30', 1, 0.15); stroke(c, x - 240, y - 120, x + 240, y - 120, 10, '#b07a40');
  for (let i = 0; i < 70; i++) dab(c, x - 220 + (i * 37 % 440), y - 130 - (i * 13 % 40), 16, 14, 0, ['#ff8a1e', '#ffc21e', '#fff6e6', '#e83a5a'][i % 4]);
  stroke(c, x - 250, y - 470, x + 250, y - 470, 12, '#a8844a'); stroke(c, x - 240, y - 470, x - 240, y - 120, 10, '#a8844a'); stroke(c, x + 240, y - 470, x + 240, y - 120, 10, '#a8844a');
  [-170, -60, 60, 170].forEach((dx, i) => { for (let j = 0; j < 14; j++) dab(c, x + dx + Math.sin(t * 1.3 + i) * 3, y - 460 + j * 20, 11, 11, 0, j % 3 === 1 ? '#fff6e6' : (i + j) % 2 ? '#ff8a1e' : '#ffc21e'); });
}

const SHOTS = {
  // 1 — hook: Dwarka, golden; Shri Krishna runs to embrace the poor friend, who clutches his little bundle. Card from frame 1.
  1(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.04, 1.1, p), y: 40 }; post.ownCam = true;
    set(ctx, BG.dw, cam, t, c => {
      const m = mitra(c, 290, 1780, 1000, 1, t, { gaze: [0.5, -0.3], smile: 0.45, eye: 0.85, aN: [0.18, 0.22], handN: 'hold', aF: [0.1, 0.12], handF: 'palm' });
      bundle(c, m.handN[0] + 26, m.handN[1] + 10, 1000);
      krishna(c, 790, 1780, 1060, -1, t, { gaze: [0.5, 0.1], smile: 0.7, lean: 0.05, aN: [0.24, 0.1], handN: 'palm', aF: [0.22, 0.12], handF: 'palm' }); });
    post.ui = c => cards(c, sh, u, TL.short ? [-1, -1] : [0.15, 0.45]);
  },
  // 2 — what we all believe: the poor friend walks up to Dwarka's golden palace with a handful of poha
  2(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.0, 1.08, p), x: 30 * p, y: 60 }; post.ownCam = true;
    const x = lerp(220, 520, sm(p));
    set(ctx, BG.dw, cam, t, c => { const m = mitra(c, x, 1800, 1020, 1, t, Object.assign(walkPose(u * 5.6, 0.3, { gaze: [0.6, -0.4], smile: 0.3 }), { aN: [0.22, 0.16], handN: 'hold' }));
      bundle(c, m.handN[0] + 30, m.handN[1] + 10, 1020); });
    post.ui = c => label(c, 'A HANDFUL OF POHA', 420, ease(u, 1.6, 2.1), C_IVORY, 60);
  },
  // 3 — the Bhagavata (10.80.6, band): "Shri Krishna had a friend, a brahmin": Shri Krishna welcomes him, hands folded
  3(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), k = ease(u, st[1] - 0.2, st[1] + 0.8), cam = { z: lerp(1.04, 1.1, p), y: 50 }; post.ownCam = true;
    set(ctx, BG.dw, cam, t, c => {
      const m = mitra(c, 340, 1790, 1020, 1, t, { gaze: [0.5, -0.2], smile: 0.45, aN: [0.1, 0.12], aF: [0.11, 0.12], handN: 'namaste', handF: 'namaste' });
      krishna(c, 730, 1790, 1060, -1, t, { gaze: [0.5, 0.05], smile: 0.6, aN: [0.1, 0.12], aF: [0.11, 0.12], handN: 'namaste', handF: 'namaste', speak: u < st[1], mouth: 0.1 }); });
    post.ui = c => { label(c, 'A FRIEND', 420, k, C_GOLD, 70); label(c, 'A BRAHMIN', 510, ease(u, st[1] + 1.0, st[1] + 1.4), C_IVORY, 70); };
  },
  // 4 — "kaścit = a certain one; no name": close on the friend's face, a question in the air
  4(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), n = ease(u, st[1] - 0.1, st[1] + 0.4), cam = { z: lerp(1.12, 1.18, p), y: 140 }; post.ownCam = true;
    set(ctx, BG.dw, cam, t, c => { mitra(c, 540, 2150, 1500, 1, t, { gaze: [0.3, -0.1], smile: 0.2 }); });
    post.ui = c => { label(c, 'KAŚCIT', 300, ease(u, 0.2, 0.6) * (1 - n), C_GOLD, 96); label(c, '= "A CERTAIN ONE"', 410, ease(u, 0.8, 1.2) * (1 - n), C_IVORY, 60);
      label(c, 'NO NAME', 340, n, C_GOLD, 120); };
  },
  // 5 — two chapters, never a name: only "the brahmin", "the friend", "kucaila" (10.80.7, band). His wife ties four handfuls of poha (10.80.14)
  5(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.04, 1.12, p), y: 60 }; post.ownCam = true; const g = ease(u, 0.6, 2.4);
    set(ctx, BG.hut, cam, t, c => {
      const w = fig(c, 'patni', { gaze: [0.5, 0.1], smile: 0.3, eye: blink(t, 5), aN: [lerp(0.12, 0.3, g), lerp(0.14, -0.02, g)], handN: 'hold', aF: [0.12, 0.14] }, 330, 1790, 960, 1, M_DUSK);
      const m = mitra(c, 740, 1800, 1020, -1, t, { gaze: [0.5, 0.1], smile: 0.3, aN: [lerp(0.12, 0.26, g), lerp(0.14, 0.0, g)], handN: 'hold', aF: [0.12, 0.14] }, M_DUSK);
      bundle(c, lerp(w.handN[0], (w.handN[0] + m.handN[0]) / 2, g), lerp(w.handN[1], (w.handN[1] + m.handN[1]) / 2, g) + 20, 1000); });
    post.ui = c => { label(c, 'THE BRAHMIN · THE FRIEND', 400, ease(u, 0.8, 1.2) * (1 - ease(u, 3.2, 3.6)), C_IVORY, 54);
      label(c, 'KUCHAILA', 380, ease(u, 3.4, 3.8), C_GOLD, 90); label(c, '"IN TORN CLOTHES"', 480, ease(u, 4.6, 5.0), C_IVORY, 56); };
  },
  // 6 — "so who IS Sudama in the Bhagavata? A garland-maker of Mathura!" (10.41.43, band): the young Krishna comes to his flower stall
  6(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 3), r = ease(u, st[1] - 0.1, st[1] + 0.5), kin = ease(u, st[2], st[2] + 1.6), cam = { z: lerp(1.02, 1.1, p), y: 50 }; post.ownCam = true;
    set(ctx, BG.ma, cam, t, c => { stall(c, 700, 1500, t);
      const bow = ease(u, st[2] + 1.6, st[2] + 2.6);
      const m = fig(c, 'mali', Object.assign({ gaze: [lerp(0.2, -0.5, kin), 0.1], smile: 0.5 + 0.2 * bow, eye: blink(t + 2, 4), aN: [0.24, -0.04], handN: 'hold', aF: [0.12, 0.14] }, bow > 0 ? { lean: 0.22 * bow, head: 0.15 * bow } : {}), 760, 1800, 1000, -1, M_DAYL);
      garlandLoop(c, m.handN[0], m.handN[1] + 40, 70, t);
      if (kin > 0) youngKrishna(c, lerp(-200, 300, sm(kin)), 1800, 1000, 1, t, kin < 1 ? walkPose(u * 5.6, 0.3, { smile: 0.55, gaze: [0.5, 0] }) : { gaze: [0.5, 0.05], smile: 0.6, aN: [0.16, -0.06], handN: 'palm', bless: 0.6 }); });
    post.ui = c => { label(c, 'SUDAMA?', 400, ease(u, 0.3, 0.7) * (1 - r), C_GOLD, 100); label(c, 'SUDAMA', 360, r, C_GOLD, 96); label(c, 'THE GARLAND-MAKER', 460, ease(u, st[1] + 0.4, st[1] + 0.8), C_IVORY, 58); };
  },
  // 7 — payoff: the name came later; the love is the same: Shri Krishna eats the nameless friend's poha (10.81.8-10); the friend, moved, hands folded.
  //     The last line leads back into the hook ("a friend with no name").
  7(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), e = ease(u, st[1] + 0.4, st[1] + 2.0), cam = { z: lerp(1.06, 1.14, p), y: 60 }; post.ownCam = true;
    set(ctx, BG.dw, cam, t, c => { glow(c, 540, 1100, 600, '#fff0c0', 0.25 + 0.2 * e);
      mitra(c, 330, 1790, 1020, 1, t, { gaze: [0.5, -0.1], smile: 0.55 * e, eye: lerp(0.9, 0.6, e), tear: e, aN: [0.1, 0.12], aF: [0.11, 0.12], handN: 'namaste', handF: 'namaste' });
      const k = krishna(c, 740, 1790, 1060, -1, t, { gaze: [0.5, 0.05], smile: 0.7, aN: [lerp(0.2, 0.07, e), lerp(0.06, -0.13, e)], handN: 'hold', aF: [0.2, 0.08], handF: 'hold' });
      bundle(c, k.handF[0], k.handF[1] + 24, 1060, 1); if (e > 0.05) poha(c, k.handN[0], k.handN[1] - 6, 1060); });
    post.ui = c => label(c, 'THE LOVE IS THE SAME', 420, ease(u, st[1] + 0.6, st[1] + 1.0), C_GOLD, 64);
  },
  8(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
