// ===== Reel M05 — "Did Hanuman Ji Hear the Gita?" — SHORT40, 8 shots (Mahabharata CE: Vana 3.147-150; Gita 1.20, 18.74-75) =====
// Bhima meets Hanuman ji in the forest, both sons of Vayu (3.147; 3.150.6); the promise: on Arjuna's flag, roaring (3.150.14-15);
// Gita 1.20 "kapidhvaja"; who heard the Gita: Arjuna, and Sanjaya by Vyasa ji's grace (18.74-75); the Gita doesn't say whether Hanuman ji heard.
// Looks: krishna, arjuna, bhima = owner's picks (Dec 5 2026); hanuman = the Ramayana series' locked look.
// Minor, Claude's picks: Sanjaya (ivory + saffron, no crown), Dhritarashtra (elder king, white beard, eyes closed).
function buildScenes() { BG.dawn = buildDawn(); BG.war = buildBattlefield(); BG.for = buildForest(); BG.pal = buildPalace(); }
Object.assign(CH, {
  sanjaya: { kind: 'man', plain: true, skin: '#c99d7c', skinSh: '#8c6a5a', cloth: '#efe2c4', clothSh: '#b0a088', sash: '#d0702a', hair: '#1a1210' },
  dhrita: { kind: 'man', god: true, sage: true, elder: true, skin: '#c8946c', skinSh: '#8a5e52', cloth: '#7a2a4a', clothSh: '#4a1630', sash: '#e6b450', hair: '#ece6dc' },
});
const K_DAWN = { rim: '#ffd0a0', rimA: 0.9, dir: -1, tint: '#4a2a3a', tintA: 0.12 };
const K_DAWN_R = { rim: '#ffd0a0', rimA: 0.9, dir: 1, tint: '#4a2a3a', tintA: 0.12 };
const K_FOR = { rim: '#d8f0b0', rimA: 0.7, dir: 1, tint: '#1a3a2a', tintA: 0.15 };
const K_FOR_L = { rim: '#d8f0b0', rimA: 0.7, dir: -1, tint: '#1a3a2a', tintA: 0.15 };
const K_LAMP = { rim: '#ffc878', rimA: 0.9, dir: 1, tint: '#3a1830', tintA: 0.18 };
const dim = (ctx, a = 0.3, col = '#05061a') => { ctx.fillStyle = rgba(col, a); ctx.fillRect(0, 0, W, H); };
const cards = (c, sh, u, st, y0 = 250, gap = 120, size = 100) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const label = (c, s, y, q, col = C_GOLD, size = 64) => { if (q > 0) textFit(c, s, 540, y + (1 - q) * 14, { size, weight: 900, color: col, ls: 5, alpha: q, stroke: 8, shadow: 24 }, 900); };
const fig = (c, key, pose, x, y, s, face, light) => drawFigure(c, CH[key], P(Object.assign({ eye: 1 }, pose)), { x, y, s, face }, light);
const set = (ctx, bg, cam, t, mid) => { bg.layers.forEach(L => { if (L !== bg.fg) drawLayer(ctx, cam, L); }); if (mid) withCam(ctx, cam, 0.6, mid); drawLayer(ctx, cam, bg.fg); };
const pal = (ctx, cam, t, mid) => { palace(ctx, BG.pal, cam, t, mid); drawLayer(ctx, cam, BG.pal.fg); };
const krishna = (c, x, y, s, face, t, pose = {}, light = K_DAWN) => { const f = fig(c, 'krishna', Object.assign({ smile: 0.4, eye: blink(t, 4) }, pose), x, y, s, face, light); peacockFeather(c, f.HC, s, t); return f; };
const hanuman = (c, x, y, s, face, t, pose = {}, light = K_DAWN) => fig(c, 'hanuman', Object.assign({ smile: 0.35, eye: blink(t, 3) }, pose), x, y, s, face, light);
// Arjuna's chariot facing right; Lord Krishna sits in front holding the reins, Arjuna stands behind; Hanuman ji sits on the flag (flagA)
function arjunaChariot(c, x, y, s, t, o = {}) {
  chariot(c, x, y, s, 1, '#b08a3a', '#e6b450');
  const fx = x - s * 0.78, fy = y - s * 1.9;   // flag top
  if ((o.flagA ?? 1) > 0) { c.save(); c.globalAlpha = o.flagA ?? 1; glow(c, fx, fy - s * 0.25, s * 0.55, '#ffd890', 0.35 + 0.1 * Math.sin(t * 2));
    hanuman(c, fx, fy + s * 0.05, s * 0.8, 1, t, Object.assign({ sit: 1, gaze: [0.4, 0.2], aN: [0.12, 0.12], aF: [0.12, 0.14], handN: 'namaste', handF: 'namaste' }, o.hpose || {})); c.restore(); }
  krishna(c, x + s * 0.5, y - s * 0.52, s * 1.75, 1, t, Object.assign({ sit: 1, aN: [0.3, 0.05], aF: [0.3, 0.08], handN: 'hold', handF: 'hold', gaze: [0.6, 0] }, o.kpose || {}));
  fig(c, 'arjuna', Object.assign({ bow: 'N', aN: [0.18, -0.02], aF: [0.2, -0.05], handF: 'fist', eye: blink(t, 5), brow: 0.2, gaze: [0.6, 0] }, o.apose || {}), x - s * 0.12, y - s * 0.5, s * 1.75, 1, Object.assign({ long: 0 }, K_DAWN_R));
}
// the wind of Vayu Dev: soft curling streaks
function wind(c, x, y, r, t, a = 1) { for (let i = 0; i < 9; i++) { const ang = t * 1.2 + i * 0.7, rr = r * (0.4 + 0.07 * i); stroke(c, x + Math.cos(ang) * rr, y + Math.sin(ang) * rr * 0.5, x + Math.cos(ang + 0.6) * rr, y + Math.sin(ang + 0.6) * rr * 0.5, 6, '#e8f4ff', 0.35 * a, 0.3); } }

