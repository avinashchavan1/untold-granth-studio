// ===== Reel M17 — "Arjuna Was Not the First to See Lord Krishna's Cosmic Form" — SHORT40, 8 shots =====
// Mahabharata CE Udyoga Parva 5.128-129: Lord Krishna comes to the Kuru court as the envoy of peace; Duryodhana, with Karna, Shakuni and
// Duhshasana, plans to seize and bind him (5.128.2-8). Told of it, Lord Krishna laughs aloud (5.129.3-4) and from his body come thumb-sized
// gods like flames: Brahma ji on his forehead, Lord Rudra on his chest (5.129.5), the world-guardians on his arms, Agni from his mouth;
// Arjuna from his right arm, Balarama from his left (5.129.7); in his many arms the conch, discus, mace, spear, Sharnga bow, plough and the
// sword Nandaka (5.129.10). The kings shut their eyes in fear; only Drona, Bhishma, Vidura, Sanjaya and the sages could look: Lord Krishna
// gave them divine sight (5.129.13). (Dhritarashtra being given sight is NOT in the CE: research/M17_vishwaroop_court.md.)
// Looks: Lord Krishna (krishna_a), Arjuna (arjuna_b), Duryodhana, Karna (karna_a), Guru Drona, Dhritarashtra (`dhrita`, as M05) = existing picks;
// Brahma ji (brahma_a) and Lord Shiva as Rudra (shiva_a) = the owner's Puranas picks, drawn thumb-sized. Minor, Claude's picks: Vidura (an elder
// minister: white hair and beard, ivory robe, blue sash), a sage (white beard, pale-gold robe), background kings (bronze / green / blue + gold).
// Bhishma and Balarama are named only (their looks are the owner's to choose): never on screen. No fire from the face: the form is light.
Object.assign(CH, {
  brahma: { kind: 'man', god: true, sage: true, skin: '#d89a5a', skinSh: '#9a6a3a', cloth: '#c0301c', clothSh: '#7a1a10', sash: '#f0c850', hair: '#ece6dc' },   // Puranas brahma_a
  shiva: { kind: 'man', skin: '#8aa0b8', skinSh: '#5a6e88', cloth: '#d8a050', clothSh: '#9a6a2a', sash: '#3a3a44', hair: '#1a1622' },                          // Puranas shiva_a
  vidura: { kind: 'man', sage: true, elder: true, plain: true, skin: '#c08a64', skinSh: '#845e4c', cloth: '#f0e6d0', clothSh: '#b4a68a', sash: '#2a5a9a', hair: '#e2ded6' },
  rishi: { kind: 'monk', sage: true, elder: true, plain: true, skin: '#b07a54', skinSh: '#74503e', cloth: '#e8c860', clothSh: '#a8883a', hair: '#ece6dc' },
  king_g: { kind: 'man', god: true, skin: '#c49470', skinSh: '#86624e', cloth: '#2a6a4a', clothSh: '#163e2a', sash: '#e6b450', hair: '#0e0c14' },
  king_b: { kind: 'man', god: true, skin: '#b8865e', skinSh: '#7a5646', cloth: '#2a4a8a', clothSh: '#162a52', sash: '#e6b450', hair: '#0e0c14' },
});
function buildScenes() { BG.court = buildCourt(); BG.field = buildBattlefield(); }
const L_COURT = { rim: '#ffe6b0', rimA: 0.8, dir: 1, tint: '#3a2a14', tintA: 0.05 };
const L_GOLD = { rim: '#fff0b0', rimA: 1, dir: 1, tint: '#3a2a10', tintA: 0.04 };
const L_FIELD = { rim: '#ffc890', rimA: 0.9, dir: 1, tint: '#3a1a14', tintA: 0.06 };
const cards = (c, sh, u, st, y0 = 250, gap = 120, size = 100) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const fig = (c, key, pose, x, y, s, face, light = L_COURT) => drawFigure(c, CH[key], P(Object.assign({ eye: 1 }, pose)), { x, y, s, face }, light);
const set = (ctx, bg, cam, mid) => { bg.layers.forEach(L => { if (L !== bg.fg) drawLayer(ctx, cam, L); }); if (mid) withCam(ctx, cam, 0.6, mid); drawLayer(ctx, cam, bg.fg); };
// scene B over scene A at alpha a, drawn offscreen first so every inner globalAlpha stays right (a cross-fade inside one shot, a figure coming out of light)
const XF = {};
function over(ctx, a, draw, key = 'a') {
  if (a <= 0) return; if (a >= 1) { draw(ctx); return; }
  const cv = ctx.canvas; let b = XF[key]; if (!b || b.width !== cv.width || b.height !== cv.height) b = XF[key] = mk(cv.width, cv.height);
  const o = b.getContext('2d'); o.setTransform(1, 0, 0, 1, 0, 0); o.globalAlpha = 1; o.globalCompositeOperation = 'source-over'; o.clearRect(0, 0, b.width, b.height); o.setTransform(ctx.getTransform()); draw(o);
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = a; ctx.drawImage(b, 0, 0); ctx.restore();
}
// what a god holds in an extra hand
function godItem(c, kind, x, y, s, t = 0) {
  if (kind === 'trishula') { stroke(c, x, y + s * 0.42, x, y - s * 0.2, s * 0.012, '#c8c8d8'); dab(c, x, y + s * 0.06, s * 0.03, s * 0.022, 0, '#a87a4a'); dab(c, x, y + s * 0.09, s * 0.03, s * 0.022, 0, '#a87a4a'); [-1, 0, 1].forEach(d => line(c, [[x + d * s * 0.045, y - s * 0.17], [x + d * s * 0.05, y - s * 0.24], [x + d * s * 0.03, y - s * 0.28]], s * 0.01, '#e0e0f0')); stroke(c, x - s * 0.05, y - s * 0.17, x + s * 0.05, y - s * 0.17, s * 0.01, '#e0e0f0'); }
  else if (kind === 'damaru') { dab(c, x, y - s * 0.035, s * 0.024, s * 0.018, 0, '#a87a4a'); dab(c, x, y - s * 0.065, s * 0.024, s * 0.018, 0, '#a87a4a'); dab(c, x, y - s * 0.05, s * 0.008, s * 0.012, 0, '#6a4a2a'); }
  else if (kind === 'lotus') { for (let i = 0; i < 5; i++) dab(c, x + (i - 2) * s * 0.014, y - s * 0.04 + Math.abs(i - 2) * s * 0.008, s * 0.016, s * 0.04, (i - 2) * 0.35, i % 2 ? '#f4a8c0' : '#fbd0dc'); }
  else if (kind === 'vessel') { dab(c, x, y - s * 0.03, s * 0.04, s * 0.035, 0, '#c89a40'); dab(c, x, y - s * 0.06, s * 0.03, s * 0.01, 0, '#8a6020'); }
  else if (kind === 'chakra') { c.save(); c.translate(x, y - s * 0.05); c.rotate(t * 2); c.translate(-x, -(y - s * 0.05)); c.strokeStyle = '#ffe08a'; c.lineWidth = s * 0.01; c.beginPath(); c.arc(x, y - s * 0.05, s * 0.05, 0, TAU); c.stroke(); for (let k = 0; k < 8; k++) { const a = k / 8 * TAU; c.beginPath(); c.moveTo(x, y - s * 0.05); c.lineTo(x + Math.cos(a) * s * 0.05, y - s * 0.05 + Math.sin(a) * s * 0.05); c.stroke(); } c.restore(); glow(c, x, y - s * 0.05, s * 0.08, '#ffe08a', 0.35); }
  else if (kind === 'conch') { c.save(); c.translate(x, y - s * 0.05); c.rotate(-0.5);
    blob(c, [[-s * 0.03, s * 0.03], [-s * 0.035, -s * 0.01], [-s * 0.015, -s * 0.05], [s * 0.01, -s * 0.06], [s * 0.03, -s * 0.03], [s * 0.025, s * 0.02], [0, s * 0.045]], '#f6f0e4');
    for (let k = 0; k < 3; k++) { c.beginPath(); c.arc(-s * 0.005, -s * 0.01 + k * s * 0.015, s * (0.022 - k * 0.005), 0.2, 2.6); c.strokeStyle = '#c8b898'; c.lineWidth = s * 0.003; c.stroke(); }
    dab(c, s * 0.022, -s * 0.045, s * 0.008, s * 0.012, 0.4, '#f4c8b0'); c.restore(); }

  else if (kind === 'gada') { stroke(c, x, y + s * 0.04, x, y - s * 0.16, s * 0.012, '#8a6a2a'); dab(c, x, y - s * 0.2, s * 0.04, s * 0.048, 0, '#c8962a'); }
  else if (kind === 'book') { c.save(); c.translate(x, y - s * 0.04); c.rotate(-0.2); c.fillStyle = '#b89a6a'; c.fillRect(-s * 0.04, -s * 0.018, s * 0.08, s * 0.036); c.fillStyle = '#7a1a10'; c.fillRect(-s * 0.04, -s * 0.004, s * 0.08, s * 0.008); c.restore(); }
  else if (kind === 'rosary') { for (let k = 0; k < 12; k++) { const a = k / 12 * TAU; dab(c, x + Math.cos(a) * s * 0.03, y - s * 0.05 + Math.sin(a) * s * 0.04, s * 0.007, s * 0.007, 0, '#8a3a1a'); } }
}

