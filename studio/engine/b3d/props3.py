"""Pieces the realistic figures wear or carry: painted forehead marks, a garland of real flowers, the peacock feather, the bamboo flute, rudraksha beads, a sage's combed hair."""
from look3 import *
SPLIT.update(combed=(16, .0024, .000060, 26, .0007), wrap=(34, .0021, .000060, 34, .0006), beard=(14, .0026, .000052, 24, .0016))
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
def mani3(s, up=.054, r=.0072, tall=1.25, glow=.9, col='#cfe4ff'):   # the jewel Ashwatthama was born with: no gold setting, half sunk where the forehead meets the hair, a soft light from inside. up = metres above the eye
    m = mat('mani', col, .05); nt = m.node_tree; p = nt.nodes['Principled BSDF']; p.inputs['Coat Weight'].default_value = 1; p.inputs['Subsurface Weight'].default_value = .6; p.inputs['Subsurface Radius'].default_value = (.004, .005, .006); w = nt.nodes.new('ShaderNodeLayerWeight'); w.inputs[0].default_value = .45; k = nt.nodes.new('ShaderNodeMapRange'); k.inputs['From Min'].default_value = 0; k.inputs['From Max'].default_value = .8; k.inputs['To Min'].default_value = glow; k.inputs['To Max'].default_value = glow * .12
    nt.links.new(w.outputs['Facing'], k.inputs[0]); nt.links.new(k.outputs[0], p.inputs['Emission Strength']); p.inputs['Emission Color'].default_value = (*srgb('#3f8cff'), 1); s.mani = k
    h, n = s.cast(Vector((0, -.6, s.j('l-eye').z + up)), Vector((0, 1, 0)), dist=1.0); s.balls('mani', [h - n * r * .22], r, m, 'head', sc=(1, .62, tall), seg=40); return h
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
def vanamala(s, drop=.40, R=.0170, side=.098, seed=5):
    """Krishna's garland of forest flowers: marigold, jasmine and rose threaded one against the next, tulsi leaves between"""
    rg = np.random.default_rng(seed); P = neckpath(s, drop, R * .8, side, long=True); n = len(P); D_ = [(P[(i + 1) % n] - P[i]).length for i in range(n)]; T = sum(D_); V, F, C = [], [], []; m = petalmat(); N_ = int(T / (R * 1.30)); order = ('rose', 'marigold', 'rose', 'jasmine', 'rose', 'marigold'); ax = lambda p: Vector((0, -.02, p.z - .05)); acc = 0; k = 0; at = []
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
    for k, n_, c in (('a', 'featga', '#1f6b3c'), ('b', 'featgb', '#5f8f34'), ('c', 'featgc', '#b06a1c'), ('d', 'featgd', '#0fa3a8'), ('e', 'featge', '#171d8c')): s.strands('barb', Z[k], .00052, iri(n_, c), 'head')
def bansuri(s, c=(-.090, .060), d=(-.80, -.04, .50), L_=.40, r=.0092):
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
def woodmat(name='bowwood', c0='#1f0d05', c1='#6b3312'):   # dark oiled wood with a long grain
    m = mat(name, c1, .32); nt, N, L = nodes(m); p = nt.nodes['Principled BSDF']; a = N('ShaderNodeTexCoord'); mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1, .06); L(a.outputs['Object'], mp.inputs[0]); n = noise_(N, L, mp.outputs[0], 160, 5); L(cmix(N, L, sm_(N, L, n, .32, .68), tuple(srgb(c0)), tuple(srgb(c1))), p.inputs['Base Color']); b = N('ShaderNodeBump'); b.inputs['Strength'].default_value = .6; b.inputs['Distance'].default_value = 1; L(math_(N, L, 'MULTIPLY', n, .0008), b.inputs['Height']); L(b.outputs[0], p.inputs['Normal']); p.inputs['Coat Weight'].default_value = .5; p.inputs['Coat Roughness'].default_value = .18; return m
def tube(s, name, pts, rad, m, bone, n=20, flat=1.0, side=None):   # a rod through points; rad(t) = its thickness along the way
    V = []; K = len(pts) - 1; F = [[k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i] for k in range(K) for i in range(n)]; u = None
    for k, p in enumerate(pts):
        d = (pts[min(K, k + 1)] - pts[max(0, k - 1)]).normalized(); u = (u - d * u.dot(d)).normalized() if u else ((side - d * side.dot(d)).normalized() if side else d.orthogonal().normalized()); v = d.cross(u); r = rad(k / K); V += [p + (u * math.cos(a) * flat + v * math.sin(a)) * r for a in [i / n * math.tau for i in range(n)]]
    return s.add(name, V, F, m, bone)
