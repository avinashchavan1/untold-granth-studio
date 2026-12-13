// ===== Reel A08 — "Why Hanuman Ji Didn't Speak Like a Brahmin to Mata Sita" — SHORT40, 8 shots (CE Sundara 5.28–29; vulgate 5.30–31) =====
// 5.28.2 many thoughts; 8-12, 36 speak = risk / not speak = she may give up her life; 18 "like a Brahmin, she'll think me Ravana";
// 19 "human words, full of meaning"; 40-43 begin with Shri Rama's praise; 5.29.2-9 the story; 10-12 she looks up and sees him.
// 3.44.2-3 Ravana came as a wandering ascetic: drawn only as a dark silhouette (umbrella, staff), no face: Ravana's locked look is not used.
// Locked looks: hanuman, sita (series.json → character_looks). Set: the forest at night as the Ashoka grove + a shimshapa tree drawn here.

function buildScenes() {
  BG.forest = buildForest({ frame: false });   // owner Dec 13: the dark front trunks crossed Hanuman ji
  const tr = newLayer(0.95), r = rng(808);                                  // the shimshapa tree Hanuman ji hides in (left of frame)
  paintTree(tr.x, r, 300, 1700, 1900, 520, { dark: '#0c1a26', mid: '#173a3a', lit: '#2f6a5a', hi: '#6aa088', litDir: 1, n: 380 });
  BG.tree = tr;
}
const A8_NIGHT = { rim: '#c8d8ff', rimA: 0.85, dir: 1, tint: '#0e1236', tintA: 0.28 };
const A8_WARM = { rim: '#ffe0b0', rimA: 0.95, dir: 1, tint: '#3a2a40', tintA: 0.1 };
const A8_SHADOW = { rim: '#ff9a50', rimA: 0.5, dir: -1, tint: '#06040a', tintA: 0.88 };
const A8_DREAM = { rim: '#fff0c8', rimA: 0.7, dir: 1, tint: '#6a5a7a', tintA: 0.35 };
const dim = (ctx, a = 0.3, col = '#05061a') => { ctx.fillStyle = rgba(col, a); ctx.fillRect(0, 0, W, H); };
const cards = (c, sh, u, st, y0 = 400, gap = 124, size = 108) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const hanu = (c, pose, x, y, s, face, light) => drawFigure(c, CH.hanuman, P(Object.assign({ eye: 1 }, pose)), { x, y, s, face }, light);
const sita = (c, pose, x, y, s, face, light) => drawFigure(c, CH.sita, P(Object.assign({ sit: 1, eye: 1 }, pose)), { x, y, s, face }, light);
// the grove: forest layers, the tree, then `mid` (figures), then the forest's foreground
function grove(ctx, cam, t, mid, tree = true) { const bg = BG.forest; bg.layers.slice(0, -1).forEach(l => drawLayer(ctx, cam, l)); if (tree) drawLayer(ctx, cam, BG.tree); withCam(ctx, cam, 0.95, mid); drawLayer(ctx, cam, bg.layers[bg.layers.length - 1]); }
// leaves in front of Hanuman ji (he is hidden in the branches)
function leafVeil(c, cx, cy, rx, ry, a = 1, seed = 3) { const r = rng(seed); for (let i = 0; i < 70; i++) { const ang = r() * TAU, d = Math.sqrt(r()); dab(c, cx + Math.cos(ang) * rx * d, cy + Math.sin(ang) * ry * d, 26 + r() * 34, 14 + r() * 20, r() * 3, r() < 0.4 ? '#2f6a5a' : '#173a3a', 0.85 * a); } }
// a branch to sit on
const bough = (c, x0, y0, x1, y1) => { stroke(c, x0, y0, x1, y1, 34, '#0b0f20', 1, 0.05); stroke(c, x0, y0 - 8, x1, y1 - 8, 8, '#3a4a5a', 0.4, 0.05); };
// golden motes drifting from a to b (his words reaching her)
function words(c, ax, ay, bx, by, t, a) { for (let i = 0; i < 18; i++) { const k = ((t * 0.35 + i / 18) % 1), x = lerp(ax, bx, k), y = lerp(ay, by, k) - Math.sin(k * Math.PI) * 140 + Math.sin(t * 2 + i) * 12; dab(c, x, y, 7, 7, 0, '#ffe2a0', a * Math.sin(k * Math.PI)); } }

