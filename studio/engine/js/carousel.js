// Carousel slides (Instagram / Facebook, 4:5, 1080x1350): REEL=<carousel dir> node carousel.js
// Reads <carousel>/src/carousel.json (written by hand or by engine/py/carousel.py's caller) and the art frames that
// engine/py/carousel.py rendered from the source reel (frames/clean_NNNN.png, art only), and writes out/<ID>_slide_NN.png.
// Slide types: hook | text | verse | cta. Every written word is English, except Devanagari verse lines (font Mukta).
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const REEL = path.resolve(process.env.REEL || process.argv[2]);
const ENGINE = path.dirname(__dirname), FONTS = path.join(ENGINE, 'fonts');
const C = JSON.parse(fs.readFileSync(path.join(REEL, 'src', 'carousel.json'), 'utf8'));
const SRC = path.resolve(REEL, '..', C.from);                          // the reel the art comes from (sibling folder)
const W = 1080, H = 1350, N = C.slides.length, THEME = process.env.THEME || C.theme || 'reel';
const pal = Object.assign({ gold: '#f6c244', ivory: '#fbf3df', ink: '#07061a', red: '#e0483a' }, C.palette || {});
const esc = (s) => String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const rich = (s) => esc(s).replace(/\*([^*]+)\*/g, '<b class="hl">$1</b>');    // *word* = gold highlight
const url = (p) => 'file://' + p.split(path.sep).map(encodeURIComponent).join('/');

const WIN = {                                                                      // art window per theme: left, top, width, height
  reel: () => ({ l: 0, t: 0, w: W, h: H }),
  parchment: (s) => s.type === 'hook' ? { l: 64, t: 128, w: W - 128, h: 640 } : { l: 64, t: 128, w: W - 128, h: 420 },
  split: (s) => s.type === 'verse' ? { l: 0, t: 0, w: W, h: 330 } : { l: 0, t: 0, w: W, h: 790 },
};
function art(s) {
  if (!s.art) return '';
  const fps = C.fps || 24, t = String(s.art), n = t.endsWith('s') ? Math.round(parseFloat(t) * fps) : parseInt(t, 10);
  const f = path.join(SRC, 'frames', `clean_${String(n).padStart(4, '0')}.png`);
  if (!fs.existsSync(f)) throw new Error(`missing art ${f}: run engine/py/carousel.py, it renders the frames first`);
  const z = s.zoom || 1, y = s.y ?? 200, x = s.x ?? (W * z - W) / 2;
  if (THEME === 'parchment' && s.type === 'verse') return '';                    // parchment verse slides: paper only, the words carry it
  const win = WIN[THEME](s), ww = win.w;                                          // the art window this theme gives the slide
  const sc = ww / W, blur = THEME === 'reel' && s.type === 'verse' ? 'filter:blur(6px) brightness(.45) saturate(1.1);' : '';
  return `<div class="win win-${s.type}" style="left:${win.l}px;top:${win.t}px;width:${ww}px;height:${win.h}px">
    <img class="art" src="${url(f)}" style="width:${W * z * sc}px;left:${-x * sc}px;top:${-(s[THEME + '_y'] ?? y) * sc}px;${blur}"></div>`;
}

function body(s, i) {
  const swipe = i === 0 ? `<div class="swipe">Swipe <span>&rarr;</span></div>` : '';
  if (s.type === 'hook') return `
    <div class="shade top"></div>
    <div class="block hook" style="top:${s.top ?? 150}px">
      ${(s.lines || []).map((l, k) => `<div class="hl1" style="color:${k === s.lines.length - 1 ? pal.gold : pal.ivory}">${esc(l)}</div>`).join('')}
      ${s.sub ? `<div class="sub">${rich(s.sub)}</div>` : ''}
    </div>${swipe}`;
  if (s.type === 'verse') return `
    <div class="block verse">
      ${s.kicker ? `<div class="kicker">${esc(s.kicker)}</div>` : ''}
      ${s.lead ? `<div class="lead">${rich(s.lead)}</div>` : ''}
      <div class="vcard">
        <div class="vsrc">${esc(s.source)} <span>· ${esc(s.ref)}</span></div>
        <div class="deva">${(s.lines || []).map(esc).join('<br>')}</div>
        ${s.translit ? `<div class="tr">${esc(s.translit)}</div>` : ''}
        <div class="en">${esc(s.en)}</div>
      </div>
      ${s.meaning ? `<div class="meaning"><span>What it means</span>${rich(s.meaning)}</div>` : ''}
    </div>`;
  if (s.type === 'cta') return `
    <div class="shade bottom strong"></div>
    <div class="block cta">
      ${s.kicker ? `<div class="kicker">${esc(s.kicker)}</div>` : ''}
      ${(s.text || []).map((p) => `<p>${rich(p)}</p>`).join('')}
      ${s.question ? `<div class="q">${rich(s.question)}</div>` : ''}
      <div class="row"><div class="pill save">Save this</div><div class="pill">Follow ${esc(C.handle || '')}</div></div>
    </div>`;
  // text
  const pos = s.pos || 'bottom';
  return `
    <div class="shade ${pos} ${s.strong ? 'strong' : ''}"></div>
    <div class="block text ${pos}">
      ${s.kicker ? `<div class="kicker">${esc(s.kicker)}</div>` : ''}
      ${(s.text || []).map((p, k) => `<p class="${k === 0 ? 'big' : ''}">${rich(p)}</p>`).join('')}
      ${s.ref ? `<div class="ref">${esc(s.ref)}</div>` : ''}
    </div>`;
}

