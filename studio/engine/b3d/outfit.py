"""The wardrobe: costume, hair and jewellery any 3D character can wear (from Karna, owner's go-ahead for 3D Dec 22 2026). Order: hair, crown, body pieces, then finish()."""
from wear import *
def shade(h, k): return '#%02x%02x%02x' % tuple(min(255, int(int(h[i:i + 2], 16) * k)) for i in (1, 3, 5))
def kit(s, hair='#0c0809', gold='#e2a83c', gold2='#b9782a'):   # materials + body landmarks, made once per character
    if hasattr(s, 'kit'): return s.kit
    J = s.j; ruby = mat('ruby', '#c01420', 0.08); ruby.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = 1; ti = s.gi['helper-tights']
    def metal(n, c, ro):   # beaten metal: soft dents break the reflection up
        m = mat(n, c, ro, 1.0); nt = m.node_tree; t = nt.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 38; tc = nt.nodes.new('ShaderNodeTexCoord'); b = nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value = 0.22; b.inputs['Distance'].default_value = 0.004; nt.links.new(tc.outputs['Object'], t.inputs['Vector']); nt.links.new(t.outputs[0], b.inputs['Height']); nt.links.new(b.outputs[0], nt.nodes['Principled BSDF'].inputs['Normal']); return m
    s.kit = dict(gold=metal('gold', gold, 0.27), gold2=metal('gold2', gold2, 0.36), ruby=ruby, amber=mat('amber', '#e0480c', 0.08), green=mat('green', '#0c7a50', 0.08), pearl=mat('pearl', '#f4ead8', 0.2), hairm=mat('hairm', hair, 0.45), J=J, eye=J('l-eye'), sh=J('l-shoulder'),
        arm=lambda i: sum(w for k, w in s.W[i].items() if s.bones.get(k, '').startswith(('upperarm', 'lowerarm', 'wrist', 'finger', 'metac'))), cz=J('spine-1').z, wz=J('spine-4').z - 0.02, T=lambda i: ti in s.W[i]); s.facial = []; return s.kit
def tuck(s):   # hair goes behind the ears and off the cheeks
    ez = s.j('l-eye').z
    for v in s.hair.data.vertices:
        c = v.co; k = min(1, max(0, (ez + 0.035 - c.z) / 0.05)); lim = -0.012
        if c.y < lim + 0.02: c.y += (lim + 0.02 + 0.25 * (c.y - lim - 0.02) - c.y) * k
        if c.z < ez: c.x *= 1 - 0.12 * k
    s.eyebrows.hide_render = True; import bmesh; bm = bmesh.new(); bm.from_mesh(s.hair.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < ez + 0.005], context='VERTS'); bm.to_mesh(s.hair.data); bm.free()   # only the hair on the head; the length is our own locks
    q = s.hair.modifiers.new('sub', 'SUBSURF'); q.levels = q.render_levels = 1
def locks(s, n=190, wave=1.0, long=0.0, sink=0):   # long wavy locks: they start under the crown, lie on the head, fall behind the ears to the shoulders; neighbours wave together
    m = kit(s)['hairm']; zb = s.zb; random.seed(7); P = []; sh = s.j('l-shoulder').z; ez = s.j('l-eye').z
    for i in range(n):
        t = math.radians(84 + 192 * random.random()); lay = random.random(); ph = 2.6 * math.sin(t * 5) + random.random() * 0.9; ln = 0.10 + long + 0.07 * random.random(); path = []; d = Vector((math.sin(t), -math.cos(t), 0)); z0 = zb + 0.008 + (.014 * random.random() if sink else 0); z1 = sh - ln; last = None; N_ = 26
        for k in range(N_):
            a = k / (N_ - 1); z = z0 + (z1 - z0) * a; p, _ = s.cast(Vector((0, -0.045, z)) + d * 0.4, -d, dist=0.39); r0 = (p - Vector((0, -0.045, z))).length if p else 0.08; g = min(1, max(0, a * 2.2 - 0.25))
            if z < sh + 0.11: r0 = min(r0, last + 0.004) if last else r0
            r = max(r0, (last or r0) - 0.0015); last = r; rr = r + 0.004 + 0.013 * lay * min(1, a * 5) + 0.018 * math.sin(a * 2.6) + 0.0085 * wave * math.sin(a * 17 + ph) * g - sink * max(0, 1 - a * 4) ** 2; tt = t + 0.085 * wave * math.sin(a * 17 + ph + 1.3) * g; p = Vector((math.sin(tt) * rr, -0.045 - math.cos(tt) * rr, z)); p.y = max(p.y, -0.052 + 0.075 * min(1, a * 3.5))
            if z < sh + 0.09: h, _ = s.cast((p.x, 0.6, z), (0, -1, 0)); p.y = max(p.y, h.y + 0.006 + 0.014 * lay + .5 * sink) if h else p.y   # sink: over the beads too, not under them
            path.append(p)
        P.append(path)
    o = s.strands('locks', P, 0.0042, m); return hang(s, o, sh, ez - 0.05)
def hang(s, o, z0, z1, low='spine01'):   # top follows the head, bottom the chest
    o.vertex_groups.clear(); A, B_ = o.vertex_groups.new(name='head'), o.vertex_groups.new(name=low)
    for i, v in enumerate(o.data.vertices): w = min(1, max(0, (v.co.z - z0) / (z1 - z0))); w = w * w * (3 - 2 * w); A.add([i], w, 'REPLACE'); B_.add([i], 1 - w, 'REPLACE')
    return o
def metal2(n, c, ro): return mat(n, c, ro, 1.0)
def flow(s, n=520, w=0.0024):   # no crown: waves from a centre parting over the cap of hair, swept back above the ears into the locks
    m = kit(s)['hairm']; random.seed(5); C = Vector((0, -0.045, s.zb - 0.03)); P = []; ht = BVHTree.FromPolygons([v.co for v in s.hair.data.vertices], [p.vertices[:] for p in s.hair.data.polygons]); low = s.zb - 0.055
    for i in range(n):
        q = random.choice((-1, 1)); y = random.random(); L = []; ph = random.random() * 1.2 + 5 * y; lay = random.random(); az0 = 4 + 172 * y; az1 = max(92 + 14 * random.random(), az0 * 0.7 + 60); e0 = 58 + 30 * math.sin(math.pi * min(1, y * 1.15 + 0.1))
        for k in range(24):
            a = k / 23; az = math.radians(az0 + (az1 - az0) * a ** 0.8 + 5 * math.sin(a * 11 + ph) * a); el = math.radians(e0 + (-30 - e0) * a ** 1.15); d = Vector((q * math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el))); d = (d + Vector((q * 0.02, 0, 0))).normalized(); best = 0
            for t_ in (s.tree, ht):
                h = t_.ray_cast(C + d * 0.4, -d, 0.38)
                if h[0] is not None: best = max(best, (h[0] - C).length)
            L.append(C + d * ((best or 0.11) + 0.0015 + 0.010 * lay * min(1, a * 3 + 0.2) + 0.005 * math.sin(a * 14 + ph) * a))
        P.append(L)
    s.strands('flow', P, w, m)
