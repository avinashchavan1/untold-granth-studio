"""Clothes of a woman in the realistic 3D system (Mata Gandhari, M26, Dec 27 2026): a blouse with sleeves to the elbow and a closed back, a pleated sari to the feet, its end across the chest and over the shoulder, a veil over the head, and a cloth tied over the eyes.
Always fully covered: chest, stomach and back lie under the blouse AND the sari. Order: blouse, dhoti (= the skirt with its front pleats), waist, drape3 (on=('choli',)), veil, blindfold."""
from look3 import *
from real import *
def blouse(s, col, border='#d9a640', low=.055, sleeve=.80):   # the body's own surface, pushed out: moves with it
    g = kit(s); J = g['J']; sh = g['sh']; nk = J('neck'); top = {}
    for q in 'lr': a, e = J(q + '-shoulder'), J(q + '-elbow'); top[q] = (a, (e - a), (e - a).length)
    def keep(i, c):
        if not s.isb[i]: return False
        a, d, l = top['l' if c.x > 0 else 'r']; t = (c - a).dot(d) / l / l
        if g['arm'](i) > .5: return t < sleeve
        return J('pelvis').z - low < c.z and (c.z < sh.z + .004 or math.hypot(c.x, c.y - nk.y) > .098 and c.z < sh.z + .07)
    m = wear.cloth('cholim', .5); return _tint(s, s.take('choli', keep, m, off=.0065, solid=.0016, sub=1, smooth=4), col)
def _tint(s, o, col):   # the cloth material takes its colour from the piece
    me = o.data; a = me.color_attributes.get('col') or me.color_attributes.new('col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', [c for _ in me.vertices for c in (*srgb(col), 1)]); return o
def flare(s, k=.24, names=('dhoti', 'fan')):   # after dhoti(): a sari falls wider toward the feet, no calf touches it
    f0 = s.skirt; z1 = min(v.co.z for o in s.parts if o.name.split('.')[0] == 'dhoti' for v in o.data.vertices); g_ = lambda z: 1 + k * min(1, max(0, (s.top - z) / (s.top - z1))) ** .8
    for o in s.parts:
        if o.name.split('.')[0] in names:
            for v in o.data.vertices: q = g_(v.co.z); v.co.x *= q if o.name.split('.')[0] == 'dhoti' else 1 + (q - 1) * .5; v.co.y = (v.co.y + .01) * q - .01
    def sk(u, v): p = f0(u, v); q = g_(p.z); return Vector((p.x * q, (p.y + .01) * q - .01, p.z))
    s.skirt = sk