const CSS = `
@font-face{font-family:Cinzel;src:url(${url(path.join(FONTS, 'Cinzel.ttf'))})}
@font-face{font-family:Montserrat;src:url(${url(path.join(FONTS, 'Montserrat.ttf'))})}
@font-face{font-family:Mukta;src:url(${url(path.join(FONTS, 'Mukta-Bold.ttf'))});font-weight:700}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:${W}px;height:${H}px;overflow:hidden;background:${pal.ink}}
#s{position:relative;width:${W}px;height:${H}px;overflow:hidden;font-family:Montserrat;color:${pal.ivory}}
.win{position:absolute;overflow:hidden}
.art{position:absolute;height:auto}
.shade{position:absolute;left:0;right:0;pointer-events:none}
.shade.top{top:0;height:62%;background:linear-gradient(${pal.ink}f2 0%,${pal.ink}c0 45%,transparent)}
.shade.bottom{bottom:0;height:64%;background:linear-gradient(transparent,${pal.ink}d8 38%,${pal.ink}f6)}
.shade.bottom.strong{height:78%}
.shade.top.strong{height:76%}
.head{position:absolute;top:44px;left:64px;right:64px;display:flex;justify-content:space-between;align-items:center;
  font:700 22px Montserrat;letter-spacing:.22em;text-transform:uppercase;color:${pal.ivory}d0;z-index:3}
.head .n{background:${pal.ink}b0;border:2px solid ${pal.gold}90;border-radius:30px;padding:8px 18px;letter-spacing:.06em;color:${pal.gold}}
.foot{position:absolute;bottom:40px;left:64px;right:64px;display:flex;justify-content:space-between;font:600 24px Montserrat;color:${pal.ivory}b0;z-index:3}
.block{position:absolute;left:72px;right:72px;z-index:2}
.hook{text-align:left}
.hl1{font:900 84px/1.06 Cinzel;letter-spacing:.01em;text-shadow:0 4px 18px #000a}
.sub{margin-top:30px;font:600 38px/1.35 Montserrat;color:${pal.ivory};text-shadow:0 2px 10px #000c;max-width:880px}
.hl{color:${pal.gold};font-weight:800}
.swipe{position:absolute;right:64px;bottom:110px;z-index:3;background:${pal.gold};color:${pal.ink};font:800 30px Montserrat;
  padding:16px 30px;border-radius:40px;box-shadow:0 6px 20px #0008}
.swipe span{margin-left:6px}
.kicker{font:800 26px Montserrat;letter-spacing:.24em;color:${pal.gold};text-transform:uppercase;margin-bottom:22px}
.text.bottom{bottom:120px}.text.top{top:130px}
.text p{font:600 40px/1.38 Montserrat;margin-top:18px;text-shadow:0 2px 10px #000c}
.text p.big{font:700 54px/1.25 Montserrat;margin-top:0}
.ref{margin-top:26px;font:600 26px Montserrat;color:${pal.gold}d8;letter-spacing:.04em}
.verse{top:130px;bottom:110px;display:flex;flex-direction:column;justify-content:center}
.lead{font:600 36px/1.38 Montserrat;margin-bottom:30px}
.vcard{background:${pal.ink}cc;border:2px solid ${pal.gold}a0;border-radius:28px;padding:40px 44px;box-shadow:0 10px 40px #000a}
.vsrc{font:800 24px Montserrat;letter-spacing:.18em;color:${pal.gold};text-transform:uppercase}
.vsrc span{color:${pal.ivory}b8;letter-spacing:.08em}
.deva{margin-top:24px;font:700 50px/1.55 Mukta;color:${pal.ivory}}
.tr{margin-top:14px;font:italic 500 26px/1.4 Montserrat;color:${pal.ivory}a8}
.en{margin-top:22px;font:600 36px/1.38 Montserrat;color:${pal.ivory}}
.meaning{margin-top:30px;font:600 36px/1.4 Montserrat}
.meaning span{display:block;font:800 22px Montserrat;letter-spacing:.22em;text-transform:uppercase;color:${pal.gold};margin-bottom:10px}
.cta{bottom:120px}
.cta p{font:600 40px/1.38 Montserrat;margin-bottom:20px;text-shadow:0 2px 10px #000c}
.cta .q{font:800 46px/1.3 Montserrat;color:${pal.gold};margin:14px 0 34px}
.row{display:flex;gap:20px}
.pill{border:3px solid ${pal.ivory};border-radius:40px;padding:14px 30px;font:800 28px Montserrat}
.pill.save{background:${pal.gold};border-color:${pal.gold};color:${pal.ink}}
`;

