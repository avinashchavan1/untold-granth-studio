"""Mount Kailasa (P05, Jan 2 2027): a terrace of old rock among snow, the great white peak behind it (+y), ranges all round. People stand round the origin on level ground (a circle of 4 m is flat).
kailasa_day (clear gold morning) kailasa_eve (low sun, lamps) kailasa_glow (late evening, a ring of lamps) kailasa_dark (no moon, stars) kailasa_full (full moon)."""
from sets3 import *; import sets3, cv2
def _fb(n, sc, seed, oct=6, ridge=False):   # soft (or ridged) noise, n x n, 0..1
    a = np.zeros((n, n), 'f'); w = 0; r = np.random.default_rng(seed); k = np.ones((n, n), 'f')
    for o in range(oct):
        m = max(2, int(sc * 2 ** o)) + 3; x = cv2.resize(r.random((m, m)).astype('f'), (n, n), interpolation=cv2.INTER_CUBIC)
        if ridge: x = (1 - np.abs(2 * x - 1)) ** 2 * k; k = np.clip(x * 1.6, 0, 1)
        a += x * .5 ** o; w += .5 ** o
    return a / w
def _snow(name, rock='#5d5a63', lo=.62, hi=.80, tint='#f4f8ff', sc=.35, rough=.5):   # snow lies where it is flat, dark rock stands out where it is steep
    m = mat(name, '#ffffff', .7); nt = m.node_tree; N, L = nt.nodes.new, nt.links.new; p = nt.nodes['Principled BSDF']; g = N('ShaderNodeNewGeometry'); x = N('ShaderNodeSeparateXYZ'); L(g.outputs['Normal'], x.inputs[0]); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = sc; n.inputs['Detail'].default_value = 8; n.inputs['Roughness'].default_value = rough; L(g.outputs['Position'], n.inputs['Vector'])
    a = N('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; L(n.outputs[0], a.inputs[0]); a.inputs[1].default_value = .36; L(x.outputs[2], a.inputs[2]); r = N('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'; r.inputs['From Min'].default_value = lo + .18; r.inputs['From Max'].default_value = hi + .18; L(a.outputs[0], r.inputs[0])
    rk = N('ShaderNodeMix'); rk.data_type = 'RGBA'; L(n.outputs[0], rk.inputs[0]); rk.inputs[6].default_value = (*[c * .55 for c in srgb(rock)[:3]], 1); rk.inputs[7].default_value = (*[c * 1.35 for c in srgb(rock)[:3]], 1); c = N('ShaderNodeMix'); c.data_type = 'RGBA'; L(r.outputs[0], c.inputs[0]); L(rk.outputs[2], c.inputs[6]); c.inputs[7].default_value = (*srgb(tint)[:3], 1); L(c.outputs[2], p.inputs['Base Color'])
    b = N('ShaderNodeBump'); b.inputs['Distance'].default_value = .35 / max(sc, .05) * .12; L(n.outputs[0], b.inputs['Height']); L(b.outputs[0], p.inputs['Normal']); p.inputs['Specular IOR Level'].default_value = .25; return m
def _field(name, X, Y, Z, m): n, k = Z.shape; V = np.stack([X, Y, Z], -1).reshape(-1, 3).tolist(); return A(name, V, [[j * k + i, j * k + i + 1, (j + 1) * k + i + 1, (j + 1) * k + i] for j in range(n - 1) for i in range(k - 1)], m, True)
def _star(name, col, e):
    m = S_.data.materials.new(name) if 0 else bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); b = nt.nodes.new('ShaderNodeEmission'); b.inputs[0].default_value = (*srgb(col)[:3], 1); b.inputs[1].default_value = e; nt.links.new(b.outputs[0], nt.nodes.new('ShaderNodeOutputMaterial').inputs[0]); return m