def _sm(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def veil(s, col, low=1.02, open_=(106, 100, 78, 60), back=.020, off=.0085, zw=.026):
    """over the crown, beside the cheeks, behind the shoulders, down the back. open_ = half angle covered, counted from the back, at the eyes / jaw / shoulders / lower end; back = how far behind the hairline the front edge lies"""
    g = kit(s); J = g['J']; ez = J('l-eye').z; sh = g['sh'].z; C = Vector((0, -.030, ez + .005)); V = []; F = []
    def put(co, fs): k = len(V); V.extend(co); F.extend([[i + k for i in f] for f in fs])
    put(s.co, [list(q.vertices) for q in s.b.data.polygons if all(s.isb[i] and g['arm'](i) < .35 for i in q.vertices)])
    for o in s.parts:
        if o.name.split('.')[0] in ('choli', 'drape', 'blind'): put([o.matrix_world @ v.co for v in o.data.vertices], [list(q.vertices) for q in o.data.polygons])
    T = BVHTree.FromPolygons(V, F); ND, NZ, NU = 26, 74, 128; crown = max(s.co[i].z for i in s.bidx); hair = .011   # room for her parted hair
    # rows: first the dome (angle from straight up), then straight down
    rows = [('d', math.radians(90 * k / ND)) for k in range(1, ND + 1)] + [('z', C.z - (C.z - low) * k / NZ) for k in range(1, NZ + 1)]; R = np.full((len(rows), NU * 2), np.nan); TH = np.arange(NU * 2) / (NU * 2) * math.tau   # TH = 0 at the back
    for r, (kind, x) in enumerate(rows):
        for i, t in enumerate(TH):
            h = Vector((math.sin(t), math.cos(t), 0)); d = h * math.sin(x) + Vector((0, 0, math.cos(x))) if kind == 'd' else h; o = C if kind == 'd' else Vector((0, C.y, x)); p, _ = s.cast(o + d * .6, -d, tree=T, dist=.6)
            if p: R[r, i] = (p - o).dot(d)
    m_ = np.nanmedian(R, axis=1, keepdims=True); R = np.where(np.isnan(R), m_, R); up = np.array([1. if k == 'd' else _sm((x - ez + .05) / .05) for k, x in rows])[:, None]; R0 = R + hair * up; R = R0.copy()
    fall = (C.z - low) / NZ
    for r in range(1, len(rows)): R[r] = np.maximum(R[r], R[r - 1] - fall * (.42 if rows[r][0] == 'z' else 0) - (.0004 if rows[r][0] == 'd' else 0))   # hanging cloth comes in slowly: from the head to the shoulders it falls in one line
    for _ in range(36):
        e = np.pad(R, ((1, 1), (0, 0)), 'edge'); A_ = (np.roll(R, 1, 1) + np.roll(R, -1, 1) + e[:-2] + e[2:]) / 4; R = np.maximum(R0, A_)
    HL = np.radians(38); a_eye, a_jaw, a_sh, a_low = open_
    def half(r):   # how far round the cloth reaches in this row (degrees from the back)
        k, x = rows[r]
        if k == 'd': u = max(0, (x - HL - back / .11) / (math.pi / 2 - HL - back / .11)); return 180 - (180 - a_eye) * min(1, u) ** .52
        return float(np.interp(-x, (-C.z, -(ez - .11), -sh, -low), (a_eye, a_jaw, a_sh, a_low)))
    M = 96; P = []; rg = np.random.default_rng(4); ph = rg.uniform(0, 6.28, 6)
    for r, (kind, x) in enumerate(rows):
        a = math.radians(half(r)); down = 0 if kind == 'd' else _sm((ez - .03 - x) / .30); row = []
        for i in range(M + 1):
            w = -1 + 2 * i / M; t = w * a; f = (t % math.tau) / math.tau * NU * 2; i0 = int(f) % (NU * 2); f -= int(f); rr = R[r, i0] * (1 - f) + R[r, (i0 + 1) % (NU * 2)] * f; edge = _sm((1 - abs(w)) / .06)
            q = w * 11 + .8 * math.sin(r * .05 + ph[0]); fold = abs(math.sin(q)) ** 1.3 * .017 * down * (.45 + .55 * math.sin(w * 4 + ph[1]) ** 2); crease = .0016 * math.sin(6 * math.cos(t) + r * .22 + ph[2]) * (1 - down) * (1 if kind == 'z' else math.sin(x))
            rr += off + (fold + crease + .0010 * math.sin(r * .5 + 3 * t)) * edge - .002 * (1 - edge); h = Vector((math.sin(t), math.cos(t), 0)); row.append((C + (h * math.sin(x) + Vector((0, 0, math.cos(x)))) * rr) if kind == 'd' else Vector((0, C.y, x)) + h * rr)
        P.append(row)
    n = len(rows); vs = [v for row in P for v in row] + [C + Vector((0, 0, float(np.mean(R[0])) + off))]; W = M + 1; fs = [[r * W + i, (r + 1) * W + i, (r + 1) * W + i + 1, r * W + i + 1] for r in range(n - 1) for i in range(M)] + [[len(vs) - 1, i, i + 1] for i in range(M)]
    # the closed rows over the forehead side meet in one seam: weld it, or a slit opens in the middle of the head
    import bmesh; o = s.add('veil', vs, fs, wear.cloth('veilm', .55), None, cols=[srgb(col)] * len(vs)); bm = bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); cl = [r for r in range(n) if half(r) >= 179.9]; bmesh.ops.weld_verts(bm, targetmap={bm.verts[r * W + M]: bm.verts[r * W] for r in cl}); bm.to_mesh(o.data); bm.free()
    q = o.modifiers.new('sol', 'SOLIDIFY'); q.thickness = .0014; q.offset = 1; q = o.modifiers.new('sub', 'SUBSURF'); q.levels = 0; q.render_levels = 1; s.zw = {**getattr(s, 'zw', {}), 'veil': zw}; return hang(s, o, sh + .02, ez - .06)