const THEME_CSS = {
  reel: '',
  parchment: `
    html,body,#s{background:#f4ede0;color:#1d1a16}
    .win{position:absolute;overflow:hidden;border-radius:26px;border:3px solid #1d1a16}
    .head{top:48px;color:#3b5233;font:500 24px 'Courier New',monospace;letter-spacing:.08em;border-bottom:3px solid #1d1a16;padding-bottom:18px}
    .head .n{background:#6b6259;border:0;color:#fff;font:600 26px Montserrat;border-radius:30px;padding:10px 22px}
    .foot{color:#1d1a16;border-top:3px solid #1d1a16;padding-top:18px;bottom:36px;font:800 26px Montserrat}
    .shade{display:none}
    .hook{top:800px !important}
    .hl1{font:900 72px/1.08 Cinzel;text-shadow:none;color:#1d1a16 !important}
    .hl1:last-of-type{color:#9b2f1f !important}
    .sub{color:#3a342c;text-shadow:none;font:600 34px/1.35 Montserrat;margin-top:22px}
    .hl{color:#9b2f1f}
    .swipe{background:#1d1a16;color:#f4ede0;bottom:120px;box-shadow:none}
    .kicker{color:#3b5233}
    .verse{top:150px}
    .lead{color:#1d1a16}
    .vcard{background:#fffaf0;border:3px solid #1d1a16;box-shadow:8px 8px 0 #1d1a16}
    .vsrc{color:#9b2f1f}.vsrc span{color:#6b6259}
    .deva{color:#9b2f1f}
    .tr{color:#6b6259}.en{color:#1d1a16}
    .meaning{color:#1d1a16}.meaning span{color:#3b5233}`,
  split: `
    .win{position:absolute;overflow:hidden}
    .win::after{content:'';position:absolute;inset:auto 0 0 0;height:160px;background:linear-gradient(transparent,${pal.ink})}
    .shade{display:none}
    .head{top:40px}.head>div:first-child{background:${pal.ink}b8;padding:8px 16px;border-radius:12px}
    .hook{top:770px !important}
    .hook::before{content:'';display:block;width:120px;height:6px;background:${pal.gold};border-radius:3px;margin-bottom:30px}
    .hl1{font:900 72px/1.08 Cinzel}
    .sub{font:600 34px/1.35 Montserrat}
    .swipe{bottom:110px}
    .verse{top:300px}
    .vcard{background:#120f2a;border:0;border-left:8px solid ${pal.gold};border-radius:18px}`,
};

(async () => {
  const out = path.join(REEL, 'out'); fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch(); const page = await browser.newPage({ viewport: { width: W, height: H } });
  for (let i = 0; i < N; i++) {
    const s = C.slides[i];
    const html = `<!doctype html><html><head><meta charset="utf-8"><style>${CSS}${THEME_CSS[THEME]}</style></head><body><div id="s">
      ${art(s)}
      <div class="head"><div>${esc(C.header || 'Untold Granth · Myth vs Text')}</div><div class="n">${i + 1}/${N}</div></div>
      ${body(s, i)}
      <div class="foot"><div>${esc(C.handle || '')}</div><div>${esc(s.foot ?? C.foot ?? '')}</div></div>
    </div></body></html>`;
    const tmp = path.join(out, `_slide.html`); fs.writeFileSync(tmp, html);
    await page.goto(url(tmp)); await page.evaluate(() => document.fonts.ready);
    await page.waitForFunction(() => [...document.images].every((im) => im.complete));
    const over = await page.evaluate(() => [...document.querySelectorAll('.block')].some((b) => b.getBoundingClientRect().bottom > 1350 - 90 || b.getBoundingClientRect().top < 100));
    if (over) console.log(`⚠ slide ${i + 1}: text runs into the header/footer; shorten it`);
    const f = path.join(out, `${C.code}_${process.env.THEME ? THEME + '_' : ''}slide_${String(i + 1).padStart(2, '0')}.png`);
    await page.screenshot({ path: f }); console.log('slide', f);
    fs.unlinkSync(tmp);
  }
  await browser.close();
})().catch((e) => { console.error(e); process.exit(1); });
