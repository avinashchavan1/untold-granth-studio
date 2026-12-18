// ===== Reel M04 — "Lord Krishna Was Not in the Dice Hall" — SHORT40, 8 shots (Mahabharata CE: Sabha 2.60-61; Udyoga 5.58.21) =====
// The taunt (2.60.22-26); the garment appears again and again (2.61.41); the heap, the verse names no one (2.61.48);
// years later Lord Krishna: "she cried Govinda to me when I was far away; this debt never leaves my heart" (5.58.21).
// Looks: krishna, draupadi = owner's picks (Dec 5 2026); Dushasana = minor, Claude's pick (crowned Kaurava prince, olive-green + bronze).
// Dignity: Draupadi is always fully clothed; the cloth is a glowing ribbon that never ends, never her body.
function buildScenes() { BG.court = buildCourt(); BG.pal = buildPalace(); }
Object.assign(CH, { dushasana: { kind: 'man', god: true, skin: '#9a6a4a', skinSh: '#5e3e32', cloth: '#4a5a24', clothSh: '#2a3414', sash: '#b07a2a', hair: '#120c0a' } });
const K_HALL = { rim: '#ffc878', rimA: 0.8, dir: 1, tint: '#2a1020', tintA: 0.22 };
const K_HALL_L = { rim: '#ffc878', rimA: 0.8, dir: -1, tint: '#2a1020', tintA: 0.22 };
const K_DIV = { rim: '#fff0c0', rimA: 1.0, dir: 1, tint: '#3a3a6a', tintA: 0.1 };
const K_NIGHT = { rim: '#b8c8ff', rimA: 0.8, dir: -1, tint: '#0e1236', tintA: 0.3 };
const dim = (ctx, a = 0.3, col = '#05061a') => { ctx.fillStyle = rgba(col, a); ctx.fillRect(0, 0, W, H); };
const cards = (c, sh, u, st, y0 = 250, gap = 120, size = 100) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const label = (c, s, y, q, col = C_GOLD, size = 64) => { if (q > 0) textFit(c, s, 540, y + (1 - q) * 14, { size, weight: 900, color: col, ls: 5, alpha: q, stroke: 8, shadow: 24 }, 900); };
const fig = (c, key, pose, x, y, s, face, light) => drawFigure(c, CH[key], P(Object.assign({ eye: 1 }, pose)), { x, y, s, face }, light);
const set = (ctx, bg, cam, t, mid) => { bg.layers.forEach(L => { if (L !== bg.fg) drawLayer(ctx, cam, L); }); if (mid) withCam(ctx, cam, 0.6, mid); drawLayer(ctx, cam, bg.fg); };
const hall = (ctx, cam, t, mid) => { set(ctx, BG.court, cam, t, c => { torch(c, 120, 900, t, 1, 0.9); torch(c, 960, 900, t, 2, 0.9); mid(c); }); };
const pal = (ctx, cam, t, mid) => { palace(ctx, BG.pal, cam, t, mid); drawLayer(ctx, cam, BG.pal.fg); };
const krishna = (c, x, y, s, face, t, pose = {}, light = K_DIV) => { const f = fig(c, 'krishna', Object.assign({ smile: 0.4, eye: blink(t, 4) }, pose), x, y, s, face, light); peacockFeather(c, f.HC, s, t); return f; };
const draupadi = (c, x, y, s, face, t, pose = {}, light = K_HALL) => fig(c, 'draupadi', Object.assign({ eye: blink(t, 2) }, pose), x, y, s, face, light);
const dush = (c, x, y, s, face, t, pose = {}, light = K_HALL_L) => fig(c, 'dushasana', Object.assign({ eye: blink(t, 5), brow: 0.4, smile: 0 }, pose), x, y, s, face, light);
// the endless garment: a red-and-gold ribbon, waving; k = how much has appeared (0..1)
function sariRibbon(c, pts, w, t, k = 1, col = '#b4201c', bord = '#e6b450') {
  const n = Math.max(2, Math.floor(pts.length * k)); if (n < 3) return;
  const P = pts.slice(0, n).map(([x, y], i) => [x, y + Math.sin(t * 3 + i * 0.5) * w * 0.12]);
  const nrm = P.map((p, i) => { const q = P[Math.min(i + 1, n - 1)], o = P[Math.max(i - 1, 0)], dx = q[0] - o[0], dy = q[1] - o[1], L = Math.hypot(dx, dy) || 1; return [-dy / L, dx / L]; });
  const hw = i => w * 0.5 * (0.75 + 0.25 * Math.sin(i * 0.45 + t * 2));   // the cloth twists a little
  const top = P.map((p, i) => [p[0] + nrm[i][0] * hw(i), p[1] + nrm[i][1] * hw(i)]), bot = P.map((p, i) => [p[0] - nrm[i][0] * hw(i), p[1] - nrm[i][1] * hw(i)]);
  c.save(); c.beginPath(); c.moveTo(top[0][0], top[0][1]); top.forEach(q => c.lineTo(q[0], q[1])); for (let i = n - 1; i >= 0; i--) c.lineTo(bot[i][0], bot[i][1]); c.closePath();
  c.fillStyle = col; c.fill(); c.clip();
  for (let i = 2; i < n; i += 3) stroke(c, top[i][0], top[i][1], bot[i][0], bot[i][1], w * 0.18, '#6e1420', 0.25);   // folds
  for (let i = 0; i < n; i += 2) dab(c, P[i][0], P[i][1], w * 0.05, w * 0.05, 0, '#e6b450', 0.5);                          // gold buti
  c.restore();
  c.lineWidth = w * 0.1; c.strokeStyle = bord; c.lineJoin = 'round';
  [top, bot].forEach(E => { c.beginPath(); c.moveTo(E[0][0], E[0][1]); E.forEach(q => c.lineTo(q[0], q[1])); c.stroke(); });
  const [ex, ey] = P[n - 1]; glow(c, ex, ey, w * 2.4, '#fff0b0', 0.6);
}
const pathPts = (x0, y0, x1, y1, amp, N = 40, ph = 0) => Array.from({ length: N }, (_, i) => { const k = i / (N - 1); return [lerp(x0, x1, k), lerp(y0, y1, k) + Math.sin(k * 9 + ph) * amp]; });
function heap(c, x, y, s, t) { const cols = ['#b4201c', '#e6b450', '#8a1a2a', '#d86a2a', '#b4201c', '#f0d080'];
  for (let i = 0; i < 26; i++) { const a = (i * 2.399) % TAU, rr = (i % 7) / 7; dab(c, x + Math.cos(a) * s * 0.55 * rr, y - s * 0.08 * (1 - rr) - (i % 5) * s * 0.03, s * 0.28, s * 0.08, Math.sin(i) * 0.3, cols[i % cols.length], 0.95); }
  glow(c, x, y - s * 0.15, s * 0.8, '#ffe0a0', 0.25 + 0.08 * Math.sin(t * 2)); }

