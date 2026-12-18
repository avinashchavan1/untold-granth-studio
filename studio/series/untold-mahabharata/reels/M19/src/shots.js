// ===== Reel M19 — "Arjuna Forgot the Gita" — SHORT40, 8 shots =====
// Mahabharata CE Ashvamedhika 14.15.5-9 (after the war, Lord Krishna and Arjuna in the beautiful assembly hall of Indraprastha; Arjuna grieving
// his son), 14.16.5-7 (Arjuna: all you told me then is lost to me; tell it again), 14.16.10-12 (Lord Krishna, greatly displeased: I cannot say it
// again like that, in full; I spoke it united in yoga; I will tell an ancient story instead = the Anugita). Research: research/M19_arjuna_forgot.md.
// Looks: Lord Krishna (krishna_a), Arjuna (arjuna_b) = owner's picks. No new characters. Sets: Kurukshetra at sunrise (M13/M18) for the memory
// of the Gita (shot 2); the library court as Indraprastha's hall (shots 1, 3-7).
function buildScenes() {
  // the plain of Kurukshetra at sunrise, before the first arrow: a clear dawn sky, low far hills, a wide dusty field
  const r = rng(1313), sky = newLayer(0.05), far = newLayer(0.25), mid = newLayer(0.6), fg = newLayer(1.25);
  wash(sky.x, r, -M, -M, W + 2 * M, HORIZON + M + 60, [[0, '#18204a'], [.35, '#3e3a78'], [.6, '#9a5a7a'], [.8, '#e48a5a'], [.93, '#f8b868'], [1, '#ffe0a0']], { n: 520, alpha: 0.45, th: [26, 80], len: [240, 700] });
  for (let i = 0; i < 9; i++) { const cy = 220 + r() * (HORIZON - 380), cx = r() * W, L = 300 + r() * 420, k0 = cy / HORIZON; for (let k = 0; k < 4; k++) stroke(sky.x, cx - L / 2 + r() * 60, cy + k * 8, cx + L / 2 - r() * 60, cy + k * 8, 14 + r() * 12, k > 1 ? mix('#ffb07a', '#ffe2b8', k0) : '#5a4a7a', 0.28, (r() - .5) * .04); }
  glow(sky.x, 780, HORIZON - 30, 300, '#ffe6a8', 0.5); dab(sky.x, 780, HORIZON - 30, 56, 56, 0, '#fff2c8', 0.95);   // the sun just up
  [['#7a5a7a', 70, 0.8, 0], ['#5a4466', 40, 1.2, -6]].forEach(([col, amp, rough, k]) => { const pts = ridge(r, -M, W + M, HORIZON + 10 - k, amp, 24, rough), x = far.x; x.beginPath(); x.moveTo(-M, HORIZON + 90); pts.forEach(q => x.lineTo(q[0], q[1])); x.lineTo(W + M, HORIZON + 90); x.closePath(); x.fillStyle = col; x.fill(); });
  wash(mid.x, r, -M, HORIZON + 30, W + 2 * M, H + M - HORIZON, [[0, '#c08a5e'], [.25, '#946048'], [.6, '#603e32'], [1, '#2c1e1c']], { n: 420, alpha: 0.5, th: [14, 44], len: [120, 420] });
  for (let i = 0; i < 50; i++) { const px = -M + r() * (W + 2 * M), py = HORIZON + 120 + Math.pow(r(), 0.8) * 800; dab(mid.x, px, py, 40 + r() * 70, 8 + r() * 10, 0, jit('#6a4232', r, 8), 0.35); }
  const f = fg.x; for (let i = 0; i < 140; i++) { const px = -M + r() * (W + 2 * M), py = H + 40 + r() * 60, hh = 50 + r() * 110; stroke(f, px, py, px + (r() - .5) * 80, py - hh, 6 + r() * 9, jit('#1a120e', r, 6), 1, (r() - .5) * .5); }
  BG.court = buildCourt();
  BG.kuru = { layers: [sky, far, mid, fg], sky, far, mid, fg };
}
// the low sun is on the right: every figure takes its rim light from that side
const K_SUN = { rim: '#ffd8a8', rimA: 0.9, dir: 1, tint: '#4a2a3a', tintA: 0.08 };
const dim = (ctx, a = 0.3, col = '#05061a') => { ctx.fillStyle = rgba(col, a); ctx.fillRect(0, 0, W, H); };
const cards = (c, sh, u, st, y0 = 250, gap = 120, size = 100) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const fig = (c, key, pose, x, y, s, face, light = K_SUN) => drawFigure(c, CH[key], P(Object.assign({ eye: 1 }, pose)), { x, y, s, face }, light);
const set = (ctx, bg, cam, t, mid) => { bg.layers.forEach(L => { if (L !== bg.fg) drawLayer(ctx, cam, L); }); if (mid) withCam(ctx, cam, 0.6, mid); drawLayer(ctx, cam, bg.fg); };
const krishna = (c, x, y, s, face, t, pose = {}) => { const f = fig(c, 'krishna', Object.assign({ smile: 0.3, eye: blink(t, 4) }, pose), x, y, s, face); peacockFeather(c, f.HC, s, t); return f; };
const arjuna = (c, x, y, s, face, t, pose = {}) => fig(c, 'arjuna', Object.assign({ eye: blink(t + 1.3, 3.6) }, pose), x, y, s, face);
function banner(c, x, y, s, t, seed, col = '#b8261e') { stroke(c, x, y + s * 0.9, x, y - s * 0.9, s * 0.04, '#3a2a1a', 1); const w = Math.sin(t * 2 + seed) * s * 0.04; blob(c, [[x, y - s * 0.9], [x + s * 0.7, y - s * 0.82 + w], [x + s * 0.62, y - s * 0.56 + w], [x, y - s * 0.5]], col, 0.95, 0.2); }
// a rank of the Kaurava army across the field (y = their feet, s = soldier size: smaller = further), a banner every few soldiers
function ranks(c, y, n, s, t, seed, o = {}) {
  for (let i = 0; i < n; i++) { const x = -60 + (i + 0.5) * (W + 120) / n + (hash(seed + i) - 0.5) * 24, yy = y + (hash(seed + i * 3) - 0.5) * 12;
    soldier(c, x, yy, s, t, seed + i, { col: o.col || '#3a2430', shield: o.shield || '#9a6a3a', helm: '#8a7a6a' });
    if (i % (o.every || 6) === 3) banner(c, x + s * 0.3, yy - s * 1.9, s, t, seed + i, o.flag || (i % 2 ? '#b8261e' : '#d8782a')); }
}
const army = (c, t, k = 1) => { ranks(c, 990, 34, 46 * k, t, 3); ranks(c, 1040, 28, 60 * k, t, 9, { every: 4 }); };
const L_COURT = { rim: '#ffe6b0', rimA: 0.8, dir: 1, tint: '#3a2a14', tintA: 0.05 };
const fc = (c, key, pose, x, y, s, face) => fig(c, key, pose, x, y, s, face, L_COURT);
const kc = (c, x, y, s, face, t, pose = {}) => { const f = fc(c, 'krishna', Object.assign({ smile: 0.3, eye: blink(t, 4) }, pose), x, y, s, face); peacockFeather(c, f.HC, s, t); return f; };
const ac = (c, x, y, s, face, t, pose = {}) => fc(c, 'arjuna', Object.assign({ eye: blink(t + 1.3, 3.6) }, pose), x, y, s, face);
const XF = {};
function over(ctx, a, draw, key = 'a') {
  if (a <= 0) return; if (a >= 1) { draw(ctx); return; }
  const cv = ctx.canvas; let b = XF[key]; if (!b || b.width !== cv.width || b.height !== cv.height) b = XF[key] = mk(cv.width, cv.height);
  const o = b.getContext('2d'); o.setTransform(1, 0, 0, 1, 0, 0); o.globalAlpha = 1; o.globalCompositeOperation = 'source-over'; o.clearRect(0, 0, b.width, b.height); o.setTransform(ctx.getTransform()); draw(o);
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = a; ctx.drawImage(b, 0, 0); ctx.restore();
}
// golden words of the Gita drifting up and fading from beside Arjuna's head (the forgetting): they start to the side of the head, never cross the face
const WORDS = ['कर्म', 'योग', 'धर्म', 'आत्मा', 'ज्ञान', 'भक्ति'];
function fading(c, hc, s, t, k = 1, side = 1) {
  if (k <= 0) return;
  WORDS.forEach((w, i) => { const cyc = 3.6, ph = ((t + i * cyc / WORDS.length) % cyc) / cyc;
    const x = hc[0] + side * s * (0.14 + 0.05 * (i % 3) + 0.06 * ph), y = hc[1] + s * (0.04 - 0.14 * ph), a = k * Math.sin(Math.PI * ph) * (1 - ph * 0.6);
    if (a > 0.02) textFit(c, w, x, y, { size: s * 0.045, weight: 700, color: '#ffe6a0', alpha: a, stroke: 4, shadow: 20, font: 'Mukta' }, 400); });
}
// a palm-leaf book (pothi) held between the hands
function pothi(c, a, b, s) {
  const x = (a[0] + b[0]) / 2, y = (a[1] + b[1]) / 2 - s * 0.01, w = s * 0.2, h = s * 0.05;
  c.save(); c.translate(x, y); c.rotate(-0.06);
  c.fillStyle = '#7a4a22'; c.fillRect(-w / 2 - s * 0.006, -h / 2 - s * 0.006, w + s * 0.012, h + s * 0.012);
  c.fillStyle = '#e8cc8a'; c.fillRect(-w / 2, -h / 2, w, h);
  c.strokeStyle = 'rgba(90,60,30,0.55)'; c.lineWidth = s * 0.0025; for (let i = 1; i < 5; i++) { c.beginPath(); c.moveTo(-w / 2 + s * 0.012, -h / 2 + i * h / 5); c.lineTo(w / 2 - s * 0.012, -h / 2 + i * h / 5); c.stroke(); }
  c.fillStyle = '#b8261e'; c.fillRect(-s * 0.004, -h / 2 - s * 0.01, s * 0.008, h + s * 0.02);
  c.restore();
}
const lamp = (c, x, y, s, t) => { c.save(); c.globalCompositeOperation = 'lighter'; glow(c, x, y - s * 0.6, s * 3, '#ffc070', 0.22); c.restore(); dab(c, x, y, s * 0.5, s * 0.18, 0, '#c89a40'); dab(c, x, y - s * 0.45, s * 0.12, s * 0.3, 0, '#ffd070', 0.95); dab(c, x, y - s * 0.4, s * 0.06, s * 0.16, 0, '#fff6d0'); stroke(c, x, y, x, y + s * 4, s * 0.16, '#8a6020'); };
const hall = (ctx, cam, t, mid) => set(ctx, BG.court, cam, t, c => { lamp(c, 120, 1180, 46, t); lamp(c, 960, 1180, 46, t); mid(c); });

