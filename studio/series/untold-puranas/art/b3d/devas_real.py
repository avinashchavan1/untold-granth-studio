"""Lord Shiva, Mata Parvati, Kartikeya ji, realistic 3D (P05, Jan 2 2027), after the approved 2D looks (shiva_a: ash-blue, tiger skin, matted hair with the crescent, ash lines, rudraksha, serpent, trident; parvati_a: fair, red sari with gold, gold crown).
Faces, bodies, colours: cast/people3d/<who>.json. python3 devas_real.py <who> face|half|full out.jpg height samples"""
import sys, os; ASK = sys.argv[:]; sys.argv = sys.argv[:1]
import people_real as P; from people_real import *; from sari3 import *; import functools; SPLIT.update(jata=(18, .0023, .000062, 22, .0009), jrise=(30, .0040, .000062, 16, .0012), jlock=(46, .0060, .000058, 30, .0022), hairline=(1, .0001, .000045, 8, .0005))
import eye3, real
def moon(s, c, r=.024):   # the crescent in his hair: a thin sickle that shines softly by itself
    m = mat('moon', '#f4f1e2', .25); p = m.node_tree.nodes['Principled BSDF']; p.inputs['Emission Color'].default_value = (.85, .90, 1, 1); p.inputs['Emission Strength'].default_value = .9; V, F, n, k = [], [], 48, 10; Rz = Euler((math.radians(-12), math.radians(-28), 0)).to_matrix()
    for i in range(n + 1):
        t = math.radians(-205 + 230 * i / n); w = r * .30 * math.sin(math.pi * i / n) ** .8 + .0002; mid = r - w * .55
        for j in range(k): a = j / k * math.tau; V.append(c + Rz @ Vector((math.cos(t) * (mid + math.cos(a) * w), math.sin(a) * w * .45, math.sin(t) * (mid + math.cos(a) * w))))
    F = [[i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j] for i in range(n) for j in range(k)]; return s.add('moon', V, F, m, 'head')
def serpent(s):   # Vasuki, a real cobra (engine/b3d/cobra3.py), WOUND round his neck: the tail on his left chest, a full turn, across the foot of the throat, a second turn lying on the first, then the raised hood beside his right cheek, looking where he looks
    import cobra3; R_ = .0135; nz_ = s.j('neck').z; ya = s.j('neck').y; Q, B = [], []
    for g_ in range(50, 618, 12):
        a_ = math.radians(g_); d_ = Vector((math.sin(a_), -math.cos(a_), 0)); w_ = abs((g_ + 180) % 360 - 180); k_ = min(1, max(0, (g_ - 345) / 70)); k_ = k_ * k_ * (3 - 2 * k_); z_ = nz_ + float(np.interp(w_, (0, 30, 60, 90, 120, 180), (-.057, -.049, -.027, .006, .014, .020))) + R_ * 1.85 * k_
        h_, _ = s.cast(Vector((0, ya, z_)) + d_ * .30, -d_, dist=.3); rr = (h_ - Vector((0, ya, z_))).length if h_ else .07; Q.append(Vector((0, ya, z_)) + d_ * (min(rr, float(np.interp(w_, (0, 60, 90, 120, 180), (.078, .082, .082, .070, .055)))) + R_ * .86)); tw = min(1, max(0, (g_ - 510) / 90)); B.append(d_ * (1 - .85 * tw) + Vector((0, 0, .45 + .8 * tw)))
    def chest(x_, z_): c_, _ = s.cast(Vector((x_, -.5, z_)), Vector((0, 1, 0)), dist=.8); return c_ + Vector((0, -R_ * .82, 0))
    b0 = Q[0]; tail = [chest(b0.x + x_, b0.z - z_) for x_, z_ in ((.040, .215), (.020, .175), (.036, .130), (.030, .080), (.014, .038))]; e = Q[-1]; fr = Vector((.22, 1, 0))
    up = [(-.113, -.038, -.003, (-.15, .1, 1)), (-.128, -.068, -.002, (-.08, .1, 1)), (-.139, -.094, .010, (.02, .5, .9)), (-.145, -.110, .034, (.12, 1, .3)), (-.147, -.112, .068, fr), (-.146, -.107, .105, fr), (-.144, -.111, .130, (.2, 1, .25)), (-.142, -.126, .146, (.1, .6, .9)), (-.139, -.148, .150, (0, .2, 1)), (-.136, -.172, .146, (0, -.1, 1))]
    return cobra3.cobra(s, tail + Q + [Vector((x_, y_, e.z + z_)) for x_, y_, z_, _ in up], [Vector((.15, -1, .2))] * 5 + B + [Vector(q) for *_, q in up], R=R_)
def tiger(s):   # the cloth becomes a tiger's skin: tawny, dark broken stripes, pale toward the hem
    rg = np.random.default_rng(4); ph = rg.uniform(0, 6, 8)
    for o in s.parts:
        if o.name.split('.')[0] not in ('dhoti', 'fan', 'red', 'sash0', 'sash1', 'sash2', 'sash3', 'waist', 'sash'): continue
        for c in o.data.color_attributes:
            n = len(o.data.vertices)
            if c.domain != 'POINT': continue
            for i, v in enumerate(o.data.vertices):
                a = math.atan2(v.co.x, -v.co.y); z = v.co.z; w = math.sin(z * 62 + 1.9 * math.sin(a * 3 + ph[0]) + .9 * math.sin(a * 7 + z * 20 + ph[1])); k = max(0, min(1, (w - .42 + .35 * math.sin(a * 5 + z * 9 + ph[2])) / .22)); g = .9 + .12 * math.sin(a * 11 + z * 50); base = (.60 * g, .265 * g, .065 * g); c.data[i].color = (*[b * (1 - k) + d_ * k for b, d_ in zip(base, (.016, .010, .007))], 1)
