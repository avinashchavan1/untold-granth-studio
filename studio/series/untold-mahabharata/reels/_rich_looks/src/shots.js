// ===== Reel M22 — "Karna Was Not Tricked by Indra Dev" — SHORT40 growth-test reel 1, 9 shots =====
// Mahabharata CE Vana 3.284-3.286 and 3.294: the night before, the Sun god comes to Karna at the end of a dream and warns him that Shakra
// will come disguised as a brahmin for his earrings (3.284.8-15); Karna will not break his vow (3.284.24-29); the Sun god: then ask for the
// unfailing spear (3.286.13-14). The brahmin comes, refuses villages and cattle, asks only for armour and earrings (3.294.2-6); Karna laughs:
// "Lord of gods, I knew you already" (3.294.14); he asks for the spear (3.294.21), cuts off the armour and gives it (3.294.38).
// Research: research/M22_karna_indra.md. Looks: Karna (karna_a), Surya (surya_a) = locked; the brahmana (Indra in disguise) as in M21.
// Respect (script.avoid): no wound when the armour is given, only light and the gift; Indra Dev is never shown as a villain.
Object.assign(CH, {
  brahmana: { kind: 'monk', sage: true, elder: true, plain: true, skin: '#b07a54', skinSh: '#74503e', cloth: '#e8862a', clothSh: '#a85a18', hair: '#ece6dc' },
});
function buildScenes() { BG.court = buildCourt(); }
const L_COURT = { rim: '#ffe6b0', rimA: 0.8, dir: 1, tint: '#3a2a14', tintA: 0.05 };
const L_NIGHT22 = { rim: '#9ab8ff', rimA: 0.7, dir: -1, tint: '#101a40', tintA: 0.22 };
const set = (ctx, bg, cam, t, mid) => { bg.layers.forEach(L => { if (L !== bg.fg) drawLayer(ctx, cam, L); }); if (mid) withCam(ctx, cam, 0.6, mid); drawLayer(ctx, cam, bg.fg); };
const cards = (c, sh, u, st, y0 = 250, gap = 120, size = 100) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const fc = (c, key, pose, x, y, s, face, light = L_COURT) => drawFigure(c, CH[key], P(Object.assign({ eye: 1 }, pose)), { x, y, s, face }, light);
const lamp = (c, x, y, s, t, k = 1) => { c.save(); c.globalCompositeOperation = 'lighter'; glow(c, x, y - s * 0.6, s * 3, '#ffc070', 0.22 * k); c.restore(); dab(c, x, y, s * 0.5, s * 0.18, 0, '#c89a40'); dab(c, x, y - s * 0.45, s * 0.12, s * 0.3, 0, '#ffd070', 0.95 * k); dab(c, x, y - s * 0.4, s * 0.06, s * 0.16, 0, '#fff6d0', k); stroke(c, x, y, x, y + s * 4, s * 0.16, '#8a6020'); };
const hall = (ctx, cam, t, mid) => set(ctx, BG.court, cam, t, c => { lamp(c, 120, 1180, 46, t); lamp(c, 960, 1180, 46, t); mid(c); });
// night: the same palace hall, lamps low, a deep blue wash; a few stars through the high window side
function nightHall(ctx, cam, t, mid) {
  set(ctx, BG.court, cam, t, c => { lamp(c, 120, 1180, 46, t, 0.35); lamp(c, 960, 1180, 46, t, 0.35); });
  ctx.save(); ctx.fillStyle = rgba('#070c2a', 0.55); ctx.fillRect(0, 0, W, H); ctx.restore();
  for (let i = 0; i < 26; i++) { const x = hash(i * 7) * W, y = 120 + hash(i * 13) * 520, tw = 0.5 + 0.5 * Math.sin(t * 2 + i); dab(ctx, x, y, 3, 3, 0, '#dfe8ff', 0.35 + 0.4 * tw); }
  withCam(ctx, cam, 0.6, mid);
}
const ka = (c, x, y, s, face, t, pose = {}, light) => fc(c, 'karna', Object.assign({ eye: blink(t + 1.1, 3.8), smile: 0.3 }, pose), x, y, s, face, light);
// Surya Dev: a radiant sun-disc halo behind his head so viewers tell the god from Karna (they share a look by design: father and son).
// The halo uses the head position from the previous frame (drawFigure returns it), first frame: an estimate.
const SU_HC = {};
function sunHalo(c, x, y, r, t, k) { c.save(); c.globalAlpha = k; c.globalCompositeOperation = 'lighter'; glow(c, x, y, r * 2.2, '#ffb84a', 0.35); c.restore();
  c.save(); c.globalAlpha = k; for (let i = 0; i < 16; i++) { const a = i / 16 * TAU + t * 0.15; stroke(c, x + Math.cos(a) * r * 1.05, y + Math.sin(a) * r * 1.05, x + Math.cos(a) * r * 1.55, y + Math.sin(a) * r * 1.55, r * 0.07, i % 2 ? '#ffd36a' : '#ff9e2e'); }
  dab(c, x, y, r, r, 0, '#ffb53a', 0.95); dab(c, x, y, r * 0.82, r * 0.82, 0, '#ffd770', 0.95); c.restore(); }