// Shiva's marks over a figure: matted locks + bun with the crescent and Ganga's spray, ash tripundra + third eye, rudraksha, a coiled serpent
function shivaMarks(c, f, s, face = 1, t = 0) {
  const [hx, hy] = f.HC, nx = f.N[0], ny = f.N[1];
  for (let i = 0; i < 6; i++) line(c, [[hx - face * s * 0.03, hy - s * 0.04], [hx - face * s * (0.05 + i * 0.006), hy + s * 0.05], [hx - face * s * (0.045 + i * 0.008), hy + s * (0.13 + i * 0.012)]], s * 0.009, i % 2 ? '#1a1622' : '#2a2232', 0.95);
  dab(c, hx - face * s * 0.012, hy - s * 0.09, s * 0.04, s * 0.042, 0, '#1a1622'); dab(c, hx - face * s * 0.012, hy - s * 0.125, s * 0.03, s * 0.032, 0, '#221c2c');
  stroke(c, hx - face * s * 0.04, hy - s * 0.1, hx + face * s * 0.02, hy - s * 0.1, s * 0.006, '#8a5a3a', 0.8);
  c.save(); c.strokeStyle = '#fbf6e4'; c.lineWidth = s * 0.009; c.beginPath(); c.arc(hx + face * s * 0.016, hy - s * 0.118, s * 0.022, Math.PI * 0.95, Math.PI * 1.95); c.stroke(); c.restore();
  glow(c, hx + face * s * 0.016, hy - s * 0.12, s * 0.045, '#fbf6e4', 0.4);
  for (let i = 0; i < 5; i++) stroke(c, hx - face * s * 0.012, hy - s * 0.155, hx - face * s * (0.012 + 0.01 * (i - 2)), hy - s * (0.2 + 0.012 * Math.sin(t * 3 + i)), s * 0.004, '#bfe6ff', 0.7);
  for (let k = 0; k < 3; k++) stroke(c, hx + face * s * 0.002, hy - s * (0.038 - k * 0.007), hx + face * s * 0.038, hy - s * (0.04 - k * 0.007), s * 0.0035, '#f4f0e8', 0.85);
  dab(c, hx + face * s * 0.024, hy - s * 0.031, s * 0.004, s * 0.007, 0, '#c41e1e');
  for (let k = 0; k < 14; k++) { const a = Math.PI * (0.15 + k / 13 * 0.7); dab(c, nx + Math.cos(a) * s * 0.055 * face, ny - s * 0.01 + Math.sin(a) * s * 0.09, s * 0.007, s * 0.007, 0, '#6a2a14'); }
  line(c, [[nx - s * 0.045, ny - s * 0.015], [nx - s * 0.02, ny + s * 0.022], [nx + s * 0.02, ny + s * 0.026], [nx + s * 0.046, ny - s * 0.004], [nx + s * 0.05, ny - s * 0.04]], s * 0.012, '#3a7a4a');
  dab(c, nx + s * 0.052 * face, ny - s * 0.05, s * 0.016, s * 0.012, -0.5, '#3a7a4a'); dab(c, nx + s * 0.058 * face, ny - s * 0.053, s * 0.003, s * 0.003, 0, '#f0e040');
}

