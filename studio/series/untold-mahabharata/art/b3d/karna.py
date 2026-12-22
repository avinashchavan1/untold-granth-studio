"""Karna in 3D. Approved colours kept: wheat skin, golden kavacha + sun kundala, yellow dhoti, crimson sash/cloth, moustache + light stubble (option A)."""
from wear import *
def tuck(s):   # hair goes behind the ears and off the cheeks
    ez = s.j('l-eye').z
    for v in s.hair.data.vertices:
        c = v.co; k = min(1, max(0, (ez + 0.035 - c.z) / 0.05)); lim = -0.012
        if c.y < lim + 0.02: c.y += (lim + 0.02 + 0.25 * (c.y - lim - 0.02) - c.y) * k
        if c.z < ez: c.x *= 1 - 0.12 * k
    s.eyebrows.hide_render = True; import bmesh; bm = bmesh.new(); bm.from_mesh(s.hair.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < ez + 0.005], context='VERTS'); bm.to_mesh(s.hair.data); bm.free()   # only the hair on the head; the length is our own locks
    q = s.hair.modifiers.new('sub', 'SUBSURF'); q.levels = q.render_levels = 1
def locks(s, m, zb):   # long wavy locks: they start under the crown, lie on the head, fall behind the ears to the shoulders
    random.seed(7); P = []; sh = s.j('l-shoulder').z; ez = s.j('l-eye').z
    for i in range(170):
        t = math.radians(84 + 192 * random.random()); lay = random.random(); ph = random.random() * 6.3; ln = 0.10 + 0.07 * random.random(); path = []; d = Vector((math.sin(t), -math.cos(t), 0)); z0 = zb + 0.008; z1 = sh - ln; last = None
        for k in range(18):
            a = k / 17; z = z0 + (z1 - z0) * a; p, _ = s.cast(Vector((0, -0.045, z)) + d * 0.4, -d, dist=0.39); r0 = (p - Vector((0, -0.045, z))).length if p else 0.08
            if z < sh + 0.11: r0 = min(r0, last + 0.004) if last else r0
            r = max(r0, (last or r0) - 0.0015); last = r; rr = r + 0.004 + 0.012 * lay * min(1, a * 5) + 0.016 * math.sin(a * 2.6) + 0.0085 * math.sin(a * 12 + ph * 0.35) * min(1, a * 2); tt = t + 0.06 * math.sin(a * 8 + ph) * a; p = Vector((math.sin(tt) * rr, -0.045 - math.cos(tt) * rr, z)); p.y = max(p.y, -0.052 + 0.075 * min(1, a * 3.5))
            q = s.kd.find(p); c = s.co[q[1]]
            if z < sh + 0.09: h, _ = s.cast((p.x, 0.6, z), (0, -1, 0)); p.y = max(p.y, h.y + 0.006 + 0.014 * lay) if h else p.y
            path.append(p)
        P.append(path)
    o = s.strands('locks', P, 0.0046, m); o.vertex_groups.clear(); A, B_ = o.vertex_groups.new(name='head'), o.vertex_groups.new(name='spine01')
    for i, v in enumerate(o.data.vertices): w = min(1, max(0, (v.co.z - sh - 0.0) / (ez - 0.05 - sh))); w = w * w * (3 - 2 * w); A.add([i], w, 'REPLACE'); B_.add([i], 1 - w, 'REPLACE')
    return o
