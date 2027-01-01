"""Places of M25 (Dec 27 2026). kuru = the plain of Kurukshetra round Bhishma's bed of arrows, in four lights: kuru_dusk (the tenth day of the war), kuru_night, kuru_dawn (the sun has turned north), kuru_day.
The bed: his hips are at BED, his head points to +y, his feet to -y; the arrows stand in the earth and end under his body. Nothing of the bed is in the way of a camera that looks from the sides, from his feet or from above."""
from sets3 import *; import sets3
BED = (0, 0, .86); LOW = .36   # where his hips lie on the arrows; on the flowers, when the arrows are gone
def _arrow(c, d, L=.92, m=None, name='arr', r=.0050, vanes=True):   # nock end -> point; one arrow from the place c (its point) back along d
    wood, tip, fe, fe2 = m; d = V3(d).normalized(); Q = d.to_track_quat('Z', 'Y').to_matrix().to_4x4(); W = Matrix.Translation(V3(c)) @ Q; O = []
    O.append(P.lathe(name, (0, 0, 0), [(.05, 0), (.05, r), (L, r), (L + .012, r * 1.35), (L + .022, r * .6)], wood, 8)); O.append(P.lathe(name, (0, 0, 0), [(0, 0), (.035, .011), (.052, .0075), (.060, r)], tip, 6))
    for k in range(3 if vanes else 0): a = k * math.tau / 3; u = (math.cos(a), math.sin(a)); O.append(A(name, [(u[0] * r, u[1] * r, L - .17), (u[0] * .026, u[1] * .026, L - .13), (u[0] * .026, u[1] * .026, L - .03), (u[0] * r, u[1] * r, L - .015)], [[0, 1, 2, 3]], fe if k else fe2, False))
    [setattr(o, 'matrix_world', W @ o.matrix_world) for o in O]; return O
def arrowmats(): return mat('arrwood', '#8a5a2a', .5), mat('arrtip', '#c9ced6', .25, 1.0), mat('arrf', '#f2ead8', .8), mat('arrf2', '#c0202c', .8)
def under(x, y):   # height of his underside over the bed line, and whether his body is above this place: (half width by place along him)
    w = float(np.interp(y, (-.98, -.90, -.45, -.10, .18, .42, .52, .60, .78, .84), (.10, .13, .17, .19, .17, .23, .20, .07, .08, .05))); return abs(x) < w
def bedarrows(seed=7):   # arrows stand from the earth up to him: a loose grid, a little askew, every one different
    R = random.Random(seed); M = arrowmats(); n = 0
    for i in range(-3, 4):
        for j in range(-12, 11):
            x, y = i * .068 + R.uniform(-.016, .016), j * .078 + R.uniform(-.020, .020)
            if not under(x, y): continue
            top = BED[2] - .115 + (.055 if y > .55 else 0) + (.03 if y < -.5 else 0) - .25 * max(0, abs(x) - .12); tx, ty = R.uniform(-.10, .10) + x * .5, R.uniform(-.10, .10); d = V3((tx, ty, 1)); _arrow((x - tx * (top + .06), y - ty * (top + .06), -.06), d, top + .06, M, 'bedarr', .0052, False); n += 1   # they went through him from the front: the points are in the earth, the feathers above him (m25.py)
    print('arrows under him', n)
def banner(x, y, h, col, g, wood, turn=0, torn=False):
    P.lathe('pole', (x, y, 0), [(0, .035), (h, .022), (h + .05, .05), (h + .16, 0)], wood, 10); n = 14; V = []; a = math.radians(turn)
    for i in range(n + 1): u = i / n; w = 1.5 * u; z = .10 * math.sin(u * 7 + x) * u; V += [(x + w * math.cos(a), y + w * math.sin(a) + z, h - .10 - .10 * u), (x + w * math.cos(a), y + w * math.sin(a) + z * .8, h - .85 + .28 * u + (.10 * math.sin(i * 2.3) if torn else 0))]
    A('flag', V, [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1] for i in range(n)], col, True)