def sleeve(s, name, a, b, v0, v1, m, rim, bone, off=0.007, peak=0.0, inner=0.09, gem=None):
    """a fitted metal guard round a limb (a -> b), from v0 to v1 of its length; peak lifts a leaf point on the outside; engraved leaves"""
    ax = (b - a).normalized(); out = Vector((1 if a.x > 0 else -1, -0.75, 0.25)); out = (out - ax * out.dot(ax)).normalized(); sd = ax.cross(out); NU, NV = 56, 14; L_ = (b - a).length; g = []
    for k in range(NV + 1):
        row = []
        for i in range(NU): t = i / NU * math.tau; d = out * math.cos(t) + sd * math.sin(t); w = max(0, math.cos(t)) ** 3; lo, hi = v0 - peak * w / L_, v1 + peak * 0.35 * w / L_; o = a.lerp(b, lo + (hi - lo) * k / NV); p, _ = s.cast(o + d * inner, -d, 0, dist=inner); row.append((o, d, (p - o).dot(d) if p else 0.03))
        g.append(row)
    Q = [[c[2] for c in r_] for r_ in g]
    for _ in range(5): Q = [[(Q[k][i - 1] + Q[k][(i + 1) % NU] + Q[max(0, k - 1)][i] + Q[min(NV, k + 1)][i]) / 4 for i in range(NU)] for k in range(NV + 1)]
    f = lambda u, v, o=0.0: (lambda i, k: g[k][i][0] + g[k][i][1] * (Q[k][i] + off + 0.003 * abs(2 * v - 1) ** 4 + o))(int(round(u * NU)) % NU, int(round(v * NV)))
    s.grid(name, f, NU, NV, m, bone, 0.003, 1)
    for v in (0, 1): s.trim('trim', [f(i / NU, v) for i in range(NU)], 0.0034, rim, 0.0024, bone)
    P = []; ln = lambda u, v: f(u, v, 0.0032)
    for q in (-1, 1): P += [[ln((q * (0.02 + 0.11 * math.sin(k / 12 * math.pi)) * (1 - c * 0.28)) % 1, (0.12 + 0.76 * k / 12)) for k in range(13)] for c in range(3)]
    s.strands('curl', P, 0.0017, rim, bone)
    if gem: s.balls('armg', [f(0, 0.5, 0.004)], 0.0085, gem, bone, sc=(1, 0.8, 1.3), seg=16)
def soft(s, L, k=14):   # evens out small steps along a closed edge
    for _ in range(k if getattr(s, 'drape', 0) else 0): L = [(L[i - 1] + L[i] * 2 + L[(i + 1) % len(L)]) / 4 for i in range(len(L))]
    return L
def scrolls(on, zt, cz):   # leaf-work beaten out of the plate: pairs of spirals that branch from a middle stem, mirrored
    C_ = [[on(0, zt + .045 + (cz + .032 - zt - .045) * k / 30, .0100) for k in range(31)]]
    def spiral(x, z, r, a0, tw, n=30): return [(x + r * (1 - k / n * .92) * math.cos(a0 + tw * k / n * 2.1 * math.pi), z + r * (1 - k / n * .92) * math.sin(a0 + tw * k / n * 2.1 * math.pi)) for k in range(n + 1)]
    for q in (-1, 1):
        for x, z, r, a0, tw in ((.036, cz - .030, .026, math.pi, -1), (.080, cz - .040, .021, 2.4, 1), (.034, cz - .092, .024, math.pi, 1), (.078, cz - .098, .022, 2.6, -1), (.030, zt + .055, .020, math.pi, -1), (.070, zt + .048, .021, 2.4, 1), (.108, zt + .070, .018, 2.4, -1), (.112, cz - .070, .018, 2.6, 1), (.040, cz + .036, .024, 3.6, 1), (.088, cz + .044, .020, 2.6, -1)):
            P = spiral(x, z, r, a0, tw); C_.append([on(q * a, b, .0098) for a, b in P])
            for j in (6, 12, 18):   # a leaf springs from the outside of each turn
                (a, b), (c, d) = P[j], P[j + 1]; ux, uz = a - x, b - z; l = math.hypot(ux, uz) or 1; tx, tz = c - a, d - b; m_ = math.hypot(tx, tz) or 1; C_.append([on(q * (a + (ux / l * .010 + tx / m_ * .012) * w), b + (uz / l * .010 + tz / m_ * .012) * w, .0090) for w in [i / 6 for i in range(7)]])
    return C_
