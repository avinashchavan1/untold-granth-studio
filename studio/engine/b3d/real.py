"""REALISTIC finish for the 3D figures (owner, Dec 22 2026: "make real looking 3d models"): photo skin with pores and light under the surface,
wet eyes with a photo iris, hair as tens of thousands of true strands, stubble hair by hair, real studio light. No ink, no paint filter.
Assets (all CC0): MakeHuman community skins02 (normal maps), Poly Haven studio HDRIs, in $B3D_HOME/real (setup.sh)."""
from outfit import *
import wear
RD = os.path.join(HOME, 'real'); LENS = Body.__dict__.get('_lens') or {}; Body._lens = LENS
_strands = Body.__dict__.get('_st0') or Body.strands; Body._st0 = _strands
def strands(s, name, paths, r, m, bone='head'): o = _strands(s, name, paths, r, m, bone); LENS[o.name] = ([len(p) for p in paths], r); return o
Body.strands = strands
def nodes(m): nt = m.node_tree; return nt, nt.nodes.new, nt.links.new
def sock(o): return '%s|%d' % (o.node.name, list(o.node.outputs).index(o))   # a socket's address, kept on the material
def img(path, data=False, size=None): i = bpy.data.images.load(path, check_existing=True); i.colorspace_settings.name = 'Non-Color' if data else 'sRGB'; return i
def math_(N, L, op, a, b=None, c=None, clamp=False):
    n = N('ShaderNodeMath'); n.operation = op; n.use_clamp = clamp
    for i, v in enumerate((a, b, c)):
        if v is None: continue
        if isinstance(v, (int, float)): n.inputs[i].default_value = v
        else: L(v, n.inputs[i])
    return n.outputs[0]
