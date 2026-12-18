// ===== Reel M03 — "Karna Was Not Born From Mata Kunti's Ear" — SHORT40, 8 shots (Mahabharata CE: Adi 1.104; Vana 3.290-294) =====
// Durvasa's mantra (1.104.4-7); curiosity, she calls the Sun (1.104.8; 3.290); by yoga he touches her NAVEL (3.291.23), does not defile her (3.291.28);
// she conceives and in time gives birth, still a maiden by his grace (3.292.1-4; 1.104.10-12); armour + earrings (3.292.5); the basket on the river (3.292.6-7).
// Looks: kunti, karna, surya = owner's picks (Dec 5 2026); Durvasa = minor, Claude's pick (an elder ascetic, saffron, white hair).
// Reverent: the touch is a beam of light from his hand; no sensual framing.

function buildScenes() { BG.pal = buildPalace(); BG.her = buildHermitage('dusk'); BG.dawn = buildDawn(); BG.river = buildWideRiver('night'); }
Object.assign(CH, { durvasa: { kind: 'man', sage: true, elder: true, plain: true, skin: '#c8946c', skinSh: '#8a5e52', cloth: '#d0702a', clothSh: '#8a4418', sash: '#a0502a', hair: '#ece6dc' } });
const K_LAMP = { rim: '#ffc878', rimA: 0.9, dir: 1, tint: '#3a1830', tintA: 0.15 };
const K_SUN = { rim: '#fff0a0', rimA: 1.0, dir: 1, tint: '#6a4a10', tintA: 0.06 };
const K_DUSK = { rim: '#ffb890', rimA: 0.8, dir: -1, tint: '#4a2a4a', tintA: 0.15 };
const K_DREAM = { rim: '#fff0c8', rimA: 0.7, dir: 1, tint: '#5a4a6a', tintA: 0.35 };
const K_NIGHT = { rim: '#b8c8ff', rimA: 0.8, dir: -1, tint: '#0e1236', tintA: 0.35 };
const dim = (ctx, a = 0.3, col = '#05061a') => { ctx.fillStyle = rgba(col, a); ctx.fillRect(0, 0, W, H); };
const cards = (c, sh, u, st, y0 = 250, gap = 120, size = 104) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const label = (c, s, y, q, col = C_GOLD, size = 64) => { if (q > 0) textFit(c, s, 540, y + (1 - q) * 14, { size, weight: 900, color: col, ls: 5, alpha: q, stroke: 8, shadow: 24 }, 900); };
const fig = (c, key, pose, x, y, s, face, light) => drawFigure(c, CH[key], P(Object.assign({ eye: 1 }, pose)), { x, y, s, face }, light);
const pal = (ctx, cam, t, mid) => { const bg = BG.pal; palace(ctx, bg, cam, t, mid); drawLayer(ctx, cam, bg.fg); };
const set = (ctx, bg, cam, t, mid) => { bg.layers.forEach(L => { if (L !== bg.fg) drawLayer(ctx, cam, L); }); if (mid) withCam(ctx, cam, 0.6, mid); drawLayer(ctx, cam, bg.fg); };
// Surya Dev with his halo behind the head
const surya = (c, x, y, s, face, t, pose = {}, a = 1) => { sunHalo(c, x + face * s * 0.01, y - s * 0.9, s * 0.17, t, a); c.save(); c.globalAlpha = a; fig(c, 'surya', Object.assign({ smile: 0.35, eye: blink(t, 3) }, pose), x, y, s, face, K_SUN); c.restore(); };
const kunti = (c, x, y, s, face, t, pose = {}, light = K_LAMP) => fig(c, 'kunti', Object.assign({ smile: 0.25, eye: blink(t, 1) }, pose), x, y, s, face, light);
// the newborn: swaddled in ivory, a small golden breastplate, glowing earrings (3.292.5); rot tilts the bundle (head end = -x)
function babyKarna(c, x, y, s, t, a = 1, rot = -0.35) {
  if (a <= 0) return; c.save(); c.globalAlpha = a; c.translate(x, y); c.rotate(rot);
  glow(c, 0, 0, s * 1.3, '#ffd060', 0.4 + 0.1 * Math.sin(t * 3));
  dab(c, s * 0.18, 0, s * 0.55, s * 0.32, 0, '#f0e6cc'); dab(c, s * 0.25, s * 0.1, s * 0.45, s * 0.2, 0, '#c8b896', 0.45);
  stroke(c, s * 0.62, -s * 0.05, s * 0.7, s * 0.12, s * 0.06, '#e8dcc0');
  const g = c.createLinearGradient(-s * 0.1, -s * 0.2, s * 0.3, s * 0.2); g.addColorStop(0, '#fff0a0'); g.addColorStop(0.5, '#e6b030'); g.addColorStop(1, '#9a6a14');
  c.fillStyle = g; c.beginPath(); c.ellipse(s * 0.08, -s * 0.02, s * 0.2, s * 0.2, 0, 0, Math.PI * 2); c.fill(); c.lineWidth = s * 0.015; c.strokeStyle = '#7a4e0e'; c.stroke();
  for (let i = 0; i < 2; i++) { c.beginPath(); c.arc(s * 0.08, -s * 0.06 + i * s * 0.1, s * 0.1, 0.2, Math.PI - 0.2); c.strokeStyle = 'rgba(120,70,10,0.6)'; c.lineWidth = s * 0.015; c.stroke(); }
  c.rotate(-rot);
  const hx = Math.cos(rot) * -s * 0.36, hy = Math.sin(rot) * -s * 0.36;
  dab(c, hx, hy, s * 0.26, s * 0.25, 0, '#e8bc98'); dab(c, hx - s * 0.03, hy - s * 0.17, s * 0.2, s * 0.1, 0, '#2a1a14');
  [-0.08, 0.08].forEach(ex => { c.beginPath(); c.arc(hx + ex * s, hy + s * 0.0, s * 0.04, 0.2, Math.PI - 0.2); c.strokeStyle = '#3a2018'; c.lineWidth = s * 0.018; c.stroke(); });
  c.beginPath(); c.arc(hx, hy + s * 0.1, s * 0.035, 0.3, Math.PI - 0.3); c.strokeStyle = '#a0504a'; c.lineWidth = s * 0.015; c.stroke();
  dab(c, hx - s * 0.1, hy + s * 0.07, s * 0.04, s * 0.025, 0, '#f0a090', 0.5); dab(c, hx + s * 0.1, hy + s * 0.07, s * 0.04, s * 0.025, 0, '#f0a090', 0.5);
  [-1, 1].forEach(k => { glow(c, hx + k * s * 0.25, hy + s * 0.1, s * 0.1, '#ffe080', 0.7); dab(c, hx + k * s * 0.25, hy + s * 0.1, s * 0.04, s * 0.04, 0, '#ffd040'); });
  c.restore();
}
// Mata Kunti holding the baby in her arms (she faces right)
const holding = (c, x, y, s, t, babyA, pose = {}, light = K_LAMP) => { kunti(c, x, y, s, 1, t, Object.assign({ gaze: [0.4, 0.45], smile: 0.45, aN: [0.2, 0.05], aF: [0.16, 0.08], handN: 'hold', handF: 'hold' }, pose), light); babyKarna(c, x + s * 0.18, y - s * 0.6, s * 0.24, t, babyA, -0.25); };
// the wax-sealed basket (3.292.6-7)
function basket_unused(c, x, y, s, t, babyA = 1) {
  c.save(); c.translate(x, y + Math.sin(t * 2) * s * 0.03); c.rotate(Math.sin(t * 1.3) * 0.04);
  if (babyA > 0) babyKarna(c, -s * 0.05, -s * 0.12, s * 0.5, t, babyA);
  blob(c, [[-s * 0.6, -s * 0.12], [s * 0.6, -s * 0.12], [s * 0.5, s * 0.16], [-s * 0.5, s * 0.16]], '#7a5428', 1, 0.3);
  for (let i = 0; i < 7; i++) stroke(c, -s * 0.52 + i * s * 0.17, -s * 0.1, -s * 0.46 + i * s * 0.16, s * 0.14, s * 0.02, '#4a3018', 0.7);
  stroke(c, -s * 0.6, -s * 0.12, s * 0.6, -s * 0.12, s * 0.04, '#a87a40', 1);
  c.restore();
}

