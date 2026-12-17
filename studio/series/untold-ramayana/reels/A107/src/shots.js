// ===== Reel A107 — "Rameshwaram: After the War, a Sand Linga" — SHORT40, 8 shots =====
// Ramcharitmanas, Lanka Kand (after doha 1): the linga is set up while the Setu is built. Skanda Purana, Brahma Khanda, Setu Mahatmya 44:
// after the war (44.58-60) Shri Rama asks the sages for the atonement for killing Ravana (44.86); "it will be famous as Rameshvara" (44.93);
// Hanuman ji flies to Kailasa for a linga (44.95-102); the hour runs out; "the linga of sand Janaki made playfully" (44.105) is installed (44.106-110).
// Looks: Shri Rama, Mata Sita, Hanuman ji = the series' locked looks (art/chars.js). Minor, Claude's picks: two sages (engine 'sage' / 'ascetic').
function buildScenes() { BG.sh = buildShore('dusk'); BG.kl = buildSnowRange(); }
const R_DUSK = { rim: '#ffb070', rimA: 0.85, dir: 1, tint: '#2a1830', tintA: 0.06 };
const R_DUSKL = { rim: '#ffb070', rimA: 0.85, dir: -1, tint: '#2a1830', tintA: 0.06 };
const R_SNOW = { rim: '#d8e4ff', rimA: 0.7, dir: 1, tint: '#0a1030', tintA: 0.12 };
const cards = (c, sh, u, st, y0 = 250, gap = 120, size = 110) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const label = (c, s, y, q, col = C_GOLD, size = 64) => { if (q > 0) textFit(c, s, 540, y + (1 - q) * 14, { size, weight: 900, color: col, ls: 5, alpha: q, stroke: 8, shadow: 24 }, 900); };
const fig = (c, key, pose, x, y, s, face, light = R_DUSK) => drawFigure(c, CH[key], P(Object.assign({ eye: 1 }, pose)), { x, y, s, face }, light);
const rama = (c, x, y, s, face, t, pose = {}, light) => fig(c, 'rama', Object.assign({ eye: blink(t, 4), smile: 0.4 }, pose), x, y, s, face, light);
const sita = (c, x, y, s, face, t, pose = {}, light) => fig(c, 'sita', Object.assign({ eye: blink(t + 1, 5), smile: 0.45 }, pose), x, y, s, face, light);
const sage = (c, k, x, y, s, face, t, pose = {}, light) => fig(c, k, Object.assign({ eye: blink(t + x, 4.5), smile: 0.3 }, pose), x, y, s, face, light);
const NAMASTE = { aN: [0.1, 0.12], aF: [0.11, 0.12], handN: 'namaste', handF: 'namaste' };
// a Shiva linga on its pedestal. sand: pale gold with grain; else dark stone. s = height in px; a = alpha
function linga(c, x, y, s, t, o = {}) {
  const a = o.a === undefined ? 1 : o.a; if (a <= 0) return; c.save(); c.globalAlpha = a;
  const sand = o.sand, base = sand ? '#d8bc84' : '#3c3a48', hi = sand ? '#f2dcaa' : '#6a6878', sh = sand ? '#a88a58' : '#22202c';
  if (o.glow) glow(c, x, y - s * 0.5, s * 1.6, '#fff0c0', 0.45 * o.glow);
  // pedestal (yoni) with the spout to the north (right)
  blob(c, [[x - s * 0.62, y - s * 0.08], [x - s * 0.5, y - s * 0.3], [x + s * 0.5, y - s * 0.3], [x + s * 0.62, y - s * 0.08], [x + s * 0.5, y + s * 0.04], [x - s * 0.5, y + s * 0.04]], base, 1, 0.35);
  blob(c, [[x + s * 0.5, y - s * 0.26], [x + s * 0.9, y - s * 0.22], [x + s * 0.92, y - s * 0.14], [x + s * 0.55, y - s * 0.1]], base, 1, 0.3);
  blob(c, [[x - s * 0.5, y - s * 0.3], [x + s * 0.5, y - s * 0.3], [x + s * 0.44, y - s * 0.24], [x - s * 0.44, y - s * 0.24]], hi, 0.8, 0.3);
  // the shaft
  blob(c, [[x - s * 0.24, y - s * 0.3], [x - s * 0.25, y - s * 0.82], [x - s * 0.16, y - s * 0.98], [x, y - s * 1.02], [x + s * 0.16, y - s * 0.98], [x + s * 0.25, y - s * 0.82], [x + s * 0.24, y - s * 0.3]], base, 1, 0.45);
  blob(c, [[x - s * 0.18, y - s * 0.34], [x - s * 0.19, y - s * 0.8], [x - s * 0.1, y - s * 0.94], [x - s * 0.06, y - s * 0.34]], hi, 0.6, 0.4);
  blob(c, [[x + s * 0.12, y - s * 0.34], [x + s * 0.16, y - s * 0.84], [x + s * 0.24, y - s * 0.8], [x + s * 0.22, y - s * 0.34]], sh, 0.5, 0.4);
  if (sand) { const r = rng(91); for (let i = 0; i < 70; i++) dab(c, x + (r() - 0.5) * s * 0.44, y - s * (0.32 + r() * 0.64), 1.6, 1.6, 0, r() < 0.5 ? '#fff4d8' : '#9a7c4c', 0.7); }
  // tripundra (three ash lines) + a red dot, and a few flowers at the base
  for (let i = 0; i < 3; i++) line(c, [[x - s * 0.16, y - s * (0.7 - i * 0.05)], [x, y - s * (0.72 - i * 0.05)], [x + s * 0.16, y - s * (0.7 - i * 0.05)]], s * 0.018, '#f6f2ea', 0.95);
  dab(c, x, y - s * 0.62, s * 0.025, s * 0.025, 0, '#d42a2a');
  if (o.flowers) for (let i = 0; i < 9; i++) dab(c, x - s * 0.5 + i * s * 0.12, y - s * 0.02 + Math.sin(i * 2.1) * 4, s * 0.05, s * 0.045, 0, ['#ff8a1e', '#ffd24a', '#f6f2ea'][i % 3]);
  c.restore();
}
function hanumanFly(c, x, y, s, t, light = R_SNOW) {
  return drawFigure(c, CH.hanuman, P({ lean: 0.42, aN: [0.3, -0.34], aF: [0.26, -0.3], handN: 'palm', handF: 'palm', lN: [-0.4, 0.5], lF: [-0.7, 0.3], eye: blink(t, 4), brow: 0.3, smile: 0.35, gaze: [0.6, -0.2], tail: Math.sin(t * 2) }), { x, y, s, face: -1 }, light);
}
const altar = (c, x, y, w) => { blob(c, [[x - w, y + 190], [x - w * 0.8, y + 10], [x - w * 0.3, y - 14], [x + w * 0.3, y - 14], [x + w * 0.8, y + 10], [x + w, y + 190]], '#d8bc84', 1, 0.45); blob(c, [[x - w * 0.7, y + 20], [x, y - 6], [x + w * 0.7, y + 20], [x, y + 40]], '#f0dcaa', 0.6, 0.4); };
const sandBank = (c) => { blob(c, [[-80, 1560], [300, 1500], [800, 1510], [1160, 1550], [1160, 1700], [-80, 1700]], '#d8c08c', 0.5, 0.4); };