def skin(s, tex='young_asian_male/*diffuse*.png', tone='#86624c', keep=0.9, oil=0.35, nrm='skin_male_african_middleage_NRM.png', body=0.7, red=0.38, lipc=(.84, .55, .57)):
    """tone = the face's average colour; the photo's own variation is kept at `keep`; pores and lines are built in millimetres on the resting body, so they stay put when it moves"""
    s.skincfg = {k: v for k, v in locals().items() if k != 's'}
    me = s.b.data; at = me.attributes.new('rp', 'FLOAT_VECTOR', 'POINT'); at.data.foreach_set('vector', [c for v in s.co for c in v]); lips = s.gi['lips']; ez = s.j('l-eye'); a = me.attributes.new('oil', 'FLOAT', 'POINT'); bl = me.attributes.new('blush', 'FLOAT', 'POINT')
    nose = min((s.co[i] for i in s.bidx if abs(s.co[i].x) < 0.004 and ez.z - 0.06 < s.co[i].z < ez.z), key=lambda p: p.y); lp = me.attributes.new('lip', 'FLOAT', 'POINT'); hd = me.attributes.new('hd', 'FLOAT', 'POINT')
    for i, p in enumerate(s.co):
        f = max(math.exp(-((p - nose).length / 0.022) ** 2), 0.8 * math.exp(-((p.x / 0.03) ** 2 + ((p.z - ez.z - 0.04) / 0.022) ** 2)) if p.y < ez.y else 0); a.data[i].value = f
        ck = Vector((math.copysign(0.047, p.x), nose.y + 0.045, nose.z - 0.004)); er = max(0, min(1, (abs(p.x) - 0.072) / 0.01)) * (abs(p.z - ez.z + 0.015) < 0.04) * (p.y > -0.06); bl.data[i].value = min(1, 0.9 * math.exp(-((p - nose).length / 0.017) ** 2) + 0.7 * math.exp(-((p - ck).length / 0.026) ** 2) + 0.8 * er); lp.data[i].value = float(s.W[i].get(lips, 0) > 0.5); hd.data[i].value = min(1, max(0, (p.z - ez.z + 0.17) / 0.05))
    f = glob.glob(os.path.join(DATA, 'skins', tex))[0]; im = img(f); px = np.empty(im.size[0] * im.size[1] * 4, 'f'); im.pixels.foreach_get(px); q = px.reshape(im.size[1], im.size[0], 4)[..., :3]; W_ = im.size[0]; fc = q[int(W_ * .38):int(W_ * .62), int(W_ * .86):int(W_ * .97)].reshape(-1, 3); fc = np.where(fc <= 0.04045, fc / 12.92, ((fc + 0.055) / 1.055) ** 2.4); mean = np.median(fc, 0)
    m = bpy.data.materials.new('realskin'); m.use_nodes = True; nt, N, L = nodes(m); p = nt.nodes['Principled BSDF']; A = lambda n, o='Fac': (lambda z: (setattr(z, 'attribute_name', n), z.outputs[o])[1])(N('ShaderNodeAttribute')); V = A('rp', 'Vector')
    t = N('ShaderNodeTexImage'); t.image = im; t.interpolation = 'Cubic'; d = N('ShaderNodeVectorMath'); d.operation = 'DIVIDE'; d.inputs[1].default_value = tuple(float(x) for x in mean); L(t.outputs[0], d.inputs[0]); sp = N('ShaderNodeSeparateXYZ'); L(d.outputs[0], sp.inputs[0]); cb = N('ShaderNodeCombineXYZ'); c = srgb(tone); [L(math_(N, L, 'MULTIPLY', math_(N, L, 'POWER', sp.outputs[i], keep), c[i]), cb.inputs[i]) for i in range(3)]
    def noise(sc, det=3, ro=0.55): n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = sc; n.inputs['Detail'].default_value = det; n.inputs['Roughness'].default_value = ro; L(V, n.inputs['Vector']); return n.outputs[0]
    def mix(f, a_, b_, mode='MIX'):
        x = N('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = mode; x.inputs[0].default_value = f if isinstance(f, float) else 0; L(f, x.inputs[0]) if not isinstance(f, float) else None
        for k, v in ((6, a_), (7, b_)):
            if isinstance(v, tuple): x.inputs[k].default_value = (*v, 1)
            else: L(v, x.inputs[k])
        return x.outputs[2]
    col = cb.outputs[0]; bz = math_(N, L, 'MULTIPLY', A('blush'), math_(N, L, 'MULTIPLY_ADD', noise(90), 0.8, 0.15)); col = mix(math_(N, L, 'MULTIPLY', bz, red), col, tuple(c[i] * (1.15, .70, .64)[i] for i in range(3)))   # blood near the surface: nose, cheeks, ears
    ml = math_(N, L, 'MULTIPLY', math_(N, L, 'SUBTRACT', noise(34, 5, .65), 0.5), 1.0); col = mix(math_(N, L, 'MULTIPLY', ml, 1.5, clamp=True), col, tuple(x * .66 for x in c)); fr = math_(N, L, 'MULTIPLY', math_(N, L, 'GREATER_THAN', noise(420, 2), 0.71), 0.22); col = mix(fr, col, tuple(x * .4 for x in c)); col = mix(math_(N, L, 'MULTIPLY', A('lip'), 0.6), col, tuple(c[i] * lipc[i] for i in range(3)))   # uneven pigment, tiny marks, lips
    col = mix(math_(N, L, 'MULTIPLY', A('stub'), 0.55), col, tuple(c[i] * (.42, .47, .55)[i] for i in range(3)))
    if 'cav' in me.attributes: cv = A('cav'); col = mix(math_(N, L, 'MULTIPLY', math_(N, L, 'MULTIPLY', cv, -1.0), .62, clamp=True), col, tuple(c[i] * (.50, .40, .36)[i] for i in range(3))); col = mix(math_(N, L, 'MULTIPLY', cv, .20, clamp=True), col, tuple(min(1, x * 1.35) for x in c))   # a trained body: hollows between the muscles warm and dark, ridges a little lighter
    L(col, p.inputs['Base Color'])
    p.inputs['Subsurface Weight'].default_value = 1.0; p.inputs['Subsurface Radius'].default_value = (1.0, 0.36, 0.2); p.inputs['Subsurface Scale'].default_value = 0.003; p.subsurface_method = 'RANDOM_WALK_SKIN'; p.inputs['Subsurface Anisotropy'].default_value = 0.8; p.inputs['IOR'].default_value = 1.4
    ro = math_(N, L, 'MULTIPLY_ADD', noise(700, 2), 0.22, 0.40); ro = math_(N, L, 'SUBTRACT', ro, math_(N, L, 'MULTIPLY', A('oil'), 0.12)); ro = math_(N, L, 'SUBTRACT', ro, math_(N, L, 'MULTIPLY', A('lip'), 0.05)); L(ro, p.inputs['Roughness']); p.inputs['Coat Weight'].default_value = 0.08; L(math_(N, L, 'MULTIPLY_ADD', A('oil'), oil, 0.05), p.inputs['Coat Weight']); p.inputs['Coat Roughness'].default_value = 0.32; p.inputs['Coat IOR'].default_value = 1.4
    def vor(sc, feat, k=0.0): n = N('ShaderNodeTexVoronoi'); n.feature = feat; n.inputs['Scale'].default_value = sc; L(V, n.inputs['Vector']); return n.outputs['Distance']
    h = math_(N, L, 'MULTIPLY', math_(N, L, 'SMOOTH_MAX', math_(N, L, 'SUBTRACT', 0.34, vor(820, 'F1')), 0, 0.15), -0.0006)   # pores ~1.2 mm apart
    h = math_(N, L, 'ADD', h, math_(N, L, 'MULTIPLY', math_(N, L, 'MINIMUM', vor(520, 'DISTANCE_TO_EDGE'), 0.18), 0.00032)); h = math_(N, L, 'ADD', h, math_(N, L, 'MULTIPLY', noise(260, 3), 0.0004)); h = math_(N, L, 'ADD', h, math_(N, L, 'MULTIPLY', noise(48, 3), 0.0009))   # the fine net of skin lines, small unevenness
    w = N('ShaderNodeTexWave'); w.bands_direction = 'X'; w.inputs['Scale'].default_value = 150; w.inputs['Distortion'].default_value = 3; w.inputs['Detail Scale'].default_value = 2; L(V, w.inputs['Vector']); h = math_(N, L, 'ADD', h, math_(N, L, 'MULTIPLY', math_(N, L, 'MULTIPLY', w.outputs[1], A('lip')), 0.00035))   # lip creases
    b = N('ShaderNodeBump'); b.inputs['Strength'].default_value = 1; b.inputs['Distance'].default_value = 1.0; L(h, b.inputs['Height'])
    if nrm and os.path.exists(os.path.join(RD, nrm)): ni = N('ShaderNodeTexImage'); ni.image = img(os.path.join(RD, nrm), True); nm = N('ShaderNodeNormalMap'); L(math_(N, L, 'MULTIPLY', math_(N, L, 'SUBTRACT', 1.0, A('hd')), body), nm.inputs['Strength']); L(ni.outputs[0], nm.inputs['Color']); L(nm.outputs[0], b.inputs['Normal'])
    L(b.outputs[0], p.inputs['Normal']); me.materials.clear(); me.materials.append(m); s.skinmat = m; s.sub.render_levels = 2; m['bk'] = {'col': sock(col), 'h': sock(h), 'ro': sock(ro), 'coat': sock(p.inputs['Coat Weight'].links[0].from_socket)}
def _nrm(s, at):   # 1 where the resting skin looks forward, 0 where it turns away
    acc = np.zeros((len(s.co), 3)); C_ = np.array([tuple(p) for p in s.co])
    for q in s.b.data.polygons:
        v = list(q.vertices); n = np.cross(C_[v[1]] - C_[v[0]], C_[v[2]] - C_[v[0]]); acc[v] += n / (np.linalg.norm(n) + 1e-12)
    n = acc / (np.linalg.norm(acc, axis=1, keepdims=True) + 1e-12); x = np.clip((-n[:, 1] - .42) / .34, 0, 1); at.data.foreach_set('value', (x * x * (3 - 2 * x)).astype('f'))
DX, DZ0, DZ1, DPX = .1, -.15, .12, 9000   # the face detail map: metres left/right of the middle, below/above the eyes, pixels per metre
def detail(s, seed=1, age=.6, shade=1.0):
    """what makes a face lived-in, drawn in real millimetres on the front of the head and never the same left and right:
    height (folds, lines, pores) in the red channel, darker pigment in green, wetness in blue"""
    import cv2; rg = np.random.default_rng(seed); W_, H_ = int(2 * DX * DPX), int((DZ1 - DZ0) * DPX); ez = s.j('l-eye').z; hgt = np.zeros((H_, W_), 'f'); pig = np.zeros((H_, W_), 'f'); px = lambda x, z: (int((x + DX) * DPX), int((z - ez - DZ0) * DPX)); mm = DPX / 1000
    lips = s.group('lips'); mc = max(p.x for p in lips); mz = sum(p.z for p in lips if p.x > mc - .004) / max(1, len([1 for p in lips if p.x > mc - .004])); lt, lb = max(p.z for p in lips), min(p.z for p in lips); el = s.group('helper-l-eye'); e0, e1 = min(p.x for p in el), max(p.x for p in el); nose = min((s.co[i] for i in s.bidx if abs(s.co[i].x) < .004 and ez - .06 < s.co[i].z < ez), key=lambda p: p.y)
    def line(pts, wide, deep, soft=1.0, fade=True):   # a fold: sharp in its bed, a soft swelling beside it
        nonlocal hgt
        P = smooth(np.array(pts, 'f'), 40); a = np.zeros_like(hgt)
        for i in range(39): f = math.sin(math.pi * min(1, (i + 1) / 39 * .92 + .04)) ** .7 if fade else 1; cv2.line(a, px(*P[i]), px(*P[i + 1]), float(f), max(1, int(wide * mm)), cv2.LINE_AA)
        hgt -= cv2.GaussianBlur(a, (0, 0), wide * mm * .55 * soft) * deep; hgt += cv2.GaussianBlur(a, (0, 0), wide * mm * 2.2) * deep * .55
    ap = getattr(s, 'ap', None); mid = ap[1][len(ap[1]) // 2] if ap else None; up, dn_ = (mid[2] - ez - .0045, ez - mid[1] - .0045) if ap else (0, 0); e0, e1 = (ap[1][0, 0], ap[1][-1, 0]) if ap else (e0, e1); true = 'sculpt' in s.b.data.shape_keys.key_blocks   # how much taller the eye opens than the plain one
    for q in (-1, 1):
        k = 1 + .16 * q * rg.uniform(.5, 1); j = lambda v=.0007: rg.normal(0, v)
        line([(q * .0175, nose.z + .006), (q * .024, nose.z - .006 + j()), (q * (mc + .0065), mz + .012 + j()), (q * (mc + .0085), mz - .001)], 1.7, .75 * age * k)   # smile fold
        line([(q * (e0 + .002), ez - .0105 - dn_), (q * (e0 + e1) / 2, ez - .0165 - dn_ + j()), (q * (e1 - .001), ez - .0125 - dn_)], 1.3, .42 * age * k); line([(q * (e0 + .001), ez - .0145 - dn_), (q * (e0 + .013), ez - .0225 - dn_ + j()), (q * (e0 + .023), ez - .0255 - dn_)], 1.4, .34 * age * k)   # under the eye
        if not true: line([(q * (e0 + .003), ez + .0078), (q * (e0 + e1) / 2, ez + .0118 + j()), (q * (e1 + .002), ez + .0066)], .8, .55 * k)   # upper lid crease
        for i in range(5): a = math.radians(-26 + 15 * i + rg.normal(0, 4)); l = rg.uniform(.007, .014); line([(q * (e1 + .004), ez + .001 + .0021 * (i - 2)), (q * (e1 + .004 + l * .5 * math.cos(a)), ez + .0021 * (i - 2) + l * .5 * math.sin(a) + j(.0004)), (q * (e1 + .004 + l * math.cos(a)), ez + .0021 * (i - 2) + l * math.sin(a))], .5, .17 * age)
        line([(q * (.0042 + j(.0006)), ez + .014), (q * (.0055 + j(.0006)), ez + .021), (q * .0052, ez + .029)], .9, .22 * age * k); line([(q * (mc + .002), mz - .001), (q * (mc + .0045), mz - .0055), (q * (mc + .005), mz - .011)], 1.2, .32 * age * k)   # between the brows, mouth corner
        c = px(q * (e0 + e1) / 2, ez - .013 - dn_); m_ = np.zeros_like(pig); cv2.ellipse(m_, c, (int(17 * mm), int(7.5 * mm)), 0, 0, 360, 1., -1); pig += cv2.GaussianBlur(m_, (0, 0), 4 * mm) * .62 * shade; m_ *= 0; cv2.ellipse(m_, px(q * (e0 + e1) / 2, ez + .009 + up), (int(17 * mm), int(6 * mm)), 0, 0, 360, 1., -1); pig += cv2.GaussianBlur(m_, (0, 0), 3 * mm) * .55 * shade; m_ *= 0; cv2.circle(m_, px(q * .0145, nose.z - .001), int(5 * mm), 1., -1); pig += cv2.GaussianBlur(m_, (0, 0), 3 * mm) * .25
    for i in range(4): z = ez + .040 + .0085 * i; x0 = -.034 + rg.normal(0, .005); x1 = .034 + rg.normal(0, .005); line([(x0 + (x1 - x0) * u, z + .0022 * math.sin(3 * u * math.pi + i) + rg.normal(0, .0006)) for u in np.linspace(0, 1, 7)], .9, .19 * age * rg.uniform(.7, 1.2))
    m_ = np.zeros_like(pig); cv2.ellipse(m_, px(0, (lt + lb) / 2), (int((mc + .010) * 1000 * mm), int(18 * mm)), 0, 0, 360, 1., -1); pig += cv2.GaussianBlur(m_, (0, 0), 7 * mm) * .34; line([(-.014, lb - .0075), (0, lb - .0095), (.013, lb - .0078)], 3, .5)
    # pores: each one a small slanted pit, bigger on nose and inner cheeks, finer on the forehead
    yy, xx = np.mgrid[0:H_, 0:W_].astype('f'); X = xx / DPX - DX; Z = yy / DPX + DZ0; dn = np.exp(-(X / .019) ** 2 - ((Z - (nose.z - ez)) / .02) ** 2); ck = np.exp(-((np.abs(X) - .03) / .017) ** 2 - ((Z - (nose.z - ez) - .004) / .021) ** 2); size = .45 + .75 * dn + .65 * ck + .2 * np.exp(-((Z - .045) / .02) ** 2); po = np.zeros_like(hgt); n = 42000; ax, az = rg.uniform(-DX, DX, n), rg.uniform(DZ0, DZ1, n)
    for a, b in zip(ax, az):
        c = px(a, b + ez); 
        if not (0 <= c[0] < W_ and 0 <= c[1] < H_): continue
        z_ = float(size[c[1], c[0]]) * rg.uniform(.5, 1.3); cv2.ellipse(po, c, (max(1, int(.24 * mm * z_ + .5)), max(1, int(.17 * mm * z_ + .5))), float(rg.uniform(-25, 25) + (60 if a > 0 else -60)), 0, 360, z_, -1, cv2.LINE_AA)
    hgt -= cv2.GaussianBlur(po, (0, 0), .09 * mm) * .105; g = lambda sg: (lambda n_: n_ / (n_.std() + 1e-6))(cv2.GaussianBlur(rg.normal(0, 1, hgt.shape).astype('f'), (0, 0), sg * mm)); hgt += g(.16) * .018 + g(.5) * .018 + g(2.2) * .028; pig += np.clip(g(3.5) * .09, -.15, .3) + np.clip(g(.8) * .035, -.1, .1) + cv2.GaussianBlur(po, (0, 0), .12 * mm) * .10
    for i in range(26): x, z, rr = rg.uniform(-.07, .07), rg.uniform(-.09, .08), rg.gamma(2, .16); cv2.circle(pig, px(x, z + ez), max(1, int(rr * mm)), float(rg.uniform(.15, .5)), -1, cv2.LINE_AA)
    for x, z, rr in ((.041, -.031, .85), (-.022, -.071, .6)) if seed == 1 else [(rg.uniform(.02, .055) * rg.choice((-1, 1)), rg.uniform(-.06, .05), rg.uniform(.45, .8))] if seed % 2 else []: cv2.circle(pig, px(x, z + ez), int(rr * mm), 1.6, -1, cv2.LINE_AA); cv2.circle(hgt, px(x, z + ez), int(rr * mm), .3, -1, cv2.LINE_AA)   # two small moles
    ed_ = lambda n, k: np.clip(np.minimum(np.arange(n), np.arange(n)[::-1]) / k, 0, 1); win = (lambda a, b: (a * a * (3 - 2 * a))[:, None] * (b * b * (3 - 2 * b))[None])(ed_(H_, 22 * mm), ed_(W_, 14 * mm)).astype('f')
    im = bpy.data.images.new('detail', W_, H_, float_buffer=True, is_data=True); A = np.ones((H_, W_, 4), 'f'); A[..., 0] = hgt; A[..., 1] = pig; A[..., 3] = win; im.alpha_mode = 'CHANNEL_PACKED'; im.pixels.foreach_set(A.ravel()); im.update(); im.pack()
    nt, N, L = nodes(s.skinmat); p = nt.nodes['Principled BSDF']; a = N('ShaderNodeAttribute'); a.attribute_name = 'rp'; x = N('ShaderNodeSeparateXYZ'); L(a.outputs['Vector'], x.inputs[0]); cb = N('ShaderNodeCombineXYZ'); L(math_(N, L, 'MULTIPLY_ADD', x.outputs[0], 1 / (2 * DX), .5), cb.inputs[0]); L(math_(N, L, 'DIVIDE', math_(N, L, 'SUBTRACT', x.outputs[2], ez + DZ0), DZ1 - DZ0), cb.inputs[1]); t = N('ShaderNodeTexImage'); t.image = im; t.interpolation = 'Cubic'; t.extension = 'CLIP'; L(cb.outputs[0], t.inputs[0]); sp = N('ShaderNodeSeparateColor'); L(t.outputs[0], sp.inputs[0]); fm = math_(N, L, 'MULTIPLY', math_(N, L, 'DIVIDE', math_(N, L, 'SUBTRACT', -.022, x.outputs[1]), .03, clamp=True), t.outputs[1]); nf = s.b.data.attributes.new('nf', 'FLOAT', 'POINT'); _nrm(s, nf); fa = N('ShaderNodeAttribute'); fa.attribute_name = 'nf'; fm = math_(N, L, 'MULTIPLY', fm, fa.outputs['Fac'])   # only the front of the head, and only where the skin faces forward (the map would smear on the sides of the nose)
    b = [z for z in nt.nodes if z.type == 'BUMP'][0]; old = b.inputs['Height'].links[0].from_socket; L(math_(N, L, 'ADD', math_(N, L, 'MULTIPLY', old, math_(N, L, 'SUBTRACT', 1.0, math_(N, L, 'MULTIPLY', fm, .6))), math_(N, L, 'MULTIPLY', math_(N, L, 'MULTIPLY', sp.outputs[0], fm), .0009)), b.inputs['Height'])
    old = p.inputs['Base Color'].links[0].from_socket; m = N('ShaderNodeMix'); m.data_type = 'RGBA'; m.blend_type = 'MULTIPLY'; L(math_(N, L, 'MULTIPLY', math_(N, L, 'MULTIPLY', sp.outputs[1], fm), .95, clamp=True), m.inputs[0]); L(old, m.inputs[6]); m.inputs[7].default_value = (.44, .34, .30, 1); L(m.outputs[2], p.inputs['Base Color'])
def temple(s, n=1500):   # hair in front of the ears, thinning into the stubble; and wisps along the hairline
    rg = np.random.default_rng(12); er = [p for p in s.group('ears') if p.x > 0]; ey = min(p.y for p in er); et = max(p.z for p in er); P = []
    for q in (-1, 1):
        for i in range(n // 2):
            u = rg.random() ** 1.25; z0 = et + .030 - .066 * u; wide = np.interp(u, (0, .35, .7, 1), (.034, .021, .014, .009)); y0 = ey + .003 - wide * rg.beta(1, 1.25); l = rg.uniform(.006, .012) * (1 - .45 * u); a0 = math.radians(np.interp(u, (0, .4, 1), (25, -40, -78)) + rg.normal(0, 14)); L_ = []
            for k in range(6): a = k / 5; h, nn = s.cast((q * .3, y0 + math.cos(a0) * l * a, z0 + math.sin(a0) * l * a), (-q, 0, 0), .0001 + .0016 * rg.uniform(.6, 1.2) * math.sin(a * 2.2)); L_.append(h if h else (L_[-1] if L_ else None))
            if None not in L_: P.append(L_)
    s.strands('rtemple', P, .000045, kit(s)['hairm'])
def wet(s):   # the thin line of tears on the lower lid that catches the light
    m = mat('tear', '#ffffff', .02); p = m.node_tree.nodes['Principled BSDF']; p.inputs['Transmission Weight'].default_value = 1; p.inputs['IOR'].default_value = 1.33; P = []
    for sd in 'lr':
        e = sorted(s.group('helper-%s-eyelashes-1' % sd), key=lambda v: abs(v.x)); x0, x1 = abs(e[0].x), abs(e[-1].x); L_ = []
        for i in range(12):
            b = [v for v in e if abs(abs(v.x) - (x0 + (x1 - x0) * i / 11)) < (x1 - x0) / 13]
            if b: L_.append(max(b, key=lambda v: v.y) + Vector((0, .0004, .0002)))
        if len(L_) > 3: P.append(L_)
    if P: s.tear = s.strands('tear', P, .00035, m); s.facial.append(s.tear)
def eyes(s, iris='#2a130a', rim='#0c0604', light_='#5e3418', white='#ab9c8f'):
    """iris with fibres, dark limbal ring, soft edge; warm white with fine veins to the corners; a clear wet layer on top"""
    o = s.eyes; me = o.data; at = me.attributes.new('ed', 'FLOAT_VECTOR', 'POINT')
    for i, v in enumerate(me.vertices): c = s.eyec[1 if v.co.x > 0 else -1]; dx, dz = (v.co.x - c.x) / s.eyer, (v.co.z - c.z) / s.eyer; at.data[i].vector = (dx, dz, 0.0 if v.co.y < c.y else 1.0)
    m = bpy.data.materials.new('realeye'); m.use_nodes = True; nt, N, L = nodes(m); p = nt.nodes['Principled BSDF']; a = N('ShaderNodeAttribute'); a.attribute_name = 'ed'; sx = N('ShaderNodeSeparateXYZ'); L(a.outputs['Vector'], sx.inputs[0]); X, Y = sx.outputs[0], sx.outputs[1]; r = math_(N, L, 'SQRT', math_(N, L, 'ADD', math_(N, L, 'MULTIPLY', X, X), math_(N, L, 'MULTIPLY', Y, Y))); r = math_(N, L, 'ADD', r, sx.outputs[2]); an = math_(N, L, 'ARCTAN2', Y, X)
    cb = N('ShaderNodeCombineXYZ'); L(math_(N, L, 'MULTIPLY', math_(N, L, 'COSINE', an), 9), cb.inputs[0]); L(math_(N, L, 'MULTIPLY', math_(N, L, 'SINE', an), 9), cb.inputs[1]); L(math_(N, L, 'MULTIPLY', r, 5), cb.inputs[2]); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.6; n.inputs['Detail'].default_value = 4; L(cb.outputs[0], n.inputs['Vector'])
    def ramp(f, *st):
        q = N('ShaderNodeValToRGB'); e = q.color_ramp.elements; e[0].position, e[1].position = st[0][0], st[-1][0]; e[0].color, e[1].color = (*st[0][1], 1), (*st[-1][1], 1)
        for ps, c in st[1:-1]: z = e.new(ps); z.color = (*c, 1)
        L(f, q.inputs[0]); return q.outputs[0]
    def mix(f, a_, b_): x = N('ShaderNodeMix'); x.data_type = 'RGBA'; L(f, x.inputs[0]); L(a_, x.inputs[6]); L(b_, x.inputs[7]); return x.outputs[2]
    fib = ramp(n.outputs[0], (.35, srgb(iris)), (.68, srgb(light_))); k = (0.002, .0015, .001); g = lambda v: (v, v, v); inner = ramp(r, (0, g(0)), (.150, g(0)), (.175, g(1)), (1, g(1))); limb = ramp(r, (0, g(0)), (.33, g(0)), (.43, g(1)), (1, g(1))); out = ramp(r, (0, g(0)), (.425, g(0)), (.475, g(1)), (1, g(1)))
    v = N('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = 7; n2 = N('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 5; L(a.outputs['Vector'], n2.inputs['Vector']); ad = N('ShaderNodeVectorMath'); ad.operation = 'ADD'; L(a.outputs['Vector'], ad.inputs[0]); L(n2.outputs[1], ad.inputs[1]); L(ad.outputs[0], v.inputs['Vector']); vein = math_(N, L, 'MULTIPLY', ramp(v.outputs[0], (0, g(1)), (.035, g(0)), (1, g(0))), math_(N, L, 'MULTIPLY_ADD', r, 1.3, -.5, clamp=True))
    rgb = lambda c: (lambda z: (setattr(z.outputs[0], 'default_value', (*c, 1)), z.outputs[0])[1])(N('ShaderNodeRGB')); wh = mix(vein, ramp(r, (0, srgb(white)), (.55, srgb(white)), (.95, srgb('#c09a8a')), (1, srgb('#b07a6a'))), rgb(srgb('#a8453a')))
    c = mix(limb, fib, rgb(srgb(rim))); c = mix(inner, rgb(k), c); c = mix(out, c, wh); sh = N('ShaderNodeMix'); sh.data_type = 'RGBA'; sh.blend_type = 'MULTIPLY'; sh.inputs[0].default_value = 1; L(c, sh.inputs[6]); L(ramp(math_(N, L, 'MULTIPLY_ADD', Y, .5, .5), (.44, (1, 1, 1)), (.60, (.66, .60, .57)), (.74, (.30, .25, .23))), sh.inputs[7]); L(sh.outputs[2], p.inputs['Base Color']); p.inputs['Subsurface Weight'].default_value = .15; p.inputs['Subsurface Scale'].default_value = .0015; p.inputs['Roughness'].default_value = .4; p.inputs['Coat Weight'].default_value = 1; p.inputs['Coat Roughness'].default_value = .015; p.inputs['Coat IOR'].default_value = 1.38; me.materials.clear(); me.materials.append(m)
def brows(s, thick=1.12, n=900):   # single hairs: up and out at the nose end, along the bone, down at the tail; sparse at the edges
    eye = s.j('l-eye'); el = s.group('helper-l-eye'); x0, x1 = min(p.x for p in el) - .005, max(p.x for p in el) + .011; rg = np.random.default_rng(9); P = []
    for q in (-1, 1):
        for i in range(int(n * thick)):
            u = rg.beta(1.05, 1.15); arch = .0108 + .0068 * math.sin(min(1, u / .66) * math.pi / 2) - .0052 * max(0, u - .62) / .38; th = .0052 * thick * min(1, .55 + u * 2) * (1 - .68 * u); v = float(np.clip(rg.normal(0, .62), -1.7, 1.7)); x = x0 + (x1 - x0) * u; z = eye.z + arch + v * th; dirn = math.radians(np.interp(u, (0, .12, .35, .7, 1), (66, 44, 18, -2, -17)) - 16 * v + rg.normal(0, 7)); l = rg.uniform(.0055, .0095) * (1 - .3 * u); L_ = []
            for k in range(6): a = k / 5; h, nn = s.cast((q * (x + math.cos(dirn) * l * a), -.6, z + (math.sin(dirn) - .25 * a) * l * a), (0, 1, 0), .0001 + .0011 * math.sin(a * 2.2)); L_.append(h if h else (L_[-1] if L_ else Vector((q * x, -.1, z))))
            P.append(L_)
    s.rbrow = s.strands('rbrow', P, .00004, kit(s)['hairm']); s.facial.append(s.rbrow)
def moustache_real(s, n=1050, long=1.0, up=1.0):   # grows from the whole upper lip, combed outward, a little lift at the ends
    lips = s.group('lips'); lt = max(p.z for p in lips); rg = np.random.default_rng(4); P = []
    for q in (-1, 1):
        for i in range(n):
            u = rg.beta(1.0, 1.35); x = .0003 + .0265 * u; top = (.0060 + .0032 * min(1, u * 5)) * (1 - .62 * u); z = lt - .0012 + top * rg.beta(1.1, 1.5) - .0062 * u ** 1.6; l = (.0065 + .0095 * u * long) * rg.uniform(.55, 1.15); ang = math.radians(-74 + 52 * min(1, u * 1.8) + rg.normal(0, 17)); lift = rg.random(); L_ = []
            for k in range(8): a = k / 7; h, nn = s.cast((q * (x + math.cos(ang) * l * a), -.6, z + math.sin(ang) * l * a + .0042 * up * a * a * max(0, u - .45) * 1.8), (0, 1, 0), .0001 + .0021 * (.2 + .8 * lift) * math.sin(math.pi * min(.92, .1 + a * .7))); L_.append(h if h else (L_[-1] if L_ else Vector((q * x, -.1, z))))
            P.append(L_)
    s.stache = s.strands('rstache', P, .00005, kit(s)['hairm']); s.facial.append(s.stache)
def hairmat(col=0.97, red=0.18, ro=0.3, salt=0.0):   # salt = share of white strands among the dark ones (real grey hair; one middling melanin value looks blond)
    m = bpy.data.materials.new('realhair'); m.use_nodes = True; nt, N, L = nodes(m); nt.nodes.clear(); h = N('ShaderNodeBsdfHairPrincipled'); h.parametrization = 'MELANIN'; h.inputs['Melanin'].default_value = col; h.inputs['Melanin Redness'].default_value = red; h.inputs['Roughness'].default_value = ro; h.inputs['Radial Roughness'].default_value = .35; h.inputs['Random Color'].default_value = .10; h.inputs['Random Roughness'].default_value = .05; h.inputs['Coat'].default_value = 0; L(h.outputs[0], N('ShaderNodeOutputMaterial').inputs[0])
    if salt: r = N('ShaderNodeHairInfo'); g = math_(N, L, 'GREATER_THAN', r.outputs['Random'], salt); L(math_(N, L, 'MULTIPLY_ADD', g, col - .03, .03), h.inputs['Melanin'])
    return m
ROOTFINE = set()   # names of hair whose roots start hair-thin (a bare forehead: no blunt fringe)
def curves(name, P, rad, m):   # P: list of (k,3) arrays -> true hair curves. The same bundle in a new pose keeps its object (lights stay linked, nothing piles up in memory)
    A, E = (P[0].astype('f'), P[1]) if isinstance(P, tuple) else (np.concatenate(P).astype('f'), [len(p) for p in P]); old = bpy.data.objects.get(name)
    if old and len(old.data.points) == len(A) and len(old.data.curves) == len(E): old.data.points.foreach_set('position', A.ravel()); old.data.update_tag(); old.hide_render = False; return old
    if old: od = old.data; bpy.data.objects.remove(old); od.users or bpy.data.hair_curves.remove(od)
    c = bpy.data.hair_curves.new(name); c.add_curves([int(k) for k in E]); c.points.foreach_set('position', A.ravel()); R = np.concatenate([rad * np.clip(1.15 - np.linspace(0, 1, k) ** 3, .15, 1) for k in E]).astype('f') * (np.concatenate([np.clip(.10 + np.linspace(0, 1, k) * 3.2, 0, 1) for k in E]).astype('f') if name in ROOTFINE else 1); (c.attributes.get('radius') or c.attributes.new('radius', 'FLOAT', 'POINT')).data.foreach_set('value', R); c.materials.append(m); o = bpy.data.objects.new(name, c); bpy.context.collection.objects.link(o); return o
def smooth(P, n):   # resample a path with a smooth curve
    k = len(P); t = np.linspace(0, k - 1, n); i = np.clip(t.astype(int), 0, k - 2); f = (t - i)[:, None]; Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); a, b, c, d = Q[i], Q[i + 1], Q[i + 2], Q[i + 3]; return 0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)
SPLIT = dict(locks=(110, 0.0125, 0.000055, 40, .0035), rtemple=(1, .0008, .000048, 9, .0004), rbrow=(1, .0001, .000048, 9, .0004), rstache=(1, .0002, .000046, 11, .0007), beard=(6, .002, .00005, 14, .001))   # strands per guide, bundle radius, hair radius, points, own waviness
def _draws(s, name, G, n, np_, rg):   # the random numbers of a bundle of hair are the same in every picture (one seed): drawn once, strand by strand in the old order, then kept
    D = s.__dict__.setdefault('_hairdraws', {}); K = (name, G, n, np_, str(rg.bit_generator.state['state']))
    if K not in D:
        A = np.empty((G * n, 7))
        for x in A: x[0] = rg.random() * math.tau; x[1] = math.sqrt(rg.random()); x[2:4] = rg.random(2) * math.tau; x[4] = rg.uniform(4, 11); x[5] = 3 if rg.random() < .06 else 1; x[6] = max(4, int(np_ * rg.uniform(.72, 1)))
        D[K] = (A.reshape(G, n, 7), rg.bit_generator.state)
    A, st = D[K]; rg.bit_generator.state = st; return A
def _smooth(P, n):   # smooth() for many paths of one length at once: (paths, points, 3)
    k = P.shape[1]; t = np.linspace(0, k - 1, n); i = np.clip(t.astype(int), 0, k - 2); f = (t - i)[:, None]; Q = np.concatenate([2 * P[:, :1] - P[:, 1:2], P, 2 * P[:, -1:] - P[:, -2:-1]], 1); a, b, c, d = Q[:, i], Q[:, i + 1], Q[:, i + 2], Q[:, i + 3]; return 0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)
def hairs(s, m, only=None):   # every ribbon of the drawn hair becomes a bundle of real strands, following the pose of this frame. Dec 27 2026: all strands at once (it took more than half of the time of a picture, strand by strand; hairs_slow() is the old way, same strands)
    dg = bpy.context.evaluated_depsgraph_get(); rg = np.random.default_rng(3)
    for o in s.parts:
        b = o.name.split('.')[0]
        if b not in SPLIT or o.name not in LENS: continue
        ln = np.array(LENS[o.name][0]); ev = o.evaluated_get(dg); me = ev.to_mesh(); V = np.empty(len(me.vertices) * 3, 'f'); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3); ev.to_mesh_clear(); mw = np.array(o.matrix_world); V = V @ mw[:3, :3].T + mw[:3, 3]; n, sp, rad, np_, wv = SPLIT[b]
        if len(V) != ln.sum() * 5: print('ring mismatch', o.name, len(V), ln.sum() * 5); continue
        G = len(ln); R = V.reshape(-1, 5, 3).mean(1); q = np.concatenate([[0], np.cumsum(ln)[:-1]]); C = np.empty((G, np_, 3))
        for k in np.unique(ln): g_ = np.nonzero(ln == k)[0]; C[g_] = _smooth(R[q[g_][:, None] + np.arange(k)], np_)
        T = np.gradient(C, axis=1); T /= np.linalg.norm(T, axis=2)[..., None] + 1e-9; U = np.cross(T, (0.3, 0.2, 0.93)); U /= np.linalg.norm(U, axis=2)[..., None] + 1e-9; W_ = np.cross(T, U); t = np.linspace(0, 1, np_); D = _draws(s, o.name, G, n, np_, rg)
        a, r0, f1, f2, fr, g3, e = (D[..., x][..., None] for x in range(7)); r = sp * r0 * ((0.75 + 0.5 * np.sin(math.pi * np.clip(t * .8 + .2, 0, 1))) * (1 - 0.55 * t ** 2)); g = t * g3; on = np.arange(np_) < e
        X = C[:, None] + U[:, None] * (r * np.cos(a) + wv * g * np.sin(fr * t + f1))[..., None] + W_[:, None] * (r * np.sin(a) + wv * g * np.sin(fr * .8 * t + f2))[..., None]
        if b == 'locks' and getattr(s, 'hidehair', None):   # where a lock goes under the collar
            for h in range(G):
                cut = s.hidehair(C[h])
                if cut is None: continue
                y = cut[0] < e[h, :, 0]; c_ = max(1, cut[0])
                if not y.any(): continue
                Y = X[h][y]
                if cut[1] is None: Y[:, c_:] = Y[:, c_ - 1:c_] + np.arange(1, np_ - c_ + 1)[:, None] * np.array([0, 0, -2e-6])
                else: b0 = max(1, c_ - 12); w_ = np.clip((np.arange(np_) - b0) / (c_ + 3 - b0), 0, 1); w_ = (w_ * w_ * (3 - 2 * w_))[:, None]; Y = Y * (1 - w_) + (cut[1] + (Y[:, c_ - 1:c_] - C[h, c_ - 1]) * .6 + np.arange(np_)[:, None] * np.array([0, 0, -2e-6])) * w_   # combed into the collar
                X[h][y] = Y
        curves('h_' + o.name, (X[on], e.astype(int).ravel()), rad, m); o.hide_render = True
