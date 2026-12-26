// ===== Reel M24: "Draupadi never tied a sari on Krishna's finger", realistic 3D film =====
// The picture itself is the Blender film (series art/b3d/m24.py -> engine/b3d/cine_reel.py). This file only sets the words on top: rendered with render.js "overlay"
// (hook card, captions, verse bands, FOLLOW button, logo on a clear canvas) and laid over the film by cine_reel.py.
function buildScenes() {}
const cards = (c, sh, u, st, y0 = 250, gap = 120, size = 100) => (sh.card || []).forEach(([s, col], i) => { const at = st[Math.min(i, st.length - 1)]; const q = ease(u, at - 0.05, at + 0.35); if (q > 0) textFit(c, s, 540, y0 + i * gap + (1 - q) * 22, { size, weight: 900, color: col || C_IVORY, ls: 6, alpha: q, stroke: 10, shadow: 34 }, 980); });
const plain = (ctx, u, p, sh, t, post) => { post.ownCam = true; };
// the film camera cut (timeline_film.json, art/b3d/m24.py): one entry per spoken sentence; the hook card only over the first wide picture (2.6 s), then the face is free
const FILM = () => typeof TL !== 'undefined' && TL.total > 65;
const SHOTS = { 1(ctx, u, p, sh, t, post) { post.ownCam = true; post.ui = c => { const F = FILM(), o = F ? 1 - map(u, 2.4, 2.6) : 1; if (o <= 0) return; c.save(); c.globalAlpha = o; cards(c, sh, u, [-1, -1]); c.restore(); }; } };
for (let i = 2; i <= 16; i++) SHOTS[i] = plain;
