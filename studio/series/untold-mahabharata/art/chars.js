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
  const ch = CH[key], n = (opts.arms || 4) - 2, t = opts.t || 0, N = [x, y - s * 0.79];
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

// M03 look audition (owner picks; Adi 1.104, Vana 3.290-294). Kunti = a young princess (Pritha, Kuntibhoja's daughter);
// Karna = born with golden armour (kavacha) and earrings; Surya = the Sun god, radiant, in armour and earrings (3.290.5).
Object.assign(CH, {
  kunti_a: { kind: 'woman', skin: '#e6bc98', skinSh: '#aa8282', cloth: '#d86a86', clothSh: '#9a3e5a', border: '#e6b450', blouse: '#e6b450', hair: '#0d0a16' },   // A: rose-pink sari, gold border
  kunti_b: { kind: 'woman', skin: '#e2b896', skinSh: '#a8807e', cloth: '#f0e6cc', clothSh: '#b8a88a', border: '#c89a30', blouse: '#b8261e', hair: '#0d0a16' },   // B: ivory sari, gold border, red blouse
  kunti_c: { kind: 'woman', skin: '#deb290', skinSh: '#a47a7c', cloth: '#2a6a5a', clothSh: '#163e34', border: '#e6b450', blouse: '#e6b450', hair: '#0d0a16' },   // C: deep teal sari, gold border
  karna_a: { kind: 'man', god: true, skin: '#c99a72', skinSh: '#8c6458', cloth: '#d8a12c', clothSh: '#9a6a1c', sash: '#9a1e1e', hair: '#0e0c14' },   // A: golden armour, red sash, crowned
  karna_b: { kind: 'man', skin: '#b8865e', skinSh: '#7a5446', cloth: '#e0b040', clothSh: '#a07420', sash: '#efe2c4', hair: '#0e0c14' },              // B: golden armour, ivory sash, no crown (raised by a charioteer)
  karna_c: { kind: 'man', god: true, skin: '#9a6a4a', skinSh: '#603e32', cloth: '#c89030', clothSh: '#8a5e18', sash: '#1a1a22', hair: '#0e0c14' },   // C: darker skin, bronze-gold armour, black sash
  surya_a: { kind: 'man', god: true, skin: '#e8b060', skinSh: '#b07838', cloth: '#c0301c', clothSh: '#7a1a10', sash: '#f0c850', hair: '#2a160c' },   // A: golden skin, red + gold, crowned
  surya_b: { kind: 'man', god: true, skin: '#d8a074', skinSh: '#9a6a58', cloth: '#e08a20', clothSh: '#a05a10', sash: '#fff0c0', hair: '#1a0e0c' },   // B: warm skin, saffron + cream, crowned
  surya_c: { kind: 'man', god: true, skin: '#e0703a', skinSh: '#a04424', cloth: '#f0c040', clothSh: '#b08420', sash: '#c0301c', hair: '#3a1a0c' },   // C: fiery orange skin, gold + red
});
// the Sun's halo: a disc and rays behind his head
function sunHalo(c, x, y, r, t = 0, a = 1) {
  c.save(); c.globalAlpha = a; glow(c, x, y, r * 2.4, '#ffd060', 0.45);
  for (let i = 0; i < 24; i++) { const ang = i / 24 * Math.PI * 2 + t * 0.15; stroke(c, x + Math.cos(ang) * r * 1.05, y + Math.sin(ang) * r * 1.05, x + Math.cos(ang) * r * (i % 2 ? 1.5 : 1.8), y + Math.sin(ang) * r * (i % 2 ? 1.5 : 1.8), r * 0.07, '#ffcf50', 0.8); }
  dab(c, x, y, r, r, 0, '#ffb830', 0.9); dab(c, x, y, r * 0.82, r * 0.82, 0, '#ffe080', 0.9); c.restore();
}
// Karna's natural armour (sahaja kavacha) and earrings (1.104.11): a golden breastplate + glowing earrings over a standing figure
function kavacha(c, x, y, s, face = 1, t = 0, o = {}) {
  const cx = x + face * s * 0.012, top = y - s * 0.785, bot = y - s * 0.55, w = s * 0.056, a = o.alpha == null ? 1 : o.alpha;
  if (a <= 0) return; c.save(); c.globalAlpha = a;
  c.beginPath(); c.moveTo(cx - w, top); c.quadraticCurveTo(cx, top - s * 0.02, cx + w, top);
  c.lineTo(cx + w * 0.78, bot); c.quadraticCurveTo(cx, bot + s * 0.025, cx - w * 0.78, bot); c.closePath();
  const g = c.createLinearGradient(cx - w, top, cx + w, bot); g.addColorStop(0, '#fff0a0'); g.addColorStop(0.45, '#e6b030'); g.addColorStop(1, '#9a6a14');
  c.fillStyle = g; c.fill(); c.lineWidth = s * 0.006; c.strokeStyle = '#7a4e0e'; c.stroke(); c.clip();
  for (let r = 0; r < 7; r++) for (let k = -3; k <= 3; k++) { const px = cx + k * w * 0.32 + (r % 2) * w * 0.16, py = top + s * 0.02 + r * (bot - top) / 6.5; c.beginPath(); c.arc(px, py, w * 0.15, 0, Math.PI); c.strokeStyle = 'rgba(120,70,10,0.55)'; c.lineWidth = s * 0.003; c.stroke(); }
  c.restore();
  c.save(); c.globalAlpha = a; c.globalCompositeOperation = 'lighter'; glow(c, cx, (top + bot) / 2, s * 0.16, '#ffd060', 0.18 + 0.06 * Math.sin(t * 3)); c.restore();
  // earrings
  const ex = x + face * s * 0.016, ey = y - s * 0.872; c.save(); c.globalAlpha = a; glow(c, ex, ey, s * 0.03, '#ffe080', 0.6);
  c.beginPath(); c.arc(ex, ey, s * 0.009, 0, Math.PI * 2); c.fillStyle = '#ffd040'; c.fill(); c.lineWidth = s * 0.003; c.strokeStyle = '#8a5a10'; c.stroke(); c.restore();
}
Object.assign(CH, { kunti: CH.kunti_a, karna: CH.karna_a, surya: CH.surya_a });   // owner's picks, Dec 5 2026 (M03)