def hairs_slow(s, m, only=None):   # every ribbon of the drawn hair becomes a bundle of real strands, following the pose of this frame
    dg = bpy.context.evaluated_depsgraph_get(); rg = np.random.default_rng(3)
    for o in s.parts:
        b = o.name.split('.')[0]
        if b not in SPLIT or o.name not in LENS: continue
        ln = LENS[o.name][0]; ev = o.evaluated_get(dg); me = ev.to_mesh(); V = np.empty(len(me.vertices) * 3, 'f'); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3); ev.to_mesh_clear(); mw = np.array(o.matrix_world); V = V @ mw[:3, :3].T + mw[:3, 3]; q = 0; n, sp, rad, np_, wv = SPLIT[b]; P = []
        if len(V) != sum(ln) * 5: print('ring mismatch', o.name, len(V), sum(ln) * 5); continue
        for k in ln:
            C = V[q:q + 5 * k].reshape(k, 5, 3).mean(1); q += 5 * k; C = smooth(C, np_); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9; U = np.cross(T, (0.3, 0.2, 0.93)); U /= np.linalg.norm(U, axis=1)[:, None] + 1e-9; W_ = np.cross(T, U); t = np.linspace(0, 1, np_); cut = s.hidehair(C) if b == 'locks' and getattr(s, 'hidehair', None) else None   # where this lock goes under the collar
            for _ in range(n):
                a = rg.random() * math.tau; r = sp * math.sqrt(rg.random()) * (0.75 + 0.5 * np.sin(math.pi * np.clip(t * .8 + .2, 0, 1))) * (1 - 0.55 * t ** 2); f1, f2 = rg.random(2) * math.tau; fr = rg.uniform(4, 11); g = t * (3 if rg.random() < .06 else 1); e = max(4, int(np_ * rg.uniform(.72, 1)))
                X = C + U * (r * math.cos(a) + wv * g * np.sin(fr * t + f1))[:, None] + W_ * (r * math.sin(a) + wv * g * np.sin(fr * .8 * t + f2))[:, None]; 
                if cut is not None and cut[0] < e:
                    c_ = max(1, cut[0])
                    if cut[1] is None: X[c_:] = X[c_ - 1] + np.arange(1, np_ - c_ + 1)[:, None] * np.array([0, 0, -2e-6])
                    else: b0 = max(1, c_ - 12); w_ = np.clip((np.arange(np_) - b0) / (c_ + 3 - b0), 0, 1); w_ = (w_ * w_ * (3 - 2 * w_))[:, None]; X = X * (1 - w_) + (cut[1] + (X[c_ - 1] - C[c_ - 1]) * .6 + np.arange(np_)[:, None] * np.array([0, 0, -2e-6])) * w_   # combed into the collar
                P.append(X[:e])
        curves('h_' + o.name, P, rad, m); o.hide_render = True
