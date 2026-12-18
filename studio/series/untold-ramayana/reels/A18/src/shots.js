// ===== A18 SHORT40 v2 (owner, Dec 3 2026): clear 40 s version; full version in shots_full.js =====
// ===== Reel A18 — "No Swayamvara at the Bow" — 13 shots (CE Bala 1.65-66, 1.72.17, 1.73-75; Ramcharitmanas Bal Kand) — for Vivah Panchami =====
// Sita is vīryaśulkā: her bride-price is valour (1.65.15); kings came EARLIER, couldn't even grasp the bow (1.65.16-20), besieged Mithila a year (1.65.21-23);
// Rama came with Vishvamitra only to SEE it (1.65.5-6); "I'll touch it, try to lift and draw it" (1.66.14); playfully strung, drawn, broken in the middle (1.66.15-17);
// thunder, all fall but four (1.66.18-19). No varmala in 1.65-72. Parashurama meets them on the road home after the wedding (1.73-75).
// The popular scene (assembly of kings, jayamala, Parashurama storming in) is Tulsidas's, told with devotion; shown in memory-gold.
// opening śloka (CE 1.72.17, the kanyadaan), Devanagari copied from the CE page
const SLOKA = {"lines": ["इयं सीता मम सुता सहधर्मचरी तव ।", "प्रतीच्छ चैनां भद्रं ते पाणिं गृह्णीष्व पाणिना ॥"], "ref": "BALA KANDA 1.72.17", "en": "“This is Sita, my daughter, your companion in dharma. Accept her; may you be blessed. Take her hand in your hand.”"};
const MANAS = { source: 'RAMCHARITMANAS', ref: 'BAL KAND · BEFORE DOHA 264', lines: ['गावहिं छबि अवलोकि सहेली।', 'सियँ जयमाल राम उर मेली॥'], translit: 'Gāvahiṃ chabi avaloki sahelī, siyaṃ jayamāla rāma ura melī',
  en: '“Seeing the beauty, her friends sing; Sita places the victory garland on Rama\'s chest.”' };
const VAL = { band: 'तद्बभञ्ज धनुर्मध्ये नरश्रेष्ठो महायशाः', source: 'VALMIKI RAMAYANA', ref: 'BALA KANDA 1.66.17 · CRITICAL EDITION', lines: ['आरोपयित्वा मौर्वीं च पूरयामास वीर्यवान् ।', 'तद्बभञ्ज धनुर्मध्ये नरश्रेष्ठो महायशाः ॥'],
  translit: 'āropayitvā maurvīṃ ca pūrayāmāsa vīryavān, tad babhañja dhanur madhye naraśreṣṭho mahāyaśāḥ', en: '“Having strung it, the mighty one drew it full, and that best of men broke the bow in the middle.”' };

