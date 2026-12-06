// ===== VFX lab (owner, Dec 6 2026: "upgraded vfx" → "all"): test scenes for the effects M05 doesn't have. Not a reel. =====
function buildScenes() { BG.river = buildWideRiver('dawn'); BG.for = buildForest(); BG.war = buildBattlefield(); BG.sky = buildSkyHigh(); }
const L_DAWN = { rim: '#ffd0a0', rimA: 0.9, dir: -1, tint: '#4a2a3a', tintA: 0.12 };
const L_RAIN = { rim: '#c8d8ff', rimA: 0.5, dir: 1, tint: '#1a2a4a', tintA: 0.25 };
const L_WAR = { rim: '#ffb070', rimA: 0.9, dir: -1, tint: '#3a1820', tintA: 0.15 };
const L_GOD = { rim: '#fff0c0', rimA: 0.9, dir: 1, tint: '#2a1850', tintA: 0.1 };
const fig = (c, key, pose, x, y, s, face, light) => drawFigure(c, CH[key], P(Object.assign({ eye: 1 }, pose)), { x, y, s, face }, light);
const krishna = (c, x, y, s, face, t, pose = {}, light = L_DAWN) => { const f = fig(c, 'krishna', Object.assign({ smile: 0.4, eye: blink(t, 4) }, pose), x, y, s, face, light); peacockFeather(c, f.HC, s, t); return f; };
const set = (ctx, bg, cam, t, mid) => { bg.layers.forEach(L => { if (L !== bg.fg) drawLayer(ctx, cam, L); }); if (mid) withCam(ctx, cam, 0.6, mid); drawLayer(ctx, cam, bg.fg); };
const SHOTS = {
  // 1 — water: the far bank and Lord Krishna reflected in the river, rings spreading from his feet
  1(ctx, u, p, sh, t, post) {
    const cam = { z: 1.02 + 0.03 * p };
    drawLayer(ctx, cam, BG.river.sky); drawLayer(ctx, cam, BG.river.far);
    withCam(ctx, cam, 0.6, c => { wideRiverLive(c, t, 'dawn'); krishna(c, 760, 1190, 680, -1, t, { gaze: [-0.3, 0], aN: [0.25, -0.1], handN: 'palm' }); waterReflect(c, 1190, t, { depth: 340, amp: 7, a: 0.6 }); ripples(c, 760, 1192, t, 1, 0.9); });
    withCam(ctx, cam, BG.river.far.depth, c => waterReflect(c, HORIZON + 34, t, { depth: 240, amp: 5, a: 0.4 }));
    drawLayer(ctx, cam, BG.river.mid); drawLayer(ctx, cam, BG.river.fg);
  },
  // 2 — rain in the forest: Bhima walking through it
  2(ctx, u, p, sh, t, post) {
    post.weather = 'rain';
    set(ctx, BG.for, { z: 1.02 }, t, c => { fig(c, 'bhima', walkPose(u * 6.4, 0.36, { gaze: [0.3, 0] }), lerp(820, 600, p), 1640, 900, -1, L_RAIN); });
  },
  // 3 — a storm over the battlefield: lightning, darker sky; Arjuna stands his ground
  3(ctx, u, p, sh, t, post) {
    post.weather = 'storm';
    set(ctx, BG.war, { z: 1.03 }, t, c => fig(c, 'arjuna', { bow: 'N', aN: [0.2, -0.05], aF: [0.25, -0.1], handF: 'fist', brow: 0.3, gaze: [0.5, -0.1] }, 520, 1660, 920, 1, L_WAR));
  },
  // 4 — action: arrows with light trails, sparks where they strike, a dust cloud
  4(ctx, u, p, sh, t, post) {
    set(ctx, BG.war, { z: 1.03 }, t, c => {
      fig(c, 'arjuna', { bow: 'N', aN: [0.32, -0.32], aF: [0.4, -0.35], handF: 'fist', brow: 0.35, gaze: [0.6, -0.2] }, 300, 1660, 900, 1, L_WAR);
      for (let i = 0; i < 3; i++) { const k = (u - 0.2 - i * 0.35) / 0.55; arrowTrail(c, 480, 1000 - i * 30, 1000, 760 + i * 90, k, t, { s: 1.1 }); sparks(c, 1000, 760 + i * 90, (u - 0.75 - i * 0.35), 7 + i * 11, 26, 1); }
      dustBurst(c, 760, 1500, u - 0.6, 3, 1, 1.1);
    });
    const hk = u - 0.75; post.shake = hk > 0 ? 0.5 * Math.exp(-hk * 4) : 0; post.shock = { x: 1000, y: 760, k: hk / 0.7, a: 0.6, r: 700 };
  },
  // 5 — divine: Lord Krishna before a turning cosmos, a rayed halo, a glowing trail circling him
  5(ctx, u, p, sh, t, post) {
    post.divine = 0.8;
    drawLayer(ctx, { z: 1 }, BG.sky.sky);
    withCam(ctx, { z: 1 }, 0.4, c => { cosmos(c, 540, 860, 760, t, 0.95); halo(c, 540, 720, 300, t, 0.9);
      const pts = []; for (let j = 0; j <= 40; j++) { const an = j / 40 * TAU * 1.3 + t * 0.8; pts.push([540 + Math.cos(an) * (330 + j * 4), 1000 + Math.sin(an) * 140 - j * 8]); } glowTrail(c, pts, t, 0.9);
      krishna(c, 540, 1660, 1000, 1, t, { gaze: [0, 0], aN: [0.3, -0.3], handN: 'palm', bless: 1, smile: 0.5 }, L_GOD); });
    drawLayer(ctx, { z: 1 }, BG.sky.cl);
  },
  // 6 — fire and smoke: the burning battlefield at close range
  6(ctx, u, p, sh, t, post) {
    set(ctx, BG.war, { z: 1.06, y: -60 }, t, c => { fire(c, 760, 1380, 120, 220, t, 5, 7, 1); embers(c, t, 9, 20, 760, 1380, 160, 0.8); fig(c, 'bhima', { brow: 0.3, handN: 'fist', gaze: [0.5, 0] }, 330, 1660, 900, 1, L_WAR); });
  },
  // 7 — a change of place: the paint-bleed transition (forest → river at 18.0 s)
  7(ctx, u, p, sh, t, post) { SHOTS[1](ctx, u, p, sh, t, post); },
};
