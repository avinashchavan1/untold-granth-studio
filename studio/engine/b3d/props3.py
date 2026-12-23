"""Pieces the realistic figures wear or carry: painted forehead marks, a garland of real flowers, the peacock feather, the bamboo flute, rudraksha beads, a sage's combed hair."""
from look3 import *
SPLIT.update(combed=(16, .0024, .000060, 26, .0007), wrap=(34, .0021, .000060, 34, .0006), beard=(16, .0030, .000060, 22, .0016))
def mark(s, strokes, col, k=.93, x0=.035, z0=.010, z1=.085, seed=3, name='mark'):
    """a forehead mark drawn by hand with paste: strokes = [(points (x, z above the eye) in metres, width)], laid into the skin itself, a little uneven, worn thin in places"""
    import cv2; n = 1024; im = np.zeros((n, n), 'f'); rg = np.random.default_rng(seed); q = lambda P: np.array([[int((x + x0) / (2 * x0) * n * 16), int((z - z0) / (z1 - z0) * n * 16)] for x, z in P], np.int32)
    for P, wd in strokes: P = smooth(np.array(P, 'f'), 60) if len(P) > 1 else np.array([P[0], P[0]], 'f'); cv2.polylines(im, [q(P)], False, 1.0, max(1, int(wd / (2 * x0) * n)), cv2.LINE_AA, 4)
    no = lambda sg: (lambda a: (a - a.mean()) / a.std())(cv2.GaussianBlur(rg.normal(0, 1, (n, n)).astype('f'), (0, 0), sg)); im = np.clip((cv2.GaussianBlur(im, (0, 0), 6) - .5 + .10 * no(5)) * 5 + .5, 0, 1) * np.clip(.90 + .10 * no(3) + .07 * no(30), .45, 1); px = np.repeat(im[..., None], 4, 2).astype('f'); px[..., 3] = 1
    b = bpy.data.images.new(name, n, n, float_buffer=True, is_data=True); b.pixels.foreach_set(px.ravel()); b.pack(); e = s.j('l-eye'); nt, N, L = nodes(s.skinmat); p = nt.nodes['Principled BSDF']; a = N('ShaderNodeAttribute'); a.attribute_name = 'rp'; x = N('ShaderNodeSeparateXYZ'); L(a.outputs['Vector'], x.inputs[0])
    t = N('ShaderNodeTexImage'); t.image = b; t.extension = 'CLIP'; L(xyz(N, L, math_(N, L, 'MULTIPLY_ADD', x.outputs[0], 1 / (2 * x0), .5), math_(N, L, 'MULTIPLY_ADD', x.outputs[2], 1 / (z1 - z0), -(e.z + z0) / (z1 - z0)), 0.0), t.inputs[0]); f = math_(N, L, 'MULTIPLY', lum(N, L, t.outputs[0]), math_(N, L, 'LESS_THAN', x.outputs[1], -.05)); q_ = p.inputs['Base Color']; L(cmix(N, L, math_(N, L, 'MULTIPLY', f, k), q_.links[0].from_socket, tuple(srgb(col))), q_); r = p.inputs['Roughness']; (L(cmix(N, L, f, r.links[0].from_socket, (.85, .85, .85)), r) if r.links else None)
def urdhva3(s):   # Vaishnava: a white U from the bridge of the nose, a red line inside
    mark(s, [([(-.0072, .056), (-.0068, .044), (-.0056, .032), (0, .025), (.0056, .032), (.0068, .044), (.0072, .056)], .0024)], '#f4ecdc', name='tilw'); mark(s, [([(0, .033), (0, .043), (0, .054)], .0026)], '#c01420', name='tilr')
def tripundra3(s):   # three lines of ash across the forehead, a red dot
    mark(s, [([(-.030, z - .0015), (-.015, z + .0004), (0, z + .0010), (.015, z + .0004), (.030, z - .0015)], .0042) for z in (.030, .038, .046)], '#e9e4da', k=.80, x0=.040, name='tilash'); mark(s, [([(0, .0385), (0, .0386)], .0062)], '#b01218', name='tilr')
