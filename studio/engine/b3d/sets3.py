"""Real 3D places behind the realistic figures (Dec 23 2026; the owner gave full freedom on set design). The figure stands at the origin and is rendered alone; each cut's background is one still made
here with exactly the same camera, so size, horizon and depth agree, and the lens blurs what lies behind him the way a portrait lens does.
sets3.py <out_dir> <module with CUTS, e.g. m22r> [cut,cut | all] [scale .75] [samples 64]
A cut names its place:  set='ghat' | 'chamber' | 'dream' | 'rangabhumi', spin=degrees the whole place is turned round the figure (another angle of the same place), stop=lens opening (small = more blur).
Textures and skies: Poly Haven (CC0), expected in $B3D_HOME/set/ ; download list in setup.sh."""
import sys, os, math, random; ARG = sys.argv[1:]; sys.argv = sys.argv[:1]
from base import *; import palace as P, numpy as np
TX = os.path.join(HOME, 'set'); A = P.add; V3 = Vector
def pbr(name, tex, size=1.0, tint=None, mix=0.0, rough=None, bump=.006, gain=1.0, sat=1.0, **k):
    """a scanned surface laid on by box mapping in metres"""
    m = mat(name, '#808080', .6, **k); nt = m.node_tree; N, L = nt.nodes.new, nt.links.new; p = nt.nodes['Principled BSDF']; g = N('ShaderNodeNewGeometry'); mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / size,) * 3; L(g.outputs['Position'], mp.inputs[0])
    def im(s, cs): f = os.path.join(TX, '%s_%s.jpg' % (tex, s)); t = N('ShaderNodeTexImage'); t.image = bpy.data.images.load(f, check_existing=True); t.image.colorspace_settings.name = cs; t.projection = 'BOX'; t.projection_blend = .15; L(mp.outputs[0], t.inputs[0]); return t.outputs[0]
    h = N('ShaderNodeHueSaturation'); h.inputs['Value'].default_value = gain; h.inputs['Saturation'].default_value = sat; L(im('diff', 'sRGB'), h.inputs['Color']); c = h.outputs[0]
    if tint: x = N('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY' if mix >= 0 else 'MIX'; x.inputs['Factor'].default_value = abs(mix); L(c, x.inputs['A']); x.inputs['B'].default_value = (*srgb(tint), 1); c = x.outputs['Result']
    n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .45; n.inputs['Detail'].default_value = 5; r = N('ShaderNodeMapRange'); r.inputs['To Min'].default_value = .72; r.inputs['To Max'].default_value = 1.18; L(g.outputs['Position'], n.inputs['Vector']); L(n.outputs[0], r.inputs[0]); y = N('ShaderNodeVectorMath'); y.operation = 'SCALE'; L(c, y.inputs[0]); L(r.outputs[0], y.inputs['Scale']); L(y.outputs[0], p.inputs['Base Color'])   # weather: large soft stains, so no wall is one colour
    if rough is None: L(im('rough', 'Non-Color'), p.inputs['Roughness'])
    else: p.inputs['Roughness'].default_value = rough
    b = N('ShaderNodeBump'); b.inputs['Distance'].default_value = bump; L(im('disp', 'Non-Color'), b.inputs['Height']); L(b.outputs[0], p.inputs['Normal']); return m
def glow(name, col, e): m = mat(name, col, .5); p = m.node_tree.nodes['Principled BSDF']; p.inputs['Emission Color'].default_value = (*srgb(col), 1); p.inputs['Emission Strength'].default_value = e; return m
def sky(hdr, turn=0.0, k=1.0, see=None, tint=(1, 1, 1)):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; N, L = nt.nodes.new, nt.links.new; b = nt.nodes['Background']; e = N('ShaderNodeTexEnvironment'); e.image = bpy.data.images.load(os.path.join(TX, hdr + '.hdr'), check_existing=True); tc = N('ShaderNodeTexCoord'); mp = N('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, 0, math.radians(turn)); L(tc.outputs['Generated'], mp.inputs[0]); L(mp.outputs[0], e.inputs[0]); s = N('ShaderNodeVectorMath'); s.operation = 'MULTIPLY'; s.inputs[1].default_value = tint; L(e.outputs[0], s.inputs[0]); L(s.outputs[0], b.inputs[0]); lp = N('ShaderNodeLightPath'); q = N('ShaderNodeMath'); q.operation = 'MULTIPLY_ADD'; L(lp.outputs['Is Camera Ray'], q.inputs[0]); q.inputs[1].default_value = (see or k) - k; q.inputs[2].default_value = k; L(q.outputs[0], b.inputs[1])
# ---- pieces ----
def tower(c, w, h, m, gold, flag=None, n=5, seed=0):
    """a north Indian temple spire: square plan with stepped faces, curving in, fine courses, ribbed crown, gold pot and flag; small copies of itself climb its sides"""
    plan = []; K = [(-1, 1), (-.72, 1), (-.72, 1.10), (-.38, 1.10), (-.38, 1.20), (.38, 1.20), (.38, 1.10), (.72, 1.10), (.72, 1)]
    for i in range(4): a = i * math.pi / 2; plan += [(x * math.cos(a) + y * math.sin(a), -x * math.sin(a) + y * math.cos(a)) for x, y in K]
    q = len(plan); rows = [(0, 1.08), (.05, 1.08), (.05, 1.0), (.20, 1.0), (.20, 1.10), (.235, 1.10), (.235, .98)]; J = 46
    for j in range(J + 1): u = j / J; r = .96 * (1 - .74 * u ** 2.3); z = .235 + .765 * u; rows += [(z, r * (1.0 if j % 2 else .955)), (z + .006, r * (1.0 if j % 2 else .955))]
    V = [(c[0] + x * w * r, c[1] + y * w * r, c[2] + z * h) for z, r in rows for x, y in plan]; R = len(rows); A('spire', V, [[k * q + i, k * q + (i + 1) % q, (k + 1) * q + (i + 1) % q, (k + 1) * q + i] for k in range(R - 1) for i in range(q)] + [[(R - 1) * q + i for i in range(q)]], m, False)
    r = w * .30; t = c[2] + h; V = []; S_ = 72; pr = [(0, .75), (.05, .8), (.10, 1.15), (.20, 1.35), (.30, 1.15), (.34, .6), (.42, .5)]
    for z, k in pr: V += [(c[0] + r * k * (1 + .07 * math.cos(24 * a)) * math.cos(a), c[1] + r * k * (1 + .07 * math.cos(24 * a)) * math.sin(a), t + z * r * 3) for a in (i / S_ * math.tau for i in range(S_))]
    A('amalaka', V, [[k * S_ + i, k * S_ + (i + 1) % S_, (k + 1) * S_ + (i + 1) % S_, (k + 1) * S_ + i] for k in range(len(pr) - 1) for i in range(S_)], m); P.lathe('pot', (c[0], c[1], t + 1.2 * r), [(0, r * .2), (.1 * r, r * .5), (.5 * r, r * .62), (.9 * r, r * .35), (1.1 * r, r * .2), (1.3 * r, r * .3), (1.9 * r, .01)], gold, 24)
    if flag:
        z = t + 3 * r; P.lathe('staff', (c[0], c[1], t + 1.2 * r), [(0, .03 * w), (3.4 * r, .02 * w)], gold, 8); G = 14; A('flag', [(c[0] + w * 1.3 * i / G, c[1] + .10 * w * math.sin(i * .8 + seed), z + 1.55 * r - .10 * w * (i / G) ** 2 + s * w * .34 * (1 - i / G)) for i in range(G + 1) for s in (-1, 1)], [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1] for i in range(G)], flag)
    if n:
        for i in range(4): a = i * math.pi / 2; tower((c[0] + 1.02 * w * math.sin(a), c[1] + 1.02 * w * math.cos(a), c[2] + h * .10), w * .40, h * .52, m, gold, None, 0)
        for i in range(4): a = (i + .5) * math.pi / 2; tower((c[0] + 1.28 * w * math.sin(a), c[1] + 1.28 * w * math.cos(a), c[2]), w * .27, h * .40, m, gold, None, 0)
def kiosk(c, r, h, m, gold, dome):   # a small domed pavilion on pillars, as they stand along the river
    x, y, z = c; P.box('kb', (x - r * 1.25, y - r * 1.25, z), (x + r * 1.25, y + r * 1.25, z + .32), m)
    for i in range(8): a = (i + .5) / 8 * math.tau; q = (x + r * math.cos(a), y + r * math.sin(a), z + .32); P.lathe('kp', q, [(0, .13), (.12, .13), (.16, .085), (h * .5, .075), (h * .52, .10), (h * .56, .075), (h - .2, .07), (h - .12, .12), (h, .15)], m, 16)
    P.lathe('ke', (x, y, z + .32 + h), [(0, r * 1.0), (0, r * 1.22), (.16, r * 1.22), (.16, r * 1.05), (.12, r * 1.6), (.17, r * 1.6), (.34, r * 1.02), (.55, r * 1.02)], m, 48); P.lathe('kd', (x, y, z + .87 + h), [(0, r * .98)] + [(r * 1.05 * math.sin(t), r * (1.0 * math.cos(t) + .10 * math.sin(2 * t))) for t in (i / 14 * math.pi / 2 for i in range(15))], dome, 48); P.lathe('kf', (x, y, z + .87 + h + r * 1.03), [(0, .10), (.08, .15), (.2, .11), (.26, .04), (.36, .08), (.6, 0)], gold, 16)
def tree(c, h, r, bark, leaf, seed=1, n=9000, s=.16):   # a broad crown of real little leaves
    R = np.random.default_rng(seed); P.lathe('trunk', c, [(0, r * .13), (h * .3, r * .08), (h * .75, r * .05)], bark, 12); B = [(R.normal(0, .42, 3) * (r, r, r * .55) + (c[0], c[1], c[2] + h * .72), r * R.uniform(.28, .5)) for _ in range(22)]; V = []; F = []; L_ = [V3(b[0]) for b in B]
    for i in range(n):
        b, q = B[i % len(B)]; d = R.normal(0, 1, 3); d /= np.linalg.norm(d); p = b + d * q * R.uniform(.72, 1.04) * (1, 1, .8); u = R.normal(0, 1, 3); u -= d * u.dot(d) * .7; u /= np.linalg.norm(u); v = np.cross(d, u); v /= np.linalg.norm(v); k = len(V); w = s * R.uniform(.6, 1.2); V += [tuple(p - u * w), tuple(p + v * w * .45), tuple(p + u * w), tuple(p - v * w * .45)]; F.append([k, k + 1, k + 2, k + 3])
    A('leaves', V, F, leaf, False)
def cushion(c, a, b, h, m, gold=None, turn=0.0, tilt=0.0, e=.42):   # a stuffed pillow: superellipsoid with creases toward the corners
    V = []; nu, nv = 96, 48; T = Matrix.Rotation(turn, 3, 'Z') @ Matrix.Rotation(tilt, 3, 'X'); f = lambda x, p_: math.copysign(abs(x) ** p_, x)
    for j in range(nv + 1):
        t = -math.pi / 2 + math.pi * j / nv
        for i in range(nu): g = i / nu * math.tau; k = 1 + .012 * math.sin(g * 26) * math.cos(t) ** 6; V.append(V3(c) + T @ V3((a * f(math.cos(t), .75) * f(math.cos(g), e) * k, b * f(math.cos(t), .75) * f(math.sin(g), e) * k, h * f(math.sin(t), .95))))
    A('cushion', V, [[j * nu + i, j * nu + (i + 1) % nu, (j + 1) * nu + (i + 1) % nu, (j + 1) * nu + i] for j in range(nv) for i in range(nu)], m)
    if gold:
        W = []; r = .009
        for i in range(nu * 2):
            g = i / (nu * 2) * math.tau; o = V3((a * f(math.cos(g), e) * 1.012, b * f(math.sin(g), e) * 1.012, 0))
            for k in range(6): W.append(V3(c) + T @ (o * (1 + r / max(a, b) * math.cos(k / 6 * math.tau + i * .6)) + V3((0, 0, r * math.sin(k / 6 * math.tau + i * .6)))))
        q = nu * 2; A('cord', W, [[i * 6 + k, i * 6 + (k + 1) % 6, ((i + 1) % q) * 6 + (k + 1) % 6, ((i + 1) % q) * 6 + k] for i in range(q) for k in range(6)], gold)
def drape(x0, x1, y, z0, z1, m, folds=9, deep=.09, hem=None, tie=None):   # a hanging silk; tie = (height 0-1, toward 0 or 1, how much)
    V = []; NU, NV = 220, 50; R = random.Random(x0 * 7 + y)
    ph = [R.uniform(0, 6) for _ in range(4)]
    for k in range(NV + 1):
        v = k / NV; g = tie[2] * math.exp(-((v - tie[0]) / .24) ** 2) if tie else 0
        for i in range(NU + 1): u = i / NU; x = x0 + (x1 - x0) * u; e = x0 if not tie or tie[1] == 0 else x1; x = x + (e - x) * g; V.append((x, y + deep * (1 - .4 * g) * (math.sin(u * folds * math.tau + ph[0] + .5 * math.sin(v * 2 + ph[1])) + .35 * math.sin(u * folds * 2.3 * math.tau + ph[2])), z0 + (z1 - z0) * v))
    A('silk', V, [[k * (NU + 1) + i, k * (NU + 1) + i + 1, (k + 1) * (NU + 1) + i + 1, (k + 1) * (NU + 1) + i] for k in range(NV) for i in range(NU)], m)
    if hem: A('hem', [(a, b - .004, c) for a, b, c in V[:4 * (NU + 1)]], [[k * (NU + 1) + i, k * (NU + 1) + i + 1, (k + 1) * (NU + 1) + i + 1, (k + 1) * (NU + 1) + i] for k in range(3) for i in range(NU)], hem)
def lattice(x0, x1, y, z0, z1, m, s=.17, t=.018):   # a pierced stone screen: stars and hexagons
    n = int((x1 - x0) / s) + 1; h = s * .866; r = int((z1 - z0) / h) + 1
    def bar(a, b): d = V3((b[0] - a[0], 0, b[1] - a[1])); l = d.length; d /= l; q = V3((-d.z, 0, d.x)) * t; o = V3((a[0], y, a[1])); e = V3((b[0], y, b[1])); A('jali', [o - q, o + q, e + q, e - q] + [p + V3((0, .06, 0)) for p in (o - q, o + q, e + q, e - q)], [[0, 1, 2, 3], [4, 7, 6, 5], [0, 4, 5, 1], [2, 6, 7, 3], [1, 5, 6, 2], [0, 3, 7, 4]], m, False)
    for j in range(r + 1): z = z0 + j * h; bar((x0, z), (x1, z)) if z < z1 else None
    for q in (1, -1):
        for i in range(-n, 2 * n):
            a = V3((x0 + i * s, 0, z0)); b = V3((x0 + i * s + q * (z1 - z0) / 1.732, 0, z1)); c = [max(0, min(1, (X - a.x) / (b.x - a.x))) for X in (x0, x1)]; l, u = min(c), max(c)
            if u - l > .01: p, w = a.lerp(b, l), a.lerp(b, u); bar((p.x, p.z), (w.x, w.z))
def gold_(): return mat('gold', '#d8a044', .26, 1.0)
def lampm(e): f = glow('fire', '#ffb648', e); return dict(gold=gold_(), fire=f)
# ---- places ---- the figure stands at the origin, facing -y (toward the camera)
def ghat():
    """the river steps at noon: Karna stands on the last platform with the water behind him (3.293.21-23); the brahmin comes down the steps, a temple above them"""
    st = pbr('steps', 'red_sandstone_pavement', 2.4, '#ffdcb4', .55, bump=.01, gain=1.35, sat=.8); wall = pbr('wall', 'large_sandstone_blocks_01', 2.6, '#ffdcb0', .4, bump=.02, gain=1.9, sat=.8); carve = pbr('carve', 'old_sandstone_02', 2.2, '#ffcf98', .55, bump=.03, gain=1.6, sat=.9); white = pbr('white', 'white_sandstone_blocks_02', 3.0, '#fff0dc', .4, bump=.01, gain=1.25, sat=.6); g = gold_(); bark = mat('bark', '#5a4030', .9); leaf = mat('leaf', '#5f8a30', .45); leaf2 = mat('leaf2', '#86a53c', .45); [setattr(q.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'], 'default_value', .18) for q in (leaf, leaf2)]; fl = mat('flag', '#e8641a', .6); red = mat('flag2', '#c42222', .6); lm = lampm(5)
    w = mat('water', '#1f5a5e', .035); p = w.node_tree.nodes['Principled BSDF']; p.inputs['IOR'].default_value = 1.33; N, L = w.node_tree.nodes.new, w.node_tree.links.new; geo = N('ShaderNodeNewGeometry'); b = None
    for sc, d in ((.55, .10), (2.6, .030), (9, .007)): n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = sc; n.inputs['Detail'].default_value = 3; mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.55, 1.5, 1); L(geo.outputs['Position'], mp.inputs[0]); L(mp.outputs[0], n.inputs['Vector']); q = N('ShaderNodeBump'); q.inputs['Distance'].default_value = d; L(n.outputs[0], q.inputs['Height']); L(b.outputs[0], q.inputs['Normal']) if b else None; b = q
    L(b.outputs[0], p.inputs['Normal']); A('water', [(-400, 1.6, -.42), (400, 1.6, -.42), (400, 500, -.42), (-400, 500, -.42)], [[0, 1, 2, 3]], w, False)
    P.box('plat', (-30, -5.2, -.9), (30, 1.25, 0), st); [P.box('step', (-30, 1.25 + .4 * i, -.9), (30, 1.65 + .4 * i, -.16 * (i + 1)), st) for i in range(3)]
    for x in (-2.35, 2.6): P.box('pier', (x - .34, .55, 0), (x + .34, 1.23, .62), carve); P.box('pier', (x - .40, .49, .62), (x + .40, 1.29, .72), carve); P.lathe('dip', (x, .89, .72), [(0, .22), (.05, .22), (.1, .12), (.3, .07), (.7, .06), (.78, .13), (.84, .06), (1.2, .055), (1.26, .16), (1.32, .23), (1.35, .19), (1.32, .03), (1.5, .03), (1.6, 0)], g, 28); [P.flame((x + .17 * math.cos(t), .89 + .17 * math.sin(t), 2.075), .030, lm['fire']) for t in (0, 1.26, 2.5, 3.8, 5.0)]
    kiosk((-4.6, 2.6, -.9), 1.05, 2.4, carve, g, white); kiosk((7.4, 5.2, -.9), 1.2, 2.5, carve, g, white)
    # the other bank: steps, temples, trees, mist
    for i in range(6): P.box('bank', (-190, 74 + 1.3 * i, -1), (190, 74 + 1.3 * (i + 1), -.2 + .48 * (i + 1)), wall); P.box('edge', (-190, 73.9 + 1.3 * i, -.32 + .48 * (i + 1)), (190, 74.1 + 1.3 * i, -.19 + .48 * (i + 1)), white)
    for i, x in enumerate(np.arange(-66, 70, 13.5)): kiosk((x + 3 * math.sin(i * 2.4), 78.5, 1.6), 1.5, 2.9, white if i % 2 else carve, g, (white, carve)[i % 2]); P.box('stair', (x + 5.6, 73.4, -1), (x + 7.0, 82, 2.9), carve)
    P.box('bank', (-190, 82, -1), (190, 160, 2.7), st); [tree((x + 2.2 * math.sin(x), 84.5 + 1.5 * math.cos(x * 1.3), 2.6), 4.2 + 1.3 * math.sin(x * 2.1), 3.0, bark, (leaf, leaf2)[i % 2], 200 + i, 1500, .42) for i, x in enumerate(np.arange(-62, 63, 4.3))]
    for x, y, r, h, f in ((-9.5, 90, 3.1, 17, fl), (6.8, 88, 2.4, 12.5, red), (19, 94, 3.5, 20, fl), (-26, 92, 2.8, 15, red), (-44, 96, 3.8, 21, fl), (38, 90, 2.6, 13, red), (56, 97, 3.6, 19, fl)): tower((x, y, 2.7), r, h, carve if x % 2 else white, g, f, seed=int(x))
    for i, x in enumerate(range(-70, 80, 11)): P.box('house', (x - 3.4, 101, 2.7), (x + 3.4, 107, 8 + 2.6 * math.sin(i * 1.7)), wall); tree((x + 4.8 + 1.5 * math.sin(i * 3.1), 87 + 3 * math.cos(i * 2.3), 2.7), 7.5 + 1.8 * math.sin(i * 2.2), 4.2, bark, leaf if i % 2 else leaf2, i + 2, 5200, .34)
    # our bank, seen when we look back from the water: broad steps, a carved gate, the big temple, a banyan
    for i in range(8): P.box('up', (-30, -5.2 - .42 * (i + 1), -.9), (30, -5.2 - .42 * i, .15 * (i + 1)), st)
    P.box('terr', (-60, -90, -.9), (60, -8.5, 1.2), st); tower((-6.2, -38, 1.2), 2.5, 12.5, carve, g, fl); tower((5.6, -44, 1.2), 2.8, 15, white, g, red, seed=2); tower((16, -50, 1.2), 3, 15, carve, g, fl, seed=5); tower((-18, -48, 1.2), 3, 14, white, g, red, seed=7); kiosk((2.9, -17, 1.2), 1.15, 2.5, carve, g, white); kiosk((-4.3, -19, 1.2), 1.15, 2.5, carve, g, white)
    [tree((x, y, 1.2), h, 3.6, bark, l_, 70 + i, 11000, .20) for i, (x, y, h, l_) in enumerate(((.3, -52, 7.5, leaf), (-11.5, -40, 7.5, leaf2), (10.5, -36, 7, leaf), (-1.6, -60, 9, leaf2)))]; [P.box('wall2', (x, -62, 1.2), (x + 13.6, -61, 4.4), wall) for x in range(-56, 56, 14)]; [P.lathe('dipas', (x, -5.45, .17), [(0, .16), (.04, .16), (.08, .09), (.5, .05), (.9, .045), (.96, .13), (1.0, .19), (1.02, .16), (1.0, .02), (1.2, 0)], g, 24) for x in (-1.9, 1.9)]
    o1, o2 = mat('o1', '#f28a12', .7), mat('o2', '#ffc21a', .7)
    for x in (-2.35, 2.6): P.garland((x - .34, .47, .60), (x + .34, .47, .60), .20, 24, (o1, o2))
    P.garland((-1.9, -5.45, 1.1), (1.9, -5.45, 1.1), .42, 74, (o1, o2)) if 0 else None
    R = random.Random(4); pet = [mat('pet%d' % i, c, .6) for i, c in enumerate(('#f28a12', '#ffc21a', '#d8306a'))]
    for i in range(170): x, y = R.uniform(-3.5, 3.5), R.uniform(1.9, 16); a = R.uniform(0, 6); s = R.uniform(.025, .05); A('float', [(x + s * math.cos(a + k * 1.257), y + s * math.sin(a + k * 1.257), -.405) for k in range(5)], [[0, 1, 2, 3, 4]], pet[i % 3], False)
    sky('kloofendal_48d_partly_cloudy_puresky', 200, 1.0, 1.0); s = light('SUN', (-6, -9, 14), 4.2, 1, '#fff0d4', (0, 0, 0)); s.data.angle = .012
    for y, k in ((72, .05), (86.2, .07), (99, .14), (-27, .03), (-46, .08), (-58, .12)):   # warm river mist, thicker near the ground
        v = bpy.data.materials.new('mist'); v.use_nodes = True; nt = v.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new; e = N('ShaderNodeEmission'); e.inputs[0].default_value = (1.0, .90, .76, 1); e.inputs[1].default_value = .95; x = N('ShaderNodeMixShader'); o = N('ShaderNodeOutputMaterial'); geo = N('ShaderNodeNewGeometry'); s_ = N('ShaderNodeSeparateXYZ'); q = N('ShaderNodeMapRange'); q.inputs['From Max'].default_value = 16; q.inputs['To Min'].default_value = k * 1.5; q.inputs['To Max'].default_value = 0; L(geo.outputs['Position'], s_.inputs[0]); L(s_.outputs[2], q.inputs[0]); L(q.outputs[0], x.inputs[0]); L(N('ShaderNodeBsdfTransparent').outputs[0], x.inputs[1]); L(e.outputs[0], x.inputs[2]); L(x.outputs[0], o.inputs[0]); m_ = A('mist', [(-300, y, -.4), (300, y, -.4), (300, y, 40), (-300, y, 40)], [[0, 1, 2, 3]], v, False); m_.visible_shadow = False; m_.visible_glossy = False; m_.visible_diffuse = False
    return .55
def chamber():
    """Karna's bedchamber at night: carved sandstone and gilded wood, crimson and blue silk, brass lamps, the moon behind a pierced screen"""
    fl = pbr('floor', 'marble_01', 2.0, '#d8c4b0', .6, .14, bump=.001); wall = pbr('wall', 'old_sandstone_02', 1.7, '#f0dcc4', .5, bump=.010, gain=1.45, sat=.55); carve = pbr('carve', 'large_sandstone_blocks_01', 1.4, '#f4e2cc', .5, bump=.010, gain=1.6, sat=.5); wood = pbr('wood', 'rosewood_veneer1', 1.0, '#a86a48', .5, .32, bump=.001); red = pbr('red', 'velour_velvet', .8, '#b0142a', -.86, .55, bump=.001); blue = pbr('blue', 'crepe_satin', .7, '#1c4696', -.86, .36, bump=.001); cream = pbr('cream', 'quatrefoil_jacquard_fabric', .5, '#f0d9b0', -.6, .42, bump=.002); lm = lampm(34); g = lm['gold']
    [setattr(q.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'], 'default_value', .35) for q in (red, blue, cream)]
    P.box('floor', (-9, -9, -.1), (9, 9, 0), fl); P.box('ceil', (-9, -9, 4.6), (9, 9, 4.8), wood); [P.box('beam', (-9, y - .10, 4.38), (9, y + .10, 4.6), wood) for y in np.arange(-8, 9, 1.1)]
    m = dict(stone=carve, stone2=wall, gold=g, wall=wall)
    for turn in (0, 1, 2, 3):   # four walls, each with three cusped windows, a pierced screen and curtains
        Q = Matrix.Rotation(turn * math.pi / 2, 4, 'Z'); n0 = len(bpy.data.objects); had = set(bpy.data.objects); Y = 5.4
        P.box('low', (-5.4, Y - .16, 0), (5.4, Y + .16, .92), wall); P.box('ledge', (-5.4, Y - .24, .92), (5.4, Y + .2, 1.0), carve); P.box('goldline', (-5.4, Y - .19, .80), (5.4, Y - .15, .84), g); P.box('frieze', (-5.4, Y - .22, 3.72), (5.4, Y + .2, 3.84), carve); P.box('goldline', (-5.4, Y - .235, 3.76), (5.4, Y - .21, 3.80), g); P.box('top', (-5.4, Y - .16, 3.8), (5.4, Y + .16, 4.6), wall)
        for x in (-3.6, 0, 3.6): P.arch('win', (x, Y, .3), V3((1, 0, 0)), 1.12, 1.75, .95, 3.5, carve, g, .30, .68); lattice(x - 1.15, x + 1.15, Y + .05, 1.0, 3.2, carve); lathe_(x, Y, g)
        for a_, b_ in ((-5.4, -4.72), (-2.48, -1.12), (1.12, 2.48), (4.72, 5.4)): P.box('side', (a_, Y - .13, .92), (b_, Y + .13, 3.72), wall)
        for x in (-1.8, 1.8): drape(x - .62, x + .62, Y - .42, .12, 3.7, red if turn % 2 == 0 else blue, 7, .06, g, (.45, 0 if x < 0 else 1, .62)); P.lathe('tie', (x + (-.42 if x < 0 else .42), Y - .42, 1.72), [(0, .15), (.03, .17), (.07, .17), (.1, .15)], g, 20)
        [setattr(o, 'matrix_world', Q @ o.matrix_world) for o in bpy.data.objects if o not in had]
    for x, y in ((-2.7, 2.7), (2.7, 2.7), (-2.7, -2.7), (2.7, -2.7)): P.TOP = 4.6; [setattr(o, 'scale', (.82, .82, .945)) or setattr(o, 'location', (x * .18, y * .18, 0)) for o in P.pillar(x, y, m, .24)]
    # the bed, to his left behind him
    bx, by = -.55, 2.75; P.box('bed', (bx - 1.15, by - 1.0, .32), (bx + 1.15, by + 1.1, .50), wood); P.box('bedg', (bx - 1.17, by - 1.02, .40), (bx + 1.17, by - .99, .44), g); [P.lathe('leg', (bx + i, by + j, 0), [(0, .07), (.06, .09), (.12, .05), (.2, .08), (.32, .07)], g, 20) for i in (-1.05, 1.05) for j in (-.9, 1.0)]
    cushion((bx, by, .60), 1.12, 1.0, .14, cream, g, e=.22); cushion((bx - .5, by + .75, .90), .42, .16, .27, red, g, tilt=.25, e=.5); cushion((bx + .45, by + .75, .90), .42, .16, .27, blue, g, tilt=.25, e=.5); cushion((bx, by + .42, .80), .85, .15, .15, red, g, e=.35)
    [P.lathe('post', (bx + i, by + j, .5), [(0, .06), (.1, .045), (.3, .035), (.34, .06), (.4, .035), (1.2, .03), (1.24, .055), (1.3, .03), (2.3, .028), (2.36, .07), (2.5, 0)], g, 20) for i in (-1.1, 1.1) for j in (-.95, 1.05)]; drape(bx - 1.1, bx + 1.1, by + 1.1, .5, 2.85, blue, 11, .05, g); P.box('canopy', (bx - 1.16, by - 1.0, 2.80), (bx + 1.16, by + 1.12, 2.86), wood); drape(bx - 1.15, bx + 1.15, by - 1.0, 2.52, 2.82, red, 13, .025, g)
    for x, y in ((1.15, 2.3), (-2.0, 1.5), (2.05, -1.2), (-1.5, -2.6), (1.2, -3.1), (-3.3, 4.2), (3.4, 3.9)): P.standing(x, y, lm, 1.42)
    P.TOP = 4.5
    for x, y, z in ((.62, 3.9, 2.75), (-1.7, 4.3, 2.95), (-.9, -3.7, 2.75), (1.7, -4.1, 2.95), (3.8, .6, 2.8), (-3.8, .5, 2.8)): P.hanging(x, y, z, lm)
    sky('belfast_sunset_puresky', 0, .08, .35, (.40, .62, 1.5)); mo = light('SUN', (5, 9, 7.5), 5.0, 1, '#8fb2ff', (0, 0, .5)); mo.data.angle = .01
    for c, r in P.FL[::5]: light('POINT', c + V3((0, 0, .16)), 15, .1, '#ffbd80').data.shadow_soft_size = .10
    q = light('AREA', (0, 0, 4.3), 150, 5, '#7c94e6', (0, 0, 0)); q.visible_glossy = False; return .55
def guest(x, y, z, img, flip=False):   # a far-away guest: a cut-out picture of a real figure (art/b3d/people_real.py <who> full; 2.2 m of world from top to bottom), upright, facing -y, at his own height, feet on the step
    m = bpy.data.materials.get('g_' + img)
    if not m:
        m = bpy.data.materials.new('g_' + img); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new; i = N('ShaderNodeTexImage'); i.image = bpy.data.images.load(os.path.join(HOME, 'guests', img + '.png'), check_existing=True); i.extension = 'CLIP'
        d = N('ShaderNodeBsdfDiffuse'); e = N('ShaderNodeEmission'); e.inputs[1].default_value = .24; a = N('ShaderNodeAddShader'); mx = N('ShaderNodeMixShader'); L(i.outputs[0], d.inputs[0]); L(i.outputs[0], e.inputs[0]); L(d.outputs[0], a.inputs[0]); L(e.outputs[0], a.inputs[1]); L(i.outputs[1], mx.inputs[0]); L(N('ShaderNodeBsdfTransparent').outputs[0], mx.inputs[1]); L(a.outputs[0], mx.inputs[2]); L(mx.outputs[0], N('ShaderNodeOutputMaterial').inputs[0])
    im = m.node_tree.nodes['Image Texture'].image; W0, H0 = im.size; px = np.empty(W0 * H0 * 4, 'f'); im.pixels.foreach_get(px); foot = int(np.flatnonzero((px.reshape(H0, W0, 4)[..., 3] > .5).any(1))[0]) / H0
    H_ = 2.2; z -= foot * H_; w = H_ * W0 / H0 / 2; o = A('guest', [(x - w, y, z), (x + w, y, z), (x + w, y, z + H_), (x - w, y, z + H_)], [[0, 1, 2, 3]], m, False); u = o.data.uv_layers.new(name='UVMap'); X = (1, 0, 0, 1) if flip else (0, 1, 1, 0); [setattr(o.data.uv_layers[0].uv[k], 'vector', (X[k], (0, 0, 1, 1)[k])) for k in range(4)]; return o
SEATS = (['raja07', 'raja12', 'shalya', 'raja19', 'raja05', 'shakuni', 'duryodhana', 'raja02', 'jayadratha', 'raja15', 'raja09', 'virata', 'raja20', 'kalinga', 'raja21', 'raja10'], ['vipra%02d' % i for i in (1, 6, 4, 13, 14, 9, 25, 16, 5, 22, 15, 29, 10, 27, 28)] + ['tapasvi'],
         ['raja%02d' % i for i in (1, 3, 4, 6, 8, 11, 13, 14, 16, 17, 18, 22, 23, 24)] + ['bhagadatta', 'sudakshina'], ['vipra%02d' % i for i in (2, 3, 7, 8, 11, 12, 17, 18, 19, 20, 21, 23, 24, 26)] + ['batu', 'arcaka'])   # M23
AWAY = ('kalinga', 'arcaka')   # not in the arena until the owner decides about their faces (Dec 26 2026); their places stay empty, everybody else keeps his own
DEV = (0, 7.0, 6.1); TARGET = (0, 9.0, 7.42)   # the hole in the device and the golden target beyond it, both on one line from the archer's bow (0, 0, 1.45) (M23)
def rangabhumi():
    """Draupadi's swayamvara ground (Adi 1.176.15-24): level open ground with a wall round it, white pavilions like Himalaya peaks with golden lattice, flowers, seated kings; the device hangs high in the air with a small hole, the golden target beyond it"""
    fl = pbr('floor', 'large_sandstone_blocks_01', 2.6, '#f2dcbc', .5, .55, bump=.004, gain=1.5, sat=.5); st = pbr('stone', 'marble_01', 2.2, '#fbf3e4', .55, .30, bump=.001, gain=1.25, sat=.35); st2 = pbr('stone2', 'old_sandstone_02', 1.7, '#f6e4c8', .5, bump=.008, gain=1.6, sat=.5)
    wood = pbr('wood', 'rosewood_veneer1', 1.0, '#a86a48', .5, .32, bump=.001); red = pbr('red', 'velour_velvet', .8, '#a01024', -.92, .75, bump=.001, sat=1.2); rug = mat('rug', '#5c0711', 1.0); rug.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = 0; blue = pbr('blue', 'crepe_satin', .7, '#1f55a8', -.86, .36, bump=.001); saf = pbr('saf', 'crepe_satin', .7, '#f0941c', -.86, .40, bump=.001); gr = pbr('green', 'crepe_satin', .7, '#1d7a56', -.86, .40, bump=.001); cr = pbr('cream', 'crepe_satin', .7, '#f3e6cc', -.80, .45, bump=.001)
    g = mat('gold', '#d9a03c', .26, 1.0); sk = [mat('sk%d' % i, c, .55) for i, c in enumerate(('#7a4c30', '#8d5b3a', '#6a4029'))]; bl = mat('hairb', '#140d09', .6); wh = mat('hairw', '#d8d2c6', .7); m = dict(stone=st, stone2=st2, gold=g, wall=st2); R = random.Random(11)
    P.box('ground', (-40, -40, -.12), (40, 40, 0), fl); P.box('rug', (-1.5, -7, 0), (1.5, 9.5, .012), rug); [P.box('rugg', (x - .05, -7, .012), (x + .05, 9.5, .016), g) for x in (-1.36, 1.36)]
    for turn in range(4):   # a pavilion on each side, so every camera angle has a place behind it
        Q = Matrix.Rotation(turn * math.pi / 2, 4, 'Z'); had = set(bpy.data.objects); Y = 13.5; P.TOP = 6.2
        for j in range(3): P.box('step', (-9.6, Y - 1.2 + j * 1.05, 0), (9.6, Y + 5, .45 * (j + 1)), st if j % 2 else st2); P.box('stepg', (-9.6, Y - 1.215 + j * 1.05, .45 * (j + 1) - .05), (9.6, Y - 1.19 + j * 1.05, .45 * (j + 1) - .01), g)
        for i in range(-4, 5):
            P.pillar(i * 2.2, Y + 2.6, m, .20)
            P.box('pier', (i * 2.2 - .36, Y + 2.46, 4.8), (i * 2.2 + .36, Y + 2.74, 6.05), st2)   # covers the joint between two arches
            if i < 4: P.arch('arc', (i * 2.2 + 1.1, Y + 2.6, 0), V3((1, 0, 0)), .82, 4.0, .85, 6.1, st, g, .22, .30); drape(i * 2.2 + .25, i * 2.2 + 1.95, Y + 4.4, 1.35, 5.6, (red, blue, saf, gr)[(i + turn) % 4], 9, .06, g)
        P.box('roof', (-9.7, Y + 2.2, 6.0), (9.7, Y + 5, 6.35), st2); P.box('roofg', (-9.7, Y + 2.16, 6.08), (9.7, Y + 2.2, 6.16), g); [tower((i * 4.4, Y + 3.8, 6.3), .95, 3.4 if i else 4.8, st, g, saf, 0, i) for i in (-2, -1, 0, 1, 2)]
        P.garland((-8.8, Y + 2.3, 5.6), (0, Y + 2.3, 5.6), .7, 150, [mat('mg1', '#f09a1c', .7), mat('mg2', '#f6e6c8', .7)]); P.garland((0, Y + 2.3, 5.6), (8.8, Y + 2.3, 5.6), .7, 150, [mat('mg1', '#f09a1c', .7), mat('mg3', '#c8242c', .7)])
        side = SEATS[turn]   # the guests stand on the steps: kings on two sides, brahmins on the other two; nobody is there twice
        for k, who in enumerate(side): j = k % 2; i = k // 2 - (len(side) // 2 - 1) / 2; p = (i * 2.25 + (.56 if j else -.56) + R.uniform(-.14, .14), Y - .55 + j * 1.05, .45 * (j + 1), who, R.random() < .5); who in AWAY or guest(*p)
        P.box('rail', (-9.6, Y - 1.36, .92), (9.6, Y - 1.20, 1.04), st); P.box('rail', (-9.6, Y - 1.36, 0), (9.6, Y - 1.20, .16), st); [P.lathe('bal', (i * .32, Y - 1.28, .16), [(0, .06), (.1, .085), (.3, .045), (.5, .03), (.6, .05), (.7, .03), (.78, .06)], st, 14) for i in range(-30, 31)]
        [setattr(o, 'matrix_world', Q @ o.matrix_world) for o in bpy.data.objects if o not in had]
    # the device: two tall gilded masts carry a beam; from it hangs a wooden wheel with a small round hole in its middle; the plain golden disc hangs behind the hole
    x, y, z = DEV; tx, ty, tz = TARGET   # the target hangs on the archer's own line through the hole, higher and farther
    for yy, top in ((y, 7.9), (ty, 9.3)):
        for q in (-1, 1): P.lathe('mast', (q * 2.5, yy, 0), [(0, .26), (.25, .26), (.3, .14), (1, .10), (1.05, .15), (1.12, .10), (4, .085), (4.05, .13), (4.12, .085), (top, .075), (top + .05, .14), (top + .2, .14), (top + .4, .05), (top + .6, 0)], g, 28)
        P.box('beam', (-2.6, yy - .08, top - .18), (2.6, yy + .08, top), wood)
    [P.lathe('cord', (q * .55, y, z + .70), [(0, .014), (7.74 - z - .70, .014)], g, 8) for q in (-1, 1)]; [P.lathe('cord', (q * .14, ty, tz + .30), [(0, .010), (9.14 - tz - .30, .010)], g, 8) for q in (-1, 1)]
    def ring(name, r0, r1, yy, th, mm, n=96): V = [(x + r * math.cos(a), yy + s * th, z + r * math.sin(a)) for a in (i / n * math.tau for i in range(n)) for r, s in ((r0, -1), (r1, -1), (r1, 1), (r0, 1))]; return A(name, V, [[4 * i + k, 4 * ((i + 1) % n) + k, 4 * ((i + 1) % n) + (k + 1) % 4, 4 * i + (k + 1) % 4] for i in range(n) for k in range(4)], mm)
    ring('wheel', .17, .88, y, .045, wood); [ring('rimg', a, b, y, .06, g) for a, b in ((.17, .22), (.46, .50), (.84, .92))]
    for i in range(16): a = i / 16 * math.tau; P.lathe('boss', (x + .67 * math.cos(a), y - .06, z + .67 * math.sin(a)), [(-.035, 0), (0, .035), (.035, 0)], g, 12)
    P.lathe('target', (0, 0, 0), [(-.03, 0), (-.03, .06), (-.02, .09), (-.02, .20), (-.035, .23), (-.02, .26), (-.02, .33), (0, .345), (.02, .33), (.02, 0)], g, 64).matrix_world = Matrix.Translation((tx, ty, tz)) @ Matrix.Rotation(math.pi / 2, 4, 'X')
    sky('kloofendal_48d_partly_cloudy_puresky', 200, 1.0, 1.0); s = light('SUN', (-7, -9, 13), 4.4, 1, '#fff0d8', (0, 0, 0)); s.data.angle = .012; return .45
def lathe_(x, Y, g): P.lathe('boss', (x, Y - .19, 3.3), [(-.06, 0), (-.03, .06), (0, .07), (.03, .06), (.06, 0)], g, 18)
def dream():
    """above the clouds: a real cloud sky turned to gold, a sea of cloud below"""
    sky('kloofendal_48d_partly_cloudy_puresky', 60, 1.0, 1.0); nt = bpy.context.scene.world.node_tree; N, L = nt.nodes.new, nt.links.new; b = nt.nodes['Background']; e = b.inputs[0].links[0].from_node.inputs[0].links[0].from_node; w = N('ShaderNodeSeparateColor'); L(e.outputs[0], w.inputs[0]); q = N('ShaderNodeMath'); q.operation = 'DIVIDE'; q.inputs[1].default_value = 1.0; L(w.outputs[0], q.inputs[0]); r = N('ShaderNodeValToRGB'); L(q.outputs[0], r.inputs[0]); c = r.color_ramp; c.interpolation = 'EASE'   # the red channel: sky dark, cloud bright
    for i, (x, h) in enumerate(((.02, '#6c88c4'), (.16, '#dba870'), (.42, '#f8d090'), (.95, '#fff6e2'))): p = c.elements[i] if i < 2 else c.elements.new(x); p.position = x; p.color = (*srgb(h), 1)
    L(r.outputs[0], b.inputs[0]); return .25
def shot(c, cam, out, w, h, spl):
    clear(); P.O.clear(); P.FL.clear(); [bpy.data.materials.remove(m) for m in list(bpy.data.materials)]; ev = globals()[c['set']](); a = -math.radians(c.get('spin', 0)); Q = Matrix.Rotation(a, 3, 'Z'); off = V3((*c.get('at', (0, 0)), 0)); (loc, at, f) = cam; k = camera(Q @ V3(loc) + off, Q @ V3(at) + off, f); k.data.sensor_height = 36; k.data.dof.use_dof = True; k.data.dof.focus_distance = (V3(loc) - V3((0, 0, loc[2]))).length; k.data.dof.aperture_fstop = c.get('stop', 4.0) / 1.0; k.data.clip_end = 2000
    if c['id'][:2] == '03' and c['set'] == 'chamber':   # asleep: he leans on a great bolster
        cushion(Q @ V3((.03, .36, loc[2] - .10)) + off, .50, .31, .13, bpy.data.materials['blue'], bpy.data.materials['gold'], turn=a, tilt=math.pi / 2 - .22, e=.36)
    s = bpy.context.scene; s.render.engine = 'CYCLES'; y = s.cycles; y.device = 'CPU'; y.samples = spl; y.use_adaptive_sampling = True; y.adaptive_threshold = .03; y.use_denoising = True; y.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; y.max_bounces = 6; y.sample_clamp_indirect = 6; s.render.film_transparent = False; s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.view_settings.exposure = ev + c.get('ev', 0); s.render.resolution_x, s.render.resolution_y = w, h; s.render.resolution_percentage = 100; s.render.image_settings.file_format = 'PNG'; s.render.filepath = out + '.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(out + '.tmp.png', out)
if __name__ == '__main__':
    import importlib, time; out, mod = ARG[:2]; ask = ARG[2] if len(ARG) > 2 else 'all'; sc = float(ARG[3]) if len(ARG) > 3 else .75; spl = int(ARG[4]) if len(ARG) > 4 else 64; M = importlib.import_module(mod); os.makedirs(out, exist_ok=True)
    for c in M.CUTS:
        if ask != 'all' and c['id'] not in ask.split(','): continue
        f = '%s/%s.png' % (out, c['id']); T = time.time()
        if not os.path.exists(f): shot(c, M.camera_of(c, M.EYES[c['who']]), f, int(1080 * sc), int(1920 * sc), spl); print('plate', c['id'], '%.0f s' % (time.time() - T), flush=True)
