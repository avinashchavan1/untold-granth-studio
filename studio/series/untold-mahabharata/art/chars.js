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

// M04–M06 look audition (owner picks; Sabha 2.60–62, Vana 3.150, Gita 1.20, 4.4–9). Krishna = dark blue-black ("Krishna"), yellow silk (pitambara),
// peacock feather; Arjuna = the archer with the Gandiva, kapidhvaja; Draupadi = "Krishna", dark-complexioned (Adi), the Pandavas' queen; Bhima = the strong one, mace.
Object.assign(CH, {
  krishna_a: { kind: 'man', god: true, skin: '#3a4a8a', skinSh: '#22285a', cloth: '#e6b02a', clothSh: '#a0741a', sash: '#c41e3a', hair: '#0a0a14' },   // A: deep blue, yellow pitambara, red sash
  krishna_b: { kind: 'man', god: true, skin: '#4a6aa8', skinSh: '#2a3e72', cloth: '#f0c84a', clothSh: '#b08a2a', sash: '#2a8a6a', hair: '#0a0a14' },   // B: lighter sky-blue, gold-yellow, green sash
  krishna_c: { kind: 'man', god: true, skin: '#3a3450', skinSh: '#221e34', cloth: '#e6b02a', clothSh: '#a0741a', sash: '#e6dcc4', hair: '#0a0a14' },   // C: dusky blue-black (shyama), yellow, ivory sash
  arjuna_a:  { kind: 'man', god: true, bow: true, skin: '#c99d7c', skinSh: '#8c6a78', cloth: '#efe2c4', clothSh: '#b0a088', sash: '#2a5a9a', hair: '#0e0c18' },   // A: ivory + blue sash, crowned, bow
  arjuna_b:  { kind: 'man', god: true, bow: true, skin: '#a87a58', skinSh: '#6c4c48', cloth: '#2a5a9a', clothSh: '#16325a', sash: '#e6b450', hair: '#0e0c18' },   // B: darker skin (Arjuna is dark in the text), royal blue + gold
  arjuna_c:  { kind: 'man', bow: true, skin: '#b88a66', skinSh: '#7a5a54', cloth: '#e0d6c0', clothSh: '#a09682', sash: '#a8301e', hair: '#0e0c18' },             // C: warrior, no crown, ivory + red sash
  draupadi_a: { kind: 'woman', skin: '#a87a5c', skinSh: '#6e4c4a', cloth: '#b4201c', clothSh: '#6e1420', border: '#e6b450', blouse: '#e6b450', hair: '#0d0a16' },   // A: dusky skin, red sari, gold border
  draupadi_b: { kind: 'woman', skin: '#b8886a', skinSh: '#7a5858', cloth: '#5a1a5a', clothSh: '#360e36', border: '#e6b450', blouse: '#e6b450', hair: '#0d0a16' },   // B: plum-purple sari, gold
  draupadi_c: { kind: 'woman', skin: '#9a6c50', skinSh: '#62443e', cloth: '#d86a2a', clothSh: '#9a4418', border: '#2a5a8a', blouse: '#2a5a8a', hair: '#0d0a16' },   // C: darker skin, saffron-orange sari, blue border
  bhima_a:   { kind: 'man', god: true, skin: '#b07a52', skinSh: '#724e40', cloth: '#7a2a1a', clothSh: '#4a160e', sash: '#e6b450', hair: '#0e0c18' },   // A: crowned, maroon + gold, mace
  bhima_b:   { kind: 'man', skin: '#9a6a48', skinSh: '#62443a', cloth: '#d88a1e', clothSh: '#9a5a14', sash: '#7a2a1a', hair: '#0e0c18' },             // B: no crown, saffron + maroon, mace
  bhima_c:   { kind: 'man', god: true, sage: true, skin: '#a87450', skinSh: '#6a4a3c', cloth: '#2a4a3a', clothSh: '#162a20', sash: '#c8a040', hair: '#0e0c18' },   // C: crowned + black beard, dark green + gold
});
// Krishna's peacock feather in the crown, over a figure's head centre HC
function peacockFeather(c, HC, s, t = 0) {
  const [x, y] = HC, sw = Math.sin(t * 1.4) * 0.04, bx = x + s * 0.012, by = y - s * 0.095;
  c.save(); c.translate(bx, by); c.rotate(0.28 + sw);
  stroke(c, 0, 0, 0, -s * 0.12, s * 0.004, '#3a6a3a');
  for (let i = 0; i < 9; i++) { const yy = -s * 0.02 - i * s * 0.011; stroke(c, 0, yy, -s * 0.026, yy - s * 0.01, s * 0.003, '#4a8a4a', 0.8); stroke(c, 0, yy, s * 0.026, yy - s * 0.01, s * 0.003, '#4a8a4a', 0.8); }
  dab(c, 0, -s * 0.115, s * 0.026, s * 0.034, 0, '#1a6a5a'); dab(c, 0, -s * 0.112, s * 0.017, s * 0.023, 0, '#e6b02a'); dab(c, 0, -s * 0.11, s * 0.011, s * 0.015, 0, '#1a3a8a'); dab(c, 0, -s * 0.108, s * 0.005, s * 0.007, 0, '#0a0a20');
  c.restore();
}
// Bhima's mace (gada), held upright at hand position h
function gada(c, h, s) {
  const [x, y] = h; stroke(c, x, y + s * 0.05, x, y - s * 0.22, s * 0.014, '#8a6a2a');
  dab(c, x, y - s * 0.27, s * 0.055, s * 0.065, 0, '#c8962a'); dab(c, x - s * 0.015, y - s * 0.285, s * 0.022, s * 0.03, 0, '#f0d080', 0.7);
  for (let i = -2; i <= 2; i++) stroke(c, x + i * s * 0.02, y - s * 0.215, x + i * s * 0.024, y - s * 0.325, s * 0.004, '#8a5a14', 0.6);
}
Object.assign(CH, { krishna: CH.krishna_a, arjuna: CH.arjuna_b, draupadi: CH.draupadi_a, bhima: CH.bhima_a });
// props (LOOK smooth v6, owner Dec 6 2026 "do all 14"): Bhima + Hanuman ji carry a mace, Lord Krishna's flute sits in his sash
['bhima_a', 'bhima_b', 'bhima_c'].forEach(k => { CH[k].mace = true; }); ['krishna_a', 'krishna_b', 'krishna_c'].forEach(k => { CH[k].flute = true; });   // owner's picks, Dec 5 2026 (M04–M06)
// the boy Shri Krishna of Vraja (owner's pick, Dec 11 2026, M11 look B): krishna_a's colours and flute, no crown (gold band); draw a peacock
// feather in the top-knot (peacockFeather at HC + [0, 0.045 s]) and draw him at ~0.84x the grown-ups
CH.krishna_young = Object.assign({}, CH.krishna_a, { god: false });

