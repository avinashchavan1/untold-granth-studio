// ===== Reel M10 — "Draupadi Never Said 'A Blind Man's Son Is Blind'" — SHORT40, 8 shots, painted (M05 look; was a Flow cut) =====
// MBh CE Sabha 2.43.3-5 (Duryodhana takes water for floor and falls in, clothes and all); 2.43.6-7 (servants laugh; Bhima, Arjuna and the twins laugh);
// 2.46.30 (Duryodhana to his father: Draupadi laughed too, with the women); 2.46.33-34 (Sahadeva: "King, this way"); 2.43.13-15 (envy at the Pandavas' splendour).
// Looks: draupadi, bhima, arjuna = owner's picks; duryodhana = approved look (maroon + black, tall crown, gold mace), painted;
// minor, Claude's picks: Nakula (teal), Sahadeva (leaf green), servants (ivory), palace ladies (rose), Dhritarashtra (as M05).
function buildScenes() { BG.court = buildCourt(); BG.pal = buildPalace(); }
const K_DAY = { rim: '#fff0c8', rimA: 0.8, dir: 1, tint: '#3a2a20', tintA: 0.1 };
const K_DAY_L = { rim: '#fff0c8', rimA: 0.8, dir: -1, tint: '#3a2a20', tintA: 0.1 };
const K_LAMP = { rim: '#ffc878', rimA: 0.9, dir: 1, tint: '#3a1830', tintA: 0.18 };
const K_LAMP_L = { rim: '#ffc878', rimA: 0.9, dir: -1, tint: '#3a1830', tintA: 0.18 };
const dim = (ctx, a = 0.3, col = '#05061a') => { ctx.fillStyle = rgba(col, a); ctx.fillRect(0, 0, W, H); };
const cards = (c, sh, u, st, y0 = 250, gap = 120, size = 100) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const label = (c, s, y, q, col = C_GOLD, size = 64) => { if (q > 0) textFit(c, s, 540, y + (1 - q) * 14, { size, weight: 900, color: col, ls: 5, alpha: q, stroke: 8, shadow: 24 }, 900); };
const fig = (c, key, pose, x, y, s, face, light) => drawFigure(c, CH[key], P(Object.assign({ eye: 1 }, pose)), { x, y, s, face }, light);
const hall = (ctx, cam, t, mid) => court(ctx, BG.court, cam, t, mid);
const pal = (ctx, cam, t, mid) => { palace(ctx, BG.pal, cam, t, mid); drawLayer(ctx, cam, BG.pal.fg); };
const LAUGH = { smile: 0.9, mouth: 0.35, eye: 0.55, head: -0.05 };
// the crystal pool of the Maya hall: back half before the figures, front lip after (so a figure stands in it to the waist)
const POOL = [520, 1640, 470, 120];
function poolBack(c, t) { const [x, y, rx, ry] = POOL; c.save(); c.beginPath(); c.ellipse(x, y, rx, ry, 0, 0, TAU); const g = c.createLinearGradient(0, y - ry, 0, y + ry); g.addColorStop(0, '#7ab8d8'); g.addColorStop(1, '#2a5a8a'); c.fillStyle = g; c.globalAlpha = 0.9; c.fill(); c.lineWidth = 10; c.strokeStyle = '#e6c890'; c.stroke(); c.restore(); for (let i = 0; i < 3; i++) ripples(c, x - 200 + i * 200, y, t, 0.6, 1, i); }
function poolFront(c, t, a = 0.8) { const [x, y, rx, ry] = POOL; c.save(); c.beginPath(); c.ellipse(x, y, rx, ry, 0, 0, Math.PI); c.lineTo(x - rx, y); c.closePath(); c.fillStyle = rgba('#4a8ab8', a); c.fill(); c.globalCompositeOperation = 'lighter'; for (let i = 0; i < 6; i++) stroke(c, x - rx * 0.8 + i * rx * 0.3 + Math.sin(t * 2 + i) * 20, y + 20 + (i % 2) * 30, x - rx * 0.65 + i * rx * 0.3 + Math.sin(t * 2 + i) * 20, y + 20 + (i % 2) * 30, 4, '#eef6ff', 0.35); c.restore(); }
// a splash: drops thrown up and falling (u = seconds since the fall)
function splash(c, x, y, u, a = 1) { if (u < 0 || u > 1.4) return; c.save(); c.globalCompositeOperation = 'lighter';
  for (let i = 0; i < 40; i++) { const ang = -Math.PI / 2 + (hash(i) - 0.5) * 2.4, v = 600 + hash(i + 9) * 700, px = x + Math.cos(ang) * v * u * 0.6, py = y + Math.sin(ang) * v * u + 900 * u * u;
    dab(c, px, py, 8, 12, ang, '#e8f4ff', a * 0.8 * (1 - u / 1.4)); }
  c.restore(); }
