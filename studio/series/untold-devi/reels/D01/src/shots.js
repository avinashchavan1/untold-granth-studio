// ===== Reel D01 — "Maa Durga Drank Before Slaying Mahishasura" — SHORT40, 8 shots (Devi Mahatmya ch. 3) =====
// 3.29-33 Mahishasura's forms (lion, man with sword, elephant, buffalo); 3.34 she drinks the finest drink, laughs, red eyes;
// 3.38 (3.37) "roar, fool, while I drink madhu; the gods will roar"; 3.40-42 she leaps, foot on his neck, he half emerges, beheaded.
// Locked looks (owner, Dec 5 2026): devi = coral 18-armed battle form on her lion; Mahishasura = horned warrior / the buffalo.
// No gore: the final blow is a flash of light; the buffalo falls.

function buildScenes() { BG.war = buildBattlefield(); }
const D_WAR = { rim: '#ffb070', rimA: 0.9, dir: 1, tint: '#3a1010', tintA: 0.15 };
const D_DIVINE = { rim: '#fff0c0', rimA: 1.0, dir: 1, tint: '#4a2a10', tintA: 0.05 };
const D_DREAM = { rim: '#fff0c8', rimA: 0.7, dir: 1, tint: '#5a4a6a', tintA: 0.35 };
const dim = (ctx, a = 0.3, col = '#05061a') => { ctx.fillStyle = rgba(col, a); ctx.fillRect(0, 0, W, H); };
const cards = (c, sh, u, st, y0 = 400, gap = 124, size = 108) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const field = (ctx, cam, t, mid, smoke = 1) => { battlefield(ctx, BG.war, cam, t, null, smoke); withCam(ctx, cam, 1.0, mid); };
// the Devi on her lion; returns the lion's rider point
function deviOnLion(c, x, y, s, t, light, o = {}) {
  const L = drawLion(c, x, y, s, o.face || 1, t, { roar: o.roar || 0, run: o.run || 0 });
  const ds = s * 0.8; drawDevi(c, 'devi', L.back[0] + (o.face || 1) * s * 0.01, L.back[1] + s * 0.067, ds, o.face || 1, light, { t, arms: 18, dy: 0.36 * ds, laugh: o.laugh || 0, glowA: o.glowA, pose: Object.assign({ sit: 1 }, o.pose || {}) });
}
// a quick elephant silhouette (one of Mahishasura's forms)
function elephant(c, x, y, s, face, t) {
  c.save(); c.translate(x, y); c.scale(face, 1); const col = '#2c2834', sh = '#18141c';
  [[-0.32, 1], [0.22, 1], [-0.24, 0], [0.3, 0]].forEach(([lx, b]) => limb(c, [s * lx, -s * 0.45], [s * lx, 0], s * 0.12, s * 0.11, b ? sh : col));
  dab(c, -s * 0.04, -s * 0.58, s * 0.5, s * 0.3, 0, col); dab(c, s * 0.42, -s * 0.72, s * 0.2, s * 0.2, 0, col);
  dab(c, s * 0.3, -s * 0.7, s * 0.14, s * 0.2, 0.2, sh);   // ear
  c.strokeStyle = col; c.lineCap = 'round'; c.lineWidth = s * 0.08; c.beginPath(); c.moveTo(s * 0.55, -s * 0.66); c.quadraticCurveTo(s * 0.72 + Math.sin(t * 3) * s * 0.04, -s * 0.4, s * 0.62, -s * 0.12); c.stroke();
  stroke(c, s * 0.52, -s * 0.6, s * 0.68, -s * 0.52, s * 0.03, '#e0d4b8'); dab(c, s * 0.46, -s * 0.78, s * 0.016, s * 0.012, 0, '#e8402a');
  c.restore();
}
const flash = (ctx, a, col = '#fff6d8') => { if (a > 0) { ctx.fillStyle = rgba(col, a); ctx.fillRect(0, 0, W, H); } };

