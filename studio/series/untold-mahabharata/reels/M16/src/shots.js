// ===== Reel M16 — "Ekalavya Never Gave Up the Bow" — SHORT40, 8 shots (ids 1-5, 7-9; the old shot 6 was folded into shot 5) =====
// Mahabharata CE Adi Parva 1.123: Drona does not take Ekalavya, son of the Nishada king, as his pupil (1.123.10-11); Ekalavya makes a Drona of
// clay in the forest and practises before it (1.123.12-14); he looses seven arrows into the princes' barking dog's mouth, as if all at once
// (1.123.19-20); Arjuna reminds Drona of his word (1.123.26-28); Drona asks for the right thumb as his fee (1.123.35); Ekalavya, happy-faced,
// gives it (1.123.37); "from then on he drew with his fingers, but was not as quick as before" (1.123.38). Drona Parva 7.156.17-19: Lord Krishna
// to Arjuna: with finger-guards bound on he still shone; with his thumb not even gods and danavas could have beaten him.
// Looks: Guru Drona (drona_flow_A), Arjuna (arjuna_b), Lord Krishna (krishna_a) = the owner's picks. Minor, Claude's picks: Ekalavya (a young
// Nishada prince: warm dark-brown skin, matted hair tied up with a red cord, a golden-tan bark-cloth wrap, a black antelope skin across the chest
// = the rig's sash, a bamboo bow, the string drawn to the ear), the clay Drona (Drona's own figure in terracotta), a brown hunting dog.
// No blood or wound anywhere: the gift is a kneeling offering with a smile; the arrows sit in the dog's mouth like a muzzle.
Object.assign(CH, {
  ekalavya: { kind: 'man', plain: true, bow: true, skin: '#7a4c32', skinSh: '#4e2e24', cloth: '#d4a24a', clothSh: '#93682a', sash: '#2c2622', hair: '#141010' },
  drona_clay: { kind: 'monk', sage: true, elder: true, plain: true, skin: '#b86a40', skinSh: '#7a4026', cloth: '#e09a3a', clothSh: '#9a5e22', hair: '#d89a6a' },
});
function buildScenes() {
  BG.glade = buildGlade();   // Guru Drona's ashram: a sunny glade, a hut at the right, a great tree at the left
  // Ekalavya's forest in the late afternoon (as M14's): warm light through tall trees, a great tree at the left, sun shafts
  const r = rng(1616), sky = newLayer(0.05), far = newLayer(0.25), mid = newLayer(0.6), fg = newLayer(1.25);
  wash(sky.x, r, -M, -M, W + 2 * M, HORIZON + M + 120, [[0, '#4f86c0'], [.35, '#9cc4dc'], [.62, '#f2dcae'], [.82, '#f4c07a'], [1, '#e0a060']], { n: 320, alpha: 0.5, th: [30, 80], len: [240, 700] });
  glow(sky.x, 760, HORIZON - 40, 520, '#fff0c0', 0.6); glow(sky.x, 760, HORIZON - 40, 180, '#fffbe8', 0.55);
  for (let i = 0; i < 11; i++) dayTree(far.x, r, -120 + i * 130 + r() * 50, HORIZON + 80, 520 + r() * 300, 140, { n: 80, dark: '#4a6e5e', mid: '#6a8e6c', lit: '#a2bc80', hi: '#e8e2b0', trunk: '#5a5048', litDir: 1 });
  const hz = far.x.createLinearGradient(0, HORIZON - 300, 0, HORIZON + 120); hz.addColorStop(0, rgba('#f6e4b8', 0)); hz.addColorStop(1, rgba('#f6e4b8', 0.5)); far.x.fillStyle = hz; far.x.fillRect(-M, HORIZON - 300, W + 2 * M, 420);
  const m = mid.x;
  dayGrass(m, r, HORIZON + 40, H + M, { base: [[0, '#b4bc6a'], [.25, '#7aa24e'], [.6, '#4e7e3a'], [1, '#2a4e2a']], blades: ['#b8d070', '#6aa04a', '#3e6e36'] });
  for (let i = 0; i < 60; i++) { const px = -M + r() * (W + 2 * M), py = HORIZON + 80 + Math.pow(r(), 0.8) * 700; dab(m, px, py, 60 + r() * 90, 10 + r() * 12, 0, rgba('#fff0b8', 0.5), 0.35); }
  dayTree(m, r, 90, 1560, 1700, 430, { n: 340, litDir: 1, trunk: '#5a3a24', dark: '#1e4a30', mid: '#3a7a40', lit: '#86c05a', hi: '#d8ec98' });
  m.save(); m.globalCompositeOperation = 'screen'; for (let i = 0; i < 4; i++) { const x0 = 620 + i * 120; const g = m.createLinearGradient(x0 + 300, 0, x0 - 200, 1500); g.addColorStop(0, rgba('#fff2c4', 0.2)); g.addColorStop(1, rgba('#fff2c4', 0)); m.fillStyle = g; m.beginPath(); m.moveTo(x0 + 260, -M); m.lineTo(x0 + 360, -M); m.lineTo(x0 - 120, 1500); m.lineTo(x0 - 260, 1500); m.closePath(); m.fill(); } m.restore();
  const f = fg.x; for (let i = 0; i < 150; i++) { const px = -M + r() * (W + 2 * M), py = H + 40 + r() * 60, hh = 70 + r() * 130; stroke(f, px, py, px + (r() - .5) * 90, py - hh, 6 + r() * 8, jit(r() < .3 ? '#5a9a48' : '#24482a', r, 8), 1, (r() - .5) * .5); }
  BG.wood = { layers: [sky, far, mid, fg], sky, far, mid, fg };
  // Kurukshetra at night (Drona Parva 7.156: the night after Ghatotkacha fell): stars, a moon, far camp fires, tents with lit doors
  const q = rng(1617), cs = newLayer(0.05), cf = newLayer(0.25), cm = newLayer(0.6), cg = newLayer(1.25);
  paintSky(cs.x, q, 'night', [820, 300, 54]);
  [['#1c2244', 60, 1.0, 0], ['#141a36', 34, 1.2, -10]].forEach(([col, amp, rough, k]) => { const pts = ridge(q, -M, W + M, HORIZON + 10 - k, amp, 20, rough), x = cf.x; x.beginPath(); x.moveTo(-M, HORIZON + 90); pts.forEach(pp => x.lineTo(pp[0], pp[1])); x.lineTo(W + M, HORIZON + 90); x.closePath(); x.fillStyle = col; x.fill(); });
  for (let i = 0; i < 18; i++) { const fx = -M + q() * (W + 2 * M), fy = HORIZON + 24 + q() * 56; glow(cf.x, fx, fy, 30 + q() * 30, '#ffb060', 0.45); dab(cf.x, fx, fy, 3, 3, 0, '#ffe0a0', 0.9); }
  wash(cm.x, q, -M, HORIZON + 40, W + 2 * M, H + M - HORIZON, [[0, '#2e2a3c'], [.4, '#211e2e'], [1, '#100e18']], { n: 380, alpha: 0.55, th: [12, 40], len: [120, 420] });
  const tent = (x, b, w, h, lit, flag) => { const c = cm.x; blob(c, [[x - w, b], [x, b - h], [x + w, b]], '#4e3e52', 1, 0.15); blob(c, [[x - w, b], [x, b - h], [x - w * 0.2, b]], '#3a2c40', 1, 0.15);
    if (lit) { blob(c, [[x - w * 0.18, b], [x, b - h * 0.55], [x + w * 0.18, b]], '#ffb860', 1, 0.1); glow(c, x, b - h * 0.2, w * 0.9, '#ffb060', 0.3); }
    stroke(c, x, b - h, x, b - h - 44, 4, '#2a2028', 1); blob(c, [[x, b - h - 44], [x + 36, b - h - 36], [x, b - h - 28]], flag, 0.9, 0.2); };
  tent(150, HORIZON + 230, 180, 240, true, '#b8261e'); tent(990, HORIZON + 200, 160, 220, true, '#e6b450'); tent(560, HORIZON + 120, 110, 150, false, '#8a5a1a'); tent(340, HORIZON + 96, 80, 110, true, '#b8261e'); tent(790, HORIZON + 92, 70, 100, false, '#e6b450');
  const g2 = cg.x; for (let i = 0; i < 140; i++) { const px = -M + q() * (W + 2 * M), py = H + 40 + q() * 60, hh = 50 + q() * 110; stroke(g2, px, py, px + (q() - .5) * 80, py - hh, 6 + q() * 8, jit('#0c0a14', q, 5), 1, (q() - .5) * .5); }
  BG.camp = { layers: [cs, cf, cm, cg], sky: cs, far: cf, mid: cm, fg: cg };
}
// the forest's low sun is right of centre (rim light from the right); the glade's sun shafts come from the upper left; the camp is lit by torches
const L_WOOD = { rim: '#ffe6b0', rimA: 0.85, dir: 1, tint: '#3a2a14', tintA: 0.05 };
const L_GLADE = { rim: '#fff0c8', rimA: 0.8, dir: -1, tint: '#2a3a20', tintA: 0.04 };
const L_CAMP = { rim: '#ffb870', rimA: 0.9, dir: 1, tint: '#1a2048', tintA: 0.1 };
const L_GOLD = { rim: '#fff0b0', rimA: 1, dir: 1, tint: '#3a2a10', tintA: 0.04 };
const cards = (c, sh, u, st, y0 = 250, gap = 120, size = 100) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const fig = (c, key, pose, x, y, s, face, light = L_WOOD) => drawFigure(c, CH[key], P(Object.assign({ eye: 1 }, pose)), { x, y, s, face }, light);
const set = (ctx, bg, cam, mid) => { bg.layers.forEach(L => { if (L !== bg.fg) drawLayer(ctx, cam, L); }); if (mid) withCam(ctx, cam, 0.6, mid); drawLayer(ctx, cam, bg.fg); };
// scene B over scene A at alpha a, drawn offscreen first so every inner globalAlpha stays right (a cross-fade inside one shot)
const XF = {};
function over(ctx, a, draw, key = 'a') {
  if (a <= 0) return; if (a >= 1) { draw(ctx); return; }
  const cv = ctx.canvas; let b = XF[key]; if (!b || b.width !== cv.width || b.height !== cv.height) b = XF[key] = mk(cv.width, cv.height);
  const o = b.getContext('2d'); o.setTransform(1, 0, 0, 1, 0, 0); o.globalAlpha = 1; o.globalCompositeOperation = 'source-over'; o.clearRect(0, 0, b.width, b.height); o.setTransform(ctx.getTransform()); draw(o);
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = a; ctx.drawImage(b, 0, 0); ctx.restore();
}
// Ekalavya's matted hair (1.123.30 जटिल): a high coiled bun tied with a red cord and two locks behind the head, over the rig's plain hair
function ekaHair(c, f, s, face) {
  const [hx, hy] = f.HC, X = dx => hx + face * dx * s;
  stroke(c, X(-0.05), hy - s * 0.055, X(-0.078), hy + s * 0.03, s * 0.014, '#141010', 1, 0.2); stroke(c, X(-0.035), hy - s * 0.06, X(-0.06), hy + s * 0.045, s * 0.011, '#1e1814', 1, -0.2);
  dab(c, X(-0.014), hy - s * 0.1, s * 0.034, s * 0.03, 0, '#141010'); dab(c, X(-0.012), hy - s * 0.124, s * 0.022, s * 0.02, 0, '#1a1412');
  for (let i = 0; i < 4; i++) stroke(c, X(-0.036 + i * 0.016), hy - s * 0.09, X(-0.028 + i * 0.012), hy - s * 0.128, s * 0.003, '#3a2c22', 0.7, 0.2);
  stroke(c, X(-0.044), hy - s * 0.08, X(0.014), hy - s * 0.084, s * 0.008, '#c4261e', 1, 0.1); dab(c, X(-0.046), hy - s * 0.078, s * 0.007, s * 0.009, 0, '#e8402a');
}
// Ekalavya at the bow: the classic draw to the ear (आकर्ण). The bow in the FAR hand, toward the target; the string hand (near arm) at his
// ear with the elbow high behind his head, so his face stays clear. A hidden pass finds the hands; the bow, its string and the arrow go
// UNDER the figure (the fist grips the bow, the arrow leaves past his jaw). draw 0..1 = the string hand from the bow to the ear;
// loose > 0 = released (0+ just now .. 1 settled): the hand opens by the ear, the string shivers; ret 0..1 = the hand going back to
// the string for the next arrow (then draw takes over from 0). pose.up raises the aim. Draws are quick: the hand crosses his face.
// Returns the figure with .bowH (the bow hand) for the flying arrows.
function aimer(c, x, y, s, face, t, pose = {}, light = L_WOOD, draw = 1, loose = 0, ret = 0) {
  const up = pose.up || 0, ear = [-0.026, -0.078 - up * 0.4], rest = [0.262, -0.06 - up], ft = [ear[0] - 0.04, ear[1] - 0.005];
  const P = Object.assign({ bow: 0, aF: [0.3, -0.06 - up], handF: 'fist', elN: -1, handN: loose > 0 && ret < 0.5 ? 'relaxed' : 'fist',
    aN: loose > 0 ? [lerp(ft[0], rest[0], ret), lerp(ft[1], rest[1], ret)] : [lerp(rest[0], ear[0], draw), lerp(rest[1], ear[1], draw)],
    gaze: [0.8, 0], brow: 0.3, eye: 0.85, lean: -0.02 }, pose);
  delete P.up;
  c.save(); c.beginPath(); c.rect(-9, -9, 1, 1); c.clip(); const g = fig(c, 'ekalavya', P, x, y, s, face, light); c.restore();
  const B = g.handF, S = loose > 0 || draw <= 0.02 ? null : g.handN;
  bowAt(c, B, S, s, face, t, loose);
  if (S) arrowOn(c, S, B, s);
  const f = fig(c, 'ekalavya', P, x, y, s, face, light);
  ekaHair(c, f, s, face);
  f.bowH = [B[0] + face * s * 0.09, B[1]]; return f;
}
const eka = (c, pose, x, y, s, face, light = L_WOOD) => { const f = fig(c, 'ekalavya', pose, x, y, s, face, light); ekaHair(c, f, s, face); return f; };
// his bow held upright at B (the library's bow shape), the string pulled to the hand S (or straight, shivering after the shot)
function bowAt(c, B, S, s, face, t, loose = 0) {
  const Q = (u, v) => [B[0] + u * s * face, B[1] + v * s];
  line(c, [[-0.035, -0.34], [0.0, -0.3], [0.05, -0.16], [0.0, 0], [0.05, 0.16], [0.0, 0.3], [-0.035, 0.34]].map(q => Q(q[0], q[1])), 0.02 * s, '#6e4a2c');
  line(c, [Q(0.03, -0.2), Q(0.05, -0.16), Q(0.02, -0.06)], 0.008 * s, '#c9955a', 0.7);
  const T0 = Q(-0.035, -0.34), T1 = Q(-0.035, 0.34);
  c.save(); c.globalAlpha = 0.85; c.strokeStyle = '#e8e0d0'; c.lineWidth = Math.max(2, 0.005 * s); c.lineCap = 'round'; c.lineJoin = 'round'; c.beginPath(); c.moveTo(T0[0], T0[1]);
  if (S) { c.lineTo(S[0], S[1]); c.lineTo(T1[0], T1[1]); }
  else { const v = loose > 0 ? Math.sin(t * 95) * 0.016 * s * (1 - loose) : 0; c.quadraticCurveTo((T0[0] + T1[0]) / 2 + v, (T0[1] + T1[1]) / 2, T1[0], T1[1]); }
  c.stroke(); c.restore();
  const g0 = Q(0, -0.035), g1 = Q(0, 0.035), a0 = Q(0.012, -0.33), a1 = Q(-0.03, -0.345), b0 = Q(0.012, 0.33), b1 = Q(-0.03, 0.345);
  stroke(c, g0[0], g0[1], g1[0], g1[1], 0.03 * s, '#b07a2a'); stroke(c, a0[0], a0[1], a1[0], a1[1], 0.014 * s, '#f0c060'); stroke(c, b0[0], b0[1], b1[0], b1[1], 0.014 * s, '#f0c060');
}
// the arrow on the string, from the nock at S through the bow hand B: cream feathers, a steel head (drawn under the figure)
function arrowOn(c, S, B, s) {
  const ang = Math.atan2(B[1] - S[1], B[0] - S[0]), L = Math.hypot(B[0] - S[0], B[1] - S[1]) + s * 0.09;
  c.save(); c.translate(S[0], S[1]); c.rotate(ang); stroke(c, -s * 0.008, 0, L, 0, Math.max(2.5, s * 0.0055), '#7a5430', 1);
  c.fillStyle = '#d8dce4'; c.beginPath(); c.moveTo(L + s * 0.026, 0); c.lineTo(L - s * 0.004, -s * 0.0095); c.lineTo(L - s * 0.004, s * 0.0095); c.closePath(); c.fill();
  for (const g of [-1, 1]) { c.fillStyle = '#efe6d2'; c.beginPath(); c.moveTo(s * 0.045, 0); c.lineTo(s * 0.004, g * s * 0.013); c.lineTo(s * 0.05, g * s * 0.003); c.closePath(); c.fill(); }
  c.restore();
}
// an arrow stuck in a trunk or a target: the tip at (x, y), the shaft pointing back along angle a, length L
function stuck(c, x, y, a, L, w = 5) {
  const ex = x - Math.cos(a) * L, ey = y - Math.sin(a) * L; stroke(c, x, y, ex, ey, w, '#5a3a1a', 1);
  c.save(); c.translate(ex, ey); c.rotate(a); for (const g of [-1, 1]) { c.fillStyle = '#c84a3a'; c.beginPath(); c.moveTo(w * 2.6, 0); c.lineTo(-w * 1.8, g * w * 2.4); c.lineTo(w * 3.4, g * w * 0.5); c.closePath(); c.fill(); } c.restore();
}
// his practice tree at the right edge: a trunk with a painted ring and the arrows of many days in it
function targetTree(c, x, ring, n, t) {
  c.fillStyle = '#4a3020'; c.beginPath(); c.moveTo(x - 90, H + M); c.quadraticCurveTo(x - 60, 900, x - 80, -M); c.lineTo(x + 200, -M); c.lineTo(x + 200, H + M); c.closePath(); c.fill();
  stroke(c, x - 40, H, x - 52, 0, 10, '#7a5232', 0.5); for (let i = 0; i < 8; i++) stroke(c, x - 70 + (i % 3) * 30, 300 + i * 170, x - 50 + (i % 3) * 30, 360 + i * 170, 3, '#2a1a10', 0.6);
  dab(c, x - 20, ring, 74, 80, 0, '#e8dcc0', 0.95); dab(c, x - 20, ring, 52, 56, 0, '#b8261e', 0.95); dab(c, x - 20, ring, 26, 28, 0, '#e8dcc0', 0.95); dab(c, x - 20, ring, 10, 11, 0, '#b8261e', 1);
  for (let i = 0; i < n; i++) { const h1 = hash(71 + i), h2 = hash(93 + i); stuck(c, x - 26 + (h1 - 0.5) * 34, ring + (h2 - 0.5) * 40, Math.PI * (0.02 + (h2 - 0.5) * 0.06), 150 + h1 * 40, 4); }
}
// the bow lying on the grass (the popular picture: "his archery ended there")
function bowDown(c, x, y, L, a) { c.save(); c.translate(x, y); c.rotate(a); c.strokeStyle = '#8a5a2a'; c.lineWidth = 12; c.lineCap = 'round'; c.beginPath(); c.moveTo(-L / 2, 0); c.quadraticCurveTo(0, -L * 0.22, L / 2, 0); c.stroke(); c.strokeStyle = '#d8b070'; c.lineWidth = 4; c.beginPath(); c.moveTo(-L / 2, -2); c.quadraticCurveTo(0, -L * 0.22 - 2, L / 2, -2); c.stroke(); stroke(c, -L / 2, 0, L / 2, 0, 2, '#e8e0d0', 0.8); c.restore(); }
// the princes' hunting dog in profile (face +1: head to the right). bark 0..1 opens the jaw; n = arrows in its mouth (1.123.20 शरपूर्णास्यः);
// run 0..1 = a gallop. The arrows sit across the open jaw like a muzzle: no blood
function dog(c, x, y, s, face, t, o = {}) {
  const bark = o.bark || 0, run = o.run || 0, n = o.arrows || 0, ph = t * 11;
  c.save(); c.translate(x, y); c.scale(s * face, s); c.translate(0, -0.03 * run * Math.abs(Math.sin(ph)));
  [[-0.32, 0], [-0.24, Math.PI], [0.24, Math.PI * 0.5], [0.33, Math.PI * 1.5]].forEach(([lx, phs], i) => { const sw = run * Math.sin(ph + phs) * 0.14; line(c, [[lx, -0.34], [lx + sw * 0.4, -0.17], [lx + sw, 0]], 0.05, i % 2 ? '#8a5a34' : '#a8703e'); dab(c, lx + sw + 0.02, 0, 0.035, 0.018, 0, '#5a3a22'); });
  line(c, [[-0.4, -0.44], [-0.56, -0.56 - 0.05 * Math.sin(t * 7)], [-0.64, -0.68 - 0.04 * Math.sin(t * 7 + 1)]], 0.045, '#a8703e');
  blob(c, [[-0.44, -0.46], [-0.3, -0.58], [0.08, -0.56], [0.32, -0.62], [0.42, -0.44], [0.3, -0.3], [0.06, -0.34], [-0.28, -0.32], [-0.44, -0.36]], '#b47a44', 1, 0.4);
  blob(c, [[-0.34, -0.52], [0.0, -0.56], [0.3, -0.6], [0.2, -0.5], [-0.1, -0.5]], '#d09a5c', 0.6, 0.4);
  blob(c, [[0.26, -0.58], [0.42, -0.5], [0.4, -0.32], [0.29, -0.3]], '#f2e6cc', 0.95, 0.3);
  c.save(); c.translate(0.36, -0.6); c.rotate(-0.12 - 0.08 * bark);
  blob(c, [[-0.08, 0.06], [-0.02, -0.12], [0.12, -0.17], [0.22, -0.12], [0.36, -0.08], [0.38, -0.03], [0.22, 0.0], [0.06, 0.08]], '#b47a44', 1, 0.3);
  c.save(); c.translate(0.2, -0.01); c.rotate(0.38 * bark); blob(c, [[-0.06, 0.0], [0.16, -0.005], [0.16, 0.03], [-0.04, 0.055]], '#9a6438', 1, 0.3); if (bark > 0.2) dab(c, 0.06, 0.012, 0.05, 0.01, 0, '#c84a5a', 0.8); c.restore();
  blob(c, [[0.02, -0.13], [-0.04, -0.27], [0.11, -0.19]], '#6a4224', 1, 0.2);
  dab(c, 0.16, -0.1, 0.02, 0.019, 0, '#1a1008'); dab(c, 0.155, -0.106, 0.006, 0.006, 0, '#ffffff', 0.9); dab(c, 0.375, -0.062, 0.024, 0.019, 0, '#1a1008');
  for (let i = 0; i < n; i++) { const a = -0.42 + i * 0.13, x0 = 0.24, y0 = 0.0, x1 = x0 + Math.cos(a) * 0.36, y1 = y0 + Math.sin(a) * 0.36;
    stroke(c, x0 - 0.04, y0, x1, y1, 0.012, '#6a4a2a', 1); for (const g of [-1, 1]) { const fx = x1 - Math.cos(a) * 0.02, fy = y1 - Math.sin(a) * 0.02; blob(c, [[fx, fy], [fx + Math.cos(a + g * 0.5) * 0.05, fy + Math.sin(a + g * 0.5) * 0.05], [x1, y1]], '#c84a3a', 1, 0.1); } }
  c.restore(); c.restore();
}
// the clay Drona (1.123.12 कृत्वा द्रोणं महीमयम्): Drona's figure in terracotta, seated on a mound under the great tree, a marigold garland, flowers
function clayDrona(c, x, y, s, t) {
  blob(c, [[x - s * 0.46, y + s * 0.5], [x - s * 0.36, y - s * 0.02], [x - s * 0.3, y - s * 0.07], [x + s * 0.3, y - s * 0.08], [x + s * 0.38, y - s * 0.01], [x + s * 0.46, y + s * 0.5]], '#7a4e32', 1, 0.35);   // the earthen altar
  blob(c, [[x - s * 0.36, y - s * 0.02], [x - s * 0.3, y - s * 0.07], [x + s * 0.3, y - s * 0.08], [x + s * 0.38, y - s * 0.01], [x + s * 0.2, y + s * 0.05], [x - s * 0.2, y + s * 0.05]], '#a8724a', 0.8, 0.35);
  for (let i = 0; i < 6; i++) stroke(c, x - s * 0.4 + i * s * 0.15, y + s * 0.12 + (i % 2) * s * 0.08, x - s * 0.3 + i * s * 0.15, y + s * 0.16 + (i % 2) * s * 0.08, s * 0.006, '#5a3622', 0.6);
  const f = fig(c, 'drona_clay', { sit: 1, eye: 0.95, smile: 0.12, brow: -0.05, aN: [0.1, 0.18], aF: [0.11, 0.18], handN: 'palm', handF: 'palm' }, x, y - s * 0.05, s, 1, Object.assign({}, L_WOOD, { tintA: 0.02 }));
  for (let i = 0; i <= 12; i++) { const k = i / 12, gx = f.N[0] + (k - 0.5) * s * 0.12, gy = f.N[1] + Math.sin(k * Math.PI) * s * 0.12; dab(c, gx, gy, s * 0.012, s * 0.012, 0, i % 2 ? '#f08a1a' : '#ffc030'); }
  for (let i = 0; i < 9; i++) { const h1 = hash(51 + i); dab(c, x - s * 0.26 + i * s * 0.065, y - s * 0.005 + (h1 - 0.5) * s * 0.02, s * 0.014, s * 0.012, 0, ['#f08a1a', '#ffc030', '#e84a4a'][i % 3]); }
  return f;
}