def gandiva3(s, back=.080, bone='spine01', bow=True):
    """Arjuna's great bow across the back, dark wood bound and tipped with worked gold, and a golden quiver over the right shoulder with feathered arrows"""
    g = kit(s); sh = g['sh']; y = s.cast((0, .6, sh.z - .12), (0, -1, 0))[0].y + back; C = Vector((.02, y, sh.z - .10)); a = Vector((.60, .04, .80)).normalized(); b = a.cross(Vector((0, 1, 0))).normalized(); L_ = .74; K = 120; gold, gold2 = g['gold'], g['gold2']
    def q(u): x = abs(u); return C + a * (u * L_) + b * (.150 * math.cos(u * math.pi * .60) - .085 * max(0, x - .74) ** 1.3 / .26 ** 1.3) + Vector((0, .02, 0))
    pts = [q(-1 + 2 * k / K) for k in range(K + 1)]; R = lambda t: .0175 * (1 - .52 * abs(t - .5) * 2) * (1.18 if abs(t - .5) < .055 else 1);
    if bow:   # bow=False: only the quiver (the bow is in his hands, bow3.py)
        tube(s, 'bow', pts, R, woodmat(), bone)
        for i, j in ((0, 9), (26, 31), (38, 41), (54, 66), (79, 82), (89, 94), (111, 120)): seg = pts[i:j + 1]; m0 = (i + j) / 2; tube(s, 'guard', seg, lambda t, i=i, j=j: R((i + (j - i) * t) / K) + .0022 + .0016 * math.sin(t * math.pi) ** .5, gold, bone); [s.trim('rim', [pts[e] + (lambda d: (lambda u, v: u * math.cos(z) * (R(e / K) + .0030) + v * math.sin(z) * (R(e / K) + .0030))(d.orthogonal().normalized(), d.cross(d.orthogonal().normalized())))((pts[min(K, e + 1)] - pts[max(0, e - 1)]).normalized()) for z in [w / 30 * math.tau for w in range(30)]], .0022, gold2, .0014, bone) for e in (i, j)]
        for e, f in ((0, 4), (K, K - 4)): d = (pts[e] - pts[f]).normalized(); s.balls('tip', [(pts[e] + d * .010, .0115), (pts[e] + d * .024, .0070), (pts[e] + d * .034, .0040)], .01, gold, bone, seg=18)
        s.strands('string', [[pts[3].lerp(pts[-4], k / 10) for k in range(11)]], .0011, mat('bowstring', '#efe6cc', .6), bone)
    c = Vector((-.115, y + .012, sh.z - .24)); d = Vector((-.24, .03, 1)).normalized(); u_ = Vector((1, 0, .24)).normalized(); v_ = d.cross(u_); n = 48; prof = [(0, 0), (0, .034), (.012, .040), (.10, .041), (.30, .047), (.375, .051), (.385, .056), (.400, .056), (.400, .046), (.30, .042)]; F_ = [[k * n + t, k * n + (t + 1) % n, (k + 1) * n + (t + 1) % n, (k + 1) * n + t] for k in range(len(prof) - 1) for t in range(n)]
    s.add('guard', [c + d * z + (u_ * math.cos(t / n * math.tau) + v_ * math.sin(t / n * math.tau)) * r for z, r in prof for t in range(n)], F_, gold, bone)
    for z, rr in ((.030, .043), (.14, .0445), (.27, .0480), (.365, .0525)): s.trim('rim', [c + d * z + (u_ * math.cos(t / 60 * math.tau) + v_ * math.sin(t / 60 * math.tau)) * rr for t in range(60)], .0032, gold2, .0022, bone)
    for t in range(10): s.balls('armg', [c + d * .205 + (u_ * math.cos(t / 10 * math.tau) + v_ * math.sin(t / 10 * math.tau)) * .0470], .0062, g['ruby'] if t % 2 else g['green'], bone, seg=12)
    A = []; Fv, Ff, Fc = [], [], []; rg = np.random.default_rng(2); w0, w1 = srgb('#f4efe2'), srgb('#5a3820')
    for i in range(12):
        t = i * 2.4; r = .036 * math.sqrt((i + .5) / 12); p = c + d * .28 + (u_ * math.cos(t) + v_ * math.sin(t)) * r; e = p + (d + (u_ * math.cos(t) + v_ * math.sin(t)) * .05) * (.265 + .045 * rg.random()); A.append([p.lerp(e, k / 5) for k in range(6)]); s.balls('nock', [e], .0036, mat('nockm', '#a5151e', .5), bone, seg=8); ph = rg.uniform(0, 2)
        for w in range(3):   # three vanes, each cut to a leaf, brown near the shaft end
            o = u_ * math.cos(ph + w * math.tau / 3) + v_ * math.sin(ph + w * math.tau / 3); k0 = len(Fv)
            for k in range(9): b_ = k / 8; hgt = .0165 * math.sin(math.pi * min(.96, .10 + b_ * .82)) ** .7; z = -.010 - .088 * b_; Fv += [e + d * z + o * .002, e + d * (z + .010) + o * (hgt * .55), e + d * (z + .020) + o * hgt]; cc = tuple(x + (y_ - x) * (.15 if int(b_ * 5) % 2 else .80) for x, y_ in zip(w0, w1)); Fc += [cc, cc, cc]
            Ff += [[k0 + 3 * k + e_, k0 + 3 * k + e_ + 1, k0 + 3 * k + e_ + 4, k0 + 3 * k + e_ + 3] for k in range(8) for e_ in (0, 1)]
    s.strands('arrow', A, .0026, mat('shaft', '#c79a58', .45), bone); s.add('fletch', Fv, Ff, petalmat(), bone, solid=0, cols=Fc)
