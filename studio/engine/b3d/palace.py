"""A palace hall in 3D (Dec 22 2026): marble colonnade, cusped arches, brass lamps, polished floor; day and night. Rendered as one still per time of day; the engine moves the camera over it.
palace.py day|night out_dir scale samples   ->  <kind>.png + <kind>.json (lamp flames in set pixels)"""
from base import *
import json, random
W, H, M, F, HZ = 1080, 1920, int(os.environ.get('SET_M', 170)), 1700, 1150   # the engine's set size and margin; focal length and horizon line in set pixels
EYE = 1.5; PX, BAY, Y0, N, TOP = 2.35, 3.3, 7.6, 7, 6.6   # pillar rows at x = +-PX, first at depth Y0, N of them, hall height
O = []
def add(name, V, F_, m, smooth=True):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in V], [], F_); me.update(); me.materials.append(m); o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); O.append(o)
    if smooth: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); [setattr(q, 'use_smooth', True) for q in ()]
    return o
def box(name, a, b, m): (x0, y0, z0), (x1, y1, z1) = a, b; return add(name, [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)], [[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]], m, False)
def lathe(name, c, prof, m, n=40, flute=0, fl=(9, 9)):
    V = []; 
    for z, r in prof:
        for i in range(n): t = i / n * math.tau; q = r * (1 - (flute * (0.5 + 0.5 * math.cos(t * 16)) if fl[0] < z < fl[1] else 0)); V.append((c[0] + q * math.cos(t), c[1] + q * math.sin(t), c[2] + z))
    return add(name, V, [[k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i] for k in range(len(prof) - 1) for i in range(n)], m)
def petals(name, c, r, z, h, n, m, out=0.05, down=False):   # a ring of lotus petals
    V = []; F_ = []
    for i in range(n):
        t0 = i / n * math.tau; w = math.pi / n * 1.02; q = len(V); K = 6
        for k in range(K + 1):
            u = k / K; hw = w * math.sin(math.pi * min(1, 0.32 + 0.68 * u)) ** 0.7 if u < 1 else 0; rr = r + out * math.sin(u * 1.9); zz = z + (h * (1 - u) if down else h * u)
            for s_, b in ((-1, 0), (0, 0.022), (1, 0)): V.append((c[0] + (rr + b) * math.cos(t0 + s_ * hw), c[1] + (rr + b) * math.sin(t0 + s_ * hw), c[2] + zz))
        F_ += [[q + 3 * k + e, q + 3 * k + e + 1, q + 3 * k + e + 4, q + 3 * k + e + 3] for k in range(K) for e in (0, 1)]
    return add(name, V, F_, m)
def pillar(x, y, m, R=0.27):
    P = []; P.append(box('plinth', (x - R * 1.7, y - R * 1.7, 0), (x + R * 1.7, y + R * 1.7, 0.26), m['stone2'])); P.append(box('plinth', (x - R * 1.5, y - R * 1.5, 0.26), (x + R * 1.5, y + R * 1.5, 0.36), m['stone']))
    P.append(lathe('base', (x, y, 0.36), [(0, R * 1.42), (.05, R * 1.5), (.12, R * 1.42), (.15, R * 1.2), (.2, R * 1.3), (.25, R * 1.2), (.28, R)], m['stone'])); P.append(petals('petal', (x, y, 0.62), R * 1.0, 0, 0.26, 12, m['stone2'], 0.05))
    P.append(lathe('shaft', (x, y, 0), [(.6, R)] + [(.95 + 3.2 * k / 24, R * (1 - 0.13 * k / 24)) for k in range(25)] + [(4.3, R * .87)], m['stone'], 96, 0.055, (.96, 4.13)))
    for z, h in ((.92, .05), (2.5, .04), (2.62, .04), (4.14, .05)): P.append(lathe('band', (x, y, z), [(0, R * .95), (0, R * 1.07), (h * .5, R * 1.12), (h, R * 1.07), (h, R * .95)], m['gold']))
    P.append(petals('petal', (x, y, 4.24), R * .86, 0, .34, 12, m['stone2'], .16)); P.append(lathe('cap', (x, y, 4.22), [(0, R * .87), (.1, R * .95), (.24, R * 1.25), (.36, R * 1.55), (.38, R * 1.62), (.44, R * 1.62)], m['stone'])); P.append(box('abac', (x - R * 1.75, y - R * 1.75, 4.66), (x + R * 1.75, y + R * 1.75, 4.8), m['stone2'])); P.append(box('abac', (x - R * 1.8, y - R * 1.8, 4.73), (x + R * 1.8, y + R * 1.8, 4.76), m['gold']))
    return P