// Brahma's other faces: two side heads (of the four) behind the main one
function brahmaHeads(c, f, ch, s, face = 1) {
  const [hx, hy] = f.HC;
  for (const d of [-1, 1]) { const x = hx + d * s * 0.088, y = hy + s * 0.012;
    dab(c, x, y + s * 0.04, s * 0.03, s * 0.042, 0, ch.hair);                                   // beard
    dab(c, x, y, s * 0.04, s * 0.048, 0, ch.skin); dab(c, x - d * s * 0.012, y, s * 0.026, s * 0.044, 0, ch.skinSh, 0.6);   // face, turned away
    dab(c, x + d * s * 0.012, y - s * 0.004, s * 0.006, s * 0.004, 0, '#1a1418'); dab(c, x + d * s * 0.03, y + s * 0.004, s * 0.006, s * 0.01, 0, ch.skinSh);   // eye, nose
    dab(c, x, y + s * 0.03, s * 0.022, s * 0.022, 0, ch.hair);                                   // moustache
    for (let i = 0; i < 4; i++) dab(c, x - s * 0.024 + i * s * 0.016, y - s * 0.05 - Math.sin(i / 3 * Math.PI) * s * 0.02, s * 0.01, s * 0.02, 0, GOLD);   // crown
  }
}

// ---------- the cosmic form ----------
// weapons in the extra hands (5.129.10): the library's chakra / conch / gada / lotus, plus the Sharnga bow, the sword Nandaka, the plough, the spear
function weapon(c, kind, x, y, s, t) {
  if (kind === 'bow') { line(c, [[x - s * 0.01, y - s * 0.2], [x + s * 0.03, y - s * 0.1], [x, y], [x + s * 0.03, y + s * 0.1], [x - s * 0.01, y + s * 0.2]], s * 0.012, '#8a5a2a'); stroke(c, x - s * 0.01, y - s * 0.2, x - s * 0.01, y + s * 0.2, s * 0.003, '#f0e8d8', 0.9); dab(c, x + s * 0.003, y, s * 0.012, s * 0.02, 0, '#f0c060'); }
  else if (kind === 'sword') { c.save(); c.translate(x, y); c.rotate(-0.2); c.fillStyle = '#e6eaf2'; c.beginPath(); c.moveTo(-s * 0.009, -s * 0.03); c.lineTo(-s * 0.009, -s * 0.2); c.lineTo(0, -s * 0.23); c.lineTo(s * 0.009, -s * 0.2); c.lineTo(s * 0.009, -s * 0.03); c.closePath(); c.fill(); stroke(c, 0, -s * 0.04, 0, -s * 0.2, s * 0.003, '#a8b0c4', 0.8); stroke(c, -s * 0.03, -s * 0.03, s * 0.03, -s * 0.03, s * 0.012, '#f0c060'); stroke(c, 0, -s * 0.02, 0, s * 0.03, s * 0.012, '#7a4a2a'); c.restore(); }
  else if (kind === 'plough') { stroke(c, x, y + s * 0.05, x, y - s * 0.2, s * 0.011, '#8a6a3a'); line(c, [[x, y - s * 0.2], [x + s * 0.05, y - s * 0.23], [x + s * 0.07, y - s * 0.19], [x + s * 0.05, y - s * 0.16]], s * 0.013, '#c8ccd8'); dab(c, x, y - s * 0.2, s * 0.012, s * 0.012, 0, '#f0c060'); }
  else if (kind === 'shakti') { stroke(c, x, y + s * 0.08, x, y - s * 0.2, s * 0.009, '#8a6a3a'); c.fillStyle = '#e6eaf2'; c.beginPath(); c.moveTo(x, y - s * 0.27); c.lineTo(x - s * 0.02, y - s * 0.2); c.lineTo(x, y - s * 0.18); c.lineTo(x + s * 0.02, y - s * 0.2); c.closePath(); c.fill(); dab(c, x, y - s * 0.18, s * 0.012, s * 0.008, 0, '#f0c060'); }
  else if (kind === 'chakra') { c.save(); c.globalCompositeOperation = 'lighter'; glow(c, x, y - s * 0.05, s * 0.09, '#ffd890', 0.5); c.restore(); godItem(c, kind, x, y, s * 1.2, t); }
  else godItem(c, kind, x, y, s * 1.15, t);
}
// one thumb-sized god of light (5.129.4: like flames, the size of a thumb)
function tinyGod(c, x, y, h, al) {
  if (al <= 0.01) return; glow(c, x, y, h * 2.4, '#ffcf70', 0.4 * al);
  c.globalAlpha = al; c.fillStyle = '#fff2c8'; c.beginPath(); c.moveTo(x, y - h * 0.4); c.quadraticCurveTo(x + h * 0.36, y + h * 0.1, x + h * 0.16, y + h * 0.55); c.lineTo(x - h * 0.16, y + h * 0.55); c.quadraticCurveTo(x - h * 0.36, y + h * 0.1, x, y - h * 0.4); c.fill();
  dab(c, x, y - h * 0.58, h * 0.19, h * 0.2, 0, '#fffbe8', al); dab(c, x, y - h * 0.82, h * 0.09, h * 0.12, 0, '#ffd060', al); c.globalAlpha = 1;
}
// gods pouring out of his body, slowly drifting outward (a 4.5 s cycle: calm, no flicker)
function godsPour(c, N, s, t, a, n = 22, HC = null) {
  if (a <= 0) return; c.save(); c.globalCompositeOperation = 'lighter';
  for (let i = 0; i < n; i++) { const h1 = hash(i * 3.7 + 1), h2 = hash(i * 5.3 + 2), ph = (t * 0.22 + h1) % 1, an = -Math.PI / 2 + (h2 - 0.5) * 2.9, r = s * (0.1 + ph * 0.62);
    const gx = N[0] + Math.cos(an) * r, gy = N[1] + s * 0.14 + Math.sin(an) * r * 0.95, off = HC ? ease(Math.hypot(gx - HC[0], gy - HC[1]) / s, 0.12, 0.19) : 1;   // never over his face
    tinyGod(c, gx, gy, s * (0.028 + 0.012 * h2), a * Math.sin(Math.PI * ph) * off); }
  c.restore();
}
// the mandorla of light behind him (very slow turn, no pulsing: the clean look)
function mandorla(c, N, s, t, k) {
  if (k <= 0) return; c.save(); c.globalCompositeOperation = 'lighter';
  glow(c, N[0], N[1] + s * 0.05, s * 1.0, '#ffc860', 0.3 * k); glow(c, N[0], N[1] - s * 0.06, s * 0.5, '#fff0c0', 0.26 * k);
  for (let i = 0; i < 48; i++) { const an = i / 48 * TAU + t * 0.02, r0 = s * 0.3, r1 = s * (i % 2 ? 0.78 : 0.98) * (0.5 + 0.5 * k), w = 0.02, cx = N[0], cy = N[1] - s * 0.04;
    const g = c.createLinearGradient(cx + Math.cos(an) * r0, cy + Math.sin(an) * r0, cx + Math.cos(an) * r1, cy + Math.sin(an) * r1); g.addColorStop(0, rgba('#fff2c8', 0.3 * k)); g.addColorStop(1, rgba('#ffc860', 0));
    c.fillStyle = g; c.beginPath(); c.moveTo(cx + Math.cos(an - w) * r0, cy + Math.sin(an - w) * r0); c.lineTo(cx + Math.cos(an) * r1, cy + Math.sin(an) * r1); c.lineTo(cx + Math.cos(an + w) * r0, cy + Math.sin(an + w) * r0); c.closePath(); c.fill(); }
  c.strokeStyle = rgba('#ffe8a0', 0.5 * k); c.lineWidth = s * 0.008; c.beginPath(); c.arc(N[0], N[1] - s * 0.04, s * 0.44, 0, TAU); c.stroke();
  c.strokeStyle = rgba('#fff8e0', 0.3 * k); c.lineWidth = s * 0.004; c.beginPath(); c.arc(N[0], N[1] - s * 0.04, s * 0.5, 0, TAU); c.stroke(); c.restore();
}
const ITEMS = { '1': ['chakra', 'conch', 'sword', 'lotus'], '-1': ['gada', 'bow', 'plough', 'shakti'] };
// Lord Krishna's cosmic form: k 0..1 = the arms growing out and the light rising; o: { gods 0..1, pose, skip (a side with no extra arms),
// laugh 0..1 } → the figure (with .N)
function cosmic(c, x, y, s, face, t, k, o = {}) {
  const N = [x + face * s * 0.005, y - s * 0.775];
  mandorla(c, N, s, t, k);
  for (const side of [-1, 1]) { if (o.skip === side) continue;
    for (let j = 0; j < 4; j++) { const kk = ease(k, j * 0.12, j * 0.12 + 0.45); if (kk <= 0) continue;
      const ph = -1.1 + j * 0.4, R = s * 0.35 * (0.35 + 0.65 * kk), sh = [N[0] + side * s * 0.05, N[1] + s * 0.05];
      const hd = [N[0] + side * Math.cos(ph) * R, N[1] + s * 0.02 + Math.sin(ph) * R + Math.sin(t * 0.9 + j + side) * s * 0.004];
      const dx = hd[0] - sh[0], dy = hd[1] - sh[1], L = Math.hypot(dx, dy) || 1; let px = -dy / L, py = dx / L; if (py < 0) { px = -px; py = -py; }
      const el = [(sh[0] + hd[0]) / 2 + px * s * 0.05, (sh[1] + hd[1]) / 2 + py * s * 0.05];
      limb(c, sh, el, s * 0.034, s * 0.029, CH.krishna.skinSh); limb(c, el, hd, s * 0.028, s * 0.023, CH.krishna.skin);
      dab(c, el[0], el[1], s * 0.02, s * 0.013, Math.atan2(dy, dx), GOLD); dab(c, hd[0] - (hd[0] - el[0]) * 0.12, hd[1] - (hd[1] - el[1]) * 0.12, s * 0.017, s * 0.009, Math.atan2(dy, dx) + 1.4, GOLD);
      dab(c, hd[0], hd[1], s * 0.021, s * 0.024, 0, CH.krishna.skin);
      if (kk > 0.6) weapon(c, ITEMS[side * face][j], hd[0], hd[1] + s * 0.015, s * (kk - 0.6) / 0.4, t); } }
  const lg = o.laugh || 0;
  const f = fig(c, 'krishna', Object.assign({ aN: [0.16, -0.05], handN: 'palm', aF: [0.13, 0.06], handF: 'palm', gaze: [0.15, 0.02], smile: 0.45 + 0.5 * lg, mouth: 0.35 * lg, head: -0.05 * lg, brow: -0.1, eye: lg > 0.3 ? 0.55 : blink(t, 4.6) }, o.pose || {}), x, y, s, face, L_GOLD);
  peacockFeather(c, f.HC, s, t);
  godsPour(c, N, s, t, (o.gods || 0) * k, 22, f.HC);
  f.N2 = N; return f;
}
// Brahma ji, thumb-sized, standing on the forehead (on a small pink lotus), in his own light
function tinyBrahma(c, x, y, s, t, a) {
  over(c, a, o => { o.save(); o.globalCompositeOperation = 'lighter'; glow(o, x, y - s * 0.5, s * 0.7, '#ffd890', 0.5); o.restore();
    for (let i = 0; i < 7; i++) dab(o, x + (i - 3) * s * 0.05, y + s * 0.02 - Math.abs(i - 3) * s * 0.012, s * 0.05, s * 0.025, (i - 3) * 0.3, i % 2 ? '#f4a8c0' : '#fbd0dc');
    const f = fig(o, 'brahma', { aN: [0.15, -0.04], handN: 'palm', aF: [0.12, 0.08], handF: 'fist', smile: 0.45, eye: 0.9, gaze: [0.2, 0.1] }, x, y, s, 1, L_GOLD); brahmaHeads(o, f, CH.brahma, s, 1); }, 'brahma');
}
// Lord Rudra, thumb-sized, on the chest: ash-blue, the crescent and the matted locks, the trident beside him
function tinyRudra(c, x, y, s, t, a) {
  over(c, a, o => { o.save(); o.globalCompositeOperation = 'lighter'; glow(o, x, y - s * 0.5, s * 0.7, '#c8e0ff', 0.45); o.restore();
    const f = fig(o, 'shiva', { aN: [0.15, -0.04], handN: 'palm', aF: [0.16, 0.1], handF: 'fist', smile: 0.3, eye: 0.6, gaze: [0.2, 0.1] }, x, y, s, 1, L_GOLD); shivaMarks(o, f, s, 1, t);
    godItem(o, 'trishula', f.handF[0], f.handF[1], s * 0.9, t); }, 'rudra');
}
// the throne of the Kuru king (a gold-backed seat)
function throneSeat(c, x, y, s) {
  blob(c, [[x - s * 0.22, y], [x - s * 0.24, y - s * 0.9], [x, y - s * 1.08], [x + s * 0.24, y - s * 0.9], [x + s * 0.22, y]], '#8a5a1a', 1, 0.2);
  blob(c, [[x - s * 0.17, y - s * 0.3], [x - s * 0.18, y - s * 0.84], [x, y - s * 0.98], [x + s * 0.18, y - s * 0.84], [x + s * 0.17, y - s * 0.3]], '#b4201c', 1, 0.2);
  stroke(c, x - s * 0.22, y - s * 0.9, x + s * 0.22, y - s * 0.9, s * 0.02, GOLD); dab(c, x, y - s * 1.02, s * 0.05, s * 0.05, 0, GOLD);
  c.fillStyle = '#6a4416'; c.fillRect(x - s * 0.3, y - s * 0.32, s * 0.6, s * 0.08); stroke(c, x - s * 0.3, y - s * 0.32, x + s * 0.3, y - s * 0.32, s * 0.012, GOLD);
}
// a coil of rope in a hand (Duryodhana's plan to bind him, 5.128)
function rope(c, x, y, s) { for (let i = 0; i < 4; i++) { c.save(); c.strokeStyle = i % 2 ? '#c8a060' : '#a8803e'; c.lineWidth = s * 0.008; c.beginPath(); c.ellipse(x + i * s * 0.006, y + s * 0.05, s * 0.045, s * 0.07, 0.2, 0, TAU); c.stroke(); c.restore(); } line(c, [[x, y + s * 0.12], [x - s * 0.02, y + s * 0.2], [x + s * 0.01, y + s * 0.27]], s * 0.008, '#a8803e'); }
// background kings at the hall's sides (small, seated; they react: 0 = calm, 1 = eyes shut in fear, palms up; 2 = bowing)
function kingsRow(c, t, mood = 0, k = 1) {
  const R = [['king_g', 110, 1830, 470, 1], ['suitor', 245, 1860, 500, 1], ['king_b', 970, 1830, 470, -1], ['kaurava', 835, 1860, 500, -1]];   // faces below the band + caption zones (QA, Dec 18)
  R.forEach(([key, x, y, s, face], i) => {
    const fear = mood === 1 ? k : 0, bowk = mood === 2 ? k : 0;
    fig(c, key, Object.assign({ sit: 1, aN: [lerp(0.1, 0.24, fear), lerp(0.18, -0.12, fear)], handN: fear > 0.3 ? 'palm' : (bowk > 0.3 ? 'namaste' : 'relaxed'), aF: [0.1, lerp(0.2, 0.12, bowk)], handF: bowk > 0.3 ? 'namaste' : 'relaxed',
      eye: fear > 0.4 ? 0.02 : blink(t + i, 3.6 + i * 0.3), brow: 0.2 + 0.6 * fear, head: 0.12 * fear + 0.2 * bowk, lean: -0.08 * fear + 0.25 * bowk, gaze: [0.6, 0.05], smile: -0.25 * fear }), x, y, s, face);
  });
}