const dury = (c, x, y, s, face, t, pose = {}, light = K_DAY) => fig(c, 'duryodhana', Object.assign({ eye: blink(t, 2), brow: 0.5, smile: -0.1 }, pose), x, y, s, face, light);
const inPool = (c, fn) => { c.save(); c.beginPath(); c.rect(-4000, -4000, 9000, 4000 + POOL[1] + 6); c.clip(); fn(); c.restore(); };   // only what is above the water line
const wetDury = (c, t, x = 520, s = 820, pose = {}) => inPool(c, () => { dury(c, x, POOL[1] + s * 0.42, s, 1, t, Object.assign({ brow: 0.9, smile: -0.4, mouth: 0.1, aN: [0.18, 0.06], aF: [0.16, 0.08], handN: 'fist', handF: 'fist', gaze: [0.5, -0.1] }, pose)); });

const SHOTS = {
  // 1 — hook: Duryodhana standing in the pool, drenched and furious. Card from frame 1; "so what happened?" pushes in.
  1(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), q = ease(u, st[1] - 0.2, st[1] + 1.4);
    const cam = { z: lerp(1.04, 1.08, p) + 0.08 * q, x: -10 * q, y: 170 + 60 * q }; post.ownCam = true;   // QA: keep his face above the captions
    hall(ctx, cam, t, c => { poolBack(c, t); wetDury(c, t, 520, 860, { gaze: [0.3, -0.2 + 0.2 * q] }); poolFront(c, t); });
    dim(ctx, 0.06);
    post.ui = c => cards(c, sh, u, TL.short ? [-1, -1] : [0.15, 0.45]);
  },
  // 2 — the popular telling: he falls, and Draupadi laughs "a blind man's son is blind"; that taunt led to the war
  2(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), fall = 2.6, f = ease(u, fall - 0.3, fall + 0.2), war = ease(u, st[1], st[1] + 1.2);
    const cam = { z: lerp(1.02, 1.06, p), y: 60 }; post.ownCam = true; sfxAt(fall, 'cut', { cut: 'whip' });
    hall(ctx, cam, t, c => { poolBack(c, t);
      const D = () => { if (f < 1) dury(c, 380, lerp(1640, POOL[1] + 300, f), 720, 1, t, walkPose(u * 5.6, 0.32 * (1 - f), { smile: 0.2, gaze: [0.4, 0] }));
      else dury(c, 380, POOL[1] + 300, 720, 1, t, { brow: 0.9, smile: -0.4, gaze: [0.5, -0.2], aN: [0.2, -0.1], aF: [0.2, -0.05], handN: 'palm', handF: 'palm' }); }; if (f > 0.4) inPool(c, D); else D();
      poolFront(c, t); splash(c, 400, POOL[1], u - fall);
      fig(c, 'draupadi', u > fall + 0.4 ? Object.assign({ aN: [0.3, -0.05], handN: 'point', gaze: [-0.5, 0.2], speak: true, aF: [0.08, 0.2] }, LAUGH) : { gaze: [-0.4, 0.1], eye: blink(t, 4), smile: 0.2 }, 880, 1500, 640, -1, K_DAY_L); });
    if (war > 0) { ctx.fillStyle = rgba('#6a1a10', 0.3 * war); ctx.fillRect(0, 0, W, H); withCam(ctx, cam, 0.6, c => embers(c, t, 7, 20, 540, 1500, 700, war)); }
    dim(ctx, 0.05);
    post.ui = c => { label(c, 'THE POPULAR STORY', 420, ease(u, 0.4, 0.9) * (1 - war), C_IVORY, 52); label(c, 'THE TAUNT THAT STARTED A WAR?', 420, war, C_IVORY, 44); };
  },
  // 3 — the text (2.43.3-5): he takes the water for floor, steps on, and falls in, clothes and all
  3(ctx, u, p, sh, t, post) {
    const fall = 5.55, f = ease(u, fall - 0.35, fall + 0.15), x = lerp(120, 470, sm(clamp(u / (fall - 0.3))));
    const cam = { z: lerp(1.02, 1.08, p) + 0.05 * f, x: 40 * p, y: 60 }; post.ownCam = true; post.shake = u > fall ? 0.5 * Math.exp(-(u - fall) * 4) : 0; sfxAt(fall, 'cut', { cut: 'whip' });
    hall(ctx, cam, t, c => { poolBack(c, t);
      const D = () => { if (f < 1) dury(c, x, lerp(1600, POOL[1] + 330, f), 780, 1, t, Object.assign(walkPose(u * 5.2, 0.34 * (1 - f), { smile: 0.35, gaze: [0.5, -0.2], brow: 0.1 }), f > 0 ? { aN: [0.2, -0.3 * f], aF: [0.2, -0.3 * f], handN: 'palm', handF: 'palm', mouth: 0.4 * f, brow: 0.8 * f } : {}));
      else dury(c, x, POOL[1] + 330, 780, 1, t, { brow: 0.9, smile: -0.5, mouth: 0.25, gaze: [0.4, -0.3], aN: [0.25, -0.05], aF: [0.22, -0.02], handN: 'palm', handF: 'palm' }); }; if (f > 0.4) inPool(c, D); else D();
      poolFront(c, t); splash(c, x + 30, POOL[1], u - fall); });
    dim(ctx, 0.05);
    post.ui = c => label(c, 'WATER, NOT FLOOR', 420, ease(u, 2.0, 2.5));
  },
  // 4 — the servants burst out laughing; Bhima, Arjuna, Nakula and Sahadeva laughed too (2.43.6-7, band)
  4(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), b = ease(u, st[1] - 0.3, st[1] + 0.3);
    const cam = { z: lerp(1.04, 1.08, p), y: 40 }; post.ownCam = true;
    hall(ctx, cam, t, c => {
      if (b < 1) { c.save(); c.globalAlpha = 1 - b; [[640, 1460, 1, 0], [800, 1480, 2, -1], [930, 1470, 3, -1]].forEach(([x, y, i, f]) => fig(c, 'servant', Object.assign({}, LAUGH, { eye: 0.5 + 0.1 * Math.sin(t * 9 + i), aN: [0.15, -0.05 + 0.04 * Math.sin(t * 8 + i)], handN: 'palm', gaze: [-0.5, 0.3] }), x, y, 520, -1, K_DAY_L)); c.restore(); }
      if (b > 0) { c.save(); c.globalAlpha = b; [['bhima', 640, 1470, 580], ['arjuna', 760, 1460, 560], ['nakula', 880, 1450, 520], ['sahadeva', 990, 1450, 520]].forEach(([k, x, y, s], i) => fig(c, k, Object.assign({}, LAUGH, { eye: 0.5 + 0.1 * Math.sin(t * 9 + i), aN: [0.12, 0.05 + 0.03 * Math.sin(t * 8 + i)], gaze: [-0.5, 0.3] }), x, y, s, -1, K_DAY_L)); c.restore(); }
      poolBack(c, t); wetDury(c, t, 330, 820, { gaze: [0.6, -0.1], brow: 1.0 }); poolFront(c, t); });
    dim(ctx, 0.05);
    post.ui = c => { label(c, 'THE SERVANTS LAUGHED', 420, ease(u, 0.6, 1.0) * (1 - b), C_IVORY, 52); label(c, 'AND THE FOUR BROTHERS', 420, ease(u, st[1] + 0.2, st[1] + 0.6), C_IVORY, 52); };
  },
  // 5 — later, to his blind father (2.46.30, band): "Draupadi laughed too, with the women" — just laughter; no 'blind' line in the episode
  5(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), mem = ease(u, 2.4, 2.9) * (1 - ease(u, st[1] - 0.4, st[1])), no = ease(u, st[1] + 1.2, st[1] + 1.8);
    const cam = { z: lerp(1.04, 1.1, p), x: 20, y: 60 }; post.ownCam = true;
    pal(ctx, cam, t, c => {
      fig(c, 'dhrita', { sit: 1, eye: 0, smile: 0.0, gaze: [0.4, 0], aN: [0.12, 0.2], aF: [0.1, 0.22], brow: 0.3 }, 300, 1460, 960, 1, K_LAMP);
      dury(c, 800, 1690, 880, -1, t, { speak: u < st[1], aN: [0.3, -0.05], handN: 'palm', brow: 0.7, smile: -0.3, gaze: [-0.5, 0] }, K_LAMP_L);
      if (mem > 0) { c.save(); c.globalAlpha = 0.85 * mem; glow(c, 560, 760, 280, '#ffe8c0', 0.4); fig(c, 'draupadi', Object.assign({}, LAUGH, { aN: [0.1, -0.1], handN: 'palm' }), 500, 1000, 400, 1, K_LAMP); fig(c, 'maid', Object.assign({}, LAUGH, { aN: [0.1, 0.0], handN: 'palm' }), 650, 1000, 380, -1, K_LAMP_L); c.restore(); } });
    dim(ctx, 0.08, '#140820');
    post.ui = c => { label(c, 'DRAUPADI LAUGHED TOO', 420, mem, C_IVORY, 52); label(c, 'JUST LAUGHTER', 420, ease(u, st[1], st[1] + 0.4) * (1 - no)); label(c, 'NO "BLIND" LINE', 420, no); };
  },
  // 6 — and Sahadeva kindly showed him the way: "King, go this way" (2.46.33-34)
  6(ctx, u, p, sh, t, post) {
    const pt = ease(u, 2.6, 3.2);
    const cam = { z: lerp(1.06, 1.1, p), y: 60 }; post.ownCam = true;
    hall(ctx, cam, t, c => {
      dury(c, 330, 1700, 860, 1, t, { brow: 0.8, smile: -0.3, gaze: [0.5, -0.1], aN: [0.1, 0.2], aF: [0.1, 0.22] });
      for (let i = 0; i < 4; i++) dab(c, 260 + i * 60, 1710 + (i % 2) * 12, 8, 12, 0, '#a8d0f0', 0.6 * (0.5 + 0.5 * Math.sin(t * 3 + i)));   // still dripping
      fig(c, 'sahadeva', act([[0, 'stand', { smile: 0.5, gaze: [-0.5, 0] }], [2.6, 'point', { aN: [0.36, -0.02], smile: 0.6, gaze: [-0.5, 0], speak: true }]], u), 790, 1700, 840, -1, K_DAY_L); });
    dim(ctx, 0.05);
    post.ui = c => label(c, '"KING, THIS WAY"', 420, pt, C_IVORY, 56);
  },
  // 7 — the payoff: the real fire was envy (2.43.13-15); the Pandavas' splendour burns in him
  7(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), burn = ease(u, st[1], st[1] + 2.0), cu = ease(u, 0.3, st[1] + 1.5);
    const cam = { z: lerp(1.08, 1.12, p) + 0.16 * cu, x: -30 * cu, y: 90 - 120 * cu }; post.ownCam = true;
    pal(ctx, cam, t, c => { glow(c, 560, 800, 600, '#ffcf60', 0.2 + 0.2 * burn);
      dury(c, 500, 1720, 1000, 1, t, { brow: 0.5 + 0.5 * burn, smile: -0.2 - 0.3 * burn, gaze: [0.5, -0.3], aN: [0.12, 0.1], handN: 'fist', aF: [0.12, 0.12], handF: 'fist' });
      embers(c, t, 11, 26, 520, 1500, 520, burn); });
    if (burn > 0) { ctx.fillStyle = rgba('#7a2a10', 0.18 * burn); ctx.fillRect(0, 0, W, H); }
    dim(ctx, 0.05);
    post.ui = c => label(c, 'ENVY, NOT A TAUNT', 420, ease(u, 0.6, 1.0));
  },
  8(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