const SHOTS = {
  // 1 — hook: Mata Kunti in her father's palace; Surya Dev's light; the card from frame 1
  1(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.06, 1.12, p), y: 80 };
    pal(ctx, cam, t, c => { glow(c, 760, 900, 560, '#ffd060', 0.35);
      surya(c, 760, 1600, 860, -1, t, { gaze: [-0.3, 0.05], aN: [0.18, -0.12], handN: 'bless' });
      kunti(c, 360, 1600, 820, 1, t, { gaze: [0.4, -0.1], smile: 0.1, brow: 0.2 }, K_SUN); });
    dim(ctx, 0.1);
    post.ui = c => cards(c, sh, u, TL.short ? [-1, -1] : [0.15, 0.45]);
  },
  // 2 — what everyone believes: "Karna = ear" (a soft, dreamlike close-up; light at the ear)
  2(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.0, 1.05, p), y: 40 }, s = 1300, x = 470, y = 2020;
    pal(ctx, cam, t, c => { kunti(c, x, y, s, 1, t, { gaze: [0.3, 0], smile: 0.2 }, K_DREAM);
      const ex = x + s * 0.016, ey = y - s * 0.872, q = 0.5 + 0.5 * Math.sin(t * 4); glow(c, ex, ey, 160, '#ffe0a0', 0.5 * q); });
    dim(ctx, 0.15, '#2a2040');
    post.ui = c => label(c, 'KARNA = "EAR"?', 420, ease(u, 0.6, 1.0));
  },
  // 3 — Princess Kunti serves Durvasa; he gives her the mantra (1.104.4-7)
  3(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.04, 1.1, p), y: 90 }, st = sentenceStarts(sh, 3), m = ease(u, st[2], st[2] + 1.6); sfxAt(st[2] + 0.5, 'bless');   // the mantra given: a shimmer
    set(ctx, BG.her, cam, t, c => {
      fig(c, 'durvasa', { brow: 0.3, smile: 0.1, eye: blink(t, 2), aN: [0.35 * m, -0.05 * m], handN: m > 0.3 ? 'bless' : 'relaxed' }, 770, 1600, 900, -1, K_DUSK);
      kunti(c, 330, 1600, 800, 1, t, { bowAng: 0.12, gaze: [0.4, 0], aN: [0.12, 0.12], aF: [0.12, 0.14], handN: 'namaste', handF: 'namaste' }, K_DUSK);
      if (m > 0) { for (let i = 0; i < 9; i++) { const k = (m * 1.4 + i / 9) % 1; glow(c, lerp(600, 420, k), lerp(1050, 880, k) + Math.sin(i + t * 3) * 30, 26, '#ffe080', 0.7 * m * (1 - k)); }
        glow(c, 420, 880, 120, '#ffd060', 0.3 * m); }
    });
    dim(ctx, 0.08);
  },
  // 4 — out of curiosity she calls the Sun; he really comes (dawn, he descends)
  4(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), d = ease(u, st[1] - 0.3, st[1] + 1.4), cam = { z: lerp(1.0, 1.06, p) + 0.08 * d, x: 70 * d, y: 60 }; post.ownCam = true; post.divine = 0.8 * d; sfxAt(st[1], 'bless');   // v7: Surya Dev descends in god light
    set(ctx, BG.dawn, cam, t, c => {
      glow(c, 740, lerp(500, 900, d), 700, '#fff0a0', 0.25 + 0.35 * d);
      if (d > 0) surya(c, 740, lerp(1000, 1600, d), 860, -1, t, { gaze: [-0.3, 0.1], smile: 0.4 }, d);
      kunti(c, 320, 1600, 800, 1, t, { gaze: [0.45, -0.3 + 0.2 * d], aN: [0.12, 0.12], aF: [0.12, 0.14], handN: 'namaste', handF: 'namaste', mouth: 0.2 * (1 - d), brow: 0.3 * d }, K_SUN);
    });
    dim(ctx, 0.06);
  },
  // 5 — the reveal: by yoga he touches her NAVEL, not her ear (band 3.291.23); a beam of light from his hand
  5(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), b = ease(u, 0.6, 2.2), no = ease(u, st[1], st[1] + 0.4), cam = { z: lerp(1.08, 1.14, p) + 0.06 * no, y: 120 }; post.ownCam = true; post.divine = 0.5 * b;
    pal(ctx, cam, t, c => { glow(c, 540, 1000, 700, '#ffd060', 0.3 + 0.2 * b);
      const sx = 760, sy = 1600, ss = 860, kx = 350, ky = 1600, ks = 820;
      surya(c, sx, sy, ss, -1, t, { gaze: [-0.4, 0.1], aN: [0.45, -0.02], handN: 'point', smile: 0.3 });
      kunti(c, kx, ky, ks, 1, t, { gaze: [0.4, 0], lean: 0.02 - 0.05 * b, eye: lerp(1, 0.4, b), smile: 0.1 }, K_SUN);
      const hx = sx - ss * 0.33, hy = sy - ss * 0.6, nx = kx + ks * 0.02, ny = ky - ks * 0.52;
      if (b > 0) { c.save(); c.globalCompositeOperation = 'lighter'; stroke(c, hx, hy, lerp(hx, nx, b), lerp(hy, ny, b), 14, '#ffe080', 0.6); glow(c, lerp(hx, nx, b), lerp(hy, ny, b), 60, '#fff0a0', 0.8); c.restore(); }
      if (b >= 1) glow(c, nx, ny, 130, '#ffd060', 0.6 + 0.15 * Math.sin(t * 5));
      if (no > 0) { const ex = kx + ks * 0.016, ey = ky - ks * 0.872; c.save(); c.globalAlpha = no; c.strokeStyle = '#ff6a5a'; c.lineWidth = 10; c.lineCap = 'round';
        c.beginPath(); c.arc(ex, ey, 46, 0, Math.PI * 2); c.stroke(); stroke(c, ex - 32, ey - 32, ex + 32, ey + 32, 10, '#ff6a5a'); c.restore(); }
    });
    dim(ctx, 0.06);
    post.ui = c => { label(c, 'THE NAVEL', 430, ease(u, 1.6, 2.1)); label(c, 'NOT THE EAR', 530, no, '#ff9a8a', 58); };
  },
  // 6 — she conceives; in time she gives birth to a son in golden armour and earrings (band 3.292.4)
  6(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), bq = ease(u, st[1] + 0.8, st[1] + 2.0), cam = { z: lerp(1.04, 1.1, p) + 0.12 * bq, x: -40 * bq, y: 100 - 60 * bq }; post.ownCam = true; post.divine = 0.6 * bq; sfxAt(st[1] + 0.8, 'bless');   // the golden child: push in, god light
    pal(ctx, cam, t, c => { if (bq > 0) glow(c, 560, 1060, 380, '#ffd060', 0.45 * bq);
      if (bq > 0) holding(c, 420, 1600, 860, t, bq); else kunti(c, 420, 1600, 860, 1, t, { gaze: [0.3, 0.2], smile: 0.2, aN: [0.12, 0.12], aF: [0.12, 0.14], handN: 'namaste', handF: 'namaste' }); });
    dim(ctx, 0.08);
  },
  // 7 — the real miracle: by Surya Dev's blessing she is still a maiden (1.104.12; 3.292.4): she stands in his light, the baby glowing in her arms
  7(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), bl = ease(u, st[1] - 0.2, st[1] + 1.0), cam = { z: lerp(1.04, 1.12, p) + 0.14 * bl, x: -60 * bl, y: 80 - 90 * bl }; post.ownCam = true; post.divine = 0.7 * bl;   // payoff close-up on Mata Kunti
    pal(ctx, cam, t, c => { glow(c, 540, 700, 620, '#fff0a0', 0.2 + 0.3 * bl); sunHalo(c, 540, 520, 110, t, 0.3 + 0.6 * bl);
      holding(c, 460, 1600, 860, t, 1, { gaze: [0.3, 0.45 - 0.7 * bl], smile: 0.35 + 0.25 * bl }, K_SUN); });
    dim(ctx, 0.06);
  },
  8(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
