"""Hand sculpting on top of the MakeHuman shapes (owner, Dec 23 2026: "make it indian looking, his eyes and face"): lids seated on the eyeball,
a true upper-lid fold, and `facemm` = the face measured in millimetres against real Indian men (papers PMC3482776, PMC4927427, PMC10332907).
Every change becomes one shape key ('sculpt'), so speech, blinks and clothes keep working."""
from eye3 import *
COL = dict(margin=13352, edge=6785, crease=6874, over=6930, brow1=6947, brow2=6953)   # one vertex of each ring above the middle of the left eye (MakeHuman base mesh)
def _adj(s):
    if not hasattr(s, '_nb'):
        s._nb = {}; s._qf = {}
        for p in s.b.data.polygons:
            v = p.vertices[:]
            for a, b in zip(v, v[1:] + v[:1]): s._nb.setdefault(a, set()).add(b); s._nb.setdefault(b, set()).add(a); s._qf.setdefault(frozenset((a, b)), []).append(set(v))
    return s._nb, s._qf
def loop_(s, a, b, n=200):   # follow an edge loop: at each crossing go straight on
    nb, qf = _adj(s); out = [a, b]
    while len(out) < n:
        p, c = out[-2], out[-1]; near = set().union(*qf.get(frozenset((p, c)), [set()])); nx = [k for k in nb[c] if k not in near]
        if len(nx) != 1 or nx[0] == a: break
        out.append(nx[0])
    return out
def ring(s, i):   # the ring round the eye that passes through vertex i, both ways
    nb, _ = _adj(s); side_ = sorted(nb[i], key=lambda j: abs(s.co[j].z - s.co[i].z) - abs(s.co[j].x - s.co[i].x))[:2]; r = loop_(s, i, side_[0]); q = loop_(s, i, side_[1]); return list(dict.fromkeys(q[::-1] + r))
def mirror(s, i): p = s.co[i]; return s.kd.find(Vector((-p.x, p.y, p.z)))[1]
def key(s, D, name='sculpt'):   # D: vertex -> move (metres); adds to what was sculpted before
    me = s.b.data; n = len(me.vertices); kb = me.shape_keys.key_blocks; b = np.zeros(n * 3, 'f'); kb[0].data.foreach_get('co', b); k = kb.get(name)
    if not k: k = s.b.shape_key_add(name=name, from_mix=False); k.value = 1
    a = np.zeros(n * 3, 'f'); k.data.foreach_get('co', a); a = a.reshape(-1, 3)
    for i, d in D.items(): a[i] += tuple(d)
    k.data.foreach_set('co', a.ravel()); me.update(); s.co = s._coords(); s.tree = s.bvh(lambda i: s.isb[i]); s.kd = KDTree_(s); s.fine = s.ap = None; bpy.context.view_layer.update()
def KDTree_(s):
    from mathutils.kdtree import KDTree
    t = KDTree(len(s.bidx)); [t.insert(s.co[i], i) for i in s.bidx]; t.balance(); return t
def seat(s, skin=.0006, reach=.0085):   # the lids lie on the ball all the way into both corners: no dark gap, no ball coming through
    E = getattr(s, 'eye3', None) or fit(s); D = {}
    for q in (-1, 1):
        c, R = E[q]; m = ring(s, COL['margin']); m = m if q > 0 else [mirror(s, i) for i in m]; T = {}
        for i in m: p = s.co[i]; r2 = R * R - (p.x - c.x) ** 2 - (p.z - c.z) ** 2; y = c.y - math.sqrt(r2) if r2 > (R * .22) ** 2 else c.y - R * .22; T[i] = (y - skin) - p.y
        for i in s.bidx:
            p = s.co[i]
            if (p - c).length > R + .02 or p.x * q < 0: continue
            j = min(m, key=lambda k: (s.co[k].x - p.x) ** 2 + (s.co[k].z - p.z) ** 2 + .2 * (s.co[k].y - p.y) ** 2); d = math.hypot(s.co[j].x - p.x, s.co[j].z - p.z)
            if d < reach: w = 1 - d / reach; D[i] = Vector((0, T[j] * w * w * (3 - 2 * w), 0))
    key(s, D); print('lids seated, moved up to %.1f mm' % (max(abs(v.y) for v in D.values()) * 1000)); return D
