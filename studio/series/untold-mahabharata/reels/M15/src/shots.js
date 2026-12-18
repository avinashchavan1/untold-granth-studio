// ===== Reel M15 — "Yudhishthira Never Said 'Naro Va Kunjaro Va'" — SHORT40, 8 shots (shot 7 is left out of the short cut) =====
// Mahabharata CE Drona Parva 7.164: Bhima kills with his mace an elephant named Ashwatthama and loudly tells Drona "Ashwatthama is slain"
// (7.164.71-73); Drona doubts it and asks Yudhishthira, whom he trusts never to lie (7.164.75, 94-96); Yudhishthira says, unclearly,
// "hataḥ kuñjaraḥ", "slain, the elephant" (7.164.106); his chariot, which always stood four fingers above the earth, comes down (7.164.107);
// Drona takes it that his son is dead (7.164.108); Arjuna: "wearing the armour of truth, you told an untruth" (7.167.35).
// Looks: Yudhishthira, Guru Drona, Bhima (bhima_a + mace), Arjuna (arjuna_b) = the owner's picks. Ashwatthama, Drona's son, is NAMED only
// (a major character with no approved look). Minor, Claude's picks: the elephant "Ashwatthama" (grey, a red-and-gold war cloth: the Ramayana
// series' Airavata drawing recoloured, 7.164.101 calls it "like Indra's elephant"), soldiers and banners as M13. Shot 2 is the POPULAR telling
// ("कहते हैं"): two soft gold shapes, a man and an elephant, show "naro va kunjaro va" (man or elephant). No blood: the elephant sinks in dust.
function buildScenes() {
  // the plain of Kurukshetra on the fifteenth day, afternoon: a hazy gold sky full of dust, low hills, far armies under dust clouds, a trampled field
  const r = rng(1515), sky = newLayer(0.05), far = newLayer(0.25), mid = newLayer(0.6), fg = newLayer(1.25);
  wash(sky.x, r, -M, -M, W + 2 * M, HORIZON + M + 80, [[0, '#4a6a9a'], [.35, '#9aa8b0'], [.6, '#e0c08a'], [.82, '#f0b870'], [1, '#f4d8a0']], { n: 420, alpha: 0.45, th: [26, 80], len: [240, 700] });
  glow(sky.x, 260, 420, 420, '#fff0c8', 0.55); glow(sky.x, 260, 420, 140, '#fffbe8', 0.6);   // the sun high at the left, behind the dust
  for (let i = 0; i < 10; i++) { const cy = 300 + r() * (HORIZON - 420), cx = r() * W, L = 320 + r() * 420; for (let k = 0; k < 3; k++) stroke(sky.x, cx - L / 2 + r() * 60, cy + k * 9, cx + L / 2 - r() * 60, cy + k * 9, 16 + r() * 12, k ? '#f4dcae' : '#c8a888', 0.22, (r() - .5) * .04); }
  [['#a08070', 60, 0.9, 0], ['#86685e', 36, 1.2, -8]].forEach(([col, amp, rough, k]) => { const pts = ridge(r, -M, W + M, HORIZON + 10 - k, amp, 24, rough), x = far.x; x.beginPath(); x.moveTo(-M, HORIZON + 90); pts.forEach(q => x.lineTo(q[0], q[1])); x.lineTo(W + M, HORIZON + 90); x.closePath(); x.fillStyle = col; x.fill(); });
  for (let i = 0; i < 16; i++) { const cx = -M + r() * (W + 2 * M), cy = HORIZON + 10 + r() * 50, rr = 90 + r() * 160; glow(far.x, cx, cy, rr, r() < 0.5 ? '#c8a07a' : '#e0c49a', 0.38); }   // dust of the far armies
  wash(mid.x, r, -M, HORIZON + 30, W + 2 * M, H + M - HORIZON, [[0, '#caa070'], [.25, '#a87a52'], [.6, '#7a5238'], [1, '#3a2620']], { n: 420, alpha: 0.5, th: [14, 44], len: [120, 420] });
  for (let i = 0; i < 46; i++) { const px = -M + r() * (W + 2 * M), py = HORIZON + 120 + Math.pow(r(), 0.8) * 800; dab(mid.x, px, py, 40 + r() * 70, 8 + r() * 10, 0, jit('#6a4632', r, 8), 0.35); }   // trampled patches
  for (let i = 0; i < 26; i++) { const px = -M + r() * (W + 2 * M), py = HORIZON + 200 + r() * 760, an = (r() - 0.5) * 1.2, L = 40 + r() * 50; stroke(mid.x, px, py, px + Math.cos(an) * L, py + Math.sin(an) * L * 0.3, 3, '#4a3020', 0.7); dab(mid.x, px + Math.cos(an) * L, py + Math.sin(an) * L * 0.3, 5, 3, an, '#b83a2a', 0.7); }   // spent arrows on the ground
  const f = fg.x; for (let i = 0; i < 140; i++) { const px = -M + r() * (W + 2 * M), py = H + 40 + r() * 60, hh = 50 + r() * 110; stroke(f, px, py, px + (r() - .5) * 80, py - hh, 6 + r() * 9, jit('#2a1c14', r, 6), 1, (r() - .5) * .5); }
  BG.field = { layers: [sky, far, mid, fg], sky, far, mid, fg };
}
// the sun is high at the left: every figure takes its rim light from the left
const L_FLD = { rim: '#ffe6b8', rimA: 0.85, dir: -1, tint: '#4a3020', tintA: 0.06 };
const cards = (c, sh, u, st, y0 = 250, gap = 120, size = 100) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const fig = (c, key, pose, x, y, s, face, light = L_FLD) => drawFigure(c, CH[key], P(Object.assign({ eye: 1 }, pose)), { x, y, s, face }, light);
const set = (ctx, bg, cam, mid) => { bg.layers.forEach(L => { if (L !== bg.fg) drawLayer(ctx, cam, L); }); if (mid) withCam(ctx, cam, 0.6, mid); drawLayer(ctx, cam, bg.fg); };
// scene B over scene A at alpha a, drawn offscreen first so every inner globalAlpha stays right (a cross-fade inside one shot)
const XF = {};
function over(ctx, a, draw, key = 'a') {
  if (a <= 0) return; if (a >= 1) { draw(ctx); return; }
  const cv = ctx.canvas; let b = XF[key]; if (!b || b.width !== cv.width || b.height !== cv.height) b = XF[key] = mk(cv.width, cv.height);
  const o = b.getContext('2d'); o.setTransform(1, 0, 0, 1, 0, 0); o.globalAlpha = 1; o.globalCompositeOperation = 'source-over'; o.clearRect(0, 0, b.width, b.height); o.setTransform(ctx.getTransform()); draw(o);
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = a; ctx.drawImage(b, 0, 0); ctx.restore();
}
// far ranks across the field (as M13): small soldiers with a banner now and then
function banner(c, x, y, s, t, seed, col = '#b8261e') { stroke(c, x, y + s * 0.9, x, y - s * 0.9, s * 0.04, '#3a2a1a', 1); const w = Math.sin(t * 2 + seed) * s * 0.04; blob(c, [[x, y - s * 0.9], [x + s * 0.7, y - s * 0.82 + w], [x + s * 0.62, y - s * 0.56 + w], [x, y - s * 0.5]], col, 0.95, 0.2); }
function ranks(c, y, n, s, t, seed, o = {}) {
  for (let i = 0; i < n; i++) { const x = -60 + (i + 0.5) * (W + 120) / n + (hash(seed + i) - 0.5) * 24, yy = y + (hash(seed + i * 3) - 0.5) * 12;
    soldier(c, x, yy, s, t, seed + i, { col: o.col || '#3a2430', shield: o.shield || '#9a6a3a', helm: '#8a7a6a' });
    if (i % (o.every || 6) === 3) banner(c, x + s * 0.3, yy - s * 1.9, s, t, seed + i, o.flag || (i % 2 ? '#b8261e' : '#d8782a')); }
}
const army = (c, t) => { ranks(c, 990, 32, 44, t, 5); ranks(c, 1035, 26, 56, t, 11, { every: 4, col: '#2a2a3a', flag: '#e6b450' }); };
// Yudhishthira in his chariot. y = the ground under the wheel; hover 0..1 = the gap of light under the wheel ("four fingers above the earth",
// 7.164.107). A high gilded wall at the side of the car is drawn OVER the rider, so he stands IN the chariot, seen from the hips up.
function ratha(c, x, y, sc, face, t, hover, pose = {}, light = L_FLD) {
  const lift = hover * sc * 0.075, oy = y - sc * 0.355 - lift, wx = x - face * sc * 0.3;
  c.save(); c.translate(wx, y); c.scale(1, 0.2); glow(c, 0, 0, sc * 0.5, '#05040a', 0.5 - 0.3 * hover); c.restore();   // the shadow on the ground
  if (hover > 0) { c.save(); c.globalCompositeOperation = 'lighter'; c.translate(wx, y - lift * 0.5); c.scale(1, 0.32); glow(c, 0, 0, sc * 0.34, '#ffe6a0', 0.75 * hover); glow(c, 0, 0, sc * 0.14, '#fff8e0', 0.7 * hover); c.restore(); }
  const f = fig(c, 'yudhishthira', Object.assign({ eye: blink(t + 0.6, 4.2), gaze: [0.5, 0] }, pose), x - face * sc * 0.1, oy - sc * 0.22, sc * 1.75, face, Object.assign({ shadow: 0 }, light));
  chariot(c, x, oy, sc, face, '#b8863a', '#e6b450');
  c.save(); c.translate(x, oy); c.scale(face * sc, sc);   // the car's high wall: gilded wood, a gold rim, a row of studs and two lotus discs
  blob(c, [[-0.8, -0.5], [-0.78, -0.94], [-0.3, -1.02], [0.4, -0.98], [0.74, -0.8], [0.84, -0.5]], '#b07a34', 1, 0.3);
  blob(c, [[-0.8, -0.5], [-0.79, -0.7], [0.0, -0.74], [0.8, -0.66], [0.84, -0.5]], '#8a5a24', 0.55, 0.3);
  line(c, [[-0.78, -0.94], [-0.3, -1.02], [0.4, -0.98], [0.74, -0.8]], 0.035, '#e6b450'); line(c, [[-0.8, -0.52], [0.84, -0.52]], 0.03, '#e6b450');
  for (let i = 0; i < 8; i++) dab(c, -0.66 + i * 0.19, -0.6, 0.02, 0.02, 0, '#f0c860');
  for (const lx of [-0.4, 0.35]) { dab(c, lx, -0.8, 0.09, 0.09, 0, '#e6b450'); dab(c, lx, -0.8, 0.055, 0.055, 0, '#a8301e'); dab(c, lx - 0.02, -0.82, 0.02, 0.02, 0, '#fff0c0', 0.8); }
  c.restore();
  if (hover > 0) { c.save(); c.globalCompositeOperation = 'lighter'; glow(c, wx, y - lift, sc * 0.1, '#fff2c0', 0.45 * hover); c.restore(); }   // the light kissing the rim
  return f;
}
// the elephant "Ashwatthama" (7.164.71, 101): the Ramayana series' Airavata drawing, grey, a red-and-gold war cloth. face -1: head to the
// right, +1: head to the left. fall 0..1: the front legs fold, the body sinks and tips forward, the eye closes, the trunk hangs limp (no blood)
function gaja(ctx, cx, base, s, t, face = -1, fall = 0, o = {}) {
  const x = ctx, wh = o.flat || '#9a96a2', sh = o.flat || '#6c6878', gold = o.flat || '#e6b450', red = o.flat || '#a82a20', tusk = o.flat || '#fff8e8';
  x.save(); x.translate(cx, base); x.scale(s * -face, s);
  x.translate(-0.55, 0); x.rotate(0.2 * fall); x.translate(0.55, 0.18 * fall);   // tip forward about the hind legs and sink
  [-0.55, -0.3, 0.35, 0.6].forEach((lx, i) => { const k = lx > 0 ? 1 - 0.55 * fall : 1 - 0.15 * fall; blob(x, [[lx - 0.12, -0.5], [lx + 0.12, -0.5], [lx + 0.13, -0.5 + 0.5 * k], [lx - 0.13, -0.5 + 0.5 * k]], i % 2 ? sh : wh, 1, 0.2); });
  blob(x, [[-0.85, -0.5], [-0.8, -0.95], [-0.4, -1.15], [0.3, -1.15], [0.7, -1.0], [0.85, -0.6], [0.7, -0.4], [-0.7, -0.4]], wh, 1, 0.45);
  if (!o.flat) blob(x, [[-0.85, -0.5], [-0.8, -0.8], [-0.3, -0.7], [0.4, -0.75], [0.85, -0.6], [0.7, -0.4], [-0.7, -0.4]], sh, 0.35, 0.45);
  blob(x, [[-0.4, -1.1], [0.35, -1.1], [0.4, -0.6], [0, -0.52], [-0.45, -0.6]], red, 1, 0.3);
  if (!o.flat) { line(x, [[-0.45, -0.6], [0, -0.52], [0.4, -0.6]], 0.05, gold); for (let i = 0; i < 6; i++) dab(x, -0.38 + i * 0.15, -0.58, 0.03, 0.04, 0, gold); }
  dab(x, 0.95, -0.95, 0.35, 0.33, 0, wh); blob(x, [[0.75, -1.15], [0.55, -1.0], [0.55, -0.7], [0.75, -0.62], [0.85, -0.9]], sh, 1, 0.4);   // head + ear
  blob(x, [[0.85, -1.25], [1.05, -1.32], [1.2, -1.22], [1.0, -1.12]], gold, 1, 0.3);   // the gold forehead plate
  const sw = Math.sin(t * 1.4) * 0.06 * (1 - fall), dn = 0.12 * fall;
  line(x, [[1.15, -0.85], [1.3, -0.6], [1.32 - dn, -0.3 + sw + dn], [1.25 - dn, -0.12 + dn], [1.35 - 2 * dn, -0.05 + 1.2 * dn]], 0.14, wh); if (!o.flat) line(x, [[1.15, -0.85], [1.3, -0.6], [1.32 - dn, -0.3 + sw + dn]], 0.04, sh, 0.5);
  line(x, [[1.12, -0.78], [1.3, -0.72], [1.42, -0.8]], 0.05, tusk); line(x, [[1.05, -0.76], [1.2, -0.66], [1.3, -0.7]], 0.04, o.flat || '#f0e6d0');
  if (!o.flat) { if (fall > 0.5) stroke(x, 0.98, -1.0, 1.06, -0.99, 0.018, '#1a1018', 1); else dab(x, 1.02, -1.0, 0.035, 0.035, 0, '#1a1018'); }
  x.restore();
}
// "naro va kunjaro va": a soft gold man and a soft gold elephant in the air, each glowing in turn (the popular telling's "man or elephant")
function manGlyph(c, x, y, s, a, col = '#e8a838') {
  if (a <= 0) return; c.save(); c.globalAlpha = a;
  glow(c, x, y - s * 0.5, s * 0.6, '#fff2c8', 0.45); dab(c, x, y - s * 0.86, s * 0.1, s * 0.11, 0, col, 0.9);
  blob(c, [[x - s * 0.15, y - s * 0.72], [x + s * 0.15, y - s * 0.72], [x + s * 0.12, y - s * 0.3], [x - s * 0.12, y - s * 0.3]], col, 0.85, 0.4);
  line(c, [[x - s * 0.15, y - s * 0.7], [x - s * 0.24, y - s * 0.45]], s * 0.05, col, 0.85); line(c, [[x + s * 0.15, y - s * 0.7], [x + s * 0.24, y - s * 0.45]], s * 0.05, col, 0.85);
  line(c, [[x - s * 0.07, y - s * 0.32], [x - s * 0.09, y]], s * 0.06, col, 0.85); line(c, [[x + s * 0.07, y - s * 0.32], [x + s * 0.09, y]], s * 0.06, col, 0.85);
  c.restore();
}
function gajaGlyph(c, x, y, s, t, a, col = '#e8a838') {
  if (a <= 0) return; c.save(); c.globalAlpha = a; glow(c, x + s * 0.2, y - s * 0.6, s * 0.9, '#fff2c8', 0.45); gaja(c, x, y, s, t, -1, 0, { flat: col }); c.restore();
}
// Bhima's mace in his near hand (the rig's own mace is switched off with mace: 0): dir = where the head points
function maceIn(c, f, s, dir) { const dl = Math.hypot(dir[0], dir[1]) || 1; c.save(); c.translate(f.handN[0], f.handN[1]); c.scale(s, s); drawMace(c, [0, 0], [dir[0] / dl, dir[1] / dl], 0.42); c.restore(); }

