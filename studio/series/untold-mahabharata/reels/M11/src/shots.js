// ===== Reel M11 — "Indra Called Him Govinda" — SHORT40, 9 shots (Harivamsha CE 59–62) =====
// Indra's festival in Vraja (59.2-3); the boy Krishna: "the cows, the mountains and the forests are our gods" (59.20);
// "let the gods worship Shakra, let us worship the mountain" (59.59); Indra's seven-night storm (61.3-5, 61.61), Govardhan held up
// on his left hand (61.30); Indra comes on Airavata (62.2), anoints him and says "you are the Indra of the cows: Govinda" (62.42-43, 62.58).
// Looks: young Shri Krishna = the owner's pick (see KR below); Indra = the Ramayana series' A89 look (copied here, same colours).
// Minor, Claude's picks: cowherds (Nanda's people: white dhoti, saffron sash, no crown), zebu cows of Vraja (white / cream / tawny).
const LOOK_TEST = false;   // true: shot 1 shows the three young-Krishna options side by side (for the owner's pick)
function buildScenes() { BG.vraj = buildVraja('day'); BG.storm = buildVraja('storm'); BG.clear = buildVraja('clear'); }
Object.assign(CH, {
  indra: { kind: 'man', god: true, skin: '#e8c08a', skinSh: '#b08a66', cloth: '#e6b450', clothSh: '#a87a2a', sash: '#c41e1e', hair: '#14101c' },
  gopa1: { kind: 'man', plain: true, skin: '#b88a62', skinSh: '#7a5a44', cloth: '#efe6d2', clothSh: '#b0a48c', sash: '#d0702a', hair: '#1a1210' },
  gopa2: { kind: 'man', plain: true, elder: true, skin: '#c2946c', skinSh: '#86604c', cloth: '#f2ecdc', clothSh: '#b4aa94', sash: '#c8a030', hair: '#d8d2c8' },
  // young Shri Krishna: A = the locked look unchanged (crown); B = same colours, no crown (gold band) + peacock feather; C = B + forest-flower garland
  kr_A: Object.assign({}, CH.krishna_a),
  kr_B: Object.assign({}, CH.krishna_a, { god: false }),
  kr_C: Object.assign({}, CH.krishna_a, { god: false, garland: 'flowers' }),
});
const KR = 'krishna_young', KR_S = 0.84;   // owner's pick (Dec 11 2026: look B) → key + size (young: a little smaller than the grown-ups)
const K_DAY = { rim: '#ffe2a8', rimA: 0.85, dir: 1, tint: '#3a2a1a', tintA: 0.06 };
const K_DAY_L = { rim: '#ffe2a8', rimA: 0.85, dir: -1, tint: '#3a2a1a', tintA: 0.06 };
const K_STORM = { rim: '#b0c4ff', rimA: 0.55, dir: -1, tint: '#0a1030', tintA: 0.32 };
const K_GOLD = { rim: '#fff0c0', rimA: 0.95, dir: -1, tint: '#4a3010', tintA: 0.05 };
const dim = (ctx, a = 0.3, col = '#05061a') => { ctx.fillStyle = rgba(col, a); ctx.fillRect(0, 0, W, H); };
const cards = (c, sh, u, st, y0 = 250, gap = 120, size = 100) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const label = (c, s, y, q, col = C_GOLD, size = 64) => { if (q > 0) textFit(c, s, 540, y + (1 - q) * 14, { size, weight: 900, color: col, ls: 5, alpha: q, stroke: 8, shadow: 24 }, 900); };
const fig = (c, key, pose, x, y, s, face, light) => drawFigure(c, CH[key], P(Object.assign({ eye: 1 }, pose)), { x, y, s, face }, light);
const set = (ctx, bg, cam, t, mid) => { bg.layers.forEach(L => { if (L !== bg.fg) drawLayer(ctx, cam, L); }); if (mid) withCam(ctx, cam, 0.6, mid); drawLayer(ctx, cam, bg.fg); };
const krishna = (c, x, y, s, face, t, pose = {}, light = K_DAY, key = KR) => { const f = fig(c, key, Object.assign({ smile: 0.45, eye: blink(t, 4) }, pose), x, y, s * KR_S, face, light); if (!CH[key].god) peacockFeather(c, [f.HC[0] - s * KR_S * 0.006 * face, f.HC[1] + s * KR_S * 0.045], s * KR_S, t); return f; };
const indra = (c, x, y, s, face, t, pose = {}, light = K_GOLD) => fig(c, 'indra', Object.assign({ eye: blink(t, 5), smile: 0.3 }, pose), x, y, s, face, light);
const gopa = (c, k, x, y, s, face, t, pose = {}, light = K_DAY) => fig(c, k, Object.assign({ eye: blink(t + x, 4.5), smile: 0.3 }, pose), x, y, s, face, light);

