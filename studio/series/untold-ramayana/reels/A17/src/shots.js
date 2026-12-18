// ===== Reel A17 (SHORT40 v2, owner Dec 3 2026): A17 + A102 as one clear 40 s short; full versions: shots_full.js, A102 =====
// Night 1, Tamasa: Lakshmana awake all night with Sumantra, telling Rama's virtues (2.41.12-14). Night 2, Ganga at Shringaverapura:
// Guha offers him a bed, "we will keep watch" (2.45.2-3); Lakshmana: "how could I sleep while my brother lies on the ground?" (2.45.9).
// Night 3, under a tree past the Ganga: Rama, "from today we two must keep awake" (2.47.3). By the Yamuna (2.49.15), at night's end
// Rama gently wakes Lakshmana, who had been sleeping beside him (2.50.1-3). Calm narration (not in the energy test).
// opening śloka (CE 2.50.3), Devanagari copied from the CE page
const SLOKA = {"lines": ["स सुप्तः समये भ्रात्रा लक्ष्मणः प्रतिबोधितः ।", "जहौ निद्रां च तन्द्रीं च प्रसक्तं च पथि श्रमम् ॥"], "ref": "AYODHYA KANDA 2.50.3", "en": "“Lakshmana, who had been asleep, was woken at the right time by his brother; he shook off sleep, drowsiness and the weariness of the road.”"};
const VAL501 = { source: 'VALMIKI RAMAYANA', ref: 'AYODHYA KANDA 2.50.1 · CRITICAL EDITION', lines: ['अथ रात्र्यां व्यतीतायामवसुप्तमनन्तरम् ।', 'प्रबोधयामास शनैर्लक्ष्मणं रघुनन्दनः ॥'],
  translit: 'atha rātryāṃ vyatītāyāmavasuptamanantaram, prabodhayāmāsa śanairlakṣmaṇaṃ raghunandanaḥ',
  en: '“Then, as the night passed, Rama, the joy of the Raghus, gently woke Lakshmana, who had been sleeping beside him.”' };
Object.assign(CH, { urmila: { kind: 'woman', skin: '#ddb294', skinSh: '#a47a86', cloth: '#c23a5a', clothSh: '#7e1e3a', border: '#e6b450', hair: '#0d0a16' } });   // as in A17

function buildScenes() { BG.gn = buildGanga('night'); BG.gd = buildGanga('dawn'); BG.forest = buildForest(); BG.pal = buildPalace(); BG.ms = buildManuscript(); }
const L_DAWN = { rim: '#ffc890', rimA: 0.9, dir: -1, tint: '#40284a', tintA: 0.12 };
const L_GROVE = { rim: '#e0b0ff', rimA: 0.8, dir: 1, tint: '#1a1450', tintA: 0.3 };
const MEMORY = { tint: '#ffd9a0', tintA: 0.08, rim: '#ffd49a', rimA: 0.8, dir: 1, shadow: 0.3 };   // owner Dec 13: full colour, only a light warm glow (was a 50% ochre wash)
const dim = (ctx, a = 0.3) => { ctx.fillStyle = rgba('#05061a', a); ctx.fillRect(0, 0, W, H); };
const label = (c, s, y, q, col = C_GOLD, size = 110) => { if (q > 0) text(c, s, 540, y + (1 - q) * 18, { size, weight: 900, color: col, ls: 10, alpha: q, stroke: 10, shadow: 32 }); };
const cards = (c, sh, u, st, y0 = 560, gap = 124, size = 104) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }); });
const NCAM = (p, z0 = 1.12) => ({ z: lerp(z0, z0 + 0.08, p), x: 60, y: 260 });   // night-river framing that keeps the sleepers above the subtitles

// the sleepers on the bank (Rama and Sita), raised clear of the subtitles
function sleepers(c, light, dx = 0) { lying(c, CH.sita, 470 + dx, GANGA_BANK + 130, 380, {}, light); lying(c, CH.rama, 540 + dx, GANGA_BANK + 180, 400, { bow: 0, quiver: 0 }, light); }
function guard(c, ch, x, t, light, o = {}) { drawFigure(c, ch, P(Object.assign({ bow: 'N', aN: [0.08, 0.2], bowAng: 0.05, eye: blink(t, 2), gaze: [0.6, -0.1], brow: 0.3 }, o)), { x, y: GANGA_BANK + 230, s: 600, face: -1 }, light); }

const VAL7021 = { source: 'VALMIKI RAMAYANA', ref: 'BALA KANDA 1.70.21 · CRITICAL EDITION', lines: ['सीतां रामाय भद्रं ते', 'ऊर्मिलां लक्ष्मणाय च ।'], translit: 'sītāṃ rāmāya bhadraṃ te ūrmilāṃ lakṣmaṇāya ca',
  en: '“I give Sita to Rama, and Urmila to Lakshmana. May good fortune be yours!”' };