def foil(w, h, lobes=7, n=12, k=0.12):   # a cusped (multi-foil) pointed arch from (-w, 0) up over to (w, 0)
    C = lambda t: Vector((-w * math.cos(t) * (1 - 0.06 * math.sin(2 * t) ** 2), 0, h * (math.sin(t) ** 0.8 + 0.16 * max(0, 1 - abs(t - math.pi / 2) * 1.7) ** 1.6))); P = []
    for i in range(lobes * n + 1): t = i / (lobes * n) * math.pi; u = (i % n) / n; p = C(t); c = Vector((0, 0, h * 0.2)); P.append(p.lerp(c, k * (1 - math.sin(u * math.pi)) if 0 < i < lobes * n else 0))
    return P
def arch(name, at, ax, w, spring, h, top, m, rim, depth=0.24, gap=0.0):
    """wall with a cusped opening: centre `at` on the floor, running along the unit vector ax; half width w, springing height, crown h above it, wall top"""
    A = foil(w, h); W_ = w + gap; n = len(A); V = []; F_ = []; nv = Vector((-ax.y, ax.x, 0)) * depth / 2
    for sd in (-1, 1):
        for i_, p in enumerate([Vector((-W_, 0, 0))] * 1 + A + [Vector((W_, 0, 0))]):
            for q in (Vector((p.x, 0, spring + p.z)), Vector((p.x, 0, top))): V.append(Vector(at) + ax * q.x + Vector((0, 0, q.z)) + nv * sd)
    n += 2; b = 2 * n; o_ = [1, 2 * n - 1] + [2 * i for i in range(n - 1, -1, -1)]; F_ += [o_, [b + q for q in o_[::-1]]] + [[2 * i, 2 * i + 2, b + 2 * i + 2, b + 2 * i] for i in range(n - 1)] + [[0, b, b + 1, 1], [2 * n - 2, 2 * n - 1, b + 2 * n - 1, b + 2 * n - 2]]; n -= 2; R_ = [add(name, V, F_, m, False)]
    for off, r in ((0.05, 0.022), (0.16, 0.011)):   # gold line round the opening
        T = []; Fq = []; P = [p + (p - Vector((0, 0, h * .15))).normalized() * off for p in A]
        for sd in (-1, 1):
            q0 = len(T)
            for i, p in enumerate(P):
                d = (P[min(n - 1, i + 1)] - P[max(0, i - 1)]).normalized(); s_ = Vector((-d.z, 0, d.x)); base = Vector(at) + ax * p.x + Vector((0, 0, spring + p.z)) + nv * sd * 1.02; T += [base + (ax * s_.x + Vector((0, 0, s_.z))) * r * a + nv.normalized() * sd * r * b_ for a, b_ in ((1, 0), (0, 1), (-1, 0))]
            Fq += [[q0 + 3 * i + e, q0 + 3 * i + e + 1, q0 + 3 * i + e + 4, q0 + 3 * i + e + 3] for i in range(n - 1) for e in (0, 1)]
        R_.append(add('rim', T, Fq, rim))
    return R_
