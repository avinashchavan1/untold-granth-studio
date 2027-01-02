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
def _snow(name, rock='#5d5a63', lo=.62, hi=.80, tint='#f4f8ff', sc=.35):   # snow lies where it is flat, dark rock stands out where it is steep
    m = mat(name, '#ffffff', .7); nt = m.node_tree; N, L = nt.nodes.new, nt.links.new; p = nt.nodes['Principled BSDF']; g = N('ShaderNodeNewGeometry'); x = N('ShaderNodeSeparateXYZ'); L(g.outputs['Normal'], x.inputs[0]); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = sc; n.inputs['Detail'].default_value = 8; L(g.outputs['Position'], n.inputs['Vector'])
    a = N('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; L(n.outputs[0], a.inputs[0]); a.inputs[1].default_value = .36; L(x.outputs[2], a.inputs[2]); r = N('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'; r.inputs['From Min'].default_value = lo + .18; r.inputs['From Max'].default_value = hi + .18; L(a.outputs[0], r.inputs[0])
    rk = N('ShaderNodeMix'); rk.data_type = 'RGBA'; L(n.outputs[0], rk.inputs[0]); rk.inputs[6].default_value = (*[c * .55 for c in srgb(rock)[:3]], 1); rk.inputs[7].default_value = (*[c * 1.35 for c in srgb(rock)[:3]], 1); c = N('ShaderNodeMix'); c.data_type = 'RGBA'; L(r.outputs[0], c.inputs[0]); L(rk.outputs[2], c.inputs[6]); c.inputs[7].default_value = (*srgb(tint)[:3], 1); L(c.outputs[2], p.inputs['Base Color'])
    b = N('ShaderNodeBump'); b.inputs['Distance'].default_value = .35 / max(sc, .05) * .12; L(n.outputs[0], b.inputs['Height']); L(b.outputs[0], p.inputs['Normal']); p.inputs['Specular IOR Level'].default_value = .25; return m
def _field(name, X, Y, Z, m): n, k = Z.shape; V = np.stack([X, Y, Z], -1).reshape(-1, 3).tolist(); return A(name, V, [[j * k + i, j * k + i + 1, (j + 1) * k + i + 1, (j + 1) * k + i] for j in range(n - 1) for i in range(k - 1)], m, True)
def _star(name, col, e):
    m = S_.data.materials.new(name) if 0 else bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); b = nt.nodes.new('ShaderNodeEmission'); b.inputs[0].default_value = (*srgb(col)[:3], 1); b.inputs[1].default_value = e; nt.links.new(b.outputs[0], nt.nodes.new('ShaderNodeOutputMaterial').inputs[0]); return m
def mountain(fog, k):
    near = _snow('snownear', '#6a6660', .55, .72, '#f2f6ff', .9); far = _snow('snowfar', '#5b5d6c', .50, .74, '#eef4ff', .045); stone = pbr('terrace', 'old_sandstone_02', 1.9, '#8f97a8', .75, bump=.02, gain=1.15, sat=.35)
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
    n = 260; u = np.linspace(-1, 1, n); X, Y = np.meshgrid(u * 190, u * 190); r = np.hypot(X / 1.12, Y); a = np.arctan2(Y, X); D = np.clip(1 - r / 165, 0, 1); dome = 112 * D ** .74 * (1 + .05 * np.sin(a * 4 + 1)); rg = _fb(n, 5, 11, 7, True); Z = dome * (.80 + .40 * rg) + 2.4 * np.sin(dome * .42) * D + (rg - .4) * 26 * np.clip(1 - D, 0, 1); _field('peak', X + 46, Y + 345, Z - 10, far)
    n = 300; an = np.linspace(0, math.tau, n); q = np.linspace(0, 1, 90); rg = _fb(n, 9, 21, 7, True); AN, Q = np.meshgrid(an, q); idx = np.clip((np.cos(AN) * .5 + .5) * (n - 1), 0, n - 1).astype(int), np.clip((np.sin(AN) * (.35 + .15 * Q) + .5) * (n - 1), 0, n - 1).astype(int); rr = 250 + 420 * Q; e = np.sin(Q * math.pi) ** .8; Z = e * (20 + 95 * rg[idx]) * (1 - .62 * np.exp(-((AN - 1.45) / .42) ** 2)) - 22; _field('range', rr * np.cos(AN), rr * np.sin(AN), Z, far)
    for y, q in ((34, .10), (70, .20), (140, .34), (235, .36)): sets_mist(y, q * k, fog)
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
def kailasa_day(): mountain((.80, .88, 1.0), .75); sky('kloofendal_48d_partly_cloudy_puresky', 140, .62, .80, (.90, .97, 1.14)); _sun((-9, -10, 9), 2.5, '#ffe2b8'); _sun((10, 8, 6), 1.6, '#fff0dc', .2); return .20
RING = [(3.1 * math.cos(a), 3.1 * math.sin(a) + .4) for a in np.linspace(.12, math.pi - .12, 19)]
def kailasa_eve(): mountain((1.0, .66, .48), .80); sky('belfast_sunset_puresky', 20, .46, .62, (1.14, .90, .84)); _sun((-14, 7, 3.6), 4.0, '#ffa45e'); _sun((8, -9, 8), .9, '#a8b6ee', .5); lamps(RING, 5); return .28
def kailasa_glow(): mountain((.62, .44, .46), .70); sky('belfast_sunset_puresky', 20, .22, .30, (.95, .75, .95)); _sun((-14, 7, 3.0), 1.2, '#ff9a60'); _sun((8, 9, 9), .5, '#8fa4e8', .5); lamps(RING + [(2.5 * math.cos(a), 2.5 * math.sin(a) + .5) for a in np.linspace(.3, math.pi - .3, 13)], 11); return .40
def kailasa_dark(): mountain((.10, .15, .30), .55); sky('kloofendal_48d_partly_cloudy_puresky', 200, .022, .012, (.35, .55, 1.6)); _sun((8, 9, 10), .42, '#8fb0ff'); stars(3800, 1.3); return .75
def kailasa_full():
    mountain((.26, .36, .62), .60); sky('kloofendal_48d_partly_cloudy_puresky', 200, .050, .040, (.36, .55, 1.5)); _sun((9, 12, 8), 1.7, '#b4caff'); stars(1200, .8); c = np.array((105, 420, 262)); x = np.array((1.0, -.24, 0)); x /= np.linalg.norm(x); y = np.cross(c / np.linalg.norm(c), x); k = 72; A('moon_', [tuple(c + (x * math.cos(t) - y * math.sin(t)) * 21) for t in np.linspace(0, math.tau, k, endpoint=False)], [list(range(k))], _star('moonm', '#fff6e0', 2.1), False).visible_shadow = False; return .62