def scalp(s, m, n=None):   # hair combed back from the hairline into the crown, and stubble hair by hair; built on the resting head, parented to the head bone
    rg = np.random.default_rng(5); e = s.j('l-eye'); C = Vector((0, -0.045, e.z)); P = []; n = n or getattr(s, 'hln', 16000); HL = lambda t: np.interp(t, (0, 25, 50, 66, 78, 95, 115, 180), getattr(s, 'hl', (.066, .064, .052, .030, .004, .012, -.04, -.075)))   # s.hl = height of the hairline above the eye, from the brow round to the nape
    for _ in range(n):
        q = rg.choice((-1, 1)); t = rg.uniform(0, 180); z = HL(t) + rg.exponential(.012) if rg.random() < .5 else rg.uniform(HL(t), max(.085, HL(t) + .008)); L_ = []; ln = rg.uniform(.03, .06); lay = rg.random(); w = rg.random() * math.tau
        for k in range(9):
            a = k / 8; tt = math.radians(min(182, t + a * ln * 560)); zz = e.z + z + ln * a * (0.55 if t < 70 else -0.15) ; d = Vector((q * math.sin(tt), -math.cos(tt), 0)); h, nn = s.cast(Vector((0, C.y, zz)) + d * .3, -d, dist=.3)
            if h is None: break
            L_.append(tuple(h + nn * (0.0002 + (0.0022 + .004 * lay) * math.sin(min(1, a * 1.6) * math.pi / 2) + .0006 * math.sin(a * 6 + w))))
        if len(L_) > 4: P.append(np.array(L_))
    o1 = curves('scalp', P, .00005, m); P = []; st = s.b.data.attributes['stub'].data; fs = [p for p in s.b.data.polygons if all(s.isb[i] for i in p.vertices) and np.mean([st[i].value for i in p.vertices]) > .02]; ar = np.array([p.area * np.mean([st[i].value for i in p.vertices]) for p in fs]); mx = max(a.value for a in st) if len(fs) else 1
    for i in (rg.choice(len(fs), 15000, p=ar / ar.sum()) if len(fs) else ()):
        f = fs[i]; v = [s.co[j] for j in f.vertices]; a_, b_ = rg.random(2); w = ((1 - a_) * (1 - b_), a_ * (1 - b_), a_ * b_, (1 - a_) * b_); c = sum((a * float(b) for a, b in zip(v, w)), Vector()) if len(v) == 4 else sum(v, Vector()) / len(v); nn = (v[1] - v[0]).cross(v[2] - v[0]).normalized(); d = (nn * .55 + Vector((0, .15, -.8)) + Vector(rg.normal(0, .25, 3))).normalized(); l = rg.uniform(.0012, .0034); P.append(np.array([tuple(c + d * l * k / 3 - nn * .0001) for k in range(4)]))
    o2 = curves('stub', P, .00004, m) if P else None; hb = s.rig.pose.bones['head']; bpy.context.view_layer.update(); R0 = s.rig.data.bones['head'].matrix_local.copy(); s.stuck = [(x, R0) for x in (o1, o2) if x]