def fold(s, deep=.0011, hang=.0011, down=.0013, k=(.55, 1.0, .85)):   # the crease of the upper lid: one ring goes in, the skin above it hangs over
    D = {}
    for q in (-1, 1):
        A = (getattr(s, 'ap', None) or aperture(s))[q]; x0, x1 = abs(A[0, 0]), abs(A[-1, 0])
        for nm, f in (('crease', lambda w: Vector((0, deep * w, .0002 * w))), ('over', lambda w: Vector((0, -hang * w, -down * w))), ('brow1', lambda w: Vector((0, -hang * .45 * w, -down * .55 * w)))):
            for i in ring(s, COL[nm]):
                i = i if q > 0 else mirror(s, i); p = s.co[i]; u = (abs(p.x) - x0) / (x1 - x0)
                if p.z < np.interp(abs(p.x), A[:, 0] * q, A[:, 2]) - .0005 or not -.12 < u < 1.18: continue
                D[i] = f(float(np.interp(u, (-.12, .08, .5, .95, 1.18), (0, k[0], k[1], k[2], .25))))
    key(s, D); print('fold on', len(D), 'points'); return D
def soften(s, at, r=.010, k=.6, times=4):   # irons a crease out of the skin around the points `at` (left side given, right side follows)
    nb, _ = _adj(s); keep = {i for nm in ('margin', 'edge') for i in ring(s, COL[nm])}; keep |= {mirror(s, i) for i in keep}; C_ = [v.copy() for v in s.co]; W = {}
    for i in s.bidx:
        if i in keep: continue
        w = max(math.exp(-((Vector((abs(s.co[i].x), s.co[i].y, s.co[i].z)) - Vector(a)).length / r) ** 2) for a in at)
        if w > .05: W[i] = w
    for _ in range(times):
        N_ = {i: sum((C_[j] for j in nb[i]), Vector()) / len(nb[i]) for i in W}
        for i, w in W.items(): C_[i] = C_[i].lerp(N_[i], k * w)
    key(s, {i: C_[i] - s.co[i] for i in W})
def slim(s, jaw=.0035):   # a leaner jaw line, cheekbones and chin left as they are
    ez = s.j('l-eye').z; D = {}
    ss_ = lambda t: (lambda x: x * x * (3 - 2 * x))(min(1.0, max(0.0, t)))
    for i in s.bidx:
        p = s.co[i]; dz = p.z - ez
        if -.15 < dz < -.015 and p.y < .01: w = math.exp(-((dz + .080) / .030) ** 2) * ss_((abs(p.x) - .018) / .025) * (1 - ss_((p.y + .035) / .04)); D[i] = Vector((-math.copysign(jaw * w, p.x), 0, 0))
    key(s, D)
