// ===== Reel M02 — "Kansa Was Not Mata Devaki's Own Brother" — SHORT40, 8 shots (Harivamsha CE 27.25-28; Bhagavata 9.24.21-24, 10.1.30, 10.1.34) =====
// Ahuka's two sons Devaka and Ugrasena (HV 27.25); Devaki is Devaka's daughter (27.26-27); Kansa the eldest of Ugrasena's nine (27.28):
// paternal cousins. The Bhagavata still calls her his sister: he drives her wedding chariot "to please his sister" (10.1.30); the voice (10.1.34).
// Looks: kansa, devaki, vasudeva = owner's picks (M01); ahuka, devaka, ugrasena = minor, Claude's pick (art/chars.js). No gore.

function buildScenes() { BG.pal = buildPalace(); BG.dawn = buildDawn(); BG.ms = buildManuscript(); }
const PF = PAL_FLOOR;
const M2_LAMP = { rim: '#ffc878', rimA: 0.9, dir: 1, tint: '#3a1830', tintA: 0.18 };
const M2_DAY = { rim: '#fff0c8', rimA: 0.75, dir: 1, tint: '#6a4a2a', tintA: 0.06 };
const M2_NIGHT = { rim: '#b8c8ff', rimA: 0.8, dir: -1, tint: '#0e1236', tintA: 0.35 };
const MEMORY = { rim: '#ffb0a0', rimA: 0.7, dir: 1, tint: '#5a1a1a', tintA: 0.3 };
const dim = (ctx, a = 0.3) => { ctx.fillStyle = rgba('#05061a', a); ctx.fillRect(0, 0, W, H); };
const label = (c, s, x, y, q, col = C_GOLD, size = 56) => { if (q > 0) textFit(c, s, x, y + (1 - q) * 14, { size, weight: 900, color: col, ls: 5, alpha: q, stroke: 8, shadow: 24 }, 460); };
const sub = (c, s, y, q, col = C_IVORY) => { if (q > 0) text(c, s, 540, y, { size: 40, font: 'Montserrat', weight: 800, color: col, ls: 5, alpha: q, stroke: 6, shadow: 20 }); };
const cards = (c, sh, u, st, y0 = 430, gap = 124, size = 106) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const fig = (c, key, pose, x, y, s, face, light) => drawFigure(c, CH[key], P(Object.assign({ eye: 1 }, pose)), { x, y, s, face }, light);
const pal = (ctx, cam, t, mid) => { const bg = BG.pal; palace(ctx, bg, cam, t, mid); drawLayer(ctx, cam, bg.fg); };
function nightSky(ctx, t, a = 1) {
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, rgba('#05061a', 0.95 * a)); g.addColorStop(0.6, rgba('#141436', 0.8 * a)); g.addColorStop(1, rgba('#1a1430', 0.6 * a)); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  for (let i = 0; i < 140; i++) { const x = hash(i * 3.3) * W, y = hash(i * 7.1) * H * 0.7, tw = 0.5 + 0.5 * Math.sin(t * 2 + i); dab(ctx, x, y, 2 + hash(i) * 2.5, 2 + hash(i) * 2.5, 0, '#fff4d8', a * (0.3 + 0.6 * tw)); }
}
// the family tree, drawn line by line (k: 0..1 per row)
function tree(c, k1, k2, k3, k4, t) {
  const node = (s, x, y, q, col = C_IVORY, size = 58) => { if (q <= 0) return; c.save(); c.globalAlpha = q; c.fillStyle = rgba('#05061a', 0.72); c.beginPath(); c.roundRect(x - 185, y - 54, 370, 92, 20); c.fill(); c.strokeStyle = rgba(C_GOLD, 0.8); c.lineWidth = 3; c.beginPath(); c.roundRect(x - 185, y - 54, 370, 92, 20); c.stroke(); c.restore(); textFit(c, s, x, y + 16, { size, weight: 900, color: col, ls: 4, alpha: q, stroke: 6, shadow: 18 }, 340); };
  const line = (x0, y0, x1, y1, q, dash = false) => { if (q <= 0) return; c.save(); c.strokeStyle = rgba(C_GOLD, 0.9); c.lineWidth = 6; if (dash) c.setLineDash([18, 14]); c.beginPath(); c.moveTo(x0, y0); c.lineTo(lerp(x0, x1, q), lerp(y0, y1, q)); c.stroke(); c.restore(); };
  node('KING AHUKA', 540, 520, k1);
  line(540, 565, 340, 760, k2); line(540, 565, 740, 760, k2);
  node('DEVAKA', 340, 810, k2); node('UGRASENA', 740, 810, k2);
  line(340, 855, 340, 1060, k3); line(740, 855, 740, 1060, k3);
  node('MATA DEVAKI', 340, 1110, k3, C_GOLD, 46); node('KANSA', 740, 1110, k3, '#ff9a8a');
  line(525, 1110, 555, 1110, k4, true);
  if (k4 > 0) { glow(c, 540, 1110, 260, '#ffd890', 0.25 * k4); textFit(c, 'COUSINS', 540, 1290 + (1 - k4) * 20, { size: 120, weight: 900, color: C_GOLD, ls: 8, alpha: k4, stroke: 10, shadow: 34 }, 980); }
}
// the bridal chariot on the road (Kansa holds the reins; the bride and Vasudeva ride behind him)
function weddingRide(c, t, x, y, s, light, kansaPose = {}) {
  const bob = Math.sin(t * 7) * 6;
  fig(c, 'vasudeva', { smile: 0.5, gaze: [-0.4, 0], eye: blink(t, 5) }, x + s * 0.42, y - s * 0.08 + bob, s * 0.82, -1, light);
  fig(c, 'devaki', { smile: 0.6, gaze: [-0.4, 0], eye: blink(t + 1, 4), aN: [0.1, 0.14], aF: [0.1, 0.16] }, x + s * 0.12, y - s * 0.08 + bob, s * 0.76, -1, light);
  chariot(c, x + s * 0.2, y + s * 0.02 + bob, s * 0.62, -1, '#a87a2a', '#c41e1e');
  const f = fig(c, 'kansa', Object.assign({ smile: 0.35, gaze: [-0.5, 0], brow: 0.1, eye: blink(t + 2, 5), aN: [0.5, -0.1], aF: [0.45, -0.05], handN: 'hold', handF: 'hold' }, kansaPose), x - s * 0.22, y - s * 0.04 + bob, s * 0.92, -1, light);
  c.save(); c.strokeStyle = '#d8a850'; c.lineWidth = 7; [f.handN, f.handF].forEach(h => { c.beginPath(); c.moveTo(h[0], h[1]); c.quadraticCurveTo(h[0] - 160, h[1] + 40, -60, h[1] + 70); c.stroke(); }); c.restore();   // the reins, to horses off frame
  for (let i = 0; i < 10; i++) { const dx = ((t * 260 + i * 120) % 1200) - 100; dab(c, x + s * 0.6 - dx * 0.3, y + 30 + hash(i) * 20, 40 + hash(i * 2) * 30, 14, 0, '#c8a070', 0.18); }   // dust
}

