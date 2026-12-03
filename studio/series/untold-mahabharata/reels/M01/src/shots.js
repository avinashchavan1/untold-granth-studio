// ===== Reel M01 — "The Girl Kansa Could Not Kill" — 13 shots (Harivamsha 47–48, 65; Bhagavata 10.4.8–12) =====
// Bhagavata: she slips up from Kansa's hands and warns him (10.4.12). Harivamsha: Vishnu sends Nidra (47.26–38); same night births,
// swap, Vasudeva tells Kansa (48.12, 19–21); Devaki pleads (48.25); dashed on the stone, not crushed, flies up (48.28); blue and
// yellow, laughs (48.30, 33); her vow (48.34–35); Indra's sister Kaushiki, the Vindhya, Shumbha and Nishumbha (47.47–49; 65.51).
// Looks: owner's picks (series.json → character_looks): devi (8 arms), kansa, devaki, vasudeva. No gore: the vow is heard, not shown.
const SLOKA = {"lines": ["तस्मात्तवान्तकालेऽहं कृष्यमाणस्य शत्रुणा ।", "पाटयित्वा करैर्देहमुष्णं पास्यामि शोणितम् ॥"], "ref": "HARIVAMSHA 48.35", "en": "“So at your end, when your enemy drags you, I will tear your body open with my hands and drink your warm blood.”"};
const QBH = { source: 'SRIMAD BHAGAVATAM', ref: '10.4.12 · A PURANA OF DEVOTION', lines: ['किं मया हतया मन्द जातः खलु तवान्तकृत् ।', 'यत्र क्व वा पूर्वशत्रुर्मा हिंसीः कृपणान् वृथा ॥'],
  translit: 'kiṁ mayā hatayā manda jātaḥ khalu tavānta-kṛt, yatra kva vā pūrva-śatrur mā hiṁsīḥ kṛpaṇān vṛthā',
  en: '“Fool, what use is killing me? Your killer is already born somewhere. Do not kill the helpless for nothing.”' };
const QHV = { source: 'THE HARIVAMSHA', ref: '48.34 · CRITICAL EDITION', lines: ['कंस कंस विनाशाय यदहं घातिता त्वया ।', 'सहसा च समुत्क्षिप्य शिलायां विनिपातिता ॥'],
  translit: 'kaṃsa kaṃsa vināśāya yad ahaṃ ghātitā tvayā, sahasā ca samutkṣipya śilāyāṃ vinipātitā',
  en: '“Kansa, Kansa: to your own ruin you had me killed, snatched up and dashed against a stone.”' };

function buildScenes() { BG.pal = buildPalace(); BG.dawn = buildDawn(); BG.door = buildDoorway('night'); BG.ms = buildManuscript(); }
const L_LAMPM = { rim: '#ffc878', rimA: 0.9, dir: 1, tint: '#3a1830', tintA: 0.18 };
const L_NIGHTM = { rim: '#b8c8ff', rimA: 0.7, dir: -1, tint: '#0e1236', tintA: 0.35 };
const L_DEVI = { rim: '#fff0c0', rimA: 1.0, dir: 1, tint: '#2a1a40', tintA: 0.04 };
const L_DAWNM = { rim: '#ffd8a0', rimA: 0.9, dir: 1, tint: '#4a2a3a', tintA: 0.08 };
const PF = PAL_FLOOR;
const dim = (ctx, a = 0.3) => { ctx.fillStyle = rgba('#05061a', a); ctx.fillRect(0, 0, W, H); };
const label = (c, s, y, q, col = C_GOLD, size = 104) => { if (q > 0) textFit(c, s, 540, y + (1 - q) * 18, { size, weight: 900, color: col, ls: 8, alpha: q, stroke: 10, shadow: 32 }, 980); };
const sub = (c, s, y, q, col = C_IVORY) => { if (q > 0) text(c, s, 540, y, { size: 40, font: 'Montserrat', weight: 800, color: col, ls: 5, alpha: q, stroke: 6, shadow: 20 }); };
const cards = (c, sh, u, st, y0 = 450, gap = 124, size = 104) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const kansa = (c, pose, x, s = 660, face = 1, light = L_LAMPM) => drawFigure(c, CH.kansa, P(Object.assign({ eye: 1, gaze: [0.4, 0], brow: 0.4, smile: -0.05 }, pose)), { x, y: PF, s, face }, light);
const devaki = (c, pose, x, s = 560, face = -1, light = L_LAMPM) => drawFigure(c, CH.devaki, P(Object.assign({ eye: 1, gaze: [-0.4, 0] }, pose)), { x, y: PF - 8, s, face }, light);
const vasu = (c, pose, x, y, s = 620, face = 1, light = L_NIGHTM) => drawFigure(c, CH.vasudeva, P(Object.assign({ eye: 1, gaze: [0.4, 0] }, pose)), { x, y, s, face }, light);
const pal = (ctx, cam, t, mid) => { const bg = BG.pal; palace(ctx, bg, cam, t, mid); drawLayer(ctx, cam, bg.fg); };
function nightSky(ctx, t, a = 1) {      // deep night with stars (over any scene)
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, rgba('#05061a', 0.95 * a)); g.addColorStop(0.6, rgba('#141436', 0.8 * a)); g.addColorStop(1, rgba('#1a1430', 0.6 * a)); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  for (let i = 0; i < 140; i++) { const x = hash(i * 3.3) * W, y = hash(i * 7.1) * H * 0.75, tw = 0.5 + 0.5 * Math.sin(t * 2 + i); dab(ctx, x, y, 2 + hash(i) * 2.5, 2 + hash(i) * 2.5, 0, '#fff4d8', a * (0.3 + 0.6 * tw)); }
}
function rays(c, x, y, r, t, a) { for (let i = 0; i < 18; i++) { const an = i / 18 * TAU + t * 0.08; c.save(); c.globalAlpha = a * 0.18; c.strokeStyle = '#ffe8a8'; c.lineWidth = 14; c.beginPath(); c.moveTo(x, y); c.lineTo(x + Math.cos(an) * r, y + Math.sin(an) * r); c.stroke(); c.restore(); } }
const devi = (c, x, y, s, t, o = {}) => drawDevi(c, 'devi', x, y, s, o.face || 1, o.light || L_DEVI, Object.assign({ t, arms: 8 }, o));

