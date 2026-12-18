// ===== Untold Puranas: this series' cast (on top of engine/art/rigs.js) =====
// Major characters' looks are chosen by the owner (series.json → character_looks); options stay here until picked.
// P01 audition (Shiva Purana, Vidyeshvara 6–8): Shiva (the pillar of fire, then in form), Vishnu (boar form in the story; here his own form), Brahma (four heads, swan).
Object.assign(CH, {
  shiva_a:  { kind: 'man', skin: '#8aa0b8', skinSh: '#5a6e88', cloth: '#d8a050', clothSh: '#9a6a2a', sash: '#3a3a44', hair: '#1a1622' },   // A: ash-blue skin, tiger-skin (ochre) wrap
  shiva_b:  { kind: 'man', skin: '#e6e2e0', skinSh: '#a8a0aa', cloth: '#d8a050', clothSh: '#9a6a2a', sash: '#3a3a44', hair: '#1a1622' },   // B: camphor-white (karpura-gaura), tiger-skin
  shiva_c:  { kind: 'man', skin: '#5a6a8a', skinSh: '#36405a', cloth: '#d86a2a', clothSh: '#9a4418', sash: '#e6dcc4', hair: '#1a1622' },   // C: deep blue-grey, saffron wrap
  vishnu_a: { kind: 'man', god: true, skin: '#3a5a9a', skinSh: '#223a6a', cloth: '#e6b02a', clothSh: '#a0741a', sash: '#c41e3a', hair: '#0a0a14' },   // A: blue, yellow silk, red sash, 4 arms
  vishnu_b: { kind: 'man', god: true, skin: '#2a3a6a', skinSh: '#18224a', cloth: '#f0c84a', clothSh: '#b08a2a', sash: '#efe2c4', hair: '#0a0a14' },   // B: deep indigo, gold-yellow, ivory sash
  vishnu_c: { kind: 'man', god: true, skin: '#5a7ab0', skinSh: '#36507a', cloth: '#e6b02a', clothSh: '#a0741a', sash: '#2a8a6a', hair: '#0a0a14' },   // C: sky blue, yellow, green sash
  brahma_a: { kind: 'man', god: true, sage: true, skin: '#d89a5a', skinSh: '#9a6a3a', cloth: '#c0301c', clothSh: '#7a1a10', sash: '#f0c850', hair: '#ece6dc' },   // A: golden-red skin, red robe, white beard
  brahma_b: { kind: 'man', god: true, sage: true, skin: '#e0b080', skinSh: '#a07a5a', cloth: '#efe2c4', clothSh: '#b0a088', sash: '#d8a12c', hair: '#ece6dc' },   // B: fair gold, ivory robe, white beard
  brahma_c: { kind: 'man', god: true, sage: true, skin: '#c87a4a', skinSh: '#8a4e30', cloth: '#d88a1e', clothSh: '#9a5a14', sash: '#9a1e2a', hair: '#ece6dc' },   // C: copper skin, saffron robe, white beard
});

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
// a divine halo (prabha) behind the head
function divineHalo(c, HC, s, col = '#ffd060', t = 0, a = 1) {
  const [x, y] = HC; c.save(); c.globalAlpha = a;
  glow(c, x, y, s * 0.3, col, 0.4);
  for (let i = 0; i < 36; i++) { const ang = i / 36 * TAU + t * 0.08; stroke(c, x + Math.cos(ang) * s * 0.105, y + Math.sin(ang) * s * 0.105, x + Math.cos(ang) * s * (i % 2 ? 0.15 : 0.18), y + Math.sin(ang) * s * (i % 2 ? 0.15 : 0.18), s * 0.005, col, 0.55); }
  c.globalAlpha = a; c.strokeStyle = col; c.lineWidth = s * 0.009; c.beginPath(); c.arc(x, y, s * 0.1, 0, TAU); c.stroke();
  c.lineWidth = s * 0.004; c.globalAlpha = a * 0.6; c.beginPath(); c.arc(x, y, s * 0.088, 0, TAU); c.stroke(); c.restore();
}
// a four-armed god: the two back arms bend out from behind the shoulders and hold items[0] (near side) and items[1] (far side) at shoulder height;
// the front hand gives the blessing (abhaya) at the chest. opts: { t, items, halo, haloCol, pose, front }
function drawFourArmed(c, key, x, y, s, face, light, opts = {}) {
  const ch = CH[key], t = opts.t || 0, items = opts.items || ['chakra', 'conch'];
  const N = [x + face * s * 0.005, y - s * 0.775];
  if (opts.halo !== false) divineHalo(c, [x + face * s * 0.01, y - s * 0.9], s, opts.haloCol || '#ffd060', t);
  for (let i = 0; i < 2; i++) {
    const side = i ? -1 : 1, sw = Math.sin(t * 1.2 + i * 2) * s * 0.004;
    const sh = [N[0] + side * s * 0.045, N[1] + s * 0.04], el = [N[0] + side * s * 0.15, N[1] + s * 0.1], hd = [N[0] + side * s * 0.19, N[1] - s * 0.05 + sw];
    limb(c, sh, el, s * 0.036, s * 0.03, ch.skinSh); limb(c, el, hd, s * 0.03, s * 0.024, ch.skinSh);
    dab(c, el[0], el[1] - s * 0.01, s * 0.02, s * 0.012, side * 0.6, GOLD);
    dab(c, hd[0], hd[1] + s * 0.028, s * 0.018, s * 0.008, 0, GOLD);
    dab(c, hd[0], hd[1], s * 0.022, s * 0.026, 0, ch.skinSh);
    godItem(c, items[i], hd[0], hd[1] + s * 0.02, s, t);
  }
  const f = drawFigure(c, ch, P(Object.assign({ eye: 1, smile: 0.35, gaze: [0.15, 0], handN: 'palm', aN: [0.13, 0.07] }, opts.pose || {})), { x, y, s, face }, light);
  if (opts.front) godItem(c, opts.front, f.handF[0], f.handF[1], s * 0.8, t);
  return f;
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
// Vishnu's ornaments: a tall kirita crown, the Kaustubha gem, the vanamala (forest garland) down to the knees
function vishnuMarks(c, f, s, face = 1) {
  const [hx, hy] = f.HC, nx = f.N[0], ny = f.N[1];
  c.save(); c.beginPath(); c.moveTo(hx - s * 0.04, hy - s * 0.07); c.lineTo(hx - s * 0.034, hy - s * 0.15); c.lineTo(hx, hy - s * 0.19); c.lineTo(hx + s * 0.034, hy - s * 0.15); c.lineTo(hx + s * 0.04, hy - s * 0.07); c.closePath();
  const g = c.createLinearGradient(hx, hy - s * 0.19, hx, hy - s * 0.07); g.addColorStop(0, '#fff0a0'); g.addColorStop(1, '#c8902a'); c.fillStyle = g; c.fill(); c.restore();
  dab(c, hx, hy - s * 0.12, s * 0.012, s * 0.014, 0, '#c41e3a'); dab(c, hx, hy - s * 0.175, s * 0.008, s * 0.01, 0, '#2a8a6a');
  for (let k = 0; k < 18; k++) { const u = k / 17, px = nx + face * s * (0.03 - 0.06 * u) + Math.sin(u * Math.PI) * s * 0.06 * face, py = ny + s * 0.01 + u * s * 0.48; dab(c, px, py, s * 0.011, s * 0.011, 0, k % 3 ? '#3a8a4a' : (k % 2 ? '#f4c840' : '#e84a6a')); }
  dab(c, nx + face * s * 0.015, ny + s * 0.07, s * 0.014, s * 0.016, 0, '#3a6ae0'); glow(c, nx + face * s * 0.015, ny + s * 0.07, s * 0.04, '#8ab0ff', 0.5);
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

// ======================= front-facing seated deity (owner, Dec 5 2026: "in their own worlds, seated", "bigger, closer faces", "front-facing, temple-style") =======================
// drawMurti(c, o): cx = centre x, y = top of the head, U = face height (px). o: { ch (CH colours), head: 'shiva'|'vishnu'|'brahma', items: [upperL, upperR],
//   lowerR: 'abhaya', lowerL: item or 'varada', eyes: 0..1 open, t, tilak: 'tripundra'|'urdhva'|null, garland, faces3 }
function _ell(c, x, y, rx, ry, col, a = 1) { dab(c, x, y, rx, ry, 0, col, a); }
function _grad(c, x0, y0, x1, y1, stops) { const g = c.createLinearGradient(x0, y0, x1, y1); stops.forEach(([o, col]) => g.addColorStop(o, col)); return g; }
function _rgrad(c, x, y, r, stops) { const g = c.createRadialGradient(x, y, 0, x, y, r); stops.forEach(([o, col]) => g.addColorStop(o, col)); return g; }
function _shape(c, pts, fill) { c.beginPath(); curve(c, pts, true, 0.5); c.fillStyle = fill; c.fill(); }
function murtiFace(c, cx, fy, U, o) {
  const ch = o.ch, eo = o.eyes == null ? 1 : o.eyes;
  // ears + kundala
  for (const d of [-1, 1]) { _ell(c, cx + d * U * 0.44, fy + U * 0.02, U * 0.07, U * 0.13, ch.skinSh); glow(c, cx + d * U * 0.45, fy + U * 0.2, U * 0.12, '#ffe080', 0.5);
    _ell(c, cx + d * U * 0.45, fy + U * 0.2, U * 0.06, U * 0.07, GOLD); _ell(c, cx + d * U * 0.45, fy + U * 0.2, U * 0.025, U * 0.03, '#c41e3a'); }
  // face with soft shading
  c.save(); c.beginPath(); c.ellipse(cx, fy, U * 0.42, U * 0.54, 0, 0, TAU); c.fillStyle = _rgrad(c, cx - U * 0.08, fy - U * 0.12, U * 0.7, [[0, ch.skinHi || ch.skin], [0.55, ch.skin], [1, ch.skinSh]]); c.fill(); c.restore();
  // brows, eyes (almond, kohl), nose, lips
  for (const d of [-1, 1]) {
    const ex = cx + d * U * 0.17, ey = fy - U * 0.04;
    line(c, [[ex - U * 0.13, ey - U * 0.075], [ex, ey - U * 0.115], [ex + U * 0.13, ey - U * 0.075]], U * 0.022, '#1a1218');
    c.save(); c.beginPath(); c.moveTo(ex - U * 0.12, ey); c.quadraticCurveTo(ex, ey - U * 0.075 * eo - U * 0.01, ex + U * 0.12, ey); c.quadraticCurveTo(ex, ey + U * 0.05 * eo + U * 0.005, ex - U * 0.12, ey); c.closePath();
    c.fillStyle = '#fbf6ee'; c.fill(); c.clip(); _ell(c, ex, ey + U * 0.005, U * 0.045, U * 0.05, '#2a1a14'); _ell(c, ex + U * 0.012, ey - U * 0.01, U * 0.012, U * 0.012, '#ffffff', 0.9); c.restore();
    line(c, [[ex - U * 0.13, ey + U * 0.005], [ex, ey - U * 0.075 * eo - U * 0.012], [ex + U * 0.14 * d * d, ey - U * 0.01]], U * 0.022, '#140c10');   // upper lid + kohl
    stroke(c, ex + d * U * 0.12, ey - U * 0.005, ex + d * U * 0.17, ey - U * 0.03, U * 0.016, '#140c10');                                        // wing
  }
  line(c, [[cx + U * 0.02, fy - U * 0.02], [cx + U * 0.04, fy + U * 0.14], [cx - U * 0.02, fy + U * 0.17]], U * 0.018, ch.skinSh, 0.8);   // nose
  _ell(c, cx - U * 0.03, fy + U * 0.17, U * 0.025, U * 0.012, ch.skinSh, 0.6); _ell(c, cx + U * 0.05, fy + U * 0.17, U * 0.025, U * 0.012, ch.skinSh, 0.6);
  const ly = fy + U * 0.29;
  _shape(c, [[cx - U * 0.12, ly], [cx - U * 0.05, ly - U * 0.035], [cx, ly - U * 0.02], [cx + U * 0.05, ly - U * 0.035], [cx + U * 0.12, ly], [cx, ly + U * 0.05]], o.lip || '#b0303a');
  line(c, [[cx - U * 0.11, ly], [cx, ly + U * 0.012], [cx + U * 0.11, ly]], U * 0.01, '#5a1418', 0.8);
  stroke(c, cx - U * 0.13, ly - U * 0.01, cx - U * 0.1, ly + U * 0.005, U * 0.008, ch.skinSh, 0.6); stroke(c, cx + U * 0.13, ly - U * 0.01, cx + U * 0.1, ly + U * 0.005, U * 0.008, ch.skinSh, 0.6);   // smile corners
  // tilak
  if (o.tilak === 'tripundra') { for (let k = 0; k < 3; k++) stroke(c, cx - U * 0.24, fy - U * (0.25 - k * 0.045), cx + U * 0.24, fy - U * (0.25 - k * 0.045), U * 0.022, '#f6f2ea', 0.95, -0.06);
    c.save(); c.beginPath(); c.ellipse(cx, fy - U * 0.2, U * 0.03, U * 0.055, 0, 0, TAU); c.fillStyle = '#c41e1e'; c.fill(); c.restore(); _ell(c, cx, fy - U * 0.2, U * 0.012, U * 0.03, '#ffd0a0'); }
  else if (o.tilak === 'urdhva') { line(c, [[cx - U * 0.07, fy - U * 0.1], [cx - U * 0.09, fy - U * 0.38]], U * 0.025, '#f6f2ea'); line(c, [[cx + U * 0.07, fy - U * 0.1], [cx + U * 0.09, fy - U * 0.38]], U * 0.025, '#f6f2ea');
    stroke(c, cx, fy - U * 0.12, cx, fy - U * 0.36, U * 0.025, '#d82a1a'); }
  else _ell(c, cx, fy - U * 0.2, U * 0.025, U * 0.025, '#c41e1e');
}
function murtiHead(c, cx, y, U, o) {
  const fy = y + U * 0.62, ch = o.ch;
  // hair mass behind
  _ell(c, cx, fy - U * 0.05, U * 0.5, U * 0.6, ch.hair);
  if (o.head === 'shiva') {
    for (let i = -5; i <= 5; i++) line(c, [[cx + i * U * 0.05, fy - U * 0.4], [cx + i * U * 0.12, fy + U * 0.3], [cx + i * U * 0.16, fy + U * 1.0 + Math.abs(i) * U * 0.04]], U * 0.07, i % 2 ? ch.hair : '#2a2232');   // locks over the shoulders
    for (let k = 0; k < 4; k++) _ell(c, cx, y - U * (0.05 + k * 0.17), U * (0.3 - k * 0.04), U * 0.13, k % 2 ? '#221c2c' : ch.hair);   // stacked jata
    stroke(c, cx - U * 0.28, y + U * 0.02, cx + U * 0.28, y + U * 0.02, U * 0.04, '#7a3a1e');   // rudraksha band
    for (let k = -3; k <= 3; k++) _ell(c, cx + k * U * 0.08, y + U * 0.02, U * 0.025, U * 0.025, '#8a3a1a');
    c.save(); c.strokeStyle = '#fbf6e4'; c.lineWidth = U * 0.06; c.lineCap = 'round'; c.beginPath(); c.arc(cx + U * 0.22, y - U * 0.3, U * 0.16, Math.PI * 0.85, Math.PI * 1.75); c.stroke(); c.restore();   // crescent
    glow(c, cx + U * 0.22, y - U * 0.32, U * 0.35, '#f6f2e0', 0.5);
    for (let i = 0; i < 6; i++) line(c, [[cx - U * 0.05, y - U * 0.65], [cx - U * (0.05 + (i - 2.5) * 0.06), y - U * (0.9 + 0.05 * Math.sin((o.t || 0) * 3 + i))], [cx - U * (0.05 + (i - 2.5) * 0.12), y - U * 1.05]], U * 0.018, '#bfe6ff', 0.7);   // Ganga
  } else if (o.head === 'vishnu' || o.head === 'brahma') {
    // kirita: tall jewelled crown
    const top = y - U * (o.head === 'vishnu' ? 0.95 : 0.7), bw = U * 0.46;
    c.save(); c.beginPath(); c.moveTo(cx - bw, y + U * 0.18); c.lineTo(cx - bw * 0.78, top + U * 0.3); c.quadraticCurveTo(cx, top - U * 0.12, cx + bw * 0.78, top + U * 0.3); c.lineTo(cx + bw, y + U * 0.18); c.closePath();
    c.fillStyle = _grad(c, cx - bw, 0, cx + bw, 0, [[0, '#b07a2a'], [0.35, '#ffe9a0'], [0.6, '#f0c060'], [1, '#9a6a1c']]); c.fill();
    c.lineWidth = U * 0.015; c.strokeStyle = '#7a4e0e'; c.stroke(); c.restore();
    for (let r = 0; r < 4; r++) stroke(c, cx - bw * (0.95 - r * 0.05), y + U * (0.1 - r * 0.24), cx + bw * (0.95 - r * 0.05), y + U * (0.1 - r * 0.24), U * 0.012, '#9a6a14', 0.7);
    _ell(c, cx, y - U * 0.1, U * 0.07, U * 0.08, '#c41e3a'); _ell(c, cx - U * 0.22, y - U * 0.02, U * 0.04, U * 0.045, '#2a8a6a'); _ell(c, cx + U * 0.22, y - U * 0.02, U * 0.04, U * 0.045, '#2a8a6a');
    _ell(c, cx, top + U * 0.05, U * 0.05, U * 0.06, '#3a6ae0');
    if (o.head === 'brahma') { for (const d of [-1, 1]) { const sx = cx + d * U * 0.62;   // two of the other three faces, turned to the sides
      _ell(c, sx, fy + U * 0.05, U * 0.3, U * 0.45, ch.skinSh); _ell(c, sx + d * U * 0.06, fy + U * 0.05, U * 0.24, U * 0.42, ch.skin);
      _ell(c, sx + d * U * 0.06, fy + U * 0.35, U * 0.22, U * 0.32, ch.beard || '#ece6dc');
      line(c, [[sx + d * U * 0.0, fy - U * 0.05], [sx + d * U * 0.14, fy - U * 0.07]], U * 0.025, '#140c10');
      c.save(); c.beginPath(); c.moveTo(sx - U * 0.24, fy - U * 0.25); c.lineTo(sx - U * 0.17, fy - U * 0.6); c.quadraticCurveTo(sx, fy - U * 0.72, sx + U * 0.17, fy - U * 0.6); c.lineTo(sx + U * 0.24, fy - U * 0.25); c.closePath();
      c.fillStyle = _grad(c, sx - U * 0.24, 0, sx + U * 0.24, 0, [[0, '#b07a2a'], [0.5, '#ffe9a0'], [1, '#9a6a1c']]); c.fill(); c.restore(); } }
  }
  murtiFace(c, cx, fy, U, o);
  if (o.head === 'brahma') { // white beard + moustache
    _shape(c, [[cx - U * 0.38, fy + U * 0.1], [cx - U * 0.3, fy + U * 0.55], [cx - U * 0.12, fy + U * 0.95], [cx, fy + U * 1.05], [cx + U * 0.12, fy + U * 0.95], [cx + U * 0.3, fy + U * 0.55], [cx + U * 0.38, fy + U * 0.1], [cx + U * 0.2, fy + U * 0.36], [cx, fy + U * 0.38], [cx - U * 0.2, fy + U * 0.36]], ch.beard || '#ece6dc');
    for (let k = -3; k <= 3; k++) line(c, [[cx + k * U * 0.06, fy + U * 0.45], [cx + k * U * 0.05, fy + U * 0.85]], U * 0.008, '#c8c0b4', 0.7);
    _shape(c, [[cx - U * 0.2, fy + U * 0.27], [cx, fy + U * 0.22], [cx + U * 0.2, fy + U * 0.27], [cx, fy + U * 0.3]], ch.beard || '#ece6dc');
  }
  return fy;
}
// seated torso, four arms, crossed legs; returns key points
function drawMurti(c, o) {
  const { cx, y, U } = o, ch = o.ch, t = o.t || 0;
  const neckY = y + U * 1.18, shY = y + U * 1.45, sw = U * 0.95, waistY = y + U * 2.75, lapY = y + U * 3.05;
  // back arms (behind the body): from behind the shoulders, up and out, items above the shoulders
  const backHands = [];
  for (const d of [-1, 1]) {
    const s0 = [cx + d * sw * 0.8, shY + U * 0.25], e = [cx + d * sw * 1.55, shY + U * 0.35], h = [cx + d * sw * 1.6, shY - U * 0.45 + Math.sin(t * 1.2 + d) * U * 0.02];
    limb(c, s0, e, U * 0.24, U * 0.2, ch.skinSh); limb(c, e, h, U * 0.2, U * 0.15, ch.skinSh);
    _ell(c, e[0], e[1] - U * 0.05, U * 0.13, U * 0.07, GOLD); _ell(c, h[0], h[1] + U * 0.2, U * 0.12, U * 0.05, GOLD);
    _ell(c, h[0], h[1], U * 0.13, U * 0.15, ch.skinSh); backHands.push(h);
  }
  // seated legs (padmasana): a broad lap of cloth with the crossed shins and feet
  const lapW = U * 1.75;
  _shape(c, [[cx - lapW, lapY + U * 0.35], [cx - lapW * 0.9, lapY - U * 0.15], [cx - U * 0.6, waistY], [cx + U * 0.6, waistY], [cx + lapW * 0.9, lapY - U * 0.15], [cx + lapW, lapY + U * 0.35], [cx + lapW * 0.6, lapY + U * 0.7], [cx - lapW * 0.6, lapY + U * 0.7]],
    _grad(c, cx - lapW, 0, cx + lapW, 0, [[0, ch.clothSh], [0.5, ch.cloth], [1, ch.clothSh]]));
  for (let k = -3; k <= 3; k++) line(c, [[cx + k * U * 0.18, waistY + U * 0.1], [cx + k * U * 0.32, lapY + U * 0.55]], U * 0.02, ch.clothSh, 0.6);
  if (o.tigerskin) for (let k = 0; k < 9; k++) { const px = cx - lapW * 0.8 + k * lapW * 0.2; line(c, [[px, lapY - U * 0.05], [px + U * 0.06, lapY + U * 0.2], [px - U * 0.02, lapY + U * 0.4]], U * 0.04, '#3a2414', 0.8); }
  for (const d of [-1, 1]) { _ell(c, cx + d * U * 0.55, lapY + U * 0.32, U * 0.3, U * 0.12, ch.skin); _ell(c, cx + d * U * 0.75, lapY + U * 0.3, U * 0.1, U * 0.06, '#d86a6a', 0.5); }   // feet, soles up
  stroke(c, cx - lapW * 0.95, waistY + U * 0.05, cx + lapW * 0.95, waistY + U * 0.05, U * 0.12, ch.sash, 1, -0.08);   // waist sash
  // torso
  _shape(c, [[cx - sw, shY], [cx - sw * 0.95, shY + U * 0.5], [cx - U * 0.62, waistY], [cx + U * 0.62, waistY], [cx + sw * 0.95, shY + U * 0.5], [cx + sw, shY], [cx + U * 0.25, neckY], [cx - U * 0.25, neckY]],
    _grad(c, cx - sw, 0, cx + sw, 0, [[0, ch.skinSh], [0.3, ch.skin], [0.55, ch.skinHi || ch.skin], [1, ch.skinSh]]));
  line(c, [[cx - U * 0.3, shY + U * 0.55], [cx - U * 0.05, shY + U * 0.62]], U * 0.02, ch.skinSh, 0.5); line(c, [[cx + U * 0.3, shY + U * 0.55], [cx + U * 0.05, shY + U * 0.62]], U * 0.02, ch.skinSh, 0.5);
  _ell(c, cx, waistY - U * 0.35, U * 0.04, U * 0.05, ch.skinSh, 0.7);   // navel
  line(c, [[cx - sw * 0.75, shY + U * 0.05], [cx - U * 0.1, shY + U * 0.8], [cx + U * 0.5, waistY - U * 0.05]], U * 0.025, '#f6f0dc', 0.9);   // sacred thread
  // neck
  _shape(c, [[cx - U * 0.2, neckY - U * 0.3], [cx + U * 0.2, neckY - U * 0.3], [cx + U * 0.25, neckY + U * 0.05], [cx - U * 0.25, neckY + U * 0.05]], ch.skinSh);
  // ornaments
  if (o.ornaments !== false) for (let k = 0; k < 3; k++) { c.save(); c.strokeStyle = k === 1 ? '#c41e3a' : GOLD; c.lineWidth = U * 0.045; c.beginPath(); c.ellipse(cx, neckY - U * 0.05, U * (0.38 + k * 0.12), U * (0.3 + k * 0.2), 0, 0.15 * Math.PI, 0.85 * Math.PI); c.stroke(); c.restore(); }
  // front arms: right (viewer's left) abhaya raised; left on the lap
  const sR = [cx - sw * 0.9, shY + U * 0.15], eR = [cx - sw * 1.2, shY + U * 0.95], hR = [cx - sw * 0.9, shY + U * 0.5];
  const sL = [cx + sw * 0.9, shY + U * 0.15], eL = [cx + sw * 1.18, shY + U * 1.0], hL = [cx + sw * 0.95, lapY - U * 0.05];
  for (const [s0, e, h] of [[sR, eR, hR], [sL, eL, hL]]) { limb(c, s0, e, U * 0.27, U * 0.22, ch.skin); limb(c, e, h, U * 0.22, U * 0.17, ch.skin);
    _ell(c, s0[0] + (e[0] - s0[0]) * 0.35, s0[1] + (e[1] - s0[1]) * 0.35, U * 0.16, U * 0.07, GOLD); _ell(c, h[0] + (e[0] - h[0]) * 0.18, h[1] + (e[1] - h[1]) * 0.18, U * 0.13, U * 0.06, GOLD); }
  // abhaya palm (facing the viewer), fingers up
  c.save(); c.translate(hR[0], hR[1] - U * 0.1); _shape(c, [[-U * 0.13, U * 0.1], [-U * 0.15, -U * 0.1], [-U * 0.1, -U * 0.32], [0, -U * 0.36], [U * 0.1, -U * 0.32], [U * 0.15, -U * 0.1], [U * 0.13, U * 0.1], [0, U * 0.16]], ch.skin);
  for (let k = -1; k <= 1; k++) stroke(c, k * U * 0.06, -U * 0.1, k * U * 0.06, -U * 0.3, U * 0.012, ch.skinSh, 0.6); _ell(c, 0, 0, U * 0.04, U * 0.04, '#d82a2a', 0.7); c.restore();
  _ell(c, hL[0], hL[1], U * 0.15, U * 0.12, ch.skin);   // lap hand
  if (o.lowerL) godItem(c, o.lowerL, hL[0], hL[1] - U * 0.02, U * 3.2, t);
  (o.items || []).forEach((it, i) => it && godItem(c, it, backHands[i][0], backHands[i][1] + U * 0.12, U * 3.6, t));
  if (o.garland) for (let k = 0; k < 26; k++) { const u = k / 25, a = Math.PI * (0.08 + 0.84 * u); _ell(c, cx + Math.cos(a) * U * 0.75, neckY + Math.sin(a) * U * 2.0, U * 0.07, U * 0.07, k % 3 ? '#3a8a4a' : (k % 2 ? '#f4c840' : '#e84a6a')); }
  if (o.kaustubha) { glow(c, cx, shY + U * 0.45, U * 0.3, '#8ab0ff', 0.6); _ell(c, cx, shY + U * 0.45, U * 0.09, U * 0.1, '#3a6ae0'); }
  if (o.serpent) { line(c, [[cx - U * 0.45, neckY - U * 0.05], [cx - U * 0.3, neckY + U * 0.25], [cx + U * 0.3, neckY + U * 0.25], [cx + U * 0.45, neckY - U * 0.05], [cx + U * 0.5, neckY - U * 0.4]], U * 0.09, '#3a7a4a');
    c.save(); c.translate(cx + U * 0.52, neckY - U * 0.5); _shape(c, [[-U * 0.12, U * 0.05], [-U * 0.14, -U * 0.1], [0, -U * 0.18], [U * 0.14, -U * 0.1], [U * 0.12, U * 0.05], [0, U * 0.1]], '#3a7a4a'); _ell(c, -U * 0.04, -U * 0.05, U * 0.015, U * 0.015, '#f0e040'); _ell(c, U * 0.04, -U * 0.05, U * 0.015, U * 0.015, '#f0e040'); c.restore(); }
  if (o.mala) for (let k = 0; k < 24; k++) { const a = Math.PI * (0.1 + 0.8 * k / 23); _ell(c, cx + Math.cos(a) * U * 0.62, neckY + Math.sin(a) * U * 1.25, U * 0.045, U * 0.045, '#7a2a14'); }
  murtiHead(c, cx, y, U, o);
  return { hR, hL, backHands, lapY };
}

// ---- their worlds ----
function sceneKailasa(c, t) {
  c.fillStyle = _grad(c, 0, 0, 0, H, [[0, '#0a1030'], [0.55, '#2a3a6a'], [1, '#6a7aa8']]); c.fillRect(-M, -M, W + 2 * M, H + 2 * M);
  const r = rng(11); for (let i = 0; i < 160; i++) _ell(c, r() * W, r() * H * 0.5, 1.5, 1.5, '#ffffff', 0.3 + 0.5 * r());
  glow(c, 820, 330, 260, '#f6f2e0', 0.35); _ell(c, 820, 330, 70, 70, '#f6f2e0');
  _shape(c, [[-100, 1400], [200, 760], [420, 560], [540, 430], [660, 560], [900, 780], [1180, 1400]], _grad(c, 0, 430, 0, 1400, [[0, '#f4f6ff'], [0.5, '#b8c4e0'], [1, '#6a78a0']]));
  _shape(c, [[540, 430], [600, 600], [560, 820], [700, 1100], [460, 1100], [520, 700]], '#8a96c0', );
  _shape(c, [[-200, 1500], [300, 1250], [800, 1280], [1300, 1500], [1300, 2100], [-200, 2100]], _grad(c, 0, 1250, 0, 2000, [[0, '#dfe6f6'], [1, '#8a96b8']]));
}
function kailasaSeat(c, cx, y, U) { _shape(c, [[cx - U * 2.6, y + U * 4.4], [cx - U * 2.3, y + U * 3.5], [cx - U * 1.2, y + U * 3.25], [cx + U * 1.3, y + U * 3.25], [cx + U * 2.4, y + U * 3.55], [cx + U * 2.7, y + U * 4.5], [cx, y + U * 4.8]], _grad(c, 0, y + U * 3.2, 0, y + U * 4.8, [[0, '#9aa4c4'], [1, '#4a5478']]));
  _shape(c, [[cx - U * 2.4, y + U * 3.55], [cx - U * 1.5, y + U * 3.3], [cx + U * 1.5, y + U * 3.3], [cx + U * 2.4, y + U * 3.55], [cx, y + U * 3.7]], '#eef2fc'); }
function sceneMilkOcean(c, t) {
  c.fillStyle = _grad(c, 0, 0, 0, H, [[0, '#2a3a7a'], [0.5, '#7a8ac8'], [1, '#e8e4f0']]); c.fillRect(-M, -M, W + 2 * M, H + 2 * M);
  glow(c, 540, 700, 700, '#fff4d0', 0.35);
  for (let k = 0; k < 9; k++) { const yy = 1350 + k * 70; line(c, Array.from({ length: 12 }, (_, i) => [i * 110 - 60, yy + Math.sin(i * 1.3 + t * 1.5 + k) * 12]), 26, k % 2 ? '#fbf8ee' : '#e6e2f0', 0.9); }
}
function sceneLotus(c, t) {
  c.fillStyle = _grad(c, 0, 0, 0, H, [[0, '#3a2a6a'], [0.45, '#d87a5a'], [0.7, '#f4c070'], [1, '#2a6a7a']]); c.fillRect(-M, -M, W + 2 * M, H + 2 * M);
  glow(c, 540, 1150, 600, '#ffe0a0', 0.5);
  for (let k = 0; k < 7; k++) line(c, Array.from({ length: 12 }, (_, i) => [i * 110 - 60, 1500 + k * 60 + Math.sin(i + t + k) * 8]), 14, '#4a9aa8', 0.6);
}
// Shesha: coils as the seat, a hood canopy behind the god
function sheshaHoods(c, cx, y, U, t) {
  for (let i = -3; i <= 3; i++) { const a = -Math.PI / 2 + i * 0.32, hx = cx + Math.cos(a) * U * 1.6, hy = y + U * 1.1 + Math.sin(a) * U * 1.6;
    limb(c, [cx + i * U * 0.1, y + U * 2.6], [hx, hy + U * 0.3], U * 0.3, U * 0.25, '#2a6a6a');
    _shape(c, [[hx - U * 0.32, hy + U * 0.25], [hx - U * 0.36, hy - U * 0.15], [hx, hy - U * 0.4], [hx + U * 0.36, hy - U * 0.15], [hx + U * 0.32, hy + U * 0.25], [hx, hy + U * 0.38]], _grad(c, hx - U * 0.36, 0, hx + U * 0.36, 0, [[0, '#1a4a4a'], [0.5, '#3a8a7a'], [1, '#1a4a4a']]));
    _ell(c, hx, hy - U * 0.02, U * 0.12, U * 0.16, '#e8d090', 0.8); _ell(c, hx - U * 0.1, hy - U * 0.2, U * 0.03, U * 0.03, '#f0e040'); _ell(c, hx + U * 0.1, hy - U * 0.2, U * 0.03, U * 0.03, '#f0e040'); }
}
function sheshaCoils(c, cx, y, U) { for (let k = 0; k < 3; k++) { const yy = y + U * (3.5 + k * 0.45); _ell(c, cx, yy, U * (2.1 + k * 0.25), U * 0.32, k % 2 ? '#2a6a6a' : '#3a8a7a'); for (let i = -6; i <= 6; i++) _ell(c, cx + i * U * 0.3, yy - U * 0.05, U * 0.1, U * 0.06, '#5aa898', 0.5); } }
function bigLotus(c, cx, y, U) {
  for (let ring = 0; ring < 3; ring++) for (let i = -6; i <= 6; i++) { const a = i * 0.24, px = cx + Math.sin(a) * U * (2.4 - ring * 0.5), py = y + U * (3.7 - ring * 0.25);
    c.save(); c.translate(px, py); c.rotate(a * 0.9); _shape(c, [[0, U * 0.2], [-U * 0.28, -U * 0.1], [0, -U * (0.85 - ring * 0.1)], [U * 0.28, -U * 0.1]], _grad(c, 0, -U * 0.8, 0, U * 0.2, [[0, '#fff0f4'], [0.6, ring === 2 ? '#f6a8c0' : '#ec88a8'], [1, '#b84a78']])); c.restore(); }
}
Object.assign(CH, { shiva: CH.shiva_a, vishnu: CH.vishnu_a, brahma: CH.brahma_a });   // owner's picks, Dec 5 2026 (P01)

// ===== P02 audition (Brahmavaivarta 3.12 / Shiva Purana 2.4.16-17): child Ganesha and Mata Parvati. Owner picks; options stay until then. =====
// Ganesha: a round little boy with an elephant's head (one tusk: Shiva Purana 2.4.17.49 "हस्ती चाप्येकदंतकः"). s = full height in px, face ±1.
const GANESHA_LOOKS = {
  ganesha_a: { skin: '#e8823e', skinSh: '#a8501e', ear: '#f0a070', cloth: '#f2c22a', clothSh: '#b0861a', sash: '#c41e1e', name: 'A: vermilion (sindoor) skin, yellow dhoti, red sash' },
  ganesha_b: { skin: '#f2b49a', skinSh: '#c07a6a', ear: '#f8cbb8', cloth: '#f2c22a', clothSh: '#b0861a', sash: '#2a8a5a', name: 'B: rosy-pink skin, yellow dhoti, green sash' },
  ganesha_c: { skin: '#9aa4b8', skinSh: '#5e6880', ear: '#c8a8b0', cloth: '#c41e1e', clothSh: '#7a1010', sash: '#f0c040', name: 'C: elephant grey, red dhoti, gold sash' },
};
// o: { look, human (the boy before: a child's own head), sit, smile, eye, aN/aF arm targets ('up'|'bless'|'down'), headless, glow }
function drawGanesha(ctx, cx, base, s, face, t, o = {}) {
  const L = GANESHA_LOOKS[o.look || 'ganesha_a'], x = ctx, GOLD = '#f0c040', GSH = '#b8862a', DK = '#2a1418';
  x.save(); x.translate(cx, base); x.scale(s * face / 1.0, s);   // local units: height 1.0, feet at y=0, head top ≈ -1.0
  if (o.glow) glow(x, 0, -0.55, 0.9, '#ffe6a0', 0.45 * o.glow);
  const sit = o.sit || 0, br = Math.sin(t * 1.6) * 0.004;
  // legs
  if (sit) { [[-1, 0.14], [1, 0.0]].forEach(([k, dy]) => { line(x, [[k * 0.06, -0.3], [k * 0.2, -0.16 + dy * 0.2], [k * 0.02, -0.06]], 0.13, L.skinSh); line(x, [[k * 0.06, -0.3], [k * 0.2, -0.16 + dy * 0.2], [k * 0.02, -0.06]], 0.1, L.skin); }); }
  else [-1, 1].forEach(k => { limb(x, [k * 0.08, -0.32], [k * 0.09, -0.03], 0.075, 0.06, L.skinSh); limb(x, [k * 0.08, -0.32], [k * 0.09, -0.04], 0.065, 0.05, L.skin); dab(x, k * 0.1, -0.02, 0.065, 0.03, 0, L.skinSh); dab(x, k * 0.09, -0.06, 0.045, 0.012, 0, GOLD); });
  // dhoti
  blob(x, [[-0.2, -0.42], [0.2, -0.42], [0.22, -0.22], [0.12, -0.14 - (sit ? 0 : 0.04)], [0, -0.2], [-0.12, -0.14], [-0.22, -0.22]], L.cloth, 1, 0.35);
  line(x, [[-0.2, -0.24], [-0.08, -0.17], [0.04, -0.22]], 0.012, L.clothSh, 0.7); line(x, [[0.0, -0.4], [0.02, -0.22]], 0.012, L.clothSh, 0.6);
  // round belly + chest
  dab(x, 0, -0.52, 0.22, 0.2 + br, 0, L.skin); dab(x, 0.04, -0.47, 0.13, 0.11, 0, L.ear, 0.35); dab(x, -0.1, -0.6, 0.08, 0.1, 0, L.skinSh, 0.25);
  dab(x, 0.02, -0.48, 0.012, 0.014, 0, L.skinSh);   // navel
  // sash across the waist + a sacred thread (yajnopavita) with a snake-belt? keep it gentle: a plain gold thread
  blob(x, [[-0.22, -0.42], [0.22, -0.42], [0.22, -0.37], [-0.22, -0.37]], L.sash, 1, 0.2); dab(x, 0.18, -0.36, 0.035, 0.07, 0.3, L.sash);
  line(x, [[-0.14, -0.72], [0.02, -0.56], [0.16, -0.4]], 0.01, '#f8f0d8', 0.9);
  // necklace
  line(x, [[-0.13, -0.7], [0, -0.62], [0.13, -0.7]], 0.02, GOLD); dab(x, 0, -0.615, 0.022, 0.026, 0, '#c41e1e');
  // arms (shoulders at ±0.18, -0.68)
  const arm = (k, tgt) => { const sh0 = [k * 0.17, -0.68], tg = { up: [k * 0.26, -0.86], bless: [k * 0.27, -0.66], down: [k * 0.25, -0.44], hold: [k * 0.14, -0.5] }[tgt || 'down'];
    const el = [k * 0.27, lerp(sh0[1], tg[1], 0.5) + 0.05]; line(x, [sh0, el, tg], 0.085, L.skinSh); line(x, [sh0, el, tg], 0.065, L.skin);
    dab(x, tg[0], tg[1], 0.045, 0.045, 0, L.skin); dab(x, lerp(el[0], tg[0], 0.6), lerp(el[1], tg[1], 0.6), 0.04, 0.016, 0.3, GOLD);
    if (tgt === 'bless') { blob(x, [[tg[0] - 0.035, tg[1]], [tg[0] - 0.03, tg[1] - 0.07], [tg[0] + 0.03, tg[1] - 0.07], [tg[0] + 0.035, tg[1]]], L.skin, 1, 0.3); dab(x, tg[0], tg[1] - 0.03, 0.01, 0.01, 0, '#c41e1e'); } };
  arm(-1, o.aF || 'hold'); arm(1, o.aN || 'bless');
  if ((o.aF || 'hold') === 'hold') { dab(x, -0.13, -0.52, 0.05, 0.045, 0, '#f6d27a'); dab(x, -0.13, -0.535, 0.035, 0.025, 0, '#ffe6a8'); }   // a modak
  if (o.headless) { dab(x, 0, -0.76, 0.07, 0.03, 0, L.skinSh); x.restore(); return { HC: [cx, base - 0.85 * s] }; }
  const hy = -0.86, eye = o.eye === undefined ? 1 : o.eye;
  if (o.human) {   // the boy before: a child's own face, black hair, small crown
    dab(x, 0, hy, 0.13, 0.15, 0, L.skin); blob(x, [[-0.14, hy - 0.02], [-0.12, hy - 0.14], [0, hy - 0.18], [0.12, hy - 0.14], [0.14, hy - 0.02], [0.08, hy - 0.1], [-0.08, hy - 0.1]], '#1a1018', 1, 0.4);
    [-0.05, 0.05].forEach(ex => { dab(x, ex, hy + 0.0, 0.022, 0.026 * eye, 0, DK); dab(x, ex + 0.006, hy - 0.008, 0.007, 0.007, 0, '#fff'); });
    line(x, [[-0.035, hy + 0.07], [0, hy + 0.085 + 0.02 * (o.smile ?? 0.5)], [0.035, hy + 0.07]], 0.012, '#7a2a2a'); dab(x, 0, hy - 0.08, 0.008, 0.018, 0, '#c41e1e');
    blob(x, [[-0.09, hy - 0.15], [-0.06, hy - 0.27], [0, hy - 0.32], [0.06, hy - 0.27], [0.09, hy - 0.15]], GOLD, 1, 0.3);
    x.restore(); return { HC: [cx, base + hy * s] };
  }
  // the elephant head: ears, dome, trunk, one tusk, crown
  const flap = Math.sin(t * 2.2) * 0.012;
  [-1, 1].forEach(k => { blob(x, [[k * 0.1, hy - 0.12], [k * (0.3 + flap), hy - 0.16], [k * (0.36 + flap), hy + 0.02], [k * (0.3 + flap), hy + 0.16], [k * 0.14, hy + 0.12]], L.skinSh, 1, 0.45);
    blob(x, [[k * 0.13, hy - 0.09], [k * (0.28 + flap), hy - 0.12], [k * (0.32 + flap), hy + 0.02], [k * (0.27 + flap), hy + 0.12], [k * 0.15, hy + 0.08]], L.ear, 1, 0.45);
    for (let i = 0; i < 3; i++) dab(x, k * (0.22 + i * 0.03 + flap), hy - 0.04 + i * 0.05, 0.012, 0.012, 0, i % 2 ? '#c41e1e' : GOLD, 0.8); });
  dab(x, 0, hy - 0.02, 0.17, 0.17, 0, L.skin); dab(x, -0.07, hy - 0.11, 0.08, 0.06, 0, L.skin); dab(x, 0.07, hy - 0.11, 0.08, 0.06, 0, L.skin);
  dab(x, -0.05, hy - 0.08, 0.06, 0.05, 0, '#ffffff', 0.12);
  // trunk: from between the eyes, down, curling to the left (toward his left hand, the modak)
  const sw = Math.sin(t * 1.3) * 0.015, tr = [[0, hy + 0.03], [0.02, hy + 0.14], [-0.02, hy + 0.25 + sw], [-0.09, hy + 0.31], [-0.14, hy + 0.27], [-0.13, hy + 0.22]];
  line(x, tr, 0.085, L.skinSh); line(x, tr, 0.068, L.skin); for (let i = 1; i < 5; i++) { const q = tr[i]; line(x, [[q[0] - 0.025, q[1]], [q[0] + 0.025, q[1] + 0.005]], 0.006, L.skinSh, 0.6); }
  // one tusk (his right side, which is screen +x before the face flip), the other broken short
  blob(x, [[0.06, hy + 0.08], [0.1, hy + 0.1], [0.13, hy + 0.2], [0.115, hy + 0.21], [0.07, hy + 0.13]], '#fbf4e2', 1, 0.3); dab(x, -0.065, hy + 0.1, 0.02, 0.016, 0, '#efe6d0');
  // eyes (small, kind), brows, tilak
  [-0.065, 0.065].forEach(ex => { dab(x, ex, hy - 0.01, 0.028, 0.022 * Math.max(0.15, eye), 0, '#fffaf0'); dab(x, ex + 0.004, hy - 0.008, 0.016, 0.017 * Math.max(0.15, eye), 0, DK); dab(x, ex + 0.009, hy - 0.016, 0.005, 0.005, 0, '#fff');
    line(x, [[ex - 0.03, hy - 0.045], [ex, hy - 0.055], [ex + 0.03, hy - 0.045]], 0.008, L.skinSh); });
  line(x, [[-0.06, hy - 0.1], [0.06, hy - 0.1]], 0.009, '#f8f0e0', 0.9); line(x, [[-0.06, hy - 0.08], [0.06, hy - 0.08]], 0.009, '#f8f0e0', 0.9); dab(x, 0, hy - 0.09, 0.012, 0.022, 0, '#c41e1e');
  if ((o.smile ?? 0.6) > 0) line(x, [[0.02, hy + 0.1], [0.05, hy + 0.12], [0.08, hy + 0.105]], 0.008, '#7a2a2a', 0.8);
  // crown (mukuta)
  blob(x, [[-0.12, hy - 0.14], [-0.1, hy - 0.3], [-0.04, hy - 0.4], [0, hy - 0.46], [0.04, hy - 0.4], [0.1, hy - 0.3], [0.12, hy - 0.14]], GOLD, 1, 0.3);
  blob(x, [[-0.08, hy - 0.16], [-0.06, hy - 0.3], [0, hy - 0.38], [0.02, hy - 0.16]], GSH, 0.5, 0.3); stroke(x, -0.13, hy - 0.14, 0.13, hy - 0.14, 0.03, GOLD, 1, 0.1);
  dab(x, 0, hy - 0.25, 0.025, 0.032, 0, '#c41e1e'); dab(x, -0.06, hy - 0.18, 0.014, 0.016, 0, '#2a8a5a'); dab(x, 0.06, hy - 0.18, 0.014, 0.016, 0, '#2a8a5a');
  if (typeof regFig === 'function') regFig(x, 0, hy, 0.3, 'ganesha');
  x.restore(); return { HC: [cx, base + hy * s] };
}
// Mata Parvati options (two-armed, crowned; drawn with the engine's woman figure)
Object.assign(CH, {
  parvati_a: { kind: 'woman', god: true, skin: '#f0c8a0', skinSh: '#b48a7a', cloth: '#c41e2a', clothSh: '#7a1018', border: '#f0c040', blouse: '#a8182a', hair: '#0d0a16' },   // A: red sari, gold border
  parvati_b: { kind: 'woman', god: true, skin: '#f0c8a0', skinSh: '#b48a7a', cloth: '#1e8a5a', clothSh: '#0e5a38', border: '#c41e2a', blouse: '#c41e2a', hair: '#0d0a16' },   // B: green sari, red border
  parvati_c: { kind: 'woman', god: true, skin: '#f0c8a0', skinSh: '#b48a7a', cloth: '#c42a7a', clothSh: '#7a1450', border: '#f0c040', blouse: '#e6a020', hair: '#0d0a16' },   // C: deep pink sari, gold border
});
Object.assign(CH, { parvati: CH.parvati_a });   // owner's picks, Dec 17 2026 (P02): Ganesha A (vermilion), Mata Parvati A (red sari)
// Shri Krishna in the Puranas: the SAME look the owner locked for the Mahabharata series (krishna_a, Dec 5 2026): deep blue, yellow pitambara,
// red sash, gold crown + peacock feather, flute in the sash. Keep the two series identical.
Object.assign(CH, { krishna_a: { kind: 'man', god: true, flute: true, skin: '#3a4a8a', skinSh: '#22285a', cloth: '#e6b02a', clothSh: '#a0741a', sash: '#c41e3a', hair: '#0a0a14' } });
Object.assign(CH, { krishna: CH.krishna_a });
// Krishna's peacock feather in the crown, over a figure's head centre HC (as the Mahabharata series)
function peacockFeather(c, HC, s, t = 0) {
  const [x, y] = HC, sw = Math.sin(t * 1.4) * 0.04, bx = x + s * 0.012, by = y - s * 0.095;
  c.save(); c.translate(bx, by); c.rotate(0.28 + sw);
  stroke(c, 0, 0, 0, -s * 0.12, s * 0.004, '#3a6a3a');
  for (let i = 0; i < 9; i++) { const yy = -s * 0.02 - i * s * 0.011; stroke(c, 0, yy, -s * 0.026, yy - s * 0.01, s * 0.003, '#4a8a4a', 0.8); stroke(c, 0, yy, s * 0.026, yy - s * 0.01, s * 0.003, '#4a8a4a', 0.8); }
  dab(c, 0, -s * 0.115, s * 0.026, s * 0.034, 0, '#1a6a5a'); dab(c, 0, -s * 0.112, s * 0.017, s * 0.023, 0, '#e6b02a'); dab(c, 0, -s * 0.11, s * 0.011, s * 0.015, 0, '#1a3a8a'); dab(c, 0, -s * 0.108, s * 0.005, s * 0.007, 0, '#0a0a20');
  c.restore();
}