def kavacha(s, pad='#8c1220', mantle='#86101c', emblem='sun'):   # emblem: 'sun' is Karna's alone; 'scroll' = beaten leaf-work for the others; mantle None = no cloth over the shoulders
    """Karna's kavacha (owner's reference picture, Dec 22 2026): a one-piece muscled plate up to the neck with a great sun, the shoulders covered (gold yoke, guards that move with the arms), a crimson mantle over them"""
    g = kit(s); gold, gold2, ruby, amber, J, sh, arm, cz, wz = [g[k] for k in 'gold gold2 ruby amber J sh arm cz wz'.split()]; bronze = mat('bronze', '#7d4a1c', 0.4, 1.0); red = mat('pad', pad, 0.75); bn = 'spine02'
    torso = s.bvh(lambda i: s.isb[i] and arm(i) < 0.35 and s.co[i].z < sh.z + 0.09); zt = wz - 0.012; cy = -0.02; NA, NZ = 96, 40; zh = sh.z + 0.02
    def ztop(t): x = abs(math.sin(t)); e = min(1, max(0, (x - 0.84) / 0.16)); return zh - (zh - cz - 0.05) * e * e * (3 - 2 * e)   # up to the collarbones; a deep armhole
    base = []
    for k in range(NZ + 1):
        z = zt + (zh - zt) * k / NZ; row = []
        for i in range(NA): t = i / NA * math.tau; d = Vector((math.sin(t), -math.cos(t), 0)); p, _ = s.cast(Vector((0, cy, z)) + d * 0.6, -d, tree=torso); row.append((p - Vector((0, cy, z))).length if p else 0.1)
        base.append(row)
    R = [q[:] for q in base]
    for _ in range(10): R = [[max(base[k][i], (R[k][i - 1] + R[k][(i + 1) % NA] + R[max(0, k - 1)][i] + R[min(NZ, k + 1)][i]) / 4) for i in range(NA)] for k in range(NZ + 1)]
    for _ in range(5): R = [[(R[k][i - 1] + R[k][(i + 1) % NA] + R[max(0, k - 1)][i] + R[min(NZ, k + 1)][i]) / 4 for i in range(NA)] for k in range(NZ + 1)]
    G = lambda x, m_, w: math.exp(-((x - m_) / w) ** 2)
    def muscle(x, z):   # the form beaten into the metal: chest, middle line, three rows of the stomach, the rib arch
        h = (z - zt) / (cz - zt); ax_ = abs(x); f = -0.0065 * G(x, 0, 0.007) * (h < 1.0) * min(1, h * 6)
        for c in (0.2, 0.42, 0.63): f += 0.0085 * G(ax_, 0.032, 0.021) * G(h, c, 0.085)
        return f + 0.011 * G(ax_, 0.075, 0.05) * G(z, cz + 0.005, 0.05) - 0.007 * G(z, cz - 0.062 + 0.35 * ax_, 0.007) * (ax_ < 0.13)
    def at(t, z, off=0.0):
        a = (t / math.tau % 1) * NA; i = int(a) % NA; f = a - int(a); b = min(NZ - 1e-6, max(0, (z - zt) / (zh - zt) * NZ)); k = int(b); h = b - k; q = lambda K: R[K][i] * (1 - f) + R[K][(i + 1) % NA] * f
        r = q(k) * (1 - h) + q(k + 1) * h + 0.011 + off; return Vector((math.sin(t) * r, cy - math.cos(t) * (r + (muscle(math.sin(t) * r, z) if math.cos(t) > 0 else 0)), z))
    nu, nv = 256, 70; V = [at(i / nu * math.tau, zt + (ztop(i / nu * math.tau) - zt) * k / nv) for i in range(nu) for k in range(nv + 1)]; F = [[i * (nv + 1) + k, ((i + 1) % nu) * (nv + 1) + k, ((i + 1) % nu) * (nv + 1) + k + 1, i * (nv + 1) + k + 1] for i in range(nu) for k in range(nv)]
    s.add('plate', V, F, gold, 'near', solid=0.005); tt_ = [i / 260 * math.tau for i in range(260)]; edge = lambda dz, o: soft(s, [at(t, ztop(t) + dz, o) for t in tt_])
    s.trim('pad', edge(0.002, -0.004), 0.007, red, getattr(s, 'padstep', 0.005), 'near'); s.trim('rim', edge(-0.004, 0.006), 0.0056, bronze, 0.0032, 'near')
    for z, rr in ((zt + 0.004, 0.007), (zt + 0.022, 0.0036)): s.trim('belt1', [at(t, z, 0.006) for t in tt_], rr, bronze, rr * 0.55, 'near')
    s.trim('rivet', [at(t, zt + 0.0135, 0.0065) for t in tt_], 0.0036, gold, 0.018, 'near')
    # the yoke: gold over collarbones, neck base and shoulder tops, out to the arms: no skin between plate and guards
    whole = s.bvh(lambda i: s.isb[i] and s.co[i].z < J('jaw').z - 0.012 and arm(i) < 0.98); C = Vector((0, -0.02, sh.z - 0.07)); NP, NB = 96, 22; rad_ = lambda x: math.radians(x)
    def beta(p_, v): sd_ = abs(math.sin(p_)) ** 1.5; fr = max(0, math.cos(p_)); lo = 10 + 6 * sd_ + 6 * fr * (1 - G(math.sin(p_), 0, 0.5)) - 14 * fr * G(math.sin(p_), 0, 0.42); hi = 66 - 13 * fr + 1 * sd_; return rad_(hi + (lo - hi) * v)
    dr = lambda p_, b: Vector((math.sin(p_) * math.cos(b), -math.cos(p_) * math.cos(b), math.sin(b))); B_ = []
    for i in range(NP):
        row = []
        for k in range(NB + 1): d = dr(i / NP * math.tau, beta(i / NP * math.tau, k / NB)); p, _ = s.cast(C + d * 0.5, -d, 0, dist=0.46, tree=whole); row.append((p - C).length if p else 0.12)
        B_.append(row)
    Y = [q[:] for q in B_]
    for _ in range(8): Y = [[max(B_[i][k], (Y[i - 1][k] + Y[(i + 1) % NP][k] + Y[i][max(0, k - 1)] + Y[i][min(NB, k + 1)]) / 4) for k in range(NB + 1)] for i in range(NP)]
    for _ in range(4): Y = [[(Y[i - 1][k] + Y[(i + 1) % NP][k] + Y[i][max(0, k - 1)] + Y[i][min(NB, k + 1)]) / 4 for k in range(NB + 1)] for i in range(NP)]
    def yk(u, v, o=0.0): a = u % 1 * NP; i = int(a) % NP; f = a - int(a); b = min(NB - 1e-6, max(0, v) * NB); k = int(b); h = b - k; q = lambda K: Y[i][K] * (1 - f) + Y[(i + 1) % NP][K] * f; return C + dr(u * math.tau, beta(u * math.tau, v)) * (q(k) * (1 - h) + q(k + 1) * h + 0.017 + o)
    s.grid('yoke', yk, 128, 24, gold, 'spine01', 0.004, 0); ring_ = lambda v, o: [yk(i / 240, v, o) for i in range(240)]
    s.trim('pad', ring_(0, 0.0), 0.0075, red, getattr(s, 'padstep', 0.005), 'spine01'); s.trim('rim', ring_(0.05, 0.004), 0.0052, bronze, 0.003, 'spine01'); s.trim('rim', ring_(1, 0.003), 0.0052, bronze, 0.003, 'spine01'); s.trim('rivet', ring_(0.9, 0.0055), 0.0036, bronze, 0.018, 'spine01')
    s.strands('curl', [[yk(u0 + 0.017 * math.cos(k / 14 * math.pi), 0.82 - 0.34 * math.sin(k / 14 * math.pi) ** 0.8, 0.0055) for k in range(15)] for u0 in [i / 26 for i in range(26)] if math.cos(u0 * math.tau) < 0.55], 0.0019, bronze, 'spine01')
    # the great sun: a boss, a ring and long waving rays
    z0 = cz - 0.006; on = lambda x, z, o=0.0062: at(math.asin(max(-1, min(1, x / 0.165))), z, o)
    if emblem == 'sun': s.sun('sun', at(0, z0, 0.009), (0, -1, 0.04), 0.056, gold, amber, bn, 20); V = []; F = []; fl = []
    for i in range(24 if emblem == 'sun' else 0):
        a = i / 24 * math.tau; Lr = 0.112 if i % 2 == 0 else 0.084; q = len(V); M = 10
        for k in range(M + 1): u = k / M; rr = 0.036 + (Lr - 0.036) * u; b = a + 0.13 * math.sin(u * 5.5) * (1 if i % 4 < 2 else -1); w = 0.0085 * (1 - u) ** 0.7; c = Vector((math.cos(b) * rr, math.sin(b) * rr)); n_ = Vector((-math.sin(b), math.cos(b))); V += [on(c.x - n_.x * w, z0 + c.y - n_.y * w, 0.006), on(c.x, z0 + c.y, 0.0125 - 0.004 * u), on(c.x + n_.x * w, z0 + c.y + n_.y * w, 0.006)]
        F += [[q + 3 * k + e, q + 3 * k + e + 1, q + 3 * k + e + 4, q + 3 * k + e + 3] for k in range(M) for e in (0, 1)]
    if V: s.add('rays', V, F, metal2('sunray', '#f0b848', 0.24), bn)
    C_ = []
    if emblem == 'scroll': C_ += scrolls(on, zt, cz)
    for q in ((-1, 1) if emblem == 'sun' and not getattr(s, 'plain', 0) else ()):   # vines along the ribs and the lower edge (s.plain = none: on the realistic polished plate they read as stray wires)
        for (x0, zz, r0, up) in ((0.098, cz + 0.045, 0.016, 1), (0.112, cz - 0.03, 0.015, -1), (0.088, zt + 0.075, 0.016, 1), (0.1, zt + 0.038, 0.012, -1)): C_.append([on(q * (x0 + r0 * (1 - k / 34) * math.sin(k / 26 * 5.4)), zz + up * (r0 - r0 * (1 - k / 34) * math.cos(k / 26 * 5.4))) for k in range(27)])
        C_.append([on(q * (0.09 + 0.022 * math.sin(k / 24 * 6)), zt + 0.03 + (cz + 0.05 - zt - 0.03) * k / 24) for k in range(25)])
    if C_: s.strands('curl', C_, 0.002 if emblem == 'sun' else 0.0036, bronze if emblem == 'sun' else gold, bn)
    if emblem == 'scroll':
        for x, z, r, m in ((0, cz + 0.052, .0125, ruby), (0, cz - 0.075, .0075, g['green']), (0.074, cz + 0.012, .0065, g['green']), (-0.074, cz + 0.012, .0065, g['green'])): c = on(x, z, 0.0105); nr = (c - Vector((0, cy, z))).normalized(); s.sun('boss', c, nr, r * 2.0, gold, m, bn, 14)
    for q in (-1, 1):   # shoulder guards: start under the yoke's edge, bound to the arm
        S_ = 'L' if q > 0 else 'R'; a, e = J(S_.lower() + '-shoulder'), J(S_.lower() + '-elbow'); ax = (e - a).normalized(); up = (Vector((0, 0, 1)) - ax * ax.z).normalized(); sd = ax.cross(up)
        for k in range(4):
            s0 = -0.058 + 0.034 * k; L_ = 0.052; Rk = 0.090 - 0.006 * k
            def lame(u, v, s0=s0, L_=L_, Rk=Rk, k=k): t = (u - 0.5) * 2 * (2.05 - 0.1 * k); dome = 0.024 * (1 - v) ** 2 if k == 0 else 0.004 * (1 - v); return a + ax * (s0 + L_ * v + 0.012 * math.cos(t) * v) + (up * math.cos(t) * 1.02 + sd * math.sin(t)) * (Rk - dome + 0.010 * v)
            b_ = 'upperarm01.' + S_; s.grid('lame', lame, 44, 8, gold if k % 2 == 0 else gold2, b_, 0.004, 1); s.trim('lrim', [lame(i / 90, 1) for i in range(91)], 0.0042, bronze, 0.0026, b_, False); s.trim('rivet', [lame(i / 60, 0.62) + (lame(i / 60, 0.62) - a - ax * (lame(i / 60, 0.62) - a).dot(ax)).normalized() * 0.0035 for i in range(4, 57)], 0.0036, bronze, 0.024, b_, False)
        h = J(S_.lower() + '-hand'); sleeve(s, 'vamb', e, h, 0.34, 0.93, gold, bronze, 'lowerarm02.' + S_, peak=0.03, gem=ruby); sleeve(s, 'band', a, e, 0.70, 0.86, gold, bronze, 'upperarm02.' + S_, peak=0.022, gem=ruby)
    if not mantle: return
    # the crimson mantle: gathered cloth round the neck, over both shoulders, open on the chest, held by two brooches; the cape falls from it
    cl = cloth('mantle', 0.7, 0.05); MC = srgb(mantle); fo = lambda u, v: math.sin(v * 15 + 2.2 * math.sin(u * 9)) ; U0 = 0.135; mp = lambda u: U0 + (1 - 2 * U0) * u; wd = lambda u: 0.62 * min(1, min(u, 1 - u) * 5 + 0.45)
    if getattr(s, 'drape', 0):
        from mathutils import noise as nz; fo = lambda u, v: .72 * math.sin(v * 13 + 2.4 * math.sin(u * 8.3) + 1.5 * nz.noise(Vector((u * 5, v * 1.6, 3)))) + .55 * nz.noise(Vector((u * 17, v * 3.2, 7))) + .16 * nz.noise(Vector((u * 46, v * 9, 1)))
    s.grid('mantle', lambda u, v: yk(mp(u), 0.02 + wd(u) * v, 0.013 + 0.007 * fo(u, v) + 0.012 * math.sin(v * math.pi)), *((230, 64) if getattr(s, 'drape', 0) else (120, 26)), cl, 'spine01', 0.003, 0, lambda u, v: tuple(x * (0.74 + 0.26 * fo(u, v)) for x in MC))
    for u in (0.012, 0.988): c = yk(mp(u), 0.02 + wd(u) * 0.5, 0.026); s.sun('brooch', c, (c - C), 0.024, gold, ruby, 'spine01', 14)
