"""Real eyes (owner, Dec 23 2026: "his eyes are not looking correctly"): an eyeball built like a real one. A clear curved cornea that bends the light, a separate
iris with fibres lying behind it, a deep pupil, a soft limbus, veins and a wet film; lashes grown one by one from the true lid edge; both eyes focus on ONE point (gaze)."""
from real import *
LIMB = .385   # iris edge, in eyeball radii (12 mm iris; the MakeHuman ball is larger than a real one, its lids are shaped round it)
def fit(s, drop=.0019, full=None, iris=.0126):   # the true ball behind the lids: a sphere fitted to the white of the MakeHuman eye, lowered so the iris sits in the middle of the opening
    s.eye3 = {}
    for q in (-1, 1):
        global LIMB; full = full or getattr(s, 'fuller', 1.0); P = np.array([v.co[:] for v in s.eyes.data.vertices if v.co.x * q > 0]); c0 = s.eyec[q]; P = P[np.hypot(P[:, 0] - c0.x, P[:, 2] - c0.z) > .0088]; A = np.c_[2 * P, np.ones(len(P))]; x = np.linalg.lstsq(A, (P ** 2).sum(1), rcond=None)[0]; R = math.sqrt(x[3] + (x[:3] ** 2).sum()); s.eye3[q] = (Vector(x[:3]) + Vector((0, R * (full - 1), -drop)), R * full)   # a fuller ball keeps its front where it was
    if getattr(s, 'fuller', None): LIMB = iris / 2 / s.eye3[1][1]
    return s.eye3
def aperture(s, n=61):   # where the lids really open, measured on the smooth resting face: per eye rows of (x, z of the lower lid edge, z of the upper), nose side first
    dg = bpy.context.evaluated_depsgraph_get(); lv = s.sub.levels; s.sub.levels = 2; dg.update(); s.fine = BVHTree.FromObject(s.b, dg); s.sub.levels = lv; A = {}
    for q in (-1, 1):
        c, R = (getattr(s, 'eye3', None) or fit(s))[q]; L = []
        for i in range(n):
            x = c.x + q * R * (-1.1 + 2.2 * i / (n - 1)); zs = np.arange(-.012, .012, .0002); op = []
            for dz in zs: r2 = R * R - (x - c.x) ** 2 - dz * dz; ye = c.y - math.sqrt(max(0, r2)); h = s.fine.ray_cast(Vector((x, c.y - .12, c.z + dz)), Vector((0, 1, 0)), .3); op.append(r2 > 0 and (h[0] is None or h[0].y > ye + .0003))
            m = len(zs) // 2 - 4; k = [j for j, o in enumerate(op) if o and abs(j - m) < 34]
            if len(k) > 1: L.append((x, c.z + zs[min(k)], c.z + zs[max(k)]))
        A[q] = np.array(L)
    s.ap = A; return A