def karna():
    s = Body(dict(gender=1.0, age=0.53, muscle=0.86, weight=0.52, proportions=0.95, height=0.64, cupsize=0.5, firmness=0.5, race=dict(asian=0.14, caucasian=0.68, african=0.18)),
        [('head/head-fat-decr', 0.45), ('head/head-oval', 0.25), ('chin/chin-width-incr', 0.12), ('chin/chin-prominent-incr', 0.3), ('chin/chin-bones-incr', 0.35), ('LR:cheek/{}-cheek-bones-incr', 0.35), ('LR:cheek/{}-cheek-volume-decr', 0.25), ('nose/nose-hump-incr', 0.3), ('nose/nose-greek-incr', 0.25), ('nose/nose-width1-decr', 0.2),
         ('LR:eyes/{}-eye-scale-incr', 1.0), ('LR:eyes/{}-eye-height2-incr', 0.6), ('LR:eyes/{}-eye-corner2-up', 0.3), ('mouth/mouth-lowerlip-volume-incr', 0.3), ('torso/torso-vshape-incr', 0.5), ('LR:arms/{}-upperarm-shoulder-muscle-incr', 0.5), ('neck/neck-scale-horiz-incr', 0.25)],
        tone='#b5825a', keep=0.75, hair='long01', brow='eyebrow006', stubble=0.3); tuck(s)
    gold = mat('gold', '#e2a83c', 0.27, 1.0); gold2 = mat('gold2', '#b9782a', 0.36, 1.0); ruby = mat('ruby', '#c01420', 0.08, 0.0); ruby.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = 1; amber = mat('amber', '#e0480c', 0.08); green = mat('green', '#0c7a50', 0.08); pearl = mat('pearl', '#f4ead8', 0.2); hairm = mat('hairm', '#0c0809', 0.45)
    J = s.j; eye = J('l-eye'); sh = J('l-shoulder'); arm = lambda i: sum(w for k, w in s.W[i].items() if s.bones.get(k, '').startswith(('upperarm', 'lowerarm', 'wrist', 'finger', 'metac')))
    cz = J('spine-1').z; wz = J('spine-4').z - 0.02; tights = s.gi['helper-tights']; T = lambda i: tights in s.W[i]
    # --- kavacha: breastplate, rows of scales, collar, sun
    neck = lambda c: c.z < sh.z + 0.085 - (0.125 * max(0, 1 - (abs(c.x) / 0.115) ** 1.6) if c.y < -0.03 else 0.03 * max(0, 1 - abs(c.x) / 0.1))
    A = s.take('plate', lambda i, c: T(i) and wz - 0.03 < c.z and neck(c) and arm(i) < 0.6 and abs(c.x) < sh.x + 0.02, gold, off=0.013, solid=0.004, sub=2, smooth=5)
    tr = BVHTree.FromPolygons([v.co for v in A.data.vertices], [p.vertices[:] for p in A.data.polygons]); V = []; F = []; rows = 11; zt = cz - 0.075
    for r in range(rows):
        z = wz + 0.0 + (zt - wz) * r / (rows - 1); n = 40
        for i in range(n):
            t = (i + 0.5 * (r % 2)) / n * math.tau; d = Vector((math.cos(t), math.sin(t) * 0.8, 0)).normalized(); p, nr = s.cast(Vector((0, -0.02, z)) + d * 0.5, -d, 0.0045, tree=tr)
            if p is None: continue
            nr = (nr if nr.dot(d) > 0 else -nr); up = (Vector((0, 0, 1)) - nr * nr.z).normalized(); a = up.cross(nr); q = len(V); w = 0.0165; h = 0.021
            pts = [(-1, 0.55), (-1, -0.25), (-0.72, -0.72), (0, -1.08), (0.72, -0.72), (1, -0.25), (1, 0.55)]; V += [p + a * x * w + up * y * h + nr * (0.0052 * (0.55 - y) * 0.62) for x, y in pts] + [p + up * -0.1 * h + nr * 0.0062]; F += [[q + k, q + (k + 1) % 7, q + 7] for k in range(7)]
    s.add('scales', V, F, gold2, 'near', smooth=False, solid=0.0012)
    s.ring('belly', (0, -0.02, zt + 0.018), (0, 0, 1), 0.02, gold, off=0.004, prof=[(-0.5, 0), (-0.4, 0.006), (0, 0.009), (0.4, 0.006), (0.5, 0)], bone='near', n=80, tree=tr)
    for L in s.edges: s.trim('trim', L, 0.0058, gold, 0.0075, lift=0.002)
    top_ = [L for L in s.edges if max(p.z for p in L) > sh.z + 0.02 and min(abs(p.x) for p in L) < 0.02 and max(p.z for p in L) > cz]; [s.trim('trimp', L, 0.0034, pearl, 0.0095, lift=0.006) for L in [[p + Vector((0, 0, -0.012)) for p in q] for q in top_[:1]]]
    p, nr = s.cast((0, -0.6, cz - 0.012), (0, 1, 0), 0.006, tree=tr); s.sun('sun', p, (0, -1, 0.12), 0.05, gold, amber, 'spine02', 16)
    for q in (-1, 1):   # engraved curls + rubies on the plate
        for r0, cx, zz in ((0.03, 0.085, cz + 0.02), (0.017, 0.12, cz + 0.055)):
            L = []
            for i in range(26): a = i / 25 * 5.2 + 0.4; rr = r0 * (1 - i / 32); x = q * (cx + math.cos(a) * rr); pp, _ = s.cast((x, -0.6, zz + math.sin(a) * rr), (0, 1, 0), 0.0046, tree=tr); L.append(pp) if pp else None
            s.strands('curl', [L], 0.0016, gold2, 'near')
    for q in (-1, 1):   # pauldrons
        S_ = 'L' if q > 0 else 'R'
        for k in range(3):
            c = Vector((q * (sh.x + 0.012 + 0.021 * k), sh.y - 0.002, sh.z + 0.014 - 0.03 * k)); V = []; F = []; n = 28; e = 9; ax = Vector((q * 0.78, -0.12, 0.62 - 0.16 * k)).normalized(); a = Vector((0, 1, 0)).cross(ax).normalized(); b_ = ax.cross(a)
            for i in range(e + 1):
                for t in range(n): ph = i / e * 1.22; V.append(c + (a * math.cos(t / n * math.tau) * 0.075 + b_ * math.sin(t / n * math.tau) * 0.088) * math.sin(ph) + ax * (0.066 * math.cos(ph) - 0.012))
            F = [[i * n + t, i * n + (t + 1) % n, (i + 1) * n + (t + 1) % n, (i + 1) * n + t] for i in range(e) for t in range(n)]; s.add('paul', V, F, gold, 'shoulder01.' + S_, solid=0.003); s.balls('paulb', V[e * n:], 0.0035, gold2, 'shoulder01.' + S_, seg=8)
            if k == 0: s.balls('paulg', [c + ax * 0.056], 0.014, ruby, 'shoulder01.' + S_, seg=18)
    # --- arm rings, bracelets, anklets
    for q in 'lr':
        S_ = q.upper(); a, e, h = J(q + '-shoulder'), J(q + '-elbow'), J(q + '-hand'); pr = [(-0.5, 0), (-0.45, 0.004), (-0.3, 0.004), (-0.24, 0.002), (0.24, 0.002), (0.3, 0.004), (0.45, 0.004), (0.5, 0)]
        s.ring('armlet', a.lerp(e, 0.62), e - a, 0.034, gold, prof=pr, dist=0.075); d = (e - a).normalized(); p, nr = s.cast(a.lerp(e, 0.62) + Vector((0, -0.4, 0)), (0, 1, 0), 0.008); s.balls('armg', [p], 0.011, ruby, 'one', seg=16)
        for t in (0.8, 0.88, 0.95): s.ring('kada', e.lerp(h, t), h - e, 0.013, gold if t != 0.88 else gold2, prof=[(-0.5, 0), (-0.3, 0.005), (0.3, 0.005), (0.5, 0)], dist=0.06)
        k, f = J(q + '-knee'), J(q + '-ankle'); s.ring('anklet', k.lerp(f, 0.95), f - k, 0.016, gold, prof=[(-0.5, 0), (-0.3, 0.006), (0.3, 0.006), (0.5, 0)], dist=0.09)
    # --- dhoti: yellow silk, crimson and gold border; a pleated front fan; crimson sash; the cloth behind
    Y, Yd, C, G = srgb('#e0a21c'), srgb('#a86a10'), srgb('#8c1220'), srgb('#e8b84a'); silk = cloth('silk', 0.48); top = J('pelvis').z + 0.03; hem = 0.2; sk = s.gi['helper-skirt']
    band = lambda v: C if 0.90 < v < 0.965 else G if v > 0.87 else Y
    legs = s.bvh(lambda i: s.isb[i] and arm(i) < 0.05); NA, NZ = 72, 30; Rr = []
    for k in range(NZ + 1):   # how far the cloth must stand off to clear the legs, smoothed round and down
        z = top + (hem - top) * k / NZ; row = []
        for i in range(NA): t = i / NA * math.tau; d = Vector((math.sin(t), -math.cos(t), 0)); p, _ = s.cast(Vector((0, -0.01, z)) + d * 0.9, -d, tree=legs); row.append((p - Vector((0, -0.01, z))).length + 0.004 + 0.012 * min(1, k / 6) if p else 0.1)
        for _ in range(3): row = [max(row[i], (row[i - 1] + row[(i + 1) % NA]) / 2) for i in range(NA)]
        for _ in range(6): row = [(row[i - 1] + 2 * row[i] + row[(i + 1) % NA]) / 4 + 0.0008 for i in range(NA)]
        Rr.append(row)
    for k in range(6, NZ + 1): Rr[k] = [max(a, b * 0.985) for a, b in zip(Rr[k], Rr[k - 1])]
    def rad(u, v): a = u % 1 * NA; i = int(a) % NA; f = a - int(a); b = min(v, 0.9999) * NZ; k = int(b); g = b - k; q = lambda k_: Rr[k_][i] * (1 - f) + Rr[k_][(i + 1) % NA] * f; return q(k) * (1 - g) + q(k + 1) * g
    def skirt(u, v):
        t = u * math.tau; d = Vector((math.sin(t), -math.cos(t), 0)); z = top + (hem - top) * v; r = rad(u, v)
        f = 0.004 + 0.012 * v; r += f * math.sin(t * 22 + 1.3 * math.sin(v * 3)) + 0.004 * math.sin(t * 7 + v * 5); return Vector((d.x * r, d.y * r - 0.01, z))
    s.grid('dhoti', skirt, 264, 40, silk, 'near', 0.002, 0, lambda u, v: tuple(a * (0.82 + 0.18 * math.sin(u * math.tau * 22 + 1.3 * math.sin(v * 3))) for a in band(v)))
    def fan(u, v):
        w = 0.045 + 0.075 * v ** 0.8; x = (u - 0.5) * 2 * w; z = top - 0.01 + (hem - 0.035 - top) * v; zz = abs((u * 9) % 1 - 0.5) * 2; y0 = skirt(0, v).y - 0.012 - 0.012 * v; return Vector((x, y0 - 0.022 * zz * (0.3 + 0.7 * v), z))
    s.grid('fan', fan, 108, 30, silk, 'pelvis.L' if False else 'root', 0.0015, 0, lambda u, v: tuple(a * (0.62 + 0.38 * abs((u * 9) % 1 - 0.5) * 2) for a in band(v)))
    red = cloth('red', 0.55)
    for k in range(4): s.ring('sash', (0, -0.01, top + 0.03 - 0.02 * k), (0, 0.03 * (k - 1), 1), 0.026, mat('sash%d' % k, ['#a01626', '#b81c2e', '#981424', '#8a1020'][k], 0.6), off=0.012 + 0.003 * (k % 2), prof=[(-0.5, 0), (-0.3, 0.007), (0, 0.01), (0.3, 0.007), (0.5, 0)], bone='near', n=80)
    s.ring('belt', (0, -0.01, top + 0.002), (0, 0, 1), 0.024, gold, off=0.021, prof=[(-0.5, 0), (-0.4, 0.004), (-0.2, 0.001), (0.2, 0.001), (0.4, 0.004), (0.5, 0)], bone='near', n=80); p, _ = s.cast((0, -0.6, top + 0.002), (0, 1, 0), 0.034); s.sun('buckle', p, (0, -1, 0), 0.036, gold, ruby, 'root', 20)
    for x0, L_, k in ((0.085, 0.46, 0), (0.12, 0.38, 1)):
        def tail(u, v, x0=x0, L_=L_, k=k): z = top - 0.01 - L_ * v; w = 0.022 + 0.022 * v; x = x0 + (u - 0.5) * 2 * w + 0.01 * math.sin(v * 4 + k); y = skirt(math.atan2(x0, 0.2) / math.tau, min(1, v * L_ / 0.85)).y - 0.02 - 0.006 * k + 0.006 * math.sin(u * 9 + v * 2); return Vector((x, y, z))
        s.grid('tail', tail, 24, 24, red, 'root', 0.0015, 1, lambda u, v: G if 0.88 < v < 0.95 or abs(u - 0.5) > 0.46 else tuple(a * (0.8 + 0.2 * math.sin(u * 9 + v * 2)) for a in srgb('#b01a2c')))
    back = J('spine-1').y
    def cape(u, v): x = (u - 0.5) * 2 * (0.17 + 0.12 * v); z = sh.z + 0.035 - 0.02 * abs(u - 0.5) * 2 - 1.16 * v; return Vector((x, back + 0.055 + 0.05 * v + (0.006 + 0.02 * v) * math.sin(u * 30 + math.sin(v * 3)) - 0.05 * (1 - v) * abs(u - 0.5) * 2, z))
    s.grid('cape', cape, 120, 40, red, 'spine01', 0.002, 0, lambda u, v: G if v > 0.95 or abs(u - 0.5) > 0.485 else tuple(a * (0.72 + 0.28 * math.sin(u * 30 + math.sin(v * 3))) for a in srgb('#9c1424')))
    # --- crown: a ring that follows the head and hair, petals with stones, a tall front leaf, pearls
    ht = BVHTree.FromPolygons([v.co for v in s.hair.data.vertices], [p.vertices[:] for p in s.hair.data.polygons]); zb = eye.z + 0.062; n = 160; R = []; cy = -0.045
    for i in range(n):
        t = i / n * math.tau; d = Vector((math.sin(t), -math.cos(t), 0)); r = 0
        for dz in (0, 0.02, 0.035):
            for tt in (s.tree, ht): p, _ = s.cast(Vector((0, cy, zb + dz)) + d * 0.4, -d, tree=tt); r = max(r, (p - Vector((0, cy, p.z))).length if p else 0)
        R.append(min(r, 0.135))
    for _ in range(8): R = [(R[i - 1] + R[i] * 2 + R[(i + 1) % n]) / 4 for i in range(n)]
    tilt = lambda t: 0.012 * math.cos(t) * -1
    def H(t): a = abs(math.atan2(math.sin(t), math.cos(t))); pet = abs(math.cos(t * 4.5)) ** 0.7; front = math.exp(-(a / 0.26) ** 2); return 0.036 + 0.026 * pet * (1 - 0.35 * a / math.pi) + 0.052 * front
    def cr(t, h, off=0): i = t / math.tau * n % n; k = int(i); r = R[k] * (1 - i + k) + R[(k + 1) % n] * (i - k) + 0.005 + off + 0.16 * h; return Vector((math.sin(t) * r, cy - math.cos(t) * r, zb + h - tilt(t)))
    m = 14; V = [cr(i / 320 * math.tau, H(i / 320 * math.tau) * k / m, 0.0016 * math.sin(k / m * math.pi * 3) * (k < m - 1)) for i in range(320) for k in range(m + 1)]; F = [[i * (m + 1) + k, ((i + 1) % 320) * (m + 1) + k, ((i + 1) % 320) * (m + 1) + k + 1, i * (m + 1) + k + 1] for i in range(320) for k in range(m)]
    s.add('crown', V, F, gold, 'head', solid=0.003); s.balls('crrim', [cr(i / 200 * math.tau, H(i / 200 * math.tau), 0.002) for i in range(200)], 0.0022, gold, 'head', seg=8)
    for h, r, mm, k in ((0.0, 0.0042, gold, 130), (-0.0075, 0.0034, pearl, 84), (0.012, 0.0028, gold2, 150)): s.balls('crb', [cr(i / k * math.tau, h, 0.003) for i in range(k)], r, mm, 'head', seg=8)
    for i in range(9): t = i / 9 * math.tau; s.balls('crg', [cr(t, 0.027 if i else 0.036, 0.003)], 0.0062 if i else 0.0125, amber if i == 0 else (ruby, green)[i % 2], 'head', sc=(1, 1, 1.25), seg=16)
    s.strands('crl', [[cr(k * 0.012 * w, 0.02 + v * 0.07, 0.004) for v, w in [(j / 14, 13 * math.sin(j / 14 * math.pi) ** 0.7) for j in range(15)]] for k in (-1, 1)], 0.002, gold2)
    # --- sun earrings, sun tilaka, moustache
    ear = s.group('ears')
    for q in (-1, 1): e = [p for p in ear if p.x * q > 0]; lz = min(p.z for p in e); lo = [p for p in e if p.z < lz + 0.008]; c = sum(lo, Vector()) / len(lo); c = Vector((c.x + q * 0.009, c.y - 0.006, lz - 0.014)); s.sun('kundala', c, (q * 0.8, -0.62, 0), 0.025, gold, amber, 'head', 12); s.balls('hook', [c + Vector((0, 0, 0.022))], 0.004, gold, 'head')
    p, nr = s.cast((0, -0.6, eye.z + 0.043), (0, 1, 0), 0.0006); s.balls('tilak', [p], 0.0058, mat('til', '#e03a10', 0.5), 'head', sc=(1, 0.16, 1), seg=20); s.balls('tilak2', [p + nr * 0.0009], 0.003, mat('til2', '#ffc840', 0.5), 'head', sc=(1, 0.16, 1), seg=16)
    lips = s.group('lips'); lt = max(p.z for p in lips); nb_ = lt + 0.0125; random.seed(4); P = []
    for q in (-1, 1):
        for i in range(420):
            u = random.random(); x0 = 0.0005 + 0.021 * u; z0 = lt + 0.0005 + (0.0095 - 0.0055 * u) * random.random(); ln = 0.008 + 0.0095 * u; path = []; lf = random.random()
            for k in range(7): a = k / 6; x = x0 + ln * a; z = z0 - 0.0062 * a * (1 - 0.3 * u) + 0.0085 * a * a * max(0, u - 0.55) * 2.2 - 0.0035 * u; h, nn = s.cast((q * x, -0.6, z), (0, 1, 0), 0.0006 + 0.0042 * lf * math.sin(math.pi * (0.25 + 0.65 * a))); path.append(h if h else path[-1])
            P.append(path)
    B = []; el = s.group('helper-l-eye'); ex0, ex1 = min(p.x for p in el), max(p.x for p in el)
    for q in (-1, 1):   # full eyebrows on the brow bone, hair by hair
        for i in range(330):
            u = random.random(); x0 = ex0 - 0.007 + (ex1 - ex0 + 0.017) * u; zc = eye.z + 0.0195 + 0.0055 * math.sin(min(1, u / 0.68) * math.pi / 2) - 0.0085 * max(0, u - 0.62) / 0.38; th = 0.0031 * min(1, 0.35 + u * 4) * (1 - 0.78 * u) + 0.0005; z0 = zc + (random.random() - 0.5) * 2 * th; path = []
            for k in range(5): a = k / 4; x = x0 + 0.0065 * a; z = z0 + (0.0042 * (1 - u * 1.7)) * a; h, nn = s.cast((q * x, -0.6, z), (0, 1, 0), 0.0004 + 0.0009 * math.sin(a * 3)); path.append(h if h else path[-1])
            B.append(path)
    er = [p for p in s.group('ears') if p.x > 0]; ey = min(p.y for p in er); et = max(p.z for p in er)
    for q in (-1, 1):   # sideburns: hair at the temple, down to the middle of the ear
        for i in range(260):
            u = random.random(); z0 = et + 0.03 - 0.062 * random.random(); lo = min(1, max(0, (z0 - et + 0.035) / 0.05)); y0 = ey + 0.004 - (0.010 + 0.022 * lo) * u; path = []
            for k in range(5): a = k / 4; h, nn = s.cast((q * 0.6, y0 + 0.004 * a, z0 - 0.013 * a), (-q, 0, 0), 0.0006 + 0.0016 * math.sin(a * 3)); path.append(h if h else (path[-1] if path else Vector((q * 0.08, y0, z0))))
            B.append(path)
    s.brow = s.strands('brow', B, 0.0003, hairm); K = []
    for sd in 'lr':   # kajal: a dark line on the upper lid, drawn out a little at the corner
        q = 1 if sd == 'l' else -1; e = sorted(s.group('helper-%s-eyelashes-2' % sd), key=lambda p: abs(p.x)); x0, x1 = abs(e[0].x), abs(e[-1].x); L = []
        for i in range(12):
            b_ = [p for p in e if abs(abs(p.x) - (x0 + (x1 - x0) * i / 11)) < (x1 - x0) / 13]
            if b_: L.append(max(b_, key=lambda p: p.y) + Vector((0, -0.0007, 0)))
        K.append(L + [L[-1] + Vector((q * 0.003, 0.0012, -0.0004))])
    s.kajal = s.strands('kajal', K, 0.00075, hairm); s.locks = locks(s, hairm, zb)
    s.stache = s.strands('stache', P, 0.0005, hairm); face(s, [s.stache, s.brow, s.kajal, s.eyelashes]); s.rig.pose.bones['head'].scale = (1.1,) * 3; return s