def tigerfine(s):   # after cloth3: the coarse colours of the cloth's corners (2.5 cm apart, they looked like pixels) become a true fine fur pattern, fixed to the cloth itself
    import bpy; D = ('dhoti', 'fan', 'red', 'sash0', 'sash1', 'sash2', 'sash3', 'waist', 'sash'); done = set()
    for o in s.parts:
        n_ = o.name.split('.')[0]
        if n_ not in D or o.type != 'MESH': continue
        me = o.data; at_ = me.attributes.get('tg') or me.attributes.new('tg', 'FLOAT_VECTOR', 'POINT'); at_.data.foreach_set('vector', [c for v in me.vertices for c in v.co])
        for m in me.materials:
            if m is None or m.name in done: continue
            done.add(m.name); nt = m.node_tree; N, L = nt.nodes.new, nt.links.new; col = [x for x in nt.nodes if x.type in ('VERTEX_COLOR', 'ATTRIBUTE') and x.outputs['Color'].links and not (x.type == 'ATTRIBUTE' and x.attribute_name == 'tg')]
            A_ = N('ShaderNodeAttribute'); A_.attribute_name = 'tg'; V = A_.outputs['Vector']; w = N('ShaderNodeTexWave'); w.bands_direction = 'Z'; w.inputs['Scale'].default_value = 2.7; w.inputs['Distortion'].default_value = 7.5; w.inputs['Detail'].default_value = 3; w.inputs['Detail Scale'].default_value = 1.5; w.inputs['Detail Roughness'].default_value = .62; L(V, w.inputs['Vector'])
            b = N('ShaderNodeTexNoise'); b.inputs['Scale'].default_value = 9; b.inputs['Detail'].default_value = 3; L(V, b.inputs['Vector']); k = N('ShaderNodeMath'); k.operation = 'MULTIPLY_ADD'; L(b.outputs[0], k.inputs[0]); k.inputs[1].default_value = .55; L(w.outputs[1], k.inputs[2]); r = N('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = .50; e[0].color = (.014, .009, .007, 1); e[1].position = .60; e[1].color = (.56, .235, .055, 1); q = e.new(.92); q.color = (.66, .32, .095, 1); L(k.outputs[0], r.inputs[0])
            mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1, .16); L(V, mp.inputs[0]); f = N('ShaderNodeTexNoise'); f.inputs['Scale'].default_value = 420; f.inputs['Detail'].default_value = 2; L(mp.outputs[0], f.inputs['Vector']); g = N('ShaderNodeMapRange'); g.inputs['To Min'].default_value = .68; g.inputs['To Max'].default_value = 1.28; L(f.outputs[0], g.inputs[0]); x = N('ShaderNodeVectorMath'); x.operation = 'SCALE'; L(r.outputs[0], x.inputs[0]); L(g.outputs[0], x.inputs['Scale']); out = x.outputs[0]
            for c in col: [L(out, l.to_socket) for l in list(c.outputs['Color'].links)]
            if not col: L(out, next(x_ for x_ in nt.nodes if x_.type == 'BSDF_PRINCIPLED').inputs['Base Color'])
            print('tiger skin', m.name, len(col))