def wheel(c, r, tilt, turn, wood, g):
    had = set(bpy.data.objects); n = 40; ring = [(math.cos(i / n * math.tau), math.sin(i / n * math.tau)) for i in range(n)]; V = [(q * x, .05 * s, q * z) for q, s in ((r, -1), (r, 1), (r * .86, 1), (r * .86, -1)) for x, z in ring]; A('rim', V, [[k * n + i, k * n + (i + 1) % n, ((k + 1) % 4) * n + (i + 1) % n, ((k + 1) % 4) * n + i] for k in range(4) for i in range(n)], wood, False)
    for i in range(12): a = i / 12 * math.tau; o = P.lathe('spoke', (0, 0, 0), [(.05, .022), (r * .45, .030), (r * .88, .020)], g if i % 3 == 0 else wood, 8); o.matrix_world = Matrix.Rotation(a, 4, 'Y')
    o = P.lathe('hub', (0, 0, 0), [(-.10, 0), (-.10, .06), (-.05, .11), (.05, .11), (.10, .06), (.10, 0)], g, 20); o.matrix_world = Matrix.Rotation(math.pi / 2, 4, 'X'); W = Matrix.Translation(V3(c)) @ Matrix.Rotation(math.radians(turn), 4, 'Z') @ Matrix.Rotation(math.radians(tilt), 4, 'X'); [setattr(o, 'matrix_world', W @ o.matrix_world) for o in bpy.data.objects if o not in had]
def chariot(x, y, turn, wood, g, red, white, tip=0.0):   # a war car: curved golden front, rail, two great wheels, a pole and a white canopy (Bhishma's car: silver-white umbrella)
    had = set(bpy.data.objects); wheel((-.78, 0, .62), .62, 0, 90, wood, g); wheel((.78, 0, .62), .62, 0, 90, wood, g); P.box('floor_', (-.66, -.62, .66), (.66, .72, .74), wood); n = 22; V = []
    for i in range(n + 1): a = math.pi * (i / n); u, v = -.66 * math.cos(a), -.42 - .42 * math.sin(a); V += [(u, v, .70), (u * 1.05, v - .05, 1.30 + .12 * math.sin(a))]
    A('front', V, [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1] for i in range(n)], g, True); A('frontin', [(a * .97, b + .03, c) for a, b, c in V], [[2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2] for i in range(n)], red, True)
    [P.box('side_', (q * .66 - .03, -.42, .72), (q * .66 + .03, .70, 1.16), g) for q in (-1, 1)]; P.box('shaft', (-.05, -3.2, .60), (.05, -.6, .68), wood)
    [P.lathe('post_', (q * .60, .60, .72), [(0, .03), (2.0, .022)], g, 10) for q in (-1, 1)]; P.lathe('dome_', (0, .30, 2.70), [(0, .95), (.04, .96), (.22, .80), (.42, .45), (.52, .08), (.60, .05), (.74, 0)], white, 36); P.lathe('domeg', (0, .30, 2.66), [(0, .97), (.05, .98), (.05, .93)], g, 36)
    W = Matrix.Translation((x, y, 0)) @ Matrix.Rotation(math.radians(turn), 4, 'Z') @ Matrix.Rotation(math.radians(tip), 4, 'Y'); [setattr(o, 'matrix_world', W @ o.matrix_world) for o in bpy.data.objects if o not in had]
def tent(x, y, r, h, col, g):
    P.lathe('tent', (x, y, 0), [(0, r), (h * .45, r * .96), (h * .47, r * 1.10), (h * .75, r * .45), (h, .05), (h + .3, 0)], col, 18); P.lathe('tentg', (x, y, h * .45), [(0, r * 1.0), (.10, r * 1.10), (.12, r * .98)], g, 18)