function buildScenes() { BG.mit = buildMithila(); BG.war = buildBattlefield(); BG.dawn = buildDawn(); BG.ms = buildManuscript(); }
const F = MIT_FLOOR;
const L_DAY = { rim: '#fff0c8', rimA: 0.7, dir: 1, tint: '#6a4a2a', tintA: 0.08 };
const MEMORY = { rim: '#ffe0a0', rimA: 0.7, dir: 1, tint: '#c89a5a', tintA: 0.35 };
const KING = { kind: 'man', god: true, skin: '#c8987a', skinSh: '#8c6a62', cloth: '#5a2a6a', clothSh: '#341840', sash: '#e6b450', hair: '#1a1418' };
const KING2 = Object.assign({}, KING, { cloth: '#2a5a4a', clothSh: '#183a30', skin: '#b88a6a' });
const memoryTint = (ctx, a = 1) => { ctx.fillStyle = rgba('#c89a5a', 0.2 * a); ctx.fillRect(0, 0, W, H); };
const label = (c, s, y, q, col = C_GOLD, size = 96) => { if (q > 0) textFit(c, s, 540, y + (1 - q) * 18, { size, weight: 900, color: col, ls: 8, alpha: q, stroke: 10, shadow: 32 }, 1000); };
const sub = (c, s, y, q, col = C_IVORY) => { if (q > 0) text(c, s, 540, y, { size: 38, font: 'Montserrat', weight: 800, color: col, ls: 5, alpha: q, stroke: 6, shadow: 20 }); };
const cardLines = (c, sh, u, at, y0 = 430, gap = 124, size = 104) => (sh.card || []).forEach(([s, col], i) => { const a = at(i), q = ease(u, a - 0.05, a + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 1000); });
// the popular scene: Sita garlands Rama before an assembly of kings (memory gold)
function garlandScene(c, t, k) {
  [[120, F - 60, 380, KING], [960, F - 60, 380, KING2], [240, F - 120, 320, KING2], [840, F - 120, 320, KING]].forEach(([x, y, s, ch]) => drawFigure(c, ch, P({ eye: blink(t + x, 5), smile: 0.1, gaze: [x < 540 ? 0.5 : -0.5, 0] }), { x, y, s, face: x < 540 ? 1 : -1 }, MEMORY));
  drawFigure(c, CH.rama, P({ aN: [0.06, 0.16], aF: [0.05, 0.2], eye: blink(t, 5), smile: 0.6, gaze: [0.5, 0] }), { x: 430, y: F + 120, s: 640, face: 1 }, MEMORY);
  const fS = drawFigure(c, CH.sita, P({ aN: [0.2, lerp(0.1, -0.12, k)], aF: [0.2, lerp(0.12, -0.1, k)], handN: 'hold', handF: 'hold', eye: blink(t, 4), smile: 0.6, gaze: [-0.5, -0.1], head: 0.1 }), { x: 680, y: F + 120, s: 600, face: -1 }, MEMORY);
  // the garland: an arc of flowers between Sita's hands, moving onto Rama's shoulders as k -> 1
  const gx = lerp((fS.handN[0] + fS.handF[0]) / 2, 455, k), gy = lerp((fS.handN[1] + fS.handF[1]) / 2, F + 120 - 640 * 0.68, k);
  for (let i = 0; i < 14; i++) { const a = Math.PI * (0.1 + 0.8 * i / 13); dab(c, gx + Math.cos(a) * 70, gy + Math.sin(a) * 70, 11, 9, 0, ['#f4a6bc', '#f6d27a', '#ffffff', '#e8607a'][i % 4], 0.95); }
}
// the bow lifted by Rama: figure first, then the bow across his raised hands
function ramaWithBow(c, x, y, s, t, lift, strung, brk, light) {
  const f = drawFigure(c, CH.rama, P({ aN: [lerp(0.16, 0.06, lift), lerp(0.14, -0.4, lift)], aF: [lerp(0.16, 0.16, lift), lerp(0.14, -0.38, lift)], handN: 'hold', handF: 'hold', eye: blink(t, 5), smile: 0.4, brow: 0.2, gaze: [0.2, -0.3 * lift] }), { x, y, s, face: 1 }, light);
  shivaBow(c, (f.handN[0] + f.handF[0]) / 2, Math.min((f.handN[1] + f.handF[1]) / 2 - 10, y - s * (0.85 + 0.12 * lift)), s * 0.7, lerp(0.15, -0.05, lift), t, brk, strung);
}