def muscles(s, k=.9, cap=.0065, fine=7, wide=60, arms=1.0):
    """a trained body instead of a smooth doll: the forms the mesh already has (chest, shoulder, stomach, arms, back) are made stronger; what is finer than a hand and coarser than a finger is amplified along the skin.
    The head, neck, hands and feet stay as they are"""
    n = len(s.co); C = np.array([tuple(p) for p in s.co]); Q = [list(q.vertices) for q in s.b.data.polygons if all(s.isb[i] for i in q.vertices)]; E_ = np.array(sorted({(min(a, b), max(a, b)) for v in Q for a, b in zip(v, v[1:] + v[:1])})); I = np.concatenate([E_[:, 0], E_[:, 1]]); J_ = np.concatenate([E_[:, 1], E_[:, 0]]); dg = np.maximum(1, np.bincount(I, minlength=n))
    av = lambda X: np.stack([np.bincount(I, X[J_, c], n) / dg for c in range(X.shape[1])], 1); nr = np.zeros_like(C)
    for v in Q: x = np.cross(C[v[1]] - C[v[0]], C[v[2]] - C[v[0]]); nr[v] += x / (np.linalg.norm(x) + 1e-12)
    nr /= np.linalg.norm(nr, axis=1, keepdims=True) + 1e-12; S_ = C.copy()
    for _ in range(fine): S_ = .5 * S_ + .5 * av(S_)
    d = ((C - S_) * nr).sum(1, keepdims=True); m = d.copy()
    for _ in range(wide): m = .5 * m + .5 * av(m)
    d = d - m; st = lambda x: (lambda y: y * y * (3 - 2 * y))(np.clip(x, 0, 1)); jw = s.j('jaw').z; w = st((jw - .055 - C[:, 2]) / .05)
    for q in 'lr':
        h = np.array(tuple(s.j(q + '-hand'))); e = np.array(tuple(s.j(q + '-elbow'))); ax = (h - e) / np.linalg.norm(h - e); f = np.array(tuple(s.j(q + '-ankle'))); side_ = np.sign(C[:, 0]) == np.sign(h[0]); w = np.where(side_ & (np.linalg.norm(C - h, axis=1) < .24), w * st((-((C - h) @ ax) - .01) / .05), w); w = np.where(side_, w * st((C[:, 2] - f[2] - .03) / .06), w)
    cv_ = s.b.data.attributes.get('cav') or s.b.data.attributes.new('cav', 'FLOAT', 'POINT'); g_ = d.copy()
    for _ in range(2): g_ = .5 * g_ + .5 * av(g_)
    cv_.data.foreach_set('value', np.clip(g_[:, 0] * w / .0022, -1, 1).astype('f'))   # hollows and ridges, for the skin's own shading
    D = np.clip(k * d[:, 0] * w, -cap, cap); hold = np.array([s.isb[i] for i in range(n)]) & (np.abs(D) > 2e-5); key(s, {i: Vector(nr[i] * D[i]) for i in np.nonzero(hold)[0]}); print('muscles: %.1f mm deepest, %.1f mm highest' % (D.min() * 1000, D.max() * 1000))
def lids(s, skin=.0007, thick=.0021, a1=57):
    """a blink slides the lid OVER the eye. The blink shape moves every point in a straight line, so half-way it cut through the ball, and at the end a bit of the eye showed at the corners.
    Here each lid point keeps its height above the ball (and above the pink corner tissue, see eye3.corners): at the closed end in the blink shape itself, on the way there in a second shape, lidArc = 4b(1-b)"""
    me = s.b.data; n = len(me.vertices); kb = me.shape_keys.key_blocks; b0 = np.zeros(n * 3, 'f'); kb[0].data.foreach_get('co', b0); b0 = b0.reshape(-1, 3); P0 = np.array([tuple(p) for p in s.co]); isb = np.array(s.isb); out = {}
    for q, side_ in ((1, 'Left'), (-1, 'Right')):
        c, R = s.eye3[q]; c = np.array(c); A1 = math.radians(a1); k = kb['eyeBlink' + side_]; a = np.zeros(n * 3, 'f'); k.data.foreach_get('co', a); d = a.reshape(-1, 3) - b0
        rad = lambda P: np.linalg.norm(P - c, axis=1); th = lambda P: np.arccos(np.clip(-(P - c)[:, 1] / (rad(P) + 1e-9), -1, 1)); surf = lambda P: R / np.cos(np.clip(th(P) - A1, 0, .5))   # the eye's own surface under a point: the ball, then the corner tissue
        push = lambda P, r: c + (P - c) * (r / (rad(P) + 1e-9))[:, None]; sm = lambda x: x * x * (3 - 2 * x); h0 = rad(P0) - surf(P0); near = isb & (h0 < .010) & (h0 > -.006) & (th(P0) < 1.5) & (np.abs(P0[:, 0] - c[0]) < R * 1.25); w = np.where(near, 1 - sm(np.clip((h0 - .0045) / .0055, 0, 1)), 0) * np.clip(np.linalg.norm(d, axis=1) / .0008, 0, 1)
        P1 = P0 + d; m = ring(s, COL['margin']); m = m if q > 0 else [mirror(s, i) for i in m]; X = lambda P, i: (P[i, 0] - c[0]) * q; co_, ci_ = max(m, key=lambda i: X(P0, i)), min(m, key=lambda i: X(P0, i)); line_ = lambda x: np.interp(x, (X(P0, ci_), X(P0, co_)), (P0[ci_, 2], P0[co_, 2])); up = [i for i in m if P0[i, 2] > line_(X(P0, i)) and i not in (ci_, co_)]; lo_ = sorted([i for i in m if i not in up], key=lambda i: X(P1, i))   # the closed upper lid comes to rest exactly on the lower one: no slit, no overlap
        T = {i: (np.interp(X(P1, i), [X(P1, k) for k in lo_], [P1[k, 2] for k in lo_]) - .0004 - P1[i, 2]) * float(np.clip(min(X(P0, co_) - X(P0, i), X(P0, i) - X(P0, ci_)) / .0012, 0, 1)) for i in up}; U_ = np.array(up); tz = np.array([T[i] for i in up])
        for i in np.where(isb & (np.linalg.norm(P0 - c, axis=1) < R + .015) & (np.linalg.norm(d, axis=1) > .0003))[0]:
            e = np.linalg.norm(P0[U_] - P0[i], axis=1); j = e.argmin(); f = max(0, 1 - e[j] / .0085); P1[i, 2] += tz[j] * f * f * (3 - 2 * f)
        want = surf(P1) + np.clip(h0, skin, thick); r1 = np.maximum(rad(P1), want); P1 = P1 + (push(P1, r1) - P1) * w[:, None]; k.data.foreach_set('co', (b0 + P1 - P0).astype('f').ravel())
        Pm = (P0 + P1) / 2; hm = (np.clip(h0, skin, None) + rad(P1) - surf(P1)) / 2; rm = np.maximum(rad(Pm), surf(Pm) + np.minimum(hm, .006)); D = (push(Pm, rm) - Pm) * w[:, None]; nm = 'lidArc' + side_; z = kb.get(nm) or s.b.shape_key_add(name=nm, from_mix=False); z.data.foreach_set('co', (b0 + D).astype('f').ravel()); z.value = 0; out[side_] = (np.linalg.norm(P1 - P0 - d, axis=1).max() * 1000, np.linalg.norm(D, axis=1).max() * 1000)
    me.update(); return out