def stand(s):   # arms relaxed beside the body, feet under the hips
    for q, S_ in ((1, 'L'), (-1, 'R')): s.aim('upperleg01.' + S_, (-q * 0.03, -0.02, -1)); s.aim('lowerleg01.' + S_, (q * 0.02, 0.05, -1)); s.aim('foot.' + S_, (q * 0.25, -1, -0.45))
    for q, S_ in ((1, 'L'), (-1, 'R')): s.aim('upperarm01.' + S_, (q * 0.34, 0.03, -1)); s.aim('lowerarm01.' + S_, (q * 0.17, -0.3, -1)); s.aim('wrist.' + S_, (q * 0.05, -0.2, -1))
def lights(bg=(0.30, 0.24, 0.24), k=1.0):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; b = nt.nodes['Background']; b.inputs[1].default_value = 0.9 * k; g = nt.nodes.new('ShaderNodeTexGradient'); g.gradient_type = 'EASING'; tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, math.radians(90), 0); mp.inputs['Location'].default_value = (0.5, 0, 0); r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (0.10, 0.06, 0.05, 1); r.color_ramp.elements[1].color = (0.75, 0.62, 0.5, 1)
    nt.links.new(tc.outputs['Generated'], mp.inputs[0]); nt.links.new(mp.outputs[0], g.inputs[0]); nt.links.new(g.outputs[0], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs[0])
    light('AREA', (-1.7, -2.4, 2.7), 95 * k, 1.3, '#ffdcae'); light('AREA', (0.5, -2.6, 1.7), 34 * k, 1.6, '#ffd8b0'); light('AREA', (1.4, 1.8, 2.5), 120 * k, 0.8, '#ffe6b8'); light('AREA', (-1.6, 1.7, 2.2), 16 * k, 0.8, '#ffd9b0')
