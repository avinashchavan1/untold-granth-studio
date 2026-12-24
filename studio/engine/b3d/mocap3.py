"""Recorded movement of real people for the realistic figures (Dec 24 2026; owner: "the body movement ... not smooth"; yes to free motion capture, slowed down to look royal).
Sources, one small skeleton file per clip (never put the clips themselves in a public place, never sell them as data):
  CMU Graphics Lab Motion Capture Database (mocap.cs.cmu.edu, free for all uses; created with funding from NSF EIA-0196217)   Hugging Face codepawl/cmu-mocap-glb
  The 100STYLE Dataset - Ian Mason (CC BY 4.0: credit him wherever the film is credited)                                       Hugging Face codepawl/100style-glb
  load(file) -> Clip in OUR space (z up, metres, facing -y = heading 0, his left = +x)
No bpy here: this file can be tested anywhere."""
import json, struct, math, os
import numpy as np
CMU = dict(hip='root', chest='thorax', neck='lowerneck', head='head', headend='head_end', uL='lfemur', kL='ltibia', aL='lfoot', tL='ltoes', eL='ltoes_end', uR='rfemur', kR='rtibia', aR='rfoot', tR='rtoes', eR='rtoes_end', cL='lclavicle', sL='lhumerus', lL='lradius', wL='lhand', fL='lfingers_end', cR='rclavicle', sR='rhumerus', lR='rradius', wR='rhand', fR='rfingers_end')
STY = dict(hip='Hips', chest='Chest4', neck='Neck', head='Head', headend='Head_end', uL='LeftHip', kL='LeftKnee', aL='LeftAnkle', tL='LeftToe', eL='LeftToe_end', uR='RightHip', kR='RightKnee', aR='RightAnkle', tR='RightToe', eR='RightToe_end', cL='LeftCollar', sL='LeftShoulder', lL='LeftElbow', wL='LeftWrist', fL='LeftWrist_end', cR='RightCollar', sR='RightShoulder', lR='RightElbow', wR='RightWrist', fR='RightWrist_end')
def qmat(q): x, y, z, w = np.moveaxis(q / np.linalg.norm(q, axis=-1, keepdims=True), -1, 0); return np.stack([np.stack([1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], -1), np.stack([2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], -1), np.stack([2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)], -1)], -2)
def smooth(X, sec, fps=60):   # a bell-shaped average over about `sec` seconds, ends held
    X = np.asarray(X, 'd'); n = int(round(sec * fps)) | 1
    if n < 3: return X
    k = np.hanning(n + 2)[1:-1]; k /= k.sum(); sh = X.shape; Y = X.reshape(len(X), -1); P = np.pad(Y, ((n // 2, n // 2), (0, 0)), 'edge'); return np.stack([np.convolve(P[:, j], k, 'valid') for j in range(P.shape[1])], 1).reshape(sh)
def read(f):
    b = open(f, 'rb').read(); L = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20 + L]); B = b[28 + L:]; N = j['nodes']
    def acc(i): a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]; c = {'SCALAR': 1, 'VEC3': 3, 'VEC4': 4}[a['type']]; assert a['componentType'] == 5126; o = v.get('byteOffset', 0) + a.get('byteOffset', 0); return np.frombuffer(B, '<f4', a['count'] * c, o).reshape(a['count'], c).astype('d')
    A = j['animations'][0]; T = max((acc(s['input'])[:, 0] for s in A['samplers']), key=len); n = len(T); R = {}; X = {}
    for c in A['channels']:
        s = A['samplers'][c['sampler']]; t = acc(s['input'])[:, 0]; v = acc(s['output']); k = c['target']['node']
        if len(t) != n:   # keys left out where nothing changes
            v = np.stack([np.interp(T, t, v[:, i]) for i in range(v.shape[1])], 1)
        (R if c['target']['path'] == 'rotation' else X)[k] = v
    par = {c: i for i, x in enumerate(N) for c in x.get('children') or []}; G = {}; P = {}
    def go(i):
        r = qmat(R.get(i, np.tile(N[i].get('rotation', [0, 0, 0, 1]), (n, 1)))); x = X.get(i, np.tile(N[i].get('translation', [0, 0, 0]), (n, 1)))
        if i in par: p = par[i]; G[i] = G[p] @ r; P[i] = P[p] + np.einsum('nij,nj->ni', G[p], x)
        else: G[i] = r; P[i] = x
        for c in N[i].get('children') or []: go(c)
    go(next(i for i in range(len(N)) if i not in par and (N[i].get('children')))); nm = {x.get('name'): i for i, x in enumerate(N)}; M = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0.0]])
    J = CMU if 'lfemur' in nm else STY; return T, {k: P[nm[v]] @ M.T for k, v in J.items()}, {k: M @ G[nm[v]] @ M.T for k, v in J.items()}
