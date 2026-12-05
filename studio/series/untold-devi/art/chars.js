// ===== Untold Mahabharata: this series' cast (on top of engine/art/rigs.js) =====
// Major characters' looks are chosen by the owner (series.json → character_looks); options stay here until picked.
Object.assign(CH, {
  // owner's picks (Dec 2 2026, M01): devi = devi_a with 8 arms, kansa = kansa_a, devaki/vasudeva = _a (see series.json → character_looks)
  // Kansa (Harivamsha: Ugrasena's son, king of Mathura; a man, not a demon). Options:
  kansa_a: { kind: 'man', god: true, sage: true, skin: '#c8946c', skinSh: '#8a5e52', cloth: '#5a1420', clothSh: '#360a12', sash: '#1a1a22', hair: '#0e0c14' },   // A: crowned king, black beard, dark crimson + black
  kansa_b: { kind: 'man', god: true, skin: '#a8724e', skinSh: '#6a4436', cloth: '#2a1a3a', clothSh: '#160c22', sash: '#c8a040', hair: '#0e0c14' },              // B: clean-shaven, darker, deep purple + gold
  kansa_c: { kind: 'demon', god: true, skin: '#7a5a4a', skinSh: '#4a3430', cloth: '#3a0e14', clothSh: '#20060a', hair: '#07070e' },                             // C: heavy, brutish build (rig 'demon'), dark red
  // Devaki and Vasudeva (parents of Krishna; prisoners in Kansa's house). Options:
  devaki_a: { kind: 'woman', plain: true, skin: '#e0b894', skinSh: '#a6807e', cloth: '#efe2c4', clothSh: '#b0a088', border: '#b8261e', blouse: '#9a2a2a', hair: '#0d0a16' },   // A: plain ivory sari, red border
  vasudeva_a: { kind: 'man', sage: true, plain: true, skin: '#c99d7c', skinSh: '#8c6a78', cloth: '#efe2c4', clothSh: '#b0a088', sash: '#8a6a3a', hair: '#141018' },          // A: ivory dhoti, black beard
  devaki_b: { kind: 'woman', skin: '#dcae90', skinSh: '#a27884', cloth: '#d8a12c', clothSh: '#9a6a1c', border: '#2a5a8a', blouse: '#2a5a8a', hair: '#0d0a16' },              // B: royal turmeric sari, blue border
  vasudeva_b: { kind: 'man', god: true, sage: true, skin: '#c99d7c', skinSh: '#8c6a78', cloth: '#2a4a7a', clothSh: '#16284a', sash: '#d8a12c', hair: '#141018' },           // B: Yadava prince, blue + gold, crown
  // the girl's divine form (Harivamsha 48.30-31: dark, four arms, blue and yellow garments; 47.39-44: trident, sword, vessel of honey, lotus, peacock feathers)
  devi_a: { kind: 'woman', skin: '#3a3a6a', skinSh: '#22224a', cloth: '#e0a82a', clothSh: '#a0701a', border: '#1a2a7a', blouse: '#1a2a7a', hair: '#07060e' },   // A: dark blue-black skin, yellow sari, blue border
  devi_b: { kind: 'woman', skin: '#5a3a3a', skinSh: '#36222a', cloth: '#1a2a7a', clothSh: '#0e1650', border: '#e0a82a', blouse: '#e0a82a', hair: '#07060e' },   // B: deep dusky skin, blue sari, yellow border
  devi_c: { kind: 'woman', skin: '#3a3a6a', skinSh: '#22224a', cloth: '#b4201c', clothSh: '#6e1420', border: '#e0a82a', blouse: '#e0a82a', hair: '#07060e' },   // C: dark skin, red sari (a common Durga colour; less close to the text)
});
Object.assign(CH, { devi: CH.devi_a, kansa: CH.kansa_a, devaki: CH.devaki_a, vasudeva: CH.vasudeva_a });