def curtain(x, y, z0, z1, w, ax, m, tie=0.42, side=1):   # a gathered drape, pulled to the pillar at `tie` of its height
    V = []; NU, NV = 90, 40
    for k in range(NV + 1):
        v = k / NV; pull = 1 - 0.68 * math.exp(-((v - tie) / 0.2) ** 2) - 0.12 * v * 0
        for i in range(NU + 1): u = i / NU; a = w * u * pull; V.append(Vector((x, y, z0 + (z1 - z0) * v)) + ax * a * side + Vector((-ax.y, ax.x, 0)) * (0.05 * math.sin(u * 44 + 2 * math.sin(v * 3)) * (0.5 + 0.5 * pull)))
    return add('curtain', V, [[k * (NU + 1) + i, k * (NU + 1) + i + 1, (k + 1) * (NU + 1) + i + 1, (k + 1) * (NU + 1) + i] for k in range(NV) for i in range(NU)], m)
def garland(a, b, sag, n, cols):   # marigolds on a thread
    for j, m in enumerate(cols):
        V = []; F_ = []; s = 8
        for i in range(j, n, len(cols)):
            u = i / (n - 1); c = Vector(a).lerp(Vector(b), u) - Vector((0, 0, sag * 4 * u * (1 - u))); q = len(V); r = 0.042
            for p in range(5):
                for t in range(s): x = p / 4 * math.pi; V.append(c + Vector((math.sin(x) * math.cos(t / s * math.tau), math.sin(x) * math.sin(t / s * math.tau), math.cos(x) * .8)) * r)
            F_ += [[q + p * s + t, q + p * s + (t + 1) % s, q + (p + 1) * s + (t + 1) % s, q + (p + 1) * s + t] for p in range(4) for t in range(s)]
        add('garland', V, F_, m)
FL = []
def flame(c, r, m, near=True): lathe('flame', c, [(0, 0), (r * .5, r * .75), (r * 1.1, r * .95), (r * 2, r * .6), (r * 3.4, 0)], m, 12); FL.append((Vector(c) + Vector((0, 0, r * 1.5)), r))
def hanging(x, y, z, m):   # a brass lamp on a chain, five wicks
    lathe('chain', (x, y, z), [(0.3, .012), (TOP - z, .012)], m['gold'], 6); lathe('lamp', (x, y, z), [(-.2, 0), (-.17, .03), (-.1, .035), (-.04, .16), (0, .24), (.03, .25), (.03, .21), (0, .05), (.12, .03), (.2, .06), (.26, .03), (.32, .015)], m['gold'], 28)
    for i in range(5): t = i / 5 * math.tau + .3; flame((x + .22 * math.cos(t), y + .22 * math.sin(t), z + .035), .026, m['fire'])
def standing(x, y, m, h=1.55):   # a tall temple lamp
    lathe('lamp', (x, y, 0), [(0, .24), (.05, .24), (.08, .17), (.14, .08), (.2, .045), (.5, .035), (.55, .07), (.6, .035), (1.0, .032), (1.05, .06), (1.1, .032), (h - .08, .03), (h - .04, .09), (h, .2), (h + .03, .21), (h + .03, .17), (h, .04), (h + .1, .03), (h + .16, .05), (h + .24, 0)], m['gold'], 28)
    for i in range(5): t = i / 5 * math.tau - 1.2; flame((x + .18 * math.cos(t), y + .18 * math.sin(t), h + .035), .034, m['fire'])
