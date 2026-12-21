// Carousel theme lab: 5 looks x (hook + verse) for the Kansa story. node lab.js
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const F = '/home/user/untold-granth-studio/studio/engine/fonts', P = '/tmp/claude-0/s/190764974573/scratchpad/photos';
const ART = '/home/user/untold-granth-studio/studio/series/untold-mahabharata/reels/M02/frames';
const OUT = '/tmp/claude-0/s/190764974573/scratchpad/lab/out'; fs.mkdirSync(OUT, { recursive: true });
const u = (p) => 'file://' + p;
const FONTS = `
@font-face{font-family:Cinzel;src:url(${u(F + '/Cinzel.ttf')})}
@font-face{font-family:Mont;src:url(${u(F + '/Montserrat.ttf')})}
@font-face{font-family:Mukta;src:url(${u(F + '/Mukta-Bold.ttf')});font-weight:700}
@font-face{font-family:Play;src:url(${u(F + '/Playfair.ttf')})}
@font-face{font-family:PlayI;src:url(${u(F + '/PlayfairItalic.ttf')})}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden}
.s{position:relative;width:1080px;height:1350px;overflow:hidden}
.abs{position:absolute}`;
const V = {
  deva: 'नवोग्रसेनस्य सुतास्तेषां कंसस्तु पूर्वजः',
  tr: 'navograsenasya sutās teṣāṃ kaṃsas tu pūrvajaḥ',
  en: '“Ugrasena had nine sons; Kansa was the eldest.”',
};
const MANU = u(P + '/met_37903.jpg'), FOLIO = u(P + '/met_37929.jpg'), PRINT = u(P + '/met_849528.jpg');
const KANSA = u(ART + '/clean_0768.png'), PALACE = u(ART + '/clean_0144.png');