// ---- Vraja: a pasture under Govardhan hill (mode 'day' festival afternoon · 'storm' Indra's rain · 'clear' after the storm, golden)
const GOV = [820, HORIZON + 10];   // Govardhan on the far ridge (day/clear); lifted in shot 6
function buildVraja(mode) {
  const r = rng(mode === 'storm' ? 4711 : 4712), sky = newLayer(0.05), far = newLayer(0.25), mid = newLayer(0.6), fg = newLayer(1.25), dk = mode === 'storm';
  const S = dk ? [[0, '#06080f'], [.35, '#141a2a'], [.7, '#232a3c'], [1, '#384050']]
    : mode === 'clear' ? [[0, '#24306a'], [.35, '#5a6aa8'], [.65, '#d8a0a0'], [.85, '#f6c890'], [1, '#ffe8b8']]
      : [[0, '#2a4a8a'], [.4, '#6a8ac0'], [.7, '#d8c0a0'], [.9, '#f6d8a0'], [1, '#fff0c8']];
  wash(sky.x, r, -M, -M, W + 2 * M, HORIZON + M + 60, S, { n: 520, alpha: 0.45, th: [26, 80], len: [240, 700] });
  const cl = dk ? ['#1a2030', '#2a3246', '#0c0f18'] : mode === 'clear' ? ['#f0c0b0', '#ffe0c8', '#b890a8'] : ['#f6ecdc', '#ffffff', '#c8c8d8'];
  for (let i = 0; i < (dk ? 26 : 9); i++) { const cx = r() * W, cy = (dk ? 80 : 160) + r() * (dk ? 560 : 380), L = 260 + r() * 460; for (let k = 0; k < (dk ? 9 : 5); k++) dab(sky.x, cx + (r() - .5) * L * 0.8, cy + (r() - .5) * 60, 80 + r() * 120, 34 + r() * 40, 0, cl[k % 3], dk ? 0.75 : 0.45); }
  // far ridges + Govardhan (a green, wooded hill with rock faces)
  const fr = dk ? ['#1c2430', '#141c26'] : mode === 'clear' ? ['#7a7aa0', '#5a6a80'] : ['#8aa0b8', '#6a8a8a'];
  fr.forEach((col, k) => { const pts = ridge(r, -M, W + M, HORIZON + 6 - k * 4, 90 - k * 30, 26, 1.2), x = far.x; x.beginPath(); x.moveTo(-M, HORIZON + 90); pts.forEach(p => x.lineTo(p[0], p[1])); x.lineTo(W + M, HORIZON + 90); x.closePath(); x.fillStyle = col; x.fill(); });
  if (!dk) govardhan(far.x, GOV[0], GOV[1], 300, 0, { far: true, mode });
  // mid: the pasture, trees, huts of the village
  const gr = dk ? [[0, '#1a2420'], [.4, '#121a18'], [1, '#080c0c']] : [[0, '#8aa050'], [.3, '#6a8a3a'], [1, '#3a5a2a']];
  wash(mid.x, r, -M, HORIZON + 40, W + 2 * M, H + M - HORIZON, gr, { n: 420, alpha: 0.5, th: [14, 44], len: [120, 420] });
  for (let i = 0; i < 70; i++) { const px = -M + r() * (W + 2 * M), py = HORIZON + 60 + r() * 900; dab(mid.x, px, py, 40 + r() * 70, 12 + r() * 18, 0, jit(dk ? '#1e2a26' : (r() < .5 ? '#9ab060' : '#5a7a30'), r, 10), 0.5); }
  const tree = dk ? { dark: '#0a100e', mid: '#141e1c', lit: '#2a3a40', hi: '#4a5a6a', litDir: -1 } : { dark: '#2a4a2a', mid: '#3e6a32', lit: '#7a9a4a', hi: '#d8d08a', litDir: 1 };
  paintTree(mid.x, r, 90, 1180, 760, 260, Object.assign({ n: 240 }, tree)); paintTree(mid.x, r, 1010, 1130, 640, 220, Object.assign({ n: 200 }, tree));
  hut(mid.x, r, 300, 1060, 230, 210, dk); hut(mid.x, r, 520, 1030, 180, 170, dk); hut(mid.x, r, 700, 1050, 210, 190, dk);
  const f = fg.x; for (let i = 0; i < 180; i++) { const px = -M + r() * (W + 2 * M), py = H + 40 + r() * 60, hh = 60 + r() * 150; stroke(f, px, py, px + (r() - .5) * 80, py - hh, 6 + r() * 9, jit(dk ? '#0a0e0c' : '#2a4a1a', r, 8), 1, (r() - .5) * .5); }
  return { layers: [sky, far, mid, fg], sky, far, mid, fg };
}
function hut(x, r, cx, base, w, h, dk) {
  const wall = dk ? '#2a2a30' : '#c89a68', wallSh = dk ? '#1a1a20' : '#9a7048', th = dk ? '#30302c' : '#9a7a40', thHi = dk ? '#4a4a44' : '#d8b870';
  blob(x, [[cx - w * 0.4, base], [cx - w * 0.38, base - h * 0.5], [cx + w * 0.38, base - h * 0.5], [cx + w * 0.4, base]], wall, 1, 0.1);
  for (let i = 0; i < 40; i++) { const px = cx - w * 0.38 + r() * w * 0.76, py = base - r() * h * 0.5; stroke(x, px, py, px + (r() - .5) * 4, py - 20 - r() * 30, 4 + r() * 4, r() < .5 ? wallSh : wall, 0.5); }
  blob(x, [[cx - w * 0.08, base], [cx - w * 0.08, base - h * 0.3], [cx + w * 0.08, base - h * 0.3], [cx + w * 0.08, base]], dk ? '#0a0a0e' : '#3a2416', 1, 0.1);
  blob(x, [[cx - w * 0.55, base - h * 0.44], [cx, base - h], [cx + w * 0.55, base - h * 0.44], [cx, base - h * 0.52]], th, 1, 0.2);
  for (let i = 0; i < 120; i++) { const a = (r() - .5) * 1.8, d = r(); bristle(x, r, cx + Math.sin(a) * d * w * 0.5, base - h + Math.cos(a) * d * h * 0.5, cx + Math.sin(a) * (d + 0.25) * w * 0.55, base - h + Math.cos(a) * (d + 0.25) * h * 0.55, 5 + r() * 6, r() < .3 ? thHi : jit(th, r, 10), 0.5, 4); }
}
// Govardhan: a green hill with rock faces and trees. x,y = base centre, w = half width. o.lift: drawn upside-heavy with roots/underside showing
function govardhan(c, x, y, w, t, o = {}) {
  const r = rng(777), dk = o.mode === 'storm' || o.dark, h = w * 0.85;
  const rock = dk ? '#5e5e6c' : '#8a7a62', rockSh = dk ? '#34343e' : '#5a4e40', green = dk ? '#2e5040' : '#4a7a3a', greenHi = dk ? '#5a8a70' : '#9ab860';
  const pts = [[-w, 0], [-w * 0.86, -h * 0.3], [-w * 0.6, -h * 0.62], [-w * 0.3, -h * 0.86], [0, -h], [w * 0.28, -h * 0.9], [w * 0.62, -h * 0.6], [w * 0.88, -h * 0.28], [w, 0]];
  if (o.lift) { c.fillStyle = rgba('#000000', 0.25); }
  blob(c, pts.map(p => [x + p[0], y + p[1]]).concat(o.lift ? [[x + w * 0.6, y + h * 0.16], [x, y + h * 0.22], [x - w * 0.6, y + h * 0.14]] : [[x + w * 0.4, y + 6], [x - w * 0.4, y + 6]]), rock, 1, 0.4);
  for (let i = 0; i < (o.far ? 60 : 160); i++) { const a = r(), px = x + (r() - .5) * 1.8 * w, py = y - r() * h * (1 - Math.abs(px - x) / w) * 0.95; stroke(c, px, py, px + 10 + r() * 30, py + 6 + r() * 14, 4 + r() * 8, a < .5 ? rockSh : jit(rock, r, 10), 0.5); }
  for (let i = 0; i < (o.far ? 90 : 260); i++) { const px = x + (r() - .5) * 1.9 * w, k = 1 - Math.abs(px - x) / w; if (k < 0) continue; const py = y - h * k * (0.55 + 0.45 * r()); dab(c, px, py, w * (0.03 + r() * 0.05), w * (0.02 + r() * 0.03), 0, r() < .3 ? greenHi : jit(green, r, 10), 0.85); }
  if (o.lift) { for (let i = 0; i < 40; i++) { const px = x + (r() - .5) * 1.5 * w, py = y + h * (0.05 + r() * 0.14); stroke(c, px, py, px + (r() - .5) * 20, py + 20 + r() * 50, 3 + r() * 3, dk ? '#1a1612' : '#5a4632', 0.7, 0.3); } }
  if (!dk && !o.far) glow(c, x - w * 0.3, y - h * 0.8, w * 0.5, '#fff0c0', 0.15);
}
// a zebu cow of Vraja: hump, dewlap, curved horns. x,y = hooves, s = body length, face ±1
function drawCow(c, x, y, s, face, t, o = {}) {
  const col = o.col || '#efe6d6', sh = o.sh || mix(col, '#5a4a3a', 0.35), dark = '#241a14', sw = Math.sin(t * 1.3 + x) * 0.03, hb = o.graze ? 0.16 : 0;
  c.save(); c.translate(x, y); c.scale(s * face, s);
  [[-0.38, sh], [-0.27, col], [0.27, sh], [0.38, col]].forEach(([lx, cc]) => { blob(c, [[lx - 0.045, -0.44], [lx + 0.045, -0.44], [lx + 0.035, -0.03], [lx - 0.035, -0.03]], cc, 1, 0.2); dab(c, lx, -0.02, 0.04, 0.025, 0, dark); });
  blob(c, [[-0.5, -0.42], [-0.53, -0.66], [-0.34, -0.78], [0.18, -0.78], [0.42, -0.74], [0.5, -0.56], [0.42, -0.4], [-0.4, -0.38]], col, 1, 0.45);
  blob(c, [[-0.46, -0.46], [0, -0.5], [0.42, -0.47], [0.4, -0.39], [-0.42, -0.38]], sh, 0.55, 0.4);
  dab(c, 0.3, -0.8, 0.1, 0.07, 0, col);
  c.save(); c.translate(0.46, -0.74); c.rotate(hb);
  blob(c, [[-0.06, -0.02], [0.14, -0.08], [0.26, 0.0], [0.16, 0.22], [0.0, 0.22]], col, 1, 0.4);   // neck + dewlap
  blob(c, [[0.12, -0.14], [0.28, -0.18], [0.38, 0.02], [0.36, 0.14], [0.26, 0.12], [0.16, -0.0]], col, 1, 0.4);   // head
  dab(c, 0.35, 0.12, 0.05, 0.04, 0, '#d8a898'); dab(c, 0.37, 0.11, 0.012, 0.01, 0, dark);
  dab(c, 0.27, -0.06, 0.016, 0.016, 0, dark); dab(c, 0.265, -0.065, 0.005, 0.005, 0, '#ffffff', 0.8);
  dab(c, 0.12, -0.1, 0.07, 0.026, -0.5 + sw, sh);
  line(c, [[0.2, -0.16], [0.16, -0.28], [0.2, -0.34]], 0.026, '#8a7a60'); line(c, [[0.24, -0.17], [0.24, -0.3], [0.3, -0.34]], 0.022, '#a08e70', 0.9);
  if (o.garland) for (let i = 0; i < 7; i++) dab(c, 0.04 + i * 0.03, 0.02 + Math.sin(i / 6 * Math.PI) * 0.08, 0.02, 0.02, 0, i % 2 ? '#ff8a2a' : '#ffd24a');
  c.restore();
  line(c, [[-0.5, -0.66], [-0.58 - sw, -0.5], [-0.56 - sw, -0.3]], 0.02, col); dab(c, -0.56 - sw, -0.28, 0.025, 0.04, 0, dark);
  if (o.tilak) dab(c, 0.74, -0.84, 0.014, 0.02, 0, '#d42a2a');
  c.restore();
}
const COWS = ['#efe6d6', '#e8d4b0', '#c89a68', '#f6f0e4', '#d8b890'];
function herd(c, t, list) { list.forEach(([x, y, s, f, k, g], i) => drawCow(c, x, y, s, f, t, { col: COWS[k % COWS.length], graze: g, garland: true })); }
// the festival pole of Shakra (Indra's banner): a tall decorated pole with a long flag
function festPole(c, x, y, h, t, a = 1) {
  c.save(); c.globalAlpha = a; stroke(c, x, y, x, y - h, 14, '#8a5a2a'); stroke(c, x + 3, y, x + 3, y - h, 4, '#c8904a', 0.7);
  for (let i = 0; i < 6; i++) dab(c, x, y - h * (0.2 + i * 0.13), 14, 6, 0, i % 2 ? '#e6b450' : '#c41e1e');
  const fl = Math.sin(t * 3) * 14; blob(c, [[x, y - h], [x + 150, y - h + 20 + fl], [x + 260, y - h + 30 + fl * 1.4], [x + 150, y - h + 70 + fl], [x, y - h + 80]], '#e8b030', 0.95, 0.4);
  line(c, [[x, y - h + 40], [x + 150, y - h + 45 + fl], [x + 250, y - h + 34 + fl * 1.4]], 6, '#c41e1e', 0.8); c.restore();
}
// Airavata (copied from the Ramayana series' A89 art: same white king of elephants)
function drawAiravata(ctx, cx, base, s, t, face = -1) {
  const x = ctx, wh = '#eef0f4', sh = '#b8bcd0', gold = '#e6b450';
  x.save(); x.translate(cx, base); x.scale(s * -face, s);
  [-0.55, -0.3, 0.35, 0.6].forEach((lx, i) => blob(x, [[lx - 0.12, -0.5], [lx + 0.12, -0.5], [lx + 0.13, 0], [lx - 0.13, 0]], i % 2 ? sh : wh, 1, 0.2));
  blob(x, [[-0.85, -0.5], [-0.8, -0.95], [-0.4, -1.15], [0.3, -1.15], [0.7, -1.0], [0.85, -0.6], [0.7, -0.4], [-0.7, -0.4]], wh, 1, 0.45);
  blob(x, [[-0.85, -0.5], [-0.8, -0.8], [-0.3, -0.7], [0.4, -0.75], [0.85, -0.6], [0.7, -0.4], [-0.7, -0.4]], sh, 0.35, 0.45);
  blob(x, [[-0.4, -1.1], [0.35, -1.1], [0.4, -0.6], [0, -0.52], [-0.45, -0.6]], '#b4201c', 1, 0.3); line(x, [[-0.45, -0.6], [0, -0.52], [0.4, -0.6]], 0.05, gold); for (let i = 0; i < 6; i++) dab(x, -0.38 + i * 0.15, -0.58, 0.03, 0.04, 0, gold);
  dab(x, 0.95, -0.95, 0.35, 0.33, 0, wh); blob(x, [[0.75, -1.15], [0.55, -1.0], [0.55, -0.7], [0.75, -0.62], [0.85, -0.9]], sh, 1, 0.4);
  blob(x, [[0.85, -1.25], [1.05, -1.32], [1.2, -1.22], [1.0, -1.12]], gold, 1, 0.3);
  const sw = Math.sin(t * 1.4) * 0.06; line(x, [[1.15, -0.85], [1.3, -0.6], [1.32, -0.3 + sw], [1.25, -0.12], [1.35, -0.05]], 0.14, wh); line(x, [[1.15, -0.85], [1.3, -0.6], [1.32, -0.3 + sw]], 0.04, sh, 0.5);
  line(x, [[1.12, -0.78], [1.3, -0.72], [1.42, -0.8]], 0.05, '#fff8e8'); line(x, [[1.05, -0.76], [1.2, -0.66], [1.3, -0.7]], 0.04, '#f0e6d0');
  dab(x, 1.02, -1.0, 0.035, 0.035, 0, '#1a1018');
  x.restore();
}
// Indra Dev seated on Airavata, riding on a cloud; s = elephant size. face -1 = toward the left
function indraOnAiravata(c, x, y, s, t, o = {}) {
  const bob = Math.sin(t * 1.2) * s * 0.03, yy = y + bob;
  for (let i = 0; i < 12; i++) dab(c, x + (i - 6) * s * 0.22, yy + s * 0.05 + Math.sin(i * 1.7) * s * 0.06, s * 0.35, s * 0.14, 0, i % 2 ? '#f6f0f0' : '#dcd8e8', 0.8);
  if (o.glow) glow(c, x, yy - s * 0.9, s * 1.6, '#fff0c0', 0.35 * o.glow);
  drawAiravata(c, x, yy, s, t, o.face ?? -1);
  return indra(c, x + s * 0.05 * (o.face ?? -1), yy - s * 0.98, s * 2.1, o.face ?? -1, t, Object.assign({ sit: 1, aN: [0.2, 0.05], aF: [0.15, 0.16] }, o.pose || {}), o.light || K_GOLD);
}
function vajra(c, x, y, s, a = 1) { c.save(); c.globalAlpha = a; glow(c, x, y, s * 1.6, '#cfe0ff', 0.5); line(c, [[x - s * 0.6, y], [x + s * 0.6, y]], s * 0.14, '#e6b450'); [-1, 1].forEach(k => { blob(c, [[x + k * s * 0.5, y], [x + k * s * 0.9, y - s * 0.3], [x + k * s * 1.0, y], [x + k * s * 0.9, y + s * 0.3]], '#f0c860', 1, 0.3); }); c.restore(); }
// a gold pot pouring a stream (the abhisheka); from (x,y) to (tx,ty)
function abhisheka(c, x, y, tx, ty, t, a) {
  if (a <= 0) return; c.save(); c.globalAlpha = a;
  for (let i = 0; i < 3; i++) line(c, [[x, y], [lerp(x, tx, 0.5) + Math.sin(t * 6 + i) * 6, lerp(y, ty, 0.4)], [tx + (i - 1) * 10, ty]], 10 - i * 3, i ? '#ffffff' : '#cfe8ff', 0.6);
  for (let i = 0; i < 14; i++) { const k = ((t * 1.6 + i / 14) % 1); dab(c, lerp(x, tx, k) + Math.sin(i * 7) * 14, lerp(y, ty, k * k), 5, 5, 0, '#ffffff', 0.7 * (1 - k)); }
  glow(c, tx, ty, 120, '#ffffff', 0.35); c.restore();
  blob(c, [[x - 30, y - 10], [x - 34, y - 60], [x, y - 80], [x + 34, y - 60], [x + 30, y - 10], [x + 6, y]], '#e6b450', a, 0.4); dab(c, x, y - 82, 18, 8, 0, '#c8902a', a);
}
// rain sheltering under the lifted hill: people and cows crowded in the dry space
function shelter(c, t, cx, base, k) {
  herd(c, t, [[cx - 300, base - 20, 210, 1, 0, 0], [cx + 250, base - 30, 220, -1, 2, 0], [cx - 140, base + 40, 190, 1, 3, 1]]);
  gopa(c, 'gopa2', cx - 360, base + 120, 600, 1, t, { gaze: [0.3, -0.6], aN: [0.12, 0.12], aF: [0.12, 0.14], handN: 'namaste', handF: 'namaste', smile: 0.5 * k }, K_STORM);
  gopa(c, 'gopa1', cx + 370, base + 140, 620, -1, t, { gaze: [0.3, -0.7], aN: [0.18, -0.2], handN: 'palm', smile: 0.4 * k, eye: 1 }, K_STORM);
}