def blindfold(s, col, h=(.0265, .0300), off=.0036, zw=0):
    """a folded cloth tied over both eyes: pulled tight, so it bridges the hollows beside the nose. h = how far above and below the eyes it reaches"""
    g = kit(s); J = g['J']; ez = J('l-eye').z; c0 = Vector((0, -.045, 0)); N, K = 180, 14; Z = [ez + h[0] - (h[0] + h[1]) * k / K for k in range(K + 1)]; rows = []
    for k, z in enumerate(Z):
        P = []
        for i in range(N):
            t = i / N * math.tau; d = Vector((math.sin(t), -math.cos(t), 0)); zz = z - .010 * (1 - math.cos(t)) / 2 * -1; p, _ = s.cast(Vector((0, c0.y, zz)) + d * .35, -d, dist=.35); P.append((d, zz, (p - Vector((0, c0.y, zz))).dot(d) if p else .08))
        xy = np.array([[d.x * r, d.y * r] for d, _, r in P]); hull = _hull(xy); out = []
        for (d, zz, r) in P: out.append((d, zz, max(r, _reach(hull, d.x, d.y))))
        rows.append(out)
    R = np.array([[r for _, _, r in row] for row in rows])
    for _ in range(3): e = np.pad(R, ((1, 1), (0, 0)), 'edge'); R = np.maximum(R, (e[:-2] + e[2:]) / 2)
    for _ in range(4): R = (np.roll(R, 1, 1) + 2 * R + np.roll(R, -1, 1)) / 4 + .0002
    vs = []
    for k in range(K + 1):
        v = k / K
        for i in range(N):
            d, zz, _ = rows[k][i]; t = i / N * math.tau; x = v * 3.4 + .35 * math.sin(t * 2 + .6) + .12 * math.sin(5 * t); f = x - math.floor(x); vs.append(Vector((0, c0.y, zz)) + d * (float(R[k, i]) + off + (.0030 * (1 - abs(2 * f - 1) ** 2) if 0 < k < K else -.0012)))
    fs = [[k * N + i, k * N + (i + 1) % N, (k + 1) * N + (i + 1) % N, (k + 1) * N + i] for k in range(K) for i in range(N)]
    s.blind = True; o = s.add('blind', vs, fs, wear.cloth('blindm', .6), 'head', solid=.0012, sub=1, cols=[srgb(col)] * len(vs)); s.zw = {**getattr(s, 'zw', {}), 'blind': zw}; return o
def _hull(P):
    P = sorted(map(tuple, P)); c = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    def h(L):
        o = []
        for p in L:
            while len(o) > 1 and c(o[-2], o[-1], p) <= 0: o.pop()
            o.append(p)
        return o
    return h(P)[:-1] + h(P[::-1])[:-1]
def _reach(H, x, y):   # how far the tight cloth lies from the middle in direction (x, y)
    b = 0
    for (x1, y1), (x2, y2) in zip(H, H[1:] + H[:1]):
        dx, dy = x2 - x1, y2 - y1; det = -x * dy + y * dx
        if abs(det) < 1e-12: continue
        r = (-x1 * dy + y1 * dx) / det; u = (x * y1 - y * x1) / det
        if r > 0 and -1e-6 <= u <= 1 + 1e-6: b = max(b, r)
    return b