def tassets(s):   # hanging hip plates over the dhoti (after dhoti())
    g = kit(s); bronze = mat('bronze2', '#7d4a1c', 0.4, 1.0); top = s.top
    for row, (n, z0, L_) in enumerate(((13, top - 0.03, 0.135),)):
        for i in range(n):
            t0 = math.radians(28 + 304 * i / (n - 1)); hw = 0.105; f = lambda u, v, o=0.0: (lambda p, d: Vector((p.x, p.y, z0 - L_ * v - 0.018 * (1 - (2 * u - 1) ** 2) * v)) + d * (0.024 + 0.012 * v + o))(s.skirt(((t0 + (u - 0.5) * 2 * hw * (1 - 0.12 * v)) / math.tau) % 1, min(1, 0.03 + v * 0.17)), Vector((math.sin(t0), -math.cos(t0), 0)))
            s.grid('tass', f, 8, 10, g['gold'], 'root', 0.004, 1); B = [f(0, k / 12) for k in range(13)] + [f(k / 10, 1) for k in range(11)] + [f(1, 1 - k / 12) for k in range(13)]; s.trim('trim', B, 0.0038, bronze, 0.0028, 'root', False); s.balls('rivet', [f(0.5, 0.2, 0.004), f(0.2, 0.82, 0.004), f(0.8, 0.82, 0.004)], 0.004, bronze, 'root', seg=8); s.balls('tassg', [f(0.5, 0.58, 0.004)], 0.0085, g['ruby'], 'root', sc=(1, 0.7, 1.4), seg=14)
def rings(s, armlet=True, wrists=(0.8, 0.88, 0.95), feet=True):
    g = kit(s); gold, gold2, ruby, amber, green, pearl, hairm, J, eye, sh, arm, cz, wz, T = [g[k] for k in 'gold gold2 ruby amber green pearl hairm J eye sh arm cz wz T'.split()]
    # --- arm rings, bracelets, anklets
    for q in 'lr':
        S_ = q.upper(); a, e, h = J(q + '-shoulder'), J(q + '-elbow'), J(q + '-hand'); pr = [(-0.5, 0), (-0.45, 0.004), (-0.3, 0.004), (-0.24, 0.002), (0.24, 0.002), (0.3, 0.004), (0.45, 0.004), (0.5, 0)]
        if armlet: s.ring('armlet', a.lerp(e, 0.62), e - a, 0.034, gold, prof=pr, dist=0.075); p, nr = s.cast(a.lerp(e, 0.62) + Vector((0, -0.4, 0)), (0, 1, 0), 0.008); s.balls('armg', [p], 0.011, ruby, 'one', seg=16)
        for t in wrists: s.ring('kada', e.lerp(h, t), h - e, 0.013, gold if t != 0.88 else gold2, prof=[(-0.5, 0), (-0.3, 0.005), (0.3, 0.005), (0.5, 0)], dist=0.06)
        if not feet: continue
        k, f = J(q + '-knee'), J(q + '-ankle'); s.ring('anklet', k.lerp(f, 0.95), f - k, 0.016, gold, prof=[(-0.5, 0), (-0.3, 0.006), (0.3, 0.006), (0.5, 0)], dist=0.09)

def dhoti(s, col='#e0a21c', border='#8c1220', hem=0.2, gild=True):
    g = kit(s); gold, gold2, ruby, amber, green, pearl, hairm, J, eye, sh, arm, cz, wz, T = [g[k] for k in 'gold gold2 ruby amber green pearl hairm J eye sh arm cz wz T'.split()]
    # --- dhoti: yellow silk, crimson and gold border; a pleated front fan; crimson sash; the cloth behind
    Y, C, G = srgb(col), srgb(border), srgb('#e8b84a') if gild else srgb(border); silk = cloth('silk', 0.48); top = J('pelvis').z + 0.03; s.top = top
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
    s.skirt = skirt

def waist(s, col='#a01626', belt=True, tails=True, low=0.0):
    g = kit(s); gold, gold2, ruby, amber, green, pearl, hairm, J, eye, sh, arm, cz, wz, T = [g[k] for k in 'gold gold2 ruby amber green pearl hairm J eye sh arm cz wz T'.split()]
    red = cloth('red', 0.55); top = s.top; skirt = s.skirt; G = srgb('#e8b84a')
    for k in range(4): s.ring('sash', (0, -0.01, top + 0.03 - 0.02 * k), (0, 0.03 * (k - 1), 1), 0.026, mat('sash%d' % k, shade(col, [1, 1.12, 0.94, 0.85][k]), 0.6), off=0.012 + 0.003 * (k % 2) + (low if k == 3 else 0), prof=[(-0.5, 0), (-0.3, 0.007), (0, 0.01), (0.3, 0.007), (0.5, 0)], bone='near', n=80)
    if belt:
        s.ring('belt', (0, -0.01, top + 0.002), (0, 0, 1), 0.024, gold, off=0.021, prof=[(-0.5, 0), (-0.4, 0.004), (-0.2, 0.001), (0.2, 0.001), (0.4, 0.004), (0.5, 0)], bone='near', n=80); p, _ = s.cast((0, -0.6, top + 0.002), (0, 1, 0), 0.034); s.sun('buckle', p, (0, -1, 0), 0.036, gold, ruby, 'root', 20)
    for x0, L_, k in (((0.085, 0.46, 0), (0.12, 0.38, 1)) if tails else ()):
        def tail(u, v, x0=x0, L_=L_, k=k): z = top - 0.01 - L_ * v; w = 0.022 + 0.022 * v; x = x0 + (u - 0.5) * 2 * w + 0.01 * math.sin(v * 4 + k); y = skirt(math.atan2(x0, 0.2) / math.tau, min(1, v * L_ / 0.85)).y - 0.02 - 0.006 * k + 0.006 * math.sin(u * 9 + v * 2); return Vector((x, y, z))
        s.grid('tail', tail, 24, 24, red, 'root', 0.0015, 1, lambda u, v: G if 0.88 < v < 0.95 or abs(u - 0.5) > 0.46 else tuple(a * (0.8 + 0.2 * math.sin(u * 9 + v * 2)) for a in srgb(col)))

