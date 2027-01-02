"""Lord Shiva, Mata Parvati, Kartikeya ji, realistic 3D (P05, Jan 2 2027), after the approved 2D looks (shiva_a: ash-blue, tiger skin, matted hair with the crescent, ash lines, rudraksha, serpent, trident; parvati_a: fair, red sari with gold, gold crown).
Faces, bodies, colours: cast/people3d/<who>.json. python3 devas_real.py <who> face|half|full out.jpg height samples"""
import sys, os; ASK = sys.argv[:]; sys.argv = sys.argv[:1]
import people_real as P; from people_real import *; from sari3 import *; import functools; SPLIT.update(jata=(18, .0023, .000062, 22, .0009), hairline=(1, .0001, .000045, 8, .0005))
def moon(s, c, r=.024):   # the crescent in his hair: a thin sickle that shines softly by itself
    m = mat('moon', '#f4f1e2', .25); p = m.node_tree.nodes['Principled BSDF']; p.inputs['Emission Color'].default_value = (.85, .90, 1, 1); p.inputs['Emission Strength'].default_value = .9; V, F, n, k = [], [], 48, 10; Rz = Euler((math.radians(-12), math.radians(-28), 0)).to_matrix()
    for i in range(n + 1):
        t = math.radians(-205 + 230 * i / n); w = r * .30 * math.sin(math.pi * i / n) ** .8 + .0002; mid = r - w * .55
        for j in range(k): a = j / k * math.tau; V.append(c + Rz @ Vector((math.cos(t) * (mid + math.cos(a) * w), math.sin(a) * w * .45, math.sin(t) * (mid + math.cos(a) * w))))
    F = [[i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j] for i in range(n) for j in range(k)]; return s.add('moon', V, F, m, 'head')
