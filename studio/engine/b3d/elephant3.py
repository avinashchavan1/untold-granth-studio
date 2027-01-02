"""The elephant head of Ganesh ji (P05, Jan 2 2027), sculpted from soft forms (a signed distance field -> one closed skin), not from a human head. Everything is in metres around C = the middle of his head; front = -y, HIS left = +x.
sculpt() -> points, faces, and for every point: trunk (metres along it), ear (0..1), pink (freckled skin). head3(s) sets it on a Body s whose own head is hidden: skin, eyes with real lids, tusk, stub, lashes."""
import os, math, numpy as np
from real import *
from eye3 import eyeballs, gaze
H = .0026   # grid step
EYE, ER = (.0780, -.1120, -.0200), .0310   # his left eye, its radius
TR = [(0, -.085, -.030, .056), (0, -.132, -.062, .0500), (.002, -.164, -.098, .0440), (.008, -.184, -.134, .0390), (.024, -.198, -.167, .0348), (.052, -.208, -.190, .0312), (.086, -.216, -.194, .0282), (.116, -.222, -.175, .0256), (.130, -.226, -.143, .0234), (.124, -.229, -.113, .0215)]   # a small playful trunk, curled up to his left: the smile stays visible; x y z radius
TUSK = [(.0565, -.140, -.117), (.0625, -.163, -.131), (.0670, -.183, -.141), (.0710, -.201, -.146), (.0745, -.217, -.146)]
EAR = [(.085, .060), (.100, .118), (.150, .165), (.215, .182), (.285, .165), (.340, .115), (.366, .040), (.362, -.045), (.335, -.130), (.290, -.205), (.240, -.240), (.205, -.222), (.178, -.160), (.150, -.100), (.110, -.060)]   # outline in x, z
def spline(P, n):   # smooth way through points
    P = np.array(P, 'f'); Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); t = np.linspace(0, len(P) - 1, n); i = np.minimum(t.astype(int), len(P) - 2); f = (t - i)[:, None]; a, b, c, d = Q[i], Q[i + 1], Q[i + 2], Q[i + 3]
    return .5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)