const SHOTS = {
  // 1 — hook: dusk on the shore at Gandhamadana; Shri Rama and Mata Sita, hands folded, before a glowing linga of sand. Card from frame 1.
  1(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.04, 1.1, p), y: 50 }; post.ownCam = true;
    shore(ctx, BG.sh, cam, t, c => { sandBank(c);
      altar(c, 540, 1350, 230); linga(c, 540, 1350, 270, t, { sand: true, glow: 0.8, flowers: true });
      rama(c, 230, 1780, 1040, 1, t, Object.assign({ gaze: [0.4, 0.4], smile: 0.5 }, NAMASTE));
      sita(c, 850, 1780, 980, -1, t, Object.assign({ gaze: [0.4, 0.4], smile: 0.5 }, NAMASTE), R_DUSKL); }, 1);
    post.ui = c => cards(c, sh, u, TL.short ? [-1, -1] : [0.15, 0.45]);
  },
  // 2 — the belief, the Manas (band): the Setu half built; Shri Rama worships a stone linga on the shore, before crossing
  2(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.0, 1.08, p), y: 40 }; post.ownCam = true;
    shore(ctx, BG.sh, cam, t, c => { altar(c, 680, 1360, 200); linga(c, 680, 1360, 250, t, { flowers: true, glow: 0.3 });
      rama(c, 300, 1780, 1040, 1, t, Object.assign({ gaze: [0.4, 0.4], smile: 0.45 }, NAMASTE)); }, lerp(0.35, 0.5, p));
    post.ui = c => label(c, 'BEFORE THE WAR?', 420, ease(u, 1.0, 1.5), C_IVORY, 64);
  },
  // 3 — the Skanda Purana: after Ravana's death the Setu stands whole; Shri Rama, with the sages, asks for the atonement (44.86, band)
  3(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), k = ease(u, st[1] - 0.2, st[1] + 0.6), cam = { z: lerp(1.02, 1.1, p), y: 50 }; post.ownCam = true;
    shore(ctx, BG.sh, cam, t, c => {
      sage(c, 'sage', 820, 1780, 980, -1, t, Object.assign({ gaze: [0.4, 0.1] }, NAMASTE), R_DUSKL);
      rama(c, 330, 1780, 1060, 1, t, k > 0 ? { gaze: [0.5, 0.05], speak: true, mouth: 0.12, aN: [0.3, -0.04], handN: 'palm', head: 0.06 } : { gaze: [0.5, 0], smile: 0.3 }); }, 1);
    post.ui = c => { label(c, 'AFTER RAVANA FELL', 420, ease(u, 0.6, 1.0) * (1 - k), C_GOLD, 62); label(c, 'HOW TO ATONE?', 420, k, C_IVORY, 66); };
  },
  // 4 — the sages: "install a Shiva linga; it will be famous as Rameshvara" (44.93, band)
  4(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), cam = { z: lerp(1.06, 1.14, p), y: 60 }; post.ownCam = true;
    shore(ctx, BG.sh, cam, t, c => {
      sage(c, 'ascetic', 280, 1790, 980, 1, t, Object.assign({ gaze: [0.4, 0.1] }, NAMASTE));
      sage(c, 'sage', 700, 1780, 1060, -1, t, { gaze: [0.5, 0.1], speak: true, mouth: 0.12, aN: [0.34, -0.2], handN: 'point', smile: 0.4 }, R_DUSKL); }, 1);
    post.ui = c => label(c, 'RAMESHVARA', 400, ease(u, st[1] + 0.6, st[1] + 1.0), C_GOLD, 96);
  },
  // 5 — Hanuman ji flies to Kailasa for a linga (44.96-102); the hour slips away
  5(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), cam = { z: lerp(1.0, 1.06, p), y: 30 }; post.ownCam = true;
    snowRange(ctx, BG.kl, cam, t, c => { hanumanFly(c, lerp(1250, 560, sm(clamp(u / Math.max(1, st[1] + 0.8)))), lerp(1300, 1180, sm(p)), 640, t); });
    post.ui = c => { label(c, 'TO KAILASA', 400, ease(u, 0.6, 1.0) * (1 - ease(u, st[1] - 0.2, st[1] + 0.2)), C_IVORY, 66); label(c, 'THE HOUR RUNS OUT', 400, ease(u, st[1] + 0.2, st[1] + 0.6), C_GOLD, 64); };
  },
  // 6 — "install the linga of sand that Mata Sita made, almost in play" (44.105, band): she shapes it on the sand
  6(ctx, u, p, sh, t, post) {
    const g = ease(u, 0.2, 3.2), cam = { z: lerp(1.04, 1.12, p), y: 70 }; post.ownCam = true;
    shore(ctx, BG.sh, cam, t, c => { sandBank(c);
      sage(c, 'sage', 880, 1780, 960, -1, t, { gaze: [0.4, 0.4], smile: 0.5, aN: [0.3, -0.06], handN: 'palm', speak: true, mouth: 0.1 }, R_DUSKL);
      altar(c, 640, 1360, 200); const s = sita(c, 330, 1600, 1000, 1, t, { sit: 0.8, lN: [0.9, 1.6], lF: [0.3, 1.2], lean: 0.16, gaze: [0.4, 0.7], smile: 0.55, aN: [0.24, 0.3], aF: [0.22, 0.32], handN: 'palm', handF: 'palm' });
      linga(c, 640, 1360, lerp(70, 230, g), t, { sand: true, glow: 0.5 * g, a: ease(u, 0, 0.6) }); }, 1);
    post.ui = c => label(c, 'A LINGA OF SAND', 400, ease(u, 1.0, 1.4), C_GOLD, 72);
  },
  // 7 — Shri Rama installs it with Mata Sita (44.106-110): "not before the war; after it" (the last line leads back into the hook)
  7(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), k = ease(u, st[1], st[1] + 0.8), cam = { z: lerp(1.06, 1.12, p), y: 50 }; post.ownCam = true; post.divine = 0.4 * ease(u, 0.4, 2.0);
    shore(ctx, BG.sh, cam, t, c => { sandBank(c);
      altar(c, 540, 1350, 230); linga(c, 540, 1350, 270, t, { sand: true, glow: 0.6 + 0.4 * ease(u, 0.4, 2.0), flowers: true });
      rama(c, 230, 1780, 1040, 1, t, Object.assign({ gaze: [0.4, 0.4], smile: 0.55 }, NAMASTE));
      sita(c, 850, 1780, 980, -1, t, Object.assign({ gaze: [0.4, 0.4], smile: 0.55 }, NAMASTE), R_DUSKL); }, 1);
    post.ui = c => label(c, 'AFTER THE WAR', 420, k, C_GOLD, 80);
  },
  8(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