def petalmat():
    m = wear.cloth('petal', .55); p = m.node_tree.nodes['Principled BSDF']; p.inputs['Subsurface Weight'].default_value = .35; p.inputs['Subsurface Scale'].default_value = .002; p.inputs['Sheen Weight'].default_value = .25; p.inputs['Roughness'].default_value = .55; return m
def bloom(kind, c, nr, R, rg):   # one flower: petals in rings, opening from a tight heart -> points, faces, colours
    u = nr.orthogonal().normalized(); v = nr.cross(u); V, F, C = [], [], []; KIND = dict(marigold=(((.10, 5), (.30, 9), (.52, 13), (.76, 17), (1.0, 21)), ('#e85a04', '#ffb11a'), .44, .30), jasmine=(((.55, 5), (1.0, 6)), ('#f3ead0', '#fffaf0'), .16, .50), rose=(((.16, 4), (.40, 6), (.70, 8), (1.0, 9)), ('#7a0412', '#d8142c'), .52, .62))[kind]; (rings_, (c0, c1), up, wide) = KIND; c0, c1 = srgb(c0), srgb(c1)
    for j, (rr, n) in enumerate(rings_):
        for i in range(n):
            a = (i + .5 * (j % 2) + rg.uniform(-.16, .16)) / n * math.tau; L_ = R * (.42 + .62 * rr) * rg.uniform(.9, 1.08); W_ = R * wide * (.55 + .5 * rr); lift = (1 - rr) * 1.18 + .10 + rg.uniform(-.06, .06); d = u * math.cos(a) + v * math.sin(a); t = u * -math.sin(a) + v * math.cos(a); q = len(V)
            for k in range(4):
                b = k / 3; s_ = L_ * b; el = lift * (1 - .35 * b); p0 = c + d * (s_ * math.cos(el) + R * .06) + nr * (s_ * math.sin(el) + R * up * (1 - rr) * .5); w = W_ * (math.sin(math.pi * min(.92, .16 + .72 * b)) ** .8); ruf = R * .05 * rg.uniform(-1, 1) * b
                for m in (-1, 0, 1): V.append(p0 + t * (w * .5 * m) + nr * (abs(m) * R * .07 * b + ruf * m)); C.append(tuple(x + (y - x) * min(1, b * (.45 + .75 * rr)) for x, y in zip(c0, c1)))
            F += [[q + 3 * k + m, q + 3 * k + m + 1, q + 3 * k + m + 4, q + 3 * k + m + 3] for k in range(3) for m in (0, 1)]
    return V, F, C
def vanamala(s, drop=.34, R=.0170, side=.112, seed=5):
    """Krishna's garland of forest flowers: marigold, jasmine and rose threaded one against the next, tulsi leaves between"""
    rg = np.random.default_rng(seed); P = neckpath(s, drop, R * .8, side); n = len(P); D_ = [(P[(i + 1) % n] - P[i]).length for i in range(n)]; T = sum(D_); V, F, C = [], [], []; m = petalmat(); N_ = int(T / (R * 1.30)); order = ('marigold', 'marigold', 'jasmine', 'rose', 'marigold', 'jasmine'); ax = lambda p: Vector((0, -.02, p.z - .05)); acc = 0; k = 0; at = []
    for i in range(n):
        while k * T / N_ <= acc + D_[i] and k < N_: at.append(P[i].lerp(P[(i + 1) % n], (k * T / N_ - acc) / max(1e-6, D_[i]))); k += 1
        acc += D_[i]
    for i, p in enumerate(at):
        nr = (p - ax(p)).normalized(); nr = (nr + Vector(rg.normal(0, .16, 3))).normalized(); kd = order[i % 6]; v, f, c = bloom(kd, p, nr, R * dict(marigold=1.0, jasmine=.92, rose=.95)[kd] * rg.uniform(.93, 1.08), rg); q = len(V); V += v; F += [[x + q for x in y] for y in f]; C += c
        tg = (at[(i + 1) % len(at)] - at[i - 1]).normalized(); sd = tg.cross(nr).normalized()
        for z in (-1, 1):   # a leaf on each side
            if rg.random() < .35: continue
            d = (sd * z + tg * rg.uniform(-.5, .5) + nr * -.10).normalized(); w = d.cross(nr).normalized(); L_ = R * rg.uniform(1.2, 1.7); q = len(V); g = srgb('#2f7d2c'); g2 = srgb('#6fb043'); b0 = p - nr * R * .10 + d * R * .30
            for j in range(5): b = j / 4; r_ = L_ * .24 * math.sin(math.pi * min(.97, .08 + b * .9)); o = b0 + d * L_ * b - nr * (.25 * L_ * b * b); V += [o + w * r_ + nr * r_ * .3, o, o - w * r_ + nr * r_ * .3]; C += [g, g2, g]
            F += [[q + 3 * j + e, q + 3 * j + e + 1, q + 3 * j + e + 4, q + 3 * j + e + 3] for j in range(4) for e in (0, 1)]
    return s.add('flower', V, F, m, 'near', solid=0, sub=1, cols=C)