def cape(s, col='#9c1424'):
    g = kit(s); gold, gold2, ruby, amber, green, pearl, hairm, J, eye, sh, arm, cz, wz, T = [g[k] for k in 'gold gold2 ruby amber green pearl hairm J eye sh arm cz wz T'.split()]
    red = cloth('cape', 0.55); G = srgb('#e8b84a'); back = J('spine-1').y
    def cape(u, v): x = (u - 0.5) * 2 * (0.17 + 0.12 * v); z = sh.z + 0.035 - 0.02 * abs(u - 0.5) * 2 - 1.16 * v; return Vector((x, back + 0.055 + 0.05 * v + (0.006 + 0.02 * v) * math.sin(u * 30 + math.sin(v * 3)) - 0.05 * (1 - v) * abs(u - 0.5) * 2, z))
    s.grid('cape', cape, 120, 40, red, 'spine01', 0.002, 0, lambda u, v: G if v > 0.95 or abs(u - 0.5) > 0.485 else tuple(a * (0.72 + 0.28 * math.sin(u * 30 + math.sin(v * 3))) for a in srgb(col)))

def crown(s, style='low'):
    g = kit(s); gold, gold2, ruby, amber, green, pearl, hairm, J, eye, sh, arm, cz, wz, T = [g[k] for k in 'gold gold2 ruby amber green pearl hairm J eye sh arm cz wz T'.split()]
    # --- crown: a ring that follows the head and hair, petals with stones, a tall front leaf, pearls
    ht = BVHTree.FromPolygons([v.co for v in s.hair.data.vertices], [p.vertices[:] for p in s.hair.data.polygons]); zb = s.zb = eye.z + getattr(s, 'crownz', 0.062); n = 160; R = []; cy = -0.045
    for i in range(n):
        t = i / n * math.tau; d = Vector((math.sin(t), -math.cos(t), 0)); r = 0
        for dz in (0, 0.02, 0.035):
            for tt in (s.tree, ht): p, _ = s.cast(Vector((0, cy, zb + dz)) + d * 0.4, -d, tree=tt); r = max(r, (p - Vector((0, cy, p.z))).length if p else 0)
        R.append(min(r, 0.135))
    for _ in range(8): R = [(R[i - 1] + R[i] * 2 + R[(i + 1) % n]) / 4 for i in range(n)]
    tilt = lambda t: 0.012 * math.cos(t) * -1
    def H(t):
        a = abs(math.atan2(math.sin(t), math.cos(t))); pet = abs(math.cos(t * 4.5)) ** 0.7; front = math.exp(-(a / 0.26) ** 2)
        if style == 'sun': return 0.034 + (0.062 + 0.03 * front) * abs(math.cos(t * 8)) ** 2.2   # rays
        if style == 'sun3': c_ = math.cos(t * 9); return 0.036 + (0.030 if c_ < 0 else 0.066 + 0.044 * front) * abs(c_) ** 1.15   # long and short rays in turn, the tallest in front
        if style == 'mukut': return 0.046 + 0.009 * pet + 0.034 * math.exp(-(a / 0.20) ** 2)
        if style == 'steps': c_ = abs(math.cos(t * 6)); return 0.034 + (0.016 if c_ > .45 else 0) + (0.018 if c_ > .78 else 0) + (0.020 * front if c_ > .78 else 0)   # stepped battlements
        if style == 'leaf': return 0.028 + 0.078 * math.exp(-(a / 0.34) ** 2) + 0.030 * math.exp(-((a - 1.35) / 0.22) ** 2)   # one tall leaf in front, a small one over each ear
        return 0.036 + 0.026 * pet * (1 - 0.35 * a / math.pi) + 0.052 * front
    def cr(t, h, off=0): i = t / math.tau * n % n; k = int(i); r = R[k] * (1 - i + k) + R[(k + 1) % n] * (i - k) + 0.005 + off + 0.16 * h; return Vector((math.sin(t) * r, cy - math.cos(t) * r, zb + h - tilt(t)))
    m = 14; V = [cr(i / 320 * math.tau, H(i / 320 * math.tau) * k / m, 0.0016 * math.sin(k / m * math.pi * 3) * (k < m - 1)) for i in range(320) for k in range(m + 1)]; F = [[i * (m + 1) + k, ((i + 1) % 320) * (m + 1) + k, ((i + 1) % 320) * (m + 1) + k + 1, i * (m + 1) + k + 1] for i in range(320) for k in range(m)]
    s.add('crown', V, F, gold, 'head', solid=0.003); s.balls('crrim', [cr(i / 200 * math.tau, H(i / 200 * math.tau), 0.002) for i in range(200)], 0.0022, gold, 'head', seg=8)
    for h, r, mm, k in ((0.0, 0.0042, gold, 130), (-0.0075, 0.0034, pearl, 84), (0.012, 0.0028, gold2, 150)): s.balls('crb', [cr(i / k * math.tau, h, 0.003) for i in range(k)], r, mm, 'head', seg=8)
    for i in range(9): t = i / 9 * math.tau; s.balls('crg', [cr(t, 0.027 if i else 0.036, 0.003)], 0.0062 if i else 0.0125, amber if i == 0 else (ruby, green)[i % 2], 'head', sc=(1, 1, 1.25), seg=16)
    if style == 'mukut':   # a warrior prince's tall crown: a ribbed dome in tiers with a finial, a toothed fan standing behind it like a halo
        def dome(u, v): t = u * math.tau; a = v * math.pi / 2; i = u * n % n; k = int(i); r = R[k] * (1 - i + k) + R[(k + 1) % n] * (i - k); w = max(.02, math.cos(a) ** .72) * (1 + .020 * abs(math.sin(8 * t)) ** .6 * math.sin(a * 2)) + .010 * abs(math.sin(v * math.pi * 3)) * (1 - v); return Vector((math.sin(t) * r * w, cy - math.cos(t) * r * w, zb + .030 + .112 * math.sin(a) - tilt(t) * (1 - v)))
        s.grid('crown', dome, 200, 44, gold, 'head', .003, 0); top_ = dome(0, 1); top_.x = 0; top_.y = cy
        s.balls('crf', [(top_ + Vector((0, 0, .006)), .0135), (top_ + Vector((0, 0, .023)), .0090), (top_ + Vector((0, 0, .036)), .0058), (top_ + Vector((0, 0, .046)), .0034)], .008, gold, 'head', seg=20)
        for v, rr, mm in ((.30, .0030, pearl), (.62, .0026, gold2)): s.balls('crb', [dome(i / (96 if rr > .0028 else 80), v) * 1.0 for i in range(96 if rr > .0028 else 80)], rr, mm, 'head', seg=8)
        fc = Vector((0, cy + .052, zb + .062)); A0 = math.radians(128)
        def fan(u, v, o=0.0): a = (u - .5) * 2 * A0; tooth = .0085 * abs(math.cos(u * 29 * math.pi)) ** .8 * max(0, (v - .82) / .18); r = .060 + .066 * v + tooth; return fc + Vector((math.sin(a) * r, .010 * math.cos(a) * v + o, math.cos(a) * r))
        s.grid('crown', fan, 232, 16, gold, 'head', .003, 0); s.balls('crr', [fan(i / 28, .86, -.0035) for i in range(29)], .0036, ruby, 'head', seg=10); s.balls('crr2', [fan(i / 70, .70, -.0035) for i in range(71)], .0023, pearl, 'head', seg=8); s.balls('crr3', [fan(i / 110, .44, -.0035) for i in range(111)], .0018, gold2, 'head', seg=8)
        s.strands('crl', [[fan((i + .5 + .32 * math.sin(k / 8 * math.pi)) / 28, .48 + .19 * k / 8, -.0036) for k in range(9)] for i in range(28)], .0013, gold2)
    if style == 'sun3':   # a raised rib up the middle of every ray, a pearl at its foot
        TT = [i / 18 * math.tau for i in range(18)]; s.strands('crl', [[cr(t, .030 + (H(t) - .034) * j / 8, .0032) for j in range(9)] for t in TT], .0013, gold2); s.balls('crp', [cr(t + math.tau / 36, .031, .0045) for t in TT], .0030, pearl, 'head', seg=10)
    s.strands('crl', [[cr(k * 0.012 * w, 0.02 + v * 0.07, 0.004) for v, w in [(j / 14, 13 * math.sin(j / 14 * math.pi) ** 0.7) for j in range(15)]] for k in (-1, 1)], 0.002, gold2)