def reset(s):
    for b in s.rig.pose.bones: b.matrix_basis = Matrix()
    s.rig.pose.bones['head'].scale = (1.1,) * 3
def curl(s, S_, k):   # relaxed fingers
    for f in range(2, 6):
        for j in (1, 2, 3): b = s.rig.pose.bones['finger%d-%d.%s' % (f, j, S_)]; b.rotation_mode = 'XYZ'; b.rotation_euler = (math.radians(k * (0.8 + 0.12 * f)), 0, 0)
sm = lambda t, a, b: (lambda x: x * x * (3 - 2 * x))(min(1, max(0, (t - a) / (b - a))))
def act1(s, t):   # M22 shot 1: he looks away, turns to us with a knowing smile, and lays a hand near his golden armour
    reset(s); br = math.sin(t * 1.9); k = sm(t, 0.5, 1.5); g = sm(t, 2.0, 3.1); nod = sm(t, 3.2, 3.6) - sm(t, 3.6, 4.1)
    s.turn('spine02', 0.5 * br, 0, 5 * (1 - k)); s.turn('spine01', 0.6 * br, 1.2 * k, 0)
    for q, S_ in ((1, 'L'), (-1, 'R')):
        s.aim('upperleg01.' + S_, (-q * 0.03, -0.02, -1)); s.aim('lowerleg01.' + S_, (q * 0.02, 0.05, -1)); s.aim('foot.' + S_, (q * 0.25, -1, -0.45)); h = g if q < 0 else 0; L = lambda a, b: Vector(a).lerp(Vector(b), h)
        s.aim('upperarm01.' + S_, L((q * (0.33 + 0.01 * br), 0.05, -1), (q * 0.42, -0.42, -0.9))); s.aim('lowerarm01.' + S_, L((q * 0.13, -0.32, -1), (-q * 0.95, -0.42, 0.42))); s.aim('wrist.' + S_, L((q * 0.03, -0.25, -1), (-q * 1, -0.05, 0.12))); curl(s, S_, 16 - 6 * h)
    s.turn('neck02', 2 * nod, 0, 14 * (1 - k)); s.turn('head', 7 + 5 * nod, 4 * k, 20 * (1 - k) + 3 * k)
    gz = 10 * (1 - sm(t, 0.35, 0.8)) - 15 * k
    for e in ('eye.L', 'eye.R'): s.turn(e, 0, 0, gz)
    bl = max(0, *[1 - abs(t - c) / 0.11 for c in (0.62, 2.7, 4.5)]); expr(s, eyeBlink=min(1, bl * 1.25), mouthSmile=0.18 + 0.5 * sm(t, 1.2, 2.2), cheekSquint=0.3 * sm(t, 1.2, 2.2), browOuterUp=0.1 + 0.3 * k, browInnerUp=0.12 * nod)