srgb_ = lambda h: [c_ / .36 for c_ in srgb(h)]
def ashes(s, blue='#1f489a', ash=(.42, .62, .90), skin='#3380d6', tint=.86):   # tint = how blue the whole skin is (owner: 'a little bit blue'), lips and eyes keep a breath of their own warmth
    #   # a yogi's skin: white ash rubbed on by hand, thin on the face, in strokes on chest and arms; only the throat is blue (he holds the poison there)
    nt, N, L = nodes(s.skinmat); p = nt.nodes['Principled BSDF']; q = p.inputs['Base Color']; a = N('ShaderNodeAttribute'); a.attribute_name = 'rp'; V = a.outputs['Vector']; x = N('ShaderNodeSeparateXYZ'); L(V, x.inputs[0]); M = lambda op, a_, b_=None, c_=None, clamp=False: math_(N, L, op, a_, b_, c_, clamp)
    def nz(sc, st=(1, 1, 1), det=4): mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = st; L(V, mp.inputs[0]); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = sc; n.inputs['Detail'].default_value = det; n.inputs['Roughness'].default_value = .62; L(mp.outputs[0], n.inputs['Vector']); return n.outputs[0]
    st = lambda v, lo, hi: (lambda t_: M('MULTIPLY', M('MULTIPLY', t_, t_), M('MULTIPLY_ADD', t_, -2.0, 3.0)))(M('DIVIDE', M('SUBTRACT', v, lo), hi - lo, clamp=True))
    ez = s.j('l-eye').z; nk = s.j('neck').z; face = st(x.outputs[2], ez - .125, ez - .085); film_ = M('MULTIPLY_ADD', st(nz(4.5, det=2), .30, .75), .14, .12); film_ = M('ADD', film_, M('MULTIPLY', st(nz(70, (1, 1, 1.6)), .45, .75), .07)); k = M('MULTIPLY', film_, M('MULTIPLY_ADD', face, -.30, 1.0))
    grain = M('MULTIPLY_ADD', nz(140), .5, .62); ln = None; sh = s.j('l-shoulder'); el = s.j('l-elbow')
    ax_ = (el - sh).normalized(); d_ = N('ShaderNodeVectorMath'); d_.operation = 'DOT_PRODUCT'; ab = xyz(N, L, M('ABSOLUTE', x.outputs[0]), x.outputs[1], x.outputs[2]); L(ab, d_.inputs[0]); d_.inputs[1].default_value = ax_; u = M('SUBTRACT', d_.outputs['Value'], float(Vector((abs(sh.x), sh.y, sh.z)).dot(ax_))); out_ = M('GREATER_THAN', M('ABSOLUTE', x.outputs[0]), abs(sh.x) * .92)
    for i in range(3): q_ = M('MULTIPLY', M('SUBTRACT', 1.0, st(M('ABSOLUTE', M('SUBTRACT', u, .105 + .016 * i)), .0036, .0056)), out_); ln = q_ if ln is None else M('MAXIMUM', ln, q_)
    for i in range(3): q_ = M('MULTIPLY', M('MULTIPLY', M('SUBTRACT', 1.0, st(M('ABSOLUTE', M('SUBTRACT', M('ADD', x.outputs[2], M('MULTIPLY', M('MULTIPLY', x.outputs[0], x.outputs[0]), 1.2)), sh.z - .185 - .016 * i)), .0036, .0056)), M('SUBTRACT', 1.0, st(M('ABSOLUTE', x.outputs[0]), .062, .072))), M('LESS_THAN', x.outputs[1], -.03)); ln = M('MAXIMUM', ln, q_)
    zn = s.j('neck').z; chin = min(s.co[i].z for i in s.bidx if abs(s.co[i].x) < .004 and s.co[i].y < s.j('l-eye').y + .012 and s.co[i].z > ez - .14); X_, Y_, Z_ = M('ABSOLUTE', x.outputs[0]), x.outputs[1], x.outputs[2]   # the throat is found from chin and neck, never guessed; worked out in the colour itself, so its edge is soft
    Zq = M('ADD', Z_, M('MULTIPLY', M('MULTIPLY', X_, X_), -3.0)); th = M('MULTIPLY', M('SUBTRACT', 1.0, st(Zq, chin - .016, chin + .006)), st(Zq, zn - .095, zn - .020)); th = M('MULTIPLY', th, M('MULTIPLY', M('SUBTRACT', 1.0, st(X_, .055, .115)), M('SUBTRACT', 1.0, st(Y_, .015, .070))))
    c0 = q.links[0].from_socket; lum = N('ShaderNodeRGBToBW'); L(c0, lum.inputs[0]); g_ = N('ShaderNodeCombineColor'); [L(M('MULTIPLY', M('POWER', lum.outputs[0], .80), w_), g_.inputs[i_]) for i_, w_ in enumerate(srgb_(skin))]; c = cmix(N, L, tint, c0, g_.outputs[0]); at_ = lambda n_: (lambda q_: (setattr(q_, 'attribute_name', n_), q_.outputs['Fac'])[1])(N('ShaderNodeAttribute')); c = cmix(N, L, M('MULTIPLY', k, .45), c, ash); c = cmix(N, L, M('MULTIPLY', at_('blush'), .12), c, (.44, .34, .42)); c = cmix(N, L, M('MULTIPLY', at_('lip'), .34), c, (.25, .12, .20));   # a little life in cheeks and lips
    c = cmix(N, L, M('MULTIPLY', th, .84), c, srgb(blue)); c = cmix(N, L, M('MULTIPLY', M('MULTIPLY', ln, grain, None, True), .85), c, (.78, .75, .69)); L(c, q)
def jata(s, r=.046):   # ONE head of hair (owner, Jan 2 2027: "looking 2 disjointed shapes"): the hair of the head itself sweeps up into the matted coil, the loose locks start high on the head and fall behind the ears
    K_ = kit(s); S_ = s.group('scalp'); top = max(q.z for q in S_); rg = np.random.default_rng(2); P = []; c0 = Vector((0, .010, 0)); ez = s.j('l-eye').z
    for lev, (z, rr, w) in enumerate(((top - .010, r * .98, .0150), (top + .012, r * .96, .0155), (top + .036, r * .84, .0150), (top + .058, r * .66, .0135), (top + .076, r * .42, .0120), (top + .088, r * .20, .0105))):
        for k in range(52): ph = rg.uniform(0, math.tau); b = rg.uniform(0, math.tau); P.append([Vector((math.cos(ph + a * 4.6) * (rr + math.cos(b + a * 9) * w), .010 + math.sin(ph + a * 4.6) * (rr + math.cos(b + a * 9) * w), z + math.sin(b + a * 9) * w * .9 + .012 * a)) for a in np.linspace(0, 1, 22)])
        s.balls('jatac', [Vector((0, .010, z))], rr * .98, K_['hairm'], 'head', sc=(1, 1, .42), seg=32)
    s.strands('jata', P, .0021, K_['hairm']); G = []
    for k in range(760):   # from the head up over the foot of the coil: no step between the two
        ph = rg.uniform(0, math.tau); d = Vector((math.cos(ph), math.sin(ph), 0)); L_ = []; tw = rg.uniform(.25, .80); fr_ = max(0, -d.y); z0 = top - rg.uniform(.012, .070 - .022 * fr_); lift = rg.uniform(.001, .0045)
        for a in np.linspace(0, 1, 12):
            d_ = Vector((math.cos(ph + tw * a * a), math.sin(ph + tw * a * a), 0)); z_ = z0 + (top + rg.uniform(.012, .016) - z0) * a; h, _ = s.cast(Vector((0, .010, z_)) + d_ * .3, -d_, .002 + lift * math.sin(math.pi * min(1, a * 1.3)), dist=.3); rh = (h - Vector((0, .010, z_))).length if h else 0; co = r * .98 + .0150; u = a * a * (3 - 2 * a); rr = max(rh, 0) * (1 - u) + co * u if h else co * (.9 + .1 * u); L_.append(Vector((0, .010, z_)) + d_ * max(rr, (rh if h else 0) + .001))
        G.append(L_)
    s.strands('jrise', G, .0013, K_['hairm']); G = []
    for k in range(150):   # loose locks from high on the head, over the cap, behind the ear, down to the shoulder: one outline
        q = rg.choice((-1, 1)); t0 = rg.uniform(84, 168); z0 = ez + rg.uniform(.045, .100); ln = rg.uniform(.26, .34); ph = rg.uniform(0, 6.28); L_ = []; out = None
        for j_ in range(26):
            a = j_ / 25; z_ = z0 - ln * a; an = math.radians(t0 + 14 * a + 3.2 * math.sin(ph + a * 13) * a); d_ = Vector((q * math.sin(an), -math.cos(an), 0)); h, _ = s.cast(Vector((0, -.012, z_)) + d_ * .3, -d_, .004, dist=.3); rh = (h - Vector((0, -.012, z_))).length if h and z_ > ez - .055 else 0; out = max(rh, (out or 0) * .985, .0) if z_ > ez - .055 else out + .0006 * math.sin(ph + a * 11); L_.append(Vector((0, -.012, z_)) + d_ * (out + .0025 + .004 * math.sin(a * 3)))
        G.append(L_)
    s.strands('jlock', G, .0016, K_['hairm']); return top

