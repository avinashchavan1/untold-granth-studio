// ===== Reel M14 — "The Hunter Who Shot Shri Krishna Was Not Vali" — SHORT40, 8 shots =====
// Mahabharata CE Mausala 16.5.16-21 (he lies in great yoga in the empty forest, judges it the time to depart 16.5.18; Jara, a fierce hunter
// looking for deer, comes 16.5.19, takes him for a deer and pierces the sole of his foot 16.5.20, falls at his feet and is comforted 16.5.21);
// Bhagavata 11.30.33-39 (the sole looked like a deer's face; "do not fear, Jara: this was my own wish"). Neither text names Vali.
// Looks: Lord Krishna = krishna_a (owner's pick); Shri Rama and Vali = the Ramayana series' locked looks (copied unchanged below);
// Jara = the engine's minor `hunter` (Claude's pick: dark skin, red sash, bow) in a saffron-orange dhoti. The art shows him SEATED in yoga (the Bhagavata
// image) with the near foot forward, so the arrow can reach the sole; the narration says only "in yoga". No blood, no pain on his face.
Object.assign(CH, {
  rama: { kind: 'man', skin: '#d9ae90', skinSh: '#9c7886', cloth: '#e8b02a', clothSh: '#a8741a', sash: '#b8261e', hair: '#0e0c18', bow: true },   // Ramayana series, owner Dec 13
  vali: { kind: 'man', vanara: true, crown: true, garland: 'gold', skin: '#c08a3a', skinSh: '#7e5426', muzzle: '#f2dcb0', cloth: '#a8301e', clothSh: '#661c14', sash: '#e6b450', hair: '#9a6224' },   // LF01, owner Nov 22
  jara: { kind: 'man', skin: '#8e5e40', skinSh: '#5a3a30', cloth: '#d8782a', clothSh: '#9a4a1a', sash: '#a8302a', hair: '#0e0c18', bow: true },   // the engine's hunter rig in a saffron-orange dhoti (its brown cloth is nearly its skin colour: vibrant-characters rule)
});
function buildScenes() {
  // the forest near Prabhasa in the late afternoon (16.5.16: the empty forest): warm light through tall trees, a great tree at the left, bushes at the right
  const r = rng(1414), sky = newLayer(0.05), far = newLayer(0.25), mid = newLayer(0.6), fg = newLayer(1.25);
  wash(sky.x, r, -M, -M, W + 2 * M, HORIZON + M + 120, [[0, '#4f86c0'], [.35, '#9cc4dc'], [.62, '#f2dcae'], [.82, '#f4c07a'], [1, '#e0a060']], { n: 320, alpha: 0.5, th: [30, 80], len: [240, 700] });
  glow(sky.x, 760, HORIZON - 40, 520, '#fff0c0', 0.6); glow(sky.x, 760, HORIZON - 40, 180, '#fffbe8', 0.55);   // the low sun behind the trees, right of centre
  for (let i = 0; i < 11; i++) dayTree(far.x, r, -120 + i * 130 + r() * 50, HORIZON + 80, 520 + r() * 300, 140, { n: 80, dark: '#4a6e5e', mid: '#6a8e6c', lit: '#a2bc80', hi: '#e8e2b0', trunk: '#5a5048', litDir: 1 });
  const hz = far.x.createLinearGradient(0, HORIZON - 300, 0, HORIZON + 120); hz.addColorStop(0, rgba('#f6e4b8', 0)); hz.addColorStop(1, rgba('#f6e4b8', 0.5)); far.x.fillStyle = hz; far.x.fillRect(-M, HORIZON - 300, W + 2 * M, 420);
  const m = mid.x;
  dayGrass(m, r, HORIZON + 40, H + M, { base: [[0, '#b4bc6a'], [.25, '#7aa24e'], [.6, '#4e7e3a'], [1, '#2a4e2a']], blades: ['#b8d070', '#6aa04a', '#3e6e36'] });
  for (let i = 0; i < 60; i++) { const px = -M + r() * (W + 2 * M), py = HORIZON + 80 + Math.pow(r(), 0.8) * 700; dab(m, px, py, 60 + r() * 90, 10 + r() * 12, 0, rgba('#fff0b8', 0.5), 0.35); }   // sun patches on the grass
  dayTree(m, r, 110, 1560, 1700, 430, { n: 340, litDir: 1, trunk: '#5a3a24', dark: '#1e4a30', mid: '#3a7a40', lit: '#86c05a', hi: '#d8ec98' });   // the great tree he sits under
  for (let i = 0; i < 26; i++) { const bx = 700 + r() * 520, by = 1500 + r() * 140, rr = 70 + r() * 90; dab(m, bx, by - rr * 0.4, rr, rr * 0.7, 0, jit('#2a5a30', r, 8), 1); dab(m, bx + rr * 0.25, by - rr * 0.6, rr * 0.6, rr * 0.4, 0, jit('#5a9a48', r, 10), 0.9); }   // bushes at the right
  m.save(); m.globalCompositeOperation = 'screen'; for (let i = 0; i < 4; i++) { const x0 = 620 + i * 120; const g = m.createLinearGradient(x0 + 300, 0, x0 - 200, 1500); g.addColorStop(0, rgba('#fff2c4', 0.2)); g.addColorStop(1, rgba('#fff2c4', 0)); m.fillStyle = g; m.beginPath(); m.moveTo(x0 + 260, -M); m.lineTo(x0 + 360, -M); m.lineTo(x0 - 120, 1500); m.lineTo(x0 - 260, 1500); m.closePath(); m.fill(); } m.restore();   // sun shafts
  const f = fg.x; for (let i = 0; i < 150; i++) { const px = -M + r() * (W + 2 * M), py = H + 40 + r() * 60, hh = 70 + r() * 130; stroke(f, px, py, px + (r() - .5) * 90, py - hh, 6 + r() * 8, jit(r() < .3 ? '#5a9a48' : '#24482a', r, 8), 1, (r() - .5) * .5); }
  BG.wood = { layers: [sky, far, mid, fg], sky, far, mid, fg };
  // Kishkindha, shot 2's memory: rocky hills under an orange evening sky, a tree trunk in the left foreground that Shri Rama stands behind
  const q = rng(1415), ks = newLayer(0.05), kf = newLayer(0.3), km = newLayer(0.6), kg = newLayer(1.25);
  wash(ks.x, q, -M, -M, W + 2 * M, HORIZON + M + 120, [[0, '#34407a'], [.4, '#a8708a'], [.72, '#f2a462'], [1, '#ffd890']], { n: 420, alpha: 0.45, th: [26, 80], len: [240, 700] });
  glow(ks.x, 660, HORIZON - 70, 300, '#ffe6a8', 0.5);
  [['#a06a5e', 150, 1.4, 0], ['#7a4a4e', 90, 1.1, -40]].forEach(([col, amp, rough, k]) => { const pts = ridge(q, -M, W + M, HORIZON + 30 - k, amp, 18, rough), x = kf.x; x.beginPath(); x.moveTo(-M, HORIZON + 160); pts.forEach(p => x.lineTo(p[0], p[1])); x.lineTo(W + M, HORIZON + 160); x.closePath(); x.fillStyle = col; x.fill(); });
  wash(km.x, q, -M, HORIZON + 60, W + 2 * M, H + M - HORIZON, [[0, '#c8925e'], [.3, '#9a6a44'], [.7, '#6a4a34'], [1, '#3a2a22']], { n: 380, alpha: 0.5, th: [14, 44], len: [120, 420] });
  for (let i = 0; i < 14; i++) { const bx = -M + q() * (W + 2 * M), by = HORIZON + 160 + q() * 500, rr = 40 + q() * 110; blob(km.x, [[bx - rr, by], [bx - rr * 0.7, by - rr * 0.6], [bx, by - rr * 0.8], [bx + rr * 0.8, by - rr * 0.5], [bx + rr, by]], jit('#8a6a5a', q, 10), 1, 0.4); dab(km.x, bx - rr * 0.2, by - rr * 0.6, rr * 0.4, rr * 0.18, 0, '#d8b090', 0.5); }
  const kx = kg.x; kx.fillStyle = '#3a2618'; kx.beginPath(); kx.moveTo(40, H + M); kx.quadraticCurveTo(110, 900, 70, -M); kx.lineTo(210, -M); kx.quadraticCurveTo(200, 900, 250, H + M); kx.closePath(); kx.fill();
  stroke(kx, 200, H + M, 180, -M, 16, '#7a5232', 0.6); for (let i = 0; i < 70; i++) dab(kx, -60 + q() * 420, -M + q() * 260, 50 + q() * 60, 20 + q() * 20, q() * 3, jit(q() < .4 ? '#3e6a34' : '#1e3a22', q, 8), 1);
  for (let i = 0; i < 120; i++) { const px = -M + q() * (W + 2 * M), py = H + 40 + q() * 60, hh = 60 + q() * 120; stroke(kx, px, py, px + (q() - .5) * 90, py - hh, 6 + q() * 8, jit('#3a3018', q, 8), 1, (q() - .5) * .5); }
  BG.kish = { layers: [ks, kf, km, kg], sky: ks, far: kf, mid: km, fg: kg };
}
// the low sun is right of centre: every figure takes its rim light from the right
const L_WOOD = { rim: '#ffe6b0', rimA: 0.85, dir: 1, tint: '#3a2a14', tintA: 0.05 };
const L_KISH = { rim: '#ffcf8a', rimA: 0.9, dir: 1, tint: '#4a2a2a', tintA: 0.08 };
const cards = (c, sh, u, st, y0 = 250, gap = 120, size = 100) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const fig = (c, key, pose, x, y, s, face, light = L_WOOD) => drawFigure(c, CH[key], P(Object.assign({ eye: 1 }, pose)), { x, y, s, face }, light);
const set = (ctx, bg, cam, mid) => { bg.layers.forEach(L => { if (L !== bg.fg) drawLayer(ctx, cam, L); }); if (mid) withCam(ctx, cam, 0.6, mid); drawLayer(ctx, cam, bg.fg); };
// scene B over scene A at alpha a, drawn offscreen first so every inner globalAlpha stays right (a cross-fade inside one shot, or a ghost)
const XF = {};
function over(ctx, a, draw, key = 'a') {
  if (a <= 0) return; if (a >= 1) { draw(ctx); return; }
  const cv = ctx.canvas; let b = XF[key]; if (!b || b.width !== cv.width || b.height !== cv.height) b = XF[key] = mk(cv.width, cv.height);
  const o = b.getContext('2d'); o.setTransform(1, 0, 0, 1, 0, 0); o.globalAlpha = 1; o.globalCompositeOperation = 'source-over'; o.clearRect(0, 0, b.width, b.height); o.setTransform(ctx.getTransform()); draw(o);
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = a; ctx.drawImage(b, 0, 0); ctx.restore();
}
// Lord Krishna seated in yoga (eyes closed, a calm smile, palms on the knees), a soft golden light behind him
function yogi(c, x, y, s, t, pose = {}, aura = 0.35) {
  glow(c, x + s * 0.02, y - s * 0.56, s * 0.42, '#ffe2a0', aura); glow(c, x + s * 0.02, y - s * 0.62, s * 0.16, '#fff4d0', aura * 0.8);
  const f = fig(c, 'krishna', Object.assign({ sit: 1, eye: 0.05, smile: 0.3, brow: -0.05, aN: [0.1, 0.18], aF: [0.11, 0.18], handN: 'palm', handF: 'palm' }, pose), x, y, s, 1);
  peacockFeather(c, f.HC, s, t); return f;
}
// the foot he holds forward (where Jara's arrow strikes): the near knee's end, in front of him on the ground
const footOf = (x, y, s) => [x + s * 0.2, y - s * 0.007];   // the rig's seated lap draws the near foot at (0.2, hipY + 0.078) = (0.2, -0.007)
// an archer at the bow: the draw to the ear (as in M16). The bow in the FAR hand, toward the target; the string hand (near arm) at the
// ear with the elbow high behind the head, so the face stays clear (the old pose crossed the face like a long nose). A hidden pass finds
// the hands; bow, string and arrow go UNDER the figure. draw 0..1 = string hand from the bow to the ear; loose > 0 = released (hand
// opens by the ear, string shivers). pose.up raises (or, negative, lowers) the aim. Returns the figure with .bowH for the arrow's flight.
function aimer(c, key, x, y, s, face, t, pose = {}, light = L_WOOD, draw = 1, loose = 0) {
  const up = pose.up || 0, ear = [-0.026, -0.078 - Math.max(up, 0) * 0.4 - Math.min(up, 0) * 0.12], rest = [0.262, -0.06 - up], ft = [ear[0] - 0.04, ear[1] - 0.005];
  const P = Object.assign({ bow: 0, aF: [0.3, -0.06 - up], handF: 'fist', elN: draw > 0.02 || loose > 0 ? -1 : 1, handN: loose > 0 ? 'relaxed' : 'fist',
    aN: loose > 0 ? ft : [lerp(rest[0], ear[0], draw), lerp(rest[1], ear[1], draw)], gaze: [0.8, 0], brow: 0.45, eye: 0.85, lean: -0.02 }, pose);
  delete P.up;
  c.save(); c.beginPath(); c.rect(-9, -9, 1, 1); c.clip(); const g = fig(c, key, P, x, y, s, face, light); c.restore();
  const B = g.handF, S = loose > 0 || draw <= 0.02 ? null : g.handN;
  bowAt(c, B, S, s, face, t, loose);
  if (S) arrowOn(c, S, B, s);
  const f = fig(c, key, P, x, y, s, face, light);
  f.bowH = [B[0] + face * s * 0.09, B[1]]; return f;
}
// the bow held upright at B, the string pulled to the hand S (or straight, shivering after the shot)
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
// the popular telling: Vali's form, faint and red-gold, behind the hunter (drawn offscreen and laid over at alpha a)
function valiGhost(ctx, a, x, y, s, t) {
  over(ctx, a, o => { glow(o, x, y - s * 0.6, s * 0.5, '#ff8a4a', 0.5); fig(o, 'vali', { aN: [0.1, 0.24], aF: [0.08, 0.26], handN: 'fist', handF: 'fist', brow: 0.5, smile: -0.2, eye: blink(t + 1, 4), gaze: [0.4, 0] }, x, y, s, -1, L_KISH); }, 'ghost');
}