const SHOTS = {
  // 1 — hook: Yudhishthira in his chariot, close; the chariot floats a hand's breadth above the field in a soft gold light. Card from frame 1.
  1(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), q = ease(u, st[1] - 0.3, sh.dur);
    const cam = { z: lerp(1.03, 1.07, p) + 0.03 * q, x: 20 * p, y: 30 - 40 * q }; post.ownCam = true;
    set(ctx, BG.field, cam, c => {
      army(c, t);
      ratha(c, 560, 1920, 600, 1, t, 1, { gaze: [0.45, 0.1 + 0.2 * q], head: 0.04 + 0.06 * q, brow: 0.35 + 0.3 * q, smile: 0.05 - 0.2 * q, eye: blink(t + 0.6, 4.2) * (1 - 0.3 * q), aN: [0.16, 0.12], handN: 'palm', aF: [0.1, 0.24] });
    });
    post.ui = c => cards(c, sh, u, TL.short ? [-1, -1] : [0.15, 0.45]);
  },
  // 2 — what people say: Guru Drona (left, near) asks; Yudhishthira (right, in his chariot) answers "naro va kunjaro va": a man and an elephant glow in turn
  2(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), g = ease(u, st[1] - 0.1, st[1] + 0.6), sw = Math.sin((u - st[1]) * 3.2) * 0.5 + 0.5;
    const cam = { z: lerp(1.02, 1.07, p), x: 20 * p, y: 30 - 20 * p }; post.ownCam = true;
    set(ctx, BG.field, cam, c => {
      army(c, t);
      ratha(c, 800, 1560, 360, -1, t, 1, { gaze: [0.5, 0.05], brow: 0.3, smile: 0.05, speak: u > st[1] && u < sh.dur - 0.4, aN: [0.2, 0.05], handN: 'palm', aF: [0.1, 0.22], handF: 'hold' });
      fig(c, 'drona', { bow: 'N', bowAng: 0.1, aN: [0.14, 0.08], aF: [0.2, 0.0], handF: 'palm', gaze: [0.5, -0.05], brow: 0.4, smile: -0.1, eye: blink(t + 1, 4.3) }, 300, 1880, 1060, 1);
      if (g > 0) { manGlyph(c, 400, 640, 280, g * (0.45 + 0.5 * sw)); gajaGlyph(c, 600, 640, 150, t, g * (0.45 + 0.5 * (1 - sw))); }
    });
  },
  // 3 — the Mahabharata (7.164.71-73, band): Bhima strikes the great elephant named Ashwatthama with his mace; it sinks in dust; then he shouts
  3(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), up = ease(u, 0.5, 2.0), hitT = st[1] - 1.1, sw = ease(u, hitT - 0.35, hitT), fall = ease(u, hitT, hitT + 1.4), cry = ease(u, st[1] - 0.1, st[1] + 0.5);
    const cam = { z: lerp(1.03, 1.08, p), x: -30 * p, y: 30 - 30 * p }; post.ownCam = true;
    set(ctx, BG.field, cam, c => {
      army(c, t);
      gaja(c, 1400, 1640, 720, t, 1, fall);
      if (u > hitT + 0.6) { dustBurst(c, 760, 1650, u - hitT - 0.6, 15, 1.8, 1.5); dustBurst(c, 1000, 1670, u - hitT - 0.7, 19, 1.6, 1.4); }
      if (u > hitT && u < hitT + 0.6) { c.save(); c.globalCompositeOperation = 'lighter'; glow(c, 700, 880, 170, '#ffe0a0', 0.6 * (1 - (u - hitT) / 0.6)); c.restore(); }
      const s = 1040, aN = cry > 0 ? [lerp(0.36, 0.2, cry), lerp(0.0, -0.4, cry)] : [lerp(0.12, 0.36, sw), lerp(lerp(0.3, -0.42, up), 0.0, sw)];
      const f = fig(c, 'bhima', { mace: 0, aN, handN: 'fist', aF: [0.0, 0.22], lean: 0.12 * sw * (1 - cry) - 0.04 * cry, brow: -0.6 + 0.5 * cry, mouth: cry > 0 ? 0.55 : 0, smile: -0.2, eye: blink(t + 2, 3.8), gaze: [0.6, -0.1 - 0.15 * cry], lN: [0.22, 0.05], lF: [-0.2, 0.04] }, 300, 1820, s, 1);
      const dir = cry > 0 ? [lerp(1, 0.15, cry), lerp(0.35, -1, cry)] : [lerp(-0.45, 1, sw), lerp(-1, 0.35, sw)];   // the mace turns up smoothly after the blow
      maceIn(c, f, s, dir);
    });
  },
  // 4 — Drona doubts (7.164.75); he turns to Yudhishthira, who never lied (7.164.94-96): the soft gold light of truth under his chariot
  4(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), tn = ease(u, st[1] - 0.2, st[1] + 0.5);
    const cam = { z: lerp(1.03, 1.08, p), x: -20 * p, y: 40 - 30 * p }; post.ownCam = true;
    set(ctx, BG.field, cam, c => {
      army(c, t);
      ratha(c, 820, 1540, 340, -1, t, 1, { gaze: [0.5, 0.05], brow: 0.25, smile: 0.1, aN: [0.12, 0.2], aF: [0.1, 0.22], handN: 'hold', handF: 'hold' });
      c.save(); c.globalCompositeOperation = 'lighter'; glow(c, 790, 900, 260, '#fff0c8', 0.18 + 0.14 * tn); c.restore();
      fig(c, 'drona', Object.assign({ bow: 'N', bowAng: 0.15, aN: [0.14, 0.1], gaze: [lerp(0.3, 0.6, tn), lerp(0.2, -0.05, tn)], head: 0.06 * (1 - tn), brow: lerp(-0.35, 0.1, tn), smile: -0.2, eye: blink(t + 1, 4.3) * lerp(0.8, 1, tn) },
        tn > 0 ? { aF: [lerp(0.08, 0.26, tn), lerp(0.26, -0.02, tn)], handF: 'palm' } : { aF: [0.08, 0.26] }), 330, 1900, 1100, 1);
    });
  },
  // 5 — the key beat (7.164.106, band): close on Yudhishthira, eyes down, half turned away, speaking unclearly; then Drona: "his son is gone" (7.164.108)
  5(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), xf = ease(u, st[1] - 0.35, st[1] + 0.25), sp = u > st[0] + 0.3 && u < st[1] - 0.3;
    post.ownCam = true;
    if (xf < 1) {
      const k = Math.min(1, u / st[1]), cam = { z: lerp(1.04, 1.1, k), x: -20 * k, y: 40 - 40 * k };
      set(ctx, BG.field, cam, c => {
        army(c, t);
        c.save(); c.globalCompositeOperation = 'lighter'; glow(c, 520, 1000, 420, '#fff0c8', 0.16); c.restore();
        ratha(c, 520, 2100, 720, -1, t, 1, { gaze: [0.35, 0.55], head: 0.16, brow: 0.75, smile: -0.3, eye: sp ? 0.45 : blink(t, 4) * 0.55, speak: sp, aN: [0.1, 0.22], aF: [0.1, 0.24], handN: 'hold', handF: 'hold' });
      });
    }
    if (xf > 0) over(ctx, xf, o => {
      const k = Math.max(0, u - st[1]) / Math.max(1, sh.dur - st[1]), cam = { z: lerp(1.04, 1.09, k), x: 20 * k, y: 30 - 30 * k }, gr = ease(u, st[1] + 0.2, st[1] + 1.6);
      set(o, BG.field, cam, c => {
        army(c, t);
        fig(c, 'drona', { bow: 'N', bowAng: lerp(0.15, 1.1, gr), aN: [lerp(0.14, 0.08, gr), lerp(0.1, 0.32, gr)], aF: [0.06, 0.3], head: 0.18 * gr, gaze: [0.4, 0.2 + 0.4 * gr], brow: 0.5 + 0.4 * gr, smile: -0.35, eye: lerp(1.05, 0.15, gr), tear: 0.7 * gr, mouth: 0 }, 470, 1880, 1300, 1);
      });
    });
  },
  // 6 — 7.164.107 (band): the chariot that always ran four fingers above the earth comes down: the light under the wheel goes out, dust
  6(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), dropT = st[1] + 0.15, d = ease(u, dropT, dropT + 0.22), hov = 1 - d;
    const cam = { z: lerp(1.03, 1.07, p), x: 10 * p, y: 20 }; post.ownCam = true;
    set(ctx, BG.field, cam, c => {
      army(c, t);
      ratha(c, 560, 1680, 480, 1, t, hov, { gaze: [0.4, 0.2 + 0.35 * d], head: 0.05 + 0.12 * d, brow: 0.45 + 0.35 * d, smile: -0.1 - 0.2 * d, eye: blink(t + 0.6, 4.2) * (1 - 0.35 * d), aN: [0.12, 0.2], aF: [0.1, 0.22], handN: 'hold', handF: 'hold' });
      if (u > dropT + 0.15) { dustBurst(c, 400, 1690, u - dropT - 0.15, 33, 1.8, 1.2); dustBurst(c, 700, 1700, u - dropT - 0.2, 37, 1.4, 1.0); }
    });
  },
  // 7 — (left out of the short cut) Arjuna (7.167.35): "wearing the armour of truth, you told an untruth"; Yudhishthira bows his head
  7(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.03, 1.07, p), x: 10 * p, y: 30 }; post.ownCam = true;
    set(ctx, BG.field, cam, c => {
      army(c, t);
      fig(c, 'yudhishthira', { head: 0.16, gaze: [0.3, 0.5], brow: 0.7, smile: -0.25, eye: 0.5, aN: [0.1, 0.22], aF: [0.1, 0.24] }, 760, 1800, 1000, -1);
      fig(c, 'arjuna', Object.assign({}, ACT.explain, { bow: 0, speak: true, gaze: [0.6, 0], brow: 0.4, smile: -0.2, eye: blink(t, 3.8) }), 300, 1820, 1040, 1);
    });
  },
  8(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