const SHOTS = {
  // 1 — hook: Kansa below in the lamp-lit palace; above, the goddess appears in the night sky; card
  1(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 3), cam = { z: lerp(1.15, 1.22, p), x: 0, y: 200 }, rise = ease(u, st[1] - 0.3, st[1] + 1.2);
    pal(ctx, cam, t, c => kansa(c, { head: -0.12 * rise, gaze: [0.2, -0.6 * rise], brow: lerp(0.4, 0.8, rise), eye: blink(t, 4) * lerp(1, 1.2, rise) }, 360));
    nightSky(ctx, t, 0.55 * rise);
    if (rise > 0) { ctx.save(); ctx.globalAlpha = rise; rays(ctx, 720, 620, 520, t, rise); devi(ctx, 720, 1000, 560, t, { laugh: 0.3, face: -1 }); ctx.restore(); }
    dim(ctx, 0.2);
    post.ui = c => cards(c, sh, u, TL.short ? [-0.4, -0.4] : [0.15, st[2]], 300, 120, 104);   // SHORT40: the whole hook card from frame 1
  },
  2(ctx, u, p, sh, t, post) { slokaSource(ctx, u, p, sh, t, post, SLOKA); },
  // 3 — the Bhagavata's telling on a quote card
  3(ctx, u, p, sh, t, post) { const st = sentenceStarts(sh, 3); quoteCard(ctx, u, sh, t, post, Object.assign({ enAt: TL.short ? 0.4 : st[2] }, QBH)); },
  // 4 — Harivamsha: Vishnu sends Nidra (47.26–38): a star of light descends through the night toward a lamp-lit house
  4(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 3), bg = BG.door, cam = { z: lerp(1.02, 1.1, p), y: 20 }, fall = ease(u, st[1] - 0.5, sh.dur - 0.8);
    drawLayer(ctx, cam, bg.sky); nightSky(ctx, t, 0.6); drawLayer(ctx, cam, bg.hut); drawLayer(ctx, cam, bg.fg);
    const sx = lerp(820, 560, fall), sy = lerp(260, 1050, fall);
    glow(ctx, sx, sy, 260, '#9ab0ff', 0.45); glow(ctx, sx, sy, 70, '#ffffff', 0.7);
    for (let i = 1; i < 10; i++) glow(ctx, sx + i * 26 * (1 - fall * 0.3), sy - i * 70, 40, '#c8d4ff', 0.25 * (1 - i / 10));
    dim(ctx, 0.15);
    post.ui = c => cards(c, sh, u, [0.3, 1.0], 430, 124, 100);
  },
  // 5 — the same night: births, the swap; Vasudeva carries the baby through the night, then goes to tell Kansa (48.12, 19–21)
  5(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), bg = BG.door, cam = { z: lerp(1.05, 1.12, p), x: lerp(-40, 40, p), y: 30 }, walk = u * 3;
    drawLayer(ctx, cam, bg.sky); nightSky(ctx, t, 0.5); drawLayer(ctx, cam, bg.hut);
    withCam(ctx, cam, 0.8, c => {
      const f = vasu(c, Object.assign(walkPose(walk, 0.24, {}), { aN: [0.16, 0.16], aF: [0.18, 0.15], eye: blink(t, 4), brow: 0.5, smile: -0.1, gaze: [0.5, 0.2] }), lerp(220, 600, p), 1430, 640);
      drawBaby(c, f.handN[0] + 10, f.handN[1] - 6, 420, u < st[1] ? '#3f5a9a' : '#d9ae90');
    });
    drawLayer(ctx, cam, bg.fg); dim(ctx, 0.12);
    post.ui = c => { sub(c, 'THE SAME NIGHT · 48.12', 430, ease(u, 0.3, 0.7) * (1 - ease(u, st[1] - 0.3, st[1])), C_GOLD); sub(c, 'THE SWAP · 48.19–21', 430, ease(u, st[1], st[1] + 0.4), C_GOLD); };
  },
  // 6 — Devaki pleads with the girl in her arms; Kansa is pleased, but does not spare her (48.25–26)
  6(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), cam = { z: lerp(1.3, 1.38, p), x: 0, y: 270 }, cold = ease(u, st[1], st[1] + 1.2);
    pal(ctx, cam, t, c => {
      kansa(c, { aN: [0.2, 0.1], handN: 'palm', smile: lerp(-0.05, 0.35, ease(u, st[1] - 0.3, st[1] + 0.5)) - 0.4 * cold, brow: lerp(0.4, 0.8, cold), eye: blink(t, 4), gaze: [0.5, 0.1] }, 380);
      const f = devaki(c, { aN: [0.14, 0.14], aF: [0.16, 0.13], head: 0.08, brow: 0.7, eye: blink(t, 3), smile: -0.2, tear: ease(u, 0.6, 2.0), gaze: [-0.5, -0.05] }, 710);
      drawBaby(c, f.handN[0] - 4, f.handN[1] - 8, 380);
    });
    dim(ctx, 0.15);
    post.ui = c => sub(c, 'SEVEN SONS KILLED · 48.25', 430, ease(u, 0.6, 1.0) * (1 - ease(u, st[1], st[1] + 0.4)), C_GOLD);
  },
  // 7 — dashed on the stone, not crushed: a white flash and a light that shoots up into the sky (48.28). No violence drawn.
  7(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 3), HIT = st[0] + 1.6, cam = { z: lerp(1.2, 1.32, p), x: 0, y: 240 }, up = ease(u, st[1], st[2] + 1.2);
    const shake = u > HIT && u < HIT + 0.5 ? (1 - map(u, HIT, HIT + 0.5)) * 16 : 0;
    pal(ctx, Object.assign({}, cam, { x: Math.sin(u * 80) * shake }), t, c => {
      blob(c, [[380, PF - 10], [420, PF - 70], [700, PF - 80], [760, PF - 10]], '#5a5060', 1, 0.3); blob(c, [[400, PF - 60], [700, PF - 72], [690, PF - 50], [420, PF - 44]], '#8a8090', 0.8, 0.3);   // the stone slab
      kansa(c, { brow: 0.8, eye: blink(t, 4) * lerp(1, 1.25, up), smile: -0.2, head: -0.15 * up, gaze: [0.2, -0.7 * up] }, 230, 600);
    });
    const ly = lerp(PF - 180, -100, Math.pow(up, 1.3));
    if (u > HIT) { glow(ctx, 560, ly, 240, '#fff0c0', 0.8); glow(ctx, 560, ly, 80, '#ffffff', 0.9); for (let i = 1; i < 12; i++) glow(ctx, 560, ly + i * 60, 50, '#ffe8a8', 0.3 * (1 - i / 12) * up); }
    dim(ctx, 0.15 + 0.15 * (1 - up));
    post.flash = 0.6 * ease(u, HIT, HIT + 0.1) * (1 - ease(u, HIT + 0.1, HIT + 0.7)); post.flashCol = '#ffffff';
    post.ui = c => label(c, 'NOT CRUSHED', 430, ease(u, st[1], st[1] + 0.4), C_GOLD, 104);
  },
  // 8 — in the sky: the goddess in blue and yellow, laughing; then she turns on Kansa (48.30, 33)
  8(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 2), cam = { z: lerp(1.0, 1.06, p), y: 0 }, bg = BG.dawn, anger = ease(u, st[1] - 0.2, st[1] + 0.8);
    drawLayer(ctx, cam, bg.sky); drawLayer(ctx, cam, bg.far); nightSky(ctx, t, 0.75);
    rays(ctx, 540, 760, 700, t, 1); devi(ctx, 540, 1400, 820, t, { laugh: 1 - anger, pose: { brow: lerp(-0.2, 0.6, anger), eye: blink(t, 3) * 1.1, mouth: 0.3 * (1 - anger) + 0.2 * mouthEnv(sh, u) } });
    drawLayer(ctx, cam, bg.fg); dim(ctx, 0.08);
    post.ui = c => sub(c, 'HARIVAMSHA 48.30 · 48.33', 330, ease(u, 0.4, 0.8), C_GOLD);
  },
  // 9 — her vow on the quote card (48.34; 48.35 read by the narrator)
  9(ctx, u, p, sh, t, post) { const st = sentenceStarts(sh, 2); quoteCard(ctx, u, sh, t, post, TL.short ? Object.assign({}, QHV, { ref: '48.35 · CRITICAL EDITION', lines: SLOKA.lines, translit: "tasmāt tavāntakāle 'haṃ kṛṣyamāṇasya śatruṇā, pāṭayitvā karair dehaṃ uṣṇaṃ pāsyāmi śoṇitam", en: SLOKA.en, enAt: 0.4 }) : Object.assign({ enAt: st[1] - 0.2 }, QHV)); },   // SHORT40: the vow verse itself (48.35)
  // 10 — who was she: Vishnu's Nidra, Indra's sister Kaushiki, on the Vindhya where she slew Shumbha and Nishumbha (48.10; 47.47–49; 65.51)
  10(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 3), bg = BG.dawn, cam = { z: lerp(1.04, 1.12, p), y: 120 }, on = TL.short ? ease(u, 0, 0.6) : ease(u, st[1] - 0.3, st[1] + 1.0);
    drawLayer(ctx, cam, bg.sky); drawLayer(ctx, cam, bg.far); drawLayer(ctx, cam, bg.mid);
    withCam(ctx, cam, 0.6, c => { if (on > 0) { c.save(); c.globalAlpha = on; glow(c, DAWN_PEAK[0] + 30, DAWN_PEAK[1] - 300, 320, '#ffe0a0', 0.4); devi(c, DAWN_PEAK[0] + 30, DAWN_PEAK[1] - 20, 420, t, { light: L_DAWNM }); c.restore(); } });
    drawLayer(ctx, cam, bg.fg); dim(ctx, 0.12);
    post.ui = c => { cards(c, sh, u, [st[2] - 0.2, st[2] + 0.6], 420, 120, 96); sub(c, 'INDRA\'S SISTER · KAUSHIKI · 47.47', 660, ease(u, st[1] + 0.4, st[1] + 0.8) * (1 - ease(u, st[2] - 0.4, st[2] - 0.1)), C_GOLD); };
  },
  // 11 — to this day, Maa Vindhyavasini is worshipped at Vindhyachal: lamps and petals before her
  11(ctx, u, p, sh, t, post) {
    const bg = BG.dawn, cam = { z: lerp(1.12, 1.18, p), y: 160 };
    drawLayer(ctx, cam, bg.sky); drawLayer(ctx, cam, bg.far); drawLayer(ctx, cam, bg.mid);
    withCam(ctx, cam, 0.6, c => { glow(c, 540, 1000, 520, '#ffd890', 0.3); devi(c, 540, 1380, 640, t, { light: L_DAWNM }); for (let i = 0; i < 9; i++) { const x = 200 + i * 85; dab(c, x, 1440, 18, 8, 0, '#b8862e'); flame(c, x, 1430, 12, t, i); } petals(c, t, 21, 24, 1); });
    drawLayer(ctx, cam, bg.fg); dim(ctx, 0.12);
    post.ui = c => label(c, 'MAA VINDHYAVASINI', 420, ease(u, 0.3, 0.7), C_GOLD, 92);
  },
  // 12 — a warning, and a vow: both told with devotion
  12(ctx, u, p, sh, t, post) {
    const st = sentenceStarts(sh, 3), bg = BG.dawn, cam = { z: lerp(1.0, 1.05, p), y: 0 };
    drawLayer(ctx, cam, bg.sky); drawLayer(ctx, cam, bg.far); nightSky(ctx, t, 0.6); rays(ctx, 540, 760, 640, t, 0.8);
    devi(ctx, 540, 1420, 760, t, { pose: { smile: 0.45, brow: -0.1 } });
    drawLayer(ctx, cam, bg.fg); dim(ctx, 0.3);
    post.ui = c => { cards(c, sh, u, [st[0], st[1]], 420, 124, 108); sub(c, 'BOTH TOLD WITH DEVOTION', 690, ease(u, st[2], st[2] + 0.4), C_GOLD); };
  },
  13(ctx, u, p, sh, t, post) { endCard(ctx, u, p, sh, t, post); },
};