def nosering(s, c=None):   # a small gold ring through her left nostril, and the maang tikka on the parting
    K_ = kit(s); ez = s.j('l-eye').z; h, n = None, None; z = ez - .0455
    al = s.co[11673]; al = Vector((abs(al.x), al.y, al.z)); h, n = s.cast((al.x + .05, al.y - .03, al.z), (-1, .55, 0)); h = h if h and (h - al).length < .02 else al
    tube(s, 'nath', [h + Vector((.0012 + .0042 * (1 - math.cos(a)) * .5, -.0008 - .0052 * (1 - math.cos(a)) * .5, math.sin(a) * .0062 - .0030 * (1 - math.cos(a)))) for a in np.linspace(0, math.tau, 40)], lambda t: .00062, K_['gold'], 'head', n=10); s.balls('nathp', [h + Vector((.0054, -.0060, -.0062))], .0019, K_['pearl'], 'head', seg=12)
    h2, n2 = s.cast((0, -.6, ez + .046), (0, 1, 0)); s.balls('tikka', [h2 + Vector((0, -.003, 0))], .0062, K_['ruby'], 'head', sc=(1, .6, 1.3), seg=18); s.balls('tikkag', [h2 + Vector((math.cos(i / 16 * math.tau) * .0085, -.002, math.sin(i / 16 * math.tau) * .0108)) for i in range(16)], .0017, K_['gold'], 'head', seg=8)
def staff(s, S_='R', trident=True):   # after the pose: the trident (or Kartikeya ji's spear) stands on the ground beside him, his hand round it
    K = kit(s); bpy.context.view_layer.update(); pb = s.rig.pose.bones; w = s.rig.matrix_world; a, b = w @ pb['wrist.' + S_].head, w @ pb['finger3-2.' + S_].head; t = w @ pb['finger1-3.' + S_].tail; c = a.lerp(b, .80).lerp(t, .30); top = c.z + (.72 if trident else .78); g = K['gold2'] if trident else K['gold']
    def raw(nm, V, F, m): me = bpy.data.meshes.new(nm); me.from_pydata([tuple(v) for v in V], [], F); me.update(); o = bpy.data.objects.new(nm, me); bpy.context.collection.objects.link(o); me.materials.append(m); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); return o
    def rod(nm, pts, rad, m, n=20, flat=1.0):
        V = []; k_ = len(pts) - 1; u = None
        for k, p in enumerate(pts): d = (pts[min(k_, k + 1)] - pts[max(0, k - 1)]).normalized(); u = (u - d * u.dot(d)).normalized() if u else d.cross(Vector((0, 1, 0))).normalized(); v = d.cross(u); r = rad(k / k_); V += [p + u * math.cos(i / n * math.tau) * r + v * math.sin(i / n * math.tau) * r * flat for i in range(n)]
        return raw(nm, V, [[k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i] for k in range(k_) for i in range(n)], m)
    P_ = lambda z, x=0: Vector((c.x + x, c.y, z)); rod('staff', [P_(.005 + (top - .005) * i / 30) for i in range(31)], lambda t: .0095, g); [rod('ringst', [P_(z_ - .012 + .024 * i / 8) for i in range(9)], lambda t: .0095 + .0065 * math.sin(math.pi * t), K['gold']) for z_ in (top, top - .05, .03)]
    if trident:
        rod('prong', [P_(top + .23 * i / 20) for i in range(21)], lambda t: .0085 + .010 * math.sin(math.pi * min(1, max(0, (t - .45) / .55))) * (t > .45) if t < .999 else .0006, g, flat=.45)
        for q in (-1, 1): rod('prong', [Vector(v) for v in smooth(np.array([tuple(P_(top + z_, q * x_)) for x_, z_ in ((0, .0), (.045, .012), (.066, .050), (.060, .105), (.066, .150), (.086, .190))], 'f'), 30)], lambda t: (.0085 + .006 * math.sin(math.pi * min(1, max(0, (t - .55) / .45))) * (t > .55)) if t < .999 else .0005, g, flat=.5)
        dm = mat('damaru', '#6a2413', .45); dc = P_(top - .11); dx = Vector((1, .15, 0)).normalized(); rod('damaru', [dc + dx * (-.052 + .104 * i / 24) + Vector((0, -.022, 0)) for i in range(25)], lambda t: .013 + .024 * abs(2 * t - 1) ** 1.3, dm, 32); pr = mat('drumhead', '#dcc8a0', .7); [rod('damaruh', [dc + dx * (x_ + .002 * i) + Vector((0, -.022, 0)) for i in range(3)], lambda t: .0378 if t < .9 else .0002, pr, 32) for x_ in (-.056, .052)]
    else: rod('blade', [P_(top + .25 * i / 30) for i in range(31)], lambda t: .004 + .046 * math.sin(math.pi * min(1, t ** .75)) ** 1.1 if t < .999 else .0004, K['gold'], 24, flat=.16); rod('bladeg', [P_(top + .085 + .002 * i) + Vector((0, -.008, 0)) for i in range(3)], lambda t: .010 * math.sin(math.pi * (t * .8 + .1)), K['ruby'])