const su = (c, x, y, s, face, t, pose = {}, k = 1) => { const key = `${x}|${y}|${s}`, hc = SU_HC[key] || [x - face * s * 0.02, y - s * 0.95];
  sunHalo(c, hc[0], hc[1] - s * 0.01, s * 0.13, t, Math.min(1, k));
  const f = fc(c, 'surya', Object.assign({ eye: blink(t + 2, 4.5), smile: 0.3 }, pose), x, y, s, face); if (f && f.HC) SU_HC[key] = f.HC; return f; };
const br = (c, x, y, s, face, t, pose = {}) => fc(c, 'brahmana', Object.assign({ eye: blink(t + 2.2, 4), smile: 0.2 }, pose), x, y, s, face);
// gold earrings + a small gold breastplate held out in the hand (the gift), with a soft gold light
function gift(c, x, y, s, k = 1) { c.save(); c.globalCompositeOperation = 'lighter'; glow(c, x, y, s * 0.09, '#ffe08a', 0.5 * k); c.restore();
  dab(c, x, y, s * 0.04, s * 0.03, 0, '#e6b450'); dab(c, x - s * 0.03, y - s * 0.03, s * 0.011, s * 0.013, 0, '#f6c244'); dab(c, x + s * 0.03, y - s * 0.03, s * 0.011, s * 0.013, 0, '#f6c244'); }
// a dream: a soft round halo of warm light opening in the dark, the Sun god inside it
function dreamRing(c, x, y, r, a) { if (a <= 0) return; c.save(); c.globalCompositeOperation = 'lighter'; glow(c, x, y, r, '#ffcf80', 0.18 * a); glow(c, x, y, r * 0.55, '#fff0c0', 0.1 * a); c.restore(); }
const XF = {};
function over(ctx, a, draw, key = 'a') {
  if (a <= 0) return; if (a >= 1) { draw(ctx); return; }
  const cv = ctx.canvas; let b = XF[key]; if (!b || b.width !== cv.width || b.height !== cv.height) b = XF[key] = mk(cv.width, cv.height);
  const o = b.getContext('2d'); o.setTransform(1, 0, 0, 1, 0, 0); o.globalAlpha = 1; o.globalCompositeOperation = 'source-over'; o.clearRect(0, 0, b.width, b.height); o.setTransform(ctx.getTransform()); draw(o);
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = a; ctx.drawImage(b, 0, 0); ctx.restore();
}

