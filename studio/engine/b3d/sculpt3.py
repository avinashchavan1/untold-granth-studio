"""Hand sculpting on top of the MakeHuman shapes (owner, Dec 23 2026: "make it indian looking, his eyes and face"): lids seated on the eyeball,
a true upper-lid fold, and `facemm` = the face measured in millimetres against real Indian men (Packiriswamy 2012, Jeremic/AUA 2016, Kerala 2023).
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
def kajal(s, k=.82, col=(.0100, .0062, .0052)):   # the dark line along the lash roots, drawn on the rim of the lids themselves
    me = s.b.data; at = me.attributes.get('kaj') or me.attributes.new('kaj', 'FLOAT', 'POINT'); W = {}
    for q in (-1, 1):
        c = (getattr(s, 'eye3', None) or fit(s))[q][0]
        for i0, u, l in ((COL['margin'], 1.0, .85), (COL['edge'], .95, .55), (11465, .30, .0)):
            for i in ring(s, i0): j = i if q > 0 else mirror(s, i); W[j] = max(W.get(j, 0), u if s.co[j].z > c.z - .001 else l)
    for q in (-1, 1):   # lighter toward the nose, where the pink corner shows
        a = (getattr(s, 'ap', None) or aperture(s))[q]
        for i in W:
            if s.co[i].x * q > 0: W[i] *= .35 + .65 * min(1, max(0, (abs(s.co[i].x) - abs(a[0, 0]) + .001) / .006))
    at.data.foreach_set('value', [W.get(i, 0.0) for i in range(len(me.vertices))]); nt, N, L = nodes(s.skinmat); p = nt.nodes['Principled BSDF']; b = p.inputs['Base Color']; a = N('ShaderNodeAttribute'); a.attribute_name = 'kaj'; L(cmix(N, L, math_(N, L, 'MULTIPLY', a.outputs['Fac'], k, clamp=True), b.links[0].from_socket, col), b)
def tilak_sun(s, r=.0050, up=.036, red='#b01c0a', gold='#e8a015'):   # Karna's mark, from the owner's picture: a ring of kumkum round a dot of turmeric, pressed on by hand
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