def pokes(s, b, step=.0004):   # how many points of the eye show through where the lid should cover them (seen from the front), at blink b
    expr(s, eyeBlink=b); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); lv = s.sub.levels; s.sub.levels = 2; dg.update(); sk = BVHTree.FromObject(s.b, dg); s.sub.levels = lv; hit = 0; opened = 0; T = []
    for o in s.eyeb:
        if o.name.startswith(('eyeshell', 'eyecorner')): T.append((o, BVHTree.FromObject(o, dg)))
    Z = {}
    for q in (-1, 1):
        c, R = s.eye3[q]; en = s.co[COL['margin']]
        for x in np.arange(-R * 1.15, R * 1.15, step):
            col = []
            for z in np.arange(-.016, .016, step):
                o_ = Vector((c.x + x, c.y - .15, c.z + z)); d_ = Vector((0, 1, 0)); a = sk.ray_cast(o_, d_, .4)[3]; e = min([h for h in (t_.ray_cast(o_, d_, .4)[3] for _, t_ in T) if h is not None], default=None); col.append(e is not None and (a is None or e < a))
            i = [k for k, v in enumerate(col) if v]; runs = sum(1 for k in i if k - 1 not in i); hit += max(0, runs - 1) if b < .95 else len(i); opened += len(i)
    return hit, opened
def kajal(s, k=.82, col=(.0100, .0062, .0052), wide=.30):   # the dark line along the lash roots, drawn on the rim of the lids themselves
    me = s.b.data; at = me.attributes.get('kaj') or me.attributes.new('kaj', 'FLOAT', 'POINT'); W = {}
    for q in (-1, 1):
        c = (getattr(s, 'eye3', None) or fit(s))[q][0]
        for i0, u, l in ((COL['margin'], 1.0, .85), (COL['edge'], .95, .55), (11465, wide, wide * .5 if wide > .5 else .0)):
            for i in ring(s, i0): j = i if q > 0 else mirror(s, i); W[j] = max(W.get(j, 0), u if s.co[j].z > c.z - .001 else l)
    for q in (-1, 1):   # lighter toward the nose, where the pink corner shows
        a = (getattr(s, 'ap', None) or aperture(s))[q]
        for i in W:
            if s.co[i].x * q > 0: W[i] *= .35 + .65 * min(1, max(0, (abs(s.co[i].x) - abs(a[0, 0]) + .001) / .006))
    at.data.foreach_set('value', [W.get(i, 0.0) for i in range(len(me.vertices))]); nt, N, L = nodes(s.skinmat); p = nt.nodes['Principled BSDF']; b = p.inputs['Base Color']; a = N('ShaderNodeAttribute'); a.attribute_name = 'kaj'; L(cmix(N, L, math_(N, L, 'MULTIPLY', a.outputs['Fac'], k, clamp=True), b.links[0].from_socket, col), b)