const SHOTS = {
  // 1 — hook: the Devi on her lion, laughing, the battlefield behind; the card from frame 1 (faces below it)
  1(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.1, 1.18, p), y: 160 };
    field(ctx, cam, t, c => { glow(c, 520, 1050, 520, '#ffd890', 0.25); deviOnLion(c, 420, 1560, 720, t, D_WAR, { laugh: 0.7 + 0.3 * Math.sin(t * 6), roar: 0.4 }); });
    dim(ctx, 0.15);
    post.ui = c => cards(c, sh, u, TL.short ? [-1, -1] : [0.15, 0.45], 250, 120, 104);
  },
  // 2 — what we think: one blow and it's over (a soft, dreamlike version)
  2(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.0, 1.06, p), y: 80 }, k = ease(u, 0.6, 1.6);
    field(ctx, cam, t, c => { deviOnLion(c, 340, 1580, 760, t, D_DREAM, { run: 0.3 });
      c.save(); c.translate(820, 1580); c.rotate(0.5 * k); drawMahisha(c, 'man', 0, 0, 820, -1, D_DREAM, { sword: 1 }); c.restore(); });
    flash(ctx, 0.5 * (ease(u, 0.5, 0.7) - ease(u, 0.7, 1.0)));
    dim(ctx, 0.12, '#2a2040');
  },
  // 3 — the forms: lion, warrior with sword, elephant, buffalo; a burst of light at each change
  3(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.05, 1.12, p), y: 100 }, D = Math.max(sh.dur || 6, 4), st = sentenceStarts(sh, 2);
    const k = u < st[1] ? 0 : Math.min(3, Math.floor((u - st[1]) / Math.max(0.8, (D - st[1]) / 4)) );
    field(ctx, cam, t, c => {
      if (k === 0) drawLion(c, 560, 1560, 640, -1, t, { roar: 0.8, col: '#6a4a3a', sh: '#3a2a22', mane: '#2a1612', mane2: '#3a1e14' });
      if (k === 1) drawMahisha(c, 'man', 560, 1540, 820, -1, D_WAR, { sword: 1, pose: { aN: [0.45, -0.4] } });
      if (k === 2) elephant(c, 600, 1540, 640, -1, t);
      if (k === 3) drawBuffalo(c, 600, 1540, 680, -1, t, { charge: 0.6, breath: 1 });
    });
    const sinceChange = u < st[1] ? u : ((u - st[1]) % Math.max(0.8, (D - st[1]) / 4));
    if (u >= st[1]) { post.shake = 0.5 * Math.exp(-sinceChange * 4); post.shock = [{ x: 580, y: 1200, k: sinceChange / 0.8, a: 0.5 }]; }   // v7: each change of form lands with a jolt
    if (u >= st[1] && k === 3) sfxAt(st[1] + 3 * Math.max(0.8, (D - st[1]) / 4), 'roar', { g: 0.8 });
    flash(ctx, 0.35 * (1 - ease(sinceChange, 0, 0.35)), '#ffd8a0');
    dim(ctx, 0.15);
  },
  // 4 — she drinks the finest drink, again and again, and laughs: eyes aflame (band 3.34)
  4(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.0, 1.08, p), y: -40 * p }; post.ownCam = true; post.divine = 0.4;
    field(ctx, cam, t, c => { glow(c, 460, 900, 420, '#ff8a50', 0.35); divineAura(c, 470, 1300, 700, t, 0.6);
      deviOnLion(c, 470, 2350, 1500, t, D_WAR, { laugh: 0.5 + 0.5 * Math.abs(Math.sin(t * 5)), roar: 0.2, pose: { brow: -0.6, gaze: [0.4, -0.2] } }); });
    dim(ctx, 0.12);
  },
  // 5 — her words: "roar, fool, for a moment": the buffalo bellows at her, she points (band 3.38)
  5(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), cu = ease(u, st[1] - 0.2, st[1] + 1.6), cam = { z: lerp(1.08, 1.14, p) + 0.14 * cu, x: -160 * cu, y: 140 - 120 * cu }, k = ease(u, st[1] - 0.2, st[1] + 0.6);
    post.ownCam = true; post.divine = 0.6 * k; sfxAt(0.6, 'roar', { g: 0.7 }); const bk = u - 0.6; post.shake = bk > 0 ? 0.6 * Math.exp(-bk * 2.6) : 0;   // his bellow shakes the frame; her answer pulls in on her
    field(ctx, cam, t, c => {
      drawBuffalo(c, 1060, 1590, 600, -1, t, { charge: 0.3 + 0.3 * Math.abs(Math.sin(t * 3)), breath: 1 });
      deviOnLion(c, 290, 1590, 640, t, D_WAR, { laugh: lerp(0.6, 0.2, k), roar: lerp(0.2, 0.9, k), pose: { aN: [0.5, -0.1], handN: 'point', brow: lerp(-0.2, -0.7, k) } }); });
    dim(ctx, 0.12);
  },
  // 6 — what it means: his roar is a moment; the gods' roar is coming: light breaks over the field
  6(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.0, 1.08, p), y: 60 }, k = ease(u, 0.8, 2.8); post.ownCam = true; post.divine = 0.9 * k;
    field(ctx, cam, t, c => {
      for (let i = 0; i < 7; i++) { const a = -Math.PI / 2 + (i - 3) * 0.22; stroke(c, 540, 200, 540 + Math.cos(a) * 1600, 200 + Math.sin(a + Math.PI) * -1600, 90, '#fff0c0', 0.08 * k); }
      glow(c, 540, 260, 520, '#fff0c0', 0.4 * k);
      drawBuffalo(c, 700, 1600, 600, -1, t, { charge: 0.2, breath: lerp(1, 0.2, k) });
      deviOnLion(c, 280, 1600, 640, t, D_DIVINE, { laugh: 0.3, glowA: 0.4 }); }, lerp(1, 0.4, k));
    dim(ctx, 0.1);
  },
  // 7 — the end: she leaps, foot on his neck; he half emerges; one flash of the sword; the buffalo falls (no gore)
  7(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.15, 1.22, p), y: 160 }, D = Math.max(sh.dur || 5, 3), hitT = D * 0.62; post.ownCam = true; sfxAt(0.2, 'cut', { cut: 'whip' }); sfxAt(hitT, 'roar', { g: 0.6 });
    { const sk = u - hitT; post.shake = sk > 0 ? 0.9 * Math.exp(-sk * 3) : 0; post.shock = [{ x: 640, y: 1250, k: sk / 0.9 }]; post.divine = 0.7 * ease(u, hitT, hitT + 0.6); }
    const leap = ease(u, 0.2, 1.0), em = ease(u, D * 0.35, D * 0.55), cut = ease(u, D * 0.62, D * 0.7), fall = ease(u, D * 0.7, D * 0.95);
    field(ctx, cam, t, c => {
      c.save(); c.translate(640, 1600); c.rotate(-0.35 * fall); c.globalAlpha = 1 - 0.6 * fall;
      drawBuffalo(c, 0, 0, 820, -1, t, { charge: 0.8 });
      if (em > 0 && cut < 1) { c.save(); c.beginPath(); c.rect(-900, -2000, 900 - 420 + 60 * em, 2400); c.clip(); drawMahisha(c, 'man', -420 - 200 * em, 40 - 320 * em, 640, -1, D_WAR, { sword: 1, pose: { aN: [0.5, -0.5] } }); c.restore(); }
      c.restore();
      drawLion(c, 10, 1620, 460, 1, t, { roar: 0.7 });
      const dx = lerp(260, 560, leap), dy = lerp(1420, 1240, leap) - Math.sin(leap * Math.PI) * 200;
      drawDevi(c, 'devi', dx, dy, 640, 1, D_DIVINE, { t, arms: 18, laugh: 0.2, pose: { brow: -0.6, aN: [0.6, -0.6], handN: 'fist' } });
      if (cut > 0 && cut < 1) { c.save(); c.globalCompositeOperation = 'lighter'; stroke(c, 300, 600, 1000, 1300, 40 * (1 - cut), '#ffffff', 0.9); c.restore(); }
    });
    flash(ctx, 0.85 * (cut - ease(u, D * 0.7, D * 0.9)));
    petals(ctx, t, 9, 20, fall);
    dim(ctx, 0.08);
  },
  8(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