const SHOTS = {
  // 1 — hook (also the loop target): the cosmic form in the Kuru court, the kings at the sides. Card from frame 1.
  1(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.02, 1.07, p), x: 0, y: 20 - 20 * p }; post.ownCam = true;
    set(ctx, BG.court, cam, c => { kingsRow(c, t, 1, 1); cosmic(c, 540, 1890, 1080, 1, t, 1, { gods: 1 }); });
    post.ui = c => cards(c, sh, u, TL.short ? [-1, -1] : [0.15, 0.45]);
  },
  // 2 — what everyone believes: Kurukshetra, Arjuna on his knees before the cosmic form (the Gita, ch. 11)
  2(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.03, 1.07, p), x: -15 * p, y: 20 }; post.ownCam = true;
    set(ctx, BG.field, cam, c => {
      chariot(c, 250, 1520, 520, 1, '#8a5a2a', '#e6b450');
      cosmic(c, 740, 1760, 900, -1, t, 1, { gods: 0.8, pose: { gaze: [0.5, 0.15] } });
      fig(c, 'arjuna', Object.assign({}, ACT.namaste, { bow: 'F', bowAng: 0.15, head: -0.08, gaze: [0.7, -0.35], brow: 0.5, eye: 1.05, mouth: 0.2, smile: 0.1, lean: -0.04 }), 270, 1850, 960, 1, L_FIELD);
    });
  },
  // 3 — (a) before the war: Lord Krishna comes to the court as the envoy of peace; Dhritarashtra on the throne. (b) Duryodhana with Karna:
  //     a coil of rope, the plan to bind him (5.128)
  3(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), xf = ease(u, st[1] - 0.3, st[1] + 0.2); post.ownCam = true;
    if (xf < 1) { const k = Math.min(1, u / st[1]), cam = { z: lerp(1.02, 1.06, k), x: 10 * k, y: 20 };
      set(ctx, BG.court, cam, c => {
        throneSeat(c, 250, 1600, 560); fig(c, 'dhrita', { sit: 1, aN: [0.1, 0.16], aF: [0.1, 0.18], handN: 'relaxed', handF: 'relaxed', eye: 0.05, gaze: [0.3, 0], brow: 0.2, smile: 0 }, 250, 1600, 560, 1);
        kingsRow(c, t, 0);
        const wk = 1 - ease(u, 0, 1.6), kf = fig(c, 'krishna', Object.assign({}, ACT.namaste, { gaze: [0.6, 0.0], smile: 0.4, eye: blink(t, 4.2), lN: [0.1 * Math.sin(t * 5) * wk, 0.03], lF: [-0.1 * Math.sin(t * 5) * wk, 0.03] }), 720 + 60 * wk, 1840, 1050, -1, L_COURT);
        peacockFeather(c, kf.HC, 1050, t);
      }); }
    if (xf > 0) over(ctx, xf, o => { const k = Math.max(0, u - st[1]) / Math.max(1, sh.dur - st[1]), cam = { z: lerp(1.03, 1.08, k), x: -10 * k, y: 20 };
      set(o, BG.court, cam, c => {
        torch(c, 90, 900, t, 1, 0.8); torch(c, 990, 900, t, 2, 0.8);
        fig(c, 'karna', { aN: [0.13, 0.08], handN: 'relaxed', aF: [0.1, 0.22], gaze: [0.7, 0.05], brow: 0.5, smile: -0.1, head: 0.06, eye: blink(t + 1, 3.6) }, 330, 1870, 1000, 1);
        const d = fig(c, 'duryodhana', { mace: 0, aN: [0.2, 0.04], handN: 'fist', aF: [0.1, 0.2], gaze: [0.7, 0.0], brow: 0.85, smile: -0.35, mouth: 0.15, speak: u > st[1] + 0.2, eye: blink(t + 2, 3.9) }, 760, 1840, 1080, -1);
        rope(c, d.handN[0], d.handN[1], 1080);
      }); });
  },
  // 4 — 5.129.4-5 (band): (a) he laughs aloud and the gods pour out of him; (b) close: Brahma ji on his forehead, Lord Rudra on his chest
  4(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), xf = ease(u, st[1] - 0.3, st[1] + 0.2), lg = ease(u, 0.3, 0.9) * (1 - ease(u, 2.6, 3.4)), kgrow = ease(u, 1.6, 4.2);
    post.ownCam = true;
    if (xf < 1) { const cam = { z: lerp(1.02, 1.06, Math.min(1, u / st[1])), x: 0, y: 20 };
      set(ctx, BG.court, cam, c => { kingsRow(c, t, 1, ease(u, 2.0, 3.0)); cosmic(c, 540, 1960, 1120, 1, t, kgrow, { gods: ease(u, 2.2, 3.4), laugh: lg }); }); }
    if (xf > 0) over(ctx, xf, o => { const k = Math.max(0, u - st[1]) / Math.max(1, sh.dur - st[1]), cam = { z: lerp(1.02, 1.05, k), x: 0, y: 10 };
      set(o, BG.court, cam, c => {
        const S = 1500, f = cosmic(c, 560, 2110, S, 1, t, 1, { gods: 0.6, pose: { eye: blink(t, 4.6), smile: 0.5 } });
        const [hx, hy] = f.HC, N = f.N;
        tinyRudra(c, N[0] + S * 0.01, N[1] + S * 0.19, S * 0.16, t, ease(u, st[1] + 1.6, st[1] + 2.2));
        tinyBrahma(c, hx + S * 0.008, hy - S * 0.028, S * 0.13, t, ease(u, st[1] + 0.15, st[1] + 0.7));
      }); });
  },
  // 5 — 5.129.7 (band): from his right arm Arjuna himself comes forth, bow in hand, in a burst of light
  5(ctx, u, p, sh, t, post) {
    const em = ease(u, 1.5, 2.5), cam = { z: lerp(1.03, 1.07, p), x: -10 * p, y: 20 }; post.ownCam = true;
    set(ctx, BG.court, cam, c => {
      const S = 1250, f = cosmic(c, 700, 2080, S, -1, t, 1, { gods: 0.5, skip: -1, pose: { aN: [0.3, -0.05], handN: 'palm', gaze: [0.6, 0.05], smile: 0.5 } });
      const hx = f.handN[0], hy = f.handN[1];
      if (em > 0) { c.save(); c.globalCompositeOperation = 'lighter'; glow(c, hx - 60, hy, 360 * (0.4 + 0.6 * em), '#fff0c0', 0.5 * (1 - 0.5 * ease(u, 2.5, 3.5))); c.restore();
        over(c, em, o => { const a = fig(o, 'arjuna', Object.assign({}, ACT.namaste, { bow: 'F', bowAng: 0.1, gaze: [0.7, -0.15], smile: 0.35, eye: blink(t + 1, 3.8) }), 250, 1190, 600 * (0.85 + 0.15 * em), 1, L_GOLD); }, 'arjuna'); }
    });
  },
  // 6 — 5.129.13 (band): (a) the kings shut their eyes in fear and shield their faces from the light; (b) Guru Drona, Vidura and a sage
  //     look up at it: the gift of divine sight, a gold light in their eyes
  6(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), xf = ease(u, st[1] - 0.3, st[1] + 0.2), gift = ease(u, st[1] + 4.4, st[1] + 5.6); post.ownCam = true;
    const shine = c => { c.save(); c.globalCompositeOperation = 'lighter'; glow(c, 1160, 360, 900, '#ffd890', 0.45); glow(c, 1160, 360, 380, '#fff4d0', 0.4); c.restore(); };
    if (xf < 1) { const cam = { z: lerp(1.02, 1.05, Math.min(1, u / st[1])), x: 0, y: 20 };
      set(ctx, BG.court, cam, c => { shine(c);
        fig(c, 'king_g', Object.assign({}, ACT.shield, { aN: [0.24, -0.14], eye: 0.02, brow: 0.8, head: 0.12, lean: -0.1, smile: -0.3, gaze: [0.6, 0] }), 760, 1700, 820, 1);
        fig(c, 'duryodhana', Object.assign({}, ACT.shield, { mace: 0, aN: [0.24, -0.15], aF: [0.18, -0.05], handF: 'palm', eye: 0.02, brow: 0.85, head: 0.14, lean: -0.12, smile: -0.35, gaze: [0.6, 0] }), 330, 1860, 1000, 1);
      }); }
    if (xf > 0) over(ctx, xf, o => { const k = Math.max(0, u - st[1]) / Math.max(1, sh.dur - st[1]), cam = { z: lerp(1.02, 1.07, k), x: -10 * k, y: 20 };
      set(o, BG.court, cam, c => { shine(c);
        const look = { gaze: [0.55, -0.45], head: -0.08, brow: 0.45, mouth: 0.25, smile: 0.15 + 0.25 * gift };
        const r = fig(c, 'rishi', Object.assign({}, look, { aN: [0.13, 0.08], aF: [0.12, 0.1], handN: 'namaste', handF: 'namaste', eye: 1.05 }), 820, 1640, 720, 1);
        const v = fig(c, 'vidura', Object.assign({}, look, { aN: [0.22, -0.1], handN: 'palm', eye: 1.05 }), 590, 1760, 880, 1);
        const d = fig(c, 'drona', Object.assign({}, look, { bow: 'F', bowAng: 0.1, aN: [0.2, -0.06], handN: 'palm', eye: 1.05 }), 270, 1900, 1000, 1);
        if (gift > 0) { c.save(); c.globalCompositeOperation = 'lighter';
          [[r, 760], [v, 880], [d, 1000]].forEach(([f, s]) => { const ex = f.HC[0] + s * 0.035, ey = f.HC[1] - s * 0.004;
            const g = c.createLinearGradient(1160, 360, ex, ey); g.addColorStop(0, rgba('#fff2c8', 0)); g.addColorStop(1, rgba('#ffe6a0', 0.32 * gift));
            c.fillStyle = g; c.beginPath(); c.moveTo(1160, 330); c.lineTo(ex, ey - s * 0.012); c.lineTo(ex, ey + s * 0.012); c.lineTo(1160, 390); c.closePath(); c.fill();
            glow(c, ex, ey, s * 0.05, '#ffe6a0', 0.55 * gift); });
          c.restore(); }
      }); });
  },
  // 7 — the payoff: the court again, the form in full, the kings bowing, petals falling (the loop's end frames dissolve into shot 1)
  7(ctx, u, p, sh, t, post) {
    const cam = { z: lerp(1.08, 1.02, ease(p, 0, 1)), x: 0, y: 20 - 20 * p }; post.ownCam = true;
    set(ctx, BG.court, cam, c => { kingsRow(c, t, 2, ease(u, 0.3, 1.4)); cosmic(c, 540, 1890, 1080, 1, t, 1, { gods: 1 }); petals(c, t, 17, 22, 0.9 * ease(u, 0.4, 1.4)); });
  },
  8(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