def mist(y, k, col=(1.0, .86, .70), side=False):   # a thin veil that is thicker near the ground: the far plain melts into the light
    v = bpy.data.materials.new('mist'); v.use_nodes = True; nt = v.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new; e = N('ShaderNodeEmission'); e.inputs[0].default_value = (*col, 1); e.inputs[1].default_value = .8; x = N('ShaderNodeMixShader'); o = N('ShaderNodeOutputMaterial'); geo = N('ShaderNodeNewGeometry'); s_ = N('ShaderNodeSeparateXYZ'); q = N('ShaderNodeMapRange'); q.inputs['From Min'].default_value = 0; q.inputs['From Max'].default_value = 9; q.inputs['To Min'].default_value = k; q.inputs['To Max'].default_value = 0
    L(geo.outputs['Position'], s_.inputs[0]); L(s_.outputs[2], q.inputs[0]); L(q.outputs[0], x.inputs[0]); L(N('ShaderNodeBsdfTransparent').outputs[0], x.inputs[1]); L(e.outputs[0], x.inputs[2]); L(x.outputs[0], o.inputs[0]); a, b = -160, 160
    A('mist', [(y, a, 0), (y, b, 0), (y, b, 10), (y, a, 10)] if side else [(a, y, 0), (b, y, 0), (b, y, 10), (a, y, 10)], [[0, 1, 2, 3]], v, False).visible_shadow = False