def smin(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b + (a - b) * h - k * h * (1 - h)
def smax(a, b, k): return -smin(-a, -b, k)
def earsheet(ax, z):   # how far the middle of the ear stands back (+) or forward (-): hollow like a hand, waves at the rim
    s = np.clip((ax - .10) / .27, 0, 1.2); return .030 - .020 * np.sin(s * 2.6) - .060 * s ** 2.2 + .010 * np.sin(z * 34 + 1.2) * s ** 2 + .006 * np.sin(z * 71 + ax * 30) * s ** 3
def sculpt(neck=(.040, -.250, .086)):   # neck = y, z of its lower end and its radius there
    from skimage.measure import marching_cubes; from scipy.ndimage import distance_transform_edt, map_coordinates, gaussian_filter; import cv2
    X = np.arange(0, .385, H, 'f'); Y = np.arange(-.300, .190, H, 'f'); Z = np.arange(-.420, .230, H, 'f'); ax = np.arange(-.385, .385 + H / 2, H, 'f'); x, y, z = np.meshgrid(ax, Y, Z, indexing='ij', sparse=True); a = np.abs(x)
    ell = lambda c, r, xx=a: (lambda k0, k1: k0 * (k0 - 1) / (k1 + 1e-6))(np.sqrt(((xx - c[0]) / r[0]) ** 2 + ((y - c[1]) / r[1]) ** 2 + ((z - c[2]) / r[2]) ** 2), np.sqrt(((xx - c[0]) / r[0] ** 2) ** 2 + ((y - c[1]) / r[1] ** 2) ** 2 + ((z - c[2]) / r[2] ** 2) ** 2))
    def cone(p, q, r0, r1, xx=a): d = [q[i] - p[i] for i in range(3)]; L2 = sum(v * v for v in d); t = np.clip(((xx - p[0]) * d[0] + (y - p[1]) * d[1] + (z - p[2]) * d[2]) / L2, 0, 1); return np.sqrt((xx - p[0] - d[0] * t) ** 2 + (y - p[1] - d[1] * t) ** 2 + (z - p[2] - d[2] * t) ** 2) - (r0 + (r1 - r0) * t)
    D = ell((0, .006, .050), (.146, .146, .142)); D = smin(D, ell((.040, -.040, .085), (.088, .088, .080)), .060)   # skull and its two domes
    D = smin(D, ell((0, -.050, -.020), (.116, .086, .108)), .060); D = smin(D, ell((.074, -.064, -.074), (.082, .078, .066)), .060)   # face, full cheeks
    D = smin(D, cone((0, .035, -.060), (0, neck[0], neck[1]), .090, neck[2]), .050)
    J = cone((0, -.050, -.118), (0, -.108, -.158), .060, .040); J = smin(J, cone((0, -.108, -.158), (0, -.136, -.160), .036, .025), .020); D = smin(D, J, .022)   # chin and the pointed lower lip
    D = smin(D, cone((.046, -.100, -.096), (.0600, -.150, -.122), .032, .0185), .026)   # where the tusks grow
    SM = spline([(.050, -.17, -.1235), (.068, -.17, -.1245), (.084, -.16, -.1180), (.096, -.15, -.1050), (.101, -.14, -.0890)], 24); m = np.full(D.shape, 9., 'f')   # a smile drawn ON the cheek: an even shallow groove from the front, wherever the skin lies, thinning out at its end
    for k_, (p, q) in enumerate(zip(SM[:-1], SM[1:])): d_ = (q[0] - p[0], q[2] - p[2]); u_ = np.clip(((a - p[0]) * d_[0] + (z - p[2]) * d_[1]) / (d_[0] ** 2 + d_[1] ** 2), 0, 1); m = np.minimum(m, np.sqrt((a - p[0] - d_[0] * u_) ** 2 + (z - p[2] - d_[1] * u_) ** 2) / .0078 + (k_ / 23) ** 2 * 1.1)
    D = D + .0040 * np.exp(-m ** 2) * (y < -.055)   # the mouth, ending in a smile
    T = spline(TR, 60); d = np.full(D.shape, 9., 'f')   # trunk (not mirrored: x itself)
    for p, q in zip(T[:-1], T[1:]):
        lo = np.minimum(p[:3], q[:3]) - .12; hi = np.maximum(p[:3], q[:3]) + .12; ii = [slice(max(0, int((lo[i] - g[0]) / H)), max(0, int((hi[i] - g[0]) / H) + 1)) for i, g in enumerate((ax, Y, Z))]
        xx, yy, zz = ax[ii[0]][:, None, None], Y[ii[1]][None, :, None], Z[ii[2]][None, None, :]; v = q[:3] - p[:3]; t = np.clip(((xx - p[0]) * v[0] + (yy - p[1]) * v[1] + (zz - p[2]) * v[2]) / (v @ v), 0, 1); w = np.sqrt((xx - p[0] - v[0] * t) ** 2 + (yy - p[1] - v[1] * t) ** 2 * 1.08 + (zz - p[2] - v[2] * t) ** 2) - (p[3] + (q[3] - p[3]) * t); d[tuple(ii)] = np.minimum(d[tuple(ii)], w)
    e0, e1 = T[-1][:3], T[-1][:3] - T[-4][:3]; e1 = e1 / np.linalg.norm(e1); u = (x - e0[0]) * e1[0] + (y - e0[1]) * e1[1] + (z - e0[2]) * e1[2]; near = np.sqrt((x - e0[0]) ** 2 + (y - e0[1]) ** 2 + (z - e0[2]) ** 2); d = np.where(near < .05, smax(d, u - .010, .010), d)   # the flat tip ...
    for s_ in (-1, 1): c = e0 + np.array((0, s_ * .0095, 0)) + e1 * .012; n_ = np.sqrt((x - c[0]) ** 2 + (y - c[1]) ** 2 + (z - c[2]) ** 2) - .0062; d = np.where(near < .05, smax(d, -n_, .004), d)   # ... with two nostrils
    fd = e0 + np.array((-.0155, 0, 0)) + e1 * .012; d = smin(d, np.sqrt((x - fd[0]) ** 2 + (y - fd[1]) ** 2 + (z - fd[2]) ** 2) - .0085, .012)   # and its finger
    D = np.where(z > -.13, smin(D, d, .034), np.minimum(smin(D, d, .004), smin(D, d, .004)))   # one with the forehead above, free of the lip below
    P = np.array([(p[0] * 2000, (p[1] + .30) * 2000) for p in spline(EAR + EAR[:1], 400)]).round().astype(np.int32); im = np.zeros((1200, 900), 'u1'); cv2.fillPoly(im, [P], 1); sd = (distance_transform_edt(im == 0) - distance_transform_edt(im == 1)) / 2000.; sd = gaussian_filter(sd, 6).astype('f')
    A, ZZ = np.meshgrid(np.abs(ax), Z, indexing='ij'); o = map_coordinates(sd, [(ZZ + .30) * 2000, A * 2000], order=1, mode='nearest').astype('f'); th = .0052 + .016 * np.clip((.175 - A) / .09, 0, 1) ** 2; fold = .030 * np.exp(-((o + .004) / .016) ** 2) * np.clip((ZZ - .06) / .07, 0, 1)   # the upper rim rolls forward
    sh = earsheet(A, ZZ) - fold; E_ = smax(np.abs(y - sh[:, None, :]) * .88 - th[:, None, :], o[:, None, :], .008); D = smin(D, E_, .030)
    c, R = EYE, ER; D = smin(D, np.sqrt((a - c[0]) ** 2 + (y - c[1]) ** 2 + (z - c[2]) ** 2) - (R + .0068), .016); D = smax(D, -(np.sqrt((a - c[0]) ** 2 + (y - c[1]) ** 2 + (z - c[2]) ** 2) - (R + .0012)), .002); D = smax(D, -ell((c[0] + .004, c[1] - .020, c[2]), (.0330, .033, .0270)), .008)   # a seat for the eyeball and the opening of the lids
    tk = spline(TUSK, 24); hole = np.full(D.shape, 9., 'f')
    for p, q in zip(tk[:9], tk[1:10]): hole = np.minimum(hole, cone(p, q, .0118, .0118))
    D = smax(D, -hole, .004)
    V, F, N, _ = marching_cubes(D.astype('f'), 0, spacing=(H,) * 3); V = V + np.array((ax[0], Y[0], Z[0])); from scipy.spatial import cKDTree; from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    e = np.vstack([F[:, :2], F[:, 1:]]); n = len(V); k, lab = connected_components(coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(n, n)), directed=False); keep = lab == np.bincount(lab).argmax(); ix = np.cumsum(keep) - 1; F = ix[F[keep[F].all(1)]]; V = V[keep]; n = len(V); e = np.vstack([F[:, :2], F[:, 1:], F[:, ::2]]); G = coo_matrix((np.ones(len(e) * 2), (np.r_[e[:, 0], e[:, 1]], np.r_[e[:, 1], e[:, 0]])), shape=(n, n)).tocsr(); G.data[:] = 1; dg = np.asarray(G.sum(1)).ravel()[:, None]
    for _ in range(6): V = V + .55 * (G @ V / dg - V); V = V - .57 * (G @ V / dg - V)   # steps of the grid go, the size stays
    T = spline(TR, 400); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(T[:, :3], axis=0), axis=1))]; q, i = cKDTree(T[:, :3]).query(V); w = np.clip((T[i, 3] * 1.22 - q) / (.16 * T[i, 3]), 0, 1); tu = L[i]; w *= np.clip((tu - .045) / .05, 0, 1)
    o = map_coordinates(sd, [(V[:, 2] + .30) * 2000, np.abs(V[:, 0]) * 2000], order=1, mode='nearest'); ear = np.clip((np.abs(V[:, 0]) - .150) / .05, 0, 1) * (V[:, 1] > -.16) * (np.abs(V[:, 0]) > .13)
    nr = np.zeros((n, 3)); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); [np.add.at(nr, F[:, j], fn) for j in range(3)]; nr /= np.linalg.norm(nr, axis=1, keepdims=True) + 1e-12; flip = np.mean((nr * (V - V.mean(0))).sum(1)) < 0; nr = -nr if flip else nr; F = F[:, ::-1] if flip else F
    rg = np.random.default_rng(3); step = np.cumsum(rg.uniform(.0085, .0150, 60)); g = np.zeros(n)   # folds across the trunk, never evenly spaced
    for p0 in step: g += np.exp(-((tu + .0022 * np.sin(V[:, 0] * 60 + p0 * 300) - p0) / .0017) ** 2)
    side = .35 + .65 * np.clip(-nr[:, 1] * .5 + .5, 0, 1); V = V - nr * (w * g * .0005 * side)[:, None]
    pink = np.clip(1.0 - np.abs(o) / .055, 0, 1) * ear + w * np.clip((tu - .12) / .22, 0, 1) * .9 + .55 * np.exp(-((tu - .03) / .05) ** 2) * (V[:, 1] < -.12) * (V[:, 2] > -.10)
    return V.astype('f'), F, dict(tu=(tu * w).astype('f'), tw=w.astype('f'), ear=ear.astype('f'), pink=np.clip(pink, 0, 1).astype('f'))