const SHOTS = {
  // 1 — hook: Kansa in his lamp-lit hall; Mata Devaki behind him; the card from frame 1
  1(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.16, 1.24, p), x: 0, y: 60 };   // QA: heads clear of the hook card
    pal(ctx, cam, t, c => {
      fig(c, 'devaki', { gaze: [-0.4, 0], eye: blink(t, 4), smile: 0.1 }, 790, PF - 20, 520, -1, M2_LAMP);
      fig(c, 'kansa', { gaze: [0.5, -0.05], brow: 0.5, smile: -0.05, eye: blink(t, 5), aN: [0.12, 0.16], aF: [0.1, 0.18] }, 340, PF, 700, 1, M2_LAMP);
    });
    dim(ctx, 0.25);
    post.ui = c => cards(c, sh, u, TL.short ? [-1, -1] : [0.15, 0.45], 400, 124, 108);
  },
  // 2 — what we all heard: Kansa looming over his "own sister" (memory red)
  2(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), cam = { z: lerp(1.2, 1.3, p), x: 20, y: 240 }, k = ease(u, st[1] - 0.2, st[1] + 1.0);
    pal(ctx, cam, t, c => {
      fig(c, 'devaki', { gaze: [-0.4, -0.2], brow: -0.3, eye: blink(t, 3), smile: -0.3, aN: [0.3, -0.1], aF: [0.25, -0.05], head: 0.06 }, 740, PF - 10, 540, -1, MEMORY);
      fig(c, 'kansa', { gaze: [0.5, 0.1], brow: lerp(0.4, 0.9, k), smile: -0.2, eye: blink(t, 5), aN: [lerp(0.12, 0.5, k), lerp(0.16, -0.3, k)], aF: [0.1, 0.18], handN: 'palm' }, 360, PF + 10, 720, 1, MEMORY);
    });
    ctx.fillStyle = rgba('#5a1010', 0.22); ctx.fillRect(0, 0, W, H); dim(ctx, 0.15);
    post.ui = c => sub(c, '"HIS OWN SISTER"', 380, ease(u, st[1] - 0.1, st[1] + 0.3), '#ffb0a0');
  },
  // 3 — the Harivamsha's family tree: old King Ahuka and his two sons (band: HV 27.25)
  3(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), cam = { z: lerp(1.1, 1.18, p), x: 0, y: 160 }, k = ease(u, st[1] - 0.2, st[1] + 0.8);
    pal(ctx, cam, t, c => {
      fig(c, 'ahuka', act([[0, 'stand', { sit: 1, gaze: [0, 0], smile: 0.3, eye: blink(t, 6), aN: [0.1, 0.2], aF: [0.1, 0.2] }], [st[1] + 0.2, 'stand', { sit: 1, gaze: [0, 0], smile: 0.3, aN: [0.1, 0.2], aF: [0.1, 0.2] }], [st[1] + 0.8, 'bless', { sit: 1, gaze: [-0.3, 0.1], aF: [0.1, 0.2] }]], u), 540, PF - 40, 620, 1, M2_LAMP);   // acting: the old king blesses his sons
      if (k > 0) { c.save(); c.globalAlpha = k;
        fig(c, 'devaka', { gaze: [0.4, 0], smile: 0.3, eye: blink(t + 1, 5) }, 200, PF + 40, 600, 1, M2_LAMP);
        fig(c, 'ugrasena', { gaze: [-0.4, 0], smile: 0.2, eye: blink(t + 2, 5) }, 880, PF + 40, 600, -1, M2_LAMP); c.restore(); }
    });
    dim(ctx, 0.2);
    post.ui = c => { label(c, 'KING AHUKA', 540, 400, ease(u, 0.3, 0.7), C_GOLD, 72); label(c, 'DEVAKA', 220, 560, k, C_IVORY); label(c, 'UGRASENA', 860, 560, k, C_IVORY); sub(c, 'TWO BROTHERS', 660, k, C_GOLD); };
  },
  // 4 — each brother's child: Devaka with Mata Devaki, Ugrasena with Kansa (band: HV 27.28)
  4(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), a = ease(u, 0.1, 0.6), b = ease(u, st[1] - 0.2, st[1] + 0.5), pan = ease(u, st[1] - 0.4, st[1] + 0.8);
    const cam = { z: lerp(1.12, 1.16, p) + 0.08, x: lerp(-150, 150, pan), y: 180 }; post.ownCam = true;   // story camera: on Mata Devaki's family, then across to Kansa's
    pal(ctx, cam, t, c => {
      c.save(); c.globalAlpha = a;
      fig(c, 'devaka', { gaze: [0.4, 0], smile: 0.4, eye: blink(t, 5), aN: [0.2, 0.04], handN: 'palm' }, 120, PF + 10, 560, 1, M2_LAMP);
      fig(c, 'devaki', { gaze: [-0.3, 0], smile: 0.5, eye: blink(t + 1, 4) }, 330, PF + 30, 520, -1, M2_LAMP); c.restore();
      c.save(); c.globalAlpha = b;
      fig(c, 'kansa', { gaze: [0.3, 0], brow: 0.3, smile: 0.1, eye: blink(t + 2, 5) }, 740, PF + 40, 600, 1, M2_LAMP);
      fig(c, 'ugrasena', { gaze: [-0.4, 0], smile: 0.2, eye: blink(t + 3, 5), aN: [0.2, 0.04], handN: 'palm' }, 960, PF + 10, 560, -1, M2_LAMP); c.restore();
    });
    dim(ctx, 0.2);
    post.ui = c => { label(c, "DEVAKA'S DAUGHTER", 260, 470, a, C_GOLD, 46); label(c, "UGRASENA'S SON", 820, 470, b, '#ff9a8a', 46); };
  },
  // 5 — the reveal: the tree drawn out, a dotted line between them: COUSINS
  5(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), bg = BG.ms, cam = { z: lerp(1.04, 1.1, p), y: 10 };
    drawLayer(ctx, cam, bg.bg); drawLayer(ctx, cam, bg.ms); withCam(ctx, cam, 0.8, c => flame(c, bg.lamp[0], bg.lamp[1], 26, t, 3)); dim(ctx, 0.45);
    const s1 = TL.short ? 1.4 : st[1];   // short cut keeps only the 2nd sentence: the tree is drawn fast, COUSINS lands on 'चचेरा'
    tree(ctx, ease(u, 0.0, 0.3), ease(u, 0.2, 0.6), ease(u, 0.5, s1 - 0.1), ease(u, s1 + 0.2, s1 + 0.6), t);   // the tree IS the art (a short keeps no overlay titles after the hook)
  },
  // 6 — yet the Bhagavata calls her his sister: Kansa drives her wedding chariot himself (band: Bhagavata 10.1.30)
  6(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), bg = BG.dawn, cam = { z: lerp(1.1, 1.16, p), x: lerp(-20, 20, p), y: 140 };
    drawLayer(ctx, cam, bg.sky); drawLayer(ctx, cam, bg.far); drawLayer(ctx, cam, bg.mid);
    withCam(ctx, cam, 0.9, c => { glow(c, 540, 900, 600, '#ffe0a0', 0.18); weddingRide(c, t, 540, 1420, 700, M2_DAY); petals(c, t, 9, 26, ease(u, 0.3, 1.2)); });
    drawLayer(ctx, cam, bg.fg);
    post.ui = c => sub(c, 'HER WEDDING DAY', 380, ease(u, st[1] - 0.2, st[1] + 0.3), C_GOLD);
  },
  // 7 — the voice from the sky; love turns to fear (Bhagavata 10.1.34)
  7(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), bg = BG.dawn, dark = ease(u, 0.0, 0.8), fear = ease(u, st[1] - 0.3, st[1] + 0.8);
    const shake = (1 - ease(u, 0.2, 1.4)) * 8, cam = { z: lerp(1.2, 1.3, p) + 0.18 * fear, x: Math.sin(t * 50) * shake - 150 * fear, y: 200 - 60 * fear };
    post.ownCam = true; post.divine = 0.6 * dark * (1 - fear); sfxAt(0.1, 'thunder'); post.shock = [{ x: 540, y: 300, k: (u - 0.1) / 1.0, a: 0.6 }];   // v7: the voice from the sky; then a close-up on Kansa as love turns to fear
    drawLayer(ctx, cam, bg.sky); drawLayer(ctx, cam, bg.far); nightSky(ctx, t, 0.75 * dark); drawLayer(ctx, cam, bg.mid);
    withCam(ctx, cam, 0.9, c => { glow(c, 540, 300, 520, '#c8d8ff', 0.35 * dark * (0.7 + 0.3 * Math.sin(t * 9))); weddingRide(c, t * 0.3, 540, 1420, 720, M2_NIGHT, { gaze: [lerp(-0.5, 0.4, fear), lerp(-0.6, 0, fear)], head: lerp(-0.14, 0.02, fear), brow: lerp(0.2, 0.9, fear), smile: lerp(-0.1, -0.35, fear) }); });
    drawLayer(ctx, cam, bg.fg); dim(ctx, 0.15);
    post.flash = 0.5 * ease(u, 0.05, 0.15) * (1 - ease(u, 0.15, 0.9)); post.flashCol = '#dfe8ff';
    post.ui = c => { const q = ease(u, 0.3, 0.7) * (1 - ease(u, st[1] - 0.3, st[1])); if (q > 0) { text(c, 'HER EIGHTH CHILD', 540, 400, { size: 84, weight: 900, color: C_IVORY, ls: 5, alpha: q, stroke: 9, shadow: 30 }); sub(c, 'WILL KILL YOU', 490, q, C_GOLD); }
      const q2 = ease(u, st[1] + 0.4, st[1] + 0.9); if (q2 > 0) textFit(c, 'LOVE TURNED TO FEAR', 540, 420, { size: 80, weight: 900, color: '#ff9a8a', ls: 5, alpha: q2, stroke: 9, shadow: 30 }, 980); };
  },
  8(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