def _moon():   # the grey seas of the real moon, softly
    m = _star('moonm', '#fff6e0', 1.55); nt = m.node_tree; N, L = nt.nodes.new, nt.links.new; n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .062; n.inputs['Detail'].default_value = 5; n.inputs['Roughness'].default_value = .55; L(N('ShaderNodeNewGeometry').outputs['Position'], n.inputs['Vector']); r = N('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .40; r.color_ramp.elements[0].color = (.50, .50, .52, 1); r.color_ramp.elements[1].position = .60; r.color_ramp.elements[1].color = (1, .95, .82, 1); L(n.outputs[0], r.inputs[0]); L(r.outputs[0], next(x for x in nt.nodes if x.type == 'EMISSION').inputs[0]); return m
def _cone(seed, h=7.0, r=1.55):   # one snow-laden deodar: drooping tiers with torn edges, thinner and smaller toward the top
    q = np.random.default_rng(seed); V = []; F = []; nt = 19   # every branch is its own drooping bough of small twigs
    for k in range(nt):
        u = k / (nt - 1); z0 = h * (.09 + .88 * u); rr = r * (1 - u) ** .80 + .05; nb = int(16 - 8 * u); ph = q.uniform(0, 6.3)
        for b in range(nb):
            a = ph + b / nb * math.tau + q.normal(0, .12); L_ = rr * q.uniform(.74, 1.14); ux, uy = math.cos(a), math.sin(a); z = z0 + q.normal(0, .07); w = (.20 + .17 * L_) * (1 - .35 * u); n = 9; s0 = len(V)
            for i in range(n + 1):
                f = i / n; d = L_ * f; zz = z + .16 * L_ * f - .62 * L_ * f * f; ww = w * (math.sin(math.pi * min(1, f * .86 + .12)) ** .8) + .012
                for g_ in (-1, -.5, 0, .5, 1): j_ = (q.uniform(.55, 1.25) if abs(g_) == 1 else 1); e = (.11 * L_ * q.uniform(0, 1) if abs(g_) == 1 else 0); V.append((ux * (d + e) - uy * g_ * ww * j_, uy * (d + e) + ux * g_ * ww * j_, zz - .42 * ww * g_ * g_ * j_ + q.normal(0, .010)))
            F += [[s0 + i * 5 + g_, s0 + i * 5 + g_ + 1, s0 + (i + 1) * 5 + g_ + 1, s0 + (i + 1) * 5 + g_] for i in range(n) for g_ in range(4)]
    return V, F
def forest(k=1.0):   # firs in groups on both sides and far behind, never right behind a face
    m = _snow('fir', '#1f3a2c', .50, .86, '#eef4ff', 2.2); bark = mat('barkf', '#3a2a22', .9); R = random.Random(61); D = []
    for s in range(4): V, F = _cone(70 + s, 7.0, 1.5 + .12 * s); o = A('firm', V, F, m, True); D.append(o.data); bpy.data.objects.remove(o)
    def put(x, y, z, s): o = bpy.data.objects.new('fir', D[R.randrange(4)]); bpy.context.collection.objects.link(o); o.location = (x, y, z); o.scale = (s * R.uniform(.85, 1.15), s * R.uniform(.85, 1.15), s); o.rotation_euler = (R.uniform(-.03, .03), R.uniform(-.03, .03), R.uniform(0, 6.3)); P.lathe('trunk', (x, y, z - .3), [(0, .13 * s), (1.3 * s, .10 * s)], bark, 8)
    n = 0
    while n < 120 * k:
        a = R.uniform(0, math.tau); d = R.uniform(8.5, 40); x, y = d * math.cos(a), d * math.sin(a)
        if y > 0 and abs(x - .06 * y) < (1.9 + .06 * y if d < 19 else -1): continue   # through the gate one looks far, over a small wood, to the white peak
        if y < 0 and abs(x) < 3.2 + .32 * -y: continue   # where the cameras stand
        put(x, y, -.25 - max(0, abs(x) - 22) * .35 - max(0, y - 9) * .12 - max(0, -y - 16) * .45, R.uniform(.62, 1.25) * (.62 if y > 19 and abs(x - .06 * y) < 2.2 + .12 * y else 1)); n += 1
def farwood(k=1.0):   # hundreds of small firs on the hills behind the gate
    m = _snow('fir', '#1f3a2c', .50, .86, '#eef4ff', 2.2); R = np.random.default_rng(5); V, F = _cone(90, 7, 1.7); o = A('firm2', V, F, m, True); D = o.data; bpy.data.objects.remove(o); hl, hz = M_.hills; n = len(hl)
    for _ in range(int(1500 * k)):
        x, y = R.uniform(-95, 110), R.uniform(40, 148); q = hl[int((y - 38) / 112 * (n - 1)), int((x + 130) / 260 * (n - 1))]
        if abs(x - 6) < 7 + .06 * y and R.random() < .8 or q < .36: continue
        o = bpy.data.objects.new('fir2', D); bpy.context.collection.objects.link(o); s = R.uniform(.6, 1.25); o.location = (x, y, float(hz(x, y, q)) - .3); o.scale = (s, s, s * R.uniform(.9, 1.3)); o.rotation_euler = (0, 0, R.uniform(0, 6.3))
def torana(x, y, w, h, stone, g, flo):   # an old carved gateway: two pillars of many rings, a beam in three steps, bells, garlands
    for q in (-1, 1):
        X = x + q * w / 2; P.box('tb', (X - .42, y - .42, -.1), (X + .42, y + .42, .34), stone); P.box('tb', (X - .34, y - .34, .34), (X + .34, y + .34, .52), stone)
        prof = [(0, .27), (.10, .30), (.16, .24), (.40, .235), (.44, .29), (.52, .29), (.56, .22), (1.20, .215), (1.24, .27), (1.34, .28), (1.40, .215), (2.05, .21), (2.09, .28), (2.20, .30), (2.26, .22), (h - .74, .21), (h - .68, .30), (h - .55, .36), (h - .52, .36)]; P.lathe('tp', (X, y, .52), prof, stone, 28); P.box('tc', (X - .46, y - .40, h - .02), (X + .46, y + .40, h + .14), stone)
    for i, (e, d) in enumerate(((.62, .30), (.80, .34), (.52, .26))): P.box('tl', (x - w / 2 - e, y - d, h + .14 + i * .22), (x + w / 2 + e, y + d, h + .14 + i * .22 + .17), stone)
    for i in range(9): u = (i / 8 - .5); P.lathe('tk', (x + u * (w + .4), y, h + .78), [(0, .11), (.05, .13), (.16, .09), (.24, .03), (.33, .035), (.40, 0)], g if i == 4 else stone, 14)
    for i in range(7):   # brass bells under the beam
        u = (i / 6 - .5) * (w - .9); l = .30 + .16 * math.cos(u * 2); P.lathe('tr', (x + u, y, h + .14 - l), [(0, .006), (l, .006)], g, 6); P.lathe('tg', (x + u, y, h - .02 - l), [(0, .088), (.02, .080), (.07, .060), (.12, .050), (.15, .025), (.16, 0)], g, 18)
    for a, b in ((-.5, -.17), (-.17, .17), (.17, .5)): P.garland((x + a * (w - .5), y - .36, h + .10), (x + b * (w - .5), y - .36, h + .10), .46, 30, flo)
    [P.garland((x + q * (w / 2 - .05), y - .40, h + .05), (x + q * (w / 2 + .02), y - .40, 1.15), .05, 34, flo) for q in (-1, 1)]
def altar(x, y, stone, g, flo):   # a Shivling on its round base, bilva leaves, flowers, milk pot, incense, a lamp
    dark = mat('linga', '#15161a', .16); lm = P.lathe; P.box('al', (x - .78, y - .66, -.05), (x + .78, y + .66, .22), stone); P.box('al', (x - .62, y - .52, .22), (x + .62, y + .52, .40), stone); lm('yo', (x, y, .40), [(0, .33), (.05, .36), (.11, .30), (.17, .30), (.22, .40), (.27, .42), (.285, .37), (.27, .30)], dark, 48); P.box('yn', (x - .07, y - .66, .60), (x + .07, y - .30, .665), dark); lm('li', (x, y, .60), [(0, .165), (.30, .165), (.40, .150), (.47, .110), (.51, .055), (.525, 0)], dark, 40)
    for k in range(3): z = .84 + .028 * k; lm('tri', (x, y, z), [(0, .1665), (.010, .1670), (.011, .165)], mat('bhasm', '#e8e6de', .9), 40)
    R = random.Random(5); leaf = mat('bilva', '#3f7a35', .6)
    for i in range(90): a, d = R.uniform(0, 6.3), R.uniform(.16, .56); s = R.uniform(.018, .032); lm('fl_', (x + d * math.cos(a), y + d * .8 * math.sin(a), .405 if d > .42 else .67), [(0, 0), (.004, s), (s * .7, s * .8), (s * .9, 0)], flo[i % len(flo)] if i % 4 else leaf, 9)
    lm('kal', (x + .52, y - .30, .40), [(0, .06), (.03, .10), (.10, .125), (.17, .10), (.21, .05), (.25, .06), (.26, .045)], g, 26); lm('pot', (x, y + .02, 1.62), [(0, .02), (.05, .10), (.13, .13), (.20, .09), (.24, .11)], g, 26)
    for q in (-1, 0, 1): d = V3((q * .36, .24 if q else -.38, -1.18)); [lm('tpod', (x + q * .36 * u, y + (.24 if q else .40) * u, .42 + 1.22 * (1 - u)), [(0, .011), (.07, .011)], g, 7) for u in np.linspace(0, 1, 18)]
def seat(x, y, stone, g):   # a slab of rock with a tiger's skin over it
    P.box('se', (x - 1.15, y - .46, -.05), (x + 1.15, y + .46, .40), stone); P.box('se', (x - 1.25, y - .54, .40), (x + 1.25, y + .54, .50), stone); m = bpy.data.materials.new('tigers'); m.use_nodes = True; nt = m.node_tree; N, L = nt.nodes.new, nt.links.new; p = nt.nodes['Principled BSDF']; p.inputs['Roughness'].default_value = .85; gm = N('ShaderNodeNewGeometry'); w = N('ShaderNodeTexWave'); w.inputs['Scale'].default_value = 2.6; w.inputs['Distortion'].default_value = 7; w.inputs['Detail'].default_value = 3; w.inputs['Detail Scale'].default_value = 1.4; L(gm.outputs['Position'], w.inputs['Vector']); r = N('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .22; r.color_ramp.elements[0].color = (.010, .006, .004, 1); r.color_ramp.elements[1].position = .34; r.color_ramp.elements[1].color = (.50, .19, .045, 1); L(w.outputs[0], r.inputs[0]); L(r.outputs[0], p.inputs['Base Color'])
    nx, ny = 46, 40; V = []
    for j in range(ny + 1):
        for i in range(nx + 1): u, v = i / nx * 2 - 1, j / ny; e = .86 + .08 * math.sin(v * 9) + .05 * math.sin(v * 21 + 1); s = v * 1.52; yy, z = (y + .50 - s, .512) if s < 1.05 else (y - .552, .512 - (s - 1.05)); V.append((x + u * e, yy, z + .006 * math.sin(u * 17 + v * 11)))
    A('tsk', V, [[j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i] for j in range(ny) for i in range(nx)], m, True)
def dress_up(lit=0.0, flames=0.0, home=True):   # everything that makes the place lived in. lit = light of every tall lamp, flames = how bright their fires are (0 = not burning)
    st = pbr('carved', 'old_sandstone_02', 1.1, '#a79c90', .60, bump=.012, gain=1.05, sat=.5); g = gold_(); flo = [mat('mgf%d' % i, c, .8) for i, c in enumerate(('#f08a10', '#ffb61c', '#f29a18', '#c41f2c'))]; R = random.Random(17)
    if home: torana(.5, 6.6, 3.9, 3.55, st, g, flo); altar(-2.75, 2.75, st, g, flo); seat(.45, 3.0, st, g)
    fire = glow('tallfire', '#ffb648', 14 * flames) if flames else mat('wick', '#3a2c20', .9); K = dict(gold=g, fire=fire)
    for x, y, s in ((-1.25, 2.9, 1.0), (1.55, 3.1, 1.05), (-2.9, 4.2, 1.1), (3.1, 4.4, 1.1)) if not home else ((-1.35, 3.55, 1.0), (2.25, 3.55, 1.0), (-3.75, 1.35, .9), (3.45, 1.55, .95), (-1.9, 6.0, 1.15), (3.0, 6.0, 1.15)):
        P.standing(x, y, K, s)
        if lit: l = light('POINT', (x, y, 1.25 * s), lit, .1, '#ffb070'); l.data.shadow_soft_size = .07
    red = mat('dhvaja', '#c8281e', .8); saf = mat('dhvaja2', '#f0861a', .8); wood = mat('pole6', '#5a3b22', .8); from sets5 import banner
    [banner(x, y, h, c, g, wood, t) for x, y, h, c, t in ((-4.6, 5.9, 4.9, saf, 12), (5.6, 6.9, 5.3, red, 160), (-8.2, 11, 6.2, red, 8), (9.2, 12.5, 6.4, saf, 165))]
    for (x0, y0, z0), (x1, y1, z1) in () if not home else (((-4.6, 5.9, 4.6), (-1.6, 6.5, 4.2)), ((5.6, 6.9, 5.0), (2.6, 6.5, 4.2)), ((-8.2, 11, 5.9), (-4.6, 5.9, 4.7)), ((9.2, 12.5, 6.1), (5.6, 6.9, 5.1))):   # strings of small flags from pole to gate
        for i in range(1, 15): u = i / 15; sag = 1.0 * 4 * u * (1 - u) * .45; c = V3((x0, y0, z0)).lerp(V3((x1, y1, z1)), u) - V3((0, 0, sag)); d = (V3((x1, y1, 0)) - V3((x0, y0, 0))).normalized() * .085; A('pflag', [tuple(c - d), tuple(c + d), tuple(c + d * .9 + V3((0, .02, -.20))), tuple(c - d * .9 + V3((0, -.02, -.20)))], [[0, 1, 2, 3]], (saf, red, flo[1])[i % 3], False)
    rk = _snow('pebble', '#6f6a66', .60, .80, '#f2f6ff', 3.0); q = np.random.default_rng(9)
    for i in range(130):   # stones of every size among the snow
        a, d = q.uniform(0, math.tau), 4.5 + abs(q.normal(0, 4.5)); x, y, r = d * math.cos(a), d * math.sin(a), q.uniform(.06, .34) * (1 if d < 9 else 1.8)
        if y < 0 and abs(x) < 1.6 + .3 * -y: continue
        n1, n2 = 9, 13; f = [(q.normal(0, 1, 3), q.uniform(0, 6.3)) for _ in range(4)]; V = []
        for b in np.linspace(0, math.pi, n1):
            for c in np.linspace(0, math.tau, n2, endpoint=False): v = np.array((math.sin(b) * math.cos(c), math.sin(b) * math.sin(c), math.cos(b))); k_ = 1 + sum(.13 * math.sin(float(v @ w_) * 2.3 + ph) for w_, ph in f); V.append((x + v[0] * r * k_ * 1.15, y + v[1] * r * k_, .22 * r + v[2] * r * .72 * k_))
        A('peb', V, [[e * n2 + j, e * n2 + (j + 1) % n2, (e + 1) * n2 + (j + 1) % n2, (e + 1) * n2 + j] for e in range(n1 - 1) for j in range(n2)], rk, True)
    gr = [mat('dry%d' % i, c, .9) for i, c in enumerate(('#b08d4a', '#8c7a3e', '#c9a65c'))]; br = mat('berry', '#b3141e', .35)
    for i in range(210):   # winter grasses and red-berried twigs that look out of the snow
        a, d = q.uniform(0, math.tau), q.uniform(4.3, 13); x, y = d * math.cos(a), d * math.sin(a)
        if y < 0 and abs(x) < 1.5 + .34 * -y: continue
        V, F = [], []
        for j in range(16): b, h = q.uniform(0, 6.3), q.uniform(.16, .46); u, v = x + q.normal(0, .06), y + q.normal(0, .06); m = len(V); k_ = .28 * h; V += [(u - .004, v, -.03), (u + .004, v, -.03), (u + k_ * math.cos(b) + .003, v + k_ * math.sin(b), h * .7), (u + 1.9 * k_ * math.cos(b), v + 1.9 * k_ * math.sin(b), h)]; F += [[m, m + 1, m + 2], [m, m + 2, m + 3]]
        A('wgrass', V, F, gr[i % 3], False)
        if i % 5 == 0: [P.lathe('berry', (x + q.normal(0, .10), y + q.normal(0, .10), q.uniform(.16, .44)), [(0, 0), (.010, .013), (.022, .011), (.028, 0)], br, 7) for _ in range(9)]
class M_: pass
def mountain(fog, k):
    near = _snow('snownear', '#6a6660', .55, .72, '#f2f6ff', .9); far = _snow('snowfar', '#4c4f60', .52, .62, '#f2f6ff', .11, .68); stone = pbr('terrace', 'old_sandstone_02', 1.9, '#8f97a8', .75, bump=.02, gain=1.15, sat=.35)
    # the ground near: flat in the middle, drifts of snow outside, falling away to the valley in front (-y) and to the sides
    n = 221; u = np.linspace(-1, 1, n); u = np.sign(u) * np.abs(u) ** 1.7 * 60; X, Y = np.meshgrid(u, u); d = np.hypot(X, Y); N_ = _fb(900, 11, 4), _fb(900, 70, 5); ij = [np.clip((c / 60 + 1) * 449.5, 0, 899).astype('f') for c in (X, Y)]; smp = lambda q: cv2.remap(q, ij[0], ij[1], cv2.INTER_CUBIC); h = (smp(N_[0]) - .5) * 3.4 + (smp(N_[1]) - .5) * .8; w = np.clip((d - 4.2) / 5, 0, 1); w = w * w * (3 - 2 * w); Z = h * w + .06 * np.clip(d - 4.2, 0, 2) * w - np.clip(-Y - 16, 0, 60) * .45 - np.clip(np.abs(X) - 22, 0, 60) * .35 - np.clip(Y - 9, 0, 60) * .12; _field('ground', X, Y, Z - .012, near)
    # the terrace: worn flagstones with snow in the joints
    from scipy.spatial import Voronoi; rg_ = np.random.default_rng(8); V = []; F = []; pts = []   # natural slabs of every size, fitted together
    while len(pts) < 150:
        q = rg_.uniform(-5.4, 5.4, 2)
        if all(math.hypot(*(q - p)) > .58 + .22 * math.sin(p[0] * 2.1 + p[1] * 1.3) for p in pts) or rg_.random() < .004: pts.append(q)
    vo = Voronoi(np.array(pts))
    for p, ri in zip(pts, vo.point_region):
        c = vo.regions[ri]
        if -1 in c or not c or math.hypot(*p) > 4.3 + .4 * math.sin(3 * math.atan2(p[1], p[0]) + 1): continue
        P_ = vo.vertices[c]; m_ = P_.mean(0); a = np.arctan2(*(P_ - m_).T[::-1]); P_ = P_[np.argsort(a)]; E_ = []
        for k_ in range(len(P_)):   # shrunk a little, corners worn round
            a_, b_, c_ = P_[k_ - 1], P_[k_], P_[(k_ + 1) % len(P_)]; s1, s2 = min(.35, .10 / (np.linalg.norm(a_ - b_) + 1e-6)), min(.35, .10 / (np.linalg.norm(c_ - b_) + 1e-6)); E_ += [b_ + (a_ - b_) * s1, b_ * .72 + (a_ + c_) * .14 if 0 else b_ + ((a_ - b_) * s1 + (c_ - b_) * s2) * .28, b_ + (c_ - b_) * s2]
        sc_ = 1 - .030 / max(.2, np.linalg.norm(P_ - m_, axis=1).mean()); tz = rg_.uniform(-.006, .005); q = len(V); k_ = len(E_); V += [(*(m_ + (e - m_) * sc_), tz) for e in E_] + [(*(m_ + (e - m_) * (sc_ + .02)), -.07) for e in E_]; F += [list(range(q, q + k_))] + [[q + e, q + k_ + e, q + k_ + (e + 1) % k_, q + (e + 1) % k_] for e in range(k_)]
    A('flag_', V, F, stone, False)
    # boulders with snow on their heads, beside and behind, never in front of the camera
    def boulder(x, y, r, s):
        q = np.random.default_rng(s); n1, n2 = 26, 40; V = []; f = [(q.normal(0, 1, 3), q.uniform(0, 6.3), q.uniform(1.2, 3.4)) for _ in range(9)]
        for a in np.linspace(0, math.pi, n1):
            for b in np.linspace(0, math.tau, n2, endpoint=False): v = np.array((math.sin(a) * math.cos(b), math.sin(a) * math.sin(b), math.cos(a))); k_ = 1 + sum(.075 * math.sin(float(v @ w_) * fr + ph) for w_, ph, fr in f); V.append((x + v[0] * r * k_, y + v[1] * r * .85 * k_, .30 * r + v[2] * r * .78 * k_))
        A('boulder', V, [[i * n2 + j, i * n2 + (j + 1) % n2, (i + 1) * n2 + (j + 1) % n2, (i + 1) * n2 + j] for i in range(n1 - 1) for j in range(n2)], near, True)
    for i, (x, y, r) in enumerate(((-4.9, 4.6, 1.15), (-6.6, 2.4, .8), (5.3, 5.0, 1.35), (7.2, 2.6, .9), (-3.9, 6.9, .6), (3.6, 7.3, .7), (-7.8, 7.5, 1.9), (8.6, 8.4, 2.1), (-5.6, -5.0, .7), (6.0, -4.6, .8))): boulder(x, y, r, 30 + i)
    # the peak itself: a great white dome with level bands of rock, then ranges all round
    n = 620; u = np.linspace(-1, 1, n); X, Y = np.meshgrid(u * 200, u * 200); rg = _fb(n, 4, 11, 8, True); w1 = (_fb(n, 5, 31, 4) - .5) * 46; w2 = (_fb(n, 5, 32, 4) - .5) * 46; x_, y_ = X + w1, Y + w2
    def pk(cx, cy, h, rad, sh): D = np.clip(1 - np.hypot((x_ - cx) / 1.1, y_ - cy) / rad, 0, 1); return h * D ** sh
    K = pk(0, 20, 150, 150, 1.05); steps = 2.2 * np.sin(K * .55 + (rg - .5) * 3) * np.clip(K / 60, 0, 1)   # the holy peak: steep, white, with level bands of rock; lower jagged ones lean against it
    Z = np.maximum.reduce([K, pk(-92, 10, 96, 95, 1.2), pk(84, 22, 104, 100, 1.2), pk(-44, -48, 58, 70, 1.15), pk(50, -62, 50, 66, 1.15), pk(-130, -60, 66, 84, 1.2), pk(132, -50, 62, 84, 1.2)]); Z = Z * (.66 + .62 * rg) + steps + (rg - .45) * 15 * np.clip(Z / 30, .15, 1); _field('peak', X + 20, Y + 330, Z - 12, far)
    # wooded hills between the terrace and the peaks, on both sides of a white valley
    n = 200; X, Y = np.meshgrid(np.linspace(-130, 130, n), np.linspace(38, 150, n)); hl = _fb(n, 3, 44, 6); hz = lambda x, y, q: -7 + 30 * (1 / (1 + np.exp(-(np.abs(x - 6) - 26 - .12 * y) / 9))) * (.45 + .9 * q) + 8 * q - 14 * np.clip(1 - (y - 38) / 17, 0, 1) ** 1.5; _field('hills', X, Y, hz(X, Y, hl), near); M_.hills = (hl, hz)
    n = 300; an = np.linspace(0, math.tau, n); q = np.linspace(0, 1, 90); rg = _fb(n, 9, 21, 7, True); AN, Q = np.meshgrid(an, q); idx = np.clip((np.cos(AN) * .5 + .5) * (n - 1), 0, n - 1).astype(int), np.clip((np.sin(AN) * (.35 + .15 * Q) + .5) * (n - 1), 0, n - 1).astype(int); rr = 250 + 420 * Q; e = np.sin(Q * math.pi) ** .8; Z = e * (20 + 95 * rg[idx]) * (1 - .45 * np.exp(-((AN - 1.45) / .42) ** 2)) - 22; _field('range', rr * np.cos(AN), rr * np.sin(AN), Z, far)
    for y, q in ((48, .07), (100, .14), (165, .20), (250, .22)): sets_mist(y, q * k, fog)
def sets_mist(y, k, col):
    from sets5 import mist
    had = set(bpy.data.objects); [mist(s * y, k, col, z) for s in (-1, 1) for z in (False, True)]; f = max(1.0, y / 9)
    for o in set(bpy.data.objects) - had:   # taller with the distance, and reaching far below the ground line: no edge is ever seen
        for v in o.data.vertices: v.co = (v.co.x * 2.2 if abs(abs(v.co.x) - 160) < 1 else v.co.x, v.co.y * 2.2 if abs(abs(v.co.y) - 160) < 1 else v.co.y, -70 if v.co.z < 1 else 10 * f)
        for q in [n for n in o.data.materials[0].node_tree.nodes if n.type == 'MAP_RANGE']: q.inputs['From Min'].default_value = -4; q.inputs['From Max'].default_value = 9 * f
def lamps(P_, e, big=1.0):   # small clay lamps on the stone: bowl, flame, its light
    clay = mat('clay', '#9a4a24', .8); fl = glow('diya', '#ffb648', 16); L_ = []
    for i, (x, y) in enumerate(P_):
        P.lathe('diya', (x, y, .0), [(0, .0), (.002, .034), (.020, .058), (.030, .062), (.030, .052), (.016, .044), (.012, 0)], clay, 20); P.lathe('flame_', (x, y + .03, .028), [(0, 0), (.010, .0085), (.022, .0095), (.042, .005), (.060, 0)], fl, 10)
        if i % 3 == 0: l = light('POINT', (x, y, .16), e * big, .1, '#ffb070'); l.data.shadow_soft_size = .07; L_.append(l)
    return L_
def _sun(p, e, c, ang=.02): s = light('SUN', p, e, 1, c, (0, 0, 0)); s.data.angle = ang; return s
def stars(n=900, k=1.0):
    R = np.random.default_rng(12); V = []; F = []
    for i in range(n):
        a, z = R.uniform(0, math.tau), R.uniform(.08, .98); q = math.sqrt(1 - z * z); c = np.array((q * math.cos(a), q * math.sin(a), z)) * 1500; s = 1500 * (.00032 + .00085 * R.random() ** 7); x = np.cross(c, (0, 0, 1.0)); x /= np.linalg.norm(x); y = np.cross(x, c); y /= np.linalg.norm(y); b = len(V); V += [tuple(c + x * s * math.cos(t) + y * s * math.sin(t)) for t in np.linspace(0, math.tau, 6, endpoint=False)]; F.append(list(range(b, b + 6)))
    A('stars', V, F, _star('star', '#e8f0ff', 2.6 * k), False).visible_shadow = False
def kailasa_day(): mountain((.74, .84, 1.0), .42); forest(); farwood(); dress_up(0, .8); sky('kloofendal_48d_partly_cloudy_puresky', 140, .62, .80, (.90, .97, 1.14)); _sun((-9, -10, 8), 3.5, '#ffdcaa'); _sun((10, 8, 6), 1.6, '#fff0dc', .2); return .20
RING = [(3.1 * math.cos(a), 3.1 * math.sin(a) + .4) for a in np.linspace(.12, math.pi - .12, 19)]
def kailasa_eve(): mountain((1.0, .64, .44), .50); forest(); farwood(); dress_up(14, 1.0); sky('evening_road_01_puresky', float(os.environ.get('SKYT', 75)), .34, .50, (1.50, .92, .58)); _sun((-14, -4, 5.4), 5.4, '#ff9c4a'); _sun((8, -9, 8), .9, '#a8b6ee', .5); lamps(RING, 5); return .28
def kailasa_glow(): mountain((.62, .44, .46), .50); forest(); farwood(); dress_up(30, 1.3); sky('evening_road_01_puresky', 75, .13, .20, (1.45, .80, .80)); _sun((-14, -4, 3.6), 1.5, '#ff8c50'); _sun((8, 9, 9), .5, '#8fa4e8', .5); lamps(RING + [(2.5 * math.cos(a), 2.5 * math.sin(a) + .5) for a in np.linspace(.3, math.pi - .3, 13)], 11); return .40
def kailasa_dark(): mountain((.10, .15, .30), .55); forest(1.25); farwood(); sky('kloofendal_48d_partly_cloudy_puresky', 200, .022, .012, (.35, .55, 1.6)); _sun((8, 9, 10), .42, '#8fb0ff'); stars(3800, 1.3); return .75
def kailasa_full():
    mountain((.26, .36, .62), .60); forest(1.15); farwood(); dress_up(9, .9, home=False); lamps([(x, y + .5) for x, y in RING], 4); sky('kloofendal_48d_partly_cloudy_puresky', 200, .050, .040, (.36, .55, 1.5)); _sun((9, 12, 8), 1.7, '#b4caff'); stars(1200, .8); [v.co.__setattr__('z', v.co.z * .42) for o in bpy.data.objects if o.name.startswith('peak') for v in o.data.vertices]; c = np.array((2, 600, 133)) * .85; x = np.array((1.0, -.24, 0)); x /= np.linalg.norm(x); y = np.cross(c / np.linalg.norm(c), x); k = 72; A('moon_', [tuple(c + (x * math.cos(t) - y * math.sin(t)) * 21) for t in np.linspace(0, math.tau, k, endpoint=False)], [list(range(k))], _moon(), False).visible_shadow = False; import sudarshana as U; g_ = U.halo('moonglow', '#cfdcff', .55, .30, 2.6, add=True); g_.matrix_world = Matrix.Translation(V3(tuple(c * .97))) @ V3(tuple(c)).to_track_quat('Z', 'Y').to_matrix().to_4x4() @ Matrix.Scale(62, 4); return .62