const L_LAMPLIT = { rim: '#ffc878', rimA: 0.9, dir: 1, tint: '#3a1830', tintA: 0.16 };
const memWash = (ctx, a = 0.16) => { ctx.fillStyle = rgba('#ffcf8a', a * 0.3); ctx.fillRect(0, 0, W, H); };   // owner Dec 13: a light warm glow, not a gold film
function urmilaAsleep(c, bg, t, light, a = 1) {
  const [cx, cy] = bg.couch;
  c.save(); c.globalAlpha = a;
  lying(c, CH.urmila, cx + 270, cy - 4, 540, { eye: 0.02, smile: 0.15 }, light);
  blob(c, [[cx - 150, cy - 62], [cx + 290, cy - 56], [cx + 300, cy + 8], [cx - 160, cy + 6]], '#7e1e3a', 0.97, 0.3);
  stroke(c, cx - 150, cy - 60, cx + 290, cy - 54, 4, '#e6b450', 0.9);
  c.restore();
}
function nidraGlow(c, x, y, t, a = 1) { if (a <= 0) return; glow(c, x, y, 420, '#e8e0ff', 0.35 * a); glow(c, x, y, 160, '#ffffff', 0.35 * a); for (let i = 0; i < 14; i++) { const k = (t * 0.25 + i / 14) % 1; dab(c, x + Math.sin(i * 2.7 + t) * 260 * k, y + Math.cos(i * 1.9) * 200 * k, 5, 5, 0, '#f4f0ff', a * (1 - k) * 0.8); } }