// Hanuman ji: the Ramayana series' locked look (A07: crowned, red-orange, red cloth), same figure in the Mahabharata (M05)
Object.assign(CH, { hanuman: { kind: 'man', vanara: true, crown: true, mace: true, skin: '#c8743a', skinSh: '#86482a', muzzle: '#f2d4a8', cloth: '#b4201c', clothSh: '#6e1420', sash: '#e6b450', hair: '#a85a24' } });

// M07–M10 painted cast (Dec 6 2026, restyle from the Flow cut to the M05 look). Majors follow their approved looks
// (series.json → character_looks.<name>.desc); minors are Claude's picks.
Object.assign(CH, {
  abhimanyu: { kind: 'man', god: true, bow: true, skin: '#c49a74', skinSh: '#86624e', cloth: '#2a4a8a', clothSh: '#162a52', sash: '#e8902a', hair: '#0e0c18' },   // approved: young prince, blue + saffron, gold, bow
  abhimanyu_boy: { kind: 'man', band: true, bow: true, skin: '#c8a07a', skinSh: '#8a6852', cloth: '#2a4a8a', clothSh: '#162a52', sash: '#e8902a', hair: '#0e0c18' },  // the same boy before the war: a gold band, no crown
  drona: { kind: 'monk', sage: true, elder: true, bow: true, skin: '#b88a66', skinSh: '#7a5a4c', cloth: '#d8782a', clothSh: '#94481a', hair: '#ece6dc' },   // approved: elder brahmin warrior, white beard, saffron, great bow
  yudhishthira: { kind: 'man', god: true, sage: true, skin: '#c49a78', skinSh: '#86664e', cloth: '#efe6cc', clothSh: '#b4a688', sash: '#e6b450', hair: '#141018' },   // approved: calm king, black beard, ivory + gold
  duryodhana: { kind: 'man', god: true, mace: true, skin: '#c0906a', skinSh: '#82604c', cloth: '#6a1424', clothSh: '#3a0a14', sash: '#1a1418', hair: '#0e0c14' },   // approved: crown prince, maroon + black, gold mace
  subhadra: { kind: 'woman', skin: '#dcae8c', skinSh: '#a07a74', cloth: '#e0a030', clothSh: '#a06a1a', border: '#b8261e', blouse: '#b8261e', hair: '#0d0a16' },   // minor (Claude): saffron-gold sari, red border
  kaurava: { kind: 'man', plain: true, skin: '#a87a58', skinSh: '#6c4c40', cloth: '#5a1a22', clothSh: '#340e14', sash: '#8a6a3a', hair: '#0e0c14' },   // minor: a Kaurava soldier (crowds)
  arjuna_brahmin: { kind: 'man', plain: true, skin: '#a87a58', skinSh: '#6c4c48', cloth: '#efe6cc', clothSh: '#b4a688', sash: '#d8782a', hair: '#0e0c18' },   // Arjuna in a brahmin's guise (1.179): ivory + saffron, no crown, the approved face colours
  shalya: { kind: 'man', god: true, sage: true, skin: '#c8966e', skinSh: '#8a6450', cloth: '#3a3a7a', clothSh: '#20204a', sash: '#e6b450', hair: '#2a2228' },   // minor (Claude): king of Madra, greying beard, indigo + gold
  suitor: { kind: 'man', god: true, skin: '#c49470', skinSh: '#86624e', cloth: '#7a4a1a', clothSh: '#4a2a0e', sash: '#e6b450', hair: '#0e0c14' },   // minor: a suitor king (bronze + gold)
  nakula: { kind: 'man', god: true, skin: '#c89a76', skinSh: '#8a6850', cloth: '#2a7a7a', clothSh: '#164a4a', sash: '#e6b450', hair: '#0e0c18' },   // minor (Claude): the twin, teal + gold
  sahadeva: { kind: 'man', god: true, skin: '#c49672', skinSh: '#86644c', cloth: '#4a7a2a', clothSh: '#2a4a16', sash: '#e6b450', hair: '#0e0c18' },   // minor (Claude): the twin, leaf green + gold
  servant: { kind: 'man', plain: true, skin: '#a87a58', skinSh: '#6c4c40', cloth: '#e8dcc0', clothSh: '#a89a7e', sash: '#8a5a2a', hair: '#0e0c14' },   // minor: a palace servant
  maid: { kind: 'woman', plain: true, skin: '#c8987a', skinSh: '#8a6460', cloth: '#d86a86', clothSh: '#9a3e5a', border: '#e6b450', blouse: '#e6b450', hair: '#0d0a16' },   // minor: a lady of the palace
  dhrita: { kind: 'man', god: true, sage: true, elder: true, skin: '#c8946c', skinSh: '#8a5e52', cloth: '#7a2a4a', clothSh: '#4a1630', sash: '#e6b450', hair: '#ece6dc' },   // the blind king (as M05)
  jayadratha: { kind: 'man', god: true, skin: '#c0926c', skinSh: '#80604c', cloth: '#1e5a3a', clothSh: '#0e3422', sash: '#e6b450', hair: '#0e0c18' },   // minor (Claude): king of Sindhu, dark green + gold
});
// a soldier of the formation, small and simple (crowds): body, round shield, spear with a glint
function soldier(c, x, y, s, t, seed = 0, o = {}) {
  const col = o.col || '#2a1a22', sh = o.shield || '#8a6a3a', sw = Math.sin(t * 1.6 + seed) * 0.02;
  dab(c, x, y - s * 0.45, s * 0.16, s * 0.42, sw, col); dab(c, x + s * 0.02, y - s * 0.98, s * 0.11, s * 0.12, 0, col);
  dab(c, x + s * 0.02, y - s * 1.08, s * 0.1, s * 0.05, 0, o.helm || '#6a5a4a', 0.9);
  stroke(c, x + s * 0.18, y - s * 0.05, x + s * 0.22 + sw * s, y - s * 1.55, s * 0.035, '#3a2a1a', 0.9);
  dab(c, x + s * 0.22 + sw * s, y - s * 1.6, s * 0.04, s * 0.09, 0, '#d8d0c0', 0.9);
  dab(c, x - s * 0.1, y - s * 0.55, s * 0.2, s * 0.2, 0, sh); dab(c, x - s * 0.13, y - s * 0.6, s * 0.07, s * 0.07, 0, '#f0d080', 0.6);
}
// the chakravyuha: soldiers on a closing spiral, seen from above-and-in-front (cx, cy centre on the ground, R outer radius);
// prog 0..1 = how much of it has formed (from the centre out); gapA = the entrance (left open at the outer end)
function vyuha(c, cx, cy, R, t, prog = 1, o = {}) {
  const N = o.n || 150, turns = o.turns || 2.6, k = o.flat || 0.34, pts = [];
  for (let i = 0; i < N; i++) { const a = i / N; if (1 - a > prog) continue; const th = a * turns * TAU + (o.rot || 0), r = R * (0.12 + 0.88 * a);
    if (a > 0.94) continue;   // the gate
    pts.push([cx + Math.cos(th) * r, cy + Math.sin(th) * r * k, i]); }
  pts.sort((p, q) => p[1] - q[1]);
  const base = o.s || 46;
  pts.forEach(([x, y, i]) => soldier(c, x, y, base * (0.6 + 0.5 * (y - cy + R * k) / (2 * R * k)), t, i, o));
  if (o.ring) { c.save(); c.globalCompositeOperation = 'lighter'; for (let i = 0; i < 90; i++) { const a = i / 90, th = a * turns * TAU + (o.rot || 0), r = R * (0.12 + 0.88 * a); dab(c, cx + Math.cos(th) * r, cy + Math.sin(th) * r * k, 6, 6, 0, '#ffd27a', 0.5 * o.ring); } c.restore(); }
}
// a glowing drawing of the spiral in the air (Arjuna explaining it): k = how much is drawn; fade = the unfinished rest
function spiralGlyph(c, cx, cy, R, k, t, o = {}) {
  const turns = 2.6, N = 220; c.save(); c.globalCompositeOperation = 'lighter';
  for (let i = 0; i < N; i++) { const a = 1 - i / N, th = a * turns * TAU, r = R * (0.12 + 0.88 * a), x = cx + Math.cos(th) * r, y = cy + Math.sin(th) * r * (o.flat || 0.8);
    const on = i / N < k, al = on ? 0.75 : (o.ghost || 0) * (i % 6 < 3 ? 1 : 0);
    if (al > 0) dab(c, x, y, on ? 7 : 4, on ? 7 : 4, 0, on ? (o.col || '#ffd27a') : '#9ab0ff', al); }
  if (k > 0 && k < 1) { const a = 1 - k, th = a * turns * TAU, r = R * (0.12 + 0.88 * a); glow(c, cx + Math.cos(th) * r, cy + Math.sin(th) * r * (o.flat || 0.8), 40, '#fff0c0', 0.6 + 0.2 * Math.sin(t * 8)); }
  c.restore();
}

// RICH look (LOOK=rich, owner trial Dec 22 2026): each figure's own face, crown, build and jewellery (read only by engine/art/rich.js).
// The colours stay the approved ones; the faces are proposals until the owner picks.
CH.karna_a.rich = { face: 'karna', jaw: 1.25, build: 1.14, brow: 1.2, nose: 1.1, beard: 'stubble', mous: 1, crown: 'low', ear: 'sun', armor: true, tilak: 'sun', gem: '#d8401a', scarf: '#8a1a1e' };
CH.surya_a.rich = { jaw: 1.1, build: 1.08, brow: 1, eye: 1.05, mous: 1.5, crown: 'sun', ear: 'drop', tilak: 'sun', gem: '#e8501c', iris: '#8a4a10', hairCurl: 0.8 };
CH.krishna_a.rich = { jaw: 0.86, round: 0.9, build: 0.98, eye: 1.16, brow: 0.85, lip: 1.12, crown: 'mor', ear: 'makara', tilak: 'u', garland: 'flowers', hairCurl: 1 };