def bodyonly(s, name='drape', fade=.08):
    """after drape3(): below the armpits the silk hangs on the body alone. Tied to the arm bones its edge is dragged along by the elbow and curls up (Mata Gandhari, M26). Over the shoulders it still follows the arms."""
    from mathutils import kdtree; o = [x for x in s.parts if x.name.split('.')[0] == name][0]; arm = lambda n: n.startswith(('upperarm', 'lowerarm', 'wrist', 'finger', 'metacarpal')); nm = {v: k for k, v in s.bones.items()} if isinstance(s.bones, dict) else {}
    B = s.bones; ids = [i for i in range(len(s.co)) if s.isb[i] and sum(w for k, w in s.W[i].items() if k in B and arm(B[k])) < .03]; kd = kdtree.KDTree(len(ids)); [kd.insert(s.co[i], i) for i in ids]; kd.balance()
    top = min(v.z for v in (s.rig.data.bones['upperarm01.L'].head_local, s.rig.data.bones['upperarm01.R'].head_local)) - .05; G = {g.index: g.name for g in o.vertex_groups}; n = 0
    for v in o.data.vertices:
        W = {G[g.group]: g.weight for g in v.groups}; a = sum(w for k, w in W.items() if arm(k)); f = 1.0 if v.co.x < -.04 else max(0, min(1, (top - v.co.z) / fade)); f = f * f * (3 - 2 * f)
        if a < .005 or f <= 0: continue
        T = {}; q = kd.find_n(v.co, 8); far = q[-1][2] + 1e-6
        for _, i, d in q:
            for k, w in s.W[i].items():
                if k in B and not arm(B[k]): T[B[k]] = T.get(B[k], 0) + w * ((1 - d / far) ** 2 + 1e-4)
        t = sum(T.values()) or 1; N_ = {k: w * (1 - f) + 0 for k, w in W.items()}
        for k, w in T.items(): N_[k] = N_.get(k, 0) + f * w / t
        for k, w in N_.items(): (o.vertex_groups.get(k) or o.vertex_groups.new(name=k)).add([v.index], w, 'REPLACE')
        n += 1
    k = 0
    for v in o.data.vertices:   # and it lies against her side: what stood away from the body there would stick out like a wing when the arm goes up
        sd = max(0, min(1, (abs(v.co.x) - .10) / .05)) * (1 if v.co.x < 0 else max(0, min(1, (top + .02 - v.co.z) / .05)))   # her right side (x < 0) goes over no shoulder
        if sd <= 0: continue
        p, _, d = kd.find(v.co)
        if d > .030: v.co = v.co.lerp(p + (v.co - p) * ((.030 + min(.006, (d - .030) * .12)) / d), sd); k += 1
    import numpy as np; from look3 import shell; NU = 201; n_ = len(o.data.vertices); P = np.array([v.co for v in o.data.vertices]).reshape(n_ // NU, NU, 3); m = np.clip((-P[..., :1] - .05) / .05, 0, 1); m = m * m * (3 - 2 * m)
    for _ in range(3): e = np.pad(m, ((2, 2), (0, 0), (0, 0)), 'edge'); m = np.maximum(m, (e[:-4] + e[4:] + np.roll(m, 4, 1) + np.roll(m, -4, 1)) / 4)
    for _ in range(70):   # the border runs round her side in one clean line, no loops
        P[:, -1] = P[:, 0]; Q = P[:, :-1]; al = (np.roll(Q, 1, 1) + np.roll(Q, -1, 1)) / 2; ac = al.copy(); ac[1:-1] = (Q[:-2] + Q[2:]) / 2; w = m[:, :-1] * .5; P[:, :-1] = Q * (1 - w) + w * (al * .5 + ac * .5)
    P[:, -1] = P[:, 0]; T_ = shell(s, ('choli',)); C_ = Vector((0, .02, 0))
    for v, p, w in zip(o.data.vertices, P.reshape(-1, 3), m.reshape(-1)):
        v.co = Vector(p)
        if w > .05:
            h, nn, _, d = T_.find_nearest(v.co); out = Vector((h.x - C_.x, h.y - C_.y, 0)); nn = nn if nn.dot(out) > 0 else -nn
            if (v.co - h).dot(nn) < .011: v.co = h + nn * .011
    print(k, 'points laid against her side', flush=True)
    print(name, 'tied to the body alone:', n, 'points', flush=True); return n