def feather3(s, x=.010, h=.215, lean=.055):
    """the peacock feather, made of its own threads: loose green barbs along the quill, the eye in rings of bronze, turquoise and deep blue"""
    z0 = s.zb + .055; b = Vector((x, -.128, z0)); tip = b + Vector((lean, .045, h)); ax = (tip - b).normalized(); sd = Vector((1, .12, 0)); sd = (sd - ax * sd.dot(ax)).normalized(); fr = ax.cross(sd); fr = fr if fr.y < 0 else -fr; rg = np.random.default_rng(8); H_ = (tip - b).length; ce = H_ * .80; Z = {k: [] for k in 'abcde'}
    P = lambda u, v, o=0.0: b + ax * u + sd * v + fr * o; iri = lambda n, c, m=.45, r=.34: mat(n, c, r, m)
    def zone(u, v): d = math.hypot((u - ce) / (H_ * .175), v / (H_ * .130)); return 'e' if d < .34 and not (u > ce + H_ * .02 and abs(v) < .004) else 'd' if d < .60 else 'c' if d < .84 else 'b' if d < 1.04 else 'a'
    s.strands('quill', [[P(H_ * .90 * k / 14, .003 * math.sin(k / 4)) for k in range(15)]], .0016, mat('quillm', '#e2d6a8', .4), 'head')
    for i in range(1500):
        u0 = H_ * (.06 + .84 * (i / 1500) ** .82); q = 1 if i % 2 else -1; near = math.exp(-((u0 - H_ * .70) / (H_ * .20)) ** 2); L_ = H_ * (.10 + .20 * near) * rg.uniform(.75, 1.12) * (1 if u0 > H_ * .3 else .55 + u0 / H_); a0 = math.radians(rg.uniform(26, 40) + 20 * near); cv = rg.uniform(.35, .8); of = rg.uniform(-.0025, .0025); pts = []
        for k in range(12): t = k / 11; a = a0 - cv * t; pts.append((u0 + L_ * (t * math.cos(a)), q * L_ * t * math.sin(a) * (1 - .10 * t)))
        run = []; last = None
        for uv in pts:
            z = zone(*uv)
            if last and z != last: run.append(uv); (Z[last].append(run) if len(run) > 1 else None); run = []
            run.append(uv); last = z
        if len(run) > 1: Z[last].append(run)
        for r_ in Z.values():
            for j in range(len(r_)):
                if isinstance(r_[j][0], tuple): r_[j] = [P(u, v, of + .006 * math.sin(math.pi * min(1, abs(v) / (H_ * .16)))) for u, v in r_[j]]
    for k, n_, c in (('a', 'featga', '#3f8f34'), ('b', 'featgb', '#86a83a'), ('c', 'featgc', '#b06a1c'), ('d', 'featgd', '#0fa3a8'), ('e', 'featge', '#171d8c')): s.strands('barb', Z[k], .00052, iri(n_, c), 'head')