const SHOTS = {
  1(ctx, u, p, sh, t, post) {
    mithila(ctx, BG.mit, { z: lerp(1.05, 1.22, sm(p)), y: lerp(60, 110, sm(p)) }, t, c => garlandScene(c, t, ease(u, 0.4, 2.2)));   // v7: push into the garland moment
    memoryTint(ctx); ctx.fillStyle = rgba('#05061a', 0.3); ctx.fillRect(0, 0, W, H);
    post.ui = c => cardLines(c, sh, u, i => TL.short ? -1 : 0.15 + i * 0.3, 430, 124, 108);
  },
  // 2 — Ramcharitmanas: the jayamala line as a verse band over the assembly (backdrop 103)
  2(ctx, u, p, sh, t, post) { quoteCard(ctx, u, sh, t, post, Object.assign({ enAt: 0.4 }, sh.quote)); },
  3(ctx, u, p, sh, t, post) {
    mithila(ctx, BG.mit, { z: lerp(1.15, 1.35, sm(p)), y: lerp(400, 470, sm(p)) }, t, c => { glow(c, 540, F - 40, 420, '#ffd890', 0.18 + 0.06 * Math.sin(t * 2)); bowChest(c, 540, F + 120, 300, 0); });   // v7: the camera moves to Lord Shiva's bow
    ctx.fillStyle = rgba('#05061a', 0.3); ctx.fillRect(0, 0, W, H);
    post.ui = c => cardLines(c, sh, u, i => [0.3, 1.6][i], 430, 124, 108);
  },
  4(ctx, u, p, sh, t, post) {
    const m = mouthEnv(sh, u), cam = { z: lerp(1.3, 1.44, sm(p)), x: lerp(40, -60, sm(p)), y: 240 };   // v7: push in on King Janaka's vow
    mithila(ctx, BG.mit, cam, t, c => {
      drawFigure(c, CH.vishva, P({ sit: 1, aN: [0.1, 0.18], aF: [0.08, 0.2], eye: blink(t, 6), smile: 0.2, gaze: [-0.5, 0] }), { x: 830, y: F + 100, s: 560, face: -1 }, L_DAY);
      const jp = P({ aN: [0.22, -0.02], handN: 'palm', aF: [0.06, 0.14], eye: blink(t, 4), brow: 0.2, smile: 0.25, mouth: m * 0.8, gaze: [0.5, 0] }); jp.head += Math.sin(u * 9) * 0.012 * (m > 0.1 ? 1 : 0);
      drawFigure(c, CH.janaka, jp, { x: 360, y: F + 130, s: 680, face: 1 }, L_DAY);
    });
    post.ui = c => { const q = ease(u, 0.4, 0.8) * (1 - ease(u, sh.dur - 0.6, sh.dur)); if (q > 0) { text(c, 'VĪRYAŚULKĀ', 540, 360, { size: 84, weight: 900, color: C_GOLD, ls: 6, alpha: q, stroke: 9, shadow: 30 }); sub(c, 'HER BRIDE-PRICE IS VALOUR', 430, q); } };
  },
  5(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 4), qa = Math.max(0.1, st[1] - 0.25);
    if (u >= qa) return quoteCard(ctx, u - qa, sh, t, post, Object.assign({ enAt: st[3] - qa }, VAL));
    const lift = ease(u, 0.4, qa - 0.2); post.divine = 0.5 * lift; sfxAt(0.4, 'bless', { g: 0.7 });   // v7: the bow rises as if in play
    mithila(ctx, BG.mit, { z: 1.12 + 0.1 * sm(lift), y: 120 + 60 * sm(lift) }, t, c => {
      for (let i = 0; i < 18; i++) { const x = 40 + i * 60, y = F - 40 - (i % 3) * 18; dab(c, x, y, 20, 26, 0, '#3a2418', 0.8); dab(c, x, y - 34, 13, 13, 0, '#5a3a28', 0.9); }   // the watching crowd
      ramaWithBow(c, 540, F + 200, 680, t, lift, 0, 0, L_DAY);
    });
    post.ui = c => sub(c, 'THOUSANDS WATCHING', 380, ease(u, 0.3, 0.7), C_GOLD);
  },
  6(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 3);
    mithila(ctx, BG.mit, { z: lerp(1.2, 1.3, sm(p)), x: lerp(0, 40, sm(p)), y: 200 }, t, c => {
      drawFigure(c, CH.janaka, P({ aN: [0.2, 0.04], handN: 'palm', aF: [0.18, 0.06], handF: 'palm', eye: blink(t, 5), smile: 0.6, gaze: [0.5, 0.1] }), { x: 180, y: F + 120, s: 560, face: 1 }, L_DAY);
      drawFigure(c, CH.sita, P({ aN: [0.14, 0.1], aF: [0.1, 0.14], eye: blink(t, 4), smile: 0.6, gaze: [0.4, 0] }), { x: 520, y: F + 180, s: 600, face: 1 }, L_DAY);
      drawFigure(c, CH.rama, P({ aN: [0.16, 0.1], aF: [0.05, 0.2], eye: blink(t, 5), smile: 0.6, gaze: [-0.5, 0] }), { x: 800, y: F + 200, s: 640, face: -1 }, L_DAY);
      petals(c, t, 7, 30, ease(u, 0.2, 1.2));
    });
    ctx.fillStyle = rgba('#05061a', 0.3); ctx.fillRect(0, 0, W, H);
    post.ui = c => cardLines(c, sh, u, i => i === 0 ? st[0] : st[1] + (i - 1) * 1.3, 380, 112, 96);
  },
  7(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
  103(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), qa = Math.max(0.1, st[1] - 0.3);
    if (u >= qa) return quoteCard(ctx, u - qa, sh, t, post, Object.assign({ enAt: Math.max(3, sh.dur - qa - 4.5) }, MANAS));
    mithila(ctx, BG.mit, { z: 1.1, y: 60 }, t, c => garlandScene(c, t, ease(u, 0.3, qa)));
    memoryTint(ctx); post.ui = c => sub(c, 'RAMCHARITMANAS · GOSWAMI TULSIDAS', 380, ease(u, 0.1, 0.5), C_GOLD);
  },
  105(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), brk = ease(u, 0.0, 0.8), hit = ease(u, 0.05, 0.15) * (1 - ease(u, 0.15, 1.2)), fall = ease(u, st[1] - 0.3, st[1] + 0.6);
    post.flash = 0.7 * hit; post.flashCol = '#fff4d0'; post.divine = 0.6 * (1 - ease(u, 0.3, 2.5)); post.shock = [{ x: 560, y: F - 260, k: u / 0.9 }, { x: 560, y: F - 260, k: (u - 0.3) / 0.9, a: 0.6 }]; sfxAt(0.05, 'thunder', { g: 1 });   // v7: the bow breaks with a thunderclap
    const shake = (1 - ease(u, 0.2, 2.0)) * 14, cam = { z: 1.12, x: Math.sin(t * 60) * shake, y: 120 + Math.cos(t * 53) * shake };
    mithila(ctx, BG.mit, cam, t, c => {
      for (let i = 0; i < 18; i++) { const x = 40 + i * 60, y = F - 40 - (i % 3) * 18; c.save(); c.translate(x, y); c.rotate(fall * (i % 2 ? 1.3 : -1.3)); dab(c, 0, 0, 20, 26, 0, '#3a2418', 0.8); dab(c, 0, -34, 13, 13, 0, '#5a3a28', 0.9); c.restore(); }
      drawFigure(c, CH.vishva, P({ eye: 1, smile: 0.2, gaze: [0.5, 0] }), { x: 120, y: F + 140, s: 540, face: 1 }, L_DAY);
      drawFigure(c, CH.janaka, P({ eye: 1, browUp: 1, smile: 0.4, gaze: [0.5, 0] }), { x: 920, y: F + 140, s: 560, face: -1 }, L_DAY);
      drawFigure(c, CH.lak, P({ eye: blink(t, 4), smile: 0.4, gaze: [0.5, 0] }), { x: 300, y: F + 200, s: 580, face: 1 }, L_DAY);
      ramaWithBow(c, 560, F + 220, 660, t, 1, 0, brk, L_DAY);
    });
    post.ui = c => label(c, 'IT BROKE IN THE MIDDLE', 400, ease(u, 0.6, 1.0) * (1 - ease(u, st[1] - 0.3, st[1])), C_GOLD, 84);
  },
};
