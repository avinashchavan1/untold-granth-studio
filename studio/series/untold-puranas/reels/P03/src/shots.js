// ===== Reel P03 — "Mata Parvati Never Held Lord Shiva's Throat: Neelkanth in the Bhagavata" — SHORT40, 8 shots =====
// Bhagavata 8.7.18-21 (the Halahala rises from the churning, burning the three worlds; the gods run to Lord Shiva), 8.7.37-40 (his words to Bhavani),
// 8.7.41 (she, knowing his power, agreed), 8.7.42 (he took it in his palm and drank), 8.7.43 (it made his throat blue: the good one's ornament).
// Looks: Lord Shiva A + Mata Parvati A = owner's picks (P01, P02). Minor, Claude's picks: Mount Mandara as a dark rocky peak, Vasuki as a great
// teal serpent wound round it, the Halahala as a black-violet smoke with a sickly green-blue rim; two gods (Indra in gold, a deva in green).
// Shot 2 shows the POPULAR telling (Mata Parvati's hands at his throat), labelled as such. No pain on Lord Shiva's face: he drinks calmly (कृपया).
function buildScenes() {
  BG.kl = buildSnowRange(); BG.sky = buildSkyHigh();
  // the Milk Ocean at night under a churning sky (shot 3)
  const r = rng(4107), sky = newLayer(0.05), mid = newLayer(0.6), fg = newLayer(1.25);
  wash(sky.x, r, -M, -M, W + 2 * M, H + 2 * M, [[0, '#070a22'], [.35, '#1a2250'], [.58, '#3a4a86'], [.72, '#8a94c4'], [1, '#d8dcef']], { n: 520, alpha: 0.45, th: [26, 80], len: [240, 700] });
  for (let i = 0; i < 120; i++) dab(sky.x, -M + r() * (W + 2 * M), -M + r() * 800, 1 + r() * 2, 1 + r() * 2, 0, '#eef0ff', 0.2 + r() * 0.5);
  for (let k = 0; k < 16; k++) { const y = 1180 + k * 58; for (let i = 0; i < 14; i++) dab(mid.x, -M + (i + r()) * (W + 2 * M) / 14, y + r() * 20, 70 + r() * 60, 10 + r() * 6, 0, k % 2 ? '#eef0fa' : '#c8cce6', 0.55 + 0.03 * k); }
  for (let i = 0; i < 22; i++) dab(fg.x, -M + r() * (W + 2 * M), 1900 + r() * 220, 220 + r() * 160, 40 + r() * 20, 0, '#f4f4fc', 0.75);
  BG.sea = { layers: [sky, mid, fg], sky, mid, fg };
}
Object.assign(CH, {
  indra: { kind: 'man', god: true, skin: '#e0b088', skinSh: '#a07a6a', cloth: '#f0c040', clothSh: '#b08a20', sash: '#c41e3a', hair: '#120c10' },   // Indra: gold, red sash, crown
  deva: { kind: 'man', god: true, skin: '#d8a070', skinSh: '#9a6a4a', cloth: '#2a9a6a', clothSh: '#1a6a48', sash: '#f0c040', hair: '#120c10' },     // a deva in green and gold
});
const G_WARM = { rim: '#ffe2a8', rimA: 0.85, dir: 1, tint: '#2a2040', tintA: 0.05 };
const G_WARML = { rim: '#ffe2a8', rimA: 0.85, dir: -1, tint: '#2a2040', tintA: 0.05 };
const G_POISON = { rim: '#8ad8ff', rimA: 0.8, dir: 1, tint: '#14204a', tintA: 0.06 };
const cards = (c, sh, u, st, y0 = 250, gap = 120, size = 100) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const label = (c, s, y, q, col = C_GOLD, size = 64) => { if (q > 0) textFit(c, s, 540, y + (1 - q) * 14, { size, weight: 900, color: col, ls: 5, alpha: q, stroke: 8, shadow: 24 }, 900); };
const fig = (c, key, pose, x, y, s, face, light) => drawFigure(c, CH[key], P(Object.assign({ eye: 1 }, pose)), { x, y, s, face }, light);
const set = (ctx, bg, cam, t, mid) => { bg.layers.forEach(L => { if (L !== bg.fg) drawLayer(ctx, cam, L); }); if (mid) withCam(ctx, cam, 0.6, mid); drawLayer(ctx, cam, bg.fg); };
const flash = (ctx, a, col = '#fff6d8') => { if (a > 0) { ctx.fillStyle = rgba(col, Math.min(1, a)); ctx.fillRect(0, 0, W, H); } };