const SHOTS = {
  // 1 — hook: golden sky after the storm; Indra Dev on Airavata above the boy Krishna and his cows. Card from frame 1.
  1(ctx, u, p, sh, t, post) {
    if (LOOK_TEST) return lookTest(ctx, u, p, sh, t, post);
    const cam = { z: lerp(1.04, 1.1, p), y: 40 };
    set(ctx, BG.clear, cam, t, c => { indraOnAiravata(c, 650, 1040, 195, t, { glow: 1, pose: { aN: [0.3, -0.12], handN: 'palm', bless: 0.6, gaze: [0.5, 0.4] } });
      herd(c, t, [[150, 1540, 260, 1, 1, 1], [900, 1600, 280, -1, 0, 0]]);
      krishna(c, 430, 1720, 980, 1, t, { gaze: [0.5, -0.6], smile: 0.55, aN: [0.12, 0.12], aF: [0.12, 0.14], handN: 'namaste', handF: 'namaste' }, K_GOLD); });
    dim(ctx, 0.12);
    post.ui = c => cards(c, sh, u, TL.short ? [-1, -1] : [0.15, 0.45]);
  },
  // 2 — what people believe: an angry Indra Dev, vajra raised in the storm clouds; "to break his pride?"
  2(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.0, 1.12, p), y: 60 - 80 * p }; post.ownCam = true; post.weather = 'storm';
    set(ctx, BG.storm, cam, t, c => { const f = indraOnAiravata(c, 560, 1150, 330, t, { face: -1, light: K_STORM, pose: { brow: 0.8, smile: -0.3, mouth: 0.2, aN: [0.3, -0.32], handN: 'fist', gaze: [0.5, 0.3] } });
      vajra(c, f.handN[0], f.handN[1] - 30, 40, 0.9); });
    post.ui = c => label(c, 'TO BREAK HIS PRIDE?', 420, ease(u, 2.2, 2.7), C_IVORY, 60);
  },
  // 3 — the Harivamsha: Indra's festival comes to Vraja; cowherds raise Shakra's pole; the boy Krishna steps forward
  3(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), k = ease(u, st[1] + 1.4, st[1] + 3.2), cam = { z: lerp(1.0, 1.04, p) + 0.12 * k, x: -80 * k, y: 60 - 40 * k }; post.ownCam = true;
    const kx = lerp(-120, 300, sm(clamp((u - st[1] - 0.6) / 2.2))), walking = u > st[1] + 0.6 && u < st[1] + 2.8;
    set(ctx, BG.vraj, cam, t, c => { festPole(c, 760, 1560, 900, t, ease(u, 0.2, 1.4));
      herd(c, t, [[80, 1450, 200, 1, 2, 1], [620, 1430, 190, -1, 3, 1]]);
      gopa(c, 'gopa2', 650, 1700, 820, -1, t, { gaze: [0.4, -0.2], aN: [0.3, -0.3], handN: 'palm', aF: [0.12, 0.14] });
      gopa(c, 'gopa1', 900, 1720, 860, -1, t, { gaze: [0.4, -0.4], aN: [0.25, -0.35], handN: 'hold', aF: [0.2, -0.3], handF: 'hold' });
      if (u > st[1]) krishna(c, kx, 1760, 900, 1, t, walking ? walkPose(u * 6.4, 0.3, { smile: 0.5, gaze: [0.5, 0] }) : { gaze: [0.5, -0.1], aN: [0.3, -0.05], handN: 'palm', speak: true, mouth: 0.1 }); });
    post.ui = c => { label(c, "INDRA'S FESTIVAL", 420, ease(u, 0.6, 1.0) * (1 - ease(u, st[1] - 0.2, st[1] + 0.2))); label(c, 'YOUNG SHRI KRISHNA', 420, ease(u, st[1] + 0.8, st[1] + 1.2), C_IVORY, 56); };
  },
  // 4 — "we are cowherds; the cows, the mountains and the forests are our gods" (59.20, band)
  4(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.08, 1.16, p), y: 80 }; post.ownCam = true;
    set(ctx, BG.vraj, cam, t, c => { herd(c, t, [[90, 1380, 220, 1, 0, 1], [980, 1400, 230, -1, 2, 0], [760, 1560, 300, -1, 4, 1]]);
      krishna(c, 470, 1760, 1050, 1, t, { speak: true, mouth: 0.15, smile: 0.5, gaze: [0.4, -0.2], aN: [0.34, -0.12], handN: 'palm', aF: [0.12, 0.14] }); });
    post.ui = c => label(c, 'COWS · MOUNTAINS · FORESTS', 420, ease(u, 1.6, 2.1), C_IVORY, 52);
  },
  // 5 — "let the gods worship Indra; we will worship the mountain" (59.59, band): he points to Govardhan
  5(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), m = ease(u, st[1] - 0.2, st[1] + 1.6), cam = { z: lerp(1.0, 1.04, p) + 0.25 * m, x: 170 * m, y: 20 - 120 * m }; post.ownCam = true;   // story camera: to the hill
    set(ctx, BG.vraj, cam, t, c => { if (m > 0) glow(c, GOV[0], GOV[1] - 200, 380, '#fff0b0', 0.45 * m);
      gopa(c, 'gopa2', 160, 1740, 820, 1, t, { gaze: [0.5, -0.3], aN: [0.12, 0.12], aF: [0.12, 0.14], handN: 'namaste', handF: 'namaste', smile: 0.2 + 0.3 * m });
      krishna(c, 470, 1760, 960, 1, t, Object.assign({ speak: true, mouth: 0.15, gaze: [0.6, -0.5 * m], smile: 0.5 }, m > 0.2 ? { aN: [0.36, -0.24], handN: 'point' } : { aN: [0.3, 0.05], handN: 'palm' }));
      drawCow(c, 880, 1600, 300, -1, t, { col: COWS[1], garland: true }); });
    post.ui = c => label(c, 'WORSHIP THE MOUNTAIN', 420, m, C_GOLD, 58);
  },
  // 6 — Indra's storm (61.3-5); then Shri Krishna lifts Govardhan on his left hand and holds it seven nights (61.30, 61.61)
  6(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), L = ease(u, st[1] + 0.3, st[1] + 1.8), cam = { z: lerp(1.04, 1.0, L) + 0.04 * p, y: 40 }; post.ownCam = true; post.weather = 'storm';
    sfxAt(0.4, 'thunder', { g: 1 });
    set(ctx, BG.storm, cam, t, c => {
      if (L < 1) { c.save(); c.globalAlpha = 1 - L; indraOnAiravata(c, 720, 620, 160, t, { light: K_STORM, pose: { brow: 0.8, smile: -0.3, aN: [0.3, -0.3], handN: 'fist', gaze: [-0.5, 0.5] } }); c.restore(); }
      const hy = lerp(1500, 720, sm(L)), hx = 540;
      shelter(c, t, 540, 1560, L);
      const f = krishna(c, hx, 1800, 940, 1, t, { gaze: [0.2, -0.8], smile: 0.5, aN: [0.04, lerp(0.1, -0.7, L)], handN: 'palm', aF: [0.12, 0.14] }, K_STORM);
      if (L > 0) { c.save(); c.globalAlpha = Math.min(1, L * 2); glow(c, f.handN[0], f.handN[1] - 200, 520, '#c8d8ff', 0.25 * L); govardhan(c, f.handN[0], Math.max(hy, f.handN[1] - 6), 500, t, { lift: true, mode: 'storm' }); c.restore(); }
    });
    post.ui = c => label(c, 'SEVEN NIGHTS', 420, ease(u, st[1] + 2.4, st[1] + 2.9), C_IVORY, 60);
  },
  // 7 — the sky clears; Indra Dev comes on Airavata (62.2), anoints him (62.58): "you are the Indra of the cows: Govinda" (62.43, band)
  7(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), d = ease(u, 0, 2.6), an = ease(u, st[1] - 0.4, st[1] + 0.6), g = ease(u, st[1] + 3.0, st[1] + 3.6);
    const cam = { z: lerp(1.0, 1.08, p) + 0.1 * g, y: 20 + 60 * g }; post.ownCam = true; post.divine = 0.6 * g;
    set(ctx, BG.clear, cam, t, c => { divineAura(c, 420, 1300, 600, t, g);
      herd(c, t, [[120, 1500, 240, 1, 0, 0], [960, 1540, 250, -1, 3, 1]]);
      const kf = krishna(c, 320, 1780, 1000, 1, t, { gaze: [0.5, -0.5], smile: 0.55, aN: [0.12, 0.12], aF: [0.12, 0.14], handN: 'namaste', handF: 'namaste', eye: lerp(1, 0.75, an) }, K_GOLD);
      const f = indraOnAiravata(c, 590, lerp(560, 940, sm(d)), 190, t, { glow: 1, pose: { speak: u > st[1], mouth: 0.15, smile: 0.5, gaze: [-0.5, 0.4], aN: [0.34, -0.1], handN: 'hold' } });
      abhisheka(c, f.handN[0] - 20, f.handN[1], kf.HC[0] + 10, kf.HC[1] - 60, t, an * (1 - g * 0.6)); });
    post.ui = c => { label(c, 'INDRA OF THE COWS', 420, ease(u, st[1] + 1.0, st[1] + 1.4) * (1 - g)); label(c, 'GOVINDA', 420, g, C_GOLD, 110); };
  },
  // 8 — the payoff: the worship stopped, but no enmity; both honoured (62.56). Indra Dev and Shri Krishna, hands folded
  8(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), k = ease(u, st[1], st[1] + 1.2), cam = { z: lerp(1.06, 1.14, p), y: 60 }; post.ownCam = true;
    set(ctx, BG.clear, cam, t, c => { glow(c, 540, 1000, 600, '#fff0c0', 0.3 + 0.2 * k);
      indra(c, 720, 1760, 1040, -1, t, { aN: [0.1, 0.12], aF: [0.11, 0.12], handN: 'namaste', handF: 'namaste', smile: 0.55, gaze: [0.5, 0.2] });
      krishna(c, 340, 1780, 1060, 1, t, { smile: 0.6, gaze: [0.5, -0.2], aN: [0.16, -0.06], handN: 'palm', bless: 0.6 * k }, K_GOLD); });
    post.ui = c => label(c, 'NO ENMITY', 420, ease(u, 0.8, 1.2) * (1 - k), C_IVORY, 60);
  },
  9(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
// the owner's pick: three young-Krishna looks side by side (A locked look · B no crown + peacock feather · C B + forest garland)
function lookTest(ctx, u, p, sh, t, post) {
  set(ctx, BG.vraj, { z: 1.0, y: 0 }, t, c => {
    drawCow(c, 900, 1330, 230, -1, t, { col: COWS[0], garland: true });
    gopa(c, 'gopa1', 1000, 1840, 1000, -1, t, { gaze: [-0.4, 0] });
    [['kr_A', 170], ['kr_B', 470], ['kr_C', 770]].forEach(([k, x]) => krishna(c, x, 1840, 1000, 1, t, { gaze: [0.3, 0], smile: 0.5 }, K_DAY, k)); });
  post.ui = c => { [['A', 170], ['B', 470], ['C', 770]].forEach(([s, x]) => textFit(c, s, x, 1900, { size: 90, weight: 900, color: C_GOLD, stroke: 8, shadow: 20 }, 200)); };
}