def earrings(s, style='sun'):
    g = kit(s); gold, gold2, ruby, amber, green, pearl, hairm, J, eye, sh, arm, cz, wz, T = [g[k] for k in 'gold gold2 ruby amber green pearl hairm J eye sh arm cz wz T'.split()]
    ear = s.group('ears')
    for q in (-1, 1): e = [p for p in ear if p.x * q > 0]; lz = min(p.z for p in e); lo = [p for p in e if p.z < lz + 0.008]; c = sum(lo, Vector()) / len(lo); c = Vector((c.x + q * 0.009, c.y - 0.006, lz - 0.014)); (s.sun('kundala', c, (q * 0.8, -0.62, 0), 0.025, gold, amber, 'head', 12) if style == 'sun' else s.balls('kundala', [(c + Vector((0, 0, 0.006)), 0.0095), (c + Vector((0, 0, -0.013)), 0.0065), (c + Vector((0, 0, -0.023)), 0.0035)], 0.008, gold, 'head', seg=16)); s.balls('hook', [c + Vector((0, 0, 0.022))], 0.004, gold, 'head')

def moustache(s, curl_=1.0, long=1.0, droop=1.0, w=0.0005):
    g = kit(s); gold, gold2, ruby, amber, green, pearl, hairm, J, eye, sh, arm, cz, wz, T = [g[k] for k in 'gold gold2 ruby amber green pearl hairm J eye sh arm cz wz T'.split()]
    lips = s.group('lips'); lt = max(p.z for p in lips); nb_ = lt + 0.0125; random.seed(4); P = []; U_ = curl_
    for q in (-1, 1):
        for i in range(420):
            u = random.random(); x0 = 0.0005 + 0.021 * u; z0 = lt + 0.0005 + (0.0095 - 0.0055 * u) * random.random(); ln = 0.008 + 0.0095 * u * long; path = []; lf = random.random()
            for k in range(7): a = k / 6; x = x0 + ln * a; z = z0 - 0.0062 * droop * a * (1 - 0.3 * u) + 0.0085 * U_ * a * a * max(0, u - 0.55) * 2.2 - 0.0035 * u; h, nn = s.cast((q * x, -0.6, z), (0, 1, 0), 0.0006 + 0.0042 * lf * math.sin(math.pi * (0.25 + 0.65 * a))); path.append(h if h else path[-1])
            P.append(path)
    s.stache = s.strands('stache', P, w, hairm); s.facial.append(s.stache)

def eyes_brows(s, thick=1.0, burns=True):
    g = kit(s); gold, gold2, ruby, amber, green, pearl, hairm, J, eye, sh, arm, cz, wz, T = [g[k] for k in 'gold gold2 ruby amber green pearl hairm J eye sh arm cz wz T'.split()]
    B = []; el = s.group('helper-l-eye'); ex0, ex1 = min(p.x for p in el), max(p.x for p in el)
    for q in (-1, 1):   # full eyebrows on the brow bone, hair by hair
        for i in range(int(330 * thick)):
            u = random.random(); x0 = ex0 - 0.007 + (ex1 - ex0 + 0.017) * u; zc = eye.z + 0.0195 + 0.0055 * math.sin(min(1, u / 0.68) * math.pi / 2) - 0.0085 * max(0, u - 0.62) / 0.38; th = 0.0031 * thick * min(1, 0.35 + u * 4) * (1 - 0.78 * u) + 0.0005; z0 = zc + (random.random() - 0.5) * 2 * th; path = []
            for k in range(5): a = k / 4; x = x0 + 0.0065 * a; z = z0 + (0.0042 * (1 - u * 1.7)) * a; h, nn = s.cast((q * x, -0.6, z), (0, 1, 0), 0.0004 + 0.0009 * math.sin(a * 3)); path.append(h if h else path[-1])
            B.append(path)
    er = [p for p in s.group('ears') if p.x > 0]; ey = min(p.y for p in er); et = max(p.z for p in er)
    for q in ((-1, 1) if burns else ()):   # sideburns: hair at the temple, down to the middle of the ear
        for i in range(60):
            u = random.random(); z0 = et + 0.03 - 0.05 * random.random(); lo = min(1, max(0, (z0 - et + 0.035) / 0.05)); y0 = ey + 0.004 - (0.010 + 0.022 * lo) * u; path = []
            for k in range(5): a = k / 4; h, nn = s.cast((q * 0.6, y0 + 0.004 * a, z0 - 0.013 * a), (-q, 0, 0), 0.0006 + 0.0016 * math.sin(a * 3)); path.append(h if h else (path[-1] if path else Vector((q * 0.08, y0, z0))))
            B.append(path)
    s.brow = s.strands('brow', B, 0.0003 * max(1, thick), hairm); K = []
    for sd in 'lr':   # kajal: a dark line on the upper lid, drawn out a little at the corner
        q = 1 if sd == 'l' else -1; e = sorted(s.group('helper-%s-eyelashes-2' % sd), key=lambda p: abs(p.x)); x0, x1 = abs(e[0].x), abs(e[-1].x); L = []
        for i in range(12):
            b_ = [p for p in e if abs(abs(p.x) - (x0 + (x1 - x0) * i / 11)) < (x1 - x0) / 13]
            if b_: L.append(max(b_, key=lambda p: p.y) + Vector((0, -0.0007, 0)))
        K.append(L + [L[-1] + Vector((q * 0.003, 0.0012, -0.0004))])
    s.kajal = s.strands('kajal', K, 0.00075, mat('kaj', '#0c0809', 0.5)); s.facial += [s.brow, s.kajal]

def tilak(s, style='sun'):
    eye = kit(s)['eye']; m = lambda c: mat('til', c, 0.5); at = lambda x, z, o=0.0006: s.cast((x, -0.6, z), (0, 1, 0), o)[0]
    if style == 'sun': p = at(0, eye.z + 0.043); s.balls('tilak', [p], 0.0058, m('#e03a10'), 'head', sc=(1, 0.16, 1), seg=20); s.balls('tilak2', [p + Vector((0, -0.0009, 0))], 0.003, m('#ffc840'), 'head', sc=(1, 0.16, 1), seg=16)
    if style == 'tripundra': s.strands('tilak', [[at(x / 100 * 2.6 / 10, eye.z + 0.034 + 0.0085 * k, 0.0002) for x in range(-10, 11)] for k in range(3)], 0.0013, m('#f4efe4')); s.balls('tilak2', [at(0, eye.z + 0.0425, 0.0008)], 0.0036, m('#c8241c'), 'head', sc=(1, 0.2, 1), seg=16)