const SHOTS = {
  // 1 — hook: the hall; Draupadi, hands joined, the glowing endless cloth rising around her. Card from frame 1.
  1(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.06, 1.2, sm(p)), x: lerp(0, -40, sm(p)), y: 80 }; post.divine = 0.35;   // v7: a slow push into the miracle
    hall(ctx, cam, t, c => { glow(c, 540, 1000, 620, '#ffd070', 0.35);
      sariRibbon(c, pathPts(570, 1060, 1180, 380, 70, 50, t * 0.5), 90, t, 1);
      draupadi(c, 480, 1620, 880, 1, t, { gaze: [0.2, -0.6], eye: 0.6, aN: [0.12, 0.12], aF: [0.12, 0.14], handN: 'namaste', handF: 'namaste', smile: 0 }, K_DIV); });
    dim(ctx, 0.3, '#1a0a14');
    post.ui = c => cards(c, sh, u, TL.short ? [-1, -1] : [0.15, 0.45]);
  },
  // 2 — what we have all seen: Lord Krishna appears in the sky and the sari grows (dreamlike tint)
  2(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.0, 1.1, sm(p)), y: 40 }, k = ease(u, 0.4, 3.0); post.divine = 0.7 * k; sfxAt(0.4, 'bless', { g: 0.8 });   // v7: Lord Krishna appears in light
    hall(ctx, cam, t, c => { glow(c, 760, 600, 520, '#fff0c0', 0.45);
      const f = krishna(c, 780, 1240, 640, -1, t, { gaze: [-0.4, 0.3], aN: [0.38, 0.0], handN: 'bless', smile: 0.5 });
      sariRibbon(c, pathPts(f.handN[0], f.handN[1], 380, 1240, 40, 32, t), 50, t, k);
      draupadi(c, 330, 1640, 820, 1, t, { gaze: [0.4, -0.5], eye: 0.8, aN: [0.12, 0.12], aF: [0.12, 0.14], handN: 'namaste', handF: 'namaste' }, K_DIV); });
    dim(ctx, 0.18, '#3a3060');
    post.ui = c => label(c, 'WHAT WE HAVE SEEN', 420, ease(u, 0.3, 0.8), C_IVORY, 56);
  },
  // 3 — the Pandavas lose even Draupadi at dice; Dushasana drags her in and mocks: "call Krishna!" (2.60.22-26)
  3(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), dr = ease(u, st[1] - 0.2, st[1] + 2.0), mk = sm(ease(u, st[1] + 1.4, st[1] + 2.6)), cam = { z: lerp(1.04, 1.1, p) + 0.1 * mk, x: 90 * mk, y: 80 };   // v7: push in on Dushasana's mockery
    sfxAt(st[1] - 0.1, 'cut', { cut: 'whip' }); const sk = u - st[1] - 0.2; post.shake = sk > 0 ? 0.3 * Math.exp(-sk * 3) : 0;
    hall(ctx, cam, t, c => {
      if (dr < 1) { c.save(); c.globalAlpha = 1 - dr;   // the dice board, the Pandavas with heads bowed
        dab(c, 540, 1480, 300, 60, 0, '#6a3a1a'); for (let i = 0; i < 4; i++) dab(c, 420 + i * 80, 1470, 18, 14, 0.3 * i, '#f0e6cc');
        fig(c, 'arjuna', { bowAng: 0.25, eye: 0.3, smile: 0, brow: 0.3 }, 260, 1640, 720, 1, K_HALL); fig(c, 'bhima', { bowAng: 0.2, eye: 0.3, smile: 0, brow: 0.5, handN: 'fist' }, 820, 1640, 760, -1, K_HALL_L); c.restore(); }
      if (dr > 0) { c.save(); c.globalAlpha = dr;
        draupadi(c, lerp(200, 360, dr), 1640, 840, 1, t, { lean: -0.06, brow: 0.4, smile: 0, mouth: 0.25, gaze: [0.4, 0], aN: [0.3, 0.02], handN: 'relaxed' });
        dush(c, 780, 1640, 900, -1, t, { mouth: 0.3 + 0.15 * Math.sin(t * 6), aF: [0.4, 0.05], aN: [0.15, -0.35], handN: 'point', handF: 'fist', lean: 0.05 }); c.restore(); } });
    dim(ctx, 0.3, '#1a0a14');
    post.ui = c => label(c, '"CALL SHRI KRISHNA!"', 420, ease(u, st[1] + 1.6, st[1] + 2.0), '#ff9a8a', 56);
  },
  // 4 — he pulls the garment; another just like it appears, again and again (2.61.40-41, band)
  4(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), k = ease(u, 0.3, st[1] + 2.5), mir = ease(u, st[1], st[1] + 0.8), cam = { z: lerp(1.06, 1.12, p) + 0.1 * sm(mir), x: -70 * sm(mir), y: 90 };
    post.divine = 0.7 * mir; sfxAt(st[1], 'bless', { g: 1 }); post.shock = [{ x: 380, y: 1000, k: (u - st[1]) / 1.0, a: 0.5 }];   // v7: the cloth appears again and again
    hall(ctx, cam, t, c => { glow(c, 360, 1000, 420, '#ffe8a0', 0.3 + 0.35 * mir);
      draupadi(c, 330, 1640, 860, 1, t, { eye: 0.15, gaze: [0, -0.3], aN: [0.12, 0.12], aF: [0.12, 0.14], handN: 'namaste', handF: 'namaste', smile: 0.05 }, K_DIV);
      const pts = pathPts(420, 1180, 900, 1150, 40 + 40 * mir, 44, t * 1.5); sariRibbon(c, pts, 90, t, 0.3 + 0.7 * k);
      dush(c, 900, 1640, 900, -1, t, { lean: -0.08 - 0.05 * Math.sin(t * 5), aN: [0.32, 0.12], aF: [0.3, 0.16], handN: 'hold', handF: 'hold', mouth: 0.2, brow: 0.5 + 0.3 * mir });
      if (mir > 0) for (let i = 0; i < 12; i++) { const q = (t * 0.4 + i / 12) % 1; glow(c, 380 + Math.sin(i * 2) * 120, lerp(1300, 700, q), 18, '#fff0b0', 0.8 * mir * (1 - q)); } });
    dim(ctx, 0.28, '#1a0a14');
    post.ui = c => label(c, 'AGAIN AND AGAIN', 420, ease(u, st[1] + 1.4, st[1] + 1.8));
  },
  // 5 — a heap of cloth; Dushasana sits down, tired and ashamed (2.61.48); the verse does not say who gave it
  5(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.04, 1.16, sm(p)), x: lerp(0, 60, sm(p)), y: 80 };
    hall(ctx, cam, t, c => { heap(c, 600, 1380, 640, t);
      draupadi(c, 300, 1640, 840, 1, t, { eye: 0.7, gaze: [0.2, -0.4], aN: [0.12, 0.12], aF: [0.12, 0.14], handN: 'namaste', handF: 'namaste', smile: 0.1 }, K_DIV);
      dush(c, 880, 1660, 800, -1, t, { sit: 0.8, bowAng: 0.25, eye: 0.4, brow: -0.2, mouth: 0.1, aN: [0.1, 0.25], aF: [0.08, 0.28] }); });
    dim(ctx, 0.28, '#1a0a14');
    post.ui = c => label(c, 'WHO GAVE IT?', 420, ease(u, 0.6, 1.1));
  },
  // 6 — years later, Lord Krishna himself: "she cried 'Govinda!' when I was far away; this debt never leaves my heart" (5.58.21, band)
  6(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), mem = ease(u, st[1] + 0.8, st[1] + 2.2), cam = { z: lerp(1.04, 1.1, p) + 0.08 * sm(ease(u, 0, st[1] + 0.8)), x: 50 * sm(ease(u, 0, st[1] + 0.8)), y: 70 };   // v7: close on Lord Krishna as he remembers
    sfxAt(st[1] + 0.8, 'bless', { g: 0.7 });
    pal(ctx, cam, t, c => {
      if (mem > 0) { c.save(); c.globalAlpha = 0.75 * mem; glow(c, 330, 820, 300, '#ffd8a0', 0.4); draupadi(c, 330, 1180, 520, 1, t, { gaze: [0.3, -0.5], eye: 0.8, mouth: 0.3, aN: [0.12, 0.12], aF: [0.12, 0.14], handN: 'namaste', handF: 'namaste' }, K_DIV); c.restore(); }
      krishna(c, 720, 1660, 900, -1, t, { smile: 0.15, brow: 0.15, gaze: [0.3, 0.1], aN: [0.12, 0.2], handN: 'palm', eye: 0.85 }, K_NIGHT); });
    dim(ctx, 0.15, '#0a0a2a');
    post.ui = c => label(c, '"GOVINDA!"', 420, ease(u, st[1] + 1.4, st[1] + 1.8));
  },
  // 7 — the meaning: he was not in the hall, but her cry reached his heart (a thread of light across the distance)
  7(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.08, 1.14, p), y: 80 }, k = ease(u, 0.4, 2.4); post.divine = 0.5 * k; sfxAt(0.4, 'bless', { g: 0.8 });   // v7: her cry reaches his heart
    pal(ctx, cam, t, c => {
      const pts = pathPts(330, 1050, 760, 1020, 30, 30, t); for (let i = 1; i < Math.floor(30 * k); i++) stroke(c, pts[i - 1][0], pts[i - 1][1], pts[i][0], pts[i][1], 8, '#ffe8a0', 0.8);
      glow(c, 760, 1020, 120, '#ffe8a0', 0.6 * k);
      draupadi(c, 300, 1660, 820, 1, t, { gaze: [0.4, -0.2], smile: 0.3, aN: [0.12, 0.12], aF: [0.12, 0.14], handN: 'namaste', handF: 'namaste' }, K_DIV);
      krishna(c, 790, 1660, 880, -1, t, { smile: 0.45, gaze: [0.35, 0.05], aN: [0.12, 0.2], handN: 'palm' }); });
    dim(ctx, 0.1, '#0a0a2a');
  },
  8(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