const T = {
// 1. MANUSCRIPT: the real 17th-c. folio as the paper itself, red-ink verse like the scribe's
manuscript: {
  css: `.s{background:#e9dcc0;color:#2a1d12;font-family:Play}
   .bg{inset:-40px;background:url(${MANU}) center/cover;filter:sepia(.35) contrast(.9) brightness(1.05);opacity:.38}
   .veil{inset:0;background:radial-gradient(ellipse at 50% 45%,#efe4cbee 30%,#e9dcc0b0 70%,#d9c59ccc)}
   .top{top:56px;left:72px;right:72px;display:flex;justify-content:space-between;font:600 22px Mont;letter-spacing:.3em;text-transform:uppercase;color:#7a2a16}
   .rule{left:72px;right:72px;height:2px;background:#7a2a16}
   h1{font:400 108px/1.0 Play;letter-spacing:-.01em}
   h1 i{font-family:PlayI;color:#a3311a}
   .sub{font:500 36px/1.4 Mont;color:#3b2a1c}
   .seal{width:150px;height:150px;border-radius:50%;border:4px solid #a3311a;color:#a3311a;display:flex;align-items:center;justify-content:center;text-align:center;font:800 20px/1.25 Mont;letter-spacing:.12em;transform:rotate(-12deg)}
   .deva{font:700 64px/1.5 Mukta;color:#a3311a}
   .k{font:700 22px Mont;letter-spacing:.3em;text-transform:uppercase;color:#7a2a16}
   .en{font:400 46px/1.35 PlayI;color:#2a1d12}
   .m{font:500 34px/1.45 Mont;color:#3b2a1c}.m b{color:#a3311a}
   .cap{font:500 18px Mont;color:#7a2a16b0;letter-spacing:.08em}`,
  hook: `<div class="abs bg"></div><div class="abs veil"></div>
   <div class="abs top"><span>Untold Granth</span><span>01 / 07</span></div><div class="abs rule" style="top:104px"></div>
   <div class="abs" style="left:72px;right:72px;top:250px"><h1>Kansa was <i>not</i> Mata Devaki’s own brother.</h1>
   <p class="sub" style="margin-top:46px;max-width:820px">Two thousand years of retelling. One family tree in the Harivamsha. Swipe to read it.</p></div>
   <div class="abs seal" style="right:90px;bottom:250px">MYTH<br>vs<br>TEXT</div>
   <div class="abs rule" style="bottom:120px"></div><div class="abs cap" style="left:72px;bottom:74px">Background: Bhagavata Purana folio, c. 1630–50 · The Met, CC0</div>`,
  verse: `<div class="abs bg"></div><div class="abs veil"></div>
   <div class="abs top"><span>Harivamsha 27.28</span><span>04 / 07</span></div><div class="abs rule" style="top:104px"></div>
   <div class="abs" style="left:72px;right:72px;top:220px"><div class="k">The verse</div>
   <div class="deva" style="margin-top:26px">${V.deva}</div><div class="cap" style="font-size:24px;margin-top:10px;font-style:italic">${V.tr}</div>
   <div class="en" style="margin-top:50px">${V.en}</div>
   <div class="abs rule" style="position:relative;margin:56px 0 40px;width:160px"></div>
   <div class="k">What it means</div><p class="m" style="margin-top:18px">Ugrasena and Devaka were brothers. Mata Devaki was Devaka’s daughter. So Kansa was her <b>cousin</b>, not her brother.</p></div>
   <div class="abs rule" style="bottom:120px"></div><div class="abs cap" style="left:72px;bottom:74px">@untoldgranth.official</div>`,
},
// 2. MUSEUM LABEL: gallery wall, the real painting hung as an exhibit, wall-label type
museum: {
  css: `.s{background:#f3f1ec;color:#141414;font-family:Mont}
   .frame{left:90px;right:90px;top:120px;height:600px;background:url(${FOLIO}) center/cover;box-shadow:0 30px 60px #0003,0 2px 0 #fff inset}
   .lbl{left:90px;right:90px}
   .no{font:600 22px Mont;letter-spacing:.2em;color:#8a8278}
   h1{font:500 74px/1.08 Play;letter-spacing:-.015em}
   .meta{font:500 24px/1.5 Mont;color:#5b554d}
   .txt{font:500 34px/1.5 Mont;color:#222}.txt b{font-weight:800}
   .hr{height:1px;background:#14141440}
   .deva{font:700 56px/1.5 Mukta}
   .pill{display:inline-block;border:2px solid #141414;border-radius:40px;padding:10px 24px;font:700 22px Mont;letter-spacing:.1em}`,
  hook: `<div class="abs frame"></div>
   <div class="abs lbl" style="top:790px"><div class="no">EXHIBIT 01 &nbsp;·&nbsp; MYTH VS TEXT</div>
   <h1 style="margin-top:22px">Kansa was not Mata Devaki’s own brother.</h1>
   <div class="hr" style="margin:34px 0 22px"></div>
   <div class="meta">Shown: Krishna’s life, Bhagavata Purana folio, c. 1700 · The Met, CC0</div></div>
   <div class="abs pill" style="right:90px;bottom:70px">SWIPE &rarr;</div><div class="abs meta" style="left:90px;bottom:80px">@untoldgranth.official</div>`,
  verse: `<div class="abs lbl" style="top:110px"><div class="no">EXHIBIT 04 &nbsp;·&nbsp; THE SOURCE</div></div>
   <div class="abs lbl" style="top:220px;background:#fff;padding:60px 56px;box-shadow:0 20px 50px #0002">
   <div class="meta" style="letter-spacing:.14em;text-transform:uppercase;font-weight:700;color:#141414">Harivamsha · 27.28 · Critical Edition</div>
   <div class="deva" style="margin-top:26px">${V.deva}</div>
   <div class="meta" style="font-style:italic;margin-top:6px">${V.tr}</div>
   <div class="hr" style="margin:34px 0"></div>
   <h1 style="font-size:54px">${V.en}</h1></div>
   <div class="abs lbl txt" style="top:960px"><b>Curator’s note.</b> Ugrasena and Devaka were brothers; Mata Devaki was Devaka’s daughter. Kansa was her <b>cousin</b>.</div>
   <div class="abs meta" style="left:90px;bottom:80px">@untoldgranth.official</div>`,
},
// 3. BIG TYPE: Swiss / brutalist editorial, oversized words, a halftone duotone of the painting
bigtype: {
  css: `.s{background:#ff5b1f;color:#111;font-family:Mont}
   .duo{right:-120px;bottom:-60px;width:820px;height:820px;background:url(${PRINT}) center 30%/cover;filter:grayscale(1) contrast(1.4);mix-blend-mode:multiply;opacity:.55;border-radius:50%}
   .grid{inset:0;background-image:linear-gradient(#0000001a 2px,transparent 2px),linear-gradient(90deg,#0000001a 2px,transparent 2px);background-size:135px 135px}
   .n{font:900 300px/0.8 Mont;letter-spacing:-.06em;color:#111}
   h1{font:900 128px/0.9 Mont;letter-spacing:-.045em;text-transform:uppercase}
   .tag{background:#111;color:#ff5b1f;font:800 26px Mont;letter-spacing:.16em;padding:12px 20px;display:inline-block}
   .sub{font:700 36px/1.3 Mont;max-width:600px}
   .deva{font:700 66px/1.45 Mukta}
   .en{font:800 52px/1.15 Mont;letter-spacing:-.02em}`,
  hook: `<div class="abs grid"></div><div class="abs duo"></div>
   <div class="abs" style="left:64px;top:60px"><span class="tag">MYTH vs TEXT</span></div><div class="abs" style="right:64px;top:60px;font:800 26px Mont">1/7</div>
   <div class="abs" style="left:58px;top:200px"><h1>Kansa<br>was not<br>her<br>brother.</h1></div>
   <div class="abs sub" style="left:64px;bottom:150px">Mata Devaki’s family tree, in the Harivamsha, says something else &rarr;</div>
   <div class="abs" style="left:64px;bottom:60px;font:700 24px Mont">@untoldgranth.official</div>`,
  verse: `<div class="abs grid"></div>
   <div class="abs" style="left:64px;top:60px"><span class="tag">HARIVAMSHA 27.28</span></div><div class="abs" style="right:64px;top:60px;font:800 26px Mont">4/7</div>
   <div class="abs n" style="left:50px;top:170px">04</div>
   <div class="abs" style="left:64px;right:64px;top:470px"><div class="deva">${V.deva}</div>
   <div style="font:600 italic 26px Mont;margin-top:8px">${V.tr}</div>
   <div style="height:8px;background:#111;margin:40px 0"></div>
   <div class="en">${V.en}</div>
   <div class="sub" style="max-width:none;margin-top:40px;font-weight:600">Devaka and Ugrasena were brothers. Kansa was Mata Devaki’s cousin.</div></div>
   <div class="abs" style="left:64px;bottom:60px;font:700 24px Mont">@untoldgranth.official</div>`,
},
// 4. SEAMLESS PANORAMA: one wide painting runs across the slides; frosted-glass text cards float on it
panorama: {
  css: `.s{background:#111;color:#fff;font-family:Mont}
   .pano{top:0;height:1350px;width:2600px;background:url(${FOLIO}) left center/auto 100%;filter:saturate(1.1) brightness(.78)}
   .glass{background:#ffffff1f;backdrop-filter:blur(22px) saturate(1.4);border:1.5px solid #ffffff55;border-radius:36px;padding:48px 52px;box-shadow:0 20px 60px #0006}
   h1{font:800 76px/1.05 Mont;letter-spacing:-.025em}
   .sub{font:500 32px/1.4 Mont;margin-top:22px;color:#ffffffde}
   .chip{display:inline-block;background:#fff;color:#111;font:800 22px Mont;letter-spacing:.14em;padding:10px 20px;border-radius:30px}
   .deva{font:700 56px/1.5 Mukta}
   .en{font:600 38px/1.35 Mont}
   .dots{display:flex;gap:10px}.dots i{width:12px;height:12px;border-radius:50%;background:#ffffff70}.dots i.on{background:#fff;width:36px;border-radius:8px}`,
  hook: `<div class="abs pano" style="left:0"></div>
   <div class="abs" style="left:64px;top:64px"><span class="chip">MYTH vs TEXT</span></div>
   <div class="abs glass" style="left:64px;right:64px;bottom:150px"><h1>Kansa was not Mata Devaki’s own brother.</h1>
   <div class="sub">The painting keeps going. So does the story. Swipe &rarr;</div></div>
   <div class="abs dots" style="left:64px;bottom:80px"><i class="on"></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
   <div class="abs" style="right:64px;bottom:72px;font:600 24px Mont">@untoldgranth.official</div>`,
  verse: `<div class="abs pano" style="left:-1080px"></div>
   <div class="abs" style="left:64px;top:64px"><span class="chip">HARIVAMSHA 27.28</span></div>
   <div class="abs glass" style="left:64px;right:64px;top:300px"><div class="deva">${V.deva}</div>
   <div style="font:italic 500 24px Mont;color:#ffffffb0;margin-top:6px">${V.tr}</div>
   <div style="height:1.5px;background:#ffffff55;margin:30px 0"></div><div class="en">${V.en}</div>
   <div class="sub" style="font-weight:600">So Kansa was Mata Devaki’s <b>cousin</b>.</div></div>
   <div class="abs dots" style="left:64px;bottom:80px"><i></i><i class="on"></i><i></i><i></i><i></i><i></i><i></i></div>
   <div class="abs" style="right:64px;bottom:72px;font:600 24px Mont">@untoldgranth.official</div>`,
},
// 5. FACT-CHECK: the myth stamped and struck through, the text as the verdict; built to be saved and argued about
factcheck: {
  css: `.s{background:#0f1115;color:#f2f2f2;font-family:Mont}
   .ph{inset:0;background:url(${KANSA}) center 30%/cover;filter:grayscale(.2) brightness(.42) blur(1px)}
   .card{background:#fbfaf7;color:#14161a;border-radius:28px;padding:44px 48px;box-shadow:0 30px 80px #000a}
   .lab{font:800 22px Mont;letter-spacing:.22em}
   .myth{font:800 52px/1.15 Mont;text-decoration:line-through;text-decoration-color:#e5372a;text-decoration-thickness:7px;color:#6b6f78}
   .truth{font:800 58px/1.12 Mont;letter-spacing:-.02em}
   .stamp{border:6px solid #e5372a;color:#e5372a;font:900 54px Mont;letter-spacing:.08em;padding:6px 24px;transform:rotate(-8deg);border-radius:10px;background:#fbfaf7e0}
   .ok{display:inline-flex;align-items:center;gap:12px;color:#138a52}.ok b{width:40px;height:40px;border-radius:50%;background:#138a52;color:#fff;display:inline-flex;align-items:center;justify-content:center;font-size:26px}
   .deva{font:700 50px/1.5 Mukta}
   .src{font:600 24px Mont;color:#555b66}`,
  hook: `<div class="abs ph"></div>
   <div class="abs" style="left:64px;top:64px;font:800 24px Mont;letter-spacing:.2em">FACT CHECK · 1/7</div>
   <div class="abs card" style="left:64px;right:64px;top:300px">
   <div class="lab" style="color:#e5372a">WHAT WE HEAR</div><div class="myth" style="margin-top:16px">“Kansa was Mata Devaki’s own brother.”</div>
   <div style="height:2px;background:#e3e1db;margin:36px 0"></div>
   <div class="lab ok"><b>✓</b>WHAT THE TEXT SAYS</div><div class="truth" style="margin-top:16px">She was his cousin: the daughter of his father’s brother.</div>
   <div class="src" style="margin-top:22px">Harivamsha 27.25–28 · Bhagavata 9.24.21–24</div></div>
   <div class="abs stamp" style="right:70px;top:230px">NOT QUITE</div>
   <div class="abs" style="left:64px;bottom:70px;font:600 24px Mont">@untoldgranth.official</div><div class="abs" style="right:64px;bottom:66px;font:800 26px Mont">Swipe &rarr;</div>`,
  verse: `<div class="abs ph" style="background-image:url(${PALACE})"></div>
   <div class="abs" style="left:64px;top:64px;font:800 24px Mont;letter-spacing:.2em">EVIDENCE · 4/7</div>
   <div class="abs card" style="left:64px;right:64px;top:200px">
   <div class="lab ok"><b>✓</b>EXHIBIT B · HARIVAMSHA 27.28</div>
   <div class="deva" style="margin-top:24px">${V.deva}</div><div class="src" style="font-style:italic">${V.tr}</div>
   <div class="truth" style="margin-top:30px;font-size:46px">${V.en}</div>
   <div style="height:2px;background:#e3e1db;margin:34px 0"></div>
   <div class="lab" style="color:#555b66">VERDICT</div>
   <div style="font:600 34px/1.4 Mont;margin-top:12px">Ugrasena and Devaka were brothers. Kansa was Mata Devaki’s <b style="background:#ffe066;padding:0 6px">cousin</b>.</div></div>
   <div class="abs" style="left:64px;bottom:70px;font:600 24px Mont">@untoldgranth.official</div>`,
},
};

(async () => {
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (const [name, t] of Object.entries(T)) for (const k of ['hook', 'verse']) {
    const f = path.join(OUT, '_t.html');
    fs.writeFileSync(f, `<!doctype html><meta charset="utf-8"><style>${FONTS}${t.css}</style><div class="s">${t[k]}</div>`);
    await pg.goto(u(f)); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(300);
    await pg.screenshot({ path: path.join(OUT, `${name}_${k}.png`) }); console.log(name, k);
  }
  await b.close();
})();
