// ===== 3D figures (trial, Dec 22 2026): frames rendered in Blender (engine/b3d) stand in for the drawn figure =====
// reel/src/b3d.json: { "sprites": [{ "shot": 1, "ch": "karna", "dir": "b3d/s1", "fps": 15, "n": 75, "box": [x0, y0, x1, y1] }] }, box in figure heights
// (feet = 0, up = negative; the drawing faces right, like every rig). Only with LOOK=rich; no file = nothing changes.
const B3D = [];
async function b3dLoad() {
  if (typeof RICH !== 'function' || !RICH()) return; const r = await fetch('b3d.json'); if (!r.ok) return;
  for (const s of (await r.json()).sprites) try { s.im = await Promise.all([...Array(s.n)].map(async (_, i) => { const m = new Image(); m.src = `${s.dir}/${String(i).padStart(4, '0')}.webp`; await m.decode(); return m; })); B3D.push(s); } catch (e) { console.log('3D frames missing, drawn figure used:', s.dir); }
}
let B3D_ON = false;   // the figure being drawn is a 3D frame: it is already lit, so the drawn figures' shading pass is skipped
if (typeof hfShade === 'function') { const _hf = hfShade; hfShade = function (...a) { if (!B3D_ON) _hf(...a); }; }
const _figureBody3 = figureBody;
figureBody = function (x, ch, p) {
  const s = B3D.find(q => q.shot === NOW_SH.id && CH[q.ch] === ch); B3D_ON = !!s; if (!s) return _figureBody3(x, ch, p);
  const i = Math.max(0, Math.min(s.n - 1, Math.floor(NOW_U * s.fps + 1e-6))), [a, b, c, d] = s.box; x.imageSmoothingEnabled = true; x.imageSmoothingQuality = 'high'; x.drawImage(s.im[i], a, b, c - a, d - b);
  return { hip: [0, -0.5], N: [0, -0.86], HC: [0.01, -0.985], handN: [0.1, -0.45], handF: [-0.15, -0.45], ftN: null, ftF: null };
};