def bansuri(s, c=(-.045, .045), d=(-.80, -.04, .46), L_=.44, r=.0098):
    """the bamboo flute pushed into the sash: honey cane with darker knots, six finger holes and a mouth hole, bound with red thread and gold"""
    top = s.top; h, _ = s.cast((c[0], -.6, top + c[1]), (0, 1, 0), .032); C_ = h or Vector((c[0], -.16, top + c[1])); ax = Vector(d).normalized(); u = ax.orthogonal().normalized(); v = ax.cross(u); cane = mat('cane', '#c98f3e', .38); K = 90; n = 24; V = []; f_ = Vector((0, -1, .15)); f_ = (f_ - ax * f_.dot(ax)).normalized()
    for k in range(K + 1): t = k / K; kn = sum(math.exp(-((t - q) / .010) ** 2) for q in (.22, .58, .93)); V += [C_ + ax * L_ * (t - .5) + (u * math.cos(a) + v * math.sin(a)) * r * (1 + .10 * kn) for a in [i / n * math.tau for i in range(n)]]
    s.add('flute', V, [[k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i] for k in range(K) for i in range(n)], cane, 'root', solid=.0022)
    for t in [.30 + .062 * i for i in range(6)] + [.80]: s.balls('hole', [C_ + ax * L_ * (t - .5) + f_ * r * .97], .0028, mat('holem', '#120804', .9), 'root', sc=(1, 1, 1), seg=10)
    ring = lambda t, k=26, o=.0010: [C_ + ax * L_ * (t - .5) + (u * math.cos(a) + v * math.sin(a)) * (r + o) for a in [i / k * math.tau for i in range(k)]]
    for t0, m, w in ((.045, s.kit['gold'], .0022), (.10, mat('thread', '#a80f1e', .7), .0013), (.108, mat('thread', '#a80f1e', .7), .0013), (.116, mat('thread', '#a80f1e', .7), .0013), (.70, mat('thread', '#a80f1e', .7), .0013), (.708, mat('thread', '#a80f1e', .7), .0013), (.955, s.kit['gold'], .0022)): s.trim('fring', ring(t0), w, m, w * .5, 'root')
def rudraksha():   # brown seeds with deep, crooked grooves
    m = mat('seed', '#6b3014', .55); nt, N, L = nodes(m); p = nt.nodes['Principled BSDF']; tc = N('ShaderNodeTexCoord'); w = N('ShaderNodeTexVoronoi'); w.feature = 'DISTANCE_TO_EDGE'; w.inputs['Scale'].default_value = 330; w.inputs['Randomness'].default_value = 1; L(tc.outputs['Object'], w.inputs['Vector']); h = sm_(N, L, w.outputs['Distance'], .02, .22); L(cmix(N, L, h, tuple(srgb('#2a0f06')), tuple(srgb('#8a4420'))), p.inputs['Base Color']); b = N('ShaderNodeBump'); b.inputs['Strength'].default_value = 1; b.inputs['Distance'].default_value = 1; L(math_(N, L, 'MULTIPLY', h, .0011), b.inputs['Height']); L(b.outputs[0], p.inputs['Normal']); return m
def seedbands(s, seed):   # bead bands on the arms and wrists
    for q in 'lr':
        a, e, h = s.j(q + '-shoulder'), s.j(q + '-elbow'), s.j(q + '-hand')
        for c, ax, r in ((a.lerp(e, .6), e - a, .0065), (e.lerp(h, .93), h - e, .006)): ax = ax.normalized(); u = ax.orthogonal().normalized(); v = ax.cross(u); L_ = [s.cast(c + (u * math.cos(t) + v * math.sin(t)) * .08, -(u * math.cos(t) + v * math.sin(t)), r * .6)[0] for t in [k / 40 * math.tau for k in range(40)]]; s.trim('band', [p for p in L_ if p], r, seed, r * 1.85, 'one', seg=14)