// M02 minor cast (Claude's pick; Harivamsha 27.25-28): the Kukura kings of Mathura
Object.assign(CH, {
  ahuka: { kind: 'man', god: true, sage: true, skin: '#d0a07e', skinSh: '#946e62', cloth: '#1e3a6a', clothSh: '#10223e', sash: '#e6b450', hair: '#ece6dc' },      // Ahuka: the elder king, white hair and beard, deep blue + gold
  devaka: { kind: 'man', god: true, sage: true, skin: '#cc9c78', skinSh: '#8e6a5e', cloth: '#2a6a4a', clothSh: '#163e2a', sash: '#e6b450', hair: '#6a625e' },     // Devaka: Devaki's father, greying beard, green + gold
  ugrasena: { kind: 'man', god: true, sage: true, skin: '#c8946c', skinSh: '#8a5e52', cloth: '#7a4a1a', clothSh: '#4a2a0e', sash: '#e6b450', hair: '#6a625e' },   // Ugrasena: Kansa's father, greying beard, bronze + gold
});


// The goddess: a woman figure with 2 (or 6, Bhagavata's eight arms) extra arms behind her, a gold crown, loose hair glow, and what she holds.
// opts: { arms: 4|8, t, laugh (0..1), glowA }
function drawDevi(c, key, x, y, s, face, light, opts = {}) {
  const ch = CH[key], n = (opts.arms || 4) - 2, t = opts.t || 0, N = [x, y - s * 0.79 + (opts.dy || 0)];
  glow(c, N[0], N[1] - s * 0.05, s * 0.55, '#ffd890', opts.glowA === undefined ? 0.22 : opts.glowA);
  const items = ['trishula', 'sword', 'lotus', 'vessel', 'chakra', 'conch'];
  for (let i = 0; i < n; i++) {                      // extra arms fan out behind the shoulders
    const side = i % 2 ? -1 : 1, k = Math.floor(i / 2), sh = [N[0] + side * s * 0.05, N[1] + s * 0.03];
    const ang = -Math.PI / 2 + side * (0.55 + k * 0.42) + Math.sin(t * 1.3 + i) * 0.03, L = s * 0.3;
    const el = [sh[0] + Math.cos(ang - side * 0.25) * L * 0.5, sh[1] + Math.sin(ang - side * 0.25) * L * 0.5], hd = [sh[0] + Math.cos(ang) * L, sh[1] + Math.sin(ang) * L];
    limb(c, sh, el, s * 0.034, s * 0.028, ch.skinSh); limb(c, el, hd, s * 0.028, s * 0.022, ch.skinSh);
    dab(c, el[0], el[1], s * 0.016, s * 0.016, 0, GOLD); dab(c, hd[0], hd[1], s * 0.022, s * 0.024, 0, ch.skinSh);
    heldItem(c, items[i % items.length], hd[0], hd[1], s);
  }
  const f = drawFigure(c, ch, P(Object.assign({ eye: 1, smile: 0.3 + 0.4 * (opts.laugh || 0), mouth: 0.35 * (opts.laugh || 0), gaze: [0.2, 0], brow: -0.2, aN: [0.2, -0.02], handN: 'palm', aF: [0.16, 0.06] }, opts.pose || {})), { x, y, s, face }, light);
  const hc = f.HC; for (let i = 0; i < 7; i++) dab(c, hc[0] - s * 0.06 + i * s * 0.02, hc[1] - s * 0.12 - Math.sin(i / 6 * Math.PI) * s * 0.05, s * 0.016, s * 0.03, 0, i % 2 ? GOLD : '#ffd65a');   // crown
  return f;
}
function heldItem(c, kind, x, y, s) {
  if (kind === 'trishula') { stroke(c, x, y + s * 0.12, x, y - s * 0.2, s * 0.012, '#c8c8d8'); [-1, 0, 1].forEach(d => line(c, [[x + d * s * 0.045, y - s * 0.17], [x + d * s * 0.05, y - s * 0.24], [x + d * s * 0.03, y - s * 0.28]], s * 0.01, '#e0e0f0')); stroke(c, x - s * 0.05, y - s * 0.17, x + s * 0.05, y - s * 0.17, s * 0.01, '#e0e0f0'); }
  else if (kind === 'sword') { stroke(c, x, y, x + s * 0.02, y - s * 0.26, s * 0.018, '#dfe4f0'); stroke(c, x - s * 0.04, y - s * 0.01, x + s * 0.04, y - s * 0.01, s * 0.012, GOLD); }
  else if (kind === 'lotus') { for (let i = 0; i < 5; i++) dab(c, x + (i - 2) * s * 0.014, y - s * 0.04 - Math.abs(i - 2) * -s * 0.008, s * 0.016, s * 0.04, (i - 2) * 0.35, i % 2 ? '#f4a8c0' : '#fbd0dc'); }
  else if (kind === 'vessel') { dab(c, x, y - s * 0.03, s * 0.04, s * 0.035, 0, '#c89a40'); dab(c, x, y - s * 0.06, s * 0.03, s * 0.01, 0, '#8a6020'); }
  else if (kind === 'chakra') { c.save(); c.strokeStyle = '#ffe08a'; c.lineWidth = s * 0.01; c.beginPath(); c.arc(x, y - s * 0.05, s * 0.05, 0, TAU); c.stroke(); c.restore(); dab(c, x, y - s * 0.05, s * 0.015, s * 0.015, 0, '#ffe08a'); }
  else if (kind === 'conch') { dab(c, x, y - s * 0.04, s * 0.03, s * 0.045, 0.4, '#f6f0e4'); }
}
// a newborn wrapped in cloth (Devaki's daughter / the baby Krishna)
function drawBaby(c, x, y, s, skin = '#d9ae90', cloth = '#efe2c4') {
  dab(c, x, y, s * 0.11, s * 0.05, -0.2, cloth); dab(c, x - s * 0.09, y - s * 0.02, s * 0.035, s * 0.033, 0, skin); dab(c, x - s * 0.1, y - s * 0.035, s * 0.02, s * 0.012, 0, '#1a1418', 0.8);
}