def tilak_sun(s, r=.0060, up=.036, red='#8c1207', gold='#cf8a12'):   # Karna's mark, from the owner's picture: a ring of kumkum round a dot of turmeric, pressed on by hand
    e = s.j('l-eye'); nt, N, L = nodes(s.skinmat); p = nt.nodes['Principled BSDF']; a = N('ShaderNodeAttribute'); a.attribute_name = 'rp'; x = N('ShaderNodeSeparateXYZ'); L(a.outputs['Vector'], x.inputs[0]); n = noise_(N, L, a.outputs['Vector'], 620, 3); Z = math_(N, L, 'SUBTRACT', x.outputs[2], e.z + up); d = math_(N, L, 'SQRT', math_(N, L, 'ADD', math_(N, L, 'MULTIPLY', x.outputs[0], x.outputs[0]), math_(N, L, 'MULTIPLY', Z, Z))); d = math_(N, L, 'MULTIPLY_ADD', math_(N, L, 'SUBTRACT', n, .5), .0017, d); fr = math_(N, L, 'LESS_THAN', x.outputs[1], -.05); b = p.inputs['Base Color']; old = b.links[0].from_socket
    f = lambda rr, sf: math_(N, L, 'MULTIPLY', fr, math_(N, L, 'DIVIDE', math_(N, L, 'SUBTRACT', rr, d), sf, clamp=True)); c = cmix(N, L, math_(N, L, 'MULTIPLY', f(r, .0007), .94), old, tuple(srgb(red))); c = cmix(N, L, math_(N, L, 'MULTIPLY', f(r * .50, .0005), .95), c, tuple(srgb(gold))); L(c, b); ro = p.inputs['Roughness']; L(cmix(N, L, f(r, .0007), ro.links[0].from_socket, (.85, .85, .85)), ro) if ro.links else None
# what the numbers should be: mean of real men, and how far one may stray (mm; eyes and nose from the papers named above)
INDIAN_MAN = {'eye width': (31, 2), 'eye height': (11.2, 1.5), 'between eyes': (33, 3), 'pupils': (64, 4), 'eye tilt deg': (4.5, 2.5), 'nose width': (37.5, 3.5), 'mouth width': (52, 4), 'nose stands out': (19, 2)}
def facemm(s, want=INDIAN_MAN):
    A = getattr(s, 'ap', None) or aperture(s); a = A[1]; c, R = s.eye3[1]; tr = s.fine; ray = lambda x, z: (lambda h: h[0].y if h[0] is not None else 9)(tr.ray_cast(Vector((x, -.6, z)), Vector((0, 1, 0)), 2)); yb = lambda x, z: c.y - math.sqrt(max(0, R * R - (x - c.x) ** 2 - (z - c.z) ** 2)); en, ex = a[0], a[-1]; zi, zo = en[1:].mean(), ex[1:].mean(); M = {}
    M['eye width'] = (Vector((ex[0], yb(ex[0], zo), zo)) - Vector((en[0], yb(en[0], zi), zi))).length; M['eye height'] = float((a[:, 2] - a[:, 1]).max()); M['between eyes'] = 2 * en[0]; M['pupils'] = 2 * c.x; M['eye tilt deg'] = math.degrees(math.atan2(s.co[7833].z - s.co[13360].z, s.co[7833].x - s.co[13360].x)) / 1000
    M['nose width'] = 2 * max(abs(s.co[i].x) for i in (11673, 11669, 7099, 7057)); M['mouth width'] = 2 * max(p.x for p in s.group('lips')); M['nose stands out'] = s.co[343].y - s.co[297].y
    for k, v in M.items(): t = want.get(k); print('  %-16s %5.1f   real %s %s' % (k, v * 1000, '%.1f ± %.1f' % t if t else '-', '' if not t or abs(v * 1000 - t[0]) <= t[1] else '  <-- off'))
    return {k: v * 1000 for k, v in M.items()}