def neckpath(s, drop, r, side=0.085, top=0.05, long=False):   # the way a garland lies: over the shoulders, down to `drop` below the collarbone; long = hangs straight down from both sides of the neck to a round end
    g = kit(s); sh = g['sh']; pts = []; torso = s.bvh(lambda i: s.isb[i] and g['arm'](i) < 0.95 and s.co[i].z < sh.z + 0.1 and s.co[i].z < s.j('jaw').z - 0.03); n = 240
    for i in range(n): t = i / n * math.tau; f = 0.5 + 0.5 * math.cos(t); pts.append(Vector((side * math.sin(t) * (1 - 0.25 * max(0, 2 * f - 1)), 0.09 - 0.27 * f, sh.z + top - (drop + top) * f ** 1.25 - 0.045 * (1 - f) ** 3)))
    if long:
        K_ = [(0, .075, .075), (.060, .050, .080), (side * .98, -.010, .062), (side * 1.10, -.110, .004), (side * 1.08, -.150, -.30 * drop), (side * .92, -.150, -.62 * drop), (side * .56, -.150, -.90 * drop), (0, -.150, -drop)]; K_ = K_ + [(-x, y, z) for x, y, z in K_[-2:0:-1]]; m_ = len(K_); pts = []
        for i in range(n): u = i / n * m_; k = int(u); f = u - k; a, b, c, d = (Vector(K_[(k + j) % m_]) for j in (-1, 0, 1, 2)); q = .5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3); pts.append(Vector((q.x, q.y, sh.z + q.z)))
    def snap(q):
        h = torso.find_nearest(q); m_ = h[1] if h[1].dot(q - Vector((0, -0.03, q.z - 0.02))) > 0 else -h[1]
        p = h[0] + m_ * r * 1.05
        if getattr(s, 'over', None):   # lies on the cloth, not under it
            c_ = Vector((0, -0.03, p.z - 0.03)); d = (p - c_).normalized(); k = s.over.ray_cast(c_ + d * 0.5, -d, 0.45)
            if k[0] is not None and (k[0] - c_).length + r * 0.6 > (p - c_).length: p = k[0] + d * r * 0.95
        return p
    for _ in range(5):
        pts = [snap(q) for q in pts]
        for _ in range(3): pts = [(pts[i - 1] + 2 * pts[i] + pts[(i + 1) % n]) / 4 for i in range(n)]
    pts = [snap(q) for q in pts]; C_ = Vector((0, -0.03, 0))
    for _ in range(30 if getattr(s, 'over', None) else 6): sm_ = [(pts[i - 1] + 2 * pts[i] + pts[(i + 1) % n]) / 4 for i in range(n)]; pts = [m_ if (m_ - C_).xy.length >= (p_ - C_).xy.length else p_.lerp(m_, 0.35) for p_, m_ in zip(pts, sm_)]   # hangs evenly: bridges the folds, never sinks
    def clear_(q):   # over the shoulder muscle: lifted out along the skin wherever it still lies inside
        h = torso.find_nearest(q); m_ = h[1] if h[1].dot(h[0] - Vector((0, -0.03, h[0].z - 0.02))) > 0 else -h[1]; d = (q - h[0]).dot(m_); return h[0] + m_ * r * 1.05 if d < r * .95 and (q - h[0]).length < .05 else q
    for _ in range(4): pts = [clear_(q) for q in pts]; pts = [(pts[i - 1] + 4 * pts[i] + pts[(i + 1) % n]) / 6 for i in range(n)]
    return [clear_(q) for q in pts]
def garland(s, name, drop, r, m, side=0.085, step=1.9, top=0.05, gem=None):   # beads round the neck
    pts = neckpath(s, drop, r, side, top)
    s.trim(name, pts, r, m, r * step, 'near', True, 0.0, 10)
    if gem: p = min(pts, key=lambda q: q.z + abs(q.x)); s.balls(name + 'g', [p + Vector((0, -0.004, -r * 1.6))], r * 2.1, gem, 'near', sc=(1, 0.7, 1.25), seg=16)
def drape(s, col, border=None, w=0.17, side=1, folds=5, hip=0.0, off=0.012, tail=0.5):   # uttariya: over one shoulder, across the chest to the other hip, round the back
    g = kit(s); sh = g['sh']; torso = s.bvh(lambda i: s.isb[i] and g['arm'](i) < 0.6 and s.co[i].z < sh.z + 0.12); a_ = Vector((side * 0.135, 0, sh.z + 0.05)); b_ = Vector((-side * 0.17, 0, g['wz'] - 0.03 + hip)); c = (a_ + b_) / 2 + Vector((0, -0.02, 0)); d1 = (a_ - b_).normalized(); ax = Vector((0, 1, 0)).cross(d1).normalized(); ax = ax if ax.z > 0 else -ax; NU, NV = 120, 20; R = []
    for i in range(NU):
        t = i / NU * math.tau; d = d1 * math.cos(t) + Vector((0, -1, 0)) * math.sin(t); row = []
        for k in range(NV + 1): o = c + ax * ((k / NV - 0.5) * w * (0.72 + 0.28 * abs(math.sin(t)))); p, _ = s.cast(o + d * 0.7, -d, tree=torso); row.append((p - o).dot(d) if p else None)
        R.append(row)
    for i in range(NU):
        v = [x for x in R[i] if x is not None] or [0.12]; R[i] = [min(v, key=lambda y: abs(y)) if x is None else x for x in R[i]]
    for _ in range(14): R = [[max(R[i][k] * 0.6 + 0.4 * R[i][k], (R[i - 1][k] + R[(i + 1) % NU][k] + R[i][max(0, k - 1)] + R[i][min(NV, k + 1)]) / 4) for k in range(NV + 1)] for i in range(NU)]
    cl = cloth('utt', 0.55); B = srgb(border or shade(col, 0.6)); C = srgb(col); wv = lambda u, v: math.sin(v * folds * math.tau + 1.1 * math.sin(u * math.tau * 2))
    def f(u, v): i = int(round(u * NU)) % NU; t = i / NU * math.tau; d = d1 * math.cos(t) + Vector((0, -1, 0)) * math.sin(t); return c + ax * ((v - 0.5) * w * (0.72 + 0.28 * abs(math.sin(t)))) + d * (R[i][min(NV, int(round(v * NV)))] + off + 0.0034 * wv(u, v))
    tint = lambda u, v: B if v < 0.07 or v > 0.93 else tuple(x * (0.8 + 0.2 * wv(u, v)) for x in C); s.grid('drape', f, NU, NV, cl, 'near', 0.002, 1, tint)
    s.over = BVHTree.FromPolygons([v.co for v in s.parts[-1].data.vertices], [q.vertices[:] for q in s.parts[-1].data.polygons])
    if tail:   # its end falls behind the shoulder
        y0 = s.cast((side * 0.12, 0.6, sh.z - 0.05), (0, -1, 0))[0].y; s.grid('drapet', lambda u, v: Vector((side * (0.12 + (u - 0.5) * (0.11 + 0.05 * v)), y0 + 0.018 + 0.05 * v + 0.006 * math.sin(u * folds * 6), sh.z + 0.045 - 0.03 * (1 - min(1, v * 8)) * 0 - tail * v)), 40, 30, cl, 'spine01', 0.002, 0, lambda u, v: B if v > 0.93 or u < 0.05 or u > 0.95 else tuple(x * (0.8 + 0.2 * math.sin(u * folds * 6)) for x in C))
def topknot(s, r=0.034):   # a sage's hair: combed back from the hairline into a knot
    m = kit(s)['hairm']; sc_ = s.gi['scalp']; s.eyebrows.hide_render = True; s.take('cap', lambda i, c: sc_ in s.W[i] and c.z > s.j('l-eye').z + 0.066 - 0.05 * min(1, max(0, (c.y + 0.10) / 0.06)), m, off=0.003, solid=0.0015, sub=1, smooth=2); top = max(p.z for p in s.group('scalp')); K = Vector((0, -0.028, top + r * 0.72)); C = Vector((0, -0.045, s.j('l-eye').z + 0.03)); P = []; random.seed(3)
    hl = s.j('l-eye').z + 0.062
    for p in s.group('scalp') * 3:
        if p.z < hl - 0.05 * min(1, max(0, (p.y + 0.10) / 0.06)): continue   # a clean hairline: high over the brow, down behind the ear
        p = p + Vector([random.uniform(-0.006, 0.006) for _ in 'xyz']); a = (p - C).normalized(); b = (K - C).normalized(); L = []
        for k in range(12): d = a.lerp(b, k / 11).normalized(); h, n = s.cast(C + d * 0.5, -d, 0.0035 + 0.0045 * random.random() * min(1, k / 3)); L.append(h if h else C + d * 0.12)
        P.append(L)
    s.strands('combed', P, 0.0016, m); s.balls('knot', [K], r, m, 'head', sc=(1, 1, 0.92), seg=24); W_ = []
    for i in range(70): a0 = random.random() * 6.3; inc = random.uniform(-0.5, 0.5); W_.append([K + Euler((inc, inc * 0.7, a0)).to_matrix() @ Vector((math.cos(k / 14 * 3.4) * r * 1.03, math.sin(k / 14 * 3.4) * r * 1.03, r * 0.9 * math.sin(inc * 2 + k / 14 * 2 - 1))) .normalized() * r * 1.03 for k in range(15)])
    s.strands('wrap', W_, 0.0018, m); s.ring('tie', K - Vector((0, 0, r * 0.75)), (0, 0, 1), 0.01, mat('tie', '#c8641c', 0.6), off=0.0, prof=[(-0.5, 0), (0, 0.006), (0.5, 0)], bone='head', dist=0.08) if False else None