def kohl(s, k=.93, soft=.0030, wing=.0085, col=(.006, .004, .004)):   # kajal like a goddess's: a soft dark line above the whole upper lid, running out past the corner, a thin one below
    A = getattr(s, 'ap', None) or aperture(s); me = s.b.data; at = me.attributes.get('kohl') or me.attributes.new('kohl', 'FLOAT', 'POINT'); V = np.zeros(len(me.vertices), 'f')
    for q in (-1, 1):
        a = np.array(A[q]); x = a[:, 0] * q; o_ = np.argsort(x); x = x[o_]; lo, up = a[o_, 1], a[o_, 2]; cx, cz = x[-1], (lo[-1] + up[-1]) / 2; U = np.r_[np.c_[x, up], [[cx + wing * t_, cz + wing * .42 * t_] for t_ in (.25, .5, .75, 1)]]; D_ = np.c_[x, lo]; y0 = s.eye3[q][0].y
        for i in s.bidx:
            c = s.co[i]
            if c.x * q < 0 or abs(c.z - cz) > .03 or c.x * q > cx + .02 or c.y > y0 + .012: continue
            p_ = np.array((c.x * q, c.z)); du = np.hypot(*(U - p_).T); j_ = int(du.argmin()); w_ = soft * (1 if j_ < len(x) else max(.35, 1 - .8 * (j_ - len(x) + 1) / 4)); dl = np.hypot(*(D_ - p_).T).min(); V[i] = (.10 + .90 * min(1, max(0, (c.x * q - x[0] - .004) / .012))) * max(math.exp(-(du[j_] / w_) ** 2), .55 * math.exp(-(dl / (soft * .55)) ** 2))
    at.data.foreach_set('value', V); nt, N, L = nodes(s.skinmat); b = nt.nodes['Principled BSDF'].inputs['Base Color']; f = N('ShaderNodeAttribute'); f.attribute_name = 'kohl'; L(cmix(N, L, math_(N, L, 'MULTIPLY', f.outputs['Fac'], k, clamp=True), b.links[0].from_socket, col), b)

def seedline(s, HL, m, r=.0046):   # a string of rudraksha along the hairline, from ear to ear
    ez = s.j('l-eye').z; P = []
    for t_ in np.linspace(-98, 98, 300):
        z = ez + float(np.interp(abs(t_), (0, 25, 50, 66, 78, 95, 115, 180), HL)) - .0085; an = math.radians(t_); d = Vector((math.sin(an), -math.cos(an), 0)); h, _ = s.cast(Vector((0, -.045, z)) + d * .3, -d, r * .75, dist=.3)
        if h: P.append(h)
    s.trim('hairseed', P, r, m, r * 1.9, 'head', False, 0.0, 12); me = s.b.data; at = me.attributes.new('underhair', 'FLOAT', 'POINT')   # above the beads the skin lies in the dark of the hair
    for i in s.bidx:
        c = s.co[i]
        if c.z < ez + .01: continue
        v = (c.z - ez - float(np.interp(abs(math.degrees(math.atan2(c.x, -(c.y + .045)))), (0, 25, 50, 66, 78, 95, 115, 180), HL)) + .0095) / .004; at.data[i].value = min(1, max(0, v))
    nt, N, L = nodes(s.skinmat); b = nt.nodes['Principled BSDF'].inputs['Base Color']; f = N('ShaderNodeAttribute'); f.attribute_name = 'underhair'; L(cmix(N, L, f.outputs['Fac'], b.links[0].from_socket, (.010, .007, .006)), b)

