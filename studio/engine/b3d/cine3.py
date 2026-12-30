"""The film camera for the realistic figures (Dec 23 2026; owner: "there are no camera angles ... characters are feeling boring and static").
One WORLD for everybody: each actor has a path and a heading, the camera has its own path, and every picture is made of layers (the place, the people behind, the people in front) rendered with exactly the same camera.
An actor is always computed at the origin facing -y (skin, hair and gaze stay exact there); what moves is the camera and the light round him. Feet are planted in the world, so nobody slides.
  Actor(s)            legs that walk, step and turn; cape, front pleats, sash ends that swing and never cut through the legs or the armour
  Track / curve       smooth movement through keys
  Route               a walk: [(t, x, y), ...] + turns -> body, heading, feet
Angles in degrees; heading 0 = facing -y, 90 = facing +x, 180 = facing +y."""
import sys; ARGV0 = sys.argv[1:] or globals().get("ARGV0", []); sys.argv = sys.argv[:1]
from look3 import *
from acting import track, sm
import numpy as np
def rz(h): a = math.radians(h); c, s = math.cos(a), math.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.0]])
def curve(K, t):   # through every key without stopping (Catmull-Rom); rests at the ends
    K = [(a, np.array(v, 'd')) for a, v in K]
    if t <= K[0][0]: return K[0][1]
    if t >= K[-1][0]: return K[-1][1]
    i = max(k for k in range(len(K) - 1) if K[k][0] <= t); a, p = K[i]; b, q = K[i + 1]; g = lambda k: np.zeros_like(p) if k in (0, len(K) - 1) else (K[k + 1][1] - K[k - 1][1]) / (K[k + 1][0] - K[k - 1][0]); d = b - a; u = (t - a) / d; m0, m1 = g(i) * d, g(i + 1) * d
    if len(K) == 2: u = u * u * (3 - 2 * u); return p + (q - p) * u
    return (2 * u ** 3 - 3 * u ** 2 + 1) * p + (u ** 3 - 2 * u ** 2 + u) * m0 + (-2 * u ** 3 + 3 * u ** 2) * q + (u ** 3 - u ** 2) * m1
def line(K, t):   # straight between keys, no easing (a steady walk, a steady camera)
    return np.array([np.interp(t, [k[0] for k in K], [np.atleast_1d(k[1])[j] for k in K]) for j in range(len(np.atleast_1d(K[0][1])))])
class Route:
    """walk = [(t, (x, y)), ...] body on the ground (one point = standing); head = [(t, heading), ...]; step = metres; ground(x, y) = floor height; extra = [(t0, t1, 'L'|'R', heading)] steps on the spot while turning"""
    def __init__(R, walk, head=((0, 0),), step=.66, ground=lambda x, y: 0.0, extra=(), wide=.085, toe=9, T=(-2.0, 12.0)):
        R.walk, R.hd, R.ground, R.wide, R.toe = list(walk), list(head), ground, wide, toe; R.tt = np.arange(T[0], T[1], .01); smo = np.hanning(41); smo /= smo.sum(); raw = np.array([line(R.walk, t) for t in R.tt]); pad = np.pad(raw, ((20, 20), (0, 0)), 'edge'); R.P = np.stack([np.convolve(pad[:, j], smo, 'valid') for j in (0, 1)], 1)
        R.H = np.array([track(R.hd, t) for t in R.tt], 'd'); v = np.gradient(R.P, .01, axis=0); R.V = v; R.S = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(R.P, axis=0), axis=1))]); E = R.S[-1]; R.feet = {}; at = lambda d: np.array([np.interp(d, R.S + np.arange(len(R.S)) * 1e-9, R.P[:, j]) for j in (0, 1)]); hd = lambda d: float(np.interp(d, R.S + np.arange(len(R.S)) * 1e-9, R.H)); when = lambda d: float(np.interp(d, R.S + np.arange(len(R.S)) * 1e-9, R.tt))
        D = [0.0]; n = max(0, int(round(E / step))); L = E / n if n else step; plants = {'L': [(-9, -8, 0.0)], 'R': [(-9, -8, 0.0)]}
        for j in range(1, n + 2):
            if not n: break
            S_ = 'RL'[j % 2]; d = min(j * L, E); a = max(d - 1.38 * L, .02 * L if j == 1 else 0) if j <= n else E - .38 * L; b = d - .62 * L if j <= n else None; t0 = when(a); t1 = when(b) if b is not None else t0 + .46
            if t1 - t0 < .26: t1 = t0 + .26
            plants[S_].append((t0, t1, d))
        for S_, q in (('L', 1), ('R', -1)):
            F = []
            for t0, t1, d in plants[S_]: h = hd(d); p = at(d) + (rz(h) @ np.array([q * wide, .012, 0]))[:2]; F.append((t0, t1, np.array([*p, ground(*p)]), h))
            for t0, t1, w, h in extra:
                if w == S_: c = np.array([np.interp(t1, R.tt, R.P[:, j]) for j in (0, 1)]); p = c + (rz(h) @ np.array([q * wide, .012, 0]))[:2]; F.append((t0, t1, np.array([*p, ground(*p)]), h))
            R.feet[S_] = sorted(F, key=lambda k: k[0])
        R.moving = np.linalg.norm(v, axis=1)
    def at(R, t): return np.array([np.interp(t, R.tt, R.P[:, 0]), np.interp(t, R.tt, R.P[:, 1])]), float(np.interp(t, R.tt, R.H)), float(np.interp(t, R.tt, R.moving))
    def foot(R, S_, t):   # -> where the ankle's floor point is, its heading, how far through a swing (0 = planted), roll of the foot
        F = R.feet[S_]; k = max(i for i, f in enumerate(F) if f[0] <= t); t0, t1, p, h = F[k]
        if k == 0 or t >= t1:   # planted; the heel lifts before the next swing
            nx = F[k + 1][0] if k + 1 < len(F) else 1e9; heel = max(0, 1 - (nx - t) / .30) if nx < 1e8 else 0; land = max(0, 1 - (t - t1) / .09) if k else 0; return p, h, 0.0, heel ** 1.5, land
        u = (t - t0) / (t1 - t0); a, ha = F[k - 1][2], F[k - 1][3]; w = u * u * (3 - 2 * u); q = a + (p - a) * w; up = max(0, p[2] - a[2]); q = q + np.array([0, 0, (.075 + .7 * up + .35 * max(0, a[2] - p[2])) * math.sin(math.pi * min(1, u * 1.05)) ** 1.0 if u < .952 else 0]); return q, ha + (h - ha) * w, u, max(0, 1 - u * 2.2), max(0, (u - .72) / .28)
    def place(R, t, soft=.16):   # the body's own frame: position (with floor height under it) and heading
        p, h, v = R.at(t); z = 0; W = 0
        for d in np.linspace(-soft, soft, 9): a = [R.foot(S_, t + d) for S_ in 'LR']; z += sum(min(f[0][2], 9) if f[2] == 0 else R.ground(*f[0][:2]) for f in a) / 2; W += 1
        return np.array([p[0], p[1], z / W]), h, v
def inv(P, h, x): return rz(-h) @ (np.asarray(x, 'd') - P)
class Swing:   # a hanging hem as a pendulum in the world: it lags when he walks, flies out when he turns, swings through when he stops
    def __init__(W, R, arm=(0, .17), k=11.0, c=3.1, wind=((0, (0, 0)),), T=(-1.9, 12.0)):
        W.t = np.arange(T[0], T[1], 1 / 120); A = np.array([np.array(R.at(t)[0]) + (rz(R.at(t)[1]) @ np.array([*arm, 0]))[:2] for t in W.t]); x = A[0].copy(); v = np.zeros(2); W.q = []
        for i, t in enumerate(W.t): w = track(wind, t) if len(wind) else (0, 0); g = np.array(w) * (1 + .35 * math.sin(t * 2.3) + .25 * math.sin(t * 5.1 + 1)); a = -k * (x - A[i]) - c * (v - g); v = v + a / 120; x = x + v / 120; W.q.append(x - A[i])
        W.q = np.array(W.q); W.H = np.array([R.at(t)[1] for t in W.t])
    def at(W, t): q = np.array([np.interp(t, W.t, W.q[:, j]) for j in (0, 1)]); h = float(np.interp(t, W.t, W.H)); return (rz(-h) @ np.array([*q, 0]))[:2]