// ---- the gods (locked looks) ----
// k = how blue the throat is (0 before he drinks, 1 after); shine = the jewel-like sparkle of the payoff
const shiva = (c, x, y, s, face, t, pose = {}, light = G_WARM, k = 1, shine = 0) => {
  const f = drawFourArmed(c, 'shiva', x, y, s, face, light, { t, items: ['trishula', 'damaru'], haloCol: '#cfe6ff', pose: Object.assign({ smile: 0.25, eye: blink(t, 4.5) }, pose) });
  neel(c, f, s, face, k, t, shine); shivaMarks(c, f, s, face, t); return f;   // the blue under the serpent and the rudraksha
};
const parvati = (c, x, y, s, face, t, pose = {}, light = G_WARM) => fig(c, 'parvati', Object.assign({ smile: 0.5, eye: blink(t + 2, 4.2) }, pose), x, y, s, face, light);
// the blue throat (8.7.43 यच्चकार गले नीलं): a deep-blue band across the throat, above the serpent, with a soft glow
function neel(c, f, s, face, k, t, shine = 0) {
  if (k <= 0) return; const [hx, hy] = f.HC, nx = f.N[0], ny = f.N[1], cx = lerp(nx, hx, 0.2), cy = lerp(ny, hy, 0.36);
  c.save(); c.globalAlpha = Math.min(1, k);
  glow(c, cx, cy, s * 0.05, '#3a7aff', 0.35 + 0.2 * shine);
  const g = c.createRadialGradient(cx, cy, 0, cx, cy, s * 0.022); g.addColorStop(0, 'rgba(52,96,232,0.95)'); g.addColorStop(0.7, 'rgba(36,70,196,0.85)'); g.addColorStop(1, 'rgba(36,70,196,0)');
  c.fillStyle = g; c.beginPath(); c.ellipse(cx, cy, s * 0.022, s * 0.014, 0, 0, TAU); c.fill();
  if (shine > 0) for (let i = 0; i < 6; i++) { const a = i / 6 * TAU + t * 0.6, L = s * (0.036 + 0.008 * Math.sin(t * 3 + i)); stroke(c, cx + Math.cos(a) * s * 0.024, cy + Math.sin(a) * s * 0.016, cx + Math.cos(a) * L, cy + Math.sin(a) * L * 0.7, s * 0.0025, '#cfe6ff', 0.55 * shine); }
  c.restore();
}
// the Halahala: a black-violet smoke with a green-blue rim; k grows it (0..1), from (x, y) upward and outward
function puff(c, x, y, r, col, a) { const g = c.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, rgba(col, a)); g.addColorStop(0.55, rgba(col, a * 0.6)); g.addColorStop(1, rgba(col, 0)); c.fillStyle = g; c.beginPath(); c.arc(x, y, r, 0, TAU); c.fill(); }
function poisonCloud(c, x, y, k, t, spread = 1) {
  if (k <= 0) return; c.save(); const Hc = 1050 * k;
  for (let i = 0; i < 40; i++) { const v = i / 39, h1 = hash(i * 1.7), h2 = hash(i * 4.3);
    if (v > k * 1.05) continue; const wid = (80 + 520 * v * v) * spread, py = y - v * Hc, px = x + Math.sin(v * 4 + t * 0.6) * 50 + (h1 - 0.5) * 2 * wid, rr = (90 + 170 * v) * (0.7 + 0.5 * h2);
    puff(c, px, py, rr, ['#0c0618', '#1e0c40', '#06201a'][i % 3], 0.72); puff(c, px - rr * 0.25, py - rr * 0.3, rr * 0.45, '#3a1e6a', 0.35);
    if (i % 3 === 0) puff(c, px + rr * 0.35, py - rr * 0.25, rr * 0.55, '#22d8a8', 0.2); }
  glow(c, x, y, 320, '#3affc8', 0.3 * k);   // the sickly light where it boils up from the sea
  for (let i = 0; i < 22; i++) { const h1 = hash(i * 2.9), h2 = hash(i * 5.3), ph = (t * 0.35 + h1) % 1;
    const px = x + (h2 - 0.5) * 900 * spread * k, py = y - ph * Hc; dab(c, px, py, 4 + 4 * h1, 4 + 4 * h1, 0, h1 < 0.5 ? '#5affc8' : '#9ab8ff', 0.75 * k * Math.sin(ph * Math.PI)); }   // embers: it burns
  c.restore();
}
// Mount Mandara: a tall dark rocky peak standing in the ocean (the churning rod)
function mandara(c, x, y, s, t) {
  c.save(); const g = c.createLinearGradient(x - s * 0.3, y - s, x + s * 0.3, y); g.addColorStop(0, '#6a6a8a'); g.addColorStop(0.5, '#3a3a56'); g.addColorStop(1, '#22223a'); c.fillStyle = g;
  c.beginPath(); c.moveTo(x - s * 0.34, y); c.lineTo(x - s * 0.24, y - s * 0.46); c.lineTo(x - s * 0.12, y - s * 0.82); c.lineTo(x - s * 0.03, y - s); c.lineTo(x + s * 0.06, y - s * 0.96); c.lineTo(x + s * 0.14, y - s * 0.8); c.lineTo(x + s * 0.25, y - s * 0.44); c.lineTo(x + s * 0.36, y); c.closePath(); c.fill(); c.restore();
  blob(c, [[x - s * 0.03, y - s], [x + s * 0.06, y - s * 0.96], [x + s * 0.14, y - s * 0.8], [x + s * 0.25, y - s * 0.44], [x + s * 0.36, y], [x + s * 0.12, y], [x + s * 0.04, y - s * 0.5]], '#8a8ab0', 0.35, 0.3);   // moonlit side
  for (let i = 0; i < 12; i++) { const q = i / 11, yy = y - s * (0.12 + 0.72 * q), xx = x + (hash(i * 3.3) - 0.5) * s * 0.36 * (1 - q * 0.8), h = s * 0.07;
    blob(c, [[xx - h * 0.35, yy], [xx, yy - h], [xx + h * 0.35, yy]], i % 2 ? '#1e4a3a' : '#2a5a44', 0.9, 0.2); }   // trees on the slopes
}
// Vasuki wound three times round the mountain; the body runs off both edges (gods on one side, asuras on the other)
function vasuki(c, x, y, s, t) {
  const sw = Math.sin(t * 1.4) * s * 0.02;
  for (let k = 0; k < 3; k++) { const yy = y - s * (0.22 + k * 0.17); c.save(); c.lineCap = 'round';
    c.strokeStyle = '#1e5a56'; c.lineWidth = s * 0.07; c.beginPath(); c.ellipse(x, yy, s * (0.34 - k * 0.06), s * 0.07, 0, 0.05 * Math.PI, 0.95 * Math.PI); c.stroke();
    c.strokeStyle = '#3a9a86'; c.lineWidth = s * 0.04; c.beginPath(); c.ellipse(x, yy - s * 0.008, s * (0.34 - k * 0.06), s * 0.07, 0, 0.1 * Math.PI, 0.9 * Math.PI); c.stroke(); c.restore(); }
  line(c, [[x - s * 0.3, y - s * 0.24], [x - s * 0.7, y - s * 0.2 + sw], [x - s * 1.4, y - s * 0.28]], s * 0.07, '#1e5a56'); line(c, [[x - s * 0.3, y - s * 0.245], [x - s * 0.7, y - s * 0.205 + sw], [x - s * 1.4, y - s * 0.285]], s * 0.04, '#3a9a86');
  line(c, [[x + s * 0.28, y - s * 0.56], [x + s * 0.7, y - s * 0.5 - sw], [x + s * 1.4, y - s * 0.56]], s * 0.07, '#1e5a56'); line(c, [[x + s * 0.28, y - s * 0.565], [x + s * 0.7, y - s * 0.505 - sw], [x + s * 1.4, y - s * 0.565]], s * 0.04, '#3a9a86');
}
// the poison held in Lord Shiva's palm (8.7.42): a swirling dark-blue sphere; a = alpha, r = radius
function poisonOrb(c, x, y, r, t, a = 1) {
  if (a <= 0 || r <= 1) return; c.save(); c.globalAlpha = a;
  glow(c, x, y, r * 2.6, '#3affc8', 0.25); dab(c, x, y, r, r, 0, '#140c2a'); dab(c, x - r * 0.25, y - r * 0.25, r * 0.6, r * 0.5, 0, '#2a1a5a', 0.8);
  for (let i = 0; i < 4; i++) { const a0 = t * 2 + i * 1.6; c.strokeStyle = i % 2 ? '#5ae8c8' : '#6a8aff'; c.lineWidth = Math.max(1, r * 0.06); c.globalAlpha = a * 0.7; c.beginPath(); c.arc(x, y, r * (0.45 + 0.12 * i), a0, a0 + 1.6); c.stroke(); }
  c.restore();
}
// the drops that wisp up from the orb as he drinks
function wisps(c, x0, y0, x1, y1, k, t) { if (k <= 0) return; for (let i = 0; i < 5; i++) { const q = ((t * 0.9 + i / 5) % 1); dab(c, lerp(x0, x1, q) + Math.sin(t * 5 + i) * 10, lerp(y0, y1, q), 14 * (1 - q) + 4, 14 * (1 - q) + 4, 0, '#2a1a5a', 0.6 * k * (1 - q)); } }