const SHOTS = {
  // 1 — hook: dawn over the field; Arjuna's chariot, Hanuman ji glowing on the flag. Card from frame 1.
  1(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.06, 1.12, p), y: 60 };
    set(ctx, BG.dawn, cam, t, c => arjunaChariot(c, 470, 1520, 330, t, { hpose: { gaze: [0.3, 0.4], eye: 0.7 } }));
    dim(ctx, 0.08);
    post.ui = c => cards(c, sh, u, TL.short ? [-1, -1] : [0.15, 0.45]);
  },
  // 2 — what's said: he sat on the flag and heard the whole Gita (closer on the flag; Lord Krishna teaching below)
  2(ctx, u, p, sh, t, post) {
    const up = ease(u, 1.6, 3.6), cam = { z: lerp(1.0, 1.05, p) + 0.14 * up, x: -150 * up, y: 30 - 230 * up }; post.ownCam = true;   // story camera: up to the flag on "flag"
    set(ctx, BG.dawn, cam, t, c => { arjunaChariot(c, 510, 1720, 480, t, { kpose: { gaze: [-0.5, -0.3], aN: [0.35, -0.1], handN: 'palm', handF: 'hold', speak: true, mouth: 0.15 }, apose: { gaze: [0.5, 0.2], eye: 0.8 }, hpose: { eye: 0.15 + 0.1 * up, smile: 0.5, gaze: [0.4, 0.5] } }); });
    dim(ctx, 0.15, '#3a3060');
    post.ui = c => label(c, 'THE WHOLE GITA?', 420, ease(u, 0.5, 1.0), C_IVORY, 58);
  },
  // 3 — a forest: Hanuman ji meets his brother Bhima; both sons of Vayu Dev (3.147; 3.150.6)
  3(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), v = ease(u, st[1] + 0.6, st[1] + 2.2), meet = ease(u, st[1], st[1] + 2.0);
    const cam = { z: lerp(1.0, 1.04, p) + 0.08 * meet, x: 20 * meet, y: 80 - 40 * meet }; post.ownCam = true;   // story camera: wide on the forest, in on the meeting
    // acting: Bhima walks in from the right and stops; when they meet, he folds his hands and bows; Hanuman ji raises his hand in blessing
    const arrive = Math.min(2.4, st[1] - 0.2), bx = lerp(1010, 790, sm(clamp(u / arrive))), walking = u < arrive;
    const bpose = walking ? walkPose(u * 6.4, 0.36 * (1 - sm(clamp((u - arrive + 0.5) / 0.5))), { smile: 0.35, gaze: [0.4, 0] })
      : act([[arrive, 'stand', { smile: 0.4, gaze: [0.4, 0] }], [st[1] + 0.3, 'namaste', { gaze: [0.4, 0] }], [st[1] + 1.0, 'bow', { gaze: [0.4, 0.25] }], [st[1] + 2.3, 'namaste', { smile: 0.5, gaze: [0.4, 0] }]], u);
    const hpose = act([[0, 'stand', { smile: 0.5, gaze: [0.4, 0] }], [st[1] + 0.7, 'stand', { smile: 0.5, gaze: [0.4, 0] }], [st[1] + 1.3, 'bless', { gaze: [0.4, 0], smile: 0.55 }]], u);
    set(ctx, BG.for, cam, t, c => { if (v > 0) { glow(c, 540, 900, 520, '#e8f4ff', 0.25 * v); wind(c, 540, 820, 420, t, v); }
      hanuman(c, 320, 1640, 860, 1, t, hpose, K_FOR);
      const b = fig(c, 'bhima', bpose, bx, 1640, 880, -1, K_FOR_L); });
    dim(ctx, 0.06);
    post.ui = c => label(c, 'SONS OF VAYU DEV', 420, v, C_IVORY, 56);
  },
  // 4 — the promise: "I will be on Arjuna's flag, and roar so your enemies tremble" (3.150.14-15, band)
  4(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), roar = ease(u, st[1], st[1] + 0.6), cu = ease(u, 0.4, st[1]), hit = Math.exp(-Math.max(0, u - st[1]) * 5) * (u > st[1] ? 1 : 0);
    const cam = { z: lerp(1.06, 1.12, p) + 0.2 * cu + 0.06 * hit, x: -30 * cu, y: 100 - 140 * cu };   // close-up on his face as he promises; punch-in on the roar
    post.ownCam = true; post.divine = 0.8 * roar; sfxAt(st[1], 'roar', { g: 1 });
    const sk = u - st[1]; post.shake = sk > 0 ? 0.9 * Math.exp(-sk * 2.6) : 0; post.shock = [{ x: 560, y: 880, k: sk / 0.9 }, { x: 560, y: 880, k: (sk - 0.35) / 0.9, a: 0.7 }];   // v7: the roar shakes the frame, a shockwave rolls out   // divine moment: aura + god rays + the roar's sound
    set(ctx, BG.for, cam, t, c => { glow(c, 520, 900, 560, '#ffd070', 0.2 + 0.25 * roar); divineAura(c, 470, 1150, 640, t, roar);
      if (roar > 0) for (let i = 0; i < 4; i++) { const k = ((t * 0.8 + i / 4) % 1); c.save(); c.globalAlpha = 0.5 * roar * (1 - k); c.strokeStyle = '#ffe8b0'; c.lineWidth = 8; c.beginPath(); c.arc(560, 880, 120 + k * 500, -0.9, 0.9); c.stroke(); c.restore(); }
      hanuman(c, 460, 1660, 980, 1, t, { speak: true, smile: 0.2 * (1 - roar), mouth: 0.1 + 0.5 * roar, brow: 0.1 + 0.3 * roar, gaze: [0.5, -0.1 - 0.1 * roar],
        aN: [lerp(0.14, 0.25, roar), lerp(0.1, -0.38, roar)], handN: roar > 0.5 ? 'fist' : 'palm', aF: [0.15, 0.1], lean: 0.02 - 0.04 * roar }, K_FOR); });
    dim(ctx, 0.05);
    post.ui = c => label(c, "ON ARJUNA'S FLAG", 420, ease(u, 1.0, 1.4));
  },
  // 5 — Gita 1.20: Arjuna is "kapidhvaja", the one whose flag bears the monkey (band)
  5(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), f = ease(u, st[1], st[1] + 0.8), up = ease(u, st[1] - 0.4, st[1] + 2.0);
    const cam = { z: lerp(1.0, 1.06, p) + 0.12 * up, x: -110 * up, y: 40 - 170 * up }; post.ownCam = true;   // story camera: to the monkey on the flag
    set(ctx, BG.dawn, cam, t, c => { arjunaChariot(c, 520, 1540, 350, t, { apose: { brow: 0.35, aN: [0.2, -0.1] } });
      if (f > 0) { glow(c, 520 - 350 * 0.78, 1540 - 350 * 2.0, 220, '#fff0b0', 0.6 * f); } });
    dim(ctx, 0.05);
    post.ui = c => { label(c, 'KAPIDHVAJA', 420, ease(u, 1.2, 1.6)); label(c, 'THE MONKEY ON THE FLAG', 510, f, C_IVORY, 48); };
  },
  // 6 — who heard it: Arjuna on the chariot; and Sanjaya, by Vyasa ji's grace, telling it to the blind king (18.74-75, band)
  6(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), x = ease(u, st[1] + 0.9, st[1] + 1.5); post.ownCam = true;
    if (x < 1) set(ctx, BG.dawn, { z: lerp(1.08, 1.12, p), y: 60 }, t, c => {
      krishna(c, 700, 1660, 900, -1, t, { gaze: [0.5, 0], aN: [0.3, -0.2], handN: 'palm', speak: true, mouth: 0.15 });
      fig(c, 'arjuna', { gaze: [0.5, -0.1], aN: [0.12, 0.12], aF: [0.12, 0.14], handN: 'namaste', handF: 'namaste', eye: blink(t, 5) }, 330, 1660, 900, 1, K_DAWN_R); });
    const toS = ease(u, st[1] + 1.4, st[1] + 3.6);
    if (x > 0) { ctx.save(); ctx.globalAlpha = x; pal(ctx, { z: lerp(1.04, 1.08, p) + 0.1 * toS, x: 90 * toS, y: 70 - 50 * toS }, t, c => {
      fig(c, 'dhrita', { sit: 1, eye: 0, smile: 0.1, gaze: [0.4, 0], aN: [0.12, 0.2], aF: [0.1, 0.22] }, 320, 1420, 1000, 1, K_LAMP);
      glow(c, 760, 760, 160, '#ffe8a0', 0.5 + 0.1 * Math.sin(t * 3));
      fig(c, 'sanjaya', { gaze: [-0.2, -0.3], eye: 0.9, speak: true, mouth: 0.15, aN: [0.3, -0.1], handN: 'palm', smile: 0.3 }, 770, 1640, 860, -1, K_LAMP); }); ctx.restore(); }
    dim(ctx, 0.05);
    post.ui = c => { label(c, 'ARJUNA', 420, ease(u, st[1] + 0.2, st[1] + 0.6) * (1 - x)); label(c, 'SANJAYA', 420, x); };
  },
  // 7 — the payoff: the Gita doesn't say; only that the monkey was on the flag, where he had promised to be
  7(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), m = ease(u, st[1] + 1.2, st[1] + 2.2), up = ease(u, st[1] - 0.3, st[1] + 2.6);
    const cam = { z: lerp(1.1, 1.16, p) + 0.2 * up, x: -170 * up, y: 120 - 240 * up }; post.ownCam = true;   // payoff close-up on Hanuman ji on the flag
    set(ctx, BG.dawn, cam, t, c => arjunaChariot(c, 600, 1700, 440, t, { hpose: { smile: 0.5 + 0.2 * m, eye: 0.85, gaze: [0.2, 0.5 - 0.5 * m] } }));
    dim(ctx, 0.05);
    post.ui = c => label(c, 'WHERE HE PROMISED', 420, m);
  },
  8(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