const SHOTS = {
  // 1 — hook (also the loop target): Arjuna in the hall, hand at his chin, puzzled; the golden words of the Gita drift away from him. Card from frame 1.
  1(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.03, 1.08, p), x: -10 * p, y: 30 - 20 * p }; post.ownCam = true;
    hall(ctx, cam, t, c => {
      kc(c, 860, 1880, 900, -1, t, { gaze: [-0.5, 0.1], brow: 0.3, smile: 0.2 });
      const f = ac(c, 380, 2010, 1300, 1, t, Object.assign({}, ACT.think, { aN: [0.1, -0.03], brow: 0.7, gaze: [0.5, -0.45], smile: -0.15, eye: blink(t + 1.3, 3.6) * 0.95 }));
      fading(c, f.HC, 1300, t, 1, 1); });
    post.ui = c => cards(c, sh, u, TL.short ? [-1, -1] : [0.15, 0.45]);
  },
  // 2 — the belief: at Kurukshetra Arjuna heard the Gita and (everyone thinks) became wise forever: he stands with folded hands, a golden light
  2(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.02, 1.07, p), x: 20 * p, y: 30 }; post.ownCam = true;
    set(ctx, BG.kuru, cam, t, c => {
      army(c, t);
      c.save(); c.globalCompositeOperation = 'lighter'; glow(c, 540, 860, 620, '#ffd890', 0.24); c.restore();
      arjuna(c, 300, 1830, 1040, 1, t, Object.assign({}, ACT.namaste, { gaze: [0.6, -0.15], brow: 0.1, smile: 0.45 }));
      krishna(c, 780, 1830, 1060, -1, t, Object.assign({}, ACT.bless, { bless: 0, gaze: [-0.5, 0.15], brow: 0.1, smile: 0.5 })); });
    dim(ctx, 0.04);
  },
  // 3 — after the war: the hall of Indraprastha, the two friends together; Arjuna turns to Lord Krishna and begins to speak
  3(ctx, u, p, sh, t, post) {
    const sp = ease(u, sh.speech - 1.6, sh.speech - 0.9);
    const cam = { z: lerp(1.0, 1.06, p), x: 30 * p, y: 40 - 30 * p }; post.ownCam = true;
    hall(ctx, cam, t, c => {
      ac(c, 300, 1820, 1000, 1, t, Object.assign({}, sp > 0.5 ? ACT.explain : {}, { gaze: [0.6, -0.1], brow: 0.5, smile: lerp(0.1, -0.1, sp), head: 0.04 }));
      kc(c, 780, 1820, 1020, -1, t, { gaze: [-0.55, 0.05], brow: 0.2, smile: 0.35 }); });
  },
  // 4 — 14.16.6 (band): "all you told me then, I have forgotten": a hand on his heart, then folded hands: tell me again
  4(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), nm = ease(u, st[1] - 0.2, st[1] + 0.4);
    const cam = { z: lerp(1.04, 1.1, p), x: -30 * p, y: 50 - 40 * p }; post.ownCam = true;
    hall(ctx, cam, t, c => {
      kc(c, 800, 1830, 1000, -1, t, { gaze: [-0.55, 0.1], brow: lerp(0.2, 0.45, p), smile: lerp(0.3, 0.05, p) });
      ac(c, 320, 1880, 1100, 1, t, Object.assign({}, nm > 0.5 ? ACT.namaste : ACT.heart, { speak: u > 0.1 && u < sh.speech, gaze: [0.6, -0.1], brow: 0.65, smile: -0.2, head: 0.06, eye: blink(t + 1.3, 3.6) * 0.9 })); });
  },
  // 5 — 14.16.10-11 (band), the reveal: Lord Krishna, displeased, close; his raised palm: "I cannot say it again like that, in full"
  5(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), up = ease(u, st[1] - 0.2, st[1] + 0.4);
    const cam = { z: lerp(1.03, 1.08, p), x: 10 * p, y: 30 }; post.ownCam = true;
    hall(ctx, cam, t, c => {
      kc(c, 640, 2040, 1380, -1, t, Object.assign({}, up > 0.5 ? ACT.explain : {}, { speak: u > st[1] && u < sh.speech, aN: [0.22, lerp(0.1, -0.06, up)], handN: 'palm', gaze: [-0.4, 0.1], brow: 0.6, smile: -0.2 })); });
  },
  // 6 — 14.16.12 (band): "I spoke it united in yoga": eyes closed, a still golden light behind him; then the Anugita: Arjuna sits at his feet, listening
  6(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), yg = 1 - ease(u, st[1] - 0.3, st[1] + 0.3), b = ease(u, st[1] - 0.4, st[1] + 0.5);
    const cam = { z: lerp(1.03, 1.08, p), x: -10 * p, y: 30 }; post.ownCam = true;
    hall(ctx, cam, t, c => {
      c.save(); c.globalCompositeOperation = 'lighter'; glow(c, 560, 900, 560, '#ffe0a0', 0.3 * yg); c.restore();
      kc(c, 560, 2040, 1380, -1, t, Object.assign({}, ACT.bless, { bless: 0, gaze: [-0.1, 0.2], eye: 0.12, brow: 0.05, smile: 0.35 })); });
    over(ctx, b, o => hall(o, cam, t, c => {
      kc(c, 740, 1840, 1040, -1, t, Object.assign({}, ACT.explain, { speak: u > st[1] && u < sh.speech, gaze: [-0.5, 0.35], brow: 0.15, smile: 0.35 }));
      ac(c, 290, 1560, 1000, 1, t, { sit: 1, aN: [0.1, 0.3], aF: [0.08, 0.3], handN: 'relaxed', handF: 'relaxed', gaze: [0.6, -0.3], brow: 0.3, smile: 0.15, head: -0.04 }); }));
  },
  // 7 — the payoff: if even Arjuna could forget, read the Gita again and again: Arjuna reading a palm-leaf book, Lord Krishna smiling behind him
  7(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.08, 1.03, p), x: -10 + 10 * p, y: 30 }; post.ownCam = true;
    hall(ctx, cam, t, c => {
      kc(c, 820, 1860, 960, -1, t, { gaze: [-0.5, 0.2], brow: 0.05, smile: 0.55 });
      const f = ac(c, 380, 2000, 1260, 1, t, { aN: [0.2, 0.1], aF: [0.17, 0.11], handN: 'relaxed', handF: 'relaxed', gaze: [0.4, 0.5], brow: 0.15, smile: 0.35, head: 0.1, eye: 0.7 });
      pothi(c, f.handN, f.handF, 1260); });
  },
  8(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