const SHOTS = {
  // 1 — hook (also the loop target): Karna, close, a knowing smile; the gold of his earrings. Card from frame 1.
  1(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.03, 1.08, p), x: 0, y: 30 - 20 * p }; post.ownCam = true;
    hall(ctx, cam, t, c => { c.save(); c.globalCompositeOperation = 'lighter'; glow(c, 560, 900, 520, '#ffe0a0', 0.2); c.restore();
      ka(c, 560, 2040, 1380, -1, t, { gaze: [-0.25, 0.05], brow: 0.15, smile: 0.45, head: -0.03 }); });
    post.ui = c => cards(c, sh, u, TL.short ? [-1, -1] : [0.15, 0.45]);
  },
  // 2 — the popular story: the old brahmana holds out his palm; Karna gives the armour and earrings
  2(ctx, u, p, sh, t, post) {
    const g = ease(u, 1.2, 2.6);
    const cam = { z: lerp(1.02, 1.07, p), x: 10 * p, y: 30 }; post.ownCam = true;
    hall(ctx, cam, t, c => {
      br(c, 800, 1850, 960, -1, t, { gaze: [-0.55, 0.1], brow: 0.3, smile: 0.25, aN: [0.2, 0.02], handN: 'palm' });
      const f = ka(c, 320, 1840, 1040, 1, t, { aN: [lerp(0.12, 0.3, g), lerp(0.12, 0.04, g)], handN: 'palm', gaze: [0.6, 0.05], brow: 0.1, smile: 0.35 });
      gift(c, f.handN[0], f.handN[1] - 24, 1040); });
  },
  // 3 — the reveal (band 3.284.11): night; Karna asleep; the Sun god appears in a dream-light and warns him
  3(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), a = ease(u, 0.8, 2.2), w = ease(u, st[1] - 0.2, st[1] + 0.5);
    const cam = { z: lerp(1.0, 1.07, p), x: 20 * p, y: 40 - 30 * p }; post.ownCam = true;
    nightHall(ctx, cam, t, c => {
      ka(c, 290, 1860, 1000, 1, t, { eye: 0.08, head: 0.14, brow: 0.2, smile: 0.05, lean: 0.04 }, L_NIGHT22);
      dreamRing(c, 770, 1150, 620, a);
      if (a > 0) { c.save(); c.globalAlpha = a; su(c, 780, 1820, 980, -1, t, w > 0.5 ? Object.assign({}, ACT.shield, { gaze: [-0.5, 0.1], smile: 0, brow: 0.55 }) : Object.assign({}, ACT.explain, { gaze: [-0.5, 0.1] }), a); c.restore(); } });
  },
  // 4 — series ask: Karna in the dark hall, awake now, thinking; the episode card
  4(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.05, 1.1, p), x: -10 * p, y: 30 }; post.ownCam = true;
    nightHall(ctx, cam, t, c => { ka(c, 540, 2000, 1300, 1, t, Object.assign({}, ACT.think, { gaze: [0.4, -0.4] }), L_NIGHT22); });
    post.ui = c => cards(c, sh, u, [0.1, 0.35], 260, 110, 84);
  },
  // 5 — Karna refuses (hand on heart: his vow to brahmins); then the Sun god: ask for the spear in return
  5(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), b = ease(u, st[1] - 0.2, st[1] + 0.5);
    const cam = { z: lerp(1.02, 1.07, p), x: 15 * p, y: 30 }; post.ownCam = true;
    nightHall(ctx, cam, t, c => {
      dreamRing(c, 780, 1150, 560, 1);
      su(c, 780, 1820, 980, -1, t, b > 0.5 ? Object.assign({}, ACT.explain, { gaze: [-0.5, 0.1], smile: 0.35 }) : { gaze: [-0.5, 0.1], brow: 0.5, smile: 0 });
      ka(c, 300, 1840, 1000, 1, t, Object.assign({}, ACT.heart, { gaze: [0.6, -0.1], brow: 0.25, smile: lerp(0.3, 0.15, b) }), L_NIGHT22); });
  },
  // 6 — day: the brahmana comes; Karna offers villages, cows, land (open palms); the brahmana shakes his head, a palm raised
  6(ctx, u, p, sh, t, post) {
    const n = ease(u, 2.4, 3.4);
    const cam = { z: lerp(1.02, 1.06, p), x: -15 * p, y: 30 }; post.ownCam = true;
    hall(ctx, cam, t, c => {
      br(c, 790, 1850, 970, -1, t, Object.assign({ gaze: [-0.55, 0.1], head: Math.sin(t * 5) * 0.03 * n }, n > 0.5 ? ACT.explain : { brow: 0.3, smile: 0.2 }));
      ka(c, 310, 1840, 1030, 1, t, Object.assign({}, ACT.present, { gaze: [0.6, 0.05], smile: 0.4 })); });
  },
  // 7 — the reveal (band 3.294.14): Karna laughs: "Lord of the gods, I already know you"; the brahmana, caught, a little startled
  7(ctx, u, p, sh, t, post) {
    const l = ease(u, 0.2, 1.0);
    const cam = { z: lerp(1.04, 1.1, p), x: 10 * p, y: 30 }; post.ownCam = true;
    hall(ctx, cam, t, c => {
      c.save(); c.globalCompositeOperation = 'lighter'; glow(c, 800, 1000, 420, '#fff0c8', 0.18 * l); c.restore();
      br(c, 800, 1850, 960, -1, t, { gaze: [-0.55, 0.05], brow: lerp(0.3, 0.75, l), eye: 1.1, smile: 0.1, mouth: 0.25 * l });
      ka(c, 310, 1840, 1040, 1, t, Object.assign({}, ACT.explain, { gaze: [0.6, 0.0], smile: lerp(0.4, 0.75, l), brow: 0.1, head: -0.04 - 0.03 * Math.sin(t * 7) * l })); });
  },
  // 8 — so he was not fooled: he asks for the spear and gives the armour and earrings with his own hands (light only, no wound)
  8(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), g = ease(u, st[1] + 0.6, st[1] + 2.0);
    const cam = { z: lerp(1.03, 1.08, p), x: -20 * p, y: 30 }; post.ownCam = true;
    hall(ctx, cam, t, c => {
      c.save(); c.globalCompositeOperation = 'lighter'; glow(c, 320, 1000, 460, '#ffe0a0', 0.25 * g); c.restore();
      br(c, 800, 1850, 960, -1, t, { gaze: [-0.55, 0.1], brow: 0.3, smile: 0.3, aN: [0.2, 0.02], handN: 'palm' });
      const f = ka(c, 320, 1840, 1040, 1, t, { aN: [lerp(0.12, 0.3, g), lerp(0.12, 0.04, g)], handN: 'palm', gaze: [0.6, 0.05], brow: 0.15, smile: 0.4 });
      gift(c, f.handN[0], f.handN[1] - 24, 1040, 0.6 + 0.6 * g); });
  },
  9(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
// ----- look sheet (not a reel): faces close up, three options each -----
const BGC = c => { const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#5a4438'); g.addColorStop(1, '#2a1c1c'); c.fillStyle = g; c.fillRect(-200, -200, W + 400, H + 400); glow(c, 540, 900, 900, '#e8b070', 0.35); };
const K = CH.karna_a.rich, SU = CH.surya_a.rich, OPT = [
  ['karna_a', K], ['karna_a', Object.assign({}, K, { beard: 'none', mous: 0, jaw: 1.02, round: 0.35, eye: 1.12, hairCurl: 0.9 })], ['karna_a', Object.assign({}, K, { beard: 'short', mous: 1.5, jaw: 1.2, brow: 1.3 })],
  ['surya_a', SU], ['surya_a', Object.assign({}, SU, { mous: 0, jaw: 0.95, round: 0.5, eye: 1.12, hairCurl: 1 })], ['surya_a', Object.assign({}, SU, { beard: 'short', mous: 1.5, crown: 'kirita', jaw: 1.15 })],
  ['krishna_a', CH.krishna_a.rich] ];
SHOTS[1] = (ctx, u, p, sh, t, post) => { post.ownCam = true; BGC(ctx); const [k, r] = OPT[Math.min(6, Math.floor(t))]; drawFigure(ctx, Object.assign({}, CH[k], { rich: r }), P({ smile: 0.35, gaze: [0.05, 0], eye: 1 }), { x: 560, y: 2900, s: 2350, face: 1 }, { rim: '#ffe6b0', rimA: 0.7, dir: 1 }); post.ui = () => {}; };