def shade(s, name, on, col=(.012, .008, .0065)):   # skin that lies in the dark of the hair (point attribute `name`). Added LAST in the colour chain: the skin's own colour is baked into pictures (bake3), so nothing before that can change any more
    K = s.__dict__.setdefault('shades', {})
    if name not in K:
        nt, N, L = nodes(s.skinmat); q = nt.nodes['Principled BSDF'].inputs['Base Color']; a = N('ShaderNodeAttribute'); a.attribute_name = name; f = math_(N, L, 'MULTIPLY', a.outputs['Fac'], 0.0); K[name] = f.node.inputs[1]
        x = N('ShaderNodeMix'); x.data_type = 'RGBA'; L(f, x.inputs[0]); L(q.links[0].from_socket, x.inputs[6]); x.inputs[7].default_value = (*col, 1); L(x.outputs[2], q)
    K[name].default_value = .97 if on else 0.0
def nape(s, on=True):   # seen from behind, the skin between the locks and the collar lies in the dark of the hair: no gap can open when the head leans
    if getattr(s, 'napeset', None) is None:
        if not on: return
        s.napeset = 1; at = s.b.data.attributes.new('napebed', 'FLOAT', 'POINT'); e, sh, ear = s.j('l-eye'), s.j('l-shoulder').z, s.gi['ears']; yc = -.045   # the middle of the neck, as in tophair
        for i in s.bidx:
            c = s.co[i]
            if c.z < sh - .06 or c.z > e.z + .05 or abs(c.x) > .11 or ear in s.W[i]: continue
            v = min(1, max(0, (math.degrees(math.atan2(abs(c.x), -(c.y - yc))) - 100) / 22)); at.data[i].value = v * v * (3 - 2 * v)
    shade(s, 'napebed', on)