def plain(mistcol=(1.0, .86, .70), k=1.0, lamps=0.0, flowers=False):
    gr = pbr('ground', 'dry_ground_01', 2.6, '#c89a6c', .45, bump=.03, gain=1.15, sat=.85); wood = pbr('wood', 'rosewood_veneer1', .8, '#8a5a34', .5, .5, bump=.002); g = gold_(); white = mat('whitec', '#efe9dc', .7); red = mat('redc', '#a01624', .7); saf = mat('safc', '#e88a1c', .7); blue = mat('bluec', '#24508c', .7); gm = mat('grass', '#8a7a3c', .9); R = random.Random(25)
    n = 60; V = [(x * 400 * abs(x), y * 400 * abs(y), 0) for y in np.linspace(-1, 1, n) for x in np.linspace(-1, 1, n)]; V = [(x, y, (0 if math.hypot(x, y) < 5 else .10 * math.sin(x * .31 + y * .2) + .10 * math.sin(y * .43 - 1)) - .02) for x, y, z in V]; A('earth', V, [[j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i] for j in range(n - 1) for i in range(n - 1)], gr, True)
    M_ = arrowmats()
    for _ in range(120):   # spent arrows in the earth all round, none near a camera path
        a, d = R.uniform(0, math.tau), R.uniform(4.6, 22); _arrow((d * math.cos(a), d * math.sin(a), -.05), (R.uniform(-.5, .5), R.uniform(-.5, .5), 1), R.uniform(.7, .95), M_, 'spent', .006)
    chariot(-7.5, 6.5, 150, wood, g, red, white, 14); chariot(9.5, 9.5, 215, wood, g, blue, red, -9); chariot(8.5, -8.5, 40, wood, g, red, white, 8); wheel((-4.9, -5.6, .48), .62, 62, 30, wood, g); wheel((5.2, 4.6, .30), .60, 78, 120, wood, g)
    for x, y, h, c, t in ((-5.4, 9.5, 4.6, red, 20), (6.2, 13, 5.2, saf, 10), (-11, 14, 5.5, white, 15), (13, 4, 4.8, blue, 12), (-12, -3, 5.0, saf, 18), (11.5, -9, 4.8, white, 8), (-8.5, -11, 5.2, blue, 14), (3.8, -14, 5.0, red, 10)): banner(x, y, h, c, g, wood, t, True)
    for i in range(26): a = i / 26 * math.tau + R.uniform(-.08, .08); d = R.uniform(52, 82); tent(d * math.cos(a), d * math.sin(a), R.uniform(2.2, 3.6), R.uniform(3.6, 5.4), (white, saf, red, blue, white)[i % 5], g); banner(d * math.cos(a) * .94, d * math.sin(a) * .94, R.uniform(5, 7.5), (red, saf, white, blue)[i % 4], g, wood, R.uniform(0, 30))
    bark, leaf = mat('bark', '#4a3424', .9), mat('leaf', '#4c5a24', .8)
    for i in range(20): a = i / 20 * math.tau + .1; d = 104 + 14 * math.sin(i * 2.1); tree((d * math.cos(a), d * math.sin(a), 0), 8 + 2 * math.sin(i * 1.7), 5.0, bark, leaf, 300 + i, 1800, .5)
    for i in range(420):   # tufts of dry grass
        a, d = R.uniform(0, math.tau), R.uniform(2.2, 16) ; x, y = d * math.cos(a), d * math.sin(a); V, F = [], []
        for j in range(9): b = R.uniform(0, math.tau); h = R.uniform(.05, .17); u, v = x + R.uniform(-.05, .05), y + R.uniform(-.05, .05); m = len(V); V += [(u - .004, v, 0), (u + .004, v, 0), (u + .05 * math.cos(b), v + .05 * math.sin(b), h)]; F.append([m, m + 1, m + 2])
        A('tuft', V, F, gm, False)
    for y, q in ((26, .10), (48, .26), (74, .42), (110, .6)): [mist(s * y, q * k, mistcol, z) for s in (-1, 1) for z in (False, True)]
    # a low bed of white cloth and flowers under the arrows: brought by those who watch over him
    if flowers:   # a cloth laid flat on the earth, its edge a little uneven, with a red border
        nx, ny = 26, 60; hh = lambda x, y: .018 + .010 * math.sin(x * 23 + y * 9) * math.sin(y * 17) + .006 * math.sin(x * 41 - y * 13); V = [((i / nx - .5) * (1.24 + .02 * math.sin(j * 1.3)), (j / ny - .5) * (2.56 + .02 * math.sin(i * 1.7)), hh(i / nx, j / ny)) for j in range(ny + 1) for i in range(nx + 1)]; F = [[j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i] for j in range(ny) for i in range(nx)]; edge = lambda f: min(f[0] % (nx + 1), nx - 1 - f[0] % (nx + 1)) < 2 or min(f[0] // (nx + 1), ny - 1 - f[0] // (nx + 1)) < 2
        A('cloth_', V, [f for f in F if not edge(f)], white, True); A('clothb', V, [f for f in F if edge(f)], red, True)
    if flowers:
        pet = [mat('fl%d' % i, c, .75) for i, c in enumerate(('#f08a10', '#ffb414', '#f6a21a', '#fff2dc', '#b8182c'))]
        for i in range(900):   # marigold heads along the border, loose petals everywhere on the cloth
            if i < 330: a = i / 330 * math.tau; k = 1 / max(abs(math.cos(a)) / .66, abs(math.sin(a)) / 1.32); q = 1 + R.uniform(-.05, .06); x, y = k * math.cos(a) * q, k * math.sin(a) * q; s = R.uniform(.016, .024); P.lathe('flower', (x, y, .012), [(0, 0), (.004, s * .8), (s * .5, s), (s * .9, s * .75), (s * 1.15, s * .3), (s * 1.18, 0)], pet[(i // 6) % 3], 11)
            else: x, y, a, s, z = R.uniform(-.56, .56), R.uniform(-1.2, 1.2), R.uniform(0, 6.3), R.uniform(.010, .019), .036; u, v = s * math.cos(a), s * math.sin(a); A('petal', [(x - u, y - v, z), (x + v * .55, y - u * .55, z + .004), (x + u, y + v, z + .006), (x - v * .55, y + u * .55, z + .004)], [[0, 1, 2, 3]], pet[i % 5], False)
    if lamps:
        lm = dict(gold=g, fire=glow('lampf', '#ffb648', 14)); [P.standing(x, y, lm, .95) for x, y in ((1.55, 1.75), (1.95, -1.9), (-1.7, 2.6))]; [setattr(light('POINT', (x, y, 1.15), lamps, .1, '#ffb070').data, 'shadow_soft_size', .08) for x, y in ((1.55, 1.75), (1.95, -1.9), (-1.7, 2.6))]
def _sun(p, e, c, ang=.02): s = light('SUN', p, e, 1, c, (0, 0, 0)); s.data.angle = ang; return s
def kuru_dusk(turn=None): plain((1.0, .50, .26), .85); sky('belfast_sunset_puresky', float(os.environ.get('SKY', 0)) if turn is None else turn, .75, .75, (1.10, .92, .82)); _sun((-13, 9, 4.2), 4.6, '#ffa860'); _sun((9, -9, 9), .7, '#93a8ee', .5); return .30
def kuru_night(): plain((.20, .28, .50), .6, 34, True); sky('kloofendal_48d_partly_cloudy_puresky', 200, .07, .10, (.32, .50, 1.5)); _sun((8, 9, 10), 1.5, '#9ab8ff'); return .55
def kuru_dawn(flowers=True): plain((1.0, .74, .48), .80, 9 if flowers else 0.0, flowers); sky('citrus_orchard_puresky', 90, .62, .95, (1.16, .97, .90)); _sun((13, 11, 5.0), 5.2, '#ffc88a'); _sun((-9, -9, 9), 1.0, '#e6e2ff', .5); return .42
def kuru_morning(): return kuru_dawn(False)   # the same dawn without Bhishma's cloth, flowers and lamps
def kuru_river():   # M27: the same morning, the river (Bhagirathi, Sauptika 10.13) a few steps behind whoever stands at the centre: its bed is pressed into the plain, whatever stood there is taken away
    ev = kuru_dawn(False); Y0, Y1 = 2.6, 44
    for o in list(bpy.data.objects):
        if o.type != 'MESH' or o.name.split('.')[0] in ('earth', 'mist'): continue
        b = sum((o.matrix_world @ V3(v) for v in o.bound_box), V3((0, 0, 0))) / 8
        if Y0 - .5 < b[1] < Y1 + 1: bpy.data.objects.remove(o)
    e = next(o for o in bpy.data.objects if o.name.split('.')[0] == 'earth'); sm = lambda x: (lambda u: u * u * (3 - 2 * u))(max(0, min(1, x)))
    for v in e.data.vertices: x, y, z = v.co; d = sm((y - Y0) / 1.8) * (1 - sm((y - Y1 + 6) / 6)); v.co.z = z * (1 - d) - .75 * d
    e.data.update(); w = mat('water', '#2c5f63', .04); p = w.node_tree.nodes['Principled BSDF']; p.inputs['IOR'].default_value = 1.33; N, L = w.node_tree.nodes.new, w.node_tree.links.new; geo = N('ShaderNodeNewGeometry'); b = None
    for sc, d in ((.55, .08), (2.6, .025), (9, .006)):
        n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = sc; n.inputs['Detail'].default_value = 3; mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.55, 1.5, 1); L(geo.outputs['Position'], mp.inputs[0]); L(mp.outputs[0], n.inputs['Vector']); q = N('ShaderNodeBump'); q.inputs['Distance'].default_value = d; L(n.outputs[0], q.inputs['Height']); L(b.outputs[0], q.inputs['Normal']) if b else None; b = q
    L(b.outputs[0], p.inputs['Normal']); A('water', [(-300, Y0, -.30), (300, Y0, -.30), (300, Y1, -.30), (-300, Y1, -.30)], [[0, 1, 2, 3]], w, False); R = random.Random(27); rm = [mat('reedm%d' % i, c, .8) for i, c in enumerate(('#7d8a3a', '#a29a50'))]
    for i in range(260):   # reeds along the edge, in clumps, none right behind the middle where faces are
        cx = R.choice((-5.2, -3.6, -2.5, 2.4, 3.7, 5.6, 7.5, -7.4)) + R.gauss(0, .35); y = Y0 + .75 + R.gauss(0, .22); h = R.uniform(.5, 1.25); a = R.uniform(0, math.tau); k = R.uniform(.08, .30) * h; A('reeds', [(cx - .006, y, -.4), (cx + .006, y, -.4), (cx + .5 * k * math.cos(a) + .005, y + .5 * k * math.sin(a), .55 * h - .2), (cx + .5 * k * math.cos(a) - .005, y + .5 * k * math.sin(a), .55 * h - .2), (cx + k * math.cos(a), y + k * math.sin(a), h - .2)], [[0, 1, 2, 3], [3, 2, 4]], rm[i % 2], False)
    return ev
def kuru_day(): plain((1.0, .90, .76), .8); sky('kloofendal_48d_partly_cloudy_puresky', 200, 1.0, 1.0); _sun((-7, -9, 13), 4.0, '#fff0d8'); return .42