def elder3(s, r=.025, long=.17, hl=(.086, .092, .084, .046, .008, .010, -.04, -.075), n=2300, seed=3, dens=4, fine=.0016, at=(0, .006, .72), only=False, soft=.004, jit=.011):   # soft = how slowly the hair thins out toward the forehead (m)
    """an old sage: thin white hair combed back from a high, receding hairline into a small knot; a beard that is short beside the ears, long at the chin, and falls to a soft point on the chest"""
    from hair3 import beardmask, mid_, fine_, mouth
    g = kit(s); m = g['hairm']; s.hl, s.hln = (s.hl, s.hln) if only and hasattr(s, "hl") else (hl, 9000); ez = g['eye'].z; C = Vector((0, -.045, ez + .03)); HL = lambda t: np.interp(t, (0, 25, 50, 66, 78, 95, 115, 180), hl); rg = np.random.default_rng(seed); S_ = s.group('scalp'); top = max(p.z for p in S_); K = Vector((at[0], at[1], top + r * at[2])); P = []; stray = 0; s.eyebrows.hide_render = True
    for p in [] if only else S_ * dens:
        p = p + Vector(rg.uniform(-jit, jit, 3)); t = abs(math.degrees(math.atan2(p.x, -(p.y + .045))))
        if p.z < ez + HL(t) + rg.exponential(soft): continue
        a = (p - C).normalized(); b = (K - C).normalized(); hh = rg.uniform(.0006, .0046); L = []
        for k in range(12): d = a.lerp(b, (k / 11) ** 1.1).normalized(); h, _ = s.cast(C + d * .5, -d, .0005 + hh * min(1, k / 3)); L.append(h if h else C + d * .12)
        if max((q - C).length for q in L) < .150: P.append(L)   # from low on the neck the ray can meet the shoulder first: such a hair would stretch across the air
        else: stray += 1
    if not only: print('combed hairs', len(P), 'left out', stray)   # only=True: just the long beard, for an old king under his crown
    if not only:
        s.strands('combed', P, fine, m); s.balls('knot', [K], r, m, 'head', sc=(1, 1, .92), seg=24); W_ = []; random.seed(seed)
        for i in range(80): a0 = random.random() * 6.3; inc = random.uniform(-.5, .5); W_.append([K + (Euler((inc, inc * .7, a0)).to_matrix() @ Vector((math.cos(k / 14 * 3.4), math.sin(k / 14 * 3.4), .9 * math.sin(inc * 2 + k / 14 * 2 - 1)))).normalized() * r * 1.03 for k in range(15)])
        s.strands('wrap', W_, .0018, m)
    if not long: return   # long=0: only the combed hair and the knot (a young man's topknot), no beard
    f = beardmask(s); tr = fine_(s); chin = min((p for p in (s.co[i] for i in s.bidx) if abs(p.x) < .004 and ez - .125 < p.z < ez - .085), key=lambda p: p.y)
    fs = [q for q in s.b.data.polygons if all(s.isb[i] for i in q.vertices) and ez - .20 < mid_(s, q).z < ez and mid_(s, q).y < .03]; _, _, lo, mc, _ = mouth(s); free = lambda p: abs(p.x) > mc + .010 or p.z < float(np.min(lo)) - .005   # long hair never starts at the lips: only the moustache grows there
    w = np.array([q.area * f(mid_(s, q)) * free(mid_(s, q)) for q in fs]); P = []
    for i in rg.choice(len(fs), n, p=w / w.sum()):
        v = [s.co[j] for j in fs[i].vertices]; z = rg.dirichlet([1] * len(v)); c = sum((a * float(b) for a, b in zip(v, z)), Vector()); h = tr.find_nearest(c); c, nn = h[0], h[1]
        if not free(c): continue
        q = math.exp(-((math.hypot(c.x / .050, max(0, c.z - chin.z) / .060)) / .75) ** 2); ln = long * (.05 + .95 * q) * rg.uniform(.78, 1.06); d0 = Vector((c.x * 1.2, .06 * (1 - q), -1)); d0 = (d0 - nn * d0.dot(nn)).normalized(); ph, dx, L = rg.random() * 6, rg.normal(0, .004), []
        for k in range(12):
            a = k / 11; p = c + (d0 * (1 - min(1, a * 2)) + Vector((0, 0, -1)) * min(1, a * 2)) * ln * a + nn * (.0022 + .0105 * q) * math.sin(min(1, a * 1.7) * math.pi / 2) + Vector((dx * a + .0030 * q * math.sin(a * 7 + ph) * a, -.010 * q * math.sin(a * 2.2), 0)); p.x *= 1 - .66 * q * a ** 1.3; p.y = p.y + (chin.y - .006 - p.y) * .75 * q * a
            if a > .15 and q > .25: o, _ = s.cast((p.x, -.6, p.z), (0, 1, 0)); p.y = min(p.y, o.y - .004 - .010 * q * rg.random()) if o else p.y
            L.append(p)
        P.append(L)
    s.beard = s.strands('beard', P, .00095, m); s.facial.append(s.beard)