def gskin(tone, deep, pink, C=(0, 0, 0), marks=True):
    """his skin, body and head alike: vermilion over living skin, fine net of lines, folds along the trunk, paler rosy freckles on ears and trunk; three lines of ash and a red mark on the forehead"""
    m = bpy.data.materials.new('realskin'); m.use_nodes = True; nt, N, L = nodes(m); p = nt.nodes['Principled BSDF']; at = lambda n, o='Fac': (lambda z: (setattr(z, 'attribute_name', n), z.outputs[o])[1])(N('ShaderNodeAttribute')); V = at('rp', 'Vector')
    def noise(sc, det=3, ro=.55, vec=V): n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = sc; n.inputs['Detail'].default_value = det; n.inputs['Roughness'].default_value = ro; L(vec, n.inputs['Vector']); return n.outputs[0]
    def mix(f, a_, b_, mode='MIX'):
        x = N('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = mode; L(f, x.inputs[0]) if not isinstance(f, float) else setattr(x.inputs[0], 'default_value', f)
        for k, v in ((6, a_), (7, b_)):
            if isinstance(v, tuple): x.inputs[k].default_value = (*v, 1)
            else: L(v, x.inputs[k])
        return x.outputs[2]
    M = lambda op, a, b=None, c=None, clamp=False: math_(N, L, op, a, b, c, clamp); ss = lambda v, a, b: M('SMOOTHSTEP', v, a, b) if False else (lambda t: M('MULTIPLY', M('MULTIPLY', t, t), M('MULTIPLY_ADD', t, -2.0, 3.0)))(M('DIVIDE', M('SUBTRACT', v, a), b - a, clamp=True))
    t, d, k = srgb(tone), srgb(deep), srgb(pink); col = mix(ss(noise(7, 4), .34, .72), t, tuple(a * .55 + b * .45 for a, b in zip(t, d))); col = mix(M('MULTIPLY', ss(noise(46, 4, .7), .50, .78), M('MULTIPLY_ADD', at('ele'), .02, .10)), col, d)
    fr = M('MULTIPLY', ss(M('ADD', M('MULTIPLY', noise(230, 3, .7), .55), M('MULTIPLY', noise(30, 3), .45)), .46, .66), at('pink')); col = mix(M('MULTIPLY', fr, .34), col, k); col = mix(M('MULTIPLY', at('ear'), .30), col, k)
    col = mix(M('MULTIPLY', at('cav'), .60), col, tuple(x * .40 for x in d))
    def vor(sc, feat): n = N('ShaderNodeTexVoronoi'); n.feature = feat; n.inputs['Scale'].default_value = sc; ds = N('ShaderNodeVectorMath'); ds.operation = 'ADD'; L(V, ds.inputs[0]); nz = N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = sc * .35; L(V, nz.inputs['Vector']); sc_ = N('ShaderNodeVectorMath'); sc_.operation = 'SCALE'; sc_.inputs['Scale'].default_value = .6 / sc; L(nz.outputs[1], sc_.inputs[0]); L(sc_.outputs[0], ds.inputs[1]); L(ds.outputs[0], n.inputs['Vector']); return n.outputs['Distance']
    he = at('ele'); net = M('ADD', M('MULTIPLY', M('MINIMUM', vor(210, 'DISTANCE_TO_EDGE'), .16), .0007), M('MULTIPLY', M('MINIMUM', vor(520, 'DISTANCE_TO_EDGE'), .2), .0005)); h = M('ADD', M('MULTIPLY', net, M('MULTIPLY_ADD', he, .75, .25)), M('MULTIPLY', noise(260, 3), .00045)); h = M('ADD', h, M('MULTIPLY', noise(30, 4), M('MULTIPLY_ADD', he, .0004, .0006)))
    vn = N('ShaderNodeTexVoronoi'); vn.feature = 'DISTANCE_TO_EDGE'; vn.inputs['Scale'].default_value = 17; wv = N('ShaderNodeVectorMath'); wv.operation = 'ADD'; L(V, wv.inputs[0]); wn = N('ShaderNodeTexNoise'); wn.inputs['Scale'].default_value = 9; L(V, wn.inputs['Vector']); ws = N('ShaderNodeVectorMath'); ws.operation = 'SCALE'; ws.inputs['Scale'].default_value = .16; L(wn.outputs[1], ws.inputs[0]); L(ws.outputs[0], wv.inputs[1]); L(wv.outputs[0], vn.inputs['Vector']); ve = M('MULTIPLY', M('SUBTRACT', 1.0, ss(vn.outputs['Distance'], .0, .075)), at('ear')); h = M('ADD', h, M('MULTIPLY', ve, .0004)); col = mix(M('MULTIPLY', ve, .05), col, d)   # soft veins in the ears
    cb = N('ShaderNodeCombineXYZ'); tu = at('tu'); L(M('MULTIPLY', tu, 1.0), cb.inputs[0]); w1 = N('ShaderNodeTexNoise'); w1.inputs['Scale'].default_value = 330; w1.inputs['Detail'].default_value = 2; L(cb.outputs[0], w1.inputs['Vector']); h = M('ADD', h, M('MULTIPLY', M('MULTIPLY', w1.outputs[0], at('tw')), .0005))   # fine folds round the trunk
    col = mix(M('MULTIPLY', M('MULTIPLY', M('SUBTRACT', .55, w1.outputs[0], clamp=True), at('tw')), .45, clamp=True), col, d)
    if marks:
        x = N('ShaderNodeSeparateXYZ'); L(V, x.inputs[0]); X = M('ABSOLUTE', M('SUBTRACT', x.outputs[0], C[0])); Z = M('SUBTRACT', x.outputs[2], C[2]); front = M('LESS_THAN', x.outputs[1], C[1] - .03); ash = None
        for i in range(3): z0 = .052 + .0100 * i; li = M('MULTIPLY', M('SUBTRACT', 1.0, ss(M('ABSOLUTE', M('SUBTRACT', M('ADD', Z, M('MULTIPLY', M('MULTIPLY', X, X), 1.6)), z0)), .0021, .0032)), M('SUBTRACT', 1.0, ss(X, .040, .046))); ash = li if ash is None else M('MAXIMUM', ash, li)
        ash = M('MULTIPLY', M('MULTIPLY', ash, front), M('MULTIPLY_ADD', noise(300, 3), .5, .62), clamp=True); col = mix(ash, col, (.80, .76, .68))
        el = M('SQRT', M('ADD', M('POWER', M('DIVIDE', X, .0068), 2.0), M('POWER', M('DIVIDE', M('SUBTRACT', Z, .0615), .0165), 2.0))); rd = M('MULTIPLY', M('SUBTRACT', 1.0, ss(el, .90, 1.05)), front); col = mix(rd, col, (.42, .010, .012))
    if marks:   # rosy cheeks
        ck = M('MULTIPLY', M('EXPONENT', M('MULTIPLY', M('ADD', M('POWER', M('DIVIDE', M('SUBTRACT', X, .108 * 1.3), .040), 2.0), M('POWER', M('DIVIDE', M('SUBTRACT', Z, -.072 * 1.3), .034), 2.0)), -1.0)), front); col = mix(M('MULTIPLY', ck, .42), col, (.62, .17, .13))
    if marks:   # calm dark brows, drawn as the sculptors draw them
        u = M('DIVIDE', M('SUBTRACT', X, .100), .030); bz = M('MULTIPLY_ADD', M('MULTIPLY', u, u), -.0110, .0360); th = M('MULTIPLY', M('SUBTRACT', 1.0, M('MULTIPLY', u, u), clamp=True), .0021); bl = M('MULTIPLY', M('SUBTRACT', 1.0, ss(M('SUBTRACT', M('ABSOLUTE', M('SUBTRACT', Z, bz)), th), -.0006, .0010)), M('MULTIPLY', front, M('LESS_THAN', M('ABSOLUTE', u), 1.0))); col = mix(M('MULTIPLY', bl, .88), col, (.030, .010, .006))
    L(col, p.inputs['Base Color']); p.inputs['Subsurface Weight'].default_value = .75; p.inputs['Subsurface Radius'].default_value = (1, .34, .16); p.inputs['Subsurface Scale'].default_value = .0022; p.subsurface_method = 'RANDOM_WALK_SKIN'; p.inputs['IOR'].default_value = 1.4
    L(M('MULTIPLY_ADD', noise(600, 2), .2, .42), p.inputs['Roughness']); p.inputs['Coat Weight'].default_value = .05; p.inputs['Coat Roughness'].default_value = .34; b = N('ShaderNodeBump'); b.inputs['Strength'].default_value = 1; b.inputs['Distance'].default_value = 1; L(h, b.inputs['Height']); L(b.outputs[0], p.inputs['Normal']); return m
def ivory():
    m = bpy.data.materials.new('ivory'); m.use_nodes = True; nt, N, L = nodes(m); p = nt.nodes['Principled BSDF']; a = N('ShaderNodeAttribute'); a.attribute_name = 'al'; r = N('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (.42, .27, .12, 1); r.color_ramp.elements[0].position = .18; r.color_ramp.elements[1].color = (.80, .71, .54, 1); r.color_ramp.elements[1].position = .55; L(a.outputs['Fac'], r.inputs[0]); L(r.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .30; p.inputs['Subsurface Weight'].default_value = .5; p.inputs['Subsurface Scale'].default_value = .006; p.inputs['Coat Weight'].default_value = .4; p.inputs['Coat Roughness'].default_value = .15; return m
def attrs(o, co, **k):   # what the skin needs to know at every point
    me = o.data; n = len(me.vertices); co = np.asarray(co, 'f')
    a = me.attributes.get('rp') or me.attributes.new('rp', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', co.ravel())
    for q in ('tu', 'tw', 'ear', 'pink', 'cav', 'ele'): b = me.attributes.get(q) or me.attributes.new(q, 'FLOAT', 'POINT'); b.data.foreach_set('value', np.broadcast_to(np.asarray(k.get(q, 0), 'f'), (n,)).copy())
def head3(s, C, size=1.0, tone='#c6521c', deep='#7c2410', pink='#eda07a', neck=(.040, -.250, .086)):
    C = Vector(C); w = np.array(C); f = os.path.join(HOME, 'cache', 'ganesha_head_%s.npz' % __import__('hashlib').md5((open(__file__).read().split('def gskin')[0] + str(neck)).encode()).hexdigest()[:8])
    if os.path.exists(f): d = np.load(f); V, F, A = d['V'], d['F'], {k: d[k] for k in ('tu', 'tw', 'ear', 'pink')}
    else: V, F, A = sculpt(neck); np.savez_compressed(f, V=V, F=F, **A)
    V = np.array(V); q_ = np.clip((-V[:, 2] - .085) / .15, 0, 1); q_ = (q_ * q_ * (3 - 2 * q_)) * np.clip((V[:, 1] + .09) / .05, 0, 1) * (np.abs(V[:, 0]) < .15); V[:, 1] = np.where(V[:, 1] > 0, V[:, 1] * (1 - .58 * q_), V[:, 1]); V[:, 0] *= 1 - .34 * q_   # the lower end of the neck goes down INSIDE the back and between the shoulders (from behind it stood out as a lump, P05)
    P = V * size + w; s.C, s.hs = C, size; m = gskin(tone, deep, pink, C); s.gmat = m; me = bpy.data.meshes.new('ehead'); me.vertices.add(len(P)); me.vertices.foreach_set('co', P.astype('f').ravel()); n = len(F); me.loops.add(n * 3); me.loops.foreach_set('vertex_index', F.ravel().astype('i')); me.polygons.add(n); me.polygons.foreach_set('loop_start', np.arange(0, n * 3, 3, 'i')); me.polygons.foreach_set('loop_total', np.full(n, 3, 'i')); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth', np.ones(n, '?')); o = bpy.data.objects.new('ehead', me); bpy.context.collection.objects.link(o); me.materials.append(m)
    ao = cavity(V, F); attrs(o, P, ele=1, cav=ao, **A); g = np.clip((V[:, 2] + .10) / -.11, 0, 1) * np.clip((V[:, 1] + .075) / .05, 0, 1) * (np.abs(V[:, 0]) < .125); nk = {}; hd = o.vertex_groups.new(name='head')   # the neck bends with the shoulders
    for i in np.flatnonzero(g > .01):
        for k, q in s.blend(P[i], 6).items():
            if k in s.bones and q > .02: nk.setdefault(s.bones[k], []).append((int(i), q * g[i]))
    full = np.flatnonzero(g <= .01); hd.add([int(i) for i in full], 1, 'REPLACE'); [hd.add([int(i)], float(1 - g[i]), 'REPLACE') for i in np.flatnonzero(g > .01)]
    for b, l in nk.items(): vg = o.vertex_groups.get(b) or o.vertex_groups.new(name=b); [vg.add([i], float(q), 'ADD') for i, q in l]
    s.fin(o); s.ehead = o; iv = ivory()
    for q, t1 in ((1, 1.0), (-1, .62)):   # the whole tusk on his left, the broken one on his right (Shiva Purana 2.4.17.49: one tusk)
        T = spline(TUSK, 60)[:int(60 * t1)]; K = len(T); nn = 28; R = lambda a: .0108 * (1 - .70 * max(0, (a - .25) / .75) ** 1.5) if t1 == 1 else .0108 * (1 - .55 * a ** 3); VV, al = [], []
        for k, c in enumerate(T):
            d = T[min(K - 1, k + 1)] - T[max(0, k - 1)]; d /= np.linalg.norm(d); u = np.cross(d, (0, 0, 1)); u /= np.linalg.norm(u); v = np.cross(d, u); r = R(k / 59 if t1 == 1 else k / K)
            VV += [Vector(((c[0] + (u[0] * math.cos(a) + v[0] * math.sin(a)) * r) * q, c[1] + (u[1] * math.cos(a) + v[1] * math.sin(a)) * r, c[2] + (u[2] * math.cos(a) + v[2] * math.sin(a)) * r)) * size + C for a in np.linspace(0, math.tau, nn, endpoint=False)]; al += [k / 59] * nn
        e = T[-1] + d * (.003 if t1 == 1 else .0015); VV.append(Vector((e[0] * q, e[1], e[2])) * size + C); al.append(1); FF = [[k * nn + i, k * nn + (i + 1) % nn, (k + 1) * nn + (i + 1) % nn, (k + 1) * nn + i] for k in range(K - 1) for i in range(nn)] + [[(K - 1) * nn + i, (K - 1) * nn + (i + 1) % nn, len(VV) - 1] for i in range(nn)]
        if q < 0: FF = [x[::-1] for x in FF]
        t = s.add('tusk', VV, FF, iv, 'head'); t.data.attributes.new('al', 'FLOAT', 'POINT').data.foreach_set('value', np.array(al, 'f'))
    return o
def cavity(V, F):   # how deep a point lies in a fold: there the skin is darker
    from scipy.sparse import coo_matrix; n = len(V); e = np.vstack([F[:, :2], F[:, 1:], F[:, ::2]]); G = coo_matrix((np.ones(len(e) * 2), (np.r_[e[:, 0], e[:, 1]], np.r_[e[:, 1], e[:, 0]])), shape=(n, n)).tocsr(); G.data[:] = 1; G = G.multiply(1 / np.asarray(G.sum(1))).tocsr(); S = V.copy()
    for _ in range(14): S = G @ S
    nr = np.zeros((n, 3)); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); [np.add.at(nr, F[:, j], fn) for j in range(3)]; nr /= np.linalg.norm(nr, axis=1, keepdims=True) + 1e-12; c = ((S - V) * nr).sum(1); return np.clip(c / .0016, 0, 1).astype('f')
def lids3(s, up=47, dn=27, half=86, yaw=10):   # lids that really close: thin shells riding on the eyeball, they turn round its middle (lid(s, 0 open .. 1 closed))
    s.lid = []; K = kit(s)
    for q, S_ in ((1, 'L'), (-1, 'R')):
        c = Vector((EYE[0] * q, EYE[1], EYE[2])) * s.hs + s.C; R = ER * s.hs; Rz = Matrix.Rotation(math.radians(yaw * q), 3, 'Z')
        for nm, e0, sg in (('u', up, 1), ('d', dn, -1)):
            NU, NV = 48, 14; pts, FF = [], []; edge = lambda a: math.radians(sg * e0 * max(0, math.cos(a / half * math.pi / 2)) ** .8 - 2)
            for k in range(NV + 1):
                for i in range(NU + 1):
                    a = -92 + 184 * i / NU; el = edge(a) if abs(a) < half else math.radians(-2); el += sg * math.radians(68) * (k / NV) ** 1.15; r = R * (1.050 + .050 * math.sin(min(1, k / 3) * math.pi / 2) + .06 * (k / NV) ** 2); aa = math.radians(a); pts.append(c + Rz @ Vector((math.sin(aa) * math.cos(el), -math.cos(aa) * math.cos(el), math.sin(el))) * r)
            FF = [[k * (NU + 1) + i, k * (NU + 1) + i + 1, (k + 1) * (NU + 1) + i + 1, (k + 1) * (NU + 1) + i][::sg] for k in range(NV) for i in range(NU)]; o = s.add('lid' + nm + S_, pts, FF, s.gmat, 'head', solid=.0011 * s.hs); attrs(o, [tuple(p) for p in pts], ele=.6, cav=[max(0, .55 - .25 * k) for k in range(NV + 1) for i in range(NU + 1)]); me = o.data
            sk = o.shape_key_add(name='Basis'); kb = o.shape_key_add(name='shut'); kb.value = 0; ax = Rz @ Vector((1, 0, 0))
            for v, p in zip(kb.data, pts):
                t = math.radians((up + dn) * (.72 if sg > 0 else -.28)) * sg; d = p - c; ang = math.degrees(math.atan2((Rz.transposed() @ d).x, -(Rz.transposed() @ d).y)); w = max(0, math.cos(min(1, abs(ang) / half) * math.pi / 2)) ** .8; v.co = c + Matrix.Rotation(-(-t if sg > 0 else t) * w * (1 if sg > 0 else -1), 3, ax) @ d
            s.lid.append(o); E = pts[:NU + 1][6:-6]; s.trimline = E
            tube_(s, 'kajalb', [p + (p - c).normalized() * .0006 for p in E], .00085 * s.hs if sg > 0 else .0006 * s.hs)
            if sg > 0:
                rg = np.random.default_rng(5); P = []
                for i in range(150): f = rg.uniform(.02, .98); j = f * (len(E) - 1); p = E[int(j)].lerp(E[min(len(E) - 1, int(j) + 1)], j % 1); d = (p - c).normalized(); l = rg.uniform(.009, .0135) * s.hs * (.55 + .45 * math.sin(f * math.pi)); sd = Rz @ Vector(((f - .5) * (1.1 if True else 0), 0, 0)); P.append([p + (d * (t * .95) + sd * t * .7 + Vector((0, 0, .75 * t * t - .22 * t))) * l for t in np.linspace(0, 1, 6)])
                s.strands('elash', P, .00009, K['hairm'])
def tube_(s, name, pts, r):
    from props3 import tube; m = bpy.data.materials.get('kajalm') or mat('kajalm', '#0a0505', .5); return tube(s, name, pts, lambda t: r * (.35 + .65 * math.sin(math.pi * min(1, max(0, t))) ** .6), m, 'head', n=8)

def bristles(s, n=2600, seed=8):   # the sparse fine hairs every elephant has: forehead, chin and along the trunk
    rg = np.random.default_rng(seed); me = s.ehead.data; n0 = len(me.vertices); co = np.empty(n0 * 3, 'f'); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); nr = np.empty(n0 * 3, 'f'); me.vertices.foreach_get('normal', nr); nr = nr.reshape(-1, 3); ear = np.empty(n0, 'f'); me.attributes['ear'].data.foreach_get('value', ear); C = np.array(s.C); q = (co - C) / s.hs
    ok = np.flatnonzero((ear < .2) & (q[:, 1] < .05) & (q[:, 2] < .10) & (q[:, 2] > -.40) & ~((np.abs(np.abs(q[:, 0]) - EYE[0]) < .036) & (np.abs(q[:, 2] - EYE[2]) < .026))); P = []
    for i in rg.choice(ok, n): d = nr[i] * .9 + np.array((0, 0, -.5)) + rg.normal(0, .25, 3); d /= np.linalg.norm(d); l = rg.uniform(.004, .011); P.append([Vector(co[i] + d * l * t + np.array((0, 0, -.35)) * l * t * t) for t in np.linspace(0, 1, 5)])
    return s.strands('bristle', P, .00005, kit(s)['hairm'])
