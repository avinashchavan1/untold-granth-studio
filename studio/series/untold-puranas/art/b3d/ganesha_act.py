"""Ganesh ji moves: his head has no human muscles, so cine3 gets its own acting for him. Ears fan slowly, the small trunk sways and lifts, real lids blink; body, arms and legs are those of everybody else.
install(s) once after the figure is built; act(...) has the signature of moods.act."""
import math, numpy as np, bpy
from mathutils import Vector, Matrix
import elephant3 as E
def install(s):
    C = np.array(s.C); hs = s.hs; T = E.spline(E.TR, 160)[:, :3]; ln = np.r_[0, np.cumsum(np.linalg.norm(np.diff(T, axis=0), axis=1))]; ln /= ln[-1]; R = E.spline(E.TR, 160)[:, 3]; s.ek = []
    for o in [s.ehead] + [x for x in s.parts if x.name.split('.')[0] in ('studs', 'studsg', 'studp')]:
        me = o.data; n = len(me.vertices); co = np.empty(n * 3, 'f'); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); q = (co - C) / hs; ax = np.abs(q[:, 0]); sg = np.sign(q[:, 0])
        ear = np.clip((ax - .125) / .10, 0, 1) if o is not s.ehead else np.clip((ax - .125) / .10, 0, 1) * np.clip(E_attr(me, 'ear', n) * 1.6, 0, 1)
        ear = ear * ear * (3 - 2 * ear); d = {}; a = math.radians(16); dx = (ax - .12).clip(0)   # the ear turns about an upright line at its root
        f = np.zeros_like(q); f[:, 0] = -sg * dx * (1 - math.cos(a)) * ear; f[:, 1] = -dx * math.sin(a) * ear; d['flap'] = f
        if o is s.ehead:
            near = np.full(n, 9., 'f'); u = np.zeros(n, 'f'); cand = np.flatnonzero((q[:, 1] < -.07) & (q[:, 2] < -.02) & (ax < .17))
            for k in range(0, len(cand), 20000): i = cand[k:k + 20000]; D_ = np.linalg.norm(q[i][:, None] - T[None], axis=2) - R[None]; j = D_.argmin(1); near[i] = D_[np.arange(len(i)), j]; u[i] = ln[j]
            w = np.clip((u - .22) / .78, 0, 1) ** 1.5 * (near < .012); f = np.zeros_like(q); f[:, 0] = w * .050; d['sway'] = f; f = np.zeros_like(q); f[:, 2] = w * .050; f[:, 1] = -w * .018; d['lift'] = f
        if not me.shape_keys: o.shape_key_add(name='Basis')
        base = np.empty(n * 3, 'f'); me.shape_keys.key_blocks[0].data.foreach_get('co', base)
        for nm, f in d.items():
            k = o.shape_key_add(name=nm, from_mix=False); k.slider_min = -2; k.slider_max = 2; k.value = 0; k.data.foreach_set('co', base + (f * hs).astype('f').ravel())
        s.ek.append(o)
    print('Ganesh ji can move: ears, trunk, lids', flush=True)
def E_attr(me, nm, n): a = np.empty(n, 'f'); me.attributes[nm].data.foreach_get('value', a); return a
LIDS = dict(calm=.10, smile=.24, laugh=.42, devotion=1.0, knowing=.20, surprise=-.02, give=.25, respect=.35)
def act(s, t, cam, K, life=None, lips=None, yaw=((0, 8),), head=(3, 1.5, -15), arms=None, body=None, lean=((0, 0),), shake=((0, 0),), **k):
    from ganesha_real import king, curl, gaze; from acting import track, G, palm; import speak
    away_ = [o for o in list(bpy.context.view_layer.objects) if o and o is not s.rig and not o.hide_viewport and o.type in ('MESH', 'CURVES')]; [setattr(o, 'hide_viewport', True) for o in away_]
    n = life.head(t) if life else (0, 0, 0); br = life.breath(t) if life else 0; kid = (1.1 * math.sin(t * 1.15 + .4), 1.3 * math.sin(t * .83 + 1.9), 1.4 * math.sin(t * .61))   # a child is never quite still: slow, small, never trembling
    h = [max(-lim, min(lim, a + .6 * b + c)) for a, b, c, lim in zip(head, n, kid, (16, 10, 26))]; king(s, yaw=0, left='belt', head=(h[0], h[1], h[2])); s.turn('spine03', track(lean, t), 0, 0); s.turn('spine01', .45 * br, 0, 0)
    if body: body(s, t)
    for q, S_ in ((1, 'L'), (-1, 'R')):
        if not arms or S_ not in arms: continue
        u, l, w, p_, c = track(arms[S_], t, lambda g: G[g] if isinstance(g, str) else g); f = lambda v, e=0.0: Vector((q * v[0], v[1], v[2] + e)); s.aim('upperarm01.' + S_, f(u, .012 * br)); s.aim('lowerarm01.' + S_, f(l, .02 * br)); s.aim('wrist.' + S_, f(w)); palm(s, S_, f(p_)); curl(s, S_, c)
    lid = track([(a, LIDS.get(m[0], .1)) for a, *m in K], t); b = speak.blinkat(t, life.blinks) if life else 0; talk = 0.0
    if life is not None and getattr(life, 'slow', None) is not None: talk = float(np.interp(t, np.arange(len(life.slow)) * .01, life.slow))
    for o in s.lid: o.data.shape_keys.key_blocks['shut'].value = max(-.05, min(1, lid * (1 - b) + b))
    v = dict(flap=.42 * math.sin(t * 1.25) * (.6 + .4 * math.sin(t * .37 + 1)) + .25, sway=.55 * math.sin(t * .95 + .6) + .9 * talk * math.sin(t * 5.2), lift=.35 * math.sin(t * .72) + 1.25 * talk * (.6 + .4 * math.sin(t * 7.1)))   # the trunk speaks with him
    for o in s.ek:
        for nm, x in v.items():
            kb = o.data.shape_keys.key_blocks.get(nm)
            if kb: kb.value = x
    [setattr(o, 'hide_viewport', False) for o in away_]; bpy.context.view_layer.update(); gaze(s, tuple(cam)); return dict(lift=0)