const SHOTS = {
  // 1 — hook: Hanuman ji in the tree, thinking, face clear below the card
  1(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.18, 1.26, p), x: 60, y: 120 };
    grove(ctx, cam, t, c => { bough(c, 120, 1330, 900, 1290);
      hanu(c, { sit: 1, gaze: [0.5, 0.35], brow: -0.3, eye: blink(t, 3), smile: 0.05, aN: [0.3, -0.25], handN: 'fist', aF: [0.1, 0.15], head: 0.05, tail: Math.sin(t * 1.5) * 0.5 }, 520, 1300, 640, 1, A8_NIGHT);
      leafVeil(c, 140, 1120, 160, 200, 0.9, 5); leafVeil(c, 960, 1180, 140, 180, 0.9, 6); });
    dim(ctx, 0.15);
    post.ui = c => cards(c, sh, u, TL.short ? [-1, -1] : [0.15, 0.45], 250, 120, 104);
  },
  // 2 — what we think: he just jumps down and speaks (a soft, dreamlike "imagined" version)
  2(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.0, 1.06, p), y: 100 }, k = ease(u, 0.2, 1.4);
    grove(ctx, cam, t, c => {
      sita(c, { gaze: [-0.4, -0.2], brow: lerp(-0.3, 0.3, k), eye: lerp(1, 1.3, k), smile: -0.2, aN: [0.1, 0.2], aF: [0.08, 0.22] }, 760, 1500, 600, -1, A8_DREAM);
      hanu(c, { lean: lerp(0.2, 0, k), gaze: [0.5, 0.1], smile: 0.6, mouth: 0.3 * Math.abs(Math.sin(t * 9)) * k, aN: [0.4, -0.3], aF: [0.2, 0.0], handN: 'palm', tail: Math.sin(t * 3) }, 360, lerp(900, 1520, k), 640, 1, A8_DREAM); });
    dim(ctx, 0.12, '#2a2040');
  },
  // 3 — but Valmiki: hidden in the leaves, he stops to think; Mata Sita grieves below (band 5.28.36)
  3(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), k = ease(u, st[1] - 0.2, st[1] + 0.6), cu = ease(u, st[1] - 0.3, st[1] + 1.6), cam = { z: lerp(1.12, 1.18, p) + 0.08 * cu, x: 40 - 30 * cu, y: 140 + 110 * cu }; post.ownCam = true;   // story camera: in on the dilemma (QA: Mata Sita's face stays above the captions)
    grove(ctx, cam, t, c => { bough(c, 60, 1020, 640, 990);
      hanu(c, { sit: 1, gaze: [0.6, 0.5], brow: lerp(-0.2, -0.6, k), eye: blink(t, 3), smile: lerp(0, -0.3, k), aN: [0.25, -0.3], handN: 'fist', aF: [0.12, 0.15], head: 0.08, tail: 0 }, 330, 1000, 480, 1, A8_NIGHT);
      leafVeil(c, 330, 760, 300, 90, 0.28, 9); leafVeil(c, 560, 1010, 90, 80, 0.7, 10);
      sita(c, { head: 0.18, gaze: [-0.1, 0.6], brow: -0.6, eye: 0.6, smile: -0.4, aN: [0.08, 0.3], aF: [0.06, 0.32] }, 790, 1520, 560, -1, A8_NIGHT); });
    dim(ctx, 0.2);
  },
  // 4 — "like a Brahmin, she'll think me Ravana" → the memory: an ascetic's dark silhouette at the hut (3.44.2-3) (band 5.28.18)
  4(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), cam = { z: lerp(1.15, 1.22, p), y: 140 }, m = ease(u, st[1] - 0.4, st[1] + 0.3);
    if (m < 1) { grove(ctx, cam, t, c => { bough(c, 80, 1330, 900, 1300);
      hanu(c, { sit: 1, gaze: [0.6, 0.3], brow: -0.7, eye: blink(t, 3) * 1.15, smile: -0.4, aN: [0.2, 0.05], aF: [0.18, 0.08], handN: 'palm', head: 0.05, tail: 0 }, 520, 1310, 640, 1, A8_NIGHT); }); dim(ctx, 0.2); }
    if (m > 0) { ctx.save(); ctx.globalAlpha = m;
      grove(ctx, { z: lerp(1.05, 1.12, p), y: 80 }, t, c => {
        glow(c, 540, 1100, 560, '#c87a3a', 0.35);
        drawFigure(c, CH.ascetic, P({ umbrella: 1, eye: 0, aN: [0.1, 0.1], aF: [0.3, -0.2], lean: 0.05 }), { x: 520, y: 1520, s: 760, face: 1 }, A8_SHADOW);
        sita(c, { sit: 0, gaze: [-0.4, -0.1], brow: 0.1, eye: blink(t, 4), smile: 0.1, aN: [0.3, -0.05], aF: [0.1, 0.2], handN: 'palm' }, 880, 1520, 520, -1, A8_DREAM); }, false);
      dim(ctx, 0.35, '#2a1808'); ctx.restore(); }
  },
  // 5 — so: plain human words, full of meaning; his face clears, warm light (band 5.28.19)
  5(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.3, 1.38, p), x: 30, y: 230 }, k = ease(u, 0.2, 1.2);
    grove(ctx, cam, t, c => { bough(c, 80, 1330, 900, 1300); glow(c, 520, 900, 420, '#ffd890', 0.3 * k);
      hanu(c, { sit: 1, gaze: [0.5, 0.3], brow: lerp(-0.5, 0.3, k), eye: lerp(1, 1.2, k) * blink(t, 4), smile: lerp(-0.2, 0.7, k), aN: [0.32, -0.02], aF: [0.3, 0.0], handN: 'palm', handF: 'palm', tail: Math.sin(t * 2) * 0.6 }, 520, 1310, 640, 1, A8_WARM); });
    dim(ctx, 0.1);
  },
  // 6 — his first words: Shri Rama's story, softly from the tree; golden motes drift to Mata Sita, who begins to listen
  6(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.05, 1.12, p), y: 120 }, k = ease(u, 0.4, 2.6);
    grove(ctx, cam, t, c => { bough(c, 40, 1000, 620, 970);
      hanu(c, { sit: 1, gaze: [0.6, 0.5], brow: 0.1, eye: blink(t, 4), smile: 0.4, mouth: 0.25 * Math.abs(Math.sin(t * 7)), aN: [0.32, -0.02], aF: [0.3, 0.0], handN: 'palm', handF: 'palm', tail: Math.sin(t * 2) * 0.4 }, 320, 980, 460, 1, A8_NIGHT);
      leafVeil(c, 320, 750, 280, 80, 0.4, 11);
      words(c, 400, 820, 760, 1150, t, k);
      sita(c, { head: lerp(0.18, 0.05, k), gaze: [lerp(-0.1, -0.4, k), lerp(0.6, 0.1, k)], brow: lerp(-0.6, 0.1, k), eye: lerp(0.6, 1.1, k) * blink(t, 4), smile: lerp(-0.4, 0, k), aN: [0.08, 0.3], aF: [0.06, 0.32] }, 790, 1520, 560, -1, A8_NIGHT); });
    dim(ctx, 0.15);
  },
  // 7 — she looks up and sees him, glowing like the rising sun (5.29.12); he bows with joined palms
  7(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), cam = { z: lerp(1.08, 1.14, p), y: 120 }, up = ease(u, 0.2, 1.2), bow = ease(u, st[1] - 0.2, st[1] + 0.8); post.divine = 0.45 * up; sfxAt(0.3, 'bless');   // the moment she sees him: soft god light
    grove(ctx, cam, t, c => { bough(c, 40, 1000, 620, 970);
      glow(c, 330, 820, 420, '#ffd890', 0.45 * up); glow(c, 330, 820, 180, '#fff0c8', 0.35 * up);
      hanu(c, { sit: 1, lean: 0.12 * bow, head: 0.1 * bow, gaze: [0.6, 0.5], brow: -0.05, eye: blink(t + 1, 4), smile: lerp(0.4, 0.8, bow), aN: [0.32, -0.02], aF: [0.3, 0.0], handN: 'palm', handF: 'palm', tail: Math.sin(t * 2) * 0.6 }, 320, 980, 460, 1, A8_WARM);
      sita(c, { head: lerp(0.05, -0.12, up), gaze: [lerp(-0.3, -0.7, up), lerp(0.1, -0.6, up)], brow: 0.2, eye: lerp(1, 1.3, up) * blink(t, 4), smile: lerp(0, 0.35, bow), aN: [0.1, 0.2], aF: [0.08, 0.22] }, 790, 1480, 560, -1, A8_WARM);
      petals(c, t, 8, 18, ease(u, st[1], st[1] + 1)); });
    dim(ctx, 0.06);
  },
  8(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