// end card for this series (engine endCard calls it): Vasudeva and Devaki with the goddess between them
function seriesEndFigures(c, t, L) {
  drawFigure(c, CH.vasudeva, P({ eye: blink(t, 1), smile: 0.6, gaze: [0.5, 0] }), { x: 262, y: 1404, s: 590, face: 1 }, L);
  drawFigure(c, CH.devaki, P({ handN: 'namaste', handF: 'none', aN: [0.115, 0.1], aF: [0.115, 0.1], eye: blink(t, 4), smile: 0.7, gaze: [-0.5, 0] }), { x: 830, y: 1402, s: 540, face: -1 }, L);
  drawDevi(c, 'devi', 545, 1412, 600, 1, L, { t, arms: 8, glowA: 0.18 });
}

// ===== untold-devi (Devi Mahatmya): the Devi's battle form, her lion, Mahishasura (look options for the owner, Dec 5 2026) =====
Object.assign(CH, {
  durga_a: { kind: 'woman', skin: '#e8b48a', skinSh: '#a8705a', cloth: '#c41e1e', clothSh: '#7a1016', border: '#e6b450', blouse: '#e6b450', hair: '#07060e' },   // A: golden skin, red sari, gold border (the familiar Durga)
  durga_c: { kind: 'woman', skin: '#e08a6a', skinSh: '#a0564a', cloth: '#d8a02a', clothSh: '#94661a', border: '#c41e1e', blouse: '#c41e1e', hair: '#07060e' },   // C: coral skin (the Saptashati's Mahalakshmi meditation), yellow-red
  mahisha_man: { kind: 'demon', skin: '#3a3440', skinSh: '#1e1a24', cloth: '#5a1a14', clothSh: '#300c0a', hair: '#07070e' },                                     // Mahishasura as a dark warrior
});
// horns on a head (HC = head centre from drawFigure), s = figure scale
function buffaloHorns(c, hc, s, face, col = '#e0d4b8') {
  [-1, 1].forEach(sd => { const b = [hc[0] + sd * s * 0.05, hc[1] - s * 0.05], tip = [b[0] + sd * s * 0.15, b[1] - s * 0.1], mid = [b[0] + sd * s * 0.16, b[1] + s * 0.01];
    c.fillStyle = col; c.beginPath(); c.moveTo(b[0], b[1] - s * 0.025); c.quadraticCurveTo(mid[0], mid[1] - s * 0.03, tip[0], tip[1]); c.quadraticCurveTo(mid[0] - sd * s * 0.03, mid[1] + s * 0.015, b[0], b[1] + s * 0.025); c.closePath(); c.fill();
    c.strokeStyle = '#8a7a60'; c.lineWidth = s * 0.004; c.stroke(); });
}
// a lion in profile; x,y = feet line centre, s ~ height to the top of the mane; face 1 = facing right
function drawLion(c, x, y, s, face = 1, t = 0, o = {}) {
  const roar = o.roar || 0, run = o.run || 0, col = o.col || '#d49a4c', sh = o.sh || '#8e5e2a', mane = o.mane || '#7a3c14', mane2 = o.mane2 || '#a85a1e';
  c.save(); c.translate(x, y); c.scale(face, 1);
  const leg = (lx, ph, back, top) => { const sw = Math.sin(t * 8 + ph) * 0.12 * run, k = back ? sh : col;
    limb(c, [lx, -s * top], [lx + s * (0.015 + sw), -s * 0.17], s * 0.11, s * 0.07, k); limb(c, [lx + s * (0.015 + sw), -s * 0.17], [lx + s * (0.01 + sw * 1.5), -s * 0.02], s * 0.07, s * 0.06, k);
    dab(c, lx + s * (0.04 + sw * 1.5), -s * 0.025, s * 0.07, s * 0.035, 0, k); };
  leg(-s * 0.3, 1.5, 1, 0.46); leg(s * 0.2, 0, 1, 0.5);
  c.strokeStyle = sh; c.lineCap = 'round'; c.lineWidth = s * 0.03; c.beginPath(); c.moveTo(-s * 0.46, -s * 0.5); c.quadraticCurveTo(-s * 0.72, -s * 0.46, -s * 0.74, -s * 0.66 - Math.sin(t * 2) * s * 0.05); c.stroke();
  dab(c, -s * 0.74, -s * 0.68 - Math.sin(t * 2) * s * 0.05, s * 0.045, s * 0.035, 0.4, mane);                     // tail tuft
  dab(c, -s * 0.3, -s * 0.5, s * 0.2, s * 0.17, 0, col); dab(c, -s * 0.04, -s * 0.52, s * 0.3, s * 0.14, 0, col); dab(c, s * 0.2, -s * 0.54, s * 0.22, s * 0.2, 0, col);   // haunch, barrel, chest
  dab(c, -s * 0.06, -s * 0.42, s * 0.32, s * 0.05, 0, sh, 0.4); dab(c, -s * 0.06, -s * 0.63, s * 0.34, s * 0.04, 0, '#ecc07a', 0.35);   // belly shade, back light
  leg(-s * 0.24, 3, 0, 0.46); leg(s * 0.28, 1.6, 0, 0.5);
  const H = [s * 0.4, -s * 0.76 - roar * s * 0.02], r = rng(31);
  for (let i = 0; i < 70; i++) { const a = r() * TAU, d = 0.35 + r() * 0.65; dab(c, H[0] - s * 0.04 + Math.cos(a) * s * 0.2 * d, H[1] + s * 0.04 + Math.sin(a) * s * 0.24 * d, s * 0.06, s * 0.035, a + 1.57, jit(r() < 0.5 ? mane : mane2, r, 14), 0.95); }   // mane
  for (let i = 0; i < 8; i++) { const k = i / 7; dab(c, lerp(H[0] - s * 0.02, s * 0.3, k), lerp(H[1] + s * 0.2, -s * 0.48, k), s * 0.05 * (1 - k * 0.5), s * 0.03, 1.2, jit(mane, r, 14), 0.75); }   // mane down the chest
  dab(c, H[0] + s * 0.04, H[1], s * 0.12, s * 0.12, 0, col);                                                          // head
  dab(c, H[0] + s * 0.15, H[1] + s * 0.05, s * 0.085, s * 0.07, 0.15, col); dab(c, H[0] + s * 0.16, H[1] + s * 0.08, s * 0.07, s * 0.035, 0.1, '#f0d4a0', 0.8);   // muzzle
  dab(c, H[0] + s * 0.225, H[1] + s * 0.01, s * 0.03, s * 0.022, 0, '#3a2018');                                   // nose
  if (roar > 0.05) { c.fillStyle = '#5a1418'; c.beginPath(); c.ellipse(H[0] + s * 0.17, H[1] + s * 0.1, s * 0.06, s * 0.055 * roar, 0, 0, TAU); c.fill(); dab(c, H[0] + s * 0.2, H[1] + s * 0.075, s * 0.012, s * 0.022, 0, '#f4ecd8'); dab(c, H[0] + s * 0.2, H[1] + s * 0.125 * roar + s * 0.02, s * 0.012, s * 0.02, 0, '#f4ecd8'); }
  dab(c, H[0] + s * 0.1, H[1] - s * 0.035, s * 0.024, s * 0.017, 0.2, '#f6d860'); dab(c, H[0] + s * 0.106, H[1] - s * 0.035, s * 0.011, s * 0.013, 0, '#1a0e08');   // eye
  stroke(c, H[0] + s * 0.06, H[1] - s * 0.07, H[0] + s * 0.14, H[1] - s * 0.06, s * 0.012, sh, 0.8);              // brow
  dab(c, H[0] - s * 0.03, H[1] - s * 0.1, s * 0.035, s * 0.03, 0, sh);                                             // ear
  c.restore(); return { back: [x - face * s * 0.08, y - s * 0.66] };   // where a rider sits
}
// a great buffalo in profile (Mahishasura's own form); o.charge 0..1 lowers the head
function drawBuffalo(c, x, y, s, face = 1, t = 0, o = {}) {
  const ch = o.charge || 0, col = o.col || '#26222c', sh = o.sh || '#121016', hi = o.hi || '#4a4458';
  c.save(); c.translate(x, y); c.scale(face, 1);
  const leg = (lx, ph, back) => { const sw = Math.sin(t * 7 + ph) * 0.1 * ch; limb(c, [lx, -s * 0.42], [lx + s * sw, -s * 0.16], s * 0.11, s * 0.075, back ? sh : col); limb(c, [lx + s * sw, -s * 0.16], [lx + s * sw * 1.4, 0], s * 0.075, s * 0.06, back ? sh : col); dab(c, lx + s * sw * 1.4, -s * 0.01, s * 0.05, s * 0.03, 0, '#0a080c'); };
  leg(-s * 0.4, 1.5, 1); leg(s * 0.26, 0, 1);
  stroke(c, -s * 0.56, -s * 0.52, -s * 0.66, -s * 0.22, s * 0.025, sh, 1, 0.2);                                                         // tail
  dab(c, -s * 0.1, -s * 0.52, s * 0.52, s * 0.24, 0, col); dab(c, s * 0.18, -s * 0.66, s * 0.26, s * 0.2, -0.3, col);                // body + hump
  dab(c, -s * 0.1, -s * 0.62, s * 0.4, s * 0.06, 0, hi, 0.35);
  leg(-s * 0.32, 3, 0); leg(s * 0.32, 1.6, 0);
  const H = [s * 0.5, -s * (0.56 - 0.14 * ch)];
  dab(c, H[0], H[1], s * 0.15, s * 0.12, 0.3 + ch * 0.4, col); dab(c, H[0] + s * 0.12, H[1] + s * 0.09, s * 0.08, s * 0.06, 0.5, sh);   // head + muzzle
  c.strokeStyle = '#d8ccb0'; c.lineCap = 'round'; c.lineWidth = s * 0.05; c.beginPath(); c.moveTo(H[0] - s * 0.02, H[1] - s * 0.08); c.quadraticCurveTo(H[0] - s * 0.3, H[1] - s * 0.16, H[0] - s * 0.24, H[1] - s * 0.34); c.stroke();   // the great swept horn
  c.lineWidth = s * 0.035; c.strokeStyle = '#b8ac90'; c.beginPath(); c.moveTo(H[0] + s * 0.04, H[1] - s * 0.08); c.quadraticCurveTo(H[0] + s * 0.2, H[1] - s * 0.2, H[0] + s * 0.1, H[1] - s * 0.32); c.stroke();
  dab(c, H[0] + s * 0.06, H[1] - s * 0.02, s * 0.022, s * 0.016, 0, '#e8402a'); dab(c, H[0] + s * 0.065, H[1] - s * 0.02, s * 0.01, s * 0.01, 0, '#1a0a08');   // red eye
  if (o.breath) for (let i = 0; i < 4; i++) glow(c, H[0] + s * (0.25 + i * 0.06), H[1] + s * 0.12, s * 0.05, '#c8c0d0', 0.18 * o.breath);
  c.restore(); return { head: [x + face * H[0], y + H[1]] };
}
// Mahishasura, three looks. 'man': a dark warrior with buffalo horns; 'head': a warrior with a buffalo's head; 'beast': the buffalo itself
function drawMahisha(c, look, x, y, s, face, light, o = {}) {
  if (look === 'beast') return drawBuffalo(c, x, y, s * 0.9, face, o.t || 0, o);
  const f = drawFigure(c, CH.mahisha_man, P(Object.assign({ eye: 1, brow: 0.8, smile: -0.3, mouth: 0.2, aN: [0.3, 0.1], handN: 'fist', aF: [0.15, 0.1] }, o.pose || {})), { x, y, s, face }, light);
  if (look === 'head') {   // a buffalo's head on the warrior's body: broad skull, long snout forward, drooping ears
    const hc = f.HC; c.save(); c.translate(hc[0], hc[1] + s * 0.01); c.scale(face, 1);
    dab(c, -s * 0.01, -s * 0.005, s * 0.095, s * 0.095, 0, '#2a2630');
    dab(c, s * 0.1, s * 0.06, s * 0.085, s * 0.055, 0.55, '#2a2630'); dab(c, s * 0.15, s * 0.1, s * 0.05, s * 0.04, 0.5, '#4a4250');
    dab(c, s * 0.17, s * 0.105, s * 0.012, s * 0.009, 0.4, '#0a080c'); dab(c, s * 0.15, s * 0.12, s * 0.012, s * 0.009, 0.4, '#0a080c');   // nostrils
    dab(c, -s * 0.08, s * 0.0, s * 0.055, s * 0.02, -0.4, '#1e1a24');                                                                  // ear
    dab(c, s * 0.045, -s * 0.03, s * 0.016, s * 0.011, 0.3, '#e8402a'); dab(c, s * 0.048, -s * 0.03, s * 0.007, s * 0.007, 0, '#1a0a08');   // eye
    c.restore();
  }
  buffaloHorns(c, f.HC, s, face);
  if (o.sword) { const h = f.handN; stroke(c, h[0], h[1], h[0] + face * s * 0.05, h[1] - s * 0.34, s * 0.014, '#d8dce8'); stroke(c, h[0] - s * 0.03, h[1] - s * 0.01, h[0] + s * 0.03, h[1] - s * 0.01, s * 0.012, GOLD); }
  return f;
}
// owner's picks (Dec 5 2026, D01): devi = durga_c with 18 arms; Mahishasura = the horned warrior ('man'); the lion as drawn
Object.assign(CH, { devi: CH.durga_c });