def tophair(s, on=True, n=26000):   # no crown, or the crown bowed toward us: the top of the head is thick with hair too, combed from the parting down to both sides
    if getattr(s, 'caphair', None) is None:
        if not on: return
        rg = np.random.default_rng(9); e = s.j('l-eye'); P = []; HL = lambda t: np.interp(t, (0, 25, 50, 66, 78, 95, 115, 180), (.066, .064, .052, .030, .004, .012, -.04, -.075)); me = s.b.data; at = me.attributes.new('hairbed', 'FLOAT', 'POINT'); hd = [i for i in s.bidx if s.co[i].z > e.z]; zz = e.z + .02; ys = [s.co[i].y for i in hd]; y0, y1 = min(ys) + .010, max(ys) - .008
        for i in hd: c = s.co[i]; v = (c.z - e.z - float(HL(abs(math.degrees(math.atan2(c.x, -(c.y + .045)))))) - .001) / .008; v = min(1, max(0, v)); at.data[i].value = v * v * (3 - 2 * v)
        for _ in range(n):
            q = rg.choice((-1, 1)); y = rg.uniform(y0, y1); f0 = rg.uniform(.008, 1.25) ** 1.15; ln = rg.uniform(.45, .85); back = rg.uniform(.012, .034); lay = rg.random(); w = rg.random() * math.tau; L_ = []
            for k in range(10):
                a = k / 9; f = f0 + ln * a; d = Vector((q * math.sin(f), 0, math.cos(f))); yy = y + back * a; h, nn = s.cast(Vector((0, yy, zz)) + d * .3, -d, dist=.3)
                if h is None or (k == 0 and h.z < e.z + float(HL(abs(math.degrees(math.atan2(h.x, -(h.y + .045)))))) + .002): break
                L_.append(tuple(h + nn * (.0002 + (.0020 + .0034 * lay) * math.sin(min(1, a * 1.8) * math.pi / 2) + .0004 * math.sin(a * 5 + w))))
            if len(L_) > 5: P.append(np.array(L_))
        s.caphair = curves('tophair', P, .00005, s.hm); s.stuck.append((s.caphair, s.rig.data.bones['head'].matrix_local.copy())); nr = bpy.data.collections.get('norim'); nr and nr.objects.link(s.caphair); print('top of the head:', len(P), 'strands', flush=True)
    s.caphair.hide_render = not on; shade(s, 'hairbed', on)