ZC, HH, WW, U = 1.135, 2.05, 1.2, 1.9   # the sprite window (metres) and one figure height
def sprite_cam(yaw=14):
    a = math.radians(yaw); d = 5.4; c = camera((-math.sin(a) * d, -math.cos(a) * d, ZC), (0, 0, ZC), 50); c.data.sensor_height = 24; c.data.lens = 24 * d / HH; return c
if __name__ == '__main__':   # karna.py face|full out.png   |   karna.py act out_dir fps first last step height
    import time; t = time.time(); clear(); s = karna(); print('built %.1f' % (time.time() - t)); lights(); w = sys.argv[1]; out = sys.argv[2]
    outline([s.b] + [o for o in s.parts if o.name.split('.')[0] not in ('stache', 'brow', 'kajal', 'scales', 'trimp')], 0.0011 if w == 'face' else 0.0022)
    if w == 'act':
        fps, a, b, st, h = map(int, sys.argv[3:8]); sprite_cam(); os.makedirs(out, exist_ok=True)
        for i in range(a, b, st):
            f = os.path.join(out, '%04d.png' % i)
            if os.path.exists(f): continue
            t = time.time(); act1(s, i / fps); render(f + '.tmp.png', int(h * WW / HH), h, 10, True, 2); illustrate(f + '.tmp.png'); os.rename(f + '.tmp.png', f); print('frame %d %.1f' % (i, time.time() - t), flush=True)
    else:
        stand(s); s.turn('head', 0, 0, -8); expr(s, mouthSmile=0.38, cheekSquint=0.2, browOuterUp=0.12); t = time.time()
        if w == 'face': camera((-0.8, -1.75, 1.76), (0, -0.05, 1.765), 100); render(out, 640, 800, 16)
        else: camera((-1.3, -5.4, 1.25), (0, 0, 1.0), 62); render(out, 500, 800, 12)
        illustrate(out); print('render %.1f' % (time.time() - t))