HAN = np.hanning(13)[1:-1] / np.hanning(13).sum()
LOOSE = ('cape', 'fan', 'tail', 'dhoti'); HEM = .165   # the front pleats end this high above the floor
class Actor:
    hem_ = HEM; fan_ = 1.0
    def __init__(A, s):
        A.s = s; pb = s.rig.pose.bones; reset(s); bpy.context.view_layer.update(); A.hip = {S_: np.array(pb['upperleg01.' + S_].head) for S_ in 'LR'}; A.kn = {S_: np.array(pb['lowerleg01.' + S_].head) for S_ in 'LR'}; A.an = {S_: np.array(pb['foot.' + S_].head) for S_ in 'LR'}; A.ball = {S_: np.array(pb['foot.' + S_].tail) for S_ in 'LR'}
        A.th = np.linalg.norm(A.kn['L'] - A.hip['L']); A.sh = np.linalg.norm(A.an['L'] - A.kn['L']); sole = min(float(s.co[i].z) for i in range(len(s.co)) if s.isb[i]); A.ank = A.an['L'][2] - sole; A.sole = sole; A.cl = []
        for o in s.parts:
            n = o.name.split('.')[0]
            if n not in LOOSE: continue
            V = np.array([v.co[:] for v in o.data.vertices], 'd'); names = [g.name for g in o.vertex_groups]; W = np.zeros((len(V), len(names)))
            for i, v in enumerate(o.data.vertices):
                for g in v.groups: W[i, g.group] = g.weight
            W /= np.maximum(W.sum(1, keepdims=True), 1e-6)
            for m in o.modifiers:
                if m.type == 'ARMATURE': m.show_render = m.show_viewport = False
            nu = {'cape': 121, 'fan': 109, 'tail': 25, 'dhoti': 265}[n]; A.cl.append(dict(o=o, n=n, V=V, W=W, b=names, nu=nu, nv=len(V) // nu))
        import cv2; A.cv = cv2
        for c in A.cl:   # the cape lies OVER the back plate and the shoulder pieces
            if c['n'] != 'cape': continue
            dg = bpy.context.evaluated_depsgraph_get(); G = c['V'].reshape(c['nv'], c['nu'], 3); Y = G[..., 1].copy(); hit = [x for x in s.parts if any(k in x.name for k in ('plate', 'lame', 'guard', 'yoke', 'back', 'point', 'mantle', 'strap', 'sash', 'belt', 'pad')) and x.type == 'MESH'] + [s.b]; c['hit'] = [x.name for x in hit]
            from mathutils.bvhtree import BVHTree; T = [BVHTree.FromPolygons([tuple(v.co) for v in x.data.vertices], [p.vertices[:] for p in x.data.polygons]) for x in hit]
            for k in range(0, c['nv'], 1):
                for i in range(0, c['nu'], 2):
                    x, y, z = G[k, i]
                    for tr in T:
                        h = tr.ray_cast(Vector((x, .9, z)), Vector((0, -1, 0)), 1.2)
                        if h[0] is not None and k > 1: Y[k, i] = max(Y[k, i], h[0].y + .016)
                if c['nu'] > 2: Y[k, 1:-1:2] = np.maximum(Y[k, 1:-1:2], (Y[k, 0:-2:2] + Y[k, 2::2]) / 2)
            E_ = np.maximum(Y - G[..., 1], 0).astype('f'); E_ = cv2.dilate(E_, np.ones((3, 7))); E_ = cv2.GaussianBlur(E_, (0, 0), 3.0); 
            for k in range(1, c['nv']): E_[k] = np.maximum(E_[k], E_[k - 1] * .955)
            G[..., 1] += E_; c['V'] = G.reshape(-1, 3)
        for c in A.cl:   # the hidden part of the leg is slimmer, so it never comes through the cloth
            if c['n'] != 'dhoti': continue
            hem = float(np.median(c['V'].reshape(c['nv'], c['nu'], 3)[-1, :, 2])); me = s.b.data; n = len(me.vertices); kb = me.shape_keys.key_blocks; b = np.zeros(n * 3, 'f'); kb[0].data.foreach_get('co', b); b = b.reshape(-1, 3); D = np.zeros_like(b); ss = lambda x: np.clip(x, 0, 1) ** 2 * (3 - 2 * np.clip(x, 0, 1)); z = b[:, 2]
            for S_ in 'LR':
                H_, K_, N_ = A.hip[S_], A.kn[S_], A.an[S_]; ax = np.stack([np.interp(z, [N_[2], K_[2], H_[2]], [N_[k], K_[k], H_[k]]) for k in (0, 1)], -1); d = b[:, :2] - ax; w = .36 * ss((z - hem - .02) / .12) * (1 - ss((z - H_[2] + .22) / .16)) * (np.hypot(*d.T) < .15) * (np.sign(b[:, 0]) == np.sign(H_[0])); D[:, :2] -= d * w[:, None]
            for k in kb: q_ = np.zeros(n * 3, 'f'); k.data.foreach_get('co', q_); k.data.foreach_set('co', q_ + D.ravel())
            me.update(); print('legs slimmer under the cloth: hem %.2f, %d points, up to %.3f m' % (hem, int((np.abs(D).max(1) > .001).sum()), float(np.hypot(D[:, 0], D[:, 1]).max())), flush=True)
    def legs(A, R, t, P, h, v, bob=1.0):   # called inside perform3, after the standing pose
        if getattr(R, 'cap', 0): return A.recorded(R, t, P, h)
        s = A.s; pb = s.rig.pose.bones; go = min(1, v / .9); F = {S_: R.foot(S_, t) for S_ in 'LR'}; tgt = {}; roll = {}; 
        for q, S_ in ((1, 'L'), (-1, 'R')):
            p, hh, u, heel, land = F[S_]; a = inv(P, h, p); d = hh - h; f = rz(d + q * R.toe) @ np.array([0, -1.0, 0]); up = .085 * heel; a = a + np.array([0, 0, A.ank + A.sole + up]) + f * (.060 * heel); tgt[S_] = a; roll[S_] = (f, heel, land)
        fw = [F[S_][0] for S_ in 'LR']; sp = abs(inv(P, h, fw[0])[1] - inv(P, h, fw[1])[1]); drop = .006 + .012 * go; sway = .016 * go * sum((1 if F[S_][2] == 0 else 0) * q for q, S_ in ((1, 'L'), (-1, 'R')))
        for _ in range(4):
            for S_ in 'LR':
                H = A.hip[S_] + np.array([0, 0, -drop]); d = tgt[S_] - H; l = .992 * (A.th + A.sh); n = np.linalg.norm(d)
                if n > l: r2 = l * l - d[0] ** 2 - d[1] ** 2; drop += max(0, (H[2] - tgt[S_][2]) - math.sqrt(max(r2, .01)))
        A.drop = drop; s.rig.location = (0, 0, -drop); bpy.context.view_layer.update(); lift = np.array([0, 0, drop])
        def swingto(bone, a, b, d):   # turn a bone so that the line a->b points along d
            q = Vector(b - a).rotation_difference(Vector(d)); x = pb[bone]; hd = x.head.copy(); x.matrix = Matrix.Translation(hd) @ q.to_matrix().to_4x4() @ Matrix.Translation(-hd) @ x.matrix; bpy.context.view_layer.update()
        for q, S_ in ((1, 'L'), (-1, 'R')):
            H = np.array(pb['upperleg01.' + S_].head); T_ = tgt[S_] + lift; d = T_ - H; n = min(np.linalg.norm(d), .9985 * (A.th + A.sh)); d = d / np.linalg.norm(d); f, heel, land = roll[S_]; ca = (A.th ** 2 + n * n - A.sh ** 2) / (2 * A.th * n); ca = min(1, max(-1, ca)); pole = f * .9 + np.array([q * .10, 0, 0]); pole = pole - d * pole.dot(d); pole /= np.linalg.norm(pole); K = H + d * A.th * ca + pole * A.th * math.sqrt(1 - ca * ca)
            swingto('upperleg01.' + S_, H, np.array(pb['lowerleg01.' + S_].head), K - H); K = np.array(pb['lowerleg01.' + S_].head); swingto('lowerleg01.' + S_, K, np.array(pb['foot.' + S_].head), T_ - K)
            pitch = math.radians(-34 * heel + 17 * land * (0 if heel else 1)); w = A.ball[S_] - A.an[S_]; w = w / np.linalg.norm(w); base = math.atan2(w[2], math.hypot(w[0], w[1])); e = base + pitch; s.aim('foot.' + S_, tuple(f * math.cos(e) + np.array([0, 0, math.sin(e)])))
        A.F = F; return drop
    def turnm(A, bone, M3):   # turn a bone by a matrix, about its own head
        x = A.s.rig.pose.bones[bone]; bpy.context.view_layer.update(); hd = x.head.copy(); x.matrix = Matrix.Translation(hd) @ Matrix([tuple(map(float, r)) for r in M3]).to_4x4() @ Matrix.Translation(-hd) @ x.matrix; bpy.context.view_layer.update()
    def recorded(A, R, t, P, h, still=.85):   # mocap3.Motion: hips, back, shoulders and legs of a real person; called inside perform3 after the standing pose
        from mocap3 import power, ortho
        s = A.s; pb = s.rig.pose.bones; pel, che = ortho(R._i(R.pel, t)), ortho(R._i(R.che, t)); s.rig.location = (0, 0, 0); bpy.context.view_layer.update(); A.turnm('root', pel); part = power(che @ pel.T, .25)
        for b in ('spine04', 'spine03', 'spine02', 'spine01'): A.turnm(b, part)
        back = power(che.T, still * .5); A.turnm('neck02', back); A.turnm('head', back)   # the head stays level while the chest turns and sways, as with everybody who looks at something
        F = {S_: R.foot(S_, t) for S_ in 'LR'}; leg = A.th + A.sh; tgt, dirs = A.steps(R, t, P, h); A.piv = np.array(s.rig.data.bones['root'].head_local)
        drop = A.sink(R, t); A.drop = drop; s.rig.location = (0, 0, -drop); bpy.context.view_layer.update(); lift = np.array([0, 0, drop])
        def swingto(bone, a, b, d): A.turnm(bone, np.array(Vector(b - a).rotation_difference(Vector(d)).to_matrix()))
        for q, S_ in ((1, 'L'), (-1, 'R')):
            H = np.array(pb['upperleg01.' + S_].head); T_ = tgt[S_] + lift; d = T_ - H; n = min(np.linalg.norm(d), .9985 * leg); d = d / np.linalg.norm(d); f, fd = dirs[S_]; ca = min(1, max(-1, (A.th ** 2 + n * n - A.sh ** 2) / (2 * A.th * n))); pole = f * .55 + np.array([q * .06, -.5, 0]); pole = pole - d * pole.dot(d); pole /= np.linalg.norm(pole); K = H + d * A.th * ca + pole * A.th * math.sqrt(1 - ca * ca)
            swingto('upperleg01.' + S_, H, np.array(pb['lowerleg01.' + S_].head), K - H); K = np.array(pb['lowerleg01.' + S_].head); swingto('lowerleg01.' + S_, K, np.array(pb['foot.' + S_].head), T_ - K); s.aim('foot.' + S_, tuple(fd))
        A.F = F; return drop
    def low(A, R, t):   # how far the lowest sole is above the ground: somebody who walks or turns slowly always stands on one foot, so this much goes off again (a pivot on the heel used to float for a third of a second)
        C_ = A.__dict__.setdefault('_low', {})
        def gap(k):
            if (id(R), k) not in C_:
                u = k / 50; P, h, _ = R.place(u); tgt, dirs = A.steps(R, u, P, h, True); L = []
                for S_ in 'LR': w = A.ball[S_] - A.an[S_]; l = np.linalg.norm(w); a_ = math.asin(max(-1, min(1, dirs[S_][1][2]))) - math.atan2(w[2], math.hypot(w[0], w[1])); L += [tgt[S_][2] - A.an[S_][2] * math.cos(a_) - .045 * math.sin(a_), tgt[S_][2] + l * dirs[S_][1][2] - A.ball[S_][2] * math.cos(a_)]   # heel, ball
                C_[id(R), k] = max(0, min(L) - .002)
            return C_[id(R), k]
        x = t * 50; k0 = int(math.floor(x)); g = lambda k: sum(max(gap(k + a + b) for b in (-1, 0, 1)) * w for a, w in zip(range(-5, 6), HAN)); return g(k0) * (1 - x + k0) + g(k0 + 1) * (x - k0)
    def steps(A, R, t, P, h, raw=False):   # where both ankles are, in his own space, and which way the feet point
        tgt = {}; dirs = {}; lo = 0 if raw else A.low(R, t)
        for S_ in 'LR':
            p, hh, sw_, pit, _ = R.foot(S_, t); w = A.ball[S_] - A.an[S_]; l = np.linalg.norm(w); base = math.atan2(w[2], math.hypot(w[0], w[1])); pit = min(getattr(R, 'toeup', 24), pit); e = base + math.radians(max(-62, pit)); f = rz(hh - h) @ np.array([0, -1.0, 0]); d = f * math.cos(e) + np.array([0, 0, math.sin(e)]); b = inv(P, h, p); b[2] = p[2] + A.ball[S_][2] + .012 * min(1, max(0, -pit) / 12) + max(0, math.sin(math.radians(max(0, pit)))) * l * .55; dirs[S_] = (f, d); tgt[S_] = b - d * l - np.array([0, 0, lo])
        return tgt, dirs
    def sink(A, R, t):   # how much the hips go down: as recorded while he moves, and enough for both legs to reach; the largest need of the moment, softened, so no knee ever snaps straight
        C_ = A.__dict__.setdefault('_sink', {}); leg = A.th + A.sh; l = .992 * leg
        def need(k):
            if (id(R), k) not in C_:
                u = k / 50; P, h, _ = R.place(u); tgt, _ = A.steps(R, u, P, h); pel = R._i(R.pel, u); w_ = float(R._i(R.still, u)) if R.tall else 0; l = leg * (.992 + .0045 * w_); d_ = max(-.015, .010 - R._i(R.z, u) * leg / .86) * (1 - w_) - .03 * w_ + A.low(R, u)   # who stands stands tall: the leg that carries him is nearly straight
                for _ in range(2):
                    for S_ in 'LR':
                        H = A.piv + pel @ (A.hip[S_] - A.piv) - np.array([0, 0, d_]); d = tgt[S_] - H
                        if np.linalg.norm(d) > l: d_ += max(0, (H[2] - tgt[S_][2]) - math.sqrt(max(l * l - d[0] ** 2 - d[1] ** 2, .01)))
                C_[id(R), k] = d_
            return C_[id(R), k]
        x = t * 50; k0 = int(math.floor(x)); g = lambda k: sum(max(need(k + a + b) for b in range(-3, 4)) * w for a, w in zip(range(-5, 6), HAN)); return g(k0) * (1 - x + k0) + g(k0 + 1) * (x - k0)
    def captured(A, R, t):   # the recorded arms as gestures (acting.G): a wider upper arm, because of armour and shawl
        o = {}
        for S_ in 'LR':
            u, l, w = R._i(R.arm[S_], t); u = u + np.array([getattr(A, 'wide_', .10), 0, 0]); l = l + np.array([.03, 0, 0]); w = w * .5 + l * .5; up = max(0, min(1, (l[2] + .75) / .6)); o[S_] = (tuple(u), tuple(l), tuple(w), (-1 + .7 * up, .1, .9 * up), getattr(A, 'curl_', 30))
        return o
    def namaste(A, w, at=(.22, -.165), gap=.0185, tip=.30):   # after the pose: palm on palm in the middle of the chest, worked out from where the shoulders are now (gestures alone left the palms 5 cm apart, one higher, fingers bent back: owner, Dec 24 2026 "hands"). w 0..1; at = in front of / below the shoulders; gap = half the space between the two hand bones; tip = how far the fingers lean forward
        if w <= 0: return
        from acting import palm, palm_n
        s = A.s; pb = s.rig.pose.bones; up_ = bpy.context.view_layer.update; up_(); p = lambda n: np.array(pb[n].head); L, R_ = p('upperarm01.L'), p('upperarm01.R'); x = L - R_; x[2] = 0; x /= np.linalg.norm(x); fw = np.array([x[1], -x[0], 0]); m = (L + R_) / 2; d = fw * tip + np.array([0, 0, 1.0]); d /= np.linalg.norm(d); side = np.cross(x, d); un = lambda v: v / np.linalg.norm(v); C0 = m + fw * at[0] + np.array([0, 0, at[1]])
        if not hasattr(s, '_pn'): s._pn = {k: palm_n(s, k) for k in 'LR'}
        def swing(b, a, c, to): A.turnm(b, np.array(Vector(c - a).rotation_difference(Vector(to - a)).to_matrix())); up_()
        for q, S_ in ((1, 'L'), (-1, 'R')):
            H, E, W = p('upperarm01.' + S_), p('lowerarm01.' + S_), p('wrist.' + S_); hd = un(np.array(pb['wrist.' + S_].tail) - W); n0 = np.array(pb['wrist.' + S_].matrix.to_3x3() @ s._pn[S_]); T_ = W + (C0 + x * q * gap - W) * w; a_, b_ = np.linalg.norm(E - H), np.linalg.norm(W - E); v = T_ - H; l = min(np.linalg.norm(v), .995 * (a_ + b_)); v = un(v); po = E - H; po = un(po - v * po.dot(v)); ca = (a_ * a_ + l * l - b_ * b_) / (2 * a_ * l); ca = max(-1, min(1, ca)); K = H + v * a_ * ca + po * a_ * math.sqrt(1 - ca * ca)
            swing('upperarm01.' + S_, H, E, K); swing('lowerarm01.' + S_, p('lowerarm01.' + S_), p('wrist.' + S_), H + v * l); s.aim('wrist.' + S_, tuple(un(hd * (1 - w) + (d - x * q * .105) * w))); palm(s, S_, tuple(un(n0 * (1 - w) - x * q * w))); up_(); W2 = p('wrist.' + S_); h2 = p('finger3-1.' + S_) - W2; to2 = un(d - x * q * .035) * np.linalg.norm(h2); swing('wrist.' + S_, W2, W2 + h2, W2 + h2 * (1 - w) + to2 * w)   # the line from the wrist to the knuckles is what the eye sees: turning the palm had tipped it, and the hands crossed (Yudhishthira, Dec 27 2026)
            sg = 1 if side.dot(p('finger5-1.' + S_) - p('finger2-1.' + S_)) > 0 else -1
            for f in range(1, 6):   # fingers straight and side by side, the thumb along the first finger
                for j in (1, 2, 3):
                    b = 'finger%d-%d.%s' % (f, j, S_); c = un(np.array(pb[b].tail) - np.array(pb[b].head)); fan = {1: -.42 if j == 1 else -.16, 2: -.05, 3: 0, 4: .05, 5: .10}[f]; to = un(d + side * fan * sg - x * q * (.085 if f > 1 else .02)); s.aim(b, tuple(un(c * (1 - w) + to * w)))
        A.nailsout(w)
    def nailsout(A, w=1):   # joined palms: finger beside finger, and every finger rolls until its nail looks away from the palm (Yudhishthira's nails, M26, Dec 27 2026)
        s = A.s; pb = s.rig.pose.bones; db = s.rig.data.bones; g = getattr(s, 'gi', {}).get('fingernails'); bpy.context.view_layer.update()
        if g is None or w <= 0: return
        if not hasattr(s, '_nail'):
            s._nail = {}; T = s.rig.matrix_world.inverted().to_3x3() @ s.b.matrix_world.to_3x3(); gn = {q.index: q.name for q in s.b.vertex_groups}
            for v in s.b.data.vertices:
                k = {gn.get(q.group): q.weight for q in v.groups}
                if k.get('fingernails', 0) > .5: b = max(((a, n) for n, a in k.items() if n and n.startswith('finger') and n[6:7].isdigit()), default=(0, None))[1]; s._nail.setdefault(b, []).append(np.array(T @ v.normal))
            s._nail = {b: np.array(db[b].matrix_local.to_3x3().inverted() @ Vector(np.mean(N, 0))) for b, N in s._nail.items() if b}
        x = np.array(pb['upperarm01.L'].head) - np.array(pb['upperarm01.R'].head); x[2] = 0; x /= np.linalg.norm(x); s._roll = {}
        P = lambda f, j, S_: np.array(pb['finger%d-%d.%s' % (f, j, S_)].head if j < 4 else pb['finger%d-3.%s' % (f, S_)].tail); gap = lambda f, j: float((P(f, j, 'L') - P(f, j, 'R')) @ x); G = lambda: {f: [round(gap(f, j) * 1000, 1) for j in (1, 2, 3, 4)] for f in (2, 3, 4, 5)}; s._gap = [G()]
        for q, S_ in ((1, 'L'), (-1, 'R')):   # the palms stood like a V, closed at the thumb and open at the little finger: turned about the length of the hand until they are parallel
            ax = P(3, 1, S_) - np.array(pb['wrist.' + S_].head); ax /= np.linalg.norm(ax); k = P(5, 1, S_) - P(2, 1, S_); k -= ax * (k @ ax); k2 = k - x * (k @ x) * w; k2 -= ax * (k2 @ ax); r = math.atan2(ax @ np.cross(k, k2), k @ k2); A.turnm('wrist.' + S_, np.array(Matrix.Rotation(r, 3, Vector(ax)))); s._gap += [round(math.degrees(r), 1)]
        bpy.context.view_layer.update(); s._gap += [G()]
        for f, R_ in ((2, (0, .0215, .0195, .0165)), (3, (0, .0185, .0165, .0125)), (4, (0, .0165, .0155, .0125)), (5, (0, .0145, .0135, .0115))):   # the two first fingers went through each other, the left one covered the right one's nail and the flesh glowed where they met: at every joint a finger's thickness between the pair
            moved = False
            for j in (1, 2, 3):
                e = (R_[j] - gap(f, j + 1)) / 2 * w
                if abs(e) < .0004 or (e < 0 and not moved): continue
                moved = True   # the joints after it turn back, so that the pair stays parallel
                for q, S_ in ((1, 'L'), (-1, 'R')): h0, t0 = P(f, j, S_), P(f, j + 1, S_); A.turnm('finger%d-%d.%s' % (f, j, S_), np.array(Vector(t0 - h0).rotation_difference(Vector(t0 + x * q * e - h0)).to_matrix()))
                bpy.context.view_layer.update()
        s._gap += [G()]
        for q, S_ in ((1, 'L'), (-1, 'R')):
            for f in range(2, 6):
                b = 'finger%d-3.%s' % (f, S_)
                if b not in s._nail: continue
                ax = np.array(pb[b].tail) - np.array(pb[b].head); ax /= np.linalg.norm(ax); n = np.array(pb[b].matrix.to_3x3() @ Vector(s._nail[b])); n -= ax * (n @ ax); o = x * q; o = o - ax * (o @ ax); r = math.atan2(ax @ np.cross(n, o), n @ o) * w; s._roll[b] = round(math.degrees(r))
                for j in (1, 2, 3): c = pb['finger%d-%d.%s' % (f, j, S_)]; A.turnm(c.name, np.array(Matrix.Rotation(r / 3, 3, Vector(np.array(c.tail) - np.array(c.head)))))
    def arms(A, R, t, v):   # swinging opposite to the legs: {'L': gesture tuple, 'R': ...} for perform3(arms=)
        go = min(1, v / .9); o = {}
        for q, S_ in ((1, 'L'), (-1, 'R')):
            other = 'R' if S_ == 'L' else 'L'; P, h, _ = R.place(t); y = [inv(P, h, R.foot(k, t)[0])[1] for k in (other, S_)]; k = float(np.clip((y[0] - y[1]) / .66, -1, 1)) * go; o[S_] = ((.30, .05 + .30 * k, -1), (.06, -.34 + .34 * k, -1), (.02, -.28 + .3 * k, -1), (-1, .1, 0), 20)
        return o
    def cloth(A, R, t, sw, wind=0.0):   # after the pose: skin the loose cloth by hand, let it swing, keep it off the legs
        s = A.s; cv2 = A.cv; pb = s.rig.pose.bones; db = s.rig.data.bones; bpy.context.view_layer.update(); M = {}
        def skin_(c):
            H = np.c_[c['V'], np.ones(len(c['V']))]; o = np.zeros((len(H), 3))
            for j, b in enumerate(c['b']):
                w = c['W'][:, j]
                if b not in pb or w.max() < 1e-4: continue
                if b not in M: M[b] = np.array(pb[b].matrix @ db[b].matrix_local.inverted())
                o += (H @ M[b].T)[:, :3] * w[:, None]
            return o
        for c in A.cl:   # the cloth was built with a small step under the belt: the front falls straight from the belt instead (once per figure)
            if c['n'] not in ('fan', 'dhoti') or c.get('hung'): continue
            c['hung'] = True; V = c['V'].reshape(c['nv'], c['nu'], 3).copy(); zm = np.median(V[..., 2], 1); k = int(np.argmin(np.abs(zm - (zm[0] - .30)))); u = ((zm[0] - zm[:k + 1]) / (zm[0] - zm[k]))[:, None]; y0 = V[0, :, 1][None]; ch = y0 * (1 - u) + V[k, :, 1][None] * u
            m = np.clip((-.02 - V[:k + 1, :, 1]) / .06, 0, 1) if c['n'] == 'dhoti' else 1.0; V[:k + 1, :, 1] += (np.minimum(ch, V[:k + 1, :, 1] + .012) - V[:k + 1, :, 1]) * m; V[..., 1] += (cv2.GaussianBlur(V[..., 1].astype('f'), (0, 0), sigmaX=.01, sigmaY=1.2) - V[..., 1]) * (np.linspace(0, 1, c['nv'])[:, None] > .02) * m if c['n'] == 'fan' else 0; c['V'] = V.reshape(-1, 3)
        P = {id(c): skin_(c).reshape(c['nv'], c['nu'], 3) for c in A.cl}; q = sw.at(t); v = R.at(t)[2]; X0, X1, Z0, Z1, st = -.75, .75, -.1, 1.45, .0125; nx, nz = int((X1 - X0) / st), int((Z1 - Z0) / st); front = np.full((nz, nx), 9.0, 'f'); back = np.full((nz, nx), -9.0, 'f')
        for c in A.cl:
            if c['n'] != 'dhoti': continue
            G = P[id(c)]; nv = c['nv']; soft_ = np.stack([cv2.GaussianBlur(np.hstack([G[:, :-1, j]] * 3).astype('f'), (0, 0), 9)[:, c['nu'] - 1:2 * (c['nu'] - 1)] for j in range(3)], -1); k = (np.linspace(0, 1, nv) ** 1.2 * min(.92, .55 * min(1, .25 + v) * getattr(A, 'drape_', 1.0)))[:, None, None]; G[:, :-1] = G[:, :-1] * (1 - k) + soft_ * k; G[:, -1] = G[:, 0]; w = np.linspace(0, 1, nv)[:, None] ** 2; G[..., 1] += w * (.10 * np.clip(q[1], -.3, .5)) + w * .010 * np.sin(np.linspace(0, 1, c['nu'])[None] * 50 + t * 7) * min(1, v); G[..., 0] += w * .10 * np.clip(q[0], -.4, .4)
            up_, kn_, an_ = ([np.array(pb[b + S_].head) for S_ in 'LR'] for b in ('upperleg01.', 'lowerleg01.', 'foot.')); z = G[..., 2]; ax = []   # both legs stay INSIDE the skirt: a band stretched round the two of them at every height
            for S_ in (0, 1): zz = [an_[S_][2], kn_[S_][2], up_[S_][2]]; zz = [zz[0], max(zz[1], zz[0] + .01), max(zz[2], zz[1] + .02)]; ax.append([np.interp(z, zz, [an_[S_][j], kn_[S_][j], up_[S_][j]]) for j in (0, 1)])
            cx, cy = (ax[0][0] + ax[1][0]) / 2, (ax[0][1] + ax[1][1]) / 2; hx, hy = (ax[0][0] - ax[1][0]) / 2, (ax[0][1] - ax[1][1]) / 2; hl = np.hypot(hx, hy) + 1e-6
            if 'th' not in c:   # every thread keeps its own direction round the legs, so the cloth can never fold through itself
                V0 = c['V'].reshape(G.shape); m0 = (V0[:, :-1].max(1) + V0[:, :-1].min(1)) / 2; th = np.unwrap(np.arctan2(V0[..., 1] - m0[:, None, 1], V0[..., 0] - m0[:, None, 0]), axis=1); sg = np.sign(th[:, -1] - th[:, 0])[:, None]; th = np.maximum.accumulate(th * sg, 1) * sg; c['th'] = th
            ux, uy = np.cos(c['th']), np.sin(c['th']); r_ = (G[..., 0] - cx) * ux + (G[..., 1] - cy) * uy; co_ = np.abs(ux * hx + uy * hy) / hl; si_ = np.sqrt(np.maximum(1 - co_ ** 2, 1e-6))
            kz = (kn_[0][2] + kn_[1][2]) / 2; rho = np.interp(z, [.05, .18, kz - .12, kz, kz + .15, kz + .30], [.062, .066, .084, .088, .080, .02]); side = rho / si_; end = hl * co_ + np.sqrt(np.maximum(rho ** 2 - (hl * si_) ** 2, 0)); rq = np.where(side * co_ <= hl, side, end); rn = .5 * (r_ + rq + np.sqrt((r_ - rq) ** 2 + .016 ** 2)); f_ = np.clip((kz + .32 - z) / .24, 0, 1); f_ = f_ * f_ * (3 - 2 * f_)
            G[..., 0] += (cx + ux * rn - G[..., 0]) * f_; G[..., 1] += (cy + uy * rn - G[..., 1]) * f_
            Q = G.reshape(-1, 3); ix = np.clip(((Q[:, 0] - X0) / st).astype(int), 0, nx - 1); iz = np.clip(((Q[:, 2] - Z0) / st).astype(int), 0, nz - 1); np.minimum.at(front, (iz, ix), Q[:, 1].astype('f')); np.maximum.at(back, (iz, ix), Q[:, 1].astype('f'))
        for S_ in 'LR':   # shins and heels push the cloth too, below the hem
            a, b = np.array(pb['lowerleg01.' + S_].head), np.array(pb['foot.' + S_].head)
            for u in np.linspace(0, 1, 40):
                c0 = a + (b - a) * u; rr = .062 - .018 * u
                for dx in np.linspace(-.9, .9, 7) * rr: d_ = math.sqrt(rr * rr - dx * dx); i, j = np.clip(int((c0[2] - Z0) / st), 0, nz - 1), np.clip(int((c0[0] + dx - X0) / st), 0, nx - 1); front[i, j] = min(front[i, j], c0[1] - d_); back[i, j] = max(back[i, j], c0[1] + d_)
        ke = np.ones((7, 7)); front = -cv2.dilate(-front, ke); back = cv2.dilate(back, ke); front = np.where(front > 8, .3, front); back = np.where(back < -8, -.3, back); front = np.minimum(front, cv2.GaussianBlur(front, (0, 0), 2.5)); back = np.maximum(back, cv2.GaussianBlur(back, (0, 0), 2.5)); look_ = lambda M_, Q: M_[np.clip(((Q[..., 2] - Z0) / st).astype(int), 0, nz - 1), np.clip(((Q[..., 0] - X0) / st).astype(int), 0, nx - 1)]
        for c in A.cl:
            G = P[id(c)]; nv, nu = c['nv'], c['nu']; v_ = np.linspace(0, 1, nv)[:, None]; u_ = np.linspace(0, 1, nu)[None]
            if c['n'] == 'cape':
                a = v_ ** 1.35; m = np.hypot(*q); live = .35 + min(1.5, m * 3 + wind); G[..., 0] += a * q[0] + a * .018 * live * np.sin(v_ * 4 - t * 4.2 + u_ * 2); G[..., 1] += a * max(q[1], -.05) + a * live * (.030 * np.sin(u_ * 9 + v_ * 3.2 - t * 5.3) + .020 * np.sin(u_ * 4.3 - v_ * 5 + t * 3.7)); G[..., 1] += a * .030 * np.sin(u_ * 21 + 1.5 * np.sin(v_ * 2.4)); G[..., 0] += (u_ - .5) * a * .22 * min(1, m * 2); G[..., 2] += .5 * (m * a) ** 2 / 1.16
                need = np.maximum(look_(back, G) + .020 - G[..., 1], 0).astype('f'); need = cv2.GaussianBlur(cv2.dilate(need, np.ones((3, 9))), (0, 0), 3); G[..., 1] += need
            elif c['n'] in ('fan', 'tail'):
                if getattr(A, 'mid_', 0) and 'root' in pb: B_ = np.array(pb['root'].matrix @ db['root'].matrix_local.inverted()); G[..., 0] += ((np.c_[c['V'], np.ones(len(c['V']))] @ B_[0]).reshape(nv, nu) - G[..., 0]) * A.mid_ * np.clip(v_ / .25, 0, 1)   # heavy pleats hang from the belt in the middle, they do not run after each leg
                a = v_ ** 1.5 * A.fan_; G[..., 0] += a * .45 * q[0]; G[..., 1] += a * .38 * np.clip(q[1], -.4, .5) + a * .012 * np.sin(v_ * 5 - t * 5) * min(1, .2 + v); 
                if c['n'] == 'fan': z1 = float(np.median(G[-1, :, 2])); zk = z1 + .55; lo = max(A.hem_, z1); G[..., 2] = np.where(G[..., 2] < zk, zk - (zk - G[..., 2]) * (zk - lo) / (zk - z1), G[..., 2])   # the pleats end just above the feet
                for _ in range(2): need = np.maximum(G[..., 1] - (look_(front, G) - (.014 if c['n'] == 'fan' else .032)), 0).astype('f'); rw = max(3, int(.10 / 1.0 * nv) | 1); need = cv2.GaussianBlur(cv2.dilate(need, np.ones((rw, 21))), (0, 0), sigmaX=6, sigmaY=max(1.0, rw / 4)); G[..., 1] -= need   # wide and soft: the pleats keep their shape
                if c['n'] == 'fan':   # hanging cloth is taut: over a hip or a knee it runs straight from the belt and comes back only slowly below, never a kink that shows the skirt behind it
                    y = G[..., 1].copy(); dz = np.abs(np.diff(G[..., 2], axis=0)); fr = np.linspace(0, 1, nv)
                    for i in range(1, nv): y[i] = np.minimum(y[i], y[i - 1] + .22 * dz[i - 1])
                    for i in range(nv - 2, 0, -1): y[i] = np.minimum(y[i], y[i + 1] + .45 * dz[i])
                    d_ = (y - G[..., 1]).astype('f'); G[..., 1] += cv2.GaussianBlur(d_, (0, 0), sigmaX=2, sigmaY=max(1.0, nv * .03)) * np.clip(fr / .06, 0, 1)[:, None]
            me = c['o'].data; me.vertices.foreach_set('co', G.reshape(-1, 3).astype('f').ravel()); me.update()
    def tuck(A):   # seen from behind: what lies under the cape (shoulder plates, their rims) or under the mantle (hair) is left out, so nothing can prick through the cloth
        from mathutils.bvhtree import BVHTree
        s = A.s; cape = next((c for c in A.cl if c['n'] == 'cape'), None); dg = bpy.context.evaluated_depsgraph_get(); bpy.context.view_layer.update()
        def posed(o): e = o.evaluated_get(dg); me = e.to_mesh(); q = np.zeros(len(me.vertices) * 3, 'f'); me.vertices.foreach_get('co', q); F = [p.vertices[:] for p in me.polygons]; e.to_mesh_clear(); return q.reshape(-1, 3).astype('d'), F
        def cut(o, bad):
            g = o.vertex_groups.get('tuck') or o.vertex_groups.new(name='tuck'); g.remove(list(range(len(o.data.vertices)))); i = np.nonzero(bad)[0].tolist(); i and g.add(i, 1.0, 'REPLACE')
            if 'tuck' not in o.modifiers: m = o.modifiers.new('tuck', 'MASK'); m.vertex_group = 'tuck'; m.invert_vertex_group = True; o.modifiers.move(len(o.modifiers) - 1, 1)
        def bare(o):   # the posed points themselves: only the skeleton at work
            L = [(m, m.show_viewport) for m in o.modifiers if m.type != 'ARMATURE']; [setattr(m, 'show_viewport', False) for m, _ in L]; bpy.context.view_layer.update(); q = posed(o)[0]; [setattr(m, 'show_viewport', x) for m, x in L]; return q
        if cape is not None:
            G = np.zeros(len(cape['o'].data.vertices) * 3, 'f'); cape['o'].data.vertices.foreach_get('co', G); G = G.reshape(cape['nv'], cape['nu'], 3); zz = G[..., 2].mean(1); od = np.argsort(zz); x0, x1 = G[..., 0].min(1)[od], G[..., 0].max(1)[od]; zz = zz[od]; cy_ = np.full((160, 160), -9.0, 'f'); ij = lambda q: (np.clip((q[..., 2] / .0125).astype(int), 0, 159), np.clip(((q[..., 0] + 1) / .0125).astype(int), 0, 159)); np.maximum.at(cy_, ij(G), G[..., 1]); on_ = A.cv.erode(A.cv.dilate((cy_ > -8).astype('u1'), np.ones((7, 5))), np.ones((7, 7))) > 0; cy_ = A.cv.dilate(cy_, np.ones((7, 5)))
            for o in s.parts:
                if o.name.split('.')[0] not in ('lame', 'lrim', 'rivet', 'rim', 'plate', 'curl', 'pad'): continue
                q = bare(o); sh = o.name.split('.')[0] in ('lame', 'lrim', 'rivet', 'rim'); cut(o, (q[:, 1] > cy_[ij(q)] - (.12 if sh else .055)) & (A.cv.dilate(on_.astype('u1'), np.ones((5, 3))) > 0 if sh else on_)[ij(q)])   # the shoulder plates reach furthest over the corner of the cape
        mn = next((o for o in s.parts if o.name.split('.')[0] == 'mantle'), None)
        if mn is not None:
            V, F = posed(mn); tr = BVHTree.FromPolygons([tuple(v) for v in V], F); c = V.mean(0); C = Vector((float(c[0]), float(c[1]), float(V[:, 2].min()) - .02)); zt, zb = V[:, 2].max() + .005, V[:, 2].min() + .02
            def hide(Q):   # real.hairs asks for every lock: the first point that must not be seen (None = all of it is free)
                for i, q in enumerate(Q):
                    if q[2] > zt: continue
                    v = Vector(q); rear = q[1] > c[1] - .02
                    if rear:   # level with the hair: does the cloth stand between it and the neck? then it would have come through
                        d = Vector((q[0] - c[0], q[1] - c[1], 0)); l = max(d.length, 1e-4); h = tr.ray_cast(Vector((c[0], c[1], q[2])), d / l, l + .004)
                        if h[0] is not None or q[2] < zb: g_ = max(.05, (h[0] - Vector((c[0], c[1], q[2]))).length - .016) if h[0] is not None else min(l, .07); w_ = c + 0.0; w_[:2] = np.array(c[:2]) + np.array(d[:2]) / l * g_; w_[2] = q[2] - .035; return i, w_   # it bends into the collar
                    elif i > 8 and tr.find_nearest(v, .022)[0] is not None: return i, None
                return None
            import real; s.hidehair = hide; bpy.context.view_layer.update(); real.hairs(s, s.hm); s.hidehair = None
        bpy.context.view_layer.update()
def rigged(turn_of):   # every lamp hangs on one ring that turns against his heading, and the sky with it, so the light stays still in the world
    e = bpy.data.objects.get('lampring')
    if e is None: e = bpy.data.objects.new('lampring', None); bpy.context.collection.objects.link(e)
    for o in [o for o in bpy.data.objects if o.type == 'LIGHT' and o.parent is None]: o.parent = e
    mp = next(n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'MAPPING'); z0 = mp.inputs['Rotation'].default_value[2]
    def turn(deg): e.rotation_euler = (0, 0, math.radians(deg)); mp.inputs['Rotation'].default_value[2] = z0 - math.radians(deg)
    return turn
def hairlight(rim=False):   # the strong light from behind bleaches black hair, so hair is kept out of it (look3.place) - but place() runs before a fresh worker has any hair, so its first shot came out lighter than everybody else's (flicker): said again at every picture. rim=True = hair does get that light
    no = bpy.data.collections.get('norim')
    if no is None: return
    H = [x for x in bpy.data.objects if x.name.split('.')[0] in ('mantle', 'h_mane', 'h_locks', 'h_wisp')]
    for x in H:
        if rim and x.name in no.objects: no.objects.unlink(x)
        elif not rim and x.name not in no.objects: no.objects.link(x)
    for x in no.collection_objects: x.light_linking.link_state = 'EXCLUDE'
def rx(d): a = math.radians(d); c, s = math.cos(a), math.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def frame_of(q, R, t):   # world -> the actor's own space. `tilt` lays him on his back (-90) or sits him up; `bed` = where his hips are then (world x, y, z)
    P, hd, v = R.place(t); K = q.get('tilt')
    if not K: return P, hd, v, (lambda X: inv(P, hd, X)), rz(-hd)
    hip = np.array([0, 0, .95]); b = np.array(track(q['bed'], t), 'd'); A_ = rx(-track(K, t)) @ rz(-hd); return P, hd, v, (lambda X: hip + A_ @ (np.asarray(X, 'd') - b)), A_
def aimcam(cm, loc, at, lens, roll=0.0, up=None):   # `up` = the turn into the actor's space, when the horizon is not his own
    if up is not None:
        f = Vector(np.asarray(at) - np.asarray(loc)).normalized(); r = f.cross(Vector(up @ np.array([0, 0, 1.0]))).normalized(); u = r.cross(f); cm.location = loc; cm.rotation_euler = Matrix((r, u, -f)).transposed().to_euler(); cm.data.lens = lens; cm.rotation_euler.rotate_axis('Z', math.radians(roll)); return
    _aim(cm, loc, at, lens, roll)
def _aim(cm, loc, at, lens, roll=0.0): cm.location = loc; q = (Vector(at) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); cm.rotation_euler = q; cm.data.lens = lens; cm.rotation_euler.rotate_axis('Z', math.radians(roll))
def cam_at(c, t):   # a shot's camera at time t: place, target, lens, focus distance, roll
    k = c['cam']; f = curve if k.get('flow', 1) else line; l, a = f(k['loc'], t), f(k['at'], t); n = float(f([(q, (v,)) for q, v in k['lens']], t)[0]); s = k.get('shake', 0)
    if s: l = l + s * np.array([math.sin(t * 2.1) + .5 * math.sin(t * 4.7 + 1), 0, .8 * math.sin(t * 1.7 + 2) + .4 * math.sin(t * 5.3)]) * .01
    fo = np.linalg.norm(l - np.array(k['focus'] if 'focus' in k else a)); return l, a, n, float(fo), float(k.get('roll', 0))
def flow(K, t, f):   # like acting.track, but every change starts and ends without any jerk; the last value = how much of it is a held gesture (0 = recorded arm)
    from acting import mix
    k = lambda n: tuple(f(n)) + (0.0 if n == 'cap' else 1.0,)
    if t <= K[0][0]: return k(K[0][1])
    for (a, u, *_), (b, v, *via) in zip(K, K[1:]):   # (time, gesture, by way of): the arm swings past the third pose without stopping there
        if t < b:
            x = (t - a) / (b - a); x = x ** 3 * (10 - 15 * x + 6 * x * x)
            return mix(mix(k(u), k(via[0]), x), mix(k(via[0]), k(v), x), x) if via else mix(k(u), k(v), x)
    return k(K[-1][1])
def film_actor(M, who, root, ask='all', w=720, h=1280, spl=5): s, A = build(M, who); shoot(M, who, s, A, root, ask, w, h, spl)
def build(M, who):   # the figure, dressed and ready (~5 min); then shoot() as often as wanted
    import importlib, time, speak as SP, moods as MD; T0 = time.time(); clear(); lib_ = getattr(M, 'PEOPLE', {}).get(who); cast_ = importlib.import_module('people_real' if lib_ else who + '_real'); hook = getattr(M, 'before', None); hook and hook(cast_, who); s = cast_.person(lib_) if lib_ else getattr(cast_, who + '_real')(); hook = getattr(M, 'dress', None); hook and hook(s, who); MD.prepare(s); SP.ready(s, who); MD.creases(s); MD.MOODS['calm']['face'].update(eyeBlink=.10, eyeSquint=.12); MD.MOODS['smile']['face'].update(eyeBlink=.17); A = Actor(s); hook = getattr(M, 'after', None); hook and hook(s, who, A); print(who, 'ready %.0f s' % (time.time() - T0), flush=True); return s, A
def shoot(M, who, s, A, root, ask='all', w=720, h=1280, spl=5):
    """renders every appearance of one actor in M.SHOTS as <root>/<shot>_<who>/0000.png (transparent). AT=.5,1.2 = chosen moments, small; PART=k/N = this machine's share"""
    import time, speak as SP, moods as MD; T0 = time.time(); at_ = os.environ.get('AT')
    for c in M.SHOTS:
        for q in c['who']:
            if q['who'] != who or (ask != 'all' and c['id'] not in ask.split(',')): continue
            d = os.path.join(root, '%s_%s' % (c['id'], who)) + ('_at' if at_ else ''); n = c['n']; TT = [float(x) for x in at_.split(',')] if at_ else [i / M.FPS for i in range(n)]
            if not at_ and all(os.path.exists('%s/%04d.png' % (d, i)) or not SP.mine(i) for i in range(n)): continue
            [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.type == 'LIGHT' or o.name.startswith('floorcatch')]; LK = {**M.LIGHT[c.get('light', 'gold')], **q.get('light', {})}; back_, front_ = LK.pop('back', '#ffeacc'), LK.pop('front', None); place(**LK); fl_ = light('AREA', (-.55, -2.3, 2.1), 0.0, 1.4, '#ffc86a', (0, 0, 1.55)) if q.get('flood') else None
            for o in bpy.data.objects:   # sunlight from behind: warm white, so black hair stays black
                if o.type == 'LIGHT' and o.location.y > .5: o.data.color = srgb(back_)
                elif o.type == 'LIGHT' and front_ and o is not fl_: o.data.color = [a * b for a, b in zip(o.data.color, srgb(front_))]
            turn = rigged(0); R = q['route']; sw = Swing(R, wind=q.get('wind', ((0, (0, 0)),))); lips = env = None
            if q.get('floor', 1):
                me = bpy.data.meshes.new('floorcatch'); me.from_pydata([(-3, -3, 0), (3, -3, 0), (3, 3, 0), (-3, 3, 0)], [], [[0, 1, 2, 3]]); fl = bpy.data.objects.new('floorcatch', me); bpy.context.collection.objects.link(fl); fl.is_shadow_catcher = True
            if q.get('lips'): L0, off = M.voice(SP, q['lips']); lips = lambda t: L0[0](t + off); env = L0[1]
            A.wide_, A.curl_, A.drape_ = q.get('wide', .10), q.get('curl', 30), q.get('drape', 1.0); A.mid_ = q.get('middle', 0.0)   # bare arms hang closer (.03), looser fingers; a skirt that hangs softer and follows the legs less (1 to 3)
            A.fan_ = q.get('fan', 1.0)   # how freely the front pleats swing (less in a quick turn)
            life = SP.Life(env, blinks=q.get('blinks', (.9,)), glances=q.get('glances', ((0, (0, 0)),)), seed=q.get('seed', ord(c['id'][0]) * .7), nod=2.0); life.free = q.get('free')
            def act(s, i, c=c, q=q, R=R, sw=sw, lips=lips, life=life):
                t = TT[int(round(i * (1 if at_ else M.FPS)))]; P, hd, v, loc_, A_ = frame_of(q, R, t); turn(q.get('lit', 0) - hd); look = loc_(curve(q['look'], t))
                eyes_ = None
                if getattr(R, 'cap', 0): eyes_ = look; ws = [(d_, math.sin(math.pi * (d_ + .03) / .66) ** 2) for d_ in np.arange(0, .61, .05)]; look = loc_(sum(curve(q['look'], t - d_) * w for d_, w in ws) / sum(w for _, w in ws))   # the eyes go first, the head follows softly
                e = np.array([0, -.05, s.j('l-eye').z]); g = look - e; ya = math.degrees(math.atan2(g[0], -g[1])); pi_ = math.degrees(math.atan2(-g[2], math.hypot(g[0], g[1]))); ya = max(-q.get('neck', 62), min(q.get('neck', 62), ya)); pi_ = max(-28, min(28, pi_)); hn = curve(q.get('head', [(0, (0, 0, 0))]), t); hk = q.get('follow', .82)
                far = max(1.2, np.linalg.norm(g)); gz = e + np.array([math.sin(math.radians(ya)) * math.cos(math.radians(pi_)), -math.cos(math.radians(ya)) * math.cos(math.radians(pi_)), -math.sin(math.radians(pi_))]) * far
                cap = getattr(R, 'cap', 0); arms = {k: [(0, g_)] for k, g_ in (A.captured if cap else lambda R, t: A.arms(R, t, v))(R, t).items()}; K = q.get('arms') or {}; w_ = 0 if cap else sm(v, .05, .5)
                from acting import G, mix
                if cap:   # a gesture is one flowing movement: the upper arm leads, forearm, hand and fingers follow a little later; between gestures ('cap') the arm is the recorded one, and its small life stays in every held pose
                    for S_, tr in K.items():
                        own = arms[S_][0][1]; g_ = lambda n: own if n == 'cap' else (G[n] if isinstance(n, str) else n); X = [flow(tr, t - dl, g_) for dl in (0, .09, .17, .20)]; calm_ = [R._i(R.armlow[S_], t)[i] for i in range(3)]; lf = [np.array(own[i]) - calm_[i] for i in range(3)]; arms[S_] = [(0, tuple(tuple(np.array(X[i][i]) + q.get('life', .5) * lf[i] * X[i][5]) for i in range(3)) + (X[2][3], X[3][4]))]
                    K = {}
                for S_, tr in K.items(): a = track(tr, t, lambda n: G[n] if isinstance(n, str) else n); arms[S_] = [(0, mix(a, arms[S_][0][1], w_))]
                kw = dict(shake=q.get('shake', ((0, 0),)), lean=q.get('lean', ((0, 0),))); sp = track(q.get('chest', ((0, 0),)), t)
                if eyes_ is not None: g2 = eyes_ - e; y2 = max(ya - 24, min(ya + 24, math.degrees(math.atan2(g2[0], -g2[1])))); p2 = max(pi_ - 16, min(pi_ + 16, math.degrees(math.atan2(-g2[2], math.hypot(g2[0], g2[1]))))); gz = e + np.array([math.sin(math.radians(y2)) * math.cos(math.radians(p2)), -math.cos(math.radians(y2)) * math.cos(math.radians(p2)), -math.sin(math.radians(p2))]) * max(1.2, np.linalg.norm(g2))
                si = track(q.get('side_', ((0, 0),)), t)   # side_: he bends sideways (an archer aiming up)
                def body(s, t_): s.turn('spine02', 0, si, sp); A.legs(R, t, P, hd, v)
                MD.act(s, t, tuple(gz), q['mood'], life, lips, head=(3 + pi_ * hk + hn[0], hn[1], ya * hk + hn[2]), yaw=((0, 0),), arms=arms, body=body, **kw); q.get('namaste') and A.namaste(track([(q['namaste'][0], 0), (q['namaste'][1], 1)], t)); A.cloth(R, t, sw, q.get('gust', .15)); A.s.hidehair = None; [setattr(m_, 'show_render', bool(q.get('tuck'))) or setattr(m_, 'show_viewport', bool(q.get('tuck'))) for o_ in s.parts for m_ in o_.modifiers if m_.name == 'tuck']; q.get('tuck') and A.tuck(); l, a, f, fo, ro = cam_at(c, t); aimcam(bpy.context.scene.camera, loc_(l), loc_(a), f, ro, A_ if q.get('tilt') else None); hk_ = getattr(M, 'moment', None); hk_ and hk_(s, who, c, q, t)
                hairlight((c['id'], who) in getattr(M, 'RIMHAIR', ()))
                if fl_: fl_.data.energy = 60 * track(q['flood'], t)
            nf = c['n'] if not at_ else len(TT); SP.queue3(s, act, nf, M.FPS if not at_ else 1, ((0, -5, 1), (0, 0, 1), 50), d, *((360, 640) if at_ else (w, h)), spl); print(c['id'], who, 'done %.0f s' % (time.time() - T0), flush=True)
if __name__ == '__main__':   # cine3.py <module> <who> <root> [shots]
    a = ARGV0; sys.modules.setdefault('cine3', sys.modules['__main__']); import importlib; film_actor(importlib.import_module(a[0]), a[1], a[2], a[3] if len(a) > 3 else 'all')