def heaven(W, H, ez_=.45, warm=1.0):   # the sky of Kailasa, far out of focus: deep blue above, gold low down, snow peaks, soft lights
    import cv2; rg = np.random.default_rng(5); yy, xx = np.mgrid[0:H, 0:W].astype('f'); v = yy / H; top, mid, low = (np.array(c_, 'f')[::-1] for c_ in ((.055, .125, .30), (.34, .47, .66), (1.0, .76, .46))); k = np.clip(v / .62, 0, 1)[..., None] ** 1.15; b = top * (1 - k) + mid * k; k = np.clip((v - .50) / .42, 0, 1)[..., None]; k = k * k * (3 - 2 * k) * warm; b = b * (1 - k) + low * k
    def fb(sc, sd): r_ = np.random.default_rng(sd); return sum(cv2.resize(r_.random((max(2, int(H / W * sc * 2 ** o)), sc * 2 ** o)).astype('f'), (W, H), interpolation=cv2.INTER_CUBIC) * .5 ** o for o in range(4)) / 1.875
    c_ = np.clip((fb(4, 3) - .48) * 3.2, 0, 1)[..., None] * np.clip(1.2 - v, 0, 1)[..., None]; b = b * (1 - .38 * c_) + np.array((.80, .86, .98), 'f') * .38 * c_
    for base, amp, col, s_ in ((.60, .22, (.80, .72, .66), 7), (.72, .16, (.66, .60, .62), 8)):
        x = np.linspace(0, 1, W); g_ = np.random.default_rng(s_); ln = sum(np.interp(x, np.linspace(0, 1, 4 * 2 ** o + 1), g_.random(4 * 2 ** o + 1)) * .5 ** o for o in range(4)) / 1.875; m = np.clip((v - (base - amp * (ln[None] - .35))) * H / 6, 0, 1)[..., None] * np.clip(1.25 - v, .2, 1)[..., None]; b = b * (1 - .62 * m) + np.array(col, 'f') * .62 * m
    for _ in range(26): x, y, r, a = rg.uniform(0, W), rg.uniform(H * .55, H), rg.uniform(.010, .030) * H, rg.uniform(.05, .20); b += (np.clip((r - np.hypot(xx - x, yy - y)) / 3, 0, 1) * a)[..., None] * np.array((.45, .78, 1.0), 'f')
    return np.clip(cv2.GaussianBlur(b, (0, 0), H * .011), 0, 1).astype('f')

def shiva():
    W_ = w_ if (w_ := os.environ.get('WHO_P', 'shiva')).startswith('shiva') else 'shiva'
    sk, dp = P.skin, P.deepen
    try: P.skin = lambda s, **k: sk(s, **{**k, 'keep': .30, 'red': .07, 'oil': .10}); os.environ['HEAD_'] = ''; s = P.person(W_)
    finally: P.skin, P.deepen = sk, dp
    ashes(s); eye3.WHITE = (.80, 1.0, 1.30); eye3.LIMB = .45; s.lashk = dict(nu=420, long=1.15); kohl(s, k=.80, soft=.0022, wing=.005); s.facecfg.update(lockslong=.16, locks=330); real.ROOTFINE.add('h_combed'); s.hl, s.hln = (.094, .096, .088, .050, .010, .010, -.04, -.075), 3000; drop(s, 'drape', 'tail', 'fan', 'knot', 'wrap'); tiger(s); mark(s, [([(-.0002, .0265), (.0030, .0375), (0, .0505)], .0016), ([(0, .0265), (-.0030, .0375), (0, .0505)], .0016)], '#5a0c0e', k=.95, name='eye3o'); mark(s, [([(0, .029), (0, .0385), (0, .048)], .0044)], '#c22a1c', k=.75, name='eye3m'); serpent(s); top = jata(s); seedline(s, castlib.get(W_)['sheet']['hl'], rudraksha()); moon(s, Vector((.060, -.022, top + .066)), .026); seedbands(s, rudraksha()); garland(s, 'mala2', .17, .0082, rudraksha(), .11, 1.8); return s
def jasmine(s, n=120):   # a string of fresh jasmine laid over the hair behind the crown, its ends falling beside the neck
    m = mat('jasmin', '#f6f1e2', .55); p = m.node_tree.nodes['Principled BSDF']; p.inputs['Subsurface Weight'].default_value = .5; p.inputs['Subsurface Scale'].default_value = .003; rg = np.random.default_rng(3); ez = s.j('l-eye').z; P = []
    for i in range(n):
        a = math.radians(-112 + 224 * i / (n - 1)); up = max(0, math.cos(a * .80)); z = ez + .040 + .070 * up - .11 * max(0, abs(a) - 1.45); d = Vector((math.sin(a), .55 * math.cos(a) + .25, 0)).normalized(); h, nn = s.cast(Vector((0, -.030, z)) + d * .35, -d, .026, dist=.35); P.append((h if h else Vector((math.copysign(.10, a), .01, z))) + Vector(rg.normal(0, .0022, 3)))
    for k in range(5): s.balls('jas', [q + Vector(rg.normal(0, .0042, 3)) for q in P], .0050, m, 'head', sc=(1, 1, 1.25), seg=10)