const SHOTS = {
  // 1 — hook: Lord Krishna in yoga under the great tree; at the right Jara, half hidden in the bushes, draws his bow. Card from frame 1.
  1(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.03, 1.08, p), x: -30 * p, y: 30 - 30 * p }; post.ownCam = true;
    set(ctx, BG.wood, cam, c => {
      yogi(c, 300, 1500, 1000, t);
      aimer(c, 'jara', 800, 1660, 900, -1, t, { up: -0.14, gaze: [0.8, 0.3], head: 0.05, eye: blink(t + 0.7, 3.4) * 0.85 });
      for (let i = 0; i < 9; i++) { const bx = 640 + i * 60, by = 1620 + (i % 3) * 30; dab(c, bx, by - 40, 110, 70, 0, i % 2 ? '#2a5a30' : '#336a36', 1); dab(c, bx + 20, by - 80, 60, 34, 0, '#6aa84e', 0.9); }   // the bush he hides behind
    });
    post.ui = c => cards(c, sh, u, TL.short ? [-1, -1] : [0.15, 0.45]);
  },
  // 2 — what people say: (a) Kishkindha, Shri Rama behind a tree shoots Vali (Valmiki 4.16); (b) "so Vali came back as Jara": a faint Vali behind the hunter
  2(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), xf = ease(u, st[1] - 0.3, st[1] + 0.35), fly = ease(u, 1.1, 1.6), hit = u - 1.6;
    post.ownCam = true;
    if (xf < 1) {
      const cam = { z: lerp(1.02, 1.06, Math.min(1, u / st[1])), x: 20 * Math.min(1, u / st[1]), y: 20 };
      set(ctx, BG.kish, cam, c => {
        const v = fig(c, 'vali', { aN: [0.3, -0.12], aF: [0.16, 0.02], handN: 'fist', handF: 'fist', brow: hit > 0 ? 0.9 : -0.6, mouth: hit > 0 ? 0.5 : 0.25, smile: -0.3, eye: hit > 0 ? 1.15 : 1, lean: hit > 0 ? -0.12 * ease(hit, 0, 0.4) : 0.05, gaze: [0.6, 0] }, 830, 1400, 640, -1, L_KISH);
        const r = aimer(c, 'rama', 270, 1650, 920, 1, t, { gaze: [0.8, 0.08], brow: 0.3, smile: 0, eye: 0.9 }, L_KISH, 1, fly > 0 ? Math.max(0.02, ease(u, 1.1, 1.9)) : 0);
        // he stands behind a tree and a bush (Valmiki 4.16): the trunk hides his back, leaves hide his legs
        c.fillStyle = '#3a2618'; c.beginPath(); c.moveTo(-60, 1760); c.quadraticCurveTo(60, 1000, 20, -M); c.lineTo(170, -M); c.quadraticCurveTo(190, 1000, 200, 1760); c.closePath(); c.fill(); stroke(c, 175, 1700, 150, 200, 12, '#6a4628', 0.6);
        for (let i = 0; i < 10; i++) { const bx = 60 + i * 52, by = 1560 + (i % 3) * 40; dab(c, bx, by, 100, 64, 0, i % 2 ? '#2e4a26' : '#3a5a2c', 1); dab(c, bx + 18, by - 40, 54, 30, 0, '#6a8a3e', 0.9); }
        const tx = v.N[0] - 640 * 0.02, ty = v.N[1] + 640 * 0.06;
        if (fly > 0 && fly < 1) arrowTrail(c, r.bowH[0], r.bowH[1], tx, ty, fly, t, { s: 1.1 });
        if (hit > 0) { glow(c, tx, ty, 160, '#ffe0a0', 0.6 * (1 - ease(hit, 0.2, 1.2))); sparks(c, tx, ty, hit, 7, 22, 0.8); }
      });
    }
    if (xf > 0) over(ctx, xf, o => {
      const k = Math.max(0, u - st[1]), cam = { z: lerp(1.03, 1.08, Math.min(1, k / (sh.dur - st[1]))), x: -20, y: 10 };
      set(o, BG.wood, cam, c => {
        valiGhost(c, 0.72 * ease(u, st[1] + 0.5, st[1] + 1.6), 850, 1560, 1060, t);
        aimer(c, 'jara', 640, 1700, 1000, -1, t, { eye: blink(t + 0.7, 3.4) * 0.85 });
      });
    });
  },
  // 3 — the Mahabharata (16.5.18, band): Lord Krishna deep in yoga in the forest; "he knew it was time to go" - the light around him grows
  3(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), g = ease(u, st[1], st[1] + 1.5);
    const cam = { z: lerp(1.04, 1.1, p), x: 20 * p, y: 40 - 50 * p }; post.ownCam = true;
    set(ctx, BG.wood, cam, c => {
      if (g > 0) { c.save(); c.globalCompositeOperation = 'lighter'; glow(c, 560, 700, 520, '#ffe6a8', 0.22 * g); c.restore(); }
      yogi(c, 450, 1580, 1350, t, { smile: 0.35 + 0.1 * g }, 0.35 + 0.25 * g);
      for (let i = 0; i < 6; i++) { const h1 = hash(31 + i), k = ((t * 0.07 + h1) % 1); dab(c, 200 + h1 * 700 + Math.sin(t + i) * 40, 300 + k * 1100, 10, 6, t + i, '#9ac85a', 0.8 * Math.sin(Math.PI * k)); }   // a few leaves drifting down
    });
  },
  // 4 — 16.5.19-20 (band): Jara comes looking for deer, sees a shape through the leaves, takes it for a deer and shoots: the arrow strikes the sole
  4(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), walk = 1 - ease(u, 0, st[1] - 0.2), raise = ease(u, st[1] + 0.3, st[1] + 0.75), draw = ease(u, st[1] + 0.85, st[1] + 1.2), rel = st[1] + 2.3, fly = ease(u, rel, rel + 0.35), hit = u - (rel + 0.35);
    const cam = { z: lerp(1.03, 1.07, p), x: -20 * p, y: 30 }; post.ownCam = true;
    set(ctx, BG.wood, cam, c => {
      const kx = 250, ky = 1300, ks = 820, ft = footOf(kx, ky, ks);
      yogi(c, kx, ky, ks, t, {}, 0.3 + (hit > 0 ? 0.4 * (1 - ease(hit, 0.3, 1.4)) : 0));
      const jx = 760 + 200 * walk, jy = 1250, js = 720;
      let f;
      const lo = 1 - raise;   // walking with the bow low in the far hand, then raising it and a quick draw (the hand crosses his face only briefly)
      f = aimer(c, 'jara', jx, jy, js, -1, t, Object.assign({ up: -0.09, gaze: lo > 0 ? [Math.sin(t * 1.3) * 0.6 + 0.2, 0.05] : [0.8, 0.2], head: 0.04 * Math.sin(t * 1.3) * lo, eye: lo > 0.5 ? blink(t, 3) : 0.85 },
        lo > 0 ? { aF: [lerp(0.3, 0.03, lo), lerp(0.03, 0.34, lo)], aN: [lerp(0.262, 0.1, lo), lerp(0.03, 0.22, lo)], handN: 'relaxed', lN: [0.1 + 0.08 * Math.sin(t * 6) * walk, 0.03], lF: [-0.11 - 0.08 * Math.sin(t * 6) * walk, 0.03] } : {}),
        L_WOOD, draw, u >= rel ? Math.max(0.02, ease(u, rel, rel + 0.8)) : 0);
      for (let i = 0; i < 7; i++) { const bx = 700 + i * 60, by = 1260 + (i % 2) * 24; dab(c, bx, by - 40, 110, 70, 0, i % 2 ? '#2a5a30' : '#336a36', 1); dab(c, bx + 20, by - 80, 60, 34, 0, '#6aa84e', 0.9); }
      if (fly > 0 && fly < 1) arrowTrail(c, f.bowH[0], f.bowH[1], ft[0], ft[1], fly, t, { s: 1 });
      if (hit > 0) { const an = Math.atan2(ft[1] - f.bowH[1], ft[0] - f.bowH[0]); c.save(); c.translate(ft[0], ft[1]); c.rotate(an); stroke(c, -120, 0, 0, 0, 5, '#5a3a1a', 1); for (const g of [-1, 1]) { c.fillStyle = '#c84a3a'; c.beginPath(); c.moveTo(-110, 0); c.lineTo(-132, g * 13); c.lineTo(-98, g * 2); c.closePath(); c.fill(); } c.restore();   // the arrow stays at the sole
        c.save(); c.globalCompositeOperation = 'lighter'; glow(c, ft[0], ft[1], 170, '#ffe6a0', 0.45 + 0.35 * (1 - ease(hit, 0.2, 1.0))); c.restore(); sparks(c, ft[0], ft[1], hit, 11, 16, 0.7); }   // a golden light, no blood
    });
  },
  // 5 — "so was Jara Vali?" (16.5.19, band: a fierce hunter looking for deer): close on Jara; Vali's faint form rises behind him, then is gone
  5(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), gIn = ease(u, 0.3, 1.2), gOut = ease(u, st[1] + 0.6, st[1] + 2.0), look = ease(u, st[1] + 0.2, st[1] + 1.0);
    const cam = { z: lerp(1.04, 1.1, p), x: 20 * p, y: 40 - 40 * p }; post.ownCam = true;
    set(ctx, BG.wood, cam, c => {
      if (gIn * (1 - gOut) > 0) valiGhost(c, 0.68 * gIn * (1 - gOut), 800, 1640, 1180, t);
      if (gOut > 0 && gOut < 1) sparks(c, 760, 880, (u - st[1] - 0.6) * 0.8, 23, 26, 0.5 * (1 - gOut));
      fig(c, 'jara', { bow: 'N', bowAng: 0.2, aN: [0.1, 0.22], aF: [0.08, 0.26], gaze: [lerp(0.6, 0.3, look), lerp(0, 0.2, look)], head: 0.05 * look, brow: lerp(0.3, 0.6, look), smile: lerp(0, -0.15, look), eye: blink(t + 0.4, 3.2) }, 470, 1840, 1300, -1);
    });
  },
  // 6 — he falls at the feet (16.5.21); in the Bhagavata (11.30.39, band) Lord Krishna opens his eyes and blesses him: "do not fear, this was my own wish"
  6(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), fall = ease(u, 0.2, 1.4), wake = ease(u, st[1] - 0.2, st[1] + 0.8), up = ease(u, st[1] + 1.5, st[1] + 2.4);
    const cam = { z: lerp(1.04, 1.09, p), x: 10 * p, y: 40 - 40 * p }; post.ownCam = true;
    set(ctx, BG.wood, cam, c => {
      yogi(c, 300, 1470, 1000, t, Object.assign({ eye: lerp(0.05, blink(t, 4.5), wake), smile: 0.3 + 0.15 * wake, gaze: [0.5, 0.25 - 0.15 * up], speak: u > st[1] + 1.2 }, wake > 0 ? { aN: [lerp(0.1, 0.18, wake), lerp(0.18, -0.06, wake)], handN: 'palm', bless: wake } : {}), 0.35 + 0.2 * wake);
      fig(c, 'jara', Object.assign({}, ACT.kneel, { lean: lerp(0.0, 0.3, fall) * (1 - 0.6 * up), head: lerp(0.0, 0.2, fall) * (1 - 0.8 * up), handN: 'namaste', handF: 'namaste', eye: lerp(1, 0.5, fall) + 0.4 * up, brow: 0.75, smile: -0.25 + 0.3 * up, tear: 0.6 * fall, gaze: [0.5, lerp(0.3, -0.25, up)] }), 770, 1450, 820, -1);
    });
  },
  // 7 — the payoff: "not a story of revenge, but of forgiveness": Lord Krishna's light opens wide; Jara looks up, hands joined
  7(ctx, u, p, sh, t, post) {
    const g = ease(u, 0.2, 1.8);
    const cam = { z: lerp(1.06, 1.1, p), x: 10, y: 0 }; post.ownCam = true;
    set(ctx, BG.wood, cam, c => {
      c.save(); c.globalCompositeOperation = 'lighter'; glow(c, 400, 900, 560 + 200 * g, '#ffe2a0', 0.2 + 0.2 * g); c.restore();
      yogi(c, 300, 1470, 1000, t, { eye: blink(t, 4.5), smile: 0.5, gaze: [0.5, 0.1], aN: [0.18, -0.06], handN: 'palm', bless: 1 }, 0.55 + 0.25 * g);
      fig(c, 'jara', Object.assign({}, ACT.kneel, { lean: 0.08, head: -0.04, eye: blink(t + 1, 3.5), brow: 0.35, smile: 0.35, tear: 0.5, gaze: [0.5, -0.25] }), 770, 1450, 820, -1);
    });
  },
  8(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
