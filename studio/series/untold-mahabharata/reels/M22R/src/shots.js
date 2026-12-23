// ===== Reel M22R: "Karna Was Not Tricked by Indra Dev", realistic 3D film =====
// The picture itself is the Blender film (series art/b3d/m22r.py -> engine/b3d/reel3.py). This file only sets the words on top: rendered with render.js "overlay"
// (hook card, captions, verse bands, FOLLOW button, logo on a clear canvas) and laid over the film by reel3.py.
function buildScenes() {}
const cards = (c, sh, u, st, y0 = 250, gap = 120, size = 100) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const plain = (ctx, u, p, sh, t, post) => { post.ownCam = true; };
// the film camera cut (timeline_film.json, art/b3d/m22f.py): one entry per spoken line; the hook card only over the first wide picture (1.95 s), then the face is free
const FILM = () => typeof TL !== 'undefined' && TL.total > 65;
const SHOTS = { 1(ctx, u, p, sh, t, post) { post.ownCam = true; post.ui = c => { const F = FILM(), o = F ? 1 - map(u, 1.8, 1.95) : 1; if (o <= 0) return; c.save(); c.globalAlpha = o; cards(c, sh, u, [-1, -1]); c.restore(); }; } };
for (let i = 2; i <= 16; i++) SHOTS[i] = plain;