class Clip:
    """p[name] = (n, 3) positions, 60 a second"""
    def __init__(C, f, a=0.0, b=None):
        T, p, g = read(f); fps = round((len(T) - 1) / (T[-1] - T[0])); C.name = os.path.basename(f)[:-4]; i, j = int(a * fps), int(b * fps) if b else len(T); C.fps = fps; C.p = {k: v[i:j] for k, v in p.items()}; C.g = {k: v[i:j] for k, v in g.items()}; C.n = len(C.p['hip']); C.leg = float(np.median(np.linalg.norm(C.p['kL'] - C.p['uL'], axis=1) + np.linalg.norm(C.p['aL'] - C.p['kL'], axis=1)))
        flo = np.percentile(np.minimum(C.p['tL'][:, 2], C.p['tR'][:, 2]), 5); [v.__setitem__((slice(None), 2), v[:, 2] - flo) for v in [C.p[k].copy() for k in ()]]; C.p = {k: v - [0, 0, flo] for k, v in C.p.items()}
        ax = (C.p['uL'] - C.p['uR']) + .7 * (C.p['sL'] - C.p['sR']); C.head = np.unwrap(np.arctan2(ax[:, 1], ax[:, 0]))   # heading: his left hand side is +x at 0
        C.speed = np.linalg.norm(np.gradient(smooth(C.p['hip'][:, :2], .3), 1 / fps, axis=0), axis=1)
def rz(a): c, s = np.cos(a), np.sin(a); o = np.zeros_like(np.asarray(a, 'd')); return np.stack([np.stack([c, -s, o], -1), np.stack([s, c, o], -1), np.stack([o, o, o + 1], -1)], -2)
def ortho(R): u, _, v = np.linalg.svd(R); return u @ np.diag([1, 1, np.linalg.det(u @ v)]) @ v
def power(R, k):   # a part of a rotation
    a = math.acos(max(-1, min(1, (np.trace(R) - 1) / 2)))
    if a < 1e-6: return np.eye(3)
    x = np.array([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1]]) / (2 * math.sin(a)); a *= k; K = np.array([[0, -x[2], x[1]], [x[2], 0, -x[0]], [-x[1], x[0], 0]]); return np.eye(3) + math.sin(a) * K + (1 - math.cos(a)) * K @ K
STILL = 0 if os.environ.get('STILL') == 'raw' else float(os.environ.get('STILL') or .4)   # how much of the slow shifting of weight stays in people who stand; STILL=raw = the recording as it is (the first films)
LIB = os.environ.get('MOCAP') or os.path.join(os.environ.get('B3D_HOME', os.path.expanduser('~/.b3d')), 'mocap'); _C = {}
def clip(n):
    import glob
    if n not in _C: _C[n] = Clip(sorted(glob.glob(os.path.join(LIB, n + '*.glb')))[0])
    return _C[n]