def stick(s):   # strands built at rest follow the head bone
    bpy.context.view_layer.update()
    for o, R0 in s.stuck: o.matrix_world = s.rig.matrix_world @ s.rig.pose.bones['head'].matrix @ R0.inverted()
def jewels(s):   # real metal and stone: aged 22k gold with wear in the hollows, clear deep rubies and emeralds, lustrous pearls
    K = kit(s)
    for k, c, ro in (('gold', '#e0a244', .22), ('gold2', '#b87a30', .34)):
        m = K[k]; nt, N, L = nodes(m); p = nt.nodes['Principled BSDF']; tc = N('ShaderNodeTexCoord'); g = N('ShaderNodeNewGeometry'); a = N('ShaderNodeAmbientOcclusion'); a.inputs['Distance'].default_value = .006; a.samples = 4; x = N('ShaderNodeMix'); x.data_type = 'RGBA'; L(math_(N, L, 'POWER', a.outputs['AO'], 1.6), x.inputs[0]); x.inputs[6].default_value = (*srgb('#4a2a0c'), 1); x.inputs[7].default_value = (*srgb(c), 1); L(x.outputs[2], p.inputs['Base Color'])
        n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 140; n.inputs['Detail'].default_value = 4; L(tc.outputs['Object'], n.inputs['Vector']); L(math_(N, L, 'MULTIPLY_ADD', n.outputs[0], .14, ro - .01), p.inputs['Roughness'])
        v = N('ShaderNodeTexVoronoi'); v.feature = 'SMOOTH_F1'; v.inputs['Scale'].default_value = 170; L(tc.outputs['Object'], v.inputs['Vector']); b = [z for z in nt.nodes if z.type == 'BUMP'][0]; b.inputs['Strength'].default_value = .5; b.inputs['Distance'].default_value = 1; old = b.inputs['Height'].links[0].from_socket; L(math_(N, L, 'ADD', math_(N, L, 'MULTIPLY', old, .00018), math_(N, L, 'MULTIPLY', v.outputs[0], .00006)), b.inputs['Height'])   # softly hammered by hand, no cracks
    for k, c in (('ruby', '#c0061a'), ('amber', '#b80a14'), ('green', '#04703a')):
        p = K[k].node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (*srgb(c), 1); p.inputs['Roughness'].default_value = .03; p.inputs['IOR'].default_value = 1.76; p.inputs['Transmission Weight'].default_value = .55; p.inputs['Coat Weight'].default_value = 1; p.inputs['Coat Roughness'].default_value = .01
    p = K['pearl'].node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (*srgb('#e8dcc8'), 1); p.inputs['Roughness'].default_value = .22; p.inputs['Subsurface Weight'].default_value = .4; p.inputs['Subsurface Scale'].default_value = .002; p.inputs['Coat Weight'].default_value = .6; p.inputs['Sheen Weight'].default_value = .2