def sm_(N, L, v, a, b): return (lambda t: math_(N, L, 'MULTIPLY', math_(N, L, 'MULTIPLY', t, t), math_(N, L, 'SUBTRACT', 3, math_(N, L, 'MULTIPLY', t, 2))))(math_(N, L, 'DIVIDE', math_(N, L, 'SUBTRACT', v, a), b - a, clamp=True))
def cmix(N, L, f, a, b, mode='MIX'):
    x = N('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = mode
    for k, v in ((0, f), (6, a), (7, b)):
        if isinstance(v, tuple): x.inputs[k].default_value = (*v[:3], 1)
        elif isinstance(v, (int, float)): x.inputs[k].default_value = v
        else: L(v, x.inputs[k])
    return x.outputs[2]
def noise_(N, L, vec, sc, det=3, ro=.55): n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = sc; n.inputs['Detail'].default_value = det; n.inputs['Roughness'].default_value = ro; L(vec, n.inputs['Vector']); return n.outputs[0]
def xyz(N, L, *v):
    c = N('ShaderNodeCombineXYZ')
    for i, a in enumerate(v): (L(a, c.inputs[i]) if not isinstance(a, (int, float)) else setattr(c.inputs[i], 'default_value', a))
    return c.outputs[0]
WHITE = (1.0, 1.0, 1.0)   # tint of the white of the eye (a blue face makes the normal white look orange)
def shellmat():
    LTH = math.asin(LIMB)
    m = bpy.data.materials.new('eyeshell'); m.use_nodes = True; nt, N, L = nodes(m); p = nt.nodes['Principled BSDF']; out = nt.nodes['Material Output']; a = N('ShaderNodeAttribute'); a.attribute_name = 'el'; V = a.outputs['Vector']; x = N('ShaderNodeSeparateXYZ'); L(V, x.inputs[0]); X, Y, Z = x.outputs[0], x.outputs[1], x.outputs[2]; th = N('ShaderNodeAttribute'); th.attribute_name = 'th'; T = th.outputs['Fac']
    ax = math_(N, L, 'ABSOLUTE', X); w = noise_(N, L, V, 6, 3); wob = math_(N, L, 'MULTIPLY', math_(N, L, 'SUBTRACT', w, .5), .9)
    def veins(sx, sz, wd):   # thin branching lines that run from the corners toward the iris
        v = N('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = 1; L(xyz(N, L, math_(N, L, 'MULTIPLY_ADD', X, sx, wob), Y, math_(N, L, 'MULTIPLY_ADD', Z, sz, wob)), v.inputs['Vector']); return math_(N, L, 'SUBTRACT', 1, sm_(N, L, v.outputs[0], 0, wd))
    far = sm_(N, L, ax, .40, .85); vn = math_(N, L, 'MULTIPLY', math_(N, L, 'MAXIMUM', math_(N, L, 'MULTIPLY', veins(2.6, 9, .035), .9), math_(N, L, 'MULTIPLY', veins(6, 17, .05), .45)), math_(N, L, 'MULTIPLY', far, noise_(N, L, V, 3.1, 2)))
    c = cmix(N, L, far, (.45, .392, .35), (.44, .29, .235)); c = cmix(N, L, math_(N, L, 'MULTIPLY', noise_(N, L, V, 4, 4), .35), c, (.46, .37, .28)); c = cmix(N, L, vn, c, (.38, .07, .05)); ns = N('ShaderNodeAttribute'); ns.attribute_name = 'ns'; c = cmix(N, L, math_(N, L, 'MULTIPLY', sm_(N, L, math_(N, L, 'MULTIPLY_ADD', noise_(N, L, V, 11, 2), .10, ns.outputs['Fac']), .60, .74), .85), c, (.36, .13, .095)); c = cmix(N, L, math_(N, L, 'SUBTRACT', 1, sm_(N, L, T, LTH + .03, LTH + .17)), c, (.16, .13, .13))   # blue-grey at the limbus
    wt_ = N('ShaderNodeMix'); wt_.data_type = 'RGBA'; wt_.blend_type = 'MULTIPLY'; wt_.clamp_result = False; wt_.inputs[0].default_value = 1; L(c, wt_.inputs[6]); wt_.inputs[7].default_value = (*WHITE, 1); c = wt_.outputs[2]
    L(c, p.inputs['Base Color']); p.inputs['Subsurface Weight'].default_value = .35; p.inputs['Subsurface Radius'].default_value = (1, .45, .3); p.inputs['Subsurface Scale'].default_value = .0011; p.inputs['Roughness'].default_value = .32; p.inputs['Coat Weight'].default_value = 1; p.inputs['Coat Roughness'].default_value = .04; p.inputs['Coat IOR'].default_value = 1.34
    b = N('ShaderNodeBump'); b.inputs['Strength'].default_value = 1; b.inputs['Distance'].default_value = 1; L(math_(N, L, 'MULTIPLY', noise_(N, L, V, 9, 3), .00012), b.inputs['Height']); L(b.outputs[0], p.inputs['Coat Normal']); L(b.outputs[0], p.inputs['Normal'])
    g = N('ShaderNodeBsdfRefraction'); g.inputs['Color'].default_value = (1, 1, 1, 1); g.inputs['Roughness'].default_value = 0; g.inputs['IOR'].default_value = 1.36; tr = N('ShaderNodeBsdfTransparent'); lp = N('ShaderNodeLightPath'); ms = N('ShaderNodeMixShader'); L(math_(N, L, 'MAXIMUM', lp.outputs['Is Shadow Ray'], lp.outputs['Is Diffuse Ray']), ms.inputs[0]); L(g.outputs[0], ms.inputs[1]); L(tr.outputs[0], ms.inputs[2])
    k = N('ShaderNodeMixShader'); L(sm_(N, L, T, LTH - .03, LTH + .045), k.inputs[0]); L(ms.outputs[0], k.inputs[1]); L(p.outputs[0], k.inputs[2]); tc = N('ShaderNodeTexCoord'); D_ = N('ShaderNodeVectorMath'); D_.operation = 'DOT_PRODUCT'; D_.name = 'glint'; L(tc.outputs['Reflection'], D_.inputs[0]); D_.inputs[1].default_value = Vector((-.45, -.80, .40)).normalized(); e = N('ShaderNodeEmission'); e.name = 'glinte'; e.inputs[0].default_value = (1, .95, .86, 1); L(math_(N, L, 'MULTIPLY', math_(N, L, 'MULTIPLY', sm_(N, L, D_.outputs['Value'], .9865, .9905), lp.outputs['Is Camera Ray']), 5.0), e.inputs[1]); ad = N('ShaderNodeAddShader'); L(k.outputs[0], ad.inputs[0]); L(e.outputs[0], ad.inputs[1]); L(ad.outputs[0], out.inputs[0]); return m
def glint(d, power=5.0):   # where the photographer's light stands, seen from the face
    nt = bpy.data.materials['eyeshell'].node_tree; nt.nodes['glint'].inputs[1].default_value = Vector(d).normalized()
def irismat(dark=(.010, .0042, .0022), mid=(.050, .0195, .0078), warm=(.125, .050, .018), pupil=.38):   # radii are in parts of the iris
    m = bpy.data.materials.new('iris3'); m.use_nodes = True; nt, N, L = nodes(m); p = nt.nodes['Principled BSDF']; a = N('ShaderNodeAttribute'); a.attribute_name = 'ir'; x = N('ShaderNodeSeparateXYZ'); L(a.outputs['Vector'], x.inputs[0]); X, Z, r = x.outputs; X, Z, r = x.outputs[0], x.outputs[1], x.outputs[2]; an = math_(N, L, 'ARCTAN2', Z, X); C, S_ = math_(N, L, 'COSINE', an), math_(N, L, 'SINE', an)
    ray = lambda k, z, det: noise_(N, L, xyz(N, L, math_(N, L, 'MULTIPLY', C, k), math_(N, L, 'MULTIPLY', S_, k), math_(N, L, 'MULTIPLY', r, z * .45)), 1, det, .6); f1, f2 = ray(26, 9, 3), ray(8, 5, 4); fib = sm_(N, L, math_(N, L, 'MULTIPLY_ADD', f1, .6, math_(N, L, 'MULTIPLY', f2, .4)), .38, .64)
    c = cmix(N, L, fib, dark, mid); col = math_(N, L, 'SUBTRACT', 1, math_(N, L, 'DIVIDE', math_(N, L, 'ABSOLUTE', math_(N, L, 'SUBTRACT', r, math_(N, L, 'MULTIPLY_ADD', f2, .12, .44))), .17, clamp=True)); c = cmix(N, L, math_(N, L, 'MULTIPLY', math_(N, L, 'MULTIPLY', col, fib), .85), c, warm)   # the lighter wreath round the pupil
    li = math_(N, L, 'MULTIPLY_ADD', sm_(N, L, math_(N, L, 'SUBTRACT', math_(N, L, 'MULTIPLY', X, .75), math_(N, L, 'MULTIPLY', Z, .65)), -.24, .84), 1.5, .55); c = cmix(N, L, 1.0, c, xyz(N, L, li, li, li), 'MULTIPLY')   # light gathered by the cornea falls on the far side of the iris
    c = cmix(N, L, sm_(N, L, r, .74, .99), c, (.004, .002, .0015)); c = cmix(N, L, math_(N, L, 'SUBTRACT', 1, sm_(N, L, math_(N, L, 'MULTIPLY_ADD', f2, .02, r), pupil, pupil + .035)), c, (.0004, .0003, .0003))
    L(c, p.inputs['Base Color']); p.inputs['Roughness'].default_value = .55; p.inputs['Specular IOR Level'].default_value = .25; b = N('ShaderNodeBump'); b.inputs['Strength'].default_value = .7; b.inputs['Distance'].default_value = 1; L(math_(N, L, 'MULTIPLY', fib, .00025), b.inputs['Height']); L(b.outputs[0], p.inputs['Normal']); return m
def lathe(R, prof, nphi, front):   # rings round the gaze axis (-y)
    V = []; F = []; m = len(prof); ph = np.linspace(0, math.tau, nphi, endpoint=False)
    for d, r in prof: V += [(r * math.cos(a) * R, -d * R, r * math.sin(a) * R) for a in ph]
    for i in range(m - 1): F += [[i * nphi + j, (i + 1) * nphi + j, (i + 1) * nphi + (j + 1) % nphi, i * nphi + (j + 1) % nphi] for j in range(nphi)]   # faces look OUT: inside out, the cornea bends light the wrong way and shows a black crescent from the side
    return V, F
def eyeballs(s, pupil=.345, rc=.52, **k):   # the cornea makes the pupil look about 1.15 times larger
    """replaces the drawn eyes; attributes ride on the mesh, so the iris turns with the eye"""
    s.eyes.hide_render = True; E = getattr(s, 'eye3', None) or fit(s); sh, im = shellmat(), irismat(pupil=pupil, **k); LT = math.asin(LIMB); h = math.cos(LT) - math.sqrt(rc * rc - LIMB * LIMB); s.eyeb = []; ld = math.degrees(LT)
    th = np.radians(np.concatenate([np.linspace(0.3, ld + 8, 50), np.linspace(ld + 10, 178, 40)])); P = []
    for t in th:
        q = rc * rc - (h * math.sin(t)) ** 2; r1 = h * math.cos(t) + math.sqrt(max(0, q)); r = 1 if t > math.radians(ld + 9) else .5 * (r1 + 1 + math.sqrt((r1 - 1) ** 2 + .00008)); P.append((r * math.cos(t), r * math.sin(t)))
    zi = math.cos(LT) - .035; rm_ = math.sqrt(1 - zi * zi) * .995; ri = np.concatenate([np.linspace(.002, pupil * LIMB * .93, 8), np.linspace(pupil * LIMB * .97, rm_, 44)]); I = [(zi - .02 if r < pupil * LIMB * .94 else zi + .022 * math.exp(-((r / LIMB - pupil) / .25) ** 2), r) for r in ri]
    for q, S_ in ((1, 'L'), (-1, 'R')):
        c, R = E[q]
        for nm, pr, mt in (('eyeshell', P, sh), ('eyeiris', I, im)):
            V, F = lathe(R, pr, 96, True); o = s.add(nm + S_, [Vector(v) + c for v in V], F, mt, 'eye.' + S_); me = o.data; A = np.array(V, 'f') / R
            if nm == 'eyeshell': me.attributes.new('el', 'FLOAT_VECTOR', 'POINT').data.foreach_set('vector', A.ravel()); me.attributes.new('th', 'FLOAT', 'POINT').data.foreach_set('value', np.repeat(th.astype('f'), 96)); me.attributes.new('ns', 'FLOAT', 'POINT').data.foreach_set('value', (A[:, 0] * -q).astype('f').ravel())
            else: r = np.repeat((ri / LIMB).astype('f'), 96); me.attributes.new('ir', 'FLOAT_VECTOR', 'POINT').data.foreach_set('vector', np.stack([A[:, 0] / LIMB, A[:, 2] / LIMB, r], 1).ravel())
            me.update(); s.eyeb.append(o)
    return s.eyeb
def corners(s, a0=50, a1=57, a2=84):   # the wet pink tissue in both corners: it carries the white of the eye on past the edge of the ball, so no dark gap shows from the side; it does not turn with the gaze
    m = bpy.data.materials.new('eyecorner'); m.use_nodes = True; nt, N, L = nodes(m); p = nt.nodes['Principled BSDF']; at = N('ShaderNodeAttribute'); at.attribute_name = 'ns'; n = noise_(N, L, (lambda z: (setattr(z, 'attribute_name', 'el'), z.outputs['Vector'])[1])(N('ShaderNodeAttribute')), 14, 3); tt = N('ShaderNodeAttribute'); tt.attribute_name = 'th'; L(cmix(N, L, sm_(N, L, tt.outputs['Fac'], math.radians(a1 - 1), math.radians(a1 + 14)), (.445, .345, .295), cmix(N, L, sm_(N, L, at.outputs['Fac'], .2, .7), cmix(N, L, n, (.40, .22, .17), (.47, .31, .25)), cmix(N, L, n, (.36, .115, .085), (.46, .19, .14)))), p.inputs['Base Color'])   # leaves the ball in the colour of the white, then turns pink
    p.inputs['Subsurface Weight'].default_value = .4; p.inputs['Subsurface Radius'].default_value = (1, .4, .3); p.inputs['Subsurface Scale'].default_value = .0012; p.inputs['Roughness'].default_value = .3; p.inputs['Coat Weight'].default_value = 1; p.inputs['Coat Roughness'].default_value = .06; p.inputs['Coat IOR'].default_value = 1.34
    A = math.radians(a1); th = np.radians(np.linspace(a0, a2, 22)); P = []
    for t in th:
        if t <= A: k = .993 + .007 * (math.degrees(t) - a0) / (a1 - a0); P.append((k * math.cos(t), k * math.sin(t)))
        else: q = t - A; P.append((math.cos(A) - q * math.sin(A), math.sin(A) + q * math.cos(A)))   # straight on along the tangent
    for q, S_ in ((1, 'L'), (-1, 'R')):
        c, R = s.eye3[q]; V, F = lathe(R, P, 96, True); o = s.add('eyecorner' + S_, [Vector(v) + c for v in V], F, m, 'head'); A_ = np.array(V, 'f') / R; o.data.attributes.new('el', 'FLOAT_VECTOR', 'POINT').data.foreach_set('vector', A_.ravel()); o.data.attributes.new('ns', 'FLOAT', 'POINT').data.foreach_set('value', (A_[:, 0] * -q).astype('f').ravel()); o.data.attributes.new('th', 'FLOAT', 'POINT').data.foreach_set('value', np.repeat(th.astype('f'), 96)); s.eyeb.append(o)
SPLIT.update(rlashu=(1, .00001, .000060, 12, .00004), rlashd=(1, .00001, .00003, 10, .00003))
def lashes(s, nu=270, nd=80, seed=21, long=1.0):   # grown from the lid edge itself: gathered in small uneven groups, longest toward the outside
    s.eyelashes.hide_render = True; rg = np.random.default_rng(seed); out = []; A = getattr(s, 'ap', None) or aperture(s); m = kit(s)['hairm']
    for nm, n, up in (('rlashu', nu, 1), ('rlashd', nd, 0)):
        P = []
        for q in (-1, 1):
            a = A[q]; x0, x1 = a[0, 0], a[-1, 0]; k = 0
            while k < n:
                uc = rg.beta(1.15, 1.0) * .97 + .02
                for _ in range(rg.integers(1, 5)):
                    k += 1; u = float(np.clip(uc + rg.normal(0, .012), .02, .995)); x = x0 + (x1 - x0) * u; z = np.interp(x * q, a[:, 0] * q, a[:, 2 if up else 1]) + (.00035 if up else -.00045); hh = s.fine.ray_cast(Vector((x, s.eye3[q][0].y - .12, z)), Vector((0, 1, 0)), .3)
                    if hh[0] is None: continue
                    fan = (uc - .38) * 1.25 + rg.normal(0, .06); l = ((.0058 + .0036 * math.sin(math.pi * min(1, u * .72 + .16))) if up else (.0030 + .0016 * u)) * rg.uniform(.72, 1.08) * long; d0 = Vector((q * fan * .5, -1, -.28 if up else -.30)).normalized(); d1 = Vector((q * fan * 1.0, -.55, 1.25 if up else -.95)).normalized(); p = hh[0] + Vector((0, .0002, 0)); L_ = [p.copy()]
                    for j in range(1, 8): p = p + d0.lerp(d1, (j / 7) ** 1.15).normalized() * (l / 7); L_.append(p.copy())
                    P.append(L_)
        o = s.strands(nm, P, .00003, m); s.facial.append(o); out.append(o)
    return out
def ride(s, o, names, k=4):   # lashes sit on the lid: each one turns round the eyeball with its own root, so a closed eye has lashes that point forward and down, not up
    kb = s.b.data.shape_keys.key_blocks; n = len(s.b.data.vertices); base = np.zeros(n * 3, 'f'); kb[0].data.foreach_get('co', base); co = np.array([v.co[:] for v in o.data.vertices]); ln = LENS[o.name][0]; at = np.cumsum([0] + [5 * x for x in ln[:-1]]); root = np.array([co[a:a + 5].mean(0) for a in at])
    near = [s.kd.find_n(Vector(r), k) for r in root]; idx = np.array([[q[1] for q in r] for r in near]); w = np.array([[1 / (q[2] + 1e-4) for q in r] for r in near]); w /= w.sum(1, keepdims=True); own = np.repeat(np.arange(len(ln)), [5 * x for x in ln]); C = np.array([s.eye3[1 if r[0] > 0 else -1][0][:] for r in root])
    if not o.data.shape_keys: o.shape_key_add(name='Basis')
    for nm in names:
        a = np.zeros(n * 3, 'f'); kb[nm].data.foreach_get('co', a); d = ((a - base).reshape(-1, 3)[idx] * w[..., None]).sum(1); u, v = root - C, root + d - C; g = np.arctan2(v[:, 2], v[:, 1]) - np.arctan2(u[:, 2], u[:, 1]); g = (g + math.pi) % math.tau - math.pi   # how far the lid slid round the ball
        turn = lambda P, g: np.stack([P[:, 0], P[:, 1] * np.cos(g) - P[:, 2] * np.sin(g), P[:, 1] * np.sin(g) + P[:, 2] * np.cos(g)], 1); rest = v - turn(u, g); q = o.shape_key_add(name=nm); q.data.foreach_set('co', (turn(co - C[own], g[own]) + C[own] + rest[own]).astype('f').ravel()); q.value = 0
def gaze(s, P, kappa=3.5, tell=True):   # both eyes turn until they look at the world point P; real eyes point a few degrees outward of where they look, or they seem crossed
    bpy.context.view_layer.update(); mw = s.rig.matrix_world
    for q, S_ in ((1, 'L'), (-1, 'R')):
        pb = s.rig.pose.bones['eye.' + S_]; M = pb.matrix @ s.rig.data.bones['eye.' + S_].matrix_local.inverted(); c = M @ s.eye3[q][0]; d = (mw.inverted() @ Vector(P) - c).normalized(); f = (M.to_3x3() @ Vector((0, -1, 0))).normalized(); d = Matrix.Rotation(math.radians(kappa * q), 3, 'Z') @ d; R_ = f.rotation_difference(d).to_matrix().to_4x4(); tell and print('eye', S_, 'turned %.1f deg' % math.degrees(f.angle(d))); pb.matrix = Matrix.Translation(c) @ R_ @ Matrix.Translation(-c) @ pb.matrix
    bpy.context.view_layer.update()
