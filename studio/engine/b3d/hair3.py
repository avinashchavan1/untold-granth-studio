"""Real head hair (owner, Dec 23 2026: "make him more real"): locks that come out from under the crown, sweep over the ears and fall behind the earrings; loose wisps and fly-aways;
an even short beard that thins at its edges; a moustache combed hair by hair; the fine fuzz that makes skin glow against the light. All measured on the resting face."""
from eye3 import *
ss = lambda t: (lambda x: x * x * (3 - 2 * x))(min(1.0, max(0.0, t)))
SPLIT.update(locks=(80, .0066, .000056, 44, .0046), mane=(84, .0050, .000056, 44, .0042), wisp=(12, .0020, .000048, 40, .0026), rstache=(1, .0001, .000056, 14, .0007))
def fine_(s): return getattr(s, 'fine', None) or (aperture(s), s.fine)[1]
def side(s, q, y, z): h = fine_(s).ray_cast(Vector((q * .3, y, z)), Vector((-q, 0, 0)), .3); return abs(h[0].x) if h[0] is not None and h[0].x * q > 0 else None
def mane(s, n=130, wisps=9, seed=31):
    """guides start under the crown at the temples, pass over the top of the ear, then hang behind the earring"""
    rg = np.random.default_rng(seed); m = kit(s)['hairm']; zb, ez, sh = s.zb, s.j('l-eye').z, s.j('l-shoulder').z; ear = [p for p in s.group('ears') if p.x > 0]; et, eb = max(p.z for p in ear), min(p.z for p in ear); ey = min(p.y for p in ear); P = []; W_ = []
    for q in (-1, 1):
        for i in range(n // 2):
            y0 = ey + .012 - .050 * rg.beta(1.25, 1.7); yE = rg.uniform(ey + .040, ey + .075); lay = rg.random(); z0 = zb + .010; z1 = sh - rg.uniform(.00, .11); ph = 2.4 * math.sin(y0 * 160) + rg.uniform(0, 1.1); last = None; L_ = []; dn = rg.uniform(.35, .62)
            for k in range(30):
                a = k / 29; z = z0 + (z1 - z0) * a; g = ss((z0 - z) / (z0 - (et * (1 - dn) + eb * dn))); y = y0 + (yE - y0) * g ** 1.25; x = side(s, q, y, z) or 0
                if last is not None: x = min(max(x, last - .0022), last + (.004 if z > eb else .0004))
                last = x; w = ss(a * 2.6 - .35); xx = x + .0025 + .016 * lay * min(1, a * 5) + .0105 * math.sin(math.pi * min(1, a * 1.25)) + .0088 * w * math.sin(a * 15 + ph); yy = y + .0110 * w * math.sin(a * 15 + ph + 1.4); h = fine_(s).ray_cast(Vector((q * xx, .6, z)), Vector((0, -1, 0)), 1.0) if z < sh + .10 else (None,); yy = max(yy, h[0].y + .005 + .012 * lay) if h[0] is not None else yy; L_.append(Vector((q * xx, yy, z)))
            P.append(L_)
        for i in range(wisps):
            y0 = rg.uniform(ey - .040, ey - .012); ln = rg.uniform(.07, .15); ph = rg.uniform(0, 6); last = None; L_ = []; cu = rg.uniform(.004, .009)
            for k in range(24):
                a = k / 23; z = zb + .006 - ln * a; y = y0 + .016 * a + cu * math.sin(a * 7 + ph) * a; x = side(s, q, y, z) or 0; x = max(x, (last or 0) - .0010); last = x; L_.append(Vector((q * (x + .0015 + .008 * a + cu * .8 * a * math.sin(a * 9 + ph)), y, z)))
            W_.append(L_)
    o = s.strands('mane', P, .003, m); hang(s, o, sh, ez - .05); w = s.strands('wisp', W_, .001, m); return o, w
def mouth(s):   # the border of the upper lip, corner height and half width
    lp = s.group('lips'); mc = max(p.x for p in lp); mz = np.mean([p.z for p in lp if p.x > mc - .004]); b = np.linspace(0, mc, 12); up = [max([p.z for p in lp if abs(abs(p.x) - x) < mc / 9] or [mz]) for x in b]; lo = [min([p.z for p in lp if abs(abs(p.x) - x) < mc / 9] or [mz]) for x in b]; return b, np.array(up), np.array(lo), mc, mz
def mid_(s, q): return sum((s.co[i] for i in q.vertices), Vector()) / len(q.vertices)   # the middle of a face on THIS body (the mesh itself holds the plain base figure)
def beardmask(s):
    b, up, lo, mc, mz = mouth(s); ear = [p for p in s.group('ears') if p.x > 0]; ey = min(p.y for p in ear); ez = s.j('l-eye').z; ym = min(p.y for p in s.group('lips') if abs(p.x) > mc - .004); chin = min((p for p in (s.co[i] for i in s.bidx) if abs(p.x) < .004 and mz - .06 < p.z < mz - .025), key=lambda p: p.y); ns = min((s.co[i] for i in s.bidx if abs(s.co[i].x) < .004 and ez - .06 < s.co[i].z < ez), key=lambda p: p.y).z
    def f(p):
        x = abs(p.x); u = min(1.15, max(0, (p.y - ym) / (ey - ym))); top = mz + .001 + (ez - .022 - mz) * u ** 1.55 - .006 * math.sin(math.pi * min(1, u)); d = ss((top - p.z) / .013) * ss((p.z - (chin.z - .052 + .030 * u)) / .026) * (1 - ss((u - 1.0) / .08))
        if x < mc + .002 and p.y < ym + .012:
            zu, zl = np.interp(x, b, up), np.interp(x, b, lo)
            if zl - .0022 < p.z < zu + .0008: return 0.0
            if p.z >= zu: d = .55 * ss((ns - .006 - p.z) / .004) * (1 - .5 * math.exp(-(x / .003) ** 2))
            elif x > .007 and p.z > zl - .010: d *= .35
        return d
    return f
def beard3(s, m, n=26000, lo=.0016, hi=.0046, k=1.0, seed=8):
    """3-day beard: density from the mask, each hair lies down along the skin; the shadow under it uses the same mask"""
    rg = np.random.default_rng(seed); f = beardmask(s); st = s.b.data.attributes['stub'].data
    for i, p in enumerate(s.co): st[i].value = .62 * k * f(p) if s.isb[i] and p.z > s.j('l-eye').z - .20 else 0
    ez = s.j('l-eye').z; fs = [q for q in s.b.data.polygons if all(s.isb[i] for i in q.vertices) and ez - .20 < mid_(s, q).z < ez and mid_(s, q).y < .03]; T = []
    for q in fs: v = [s.co[j] for j in q.vertices]; T += [(v[0], v[1], v[2])] + ([(v[0], v[2], v[3])] if len(v) == 4 else [])
    A = np.array([max(1e-12, ((t[1] - t[0]).cross(t[2] - t[0])).length) * max(f((t[0] + t[1] + t[2]) / 3), f(t[0]), f(t[1]), f(t[2])) for t in T]); P = []; tr = fine_(s)
    for i in rg.choice(len(T), int(n * k), p=A / A.sum()):
        a, b = rg.random(2); a, b = (a, b) if a + b < 1 else (1 - a, 1 - b); t = T[i]; c = t[0] + (t[1] - t[0]) * a + (t[2] - t[0]) * b; w = f(c)
        if rg.random() > w: continue
        h = tr.find_nearest(c); c, nn = h[0], h[1]; d = Vector((math.copysign(.12, c.x), .30, -1)) + Vector(rg.normal(0, .24, 3)); d = (d - nn * d.dot(nn)).normalized(); l = rg.uniform(lo, hi) * (.55 + .45 * w); P.append(np.array([tuple(c - nn * .0002 + d * l * j / 3 + nn * l * (.42 * j / 3 - .16 * (j / 3) ** 2)) for j in range(4)]))
    return curves('stub', P, .000042, m)
def moustache3(s, n=640, lift=.0060, thick=1.0, seed=4):
    """combed like a prince's: every hair follows one flowing line, down and out near the nose, along the lip, then past the corner of the mouth to a point that lifts"""
    rg = np.random.default_rng(seed); b, up, lo, mc, mz = mouth(s); tr = fine_(s); P = []; LX = mc + .0115; W_ = lambda u: thick * float(np.interp(u, (0, .08, .28, .52, .70, .86, 1), (.0032, .0044, .0054, .0047, .0035, .0022, .0010)))
    def line(u): x = -.0010 + LX * u; z = float(np.interp(min(abs(x), mc), b, up)); return x, z + W_(u) + .0011 + lift * ss((u - .60) / .42) ** 1.25
    for q in (-1, 1):
        for i in range(n):
            u0 = .76 * rg.beta(1.0, 1.25); v0 = rg.uniform(-1, 1) * rg.uniform(.75, 1.05) * (rg.uniform(1.1, 1.45) if rg.random() < .14 else 1); du = (.19 + .26 * u0) * rg.uniform(.5, 1.2); inn = 1 - ss(u0 / .36); lf = rg.random(); wob = rg.normal(0, .27); L_ = []
            if u0 < .05 and v0 > 0 and rg.random() < .7: continue   # the groove under the nose stays thin
            for k in range(10):
                a = k / 9; u = min(1.0, u0 + du * a * (1 - .35 * inn * a)); x, z = line(u); o = v0 * (1 - .35 * a) - (1.25 * inn + .25) * a + wob * a * a * 1.6 + .25 * a * ss((u - .6) / .4); h = tr.ray_cast(Vector((q * x, -.6, z + o * W_(u) - .0022 * inn * a * a)), Vector((0, 1, 0)), 2)
                if h[0] is None: break
                L_.append(h[0] + h[1] * (-.0002 + (.0006 + .0022 * lf) * math.sin(math.pi * min(.9, .06 + a * .75)) + .0016 * ss((u - .68) / .25)))
            if len(L_) > 6: P.append(L_)
    o = s.strands('rstache', P, .00004, kit(s)['hairm']); s.facial.append(o); return o
def fuzz(s, n=30000, seed=2):   # vellus hair: almost invisible from the front, a soft glow along the edges
    rg = np.random.default_rng(seed); ez = s.j('l-eye').z; tr = fine_(s); fs = [q for q in s.b.data.polygons if all(s.isb[i] for i in q.vertices) and ez - .22 < mid_(s, q).z < ez + .07 and mid_(s, q).y < .03]; A = np.array([q.area for q in fs]); P = []; e = s.eye3
    for i in rg.choice(len(fs), n, p=A / A.sum()):
        v = [s.co[j] for j in fs[i].vertices]; w = rg.dirichlet([1] * len(v)); c = sum((a * float(b) for a, b in zip(v, w)), Vector())
        if min((c - e[q][0]).length for q in e) < .0215: continue
        h = tr.find_nearest(c); nn = h[1]; d = Vector((math.copysign(.3, c.x), .45, -.75)) + Vector(rg.normal(0, .3, 3)); d = (d - nn * d.dot(nn)).normalized(); l = rg.uniform(.0008, .0022); P.append(np.array([tuple(h[0] + d * l * j / 2 * .8 + nn * l * (.6 * j / 2 - .1 * (j / 2) ** 2)) for j in range(3)]))
    return curves('fuzz', P, .000011, hairmat_('fuzzmat', .28, .3, .35))
def hairmat_(name, mel, red, ro): m = hairmat(mel, red, ro); m.name = name; return m
def rest_to_head(s, objs):   # pieces built on the resting face follow the head bone
    def ok(o):
        try: return o.name in bpy.data.objects
        except ReferenceError: return False
    R0 = s.rig.data.bones['head'].matrix_local.copy(); s.stuck = [x for x in s.stuck if ok(x[0]) and x[0] not in objs] + [(o, R0) for o in objs]