const SHOTS = {
  1(ctx, u, p, sh, t, post) {
    const bg = BG.pal, cam = { z: lerp(1.15, 1.34, sm(p)), x: lerp(40, 90, sm(p)), y: lerp(120, 170, sm(p)) };   // v7: a slow push onto the sleeping Urmila
    palace(ctx, bg, cam, t, c => urmilaAsleep(c, bg, t, MEMORY)); drawLayer(ctx, cam, bg.fg);
    memWash(ctx); dim(ctx, 0.12);
    post.ui = c => (sh.card || []).forEach(([s, col], i) => { const q = TL.short ? 1 : ease(u, 0.15 + i * 0.25, 0.55 + i * 0.25); if (q > 0) textFit(c, s, 540, 560 + i * 124 + (1 - q) * 22, { size: 104, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }); });
  },
  2(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 4), x = ease(u, st[3] - 0.6, st[3] + 0.4);
    if (x < 1) {
      const bg = BG.gn, cam = { z: lerp(1.15, 1.24, ease(u, 0, st[3])), x: 60, y: 470 };   // QA: the sleepers lie above the captions
      const ng = ease(u, st[1], st[1] + 1.2); post.divine = 0.55 * ng * (1 - x); if (ng > 0) sfxAt(st[1], 'bless', { g: 0.7 });   // v7: the goddess of sleep's glow
      ganga(ctx, bg, cam, t, c => nidraGlow(c, 760, 520, t, ng), c => {
        lying(c, CH.sita, 470, GANGA_BANK + 130, 380, {}, MEMORY); lying(c, CH.rama, 540, GANGA_BANK + 180, 400, { bow: 0, quiver: 0 }, MEMORY);
        drawFigure(c, CH.lak, P({ bow: 'N', aN: [0.08, 0.2], bowAng: 0.05, eye: blink(t, 2), gaze: [0.4, -0.5], brow: 0.3, head: -0.06 }), { x: 860, y: GANGA_BANK + 230, s: 600, face: -1 }, MEMORY);
      });
      drawLayer(ctx, cam, bg.fg); memWash(ctx, 0.18); dim(ctx, 0.06);
    }
    if (x > 0) { ctx.save(); ctx.globalAlpha = x; const bg = BG.pal, cam = { z: lerp(1.2, 1.28, ease(u, st[3], sh.dur)), x: 40, y: 140 };
      palace(ctx, bg, cam, t, c => urmilaAsleep(c, bg, t, MEMORY)); drawLayer(ctx, cam, bg.fg); memWash(ctx); dim(ctx, 0.08); ctx.restore(); }
    post.ui = c => { const q = ease(u, 0.2, 0.6); if (q > 0) { text(c, 'A LATER TELLING', 540, 470 + (1 - q) * 18, { size: 76, weight: 900, color: C_GOLD, ls: 8, alpha: q, stroke: 9, shadow: 28 }); } };
  },
  // 3 — Urmila named only at her wedding: verse band (1.70.21) over the sleeping Urmila (backdrop 101)
  3(ctx, u, p, sh, t, post) { quoteCard(ctx, u, sh, t, post, Object.assign({ enAt: 0.4 }, VAL7021)); },
  4(ctx, u, p, sh, t, post) {
    const m = mouthEnv(sh, u), st = sentenceStarts(sh, 2), look = ease(u, 0.2, 1.2) * (1 - ease(u, st[1], st[1] + 0.8)), bg = BG.gn, cam = { z: lerp(1.3, 1.5, sm(p)), x: lerp(120, 260, sm(p)), y: lerp(300, 330, sm(p)) };   // v7: push in on Lakshmana ji awake on watch
    ganga(ctx, bg, cam, t, null, c => {
      sleepers(c, L_NIGHT, 60);
      drawFigure(c, CH.lak, P({ bow: 'N', aN: [0.08, 0.2], bowAng: 0.05, eye: blink(t, 2), brow: 0.6, mouth: m * 0.8, gaze: [lerp(0.5, -0.6, look), 0.2 * look], head: 0.06 * look }), { x: 720, y: GANGA_BANK + 230, s: 640, face: 1 }, L_NIGHT);
      drawFigure(c, CH.guha, P({ bow: 'B', eye: blink(t, 3), smile: 0.1, gaze: [-0.5, 0], brow: 0.3 }), { x: 960, y: GANGA_BANK + 230, s: 620, face: -1 }, L_NIGHT);
    });
    drawLayer(ctx, cam, bg.fg);
  },
  5(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 3), qa = st[1] - 0.3, qb = st[2] - 0.2;
    if (u >= qa && u < qb) return quoteCard(ctx, u - qa, sh, t, post, Object.assign({ enAt: qb - qa - 0.1 }, VAL501));
    const bg = BG.gd, k = u < qa ? 0 : ease(u, qb, qb + 2.2), wk = ease(u, qb + 1.4, qb + 2.6), cam = { z: lerp(1.25, 1.36, ease(u, qb, sh.dur)) + 0.04 * sm(wk), x: 40 + 200 * sm(wk), y: 400 + 140 * sm(wk) };   // v7: we follow Shri Rama's hand to Lakshmana ji waking
    if (u >= qb) { sfxAt(qb, 'birds', { g: 0.8 }); post.divine = 0.35 * k; }
    ganga(ctx, bg, cam, t, null, c => {
      lying(c, CH.sita, 330, GANGA_BANK + 130, 380, { eye: lerp(0.05, 0.7, k) }, L_DAWN);
      lying(c, CH.lak, 640, GANGA_BANK + 190, 420, { bow: 0, quiver: 0, eye: lerp(0.02, 0.9, ease(u, qb + 1.4, qb + 2.6)) }, L_DAWN);
      drawFigure(c, CH.rama, P({ sit: 1, lean: 0.35 * k, bow: 'B', aN: [0.24, 0.3 * k], handN: 'palm', eye: blink(t, 5), smile: 0.35, gaze: [0.3, 0.6] }), { x: 840, y: GANGA_BANK + 250, s: 560, face: -1 }, L_DAWN);
    });
    drawLayer(ctx, cam, bg.fg);
    post.ui = c => { const q = u < qa ? ease(u, 0.2, 0.6) : 0; if (q > 0) { label(c, 'DAYS LATER', 480, q, C_IVORY, 96); text(c, 'BY THE YAMUNA · 2.49.15', 540, 560, { size: 38, font: 'Montserrat', weight: 800, color: C_GOLD, ls: 5, alpha: q, stroke: 6, shadow: 20 }); } };
  },
  6(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 4), bg = BG.gd, cam = { z: lerp(1.05, 1.16, sm(p)), x: lerp(0, 60, sm(p)), y: 120 };
    ganga(ctx, bg, cam, t, null, c => {
      drawFigure(c, CH.sita, P({ eye: blink(t, 4), smile: 0.3, gaze: [0.5, 0] }), { x: 380, y: GANGA_BANK + 230, s: 560, face: 1 }, L_DAWN);
      drawFigure(c, CH.rama, P({ bow: 'B', eye: blink(t, 5), smile: 0.35, gaze: [0.5, 0] }), { x: 560, y: GANGA_BANK + 240, s: 600, face: 1 }, L_DAWN);
      drawFigure(c, CH.lak, P({ bow: 'B', eye: blink(t, 2), smile: 0.35, gaze: [-0.5, 0] }), { x: 760, y: GANGA_BANK + 240, s: 590, face: -1 }, L_DAWN);
    });
    drawLayer(ctx, cam, bg.fg); dim(ctx, 0.3);
    post.ui = c => cards(c, sh, u, [st[0], st[1]], 480, 124, 104);
  },
  7(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
  101(ctx, u, p, sh, t, post) {
    const bg = BG.pal, cam = { z: lerp(1.15, 1.25, p), x: 40, y: 120 };
    palace(ctx, bg, cam, t, c => urmilaAsleep(c, bg, t, MEMORY)); drawLayer(ctx, cam, bg.fg);
    memWash(ctx); dim(ctx, 0.12);
    post.ui = c => (sh.card || []).forEach(([s, col], i) => { const q = TL.short ? 1 : ease(u, 0.15 + i * 0.25, 0.55 + i * 0.25); if (q > 0) textFit(c, s, 540, 560 + i * 124 + (1 - q) * 22, { size: 104, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }); });
  },
};