const SHOTS = {
  // 1 — hook (card from frame 1): Lord Shiva (right) with the blue throat; Mata Parvati (left) beside him, hands joined — not at his throat
  1(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), cam = { z: lerp(1.04, 1.1, p), y: 40 }; post.ownCam = true;
    set(ctx, BG.kl, cam, t, c => { glow(c, 700, 900, 520, '#bfe0ff', 0.25);
      parvati(c, 300, 1830, 960, 1, t, { gaze: [0.5, 0.1], smile: 0.6, aN: [0.1, 0.12], aF: [0.11, 0.12], handN: 'namaste', handF: 'namaste' }, G_WARM);
      shiva(c, 770, 1830, 1080, -1, t, { gaze: [0.4, 0.15], smile: 0.35, aN: [0.16, -0.06], handN: 'palm', bless: 1 }, G_WARML, 1, 0.4); });
    post.ui = c => { cards(c, sh, u, TL.short ? [-1, -1] : [0.15, 0.45]); label(c, 'THE BHAGAVATA PURANA', 470, ease(u, st[1] + 0.1, st[1] + 0.5), C_GOLD, 58); };
  },
  // 2 — the popular telling: Lord Shiva drinks, Mata Parvati's hands at his throat (labelled THE POPULAR STORY)
  2(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), r = ease(u, st[1] - 0.2, st[1] + 0.8), cam = { z: lerp(1.04, 1.1, p), y: 40 }; post.ownCam = true;
    set(ctx, BG.kl, cam, t, c => {
      const f = shiva(c, 620, 1840, 1080, -1, t, { gaze: [0.3, -0.3], eye: 0.6, aN: [0.11, -0.02], handN: 'palm', head: -0.06 }, G_POISON, 0);
      if (r < 1) poisonOrb(c, f.handN[0], f.handN[1] - 50, 46 * (1 - r), t, 1 - r);
      parvati(c, 330, 1840, 980, 1, t, { gaze: [0.6, -0.1], brow: 0.5, smile: -0.1, aN: [lerp(0.1, 0.27, r), lerp(0.12, -0.11, r)], handN: 'palm', aF: [lerp(0.11, 0.24, r), lerp(0.12, -0.09, r)], handF: 'palm' }, G_WARM); });
    post.ui = c => label(c, 'THE POPULAR STORY', 420, ease(u, 0.3, 0.7), C_GOLD, 66);
  },
  // 3 — the Bhagavata (8.7.18, band): the ocean churned round Mount Mandara with Vasuki; the Halahala rises and spreads over the three worlds
  3(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), k = ease(u, 0.4, st[1] + 0.6), k2 = ease(u, st[1], st[1] + 1.6), cam = { z: lerp(1.02, 1.1, p), y: 30 }; post.ownCam = true;
    set(ctx, BG.sea, cam, t, c => { vasuki(c, 540, 1500, 900, t); mandara(c, 540, 1500, 900, t); vasuki(c, 540, 1500, 900, t);
      poisonCloud(c, 600, 1330, k, t, 1 + 0.7 * k2); });
    if (k2 > 0) { ctx.fillStyle = rgba('#0e2a2a', 0.12 * k2); ctx.fillRect(0, 0, W, H); }
    post.ui = c => { label(c, 'THE BHAGAVATA PURANA', 400, ease(u, 0.2, 0.6) * (1 - ease(u, st[1] - 0.3, st[1])), C_GOLD, 60); label(c, 'HALAHALA', 400, ease(u, st[1] + 0.1, st[1] + 0.5), '#9affd8', 96); };
  },
  // 4 — his words to Mata Parvati (8.7.38, band): the gods with folded hands; Lord Shiva turns to her and resolves to drink
  4(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), r = ease(u, st[1] + 0.3, st[1] + 1.2), cam = { z: lerp(1.03, 1.09, p), y: 40 }; post.ownCam = true;
    set(ctx, BG.kl, cam, t, c => { poisonCloud(c, 1000, 760, 0.6, t, 0.8);
      parvati(c, 330, 1840, 960, 1, t, { gaze: [0.5, 0.0], smile: 0.3, brow: 0.2, aN: [0.1, 0.14], aF: [0.11, 0.14], handN: 'palm', handF: 'palm' }, G_WARM);
      shiva(c, 790, 1840, 1080, -1, t, { gaze: [0.5, 0.05], smile: 0.3, speak: u < st[1] + 3.4, mouth: 0.12, aN: [lerp(0.13, 0.27, r), lerp(0.07, -0.3, r)], handN: 'palm' }, G_WARML, 0); });
    post.ui = c => label(c, 'PROTECT THE HELPLESS', 420, ease(u, st[1] + 0.2, st[1] + 0.6), C_GOLD, 62);
  },
  // 5 — the reveal (8.7.41, band): Mata Parvati, close; she knows his power: she smiles, and raises her hand: yes
  5(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), r = ease(u, st[1], st[1] + 0.7), cam = { z: lerp(1.06, 1.14, p), x: -30, y: 20 }; post.ownCam = true;
    set(ctx, BG.kl, cam, t, c => { glow(c, 440, 900, 600, '#ffe6a0', 0.2 + 0.25 * r);
      shiva(c, 840, 1860, 1000, -1, t, { gaze: [0.6, 0.1], smile: 0.4, aN: [0.13, 0.07], handN: 'palm' }, G_WARML, 0);
      parvati(c, 400, 1880, 1160, 1, t, r < 0.5 ? { gaze: [0.7, 0.0], smile: 0.2, brow: 0.3, aN: [0.1, 0.12], aF: [0.11, 0.12], handN: 'namaste', handF: 'namaste' }
        : { gaze: [0.7, 0.0], smile: 0.75, head: 0.05 * Math.sin(Math.min(1, (u - st[1]) / 0.9) * TAU), aN: [0.18, -0.05], handN: 'palm', bless: 1, aF: [0.11, 0.14], handF: 'relaxed' }, G_WARM); });
    post.ui = c => { label(c, 'AND MATA PARVATI?', 420, ease(u, 0.2, 0.6) * (1 - ease(u, st[1] - 0.2, st[1] + 0.1)), C_IVORY, 66); label(c, 'SHE SAID YES', 420, ease(u, st[1] + 0.2, st[1] + 0.6), C_GOLD, 84); };
  },
  // 6 — he takes the poison in his palm and drinks (8.7.42); the throat turns blue (8.7.43): the build-up's peak
  6(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), D = Math.max(sh.dur || 5, 3), up = ease(u, 0.4, st[1] - 0.6), drink = ease(u, st[1] - 0.9, st[1] - 0.1), blue = ease(u, st[1], st[1] + 0.6);
    const cam = { z: lerp(1.06, 1.22, ease(u, 0, D)), y: lerp(40, -120, ease(u, st[1] - 1, D)) }; post.ownCam = true;
    set(ctx, BG.kl, cam, t, c => { poisonCloud(c, 1000, 760, 0.55 * (1 - drink), t, 0.8);
      const f = shiva(c, 560, 1840, 1100, 1, t, { gaze: [0.2, -0.2], eye: lerp(0.8, 0.25, drink), smile: 0.2, aN: [lerp(lerp(0.2, 0.09, up), 0.16, blue), lerp(lerp(0.05, -0.06, up), -0.06, blue)], handN: 'palm', bless: blue, head: -0.04 * up * (1 - blue) }, G_POISON, blue, blue);
      poisonOrb(c, f.handN[0], f.handN[1] - 46, 58 * (1 - drink), t, 1 - drink);
      wisps(c, f.handN[0], f.handN[1] - 46, f.HC[0] + 20, f.HC[1] + 60, up * (1 - drink), t); });
    flash(ctx, 0.85 * (ease(u, st[1] - 0.05, st[1] + 0.1) - ease(u, st[1] + 0.1, st[1] + 0.6)), '#cfe2ff');
    post.ui = c => label(c, 'ONLY A BLUE THROAT', 420, ease(u, st[1] + 0.4, st[1] + 0.8), '#9ac8ff', 72);
  },
  // 7 — payoff (8.7.43, band): the blue throat shines like a jewel; Mata Parvati smiles beside him; the gods bow. NEELKANTH
  7(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.04, 1.1, p), y: 40 }; post.ownCam = true;
    set(ctx, BG.kl, cam, t, c => { glow(c, 640, 900, 640, '#bfe0ff', 0.3);
      for (let i = 0; i < 18; i++) { const h1 = hash(i * 2.1), ph = (t * 0.12 + h1) % 1; dab(c, 80 + h1 * 920, 200 + ph * 1300, 5, 5, 0, '#e6f0ff', 0.6 * Math.sin(ph * Math.PI)); }
      parvati(c, 290, 1840, 960, 1, t, { gaze: [0.6, 0.1], smile: 0.8, aN: [0.1, 0.12], aF: [0.11, 0.12], handN: 'namaste', handF: 'namaste' }, G_WARM);
      shiva(c, 690, 1840, 1080, -1, t, { gaze: [0.2, 0.1], smile: 0.55, aN: [0.16, -0.06], handN: 'palm', bless: 1 }, G_WARML, 1, 1); });
    post.ui = c => label(c, 'NEELKANTH', 420, ease(u, 0.6, 1.0), '#9ac8ff', 110);
  },
  8(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