def build(night):
    m = dict(stone=mat('stone', '#e9dcc6', .55), stone2=mat('stone2', '#d3bd9c', .6), wall=mat('wall', '#dcc9ab', .7), gold=mat('gold', '#d9a03c', .3, 1.0), floor=mat('floor', '#cfc0a8', .16), inlay=mat('inlay', '#5d7f86', .2), teal=mat('teal', '#1d6f78', .75), teal2=mat('teal2', '#155058', .8), ceil=mat('ceil', '#a98a62', .8), o1=mat('o1', '#f09a1c', .7), o2=mat('o2', '#f6e6c8', .7), fire=mat('fire', '#ffd070', .5))
    p = m['fire'].node_tree.nodes['Principled BSDF']; p.inputs['Emission Color'].default_value = (1, .55, .16, 1); p.inputs['Emission Strength'].default_value = 26 if night else 9
    m['teal'].node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value = .4; yE = Y0 + BAY * (N - 1); near = []
    box('floor', (-9, -2, -.1), (9, yE + 9, 0), m['floor']); s = 1.1   # polished floor with inlaid lines and diamonds
    for i in range(-8, 9): box('inl', (i * s - .012 + s / 2, 0, 0), (i * s + .012 + s / 2, yE + 1, .002), m['inlay'])
    for k in range(int((yE + 1) / s) + 1):
        box('inl', (-9, k * s - .012, 0), (9, k * s + .012, .002), m['inlay'])
        for i in range(-3, 4): c = (i * s, (k + .5) * s); d = .16; add('dia', [(c[0] - d, c[1], .003), (c[0], c[1] - d, .003), (c[0] + d, c[1], .003), (c[0], c[1] + d, .003)], [[0, 1, 2, 3]], m['inlay'], False)
    for k in range(N):
        y = Y0 + BAY * k
        for q in (-1, 1): r = pillar(q * PX, y, m); near += r if k == 0 else []
        box('beam', (-PX - .3, y - .22, 5.95), (PX + .3, y + .22, TOP), m['stone2']); box('beamg', (-PX - .3, y - .23, 5.98), (PX + .3, y + .23, 6.03), m['gold'])
        arch('arch', (0, y, 0), Vector((1, 0, 0)), PX - .42, 4.55, 1.05, 5.96, m['wall'], m['gold'], .2, .42) if k in (N - 1,) else None
        if k < N - 1:
            for q in (-1, 1):
                arch('arch', (q * PX, y + BAY / 2, 0), Vector((0, 1, 0)), BAY / 2 - .42, 4.5, .95, 5.96, m['wall'], m['gold'], .26, .42)
            garland((-PX, y + .1, 4.62), (PX, y + .1, 4.62), .75, 74, (m['o1'], m['o2'])) if k in (1, 3) else None
        for q in (-1, 1): curtain(q * (PX + .0), y + .34, .5, 4.6, 1.15, Vector((0, 1, 0)), m['teal'], .4, 1) if 0 < k < N - 1 else None
    for k in (1, 3):   # teal drapes across the side aisles, tied back
        for q in (-1, 1): curtain(q * (PX + .28), Y0 + BAY * k + .05, .25, 5.9, 2.7, Vector((q, 0, 0)), m['teal'], .45, 1); box('rod', (min(q * PX, q * 5.5), Y0 + BAY * k, 5.86), (max(q * PX, q * 5.5), Y0 + BAY * k + .1, 5.96), m['gold'])
    hz = bpy.data.materials.new('hz'); hz.use_nodes = True; nt = hz.node_tree; nt.nodes.clear(); e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (*srgb('#26356e' if night else '#8fa6cf'), 1); nt.links.new(e.outputs[0], nt.nodes.new('ShaderNodeOutputMaterial').inputs[0])   # flat, misty silhouettes
    for x, y, h, w in ((-5, 105, 9, 2.0), (1.5, 125, 15, 2.6), (6.5, 110, 8, 1.8), (-14, 120, 11, 2.4), (-26, 110, 9, 2.4), (-40, 115, 13, 3), (17, 115, 11, 2.4), (28, 110, 8, 2.2), (42, 120, 13, 3)):   # temple towers far away
        lathe('tower', (x, y, -4), [(0, w), (4, w), (4.2, w * .92)] + [(4.2 + (h - .8) * i / 12, w * .9 * (1 - (i / 12) ** 2.2) + .25) for i in range(13)] + [(h + 3.6, .6), (h + 4, .5), (h + 4.4, .12), (h + 6, 0)], hz, 20)
    box('ceil', (-9, -2, TOP), (9, yE + .2, TOP + .2), m['ceil'])
    for q in (-1, 1):   # side aisles: outer walls with tall arched openings to the sky
        box('low', (q * 5.6 - .15, 0, 0), (q * 5.6 + .15, yE + 1, .9), m['wall']); [arch('side', (q * 5.6, Y0 - BAY / 2 + BAY * k, 0), Vector((0, 1, 0)), BAY / 2 - .5, 3.6, 1.1, TOP, m['wall'], m['gold'], .3, .5) for k in range(-1, N)]
        [box('sp', (q * 5.6 - .15, Y0 + BAY * (k - 1) - .5, .9), (q * 5.6 + .15, Y0 + BAY * (k - 1) + .5, 5), m['wall']) for k in range(-1, N + 1)]
        box('end', (q * PX, yE - .1, 0), (q * 9, yE + .1, TOP), m['wall'])
    yT = yE + 3.2   # the terrace beyond the last arch: a carved railing
    box('rail', (-6, yT, .95), (6, yT + .16, 1.08), m['stone']); box('rail', (-6, yT, 0), (6, yT + .16, .14), m['stone']); [lathe('bal', (i * .3, yT + .08, .14), [(0, .06), (.1, .085), (.3, .045), (.5, .03), (.6, .05), (.7, .03), (.81, .06)], m['stone'], 14) for i in range(-14, 15)]
    hanging(0, Y0 + BAY * .9, 3.75, m); hanging(0, Y0 + BAY * 3, 3.75, m); hanging(-1.25, Y0 + BAY * 2, 3.95, m); hanging(1.25, Y0 + BAY * 2, 3.95, m)
    for q in (-1, 1): standing(q * 1.62, Y0 + .7, m); standing(q * 1.62, Y0 + BAY * 2 + .5, m)
    return m, near