const SHOTS = {
  // 1 — hook: Ekalavya in his forest at full draw, shoots at his practice tree. Card from frame 1.
  1(ctx, u, p, sh, t, post) {
    const rel = 1.1, fly = ease(u, rel, rel + 0.3), hit = u - (rel + 0.3);
    const cam = { z: lerp(1.03, 1.08, p), x: -20 * p, y: 30 - 30 * p }; post.ownCam = true;
    set(ctx, BG.wood, cam, c => {
      targetTree(c, 1010, 930, hit > 0 ? 6 : 5, t);
      const f = aimer(c, 380, 1900, 1150, 1, t, { gaze: [0.85, 0.05], brow: 0.35, smile: hit > 0 ? 0.25 : 0, eye: 0.85 }, L_WOOD, 1, fly > 0 ? Math.max(0.02, ease(u, rel, rel + 0.7)) : 0);
      if (fly > 0 && fly < 1) arrowTrail(c, f.bowH[0], f.bowH[1], 985, 925, fly, t, { s: 1.1 });
      if (hit > 0) { c.save(); c.globalCompositeOperation = 'lighter'; glow(c, 985, 925, 140, '#ffe6a0', 0.5 * (1 - ease(hit, 0.1, 0.9))); c.restore(); sparks(c, 985, 925, hit, 5, 14, 0.7); }
    });
    post.ui = c => cards(c, sh, u, TL.short ? [-1, -1] : [0.15, 0.45]);
  },
  // 2 — what people say: "his archery ended right there": he kneels, head bowed, his bow lying on the grass; the forest light fades round him
  2(ctx, u, p, sh, t, post) {
    const dim = ease(u, 0.3, sh.dur);
    const cam = { z: lerp(1.04, 1.1, p), x: 10 * p, y: 30 - 40 * p }; post.ownCam = true;
    set(ctx, BG.wood, cam, c => {
      c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.fillStyle = rgba('#0a0c1a', 0.32 * dim); c.fillRect(0, 0, c.canvas.width, c.canvas.height); c.restore();   // the set darkens, the figure keeps its colour
      bowDown(c, 690, 1700, 520, 0.08);
      eka(c, Object.assign({}, ACT.kneel, { bow: 0, head: 0.18, lean: 0.06, gaze: [0.45, 0.55], brow: 0.65, smile: -0.2, eye: 0.55, handN: 'relaxed', handF: 'relaxed' }), 520, 1640, 1080, 1);
      for (let i = 0; i < 5; i++) { const h1 = hash(17 + i), k = ((t * 0.08 + h1) % 1); dab(c, 260 + h1 * 600 + Math.sin(t + i) * 30, 300 + k * 1200, 9, 5, t + i, '#c8a050', 0.7 * Math.sin(Math.PI * k)); }
    });
  },
  // 3 — 1.123.10-14: (a) Guru Drona's ashram: Drona, a raised palm, turns away; Ekalavya bows at his feet. (b) The forest: the clay Drona under
  //     the great tree; Ekalavya practises before it, arrow after arrow into his tree
  3(ctx, u, p, sh, t, post) {
    const cut = sh.speech * 0.47, xf = ease(u, cut - 0.3, cut + 0.3);
    post.ownCam = true;
    if (xf < 1) {
      const k = Math.min(1, u / cut), cam = { z: lerp(1.03, 1.07, k), x: 20 * k, y: 30 };
      set(ctx, BG.glade, cam, c => {
        fig(c, 'drona', { bow: 'N', bowAng: 0.12, aN: [0.12, 0.2], aF: [lerp(0.08, 0.27, ease(u, 0.2, 0.9)), lerp(0.26, -0.06, ease(u, 0.2, 0.9))], handF: 'palm', head: -0.05, gaze: [0.15, 0.15], brow: 0.25, smile: -0.1, eye: blink(t + 1, 4.3) * 0.8 }, 800, 1790, 1080, -1, L_GLADE);
        eka(c, Object.assign({}, ACT.kneel, { bow: 0, lean: lerp(0.05, 0.3, ease(u, 0.6, 1.8)), head: 0.15, handN: 'namaste', handF: 'namaste', gaze: [0.5, 0.2], brow: 0.45, smile: 0, eye: blink(t, 3.6) * 0.8 }), 330, 1720, 1000, 1, L_GLADE);
      });
    }
    if (xf > 0) over(ctx, xf, o => {
      const k = Math.max(0, u - cut) / Math.max(1, sh.dur - cut), cam = { z: lerp(1.04, 1.08, k), x: -20 * k, y: 30 - 20 * k };
      const r1 = cut + 1.0, r2 = cut + 2.4, a1 = ease(u, r1, r1 + 0.28), a2 = ease(u, r2, r2 + 0.28), dr = u < r1 ? 1 : u < r1 + 0.7 ? 0 : u < r2 ? ease(u, r1 + 0.7, r1 + 1.05) : 0;
      set(o, BG.wood, cam, c => {
        targetTree(c, 1050, 900, 3 + (a1 >= 1 ? 1 : 0) + (a2 >= 1 ? 1 : 0), t);
        clayDrona(c, 235, 1330, 820, t);
        const loose = u >= r2 ? Math.max(0.02, ease(u, r2, r2 + 0.6)) : u >= r1 && u < r1 + 0.7 ? Math.max(0.02, ease(u, r1, r1 + 0.4)) : 0;
        const f = aimer(c, 600, 1820, 960, 1, t, { gaze: [0.85, 0.05], brow: 0.35, eye: 0.85 }, L_WOOD, dr, loose, u >= r1 && u < r1 + 0.7 ? ease(u, r1 + 0.35, r1 + 0.68) : 0);
        if (a1 > 0 && a1 < 1) arrowTrail(c, f.bowH[0], f.bowH[1], 1025, 900, a1, t, { s: 1 });
        if (a2 > 0 && a2 < 1) arrowTrail(c, f.bowH[0], f.bowH[1], 1025, 905, a2, t, { s: 1 });
      });
    });
  },
  // 4 — 1.123.17-20 (band): the princes' dog barks at him; he looses seven arrows into its open mouth as if all at once; it runs back
  4(ctx, u, p, sh, t, post) {
    const r0 = sh.speech * 0.58, shots = 7, gapA = 0.1, draw = ease(u, 0.9, 1.25), last = r0 + gapA * (shots - 1) + 0.18;
    const n = Math.max(0, Math.min(shots, Math.floor((u - r0 - 0.18) / gapA) + 1)), run = ease(u, last + 0.6, last + 1.0);
    const cam = { z: lerp(1.03, 1.08, p), x: 30 * p, y: 30 - 20 * p }; post.ownCam = true;
    set(ctx, BG.wood, cam, c => {
      const f = aimer(c, 280, 1580, 840, 1, t, { gaze: [0.85, 0.2], brow: 0.35, eye: 0.85 }, L_WOOD, u < r0 ? draw : 1, u > last ? Math.max(0.02, ease(u, last, last + 0.8)) : 0);
      const dx = 840 + run * 420 * ease(u, last + 0.6, sh.dur), bark = n > 0 ? 1 : 0.5 + 0.5 * Math.sin(u * 14);
      const mouth = [dx - 0.36 * 300 - 0.2 * 300, 1180 - 0.6 * 300];
      dog(c, dx, 1180, 300, run > 0.5 ? 1 : -1, t, { bark, arrows: n, run });
      for (let i = 0; i < shots; i++) { const at = r0 + i * gapA, k = ease(u, at, at + 0.18); if (k > 0 && k < 1) arrowTrail(c, f.bowH[0], f.bowH[1], mouth[0] + 10, mouth[1] - 6 + i * 3, k, t, { s: 0.9 }); }
      if (n > 0 && u < last + 0.5) sparks(c, mouth[0], mouth[1], u - r0 - 0.18, 41, 10, 0.5);
    });
  },
  // 5 — (a) the glade: Arjuna reminds Guru Drona of his word (1.123.26-28); close on Drona, thinking. (b) The forest: Drona asks for the
  //     right thumb (1.123.35, band); Ekalavya kneels and offers it with a smile (1.123.37): a leaf in his cupped hands, a soft gold light
  5(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), c1 = st[0] + 2.8, x1 = ease(u, c1 - 0.25, c1 + 0.25), x2 = ease(u, st[1] - 0.3, st[1] + 0.2), c3 = st[1] + 3.0, x3 = ease(u, c3 - 0.3, c3 + 0.3);
    post.ownCam = true;
    const glade = (o, close) => {
      const k = Math.min(1, u / Math.max(0.1, st[1])), cam = { z: lerp(1.03, 1.07, k), x: 10 * k, y: 30 };
      set(o, BG.glade, cam, c => {
        if (!close) {
          fig(c, 'arjuna', Object.assign({}, ACT.explain, { bow: 0, speak: u < st[1] - 0.25, gaze: [0.6, -0.05], brow: 0.45, smile: -0.1, eye: blink(t, 3.8) }), 300, 1800, 1000, 1, L_GLADE);
          fig(c, 'drona', { bow: 'N', bowAng: 0.12, aN: [0.12, 0.2], aF: [0.08, 0.26], gaze: [0.5, 0.0], brow: 0.3, smile: -0.05, eye: blink(t + 1, 4.3) }, 790, 1800, 1050, -1, L_GLADE);
        } else fig(c, 'drona', { bow: 'N', bowAng: 0.12, aN: [0.12, 0.2], aF: [0.12, 0.06], handF: 'relaxed', head: 0.08, gaze: [0.3, 0.35], brow: 0.55, smile: -0.15, eye: blink(t + 1, 4.3) * 0.75 }, 600, 2000, 1500, -1, L_GLADE);
      });
    };
    const forest = (o, close) => {
      const k = Math.max(0, u - st[1]) / Math.max(1, sh.dur - st[1]), cam = { z: lerp(1.03, 1.08, k), x: -10 * k, y: 30 - 20 * k };
      set(o, BG.wood, cam, c => {
        if (!close) {
          fig(c, 'drona', { bow: 'N', bowAng: 0.12, aN: [0.12, 0.2], aF: [lerp(0.08, 0.26, ease(u, st[1], st[1] + 0.6)), lerp(0.26, -0.02, ease(u, st[1], st[1] + 0.6))], handF: 'palm', gaze: [0.5, 0.0], brow: 0.2, smile: -0.1, eye: blink(t + 1, 4.3) }, 300, 1820, 1060, 1);
          eka(c, { bow: 0, aN: [0.2, 0.0], aF: [0.2, 0.02], handN: 'namaste', handF: 'namaste', gaze: [0.5, 0.0], brow: 0.15, smile: 0.25, eye: blink(t + 0.5, 3.4) }, 790, 1800, 1000, -1);
        } else {
          const g = ease(u, c3, c3 + 1.2);
          c.save(); c.globalCompositeOperation = 'lighter'; glow(c, 560, 1000, 380, '#ffe6a8', 0.16 + 0.16 * g); c.restore();
          const f = eka(c, Object.assign({}, ACT.kneel, { bow: 0, lean: 0.06, head: 0.02, aN: [lerp(0.16, 0.24, g), lerp(0.1, 0.02, g)], aF: [lerp(0.15, 0.22, g), lerp(0.12, 0.04, g)], handN: 'palm', handF: 'palm', gaze: [0.5, -0.1], brow: 0.1, smile: 0.5, eye: blink(t + 0.3, 3.6) * 0.9 }), 560, 1900, 1400, -1);
          const lx = (f.handN[0] + f.handF[0]) / 2, ly = (f.handN[1] + f.handF[1]) / 2 - 10; blob(c, [[lx - 46, ly], [lx - 10, ly - 22], [lx + 40, ly - 10], [lx + 50, ly + 4], [lx + 4, ly + 12]], '#4e9a3e', 0.95 * g, 0.3); stroke(c, lx - 40, ly + 2, lx + 46, ly - 2, 2, '#2e6a2a', 0.9 * g);
        }
      });
    };
    if (x2 < 1) { if (x1 < 1) glade(ctx, false); if (x1 > 0) over(ctx, x1, o => glade(o, true), 'b'); }
    if (x2 > 0) over(ctx, x2, o => { if (x3 < 1) forest(o, false); if (x3 > 0) { over(o, x3, q => forest(q, true), 'c'); } });
  },
  // 7 — 1.123.38 (band): close on Ekalavya at full draw, steady; he looses, the arrow flies slower than in shot 1, it strikes
  7(ctx, u, p, sh, t, post) {
    const rel = 3.9, fly = ease(u, rel, rel + 0.55), hit = u - (rel + 0.55);
    const cam = { z: lerp(1.04, 1.09, p), x: -20 * p, y: 40 - 40 * p }; post.ownCam = true;
    set(ctx, BG.wood, cam, c => {
      targetTree(c, 1030, 900, hit > 0 ? 7 : 6, t);
      const f = aimer(c, 420, 2050, 1350, 1, t, { gaze: [0.85, 0.05], brow: 0.4, smile: hit > 0 ? 0.3 : 0, eye: 0.82 }, L_WOOD, 1, fly > 0 ? Math.max(0.02, ease(u, rel, rel + 0.8)) : 0);
      if (fly > 0 && fly < 1) arrowTrail(c, f.bowH[0], f.bowH[1], 1000, 895, fly, t, { s: 1.1 });
      if (hit > 0) { c.save(); c.globalCompositeOperation = 'lighter'; glow(c, 1000, 895, 140, '#ffe6a0', 0.5 * (1 - ease(hit, 0.1, 0.9))); c.restore(); sparks(c, 1000, 895, hit, 9, 14, 0.7); }
    });
  },
  // 8 — Drona Parva 7.156.17-19 (band): Kurukshetra at night, Lord Krishna speaks to Arjuna by the torches; then what he describes: Ekalavya in
  //     a gold light, unbeatable, arrows streaming from his bow (the last frame stays under the FOLLOW button)
  8(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), cv = st[1] + 1.5, xv = ease(u, cv - 0.35, cv + 0.35);
    post.ownCam = true;
    if (xv < 1) {
      const k = Math.min(1, u / cv), cam = { z: lerp(1.03, 1.07, k), x: 10 * k, y: 30 };
      set(ctx, BG.camp, cam, c => {
        torch(c, 90, 1120, t, 1); torch(c, 1000, 1100, t, 2);
        const kf = fig(c, 'krishna', Object.assign({}, ACT.explain, { speak: u > st[1] - 0.1, gaze: [0.6, 0.0], brow: 0.1, smile: 0.2, eye: blink(t, 4) }), 300, 1790, 1000, 1, L_CAMP);
        peacockFeather(c, kf.HC, 1000, t);
        fig(c, 'arjuna', { bow: 0, aN: [0.1, 0.22], aF: [0.1, 0.24], gaze: [0.5, 0.0], brow: 0.35, smile: 0, eye: blink(t + 1, 3.8) }, 790, 1800, 1000, -1, Object.assign({}, L_CAMP, { dir: -1 }));
      });
    }
    if (xv > 0) over(ctx, xv, o => {
      const k = Math.max(0, u - cv) / Math.max(1, sh.dur - cv), cam = { z: lerp(1.04, 1.08, k), x: -10 * k, y: 30 - 20 * k };
      set(o, BG.camp, cam, c => {
        c.save(); c.globalCompositeOperation = 'lighter'; glow(c, 520, 900, 620, '#ffd890', 0.28); glow(c, 520, 900, 240, '#fff2c8', 0.22); c.restore();
        const f = aimer(c, 440, 1960, 1250, 1, t, { gaze: [0.85, -0.1], brow: 0.3, smile: 0.2, eye: 0.85, up: 0.06 }, L_GOLD, 1, 0);
        for (let i = 0; i < 4; i++) { const kk = ((u - cv) * 1.1 + i * 0.25) % 1; if (u > cv) arrowTrail(c, f.bowH[0], f.bowH[1], 1180, 420 + i * 90, kk, t, { s: 1.0 }); }
        if (u > cv) sparks(c, f.bowH[0], f.bowH[1] - 10, (u - cv) % 0.9, 61, 10, 0.5);
      });
    });
  },
  9(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