def aura(s, r=.27, col=(1.0, .80, .46)):   # the glow of a goddess: a soft golden light behind her head, brightest near the hair
    C = Vector((0, .16, s.j('l-eye').z + .035)); m = bpy.data.materials.new('aura'); m.use_nodes = True; nt, N, L = nodes(m); nt.nodes.clear(); a = N('ShaderNodeAttribute'); a.attribute_name = 'rr'; f = math_(N, L, 'POWER', math_(N, L, 'SUBTRACT', 1, a.outputs['Fac'], clamp=True), 1.7); e = N('ShaderNodeEmission'); e.inputs[0].default_value = (*col, 1); L(math_(N, L, 'MULTIPLY', f, 3.0), e.inputs[1]); tr = N('ShaderNodeBsdfTransparent'); mx = N('ShaderNodeMixShader'); L(math_(N, L, 'MULTIPLY', f, 1.1, clamp=True), mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(e.outputs[0], mx.inputs[2]); L(mx.outputs[0], N('ShaderNodeOutputMaterial').inputs[0])
    n, k = 96, 14; V = [C + Vector((math.sin(i / n * math.tau) * r * j / k, 0, math.cos(i / n * math.tau) * r * j / k)) for j in range(1, k + 1) for i in range(n)]; F = [[(j) * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i] for j in range(k - 1) for i in range(n)]; o = s.add('aura', V, F, m, 'head'); o.data.attributes.new('rr', 'FLOAT', 'POINT').data.foreach_set('value', np.repeat(np.arange(1, k + 1) / k, n).astype('f')); o.visible_shadow = o.visible_diffuse = o.visible_glossy = False
def necklaces(s):   # a goddess's jewellery, the same left and right (owner, Jan 2 2027: "jewellery is messed up"): a fitted choker of four rows with drops, and one necklace with a jewel in the middle. Laid on skin and blouse BEFORE the sari, so the sari falls over it
    K_ = s.kit; nz = s.j('neck').z; ya = s.j('neck').y; neck = s.bvh(lambda i: s.isb[i] and abs(s.co[i].x) < .16)
    def row(dz, out):
        P = []
        for a in np.linspace(0, math.tau, 160, endpoint=False):
            w_ = abs((math.degrees(a) + 180) % 360 - 180); d = Vector((math.sin(a), -math.cos(a), 0)); z = nz + float(np.interp(w_, (0, 40, 80, 120, 180), (-.016, -.011, .004, .016, .020))) + dz; h, _ = s.cast(Vector((0, ya, z)) + d * .25, -d, dist=.25, tree=neck); rr = (h - Vector((0, ya, z))).length if h else .06; P.append(Vector((0, ya, z)) + d * (min(rr, float(np.interp(w_, (0, 60, 90, 130, 180), (.085, .080, .074, .060, .055)))) + out))
        for _ in range(4): P = [(P[k - 1] + P[k] * 2 + P[(k + 1) % len(P)]) / 4 for k in range(len(P))]
        return P
    for nm, dz, r, m in (('ck1', .0125, .0027, 'pearl'), ('ck2', .0068, .0032, 'gold'), ('ck3', .0, .0040, 'gold'), ('ck4', -.0068, .0030, 'pearl')): s.trim(nm, row(dz, r * .8), r, K_[m], r * 1.95, 'near', True, 0.0, 12)
    Q = row(0, .0036); F_ = [q for q in Q if q.y < ya - .02]; F_.sort(key=lambda q: q.x); L_ = [0]
    for a, b in zip(F_, F_[1:]): L_.append(L_[-1] + (b - a).length)
    at = lambda u: Vector([float(np.interp(u * L_[-1], L_, [q[c] for q in F_])) for c in range(3)])
    for k, u in enumerate(np.linspace(.04, .96, 13)):   # stones in the band, drops below it
        c = at(u); n_ = Vector((c.x, c.y - ya, 0)).normalized(); s.balls('ckst', [c + n_ * .0022], .0046 if k != 6 else .0066, K_['ruby' if k % 2 == 0 else 'green'], 'near', sc=(1, .8, 1.15), seg=18); z_ = c - Vector((0, 0, .0148 if k != 6 else .0175)); h, nn = neck.ray_cast(z_ + n_ * .1, -n_, .2)[:2]; z_ = (h + n_ * .0034) if h else z_; s.balls('ckdr', [z_], .0032, K_['gold'], 'near', sc=(1, 1, 1.5), seg=12)
    over, s.over = getattr(s, 'over', None), None
    for nm, drop, r, m, gem in (('haar1', .036, .0038, 'gold', None), ('haar2', .050, .0044, 'gold', 'ruby')):
        P = neckpath(s, drop, r + .0042, .082, .045)
        for _ in range(6): P = [(P[k - 1] + P[k] * 2 + P[(k + 1) % len(P)]) / 4 for k in range(len(P))]
        P = [(q + Vector((-P[-k].x, P[-k].y, P[-k].z))) / 2 for k, q in enumerate(P)]   # exactly the same left and right
        s.trim(nm, P, r, K_[m], r * 1.92, 'near', True, 0.0, 12)
        if gem: p_ = min(P, key=lambda q: q.y + abs(q.x) * 3 + q.z); s.balls(nm + 'g', [p_ + Vector((0, -.005, -.010))], .0098, K_[gem], 'near', sc=(1, .6, 1.25), seg=24); s.balls(nm + 'p', [p_ + Vector((math.sin(a) * .0122, -.0035, -.010 + math.cos(a) * .0148)) for a in np.linspace(0, math.tau, 16, endpoint=False)], .0021, K_['gold'], 'near', seg=10); s.balls(nm + 'd', [p_ + Vector((0, -.004, -.0295))], .0042, K_['pearl'], 'near', sc=(1, 1, 1.3), seg=14)
    s.over = over

def parvati():
    d_ = castlib.get(s_ if (s_ := os.environ.get('WHO_P')) else 'parvati'); q, F = d_['sheet'], d_['face']; d, b, u = q['cloth']; s = Body(q['m'], list(F) + [tuple(x) for x in q.get('more', [])], tone=q['tone'], keep=.8, brow='eyebrow006', stubble=0.0, hair='long01'); s.browfit = {k: q['brow'][k] for k in ('arch', 'tilt', 'wide')}; s.crownz = .068; e = s.co[13360]; soften(s, [(e.x + .004, e.y, e.z - .011), (e.x + .012, e.y, e.z - .014)], r=.008); seat(s); fold(s); fit(s); eye3.LIMB = q.get('limb', .385); aperture(s); facemm(s)
    s.facecfg = dict(brow=dict(n=q['brow']['n']), stache=None, beard=None, hair=dict(wave=1.7, long=1.5, wisps=8), lockslong=.20, locks=300, haircol=q['hc'], beardcol=q['hc'], iris=dict(zip(('dark', 'mid', 'warm'), q['iris'])), look=q['look']); tuck(s)
    skin(s, tex=q.get('tex', 'young_caucasian_female/*diffuse*.png'), tone=q['tone'], keep=.18, red=.24, oil=.12, lipc=(.94, .27, .31), body=.06); detail(s, seed=q.get('seed', 6), age=0, shade=.03); deepen(s, dist=.006, red=(.62, .34, .27)); eyes(s); kit(s); kajal(s, k=.98, wide=1.7); kohl(s, soft=.0026); s.lashk = dict(nu=620, nd=150, long=1.55); eye3.WHITE = (.98, 1.03, 1.08); wet(s); jewels(s)
    blouse(s, q['blouse']); necklaces(s); dhoti(s, d, b, .03, True); flare(s); s.zw = {**getattr(s, 'zw', {}), 'fan': .03}; waist(s, d, belt=True, tails=False); drape3(s, u, w=.30, folds=8, shoulder=.55, zw=.034, on=('choli',)); bodyonly(s); rings(s, armlet=True, wrists=(.72, .80, .88, .94))
    crown(s, 'leaf'); locks(s); temple(s); earrings(s); nosering(s); mark(s, [([(0, .0255), (0, .0256)], .0088)], '#a30f16', name='bindi'); s.eyebrows.hide_render = True; return finish(s, 1.0)
def glowback(b, s, ez, w):   # the soft golden light behind the head of a god, laid into the background
    if w == 'kartikeya': return b
    b = heaven(b.shape[1], b.shape[0], warm=1.0 if w == 'parvati' else .55)
    from bpy_extras.object_utils import world_to_camera_view as wc; bpy.context.view_layer.update(); sc = bpy.context.scene; h, W = b.shape[:2]; p = s.rig.matrix_world @ Vector((0, .05, ez + .03)); q, e = wc(sc, sc.camera, p), wc(sc, sc.camera, p + Vector((0, 0, .27))); R = abs(e.y - q.y) * h; yy, xx = np.mgrid[0:h, 0:W]; d = np.hypot(xx - q.x * W, yy - (1 - q.y) * h) / R; g = np.clip(1 - d, 0, 1) ** 1.3 * .95 + .30 * np.exp(-(d / 1.25) ** 2); col = np.array((.42, .80, 1.0) if w == 'parvati' else (1.0, .86, .62)); k = 1.0 if w == 'parvati' else .85
    return (1 - (1 - b) * (1 - np.clip(g, 0, 1)[..., None] * col * k)).astype('f')
def picture(w, views, out, h, spl):
    import time; T = time.time(); clear(); os.environ['WHO_P'] = w; w = next((n_ for n_ in ('parvati', 'shiva') if w.startswith(n_)), w); s = shiva() if w == 'shiva' else parvati() if w == 'parvati' else P.person(w); w_ = w; face3(s); cloth3(s, **({'skip': ('snake', 'cobra', 'cobraeye', 'cobrapupil', 'cobratongue', 'moon', 'snakeeye', 'aura', 'jasmin', *cloth3.__defaults__[2])})); goldsmith(s); ez = s.j('l-eye').z
    V_ = {'face': ((-.60, -2.35, ez + .03), (0, -.05, ez + .010), 84, .8), 'half': ((-.85, -3.5, ez - .14), (0, -.02, ez - .19), 52, .8), 'full': ((-.9, -7.6, 1.15), (0, 0, .98), 62, .6)}
    pose3(s, V_['face'][0], yaw=2 if w == 'parvati' else 6, left='belt' if w == 'kartikeya' else 'loose', **(dict(head=(3, 1, -15)) if w == 'parvati' else {}))
    if w != 'parvati': from acting import palm; s.aim('upperarm01.R', (-.42, -.10, -1)); s.aim('lowerarm01.R', (-.30, -.95, .10)); s.aim('wrist.R', (-.10, -1, .15)); palm(s, 'R', (1, 0, 0)); curl(s, 'R', 62); staff(s, 'R', w == 'shiva')
    place(**(dict(k=.80, key=1.10, rim=.80, cards=.60, face=1.7) if w == 'parvati' else dict(k=.78, key=1.25, rim=.75, cards=.55, face=1.5) if w == 'kartikeya' else dict(k=.80, key=1.10, rim=.45, cards=.60, face=1.7))); print('built %.0f s' % (time.time() - T), flush=True)
    for v in views.split(','): l, a, f, r = V_[v]; gaze(s, l); cm = camera(l, a, f); cm.data.dof.use_dof = v != 'full'; cm.data.dof.focus_distance = (Vector(l) - Vector((0, 0, ez))).length - .1; cm.data.dof.aperture_fstop = 10; W = int(h * r); pn = out % (os.environ['WHO_P'] + '_' + v); shoot(pn + '.png', W, h, spl); film(pn + '.png', pn + '.jpg', glowback(palace(W, h, **BACK[v]), s, ez, w), grain=.004, glow=.20 if w in ('parvati', 'shiva') else .12); print(w, v, '%.0f s' % (time.time() - T), flush=True)
if __name__ == '__main__': picture(ASK[1], ASK[2], ASK[3], int(ASK[4]), int(ASK[5]))