def lit(night):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']; b.inputs[0].default_value = (*srgb('#4668c8' if night else '#c4d8f6'), 1); b.inputs[1].default_value = .34 if night else .85; yE = Y0 + BAY * (N - 1)
    s = light('SUN', (-6, yE * .3, 8), 2.6 if night else 4.2, 1, '#8fb0ff' if night else '#ffd9a0', (2.0, yE * .3 + 3.2, 0)); s.data.angle = .02
    light('AREA', (0, 1, 5.6), 110 if night else 260, 4, '#7f98e8' if night else '#ffe6c8', (0, 12, 1.5))   # soft fill from where we stand
    for k in range(3): light('AREA', (0, Y0 + BAY * (2 * k + .5), 6.3), 75 if night else 190, 2.6, '#6f8ae0' if night else '#fff0dc', (0, Y0 + BAY * (2 * k + .5), 0))
    for o in bpy.data.objects:
        if o.type == 'LIGHT' and o.data.type == 'AREA': o.visible_glossy = False   # no lamp discs mirrored in the floor
    if night:
        for c, r in FL[::5]: light('POINT', c + Vector((0, -.12, .12)), 15, .1, '#ffa24a').data.shadow_soft_size = .12
def view(scale):
    w_, h_ = W + 2 * M, H + 2 * M; c = camera((0, 0, EYE), (0, 10, EYE), 50); c.data.sensor_height = 24; c.data.lens = 24 * F / h_; c.data.shift_y = (HZ - H / 2) / h_ if h_ >= w_ else 0; return int(w_ * scale), int(h_ * scale)
if __name__ == '__main__':
    kind, out, scale, spl = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4]); os.makedirs(out, exist_ok=True); clear(); m, near = build(kind == 'night'); lit(kind == 'night'); w_, h_ = view(scale)
    outline([o for o in O if o.name.split('.')[0] not in ('flame', 'garland', 'inl', 'dia', 'floor', 'rim', 'chain', 'bal', 'tower')], .006, '#5a3a22')
    f = '%s/%s.png' % (out, kind); render(f, w_, h_, spl, True); illustrate(f, flat=.4, sat=1.08); print('set', f, flush=True)
    P = [[round(W / 2 + F * c.x / c.y, 1), round(HZ - F * (c.z - EYE) / c.y, 1), round(F * r / c.y, 1)] for c, r in FL]; json.dump(dict(flames=P, M=M), open('%s/%s.json' % (out, kind), 'w'))