def beard(s, long=0.15, n=1500):
    g = kit(s); m = g['hairm']; lips = s.group('lips'); lz = min(p.z for p in lips); lx = max(p.x for p in lips); ez = g['eye'].z; jz = s.j('jaw').z; random.seed(9); P = []; et = min(p.y for p in s.group('ears'))
    for i in range(n):
        q = random.choice((-1, 1)); u = random.random() ** 0.8; side = u > 0.55
        if side: a = (u - 0.55) / 0.45; z = lz - 0.012 + (ez - 0.028 - lz) * a * random.random() ** 0.5; h, nn = s.cast((q * 0.6, -0.125 + (et - 0.004 + 0.125) * a * random.uniform(0.75, 1), z), (-q, 0, 0), 0.0005)
        else: x = q * 0.052 * random.random(); z = lz - 0.006 - 0.028 * random.random(); z = z if abs(x) < lx * 1.05 else z + 0.022 * random.random(); h, nn = s.cast((x, -0.6, z), (0, 1, 0), 0.0005)
        if not h or h.y > et + 0.004: continue
        ln = long * (0.35 + 0.65 * max(0, 1 - abs(h.x) / 0.062)) * random.uniform(0.7, 1) * (0.55 if h.z > lz else 1); L = []; w = random.uniform(-1, 1); ph = random.random() * 6
        for k in range(11): a = k / 10; L.append(Vector((h.x * (1 + 0.28 * math.sin(a * 2.2) - 0.75 * a * a) + 0.004 * math.sin(a * 8 + ph) * a, h.y + nn.y * 0.02 * math.sin(min(1, a * 1.6) * 1.57) + 0.022 * a * a + 0.006 * w * a, h.z - ln * a + 0.004 * a * (1 - a))) + Vector((nn.x * 0.012 * math.sin(a * 3), 0, 0)))
        P.append(L)
    s.beard = s.strands('beard', P, 0.00095, m); s.facial.append(s.beard)
def finish(s, head=1.1): face(s, s.facial + [s.eyelashes]); s.head = head; s.rig.pose.bones['head'].scale = (head,) * 3; return s

def stand(s):   # arms relaxed beside the body, feet under the hips
    for q, S_ in ((1, 'L'), (-1, 'R')): s.aim('upperleg01.' + S_, (-q * 0.03, -0.02, -1)); s.aim('lowerleg01.' + S_, (q * 0.02, 0.05, -1)); s.aim('foot.' + S_, (q * 0.25, -1, -0.45))
    for q, S_ in ((1, 'L'), (-1, 'R')): s.aim('upperarm01.' + S_, (q * 0.34, 0.03, -1)); s.aim('lowerarm01.' + S_, (q * 0.17, -0.3, -1)); s.aim('wrist.' + S_, (q * 0.05, -0.2, -1))
def lights(bg=(0.30, 0.24, 0.24), k=1.0):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; b = nt.nodes['Background']; b.inputs[1].default_value = 0.9 * k; g = nt.nodes.new('ShaderNodeTexGradient'); g.gradient_type = 'EASING'; tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, math.radians(90), 0); mp.inputs['Location'].default_value = (0.5, 0, 0); r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (0.03, 0.015, 0.015, 1); r.color_ramp.elements[1].color = (1.0, 0.86, 0.68, 1)
    nt.links.new(tc.outputs['Generated'], mp.inputs[0]); nt.links.new(mp.outputs[0], g.inputs[0]); nt.links.new(g.outputs[0], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs[0])
    light('AREA', (-1.7, -2.4, 2.7), 95 * k, 1.3, '#ffdcae'); light('AREA', (0.5, -2.6, 1.7), 34 * k, 1.6, '#ffd8b0'); light('AREA', (1.4, 1.8, 2.5), 120 * k, 0.8, '#ffe6b8'); light('AREA', (-1.6, 1.7, 2.2), 16 * k, 0.8, '#ffd9b0')
def reset(s):
    for b in s.rig.pose.bones: b.matrix_basis = Matrix()
    s.rig.pose.bones['head'].scale = (s.head,) * 3
def curl(s, S_, k):   # relaxed fingers
    for f in range(2, 6):
        for j in (1, 2, 3): b = s.rig.pose.bones['finger%d-%d.%s' % (f, j, S_)]; b.rotation_mode = 'XYZ'; b.rotation_euler = (math.radians(k * (0.8 + 0.12 * f)), 0, 0)
sm = lambda t, a, b: (lambda x: x * x * (3 - 2 * x))(min(1, max(0, (t - a) / (b - a))))
ZC, HH, WW, U = 1.135, 2.05, 1.2, 1.9   # the sprite window (metres) and one figure height
def sprite_cam(yaw=14):
    a = math.radians(yaw); d = 5.4; c = camera((-math.sin(a) * d, -math.cos(a) * d, ZC), (0, 0, ZC), 50); c.data.sensor_height = 24; c.data.lens = 24 * d / HH; return c
FINE = ('stache', 'brow', 'kajal', 'scales', 'trimp', 'beard', 'combed', 'curl', 'rivet', 'rim2', 'tilak', 'tilak2', 'wrap')   # no ink line on hair-thin pieces
def ink(s, w=0.0022): outline([s.b] + [o for o in s.parts if o.name.split('.')[0] not in FINE], w)
def still(s, which, out, h=800, spl=12):   # a look check: face | full
    if which == 'face': camera((-0.8, -1.75, 1.76), (0, -0.05, 1.755), 92); render(out, int(h * 0.8), h, spl)
    elif which == 'half': camera((-1.0, -2.9, 1.5), (0, -0.02, 1.48), 66); render(out, int(h * 0.8), h, spl)
    else: camera((-1.3, -5.4, 1.25), (0, 0, 1.0), 62); render(out, int(h * 0.625), h, spl)
    illustrate(out)
def play(s, act, out, fps, a, b, st, h):   # frames of an action; missing ones only
    import time; sprite_cam(); os.makedirs(out, exist_ok=True)
    for i in range(a, b, st):
        f = os.path.join(out, '%04d.png' % i)
        if os.path.exists(f): continue
        t = time.time(); act(s, i / fps); render(f + '.tmp.png', int(h * WW / HH), h, 10, True, 2); illustrate(f + '.tmp.png'); os.rename(f + '.tmp.png', f); print('frame %d %.1f' % (i, time.time() - t), flush=True)
def run(build, acts, smile=0.38):   # <who>.py face|full out.png   |   <who>.py <act> out_dir fps first last step height
    clear(); s = build(); lights(); w, out = sys.argv[1:3]; ink(s, 0.0011 if w == 'face' else 0.0022)
    if w in acts: play(s, acts[w], out, *map(int, sys.argv[3:8]))
    else: reset(s); stand(s); s.turn('head', 5, 0, 6); expr(s, mouthSmile=smile, cheekSquint=0.2, browOuterUp=0.12); still(s, w, out); print('still', out)