def turban3(s, col='#b3202c', gem=True, z0=.040, wraps=9, band=False, knot=1):
    """a knotted turban (ushnisha), as nearly every man wears in the reliefs of Bharhut and Sanchi: cloth ropes wound round the head, each at its own slant, a knot at one side. band=True: one flat cloth tied round the brow"""
    g = kit(s); ez = s.j('l-eye').z; C = Vector((0, -.045, 0)); N_ = 72; top = max(p.z for p in s.group('scalp')); m = [mat('turb%d' % i, '#%02x%02x%02x' % tuple(min(255, int(int(col[j:j + 2], 16) * k)) for j in (1, 3, 5)), .72) for i, k in enumerate((1.0, .84, 1.14))]
    def r_(t, z): d = Vector((math.sin(t), -math.cos(t), 0)); p, _ = s.cast(Vector((C.x, C.y, z)) + d * .4, -d); return (p - Vector((C.x, C.y, p.z))).length if p else .05
    if band:
        L = lambda t: ez + .036 + .006 * math.cos(t)
        def f(u, v): t = u * math.tau; z = L(t) + (v - .5) * .030; return Vector((math.sin(t), -math.cos(t), 0)) * (max(r_(t, z), .07) + .0045 + .0012 * math.sin(v * 9 + 2 * math.sin(t * 3))) + Vector((C.x, C.y, z))
        s.grid('turb', f, 120, 10, m[0], 'head', .002, 1); return
    H = top - ez - z0 + .028
    for k in range(wraps):
        a = k / (wraps - 1); q = -1 if k % 2 else 1; tilt = q * .016 * (1 - .6 * a); P_ = []
        for i in range(N_ + 1):
            t = i / N_ * math.tau + math.pi; z = ez + z0 + H * a ** .9 + tilt * math.sin(t) + .010 * (1 - math.cos(t)) * .5 * (1 - a); rr = max(r_(t, min(z, top - .030)) * math.sqrt(max(.03, 1 - a ** 3.2)), .012) + .010 + .010 * math.sin(math.pi * min(1, a * 1.3)); P_.append(Vector((C.x + math.sin(t) * rr, C.y - math.cos(t) * rr, z)))
        tube(s, 'turb', P_, lambda u, k=k: .0175 * (1 + .10 * math.sin(u * 40 + k)), m[k % 3], 'head', n=18, flat=1.0)
    s.balls('turbtop', [Vector((C.x, C.y, top + .012))], .052, m[1], 'head', sc=(1.25, 1.35, .55), seg=28)
    if knot: K = Vector((knot * .072, C.y - .050, ez + z0 + H * .62)); s.balls('turbknot', [K], .024, m[2], 'head', sc=(1, 1, .9), seg=24)
    if gem: p, nr = s.cast((0, -.6, ez + z0 + .030), (0, 1, 0), .020); s.sun('brooch', p + Vector((0, -.012, 0)), (0, -1, .15), .017, g['gold'], g['ruby'], 'head', 12)
