// ===== 3D figures (trial, Dec 22 2026): frames rendered in Blender (engine/b3d) stand in for the drawn figure =====
// reel/src/b3d.json: { "sprites": [{ "shot": 1, "ch": "karna", "dir": "b3d/s1", "fps": 15, "n": 75, "box": [x0, y0, x1, y1] }] }, box in figure heights
// (feet = 0, up = negative; the drawing faces right, like every rig). Only with LOOK=rich; no file = nothing changes.
const B3D = [];
async function b3dLoad() {
  if (typeof RICH !== 'function' || !RICH()) return; const r = await fetch('b3d.json'); if (!r.ok) return;
  b3dHook();
  for (const s of (await r.json()).sprites) try { s.im = await Promise.all([...Array(s.n)].map(async (_, i) => { const m = new Image(); m.src = `${s.dir}/${String(i).padStart(4, '0')}.webp`; await m.decode(); return m; })); B3D.push(s); } catch (e) { console.log('3D frames missing, drawn figure used:', s.dir); }
}
let B3D_ON = false;   // the figure being drawn is a 3D frame: it is already lit, so the drawn figures' shading pass is skipped
if (typeof hfShade === 'function') { const _hf = hfShade; hfShade = function (...a) { if (!B3D_ON) _hf(...a); }; }
if (typeof hfFaceLight === 'function') { const _fl = hfFaceLight; hfFaceLight = function (...a) { if (!B3D_ON) _fl(...a); }; }   // no cream glow over a face that Blender has lit
// which shot is being drawn, and when in it: the closing CTA and the verse bands redraw other shots, so this follows the SHOTS call, not the timeline
let B3D_AT = [0, 0], B3D_GIFT = 1;   // B3D_GIFT: 0..1, the gift is on his palm (3D props are part of the frames)
function b3dHook() { for (const id of Object.keys(SHOTS)) { const f = SHOTS[id]; SHOTS[id] = function (ctx, u, ...a) { const o = B3D_AT; B3D_AT = [+id, u]; try { return f(ctx, u, ...a); } finally { B3D_AT = o; } }; } }
const _figureBody3 = figureBody;
figureBody = function (x, ch, p) {
  const u = B3D_AT[1], s = B3D.find(q => q.shot === B3D_AT[0] && CH[q.ch] === ch); B3D_ON = !!s; if (!s) return _figureBody3(x, ch, p);
  const i = Math.max(0, Math.min(s.n - 1, Math.floor(u * s.fps + 1e-6))), [a, b, c, d] = s.box; x.imageSmoothingEnabled = true; x.imageSmoothingQuality = 'high'; x.drawImage(s.im[i], a, b, c - a, d - b);
  B3D_GIFT = s.gift === undefined ? 0 : clamp((u - s.gift) / 0.5 + (s.gift ? 0 : 1));
  return { hip: [0, -0.5], N: [0, -0.86], HC: s.head ? s.head[i] : [0.01, -0.91], handN: s.hand ? s.hand[i] : [0.1, -0.45], handF: [-0.15, -0.45], ftN: null, ftF: null };
};