def mirror(L): return {(k[:-1] + {'L': 'R', 'R': 'L'}[k[-1]] if k[-1] in 'LR' else k): v for k, v in L.items()}
class Motion:
    """A Route made of recorded movement (cine3.Actor uses it exactly like a Route).
    takes = [dict(clip='142_13', a=39.3, at=0.0, rate=.85, mirror=False, hold=False, amp=1.0), ...]: from second `a` of the recording, starting at film second `at`, played at `rate`; each take melts into the next over `fade` seconds.
      hold=True: he stands; the feet stay where the take before left them, only the weight, the back, the shoulders and the arms live (amp = how much of it).
    anchor = (t, x, y, heading): there he is at that moment. leg = hip to ankle of OUR figure."""
    cap = True; wide = .085; toe = 9
    def __init__(R, takes, anchor=(0, 0, 0, 0), leg=.86, T=(-2.0, 12.0), fade=.7, quiet=.12, ground=lambda x, y: 0.0, shift=0.0, toeup=24, tall=(1.0, 3.0), over=-.055, track=0.0):   # toeup: how many degrees the toes may lift (24 = a real walk, 7 = a slow royal turn on a planted foot)
        R.tall = tall   # who stands is upright: slow lean of pelvis and chest in degrees (some recorded people stand tipped back 12 degrees: the owner's "weird lean"); over = hips against the balls of the feet, metres (None = as recorded)
        # track: every foot lands at least this far (metres) to its own side of his path: recorded people often walk on one line, which under a dhoti looks like a fashion walk (owner, Dec 24 2026)
        R.toeup = toeup   # shift: this shot begins so many seconds into the movement (the next shot goes on where the last one stopped)
        dt = .01; R.tt = tt = np.arange(T[0], T[1], dt); n = len(tt); R.ground = ground; R.walk = [(0, (0, 0))]; W = np.zeros((len(takes), n)); S = []
        for i, k in enumerate(takes):
            t0 = k['at']; t1 = takes[i + 1]['at'] if i + 1 < len(takes) else 1e9; up = 1.0 * np.ones(n) if i == 0 else np.clip((tt - t0) / fade, 0, 1); dn = np.ones(n) if t1 > 1e8 else 1 - np.clip((tt - t1) / fade, 0, 1); s_ = lambda u: u * u * u * (10 - 15 * u + 6 * u * u); W[i] = s_(up) * s_(dn); S.append(R._local(clip(k['clip']), k, tt, leg, quiet))
        W /= W.sum(0); mix = lambda key: sum(W[i].reshape((n,) + (1,) * (S[i][key].ndim - 1)) * S[i][key] for i in range(len(S)))
        dh, v = mix('dh'), mix('v'); H = np.concatenate([[0], np.cumsum((dh[1:] + dh[:-1]) / 2 * dt)]); vw = np.einsum('nij,nj->ni', rz(H)[:, :2, :2], v); P = np.concatenate([[[0, 0]], np.cumsum((vw[1:] + vw[:-1]) / 2 * dt, 0)])
        i0 = int(np.searchsorted(tt, anchor[0])); da = math.radians(anchor[3]) - H[i0]; H = H + da; P = (P - P[i0]) @ rz(da)[:2, :2].T + np.array(anchor[1:3]); R.P, R.H = P, H; R.V = np.gradient(P, dt, axis=0); R.moving = smooth(np.linalg.norm(smooth(R.V, .4, 100), axis=1), .3, 100)
        R.z = mix('z'); R.pel, R.che = [np.stack([ortho(m) for m in mix(k)]) for k in ('pel', 'che')]; R.arm = {q: mix('arm' + q) for q in 'LR'}; R.armlow = {q: smooth(R.arm[q], 2.4, 100) for q in 'LR'}; R.F = {}; hold = sum(W[i] for i, k in enumerate(takes) if k.get('hold')) if any(k.get('hold') for k in takes) else np.zeros(n)
        PP, PH = smooth(P, 1.4, 100), smooth(H, 1.4, 100)
        for q in 'LR':   # the ball of the foot: where it rests it is nailed to the ground; the step between two rests keeps its recorded path
            rel = mix('foot' + q); X = np.c_[P, np.zeros(n)] + np.einsum('nij,nj->ni', rz(H), rel); yaw = H + mix('yaw' + q); pit = mix('pit' + q); on = mix('on' + q) > .5; on = on | (hold > .45); on[0] = on[-1] = on[0]; X[:, 2] = np.maximum(X[:, 2], 0)
            E = np.flatnonzero(np.diff(on.astype(int))) + 1; L = np.split(np.arange(n), E); C = np.zeros((n, 3)); G = np.zeros(n); keep = None; rest = []
            for g in L:
                if on[g[0]]:
                    stand = hold[g] > .45; use = g[~stand] if (~stand).sum() > 8 else g[:1] if keep is None else None
                    if use is not None: c = np.median(X[use], 0); y = float(np.median(yaw[use]))
                    else: c, y = keep
                    if track and use is not None:
                        e = 1 if q == 'L' else -1; hm = float(np.mean(PH[use])); side = np.array([math.cos(hm), math.sin(hm)]); gap = track - e * float((c[:2] - PP[use].mean(0)) @ side); c = c + np.append(side * e * .5 * (gap + math.sqrt(gap * gap + .0009)), 0)
                    keep = (np.array([c[0], c[1], 0.0]), y); rest.append((g, *keep))
            for g, c, y in rest: C[g] = c - X[g]; G[g] = y - yaw[g]
            for g in L:
                if not on[g[0]]:
                    a, b = g[0] - 1, g[-1] + 1; ca, ga = (C[a], G[a]) if a >= 0 else (C[b], G[b]); cb, gb = (C[b], G[b]) if b < n else (ca, ga); u = np.linspace(0, 1, len(g) + 2)[1:-1]; u = u * u * (3 - 2 * u); C[g] = ca + (cb - ca) * u[:, None]; G[g] = ga + (gb - ga) * u
            pit = pit * (1 - np.clip(hold, 0, 1)) if hold.any() else pit; R.F[q] = dict(p=smooth(X + C, .05, 100), yaw=smooth(yaw + G, .08, 100), pit=smooth(pit, .06, 100), on=on, rest=[(tt[g[0]], tt[g[-1]], c[:2].round(3).tolist(), round(math.degrees(y))) for g, c, y in rest])
        busy = np.clip((smooth(R.moving, .5, 100) - .12) / .3, 0, 1); busy = np.maximum.reduce([busy] + [1.0 * ~np.asarray(R.F[q]['on'], bool) for q in 'LR']); K_ = 45; busy = np.max(np.lib.stride_tricks.sliding_window_view(np.pad(busy, K_, mode='edge'), 2 * K_ + 1), 1); x_ = smooth(1 - busy, 1.0, 100); R.still = x_ * x_ * (3 - 2 * x_)   # 1 = he stands on both feet (cine3.sink: straight knees); while a foot is in the air, and just before and after, it stays 0
        if over is not None:   # nobody stands where he would fall over: when he is slow, the hips drift until they are over the feet
            mid = (R.F['L']['p'][:, :2] + R.F['R']['p'][:, :2]) / 2; f = np.c_[np.sin(H), -np.cos(H)]; w = 1 - np.clip((smooth(R.moving, .5, 100) - .2) / .35, 0, 1); d = smooth(np.clip(w * (over - ((R.P - mid) * f).sum(1)), -.14, .14), 1.4, 100); R.P = R.P + f * d[:, None]
        R.tt = R.tt - shift
    def _local(R, c, k, tt, leg, quiet):
        F = c.fps; r = leg / c.leg; f = np.clip((k.get('a', 0) + (tt - k['at']) * k.get('rate', 1.0)) * F, 0, c.n - 1); run = ((f > 0) & (f < c.n - 1)).astype('d'); rt = k.get('rate', 1.0) * run; amp = k.get('amp', 1.0); m = k.get('mirror', False); M = np.diag([-1.0, 1, 1])
        def g(X): i = np.minimum(f.astype(int), c.n - 2); u = (f - i).reshape((-1,) + (1,) * (X.ndim - 1)); return X[i] * (1 - u) + X[i + 1] * u
        key = '_loc%d' % m
        if not hasattr(c, key):
            p = mirror(c.p) if m else c.p; o = mirror(c.g) if m else c.g; p = {a: v @ M for a, v in p.items()} if m else p; o = {a: M @ v @ M for a, v in o.items()} if m else o; h = smooth(-c.head if m else c.head, .35, F); B = rz(-h); q = dict(h=h); hip = smooth(p['hip'], .06, F); lo = lambda V: np.einsum('nij,nj->ni', B, V); q['v'] = lo(np.gradient(hip, 1 / F, axis=0))[:, :2]; q['dh'] = np.gradient(h, 1 / F); q['z'] = hip[:, 2]; q['pel'] = smooth(np.einsum('nij,njk->nik', B, o['hip']), .10, F); q['che'] = smooth(np.einsum('nij,njk->nik', B, o['chest']), .10, F); un = lambda V: V / np.linalg.norm(V, axis=1, keepdims=True)
            for S_ in 'LR':
                e = 1 if S_ == 'L' else -1; w = np.array([e, 1, 1.0]); d = [smooth(lo(un(p[b + S_] - p[a + S_])), .10, F) * w for a, b in (('s', 'l'), ('l', 'w'), ('w', 'f'))]; q['arm' + S_] = np.stack(d, 1)   # x = outward, as in acting.G
                ball = p['t' + S_]; bs = smooth(ball, .06, F); fv = smooth(p['t' + S_] - p['a' + S_], .08, F); hz = np.maximum(np.hypot(fv[:, 0], fv[:, 1]), 1e-3); flat = np.percentile(bs[:, 2], 8); q['foot' + S_] = lo(bs - np.c_[hip[:, :2], np.zeros(len(hip))]); q['foot' + S_][:, 2] = np.maximum(bs[:, 2] - flat, 0); pi = np.arctan2(fv[:, 2], hz); sp = np.linalg.norm(np.gradient(bs, 1 / F, axis=0), axis=1); on = (sp < .22) & (bs[:, 2] < flat + .05); q['pit' + S_] = pi - np.median(pi[on]) if on.any() else pi * 0; q['yaw' + S_] = np.unwrap(np.arctan2(fv[:, 0], -fv[:, 1])) * 1.0
                yw = np.unwrap(np.arctan2(fv[:, 0], -fv[:, 1])); q['yaw' + S_] = (yw - h + np.pi) % (2 * np.pi) - np.pi
                ok_ = hz > .80 * np.percentile(hz, 85); u_ = np.arange(len(hz)); q['yaw' + S_] = smooth(np.interp(u_, u_[ok_], np.unwrap(q['yaw' + S_][ok_])), .12, F)   # a foot that points down has no direction: there it turns evenly from the last good one to the next (it spun 130 degrees in mid-step, the knee flipped inward and took the skirt along: owner, Dec 24 2026 "something feels off")
                on = on.astype('u1'); 
                for v_, mn in ((0, int(.10 * F)), (1, int(.12 * F))):   # no blink of a rest or a step
                    E = np.r_[0, np.flatnonzero(np.diff(on.astype(int))) + 1, len(on)]
                    for a, b in zip(E[:-1], E[1:]):
                        if on[a] == v_ and b - a < mn and a > 0 and b < len(on): on[a:b] = 1 - v_
                q['on' + S_] = on.astype('d')
            setattr(c, key, q)
        q = getattr(c, key); o = {a: g(v) for a, v in q.items() if a != 'h'}; hold = k.get('hold'); s_ = rt * r
        o['v'] = o['v'] * s_[:, None] * (amp if hold else 1); o['dh'] = o['dh'] * rt * (amp if hold else 1)
        ref = np.percentile(q['z'], 92); o['z'] = (o['z'] / ref - 1) * leg * (amp if hold else 1)
        sd = k.get('stride', 1.0); o['v'] = o['v'] * sd   # stride: shorter steps at the same beat (an old man)
        for S_ in 'LR': o['foot' + S_] = o['foot' + S_] * r * np.array([1, sd, .5 + .5 * sd])
        if amp != 1.0 or hold:   # smaller than life: the upright pose keeps the rest
            for a in ('pel', 'che'): o[a] = np.eye(3) * (1 - amp) + o[a] * amp
        if hold and STILL:   # who stands is STILL: the recorded people tremble and twitch (their chest 3 degrees, 2-3 times a second = the head shakes 2-3 cm; owner, Dec 24 2026: "standing characters are just shaking for no reason"). Only a very slow, small shift of the weight stays; breathing comes from speak.Life
            for a in ('pel', 'che'): x = smooth(o[a], 4.0, 100); m_ = x.mean(0); o[a] = m_ + (x - m_) * STILL
            for a in ('v', 'dh', 'z'): o[a] = smooth(o[a], 4.0, 100) * STILL
            for a in ('armL', 'armR'): x = smooth(o[a], 4.0, 100); m_ = x.mean(0); o[a] = m_ + (x - m_) * STILL
        if hold and R.tall is not None:   # the slow part of the lean goes, the breathing and swaying stay
            for a, want in zip(('pel', 'che'), R.tall): x = np.radians(want) - smooth(np.arctan2(-o[a][:, 1, 2], o[a][:, 2, 2]), 3.0, 100); c_, s_, z_ = np.cos(x), np.sin(x), x * 0; o[a] = np.stack([np.stack([z_ + 1, z_, z_], -1), np.stack([z_, c_, -s_], -1), np.stack([z_, s_, c_], -1)], -2) @ o[a]
        return o
    # ---- what cine3 asks for ----
    def _i(R, X, t): x = min(max((t - R.tt[0]) * 100, 0), len(R.tt) - 1.001); i = int(x); return X[i] * (1 - x + i) + X[i + 1] * (x - i)
    def at(R, t): return R._i(R.P, t), math.degrees(R._i(R.H, t)), float(R._i(R.moving, t))
    def place(R, t, soft=0): p, h, v = R.at(t); return np.array([p[0], p[1], R.ground(*p)]), h, v
    def foot(R, S_, t): f = R.F[S_]; p = R._i(f['p'], t).copy(); return p, math.degrees(R._i(f['yaw'], t)), 0.0 if f['on'][min(len(R.tt) - 1, max(0, int((t - R.tt[0]) * 100)))] else .5, math.degrees(R._i(f['pit'], t)), 0