def cloth(s, skip=('gold', 'gold2', 'ruby', 'amber', 'green', 'pearl', 'hairm', 'realskin', 'realeye', 'bronze')):   # silk: threads, soft sheen, slight colour change in the folds
    done = set()
    for o in s.parts:
        for m in o.data.materials:
            if not m or m.name.split('.')[0] in skip or m.name in done or not m.node_tree or 'Principled BSDF' not in m.node_tree.nodes: continue
            p = m.node_tree.nodes['Principled BSDF']
            if p.inputs['Metallic'].default_value > .3 or o.name.split('.')[0] in LENS or o.name in LENS: continue
            done.add(m.name); nt, N, L = nodes(m); tc = N('ShaderNodeTexCoord'); hs = []
            for ax in 'XZ':
                w = N('ShaderNodeTexWave'); w.bands_direction = ax; w.inputs['Scale'].default_value = 420; w.inputs['Distortion'].default_value = .6; L(tc.outputs['Object'], w.inputs['Vector']); hs.append(w.outputs[1])
            n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 22; n.inputs['Detail'].default_value = 5; L(tc.outputs['Object'], n.inputs['Vector']); h = math_(N, L, 'MULTIPLY_ADD', math_(N, L, 'MULTIPLY', *hs), .00022, math_(N, L, 'MULTIPLY', n.outputs[0], .003)); b = N('ShaderNodeBump'); b.inputs['Distance'].default_value = 1; b.inputs['Strength'].default_value = .8; L(h, b.inputs['Height'])
            q = p.inputs['Normal']; (L(q.links[0].from_socket, b.inputs['Normal']) if q.links else None); L(b.outputs[0], q); p.inputs['Roughness'].default_value = .5; p.inputs['Sheen Weight'].default_value = .06; p.inputs['Sheen Roughness'].default_value = .4; p.inputs['Anisotropic'].default_value = .4
    return done
def tilak_real(s, r=.0042):   # kumkum pressed on the skin, not a button: painted into the skin itself
    e = s.j('l-eye'); nt, N, L = nodes(s.skinmat); p = nt.nodes['Principled BSDF']; a = N('ShaderNodeAttribute'); a.attribute_name = 'rp'; x = N('ShaderNodeSeparateXYZ'); L(a.outputs['Vector'], x.inputs[0]); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 700; L(a.outputs['Vector'], n.inputs['Vector']); X = math_(N, L, 'MULTIPLY', x.outputs[0], 1.5); Z = math_(N, L, 'MULTIPLY', math_(N, L, 'SUBTRACT', x.outputs[2], e.z + .035), .62); d = math_(N, L, 'SQRT', math_(N, L, 'ADD', math_(N, L, 'MULTIPLY', X, X), math_(N, L, 'MULTIPLY', Z, Z))); d = math_(N, L, 'ADD', d, math_(N, L, 'MULTIPLY', math_(N, L, 'SUBTRACT', n.outputs[0], .5), .0022)); f = math_(N, L, 'MULTIPLY', math_(N, L, 'LESS_THAN', x.outputs[1], -.05), math_(N, L, 'DIVIDE', math_(N, L, 'SUBTRACT', r, d), .0009, clamp=True)); old = p.inputs['Base Color'].links[0].from_socket; m = N('ShaderNodeMix'); m.data_type = 'RGBA'; L(math_(N, L, 'MULTIPLY', f, .92), m.inputs[0]); L(old, m.inputs[6]); m.inputs[7].default_value = (*srgb('#a8160e'), 1); L(m.outputs[2], p.inputs['Base Color'])
def studio(hdr='studio_small_09.hdr', k=0.42, rot=40, key=1.0):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; b = nt.nodes['Background']; e = nt.nodes.new('ShaderNodeTexEnvironment'); e.image = bpy.data.images.load(os.path.join(RD, hdr)); tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, 0, math.radians(rot)); nt.links.new(tc.outputs['Generated'], mp.inputs[0]); nt.links.new(mp.outputs[0], e.inputs[0]); nt.links.new(e.outputs[0], b.inputs[0]); b.inputs[1].default_value = k
    light('AREA', (-1.7, -1.5, 2.35), 62 * key, .55, '#fff0de', (0, -.05, 1.6)); light('AREA', (1.3, 1.3, 2.4), 42 * key, .6, '#ffd9a8', (0, 0, 1.6))
    mc = bpy.data.collections.new('metal'); [mc.objects.link(x) for x in bpy.data.objects if x.type == 'MESH' and any(z and z.name.split('.')[0] in ('gold', 'gold2', 'bronze') for z in x.data.materials)]
    for loc, e_, sz, c_ in (((-2.6, -2.2, 1.3), 23, 2.4, '#ffe6c4'), ((2.4, -2.4, 1.6), 20, 2.2, '#ffd9ae'), ((0, -3.6, .2), 9, 2.6, '#ffcf9a')): o = light('AREA', loc, e_ * key, sz, c_, (0, 0, 1.35)); o.visible_diffuse = False; o.visible_transmission = False; o.visible_volume_scatter = False; o.visible_shadow = False; o.light_linking.receiver_collection = mc   # big soft cards that only the metal mirrors
PRE = 'NONE'   # 'ACCURATE' cleans the guide pictures first: needed below ~12 samples
def shoot(path, w, h, spl=48, transparent=True):
    s = bpy.context.scene; c = s.cycles; s.render.engine = 'CYCLES'; c.device = device(); c.samples = spl; c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.use_denoising = True; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = PRE; c.max_bounces = 6; c.transparent_max_bounces = 16; s.render.film_transparent = transparent; s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.view_settings.exposure = .25; s.render.resolution_x = w; s.render.resolution_y = h; s.render.resolution_percentage = 100; s.render.filepath = path; s.render.image_settings.file_format = 'PNG'
    if hasattr(s, 'cycles_curves'): s.cycles_curves.shape = 'THICK' if 'THICK' in [e.identifier for e in s.cycles_curves.bl_rna.properties['shape'].enum_items] else s.cycles_curves.shape
    if os.environ.get('CROP'): r = s.render; r.use_border = r.use_crop_to_border = True; r.border_min_x, r.border_min_y, r.border_max_x, r.border_max_y = map(float, os.environ['CROP'].split(','))
    bpy.ops.render.render(write_still=True)
CAMS = dict(face=((-.62, -1.95, 1.72), (0, -.05, 1.70), 105, .8), half=((-.9, -3.0, 1.5), (0, -.02, 1.45), 66, .8), full=((-1.3, -5.4, 1.25), (0, 0, 1.0), 62, .625))
def run_real(build, smile=.12, hdr='studio_small_09.hdr'):   # <who>.py face|half|full out.png height samples
    import time; T = time.time(); w, out, h, spl = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); clear(); s = build(); print('cloth', cloth(s)); print('built %.0f' % (time.time() - T), flush=True); m = hairmat(); scalp(s, m); reset(s); stand(s); s.turn('head', 3, 1.5, 7); expr(s, mouthSmile=smile, cheekSquint=.1); stick(s); hairs(s, m); s.hair.hide_render = True; studio(hdr); print('hair %.0f' % (time.time() - T), flush=True)
    l, a, f, r = CAMS[w]; cm = camera(l, a, f); cm.data.dof.use_dof = w != 'full'; cm.data.dof.focus_distance = (Vector(l) - s.rig.pose.bones['head'].tail).length - .09 if w != 'full' else 5; cm.data.dof.aperture_fstop = 5.6; shoot(out, int(h * r), h, spl); print('still', out, '%.0f' % (time.time() - T), flush=True)