def serpent(s):   # Vasuki round his neck, his raised head over the right shoulder: calm, mouth closed
    m = bpy.data.materials.new('snake'); m.use_nodes = True; nt, N, L = nodes(m); p = nt.nodes['Principled BSDF']; a = N('ShaderNodeAttribute'); a.attribute_name = 'sn'; x = N('ShaderNodeSeparateXYZ'); L(a.outputs['Vector'], x.inputs[0]); v = N('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 1; cb = N('ShaderNodeCombineXYZ'); L(math_(N, L, 'MULTIPLY', x.outputs[0], 210), cb.inputs[0]); L(math_(N, L, 'MULTIPLY', x.outputs[1], 3.2), cb.inputs[1]); L(cb.outputs[0], v.inputs['Vector']); r = N('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (.085, .060, .024, 1); r.color_ramp.elements[1].color = (.012, .010, .008, 1); r.color_ramp.elements[1].position = .7; L(v.outputs['Distance'], r.inputs[0]); L(r.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .30; b = N('ShaderNodeBump'); b.inputs['Distance'].default_value = .0016; L(math_(N, L, 'SUBTRACT', 1, v.outputs['Distance']), b.inputs['Height']); L(b.outputs[0], p.inputs['Normal'])
    Q = neckpath(s, .015, .013, .090, .045); i0 = min(range(len(Q)), key=lambda i: (Q[i] - Vector((-.075, -.06, s.j('l-shoulder').z + .05))).length); Q = Q[i0:] + Q[:i0]; e = Q[-1]; up = [e + Vector(q) for q in ((-.012, -.030, .012), (-.024, -.052, .040), (-.026, -.058, .076), (-.020, -.066, .106), (-.014, -.088, .122), (-.010, -.116, .120))]; tail = [Q[0] + Vector(q) for q in ((.006, -.030, -.060), (.004, -.022, -.030))]; pts = [Vector(q) for q in smooth(np.array([tuple(q) for q in tail + Q[4:-6:9] + up], 'f'), 300)]; K = 299; nn = 28
    for _ in range(14): pts = [pts[0]] + [(pts[i - 1] + pts[i] * 2 + pts[i + 1]) / 4 for i in range(1, K)] + [pts[K]]
    def rad(t): return .0130 * min(1, .10 + t * 4) * (1 if t < .965 else max(.02, math.sqrt(max(0, 1 - ((t - .965) / .035) ** 2))))   # the tail thin, the head round and closed
    o = tube(s, 'snake', pts, rad, m, 'near', n=nn); at = o.data.attributes.new('sn', 'FLOAT_VECTOR', 'POINT'); d = np.r_[0, np.cumsum([(b_ - a_).length for a_, b_ in zip(pts, pts[1:])])]; at.data.foreach_set('vector', np.array([(d[i // nn], i % nn / nn * math.tau, 0) for i in range(len(o.data.vertices))], 'f').ravel())
    for i, v_ in enumerate(o.data.vertices):   # the hood: flat and wide behind the head; the head itself a soft wedge
        u = (i // nn) / K; c = pts[i // nn]; q = math.exp(-((u - .880) / .032) ** 2); hd = math.exp(-((u - .965) / .016) ** 2); v_.co = c + Vector(((v_.co.x - c.x) * (1 + 2.0 * q + .35 * hd), (v_.co.y - c.y) * (1 - .30 * q + .05 * hd), (v_.co.z - c.z) * (1 - .12 * hd)))
    h = pts[int(K * .972)]; em = mat('snakeeye', '#e8b83c', .08); s.balls('snakee', [h + Vector((x_, -.002, .0075)) for x_ in (-.0125, .0125)], .0024, em, 'near', seg=12)
def tiger(s):   # the cloth becomes a tiger's skin: tawny, dark broken stripes, pale toward the hem
    rg = np.random.default_rng(4); ph = rg.uniform(0, 6, 8)
    for o in s.parts:
        if o.name.split('.')[0] not in ('dhoti', 'fan', 'red', 'sash0', 'sash1', 'sash2', 'sash3', 'waist', 'sash'): continue
        for c in o.data.color_attributes:
            n = len(o.data.vertices)
            if c.domain != 'POINT': continue
            for i, v in enumerate(o.data.vertices):
                a = math.atan2(v.co.x, -v.co.y); z = v.co.z; w = math.sin(z * 62 + 1.9 * math.sin(a * 3 + ph[0]) + .9 * math.sin(a * 7 + z * 20 + ph[1])); k = max(0, min(1, (w - .42 + .35 * math.sin(a * 5 + z * 9 + ph[2])) / .22)); g = .9 + .12 * math.sin(a * 11 + z * 50); base = (.60 * g, .265 * g, .065 * g); c.data[i].color = (*[b * (1 - k) + d_ * k for b, d_ in zip(base, (.016, .010, .007))], 1)
def ashes(s, blue='#3f6aa6', ash=(.60, .57, .53)):   # a yogi's skin: white ash rubbed on by hand, thin on the face, in strokes on chest and arms; only the throat is blue (he holds the poison there)
    nt, N, L = nodes(s.skinmat); p = nt.nodes['Principled BSDF']; q = p.inputs['Base Color']; a = N('ShaderNodeAttribute'); a.attribute_name = 'rp'; V = a.outputs['Vector']; x = N('ShaderNodeSeparateXYZ'); L(V, x.inputs[0]); M = lambda op, a_, b_=None, c_=None, clamp=False: math_(N, L, op, a_, b_, c_, clamp)
    def nz(sc, st=(1, 1, 1), det=4): mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = st; L(V, mp.inputs[0]); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = sc; n.inputs['Detail'].default_value = det; n.inputs['Roughness'].default_value = .62; L(mp.outputs[0], n.inputs['Vector']); return n.outputs[0]
    st = lambda v, lo, hi: (lambda t_: M('MULTIPLY', M('MULTIPLY', t_, t_), M('MULTIPLY_ADD', t_, -2.0, 3.0)))(M('DIVIDE', M('SUBTRACT', v, lo), hi - lo, clamp=True))
    ez = s.j('l-eye').z; nk = s.j('neck').z; face = st(x.outputs[2], ez - .125, ez - .085); film_ = M('MULTIPLY_ADD', st(nz(4.5, det=2), .30, .75), .14, .12); film_ = M('ADD', film_, M('MULTIPLY', st(nz(70, (1, 1, 1.6)), .45, .75), .07)); k = M('MULTIPLY', film_, M('MULTIPLY_ADD', face, -.30, 1.0))
    grain = M('MULTIPLY_ADD', nz(140), .5, .62); ln = None; sh = s.j('l-shoulder'); el = s.j('l-elbow')
    ax_ = (el - sh).normalized(); d_ = N('ShaderNodeVectorMath'); d_.operation = 'DOT_PRODUCT'; ab = xyz(N, L, M('ABSOLUTE', x.outputs[0]), x.outputs[1], x.outputs[2]); L(ab, d_.inputs[0]); d_.inputs[1].default_value = ax_; u = M('SUBTRACT', d_.outputs['Value'], float(Vector((abs(sh.x), sh.y, sh.z)).dot(ax_))); out_ = M('GREATER_THAN', M('ABSOLUTE', x.outputs[0]), abs(sh.x) * .92)
    for i in range(3): q_ = M('MULTIPLY', M('SUBTRACT', 1.0, st(M('ABSOLUTE', M('SUBTRACT', u, .105 + .016 * i)), .0036, .0056)), out_); ln = q_ if ln is None else M('MAXIMUM', ln, q_)
    for i in range(3): q_ = M('MULTIPLY', M('MULTIPLY', M('SUBTRACT', 1.0, st(M('ABSOLUTE', M('SUBTRACT', M('ADD', x.outputs[2], M('MULTIPLY', M('MULTIPLY', x.outputs[0], x.outputs[0]), 1.2)), sh.z - .185 - .016 * i)), .0036, .0056)), M('SUBTRACT', 1.0, st(M('ABSOLUTE', x.outputs[0]), .062, .072))), M('LESS_THAN', x.outputs[1], -.03)); ln = M('MAXIMUM', ln, q_)
    zn = s.j('neck').z; val = []; chin = min(s.co[i].z for i in s.bidx if abs(s.co[i].x) < .004 and s.co[i].y < s.j('l-eye').y + .012 and s.co[i].z > ez - .14)   # the throat is found from the neck's own bones and the chin, never guessed
    sm1 = lambda v_: (lambda u_: u_ * u_ * (3 - 2 * u_))(max(0, min(1, v_)))
    for c_i, c_ in enumerate(s.co): i = c_i; w_ = sm1((chin + .004 - c_.z) / .018) * sm1((c_.z - zn + .078) / .045) * sm1((.085 - abs(c_.x)) / .030) * sm1((.035 - c_.y) / .045); val.append(w_ if s.isb[i] else 0)
    s.b.data.attributes.new('throat', 'FLOAT', 'POINT').data.foreach_set('value', np.array(val, 'f')); print('throat points', sum(v > .5 for v in val), 'z', chin, zn); ta = N('ShaderNodeAttribute'); ta.attribute_name = 'throat'; th = ta.outputs['Fac']
    c = cmix(N, L, k, q.links[0].from_socket, ash); c = cmix(N, L, M('MULTIPLY', th, .66), c, srgb(blue)); c = cmix(N, L, M('MULTIPLY', M('MULTIPLY', ln, grain, None, True), .85), c, (.78, .75, .69)); L(c, q)
def hairline(s, hl, n=6500):   # single fine hairs of uneven length along the edge of the combed hair: no blunt tufts
    ez = s.j('l-eye').z; rg = np.random.default_rng(6); HL = lambda t_: np.interp(t_, (0, 25, 50, 66, 78, 95, 115, 180), hl); P = []
    for _ in range(n):
        q = rg.choice((-1, 1)); t_ = rg.uniform(0, 92); off = rg.triangular(-.0085, .008, .010); z = ez + HL(t_) + off; l = rg.uniform(.010, .020); sw = rg.normal(0, .10) + .15; L_ = []
        for k in range(6):
            a = k / 5; an = math.radians(t_ + math.degrees(sw * l * a / .085)); d = Vector((q * math.sin(an), -math.cos(an), 0)); h, nn = s.cast(Vector((0, -.045, z + l * a)) + d * .3, -d, .0003 + .0022 * a, dist=.3)
            if h is None: break
            L_.append(h)
        if len(L_) == 6: P.append(L_)
    return s.strands('hairline', P, .00005, kit(s)['hairm'])
def jata(s, r=.056):   # the high coil of matted hair: three turns, each rope wound round the last, a band of beads at its foot
    K_ = kit(s); top = max(q.z for q in s.group('scalp')); rg = np.random.default_rng(2); P = []
    for lev, (z, rr, w) in enumerate(((top + .020, r, .0155), (top + .046, r * .86, .0145), (top + .070, r * .64, .0130), (top + .088, r * .36, .0120))):
        for k in range(46): ph = rg.uniform(0, math.tau); b = rg.uniform(0, math.tau); P.append([Vector((math.cos(ph + a * 4.6) * (rr + math.cos(b + a * 9) * w), .010 + math.sin(ph + a * 4.6) * (rr + math.cos(b + a * 9) * w), z + math.sin(b + a * 9) * w * .9 + .010 * a)) for a in np.linspace(0, 1, 22)])
        s.balls('jatac', [Vector((0, .010, z))], rr, K_['hairm'], 'head', sc=(1, 1, .24), seg=32)
    s.strands('jata', P, .0021, K_['hairm']); s.balls('jatab', [Vector((math.cos(i / 34 * math.tau) * (r + .013), .010 + math.sin(i / 34 * math.tau) * (r + .013), top + .006)) for i in range(34)], .0058, rudraksha(), 'head', seg=12); return top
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
def shiva():
    sk, dp = P.skin, P.deepen
    try: P.skin = lambda s, **k: sk(s, **{**k, 'keep': .7, 'red': .07, 'oil': .10}); os.environ['HEAD_'] = ''; s = P.person('shiva')
    finally: P.skin, P.deepen = sk, dp
    ashes(s); s.facecfg.update(lockslong=.16, locks=330); s.hl, s.hln = (.094, .096, .088, .050, .010, .010, -.04, -.075), 3000; drop(s, 'drape', 'tail', 'fan', 'knot', 'wrap'); tiger(s); mark(s, [([(-.0002, .0265), (.0030, .0375), (0, .0505)], .0016), ([(0, .0265), (-.0030, .0375), (0, .0505)], .0016)], '#5a0c0e', k=.95, name='eye3o'); mark(s, [([(0, .029), (0, .0385), (0, .048)], .0044)], '#c22a1c', k=.75, name='eye3m'); hairline(s, castlib.get('shiva')['sheet']['hl']); serpent(s); top = jata(s); moon(s, Vector((.060, -.022, top + .066)), .026); seedbands(s, rudraksha()); garland(s, 'mala2', .17, .0082, rudraksha(), .11, 1.8); return s
def parvati():
    d_ = castlib.get('parvati'); q, F = d_['sheet'], d_['face']; d, b, u = q['cloth']; s = Body(q['m'], F, tone=q['tone'], keep=.8, brow='eyebrow006', stubble=0.0, hair='long01'); s.browfit = {k: q['brow'][k] for k in ('arch', 'tilt', 'wide')}; s.crownz = .064; e = s.co[13360]; soften(s, [(e.x + .004, e.y, e.z - .011), (e.x + .012, e.y, e.z - .014)], r=.008); seat(s); fold(s); fit(s); aperture(s); facemm(s)
    s.facecfg = dict(brow=dict(n=q['brow']['n']), stache=None, beard=None, hair=dict(wave=1.9, long=1.5, wisps=12), lockslong=.20, locks=300, haircol=q['hc'], beardcol=q['hc'], iris=dict(zip(('dark', 'mid', 'warm'), q['iris'])), look=q['look']); tuck(s)
    skin(s, tex='young_asian_female/*diffuse*.png', tone=q['tone'], red=.12, oil=.14, lipc=(1.02, .30, .34), body=.10); detail(s, age=0, shade=.10); deepen(s); eyes(s); kit(s); kajal(s, k=.95, wide=.9); wet(s); jewels(s)
    blouse(s, q['blouse']); dhoti(s, d, b, .03, True); flare(s); s.zw = {**getattr(s, 'zw', {}), 'fan': .03}; waist(s, d, belt=True, tails=False); drape3(s, u, w=.34, folds=8, shoulder=.55, zw=.034, on=('choli',)); bodyonly(s); rings(s, armlet=True, wrists=(.72, .80, .88, .94)); garland(s, 'chain', .045, .0045, s.kit['gold'], .07, gem=s.kit['ruby']); garland(s, 'pearls', .020, .0040, s.kit['pearl'], .06, gem=s.kit['green']); garland(s, 'choker', -.004, .0050, s.kit['gold'], .055, gem=s.kit['ruby']); nosering(s)
    crown(s, 'leaf'); locks(s); temple(s); earrings(s); mark(s, [([(0, .0265), (0, .0266)], .0072)], '#b01218', name='bindi'); s.eyebrows.hide_render = True; return finish(s, 1.0)
def picture(w, views, out, h, spl):
    import time; T = time.time(); clear(); s = shiva() if w == 'shiva' else parvati() if w == 'parvati' else P.person(w); face3(s); cloth3(s, **({'skip': ('snake', 'moon', 'snakeeye', *cloth3.__defaults__[2])})); goldsmith(s); ez = s.j('l-eye').z
    V_ = {'face': ((-.60, -2.35, ez + .03), (0, -.05, ez + .010), 84, .8), 'half': ((-.85, -3.5, ez - .14), (0, -.02, ez - .19), 52, .8), 'full': ((-.9, -7.6, 1.15), (0, 0, .98), 62, .6)}
    pose3(s, V_['face'][0], yaw=6, left='belt' if w == 'kartikeya' else 'loose')
    if w != 'parvati': from acting import palm; s.aim('upperarm01.R', (-.42, -.10, -1)); s.aim('lowerarm01.R', (-.30, -.95, .10)); s.aim('wrist.R', (-.10, -1, .15)); palm(s, 'R', (1, 0, 0)); curl(s, 'R', 62); staff(s, 'R', w == 'shiva')
    place(**{**dict(k=.62, key=1.4, rim=.7, cards=.35)}); print('built %.0f s' % (time.time() - T), flush=True)
    for v in views.split(','): l, a, f, r = V_[v]; gaze(s, l); cm = camera(l, a, f); cm.data.dof.use_dof = v != 'full'; cm.data.dof.focus_distance = (Vector(l) - Vector((0, 0, ez))).length - .1; cm.data.dof.aperture_fstop = 10; W = int(h * r); pn = out % (w + '_' + v); shoot(pn + '.png', W, h, spl); film(pn + '.png', pn + '.jpg', palace(W, h, **BACK[v]), grain=.005); print(w, v, '%.0f s' % (time.time() - T), flush=True)
if __name__ == '__main__': picture(ASK[1], ASK[2], ASK[3], int(ASK[4]), int(ASK[5]))
