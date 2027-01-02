"""The photograph (owner, Dec 23 2026: "make him more real"): photo-scanned cloth (Poly Haven, CC0), engraved gold, a real stone palace around him that also lights him, a portrait lens, film finish."""
from hair3 import *
from sculpt3 import *
import wear
def rest_attr(o):   # the cloth remembers where each thread lay at rest, so the weave does not swim when he moves
    me = o.data
    if 'rp' not in me.attributes: a = me.attributes.new('rp', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', [c for v in me.vertices for c in v.co])
def boxtex(N, L, f, size, rot=0.0, data=True):
    a = N('ShaderNodeAttribute'); a.attribute_name = 'rp'; mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / size,) * 3; mp.inputs['Rotation'].default_value = (0, rot, 0); L(a.outputs['Vector'], mp.inputs[0]); t = N('ShaderNodeTexImage'); t.image = img(os.path.join(RD, f), data); t.projection = 'BOX'; t.projection_blend = .25; L(mp.outputs[0], t.inputs[0]); return t.outputs[0]
def lum(N, L, c): x = N('ShaderNodeRGBToBW'); L(c, x.inputs[0]); return x.outputs[0]
def scroll_():   # clean raised leaves drawn from the scanned brocade: the pattern of the goldsmith and of the gold-thread borders
    f = os.path.join(RD, 'scroll.png')
    if os.path.exists(f): return 'scroll.png'
    import cv2; im = cv2.imread(os.path.join(RD, 'floral_jacquard_diff.jpg'), 0).astype('f'); B = cv2.BORDER_WRAP; H, W = im.shape; im = np.tile(im, (3, 3)); d = cv2.GaussianBlur(im, (0, 0), 7) - cv2.GaussianBlur(im, (0, 0), 140); m = (d > 0).astype('u1') * 255; k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)); m = cv2.morphologyEx(cv2.morphologyEx(m, cv2.MORPH_OPEN, k), cv2.MORPH_CLOSE, k); n, lab, st, _ = cv2.connectedComponentsWithStats(m); m[(st[:, 4] < 900)[lab]] = 0
    h = np.sin(np.clip(cv2.distanceTransform(m, cv2.DIST_L2, 5) / 13, 0, 1) * np.pi / 2); h = cv2.GaussianBlur(h, (0, 0), 2.2)[H:2 * H, W:2 * W]; cv2.imwrite(f, (cv2.resize(np.tile(h, (2, 3)), (3072, 3072), interpolation=cv2.INTER_AREA) * 65535).astype('u2')); return 'scroll.png'
def hem(o):   # every point of a cloth learns how far the nearest edge is and where along it: borders follow the cloth, not space
    from mathutils.kdtree import KDTree; me = o.data; c = {}
    for q in me.polygons:
        for e in q.edge_keys: c[e] = c.get(e, 0) + 1
    nb = {}
    for (a, b), k in c.items():
        if k == 1: nb.setdefault(a, []).append(b); nb.setdefault(b, []).append(a)
    seen = set(); S_ = []
    for a in list(nb):
        if a in seen: continue
        seen.add(a); pa, t = a, 0.0; S_.append((me.vertices[a].co.copy(), 0.0))
        while True:
            nx = [x for x in nb[pa] if x not in seen]; last = not nx; x = a if last else nx[0]; p0, p1 = me.vertices[pa].co, me.vertices[x].co; l = (p1 - p0).length; n = max(1, int(l / .003)); S_ += [(p0.lerp(p1, k / n), t + l * k / n) for k in range(1, n + 1)] if not last or l < .05 else []; t += l
            if last: break
            seen.add(x); pa = x
    kd = KDTree(len(S_)); [kd.insert(p, i) for i, (p, _) in enumerate(S_)]; kd.balance()
    bd = me.attributes.new('bd', 'FLOAT', 'POINT'); bt = me.attributes.new('bt', 'FLOAT', 'POINT')
    for i, v in enumerate(me.vertices): _, k, d = kd.find(v.co); bd.data[i].value = d; bt.data[i].value = S_[k][1]
def zari(N, L, p, h, w=.021, size=.115, gold='#efc068', solid=False):   # a woven gold border: two plain lines, leaves between them; solid = brocade, the ground is gold too
    A = lambda n: (lambda z: (setattr(z, 'attribute_name', n), z.outputs['Fac'])[1])(N('ShaderNodeAttribute')); d, t = A('bd'), A('bt'); im = N('ShaderNodeTexImage'); im.image = img(os.path.join(RD, scroll_()), True); L(xyz(N, L, math_(N, L, 'DIVIDE', t, size), math_(N, L, 'DIVIDE', d, size), 0.0), im.inputs[0]); band = lambda a, b, e=.0003: math_(N, L, 'MULTIPLY', sm_(N, L, d, a, a + e), math_(N, L, 'SUBTRACT', 1.0, sm_(N, L, d, b, b + e)))
    leaf = math_(N, L, 'MULTIPLY', band(.0062, w - .004), sm_(N, L, lum(N, L, im.outputs[0]), .22, .42)); g = math_(N, L, 'ADD', math_(N, L, 'ADD', band(.0026, .0050), band(w - .0030, w - .0006)), leaf, clamp=True); th = math_(N, L, 'MULTIPLY', math_(N, L, 'SINE', math_(N, L, 'MULTIPLY', math_(N, L, 'ADD', t, d), 6283 / 1.3)), .00005)
    if solid:
        al = band(.0026, w - .0006); q = p.inputs['Base Color']; L(cmix(N, L, al, q.links[0].from_socket, cmix(N, L, g, tuple(srgb('#a8701c')), tuple(srgb(gold)))), q); L(math_(N, L, 'MULTIPLY', al, .92), p.inputs['Metallic']); r = p.inputs['Roughness']; r0 = r.links[0].from_socket if r.links else r.default_value; L(math_(N, L, 'ADD', math_(N, L, 'MULTIPLY', math_(N, L, 'SUBTRACT', 1.0, al), r0), math_(N, L, 'MULTIPLY', al, math_(N, L, 'MULTIPLY_ADD', g, -.16, .50))), r); return math_(N, L, 'ADD', h, math_(N, L, 'ADD', math_(N, L, 'MULTIPLY', al, .0004), math_(N, L, 'MULTIPLY', g, math_(N, L, 'ADD', th, .0008))))
    L(math_(N, L, 'MULTIPLY', g, .92), p.inputs['Metallic']); q = p.inputs['Base Color']; L(cmix(N, L, g, q.links[0].from_socket, srgb(gold)), q); r = p.inputs['Roughness']; r0 = r.links[0].from_socket if r.links else r.default_value; L(math_(N, L, 'ADD', math_(N, L, 'MULTIPLY', math_(N, L, 'SUBTRACT', 1.0, g), r0), math_(N, L, 'MULTIPLY', g, .40)), r); L(math_(N, L, 'MULTIPLY', math_(N, L, 'SUBTRACT', 1.0, g), p.inputs['Sheen Weight'].default_value), p.inputs['Sheen Weight']); return math_(N, L, 'ADD', h, math_(N, L, 'MULTIPLY', g, math_(N, L, 'ADD', th, .0006)))
METAL = ('gold', 'gold2', 'bronze', 'sunray', 'gold_eng', 'gold2_eng')
def cloth3(s, velvet=('cape', 'mantle', 'pad'), hems=('mantle', 'cape', 'fan', 'tail', 'drape', 'veil'), skip=('ruby', 'amber', 'green', 'pearl', 'hairm', 'realskin', 'realeye', 'eyeshell', 'iris3', 'tear3', 'tear', 'petal', 'cane', 'holem', 'bowwood', 'bowstring', 'shaft', 'nockm', 'seed', 'quillm', 'mani', 'featga', 'featgb', 'featgc', 'featgd', 'featge') + METAL):
    """(s.evencloth = pale cloth without cloudy patches, Bhishma) silk woven with a small royal pattern for the garments, deep velvet with a gold-thread border for the mantle: colour stays the garment's own, thread, sheen and gloss come from the scans"""
    done = {}
    for o in s.parts:
        if o.name.split('.')[0] in hems and 'bd' not in o.data.attributes: hem(o)
        for m in o.data.materials:
            if not m or not m.node_tree or 'Principled BSDF' not in m.node_tree.nodes: continue
            n0 = m.name.split('.')[0]; p = m.node_tree.nodes['Principled BSDF']
            if n0 in skip or p.inputs['Metallic'].default_value > .3 or o.name in LENS: continue
            rest_attr(o)
            if m.name in done: continue
            vel = any(v in (n0 + o.name) for v in velvet); done[m.name] = 'velvet' if vel else 'silk'; nt, N, L = nodes(m); q = p.inputs['Base Color']; src = q.links[0].from_socket if q.links else None; base = src or tuple(q.default_value)[:3]; a = N('ShaderNodeAttribute'); a.attribute_name = 'rp'; V = a.outputs['Vector']
            if vel:
                d = lum(N, L, boxtex(N, L, 'velour_velvet_diff.jpg', .30)); cr = sm_(N, L, noise_(N, L, V, 13, 4), .36, .66); k = math_(N, L, 'MULTIPLY', math_(N, L, 'MULTIPLY_ADD', d, 2.0, .20), math_(N, L, 'MULTIPLY_ADD', cr, .55, .62)); h = math_(N, L, 'MULTIPLY', d, .0010); p.inputs['Roughness'].default_value = .78; p.inputs['Sheen Weight'].default_value = .22; p.inputs['Sheen Roughness'].default_value = .28; p.inputs['Sheen Tint'].default_value = (.95, .12, .12, 1); p.inputs['Specular IOR Level'].default_value = .04
            else:
                t = lum(N, L, boxtex(N, L, 'quatrefoil_jacquard_fabric_rough.jpg', .17)); pt = sm_(N, L, t, .52, .74); k = math_(N, L, 'MULTIPLY', math_(N, L, 'MULTIPLY_ADD', pt, .34, .44), math_(N, L, 'MULTIPLY_ADD', sm_(N, L, noise_(N, L, V, 9, 4), .34, .68), *((.10, .98) if getattr(s, 'evencloth', 0) else (.5, .70)))); h = math_(N, L, 'MULTIPLY', t, .0007); L(math_(N, L, 'MULTIPLY_ADD', pt, -.20, .50), p.inputs['Roughness']); p.inputs['Sheen Weight'].default_value = .04
                if n0 == 'utt' and getattr(s, 'drapecol', None): c_ = srgb(s.drapecol); mx_ = max(c_); p.inputs['Specular Tint'].default_value = (*[.18 + .82 * (x / mx_) ** .5 for x in c_], 1); p.inputs['Sheen Weight'].default_value = 0   # dyed silk shines in its own colour, never grey
                if n0.startswith('sash'):   # wound cloth: long creases running round the waist
                    mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.045, .045, 1); L(V, mp.inputs[0]); cr = noise_(N, L, mp.outputs[0], 95, 5); h = math_(N, L, 'ADD', h, math_(N, L, 'MULTIPLY', cr, .0115)); k = math_(N, L, 'MULTIPLY', k, math_(N, L, 'MULTIPLY_ADD', sm_(N, L, cr, .34, .62), .62, .30)); p.inputs['Sheen Roughness'].default_value = .4; p.inputs['Anisotropic'].default_value = .35
            L(cmix(N, L, 1.0, base, xyz(N, L, k, k, k), 'MULTIPLY'), q); h = math_(N, L, 'ADD', h, math_(N, L, 'MULTIPLY', noise_(N, L, V, 26, 5), .0036))
            if (n0 in hems or o.name.split('.')[0] in hems and 'bd' in o.data.attributes) and getattr(s, 'zw', {}).get(o.name.split('.')[0], .021) > 0: h = zari(N, L, p, h, w=getattr(s, 'zw', {}).get(o.name.split('.')[0], .021), solid=getattr(s, 'zsolid', False))
            b = N('ShaderNodeBump'); b.inputs['Strength'].default_value = .9; b.inputs['Distance'].default_value = 1; L(h, b.inputs['Height']); L(b.outputs[0], p.inputs['Normal'])
    return done
def shell(s, on=()):   # the torso with the pieces a cloth lies on
    g = kit(s); sh = g['sh']; V = list(s.co); F = [list(q.vertices) for q in s.b.data.polygons if all(s.isb[i] and g['arm'](i) < .6 and s.co[i].z < sh.z + .12 for i in q.vertices)]
    for o in s.parts:
        if o.name.split('.')[0] in on: k = len(V); V += [o.matrix_world @ v.co for v in o.data.vertices]; F += [[i + k for i in q.vertices] for q in o.data.polygons]
    return BVHTree.FromPolygons(V, F)
def drape3(s, col, w=.225, side=1, folds=5.6, hip=0.0, off=.009, deep=.0150, shoulder=.60, zw=.034, on=()):
    """the upper cloth of silk: gathered on the shoulder, opening over the chest, pulled round the other hip and the back. Real folds (no painted shading), stretched over the hollows of the body, a broad woven gold border"""
    s.drapecol = col; g = kit(s); sh = g['sh']; torso = shell(s, on); a_ = Vector((side * .128, 0, sh.z + .05 + (.022 if on else 0))); b_ = Vector((-side * .17, 0, g['wz'] - .03 + hip)); c = (a_ + b_) / 2 + Vector((0, -.02, 0)); d1 = (a_ - b_).normalized(); ax = Vector((0, 1, 0)).cross(d1).normalized(); ax = ax if ax.z > 0 else -ax; NU, NV = 200, 72
    D_ = lambda t: d1 * math.cos(t) + Vector((0, -1, 0)) * math.sin(t); top = lambda t: max(0, math.cos(t)) ** 1.5; wide = lambda t: w * (1 - (1 - shoulder) * top(t)) * (.90 + .10 * abs(math.sin(t))); R = np.full((NU, NV + 1), np.nan)
    for i in range(NU):
        t = i / NU * math.tau; d = D_(t)
        for k in range(NV + 1):
            o = c + ax * ((k / NV - .5) * wide(t)); p, _ = s.cast(o + d * .7, -d, tree=torso)
            if p: R[i, k] = (p - o).dot(d)
    med = np.nanmedian(R, axis=1, keepdims=True); R = np.where(np.isnan(R), med, R); R0 = R.copy()
    for _ in range(60): R = np.maximum(R0, (np.roll(R, 1, 0) + np.roll(R, -1, 0)) / 2 * .85 + .15 * R)   # pulled tight along its length: it bridges the hollows
    for _ in range(10): e = np.pad(R, ((0, 0), (1, 1)), 'edge'); R = np.maximum(R0, (np.roll(R, 1, 0) + np.roll(R, -1, 0) + e[:, :-2] + e[:, 2:]) / 4)
    U, V = np.meshgrid(np.arange(NU) / NU, np.arange(NV + 1) / NV, indexing='ij'); T = U * math.tau; tp = np.maximum(0, np.cos(T)) ** 1.5; hp = np.maximum(0, -np.cos(T)) ** 2; x = V * folds + .42 * np.sin(T + 1.0) + .17 * np.sin(2 * T + 2.2) + .08 * np.sin(5 * T); fr = x - np.floor(x); ridge = 1 - np.abs(2 * fr - 1) ** 1.9; x2 = V * folds * 2.3 + .3 * np.sin(2 * T + .4) + 1.7; fr2 = x2 - np.floor(x2); r2 = 1 - np.abs(2 * fr2 - 1) ** 1.7
    H = deep * (.42 + .75 * tp + .40 * hp) * ridge + deep * (.10 + .34 * tp + .16 * hp) * r2; R = R + off + H; R[:, 0] -= .0035; R[:, -1] -= .0035
    Zp = c.z + (V - .5) * np.array([[wide(i / NU * math.tau)] for i in range(NU)]) * ax.z + np.array([[D_(i / NU * math.tau).z] for i in range(NU)]) * R; kz = np.clip((Zp - getattr(s, 'top', -9) - .008) / .032, 0, 1); kz = kz * kz * (3 - 2 * kz); R = R * kz + (R0 - .006) * (1 - kz)   # tucked in under the sash
    def f(u, v): i = int(round(u * NU)) % NU; t = i / NU * math.tau; return c + ax * ((v - .5) * wide(t)) + D_(t) * float(R[i, min(NV, int(round(v * NV)))])
    s.grid('drape', f, NU, NV, wear.cloth('utt', .55), 'near', .0022, 1, lambda u, v: srgb(col)); s.zw = {**getattr(s, 'zw', {}), 'drape': zw}; q = s.parts[-1].data; s.over = BVHTree.FromPolygons([v.co for v in q.vertices], [y.vertices[:] for y in q.polygons]); return s.parts[-1]
def goldsmith(s, names=('crown', 'guard', 'lame', 'vamb', 'band', 'belt', 'buckle'), size=.56, depth=.0010):
    """22-carat gold (its true reflectance), mirror-polished on the raised work and matt in the ground; leaves raised on the named pieces; stones deep and clear"""
    K = kit(s); made = {}; big = getattr(s, 'engrave', {}); names = (*names, *big)   # s.engrave = {'plate': (size, depth)}: larger carving on a whole breastplate
    for m in bpy.data.materials:
        n0 = m.name.split('.')[0]
        if n0 not in METAL or not m.node_tree: continue
        p = m.node_tree.nodes['Principled BSDF']; col, ro = dict(gold=('#f7cd7c', .21), gold2=('#e2ae62', .29), bronze=('#c99a58', .30), sunray=('#f9d385', .22)).get(n0, (None, None)); q = p.inputs['Base Color']
        if q.links:
            x = q.links[0].from_node
            if x.type == 'MIX': x.inputs[7].default_value = (*srgb(col), 1); x.inputs[6].default_value = (*srgb('#7a4a18'), 1)
            else: m.node_tree.links.remove(q.links[0]); q.default_value = (*srgb(col), 1)
        else: q.default_value = (*srgb(col), 1)
        r = p.inputs['Roughness']
        if r.links and r.links[0].from_node.type == 'MATH': r.links[0].from_node.inputs[1].default_value = .08; r.links[0].from_node.inputs[2].default_value = ro - .02
        else: r.default_value = ro
    for o in s.parts:
        if o.name.split('.')[0] not in names: continue
        rest_attr(o); sz, dp = big.get(o.name.split('.')[0], (size, depth))
        for i, m in enumerate(o.data.materials):
            if not m or m.name.split('.')[0] not in ('gold', 'gold2'): continue
            if (m.name, sz) not in made:
                c = m.copy(); c.name = m.name.split('.')[0] + '_eng'; nt, N, L = nodes(c); p = nt.nodes['Principled BSDF']; h = lum(N, L, boxtex(N, L, scroll_(), sz)); t = sm_(N, L, h, .10, .55); q = p.inputs['Base Color']; L(cmix(N, L, 1.0, q.links[0].from_socket if q.links else tuple(q.default_value)[:3], cmix(N, L, t, (.40, .27, .15), (1.0, 1.0, 1.0)), 'MULTIPLY'), q); L(math_(N, L, 'MULTIPLY_ADD', t, -.24, .47), p.inputs['Roughness']); b = N('ShaderNodeBump'); b.inputs['Strength'].default_value = 1; b.inputs['Distance'].default_value = 1; L(math_(N, L, 'MULTIPLY', h, dp), b.inputs['Height']); r = p.inputs['Normal']; (L(r.links[0].from_socket, b.inputs['Normal']) if r.links else None); L(b.outputs[0], r); made[(m.name, sz)] = c
            o.data.materials[i] = made[(m.name, sz)]
    for k, c in (('ruby', '#a0000f'), ('amber', '#9a0510'), ('green', '#035c2e')): p = K[k].node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (*srgb(c), 1); p.inputs['Transmission Weight'].default_value = .30; p.inputs['Coat Weight'].default_value = .5; p.inputs['Specular IOR Level'].default_value = .5
    return {k: v.name for k, v in made.items()}
def under(s, top='yoke', plate='plate'):   # the collar goes under the breastplate instead of cutting through it
    me = [o for o in s.parts if o.name.split('.')[0] == top][0].data; pl = [o for o in s.parts if o.name.split('.')[0] == plate][0].data; t = BVHTree.FromPolygons([v.co for v in pl.vertices], [p.vertices[:] for p in pl.polygons]); k = 0; C = Vector((0, -.02, 0))
    for v in me.vertices:
        d = Vector((v.co.x, v.co.y - C.y, 0)).normalized(); h = t.ray_cast(v.co + d * .06, -d, .10)
        if h[0] is not None and (v.co - h[0]).dot(d) > -.006: v.co = h[0] - d * .0065; k += 1
    return k
def deepen(s, dist=.011, red=(.42, .16, .12)):   # light dies inside nostrils, between the lips, in the corner of the eye: dark and red, never grey
    nt, N, L = nodes(s.skinmat); p = nt.nodes['Principled BSDF']; q = p.inputs['Base Color']; a = N('ShaderNodeAmbientOcclusion'); a.inputs['Distance'].default_value = dist; a.samples = 6; a.only_local = True; f = sm_(N, L, a.outputs['AO'], .22, .74); s.skinmat['bk'] = {**dict(s.skinmat['bk']), 'ao': sock(f)}; hd = N('ShaderNodeAttribute'); hd.attribute_name = 'hd'; L(cmix(N, L, hd.outputs['Fac'], q.links[0].from_socket, cmix(N, L, 1.0, q.links[0].from_socket, cmix(N, L, f, red, (1.0, 1.0, 1.0)), 'MULTIPLY')), q)
def king(s, head=(3, 1.5, -9), yaw=8, left='belt'):
    """standing like a man, not like a mannequin: weight on one leg, chest open, one hand at the belt, the other arm loose"""
    from acting import palm; reset(s); s.rig.rotation_euler = (0, 0, math.radians(yaw)); s.turn('spine04', -1.5, 1.6, 2); s.turn('spine02', -1.5, -2.6, 2.5); s.turn('spine01', 0, -1.2, 1.5); f = lambda q, v: Matrix.Rotation(math.radians(yaw), 3, 'Z') @ Vector((q * v[0], v[1], v[2]))
    for q, S_ in ((1, 'L'), (-1, 'R')): s.aim('upperleg01.' + S_, f(q, (-.03, -.02 - .05 * (q > 0), -1))); s.aim('lowerleg01.' + S_, f(q, (.02, .05 + .10 * (q > 0), -1))); s.aim('foot.' + S_, f(q, (.25, -1, -.45)))
    for q, S_, (u, l, w, p, c) in ((1, 'L', ((.50, .16, -1), (-.66, -.60, -.42), (-.86, -.42, -.36), (-.1, 1, -.1), 24) if left == 'belt' else ((.30, .08, -1), (.02, -.42, -1), (.0, -.3, -1), (-1, .1, 0), 20)), (-1, 'R', ((.29, .12, -1), (.03, -.46, -1), (-.02, -.30, -1), (-1, .15, 0), 24))): s.aim('upperarm01.' + S_, f(q, u)); s.aim('lowerarm01.' + S_, f(q, l)); s.aim('wrist.' + S_, f(q, w)); palm(s, S_, f(q, p)); curl(s, S_, c)
    s.turn('neck02', head[0] * .3, 0, head[2] * .4); s.turn('head', head[0] * .7, head[1], head[2] * .6)
def armhair(s, m, n=3600, seed=6):   # fine dark hair on the forearms and a little on the upper arms, on the skin as it is posed now. The spots and the random numbers are the same in every picture: worked out once (Dec 27 2026; armhair_slow = the old way, same hairs)
    PB, RB = s.rig.pose.bones, s.rig.data.bones; K = s.__dict__.setdefault('_armdraws', {})
    if (n, seed) not in K:
        rg = np.random.default_rng(seed); W = lambda i, k: sum(w for g, w in s.W[i].items() if s.bones.get(g, '').startswith(k)); F = []; A = []
        for q in s.b.data.polygons:
            v = q.vertices[:]
            if not all(s.isb[i] for i in v): continue
            k = min(W(i, ('lowerarm',)) for i in v) + .28 * min(W(i, ('upperarm02',)) for i in v)
            if k > .2: F.append(v); A.append(q.area * k)
        A = np.array(A); I = np.zeros((n, 4), int); B = np.zeros((n, 4)); Z = np.zeros((n, 3)); Ln = np.zeros(n); R_ = []
        for h, i in enumerate(rg.choice(len(F), n, p=A / A.sum())): v = F[i]; I[h, :len(v)] = v; B[h, :len(v)] = rg.dirichlet([1] * len(v)); Z[h] = rg.normal(0, .22, 3); Ln[h] = rg.uniform(.004, .013); R_.append(s.co[v[0]].x > 0)
        U, I_ = np.unique(I, return_inverse=True); I_ = I_.reshape(I.shape); names = []; G = [(u, s.bones.get(g, ''), w) for u, i in enumerate(U) for g, w in s.W[i].items() if s.bones.get(g, '') in PB]; names = sorted({b for _, b, _ in G}); at = {b: k for k, b in enumerate(names)}
        K[n, seed] = (I_, B, Z, Ln, np.array(R_), np.array([tuple(s.co[i]) for i in U]), np.array([g[0] for g in G]), np.array([at[g[1]] for g in G]), np.array([g[2] for g in G]), names)
    I, B, Z, Ln, left, co, gu, gb, gw, names = K[n, seed]; bpy.context.view_layer.update(); M = np.array([s.rig.matrix_world @ PB[b].matrix @ RB[b].matrix_local.inverted() for b in names]); V = np.zeros_like(co); t = np.zeros(len(co)); np.add.at(V, gu, (np.einsum('nij,nj->ni', M[gb][:, :3, :3], co[gu]) + M[gb][:, :3, 3]) * gw[:, None]); np.add.at(t, gu, gw); V = np.where(t[:, None] > 0, V / np.where(t > 0, t, 1)[:, None], co)
    ax = {S_: np.array(((s.rig.matrix_world @ PB['wrist.' + S_].head) - (s.rig.matrix_world @ PB['lowerarm01.' + S_].head)).normalized()) for S_ in 'LR'}; one = lambda v: v / np.linalg.norm(v, axis=1)[:, None]
    P = V[I]; c = (P * B[..., None]).sum(1); nn = one(np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0])); a = np.where(left[:, None], ax['L'], ax['R']); d = a + np.cross(nn, a) * .55 + Z; d = one(d - nn * (d * nn).sum(1)[:, None]); j = (np.arange(5) / 4)[None, :, None]; l = Ln[:, None, None]
    return curves('armhair', ((c[:, None] + d[:, None] * l * j + nn[:, None] * l * (.30 * j - .22 * j ** 2)).reshape(-1, 3), np.full(n, 5)), .000026, m)
def armhair_slow(s, m, n=3600, seed=6):   # fine dark hair on the forearms and a little on the upper arms, on the skin as it is posed now
    rg = np.random.default_rng(seed); W = lambda i, k: sum(w for g, w in s.W[i].items() if s.bones.get(g, '').startswith(k)); PB, RB = s.rig.pose.bones, s.rig.data.bones; bpy.context.view_layer.update(); M = {}; F = []; A = []; C_ = {}
    def at(i):
        if i not in C_:
            v = Vector(); t = 0
            for g, w in s.W[i].items():
                b = s.bones.get(g, '')
                if b in PB:
                    if b not in M: M[b] = s.rig.matrix_world @ PB[b].matrix @ RB[b].matrix_local.inverted()
                    v += (M[b] @ s.co[i]) * w; t += w
            C_[i] = v / t if t else s.co[i]
        return C_[i]
    for q in s.b.data.polygons:
        v = q.vertices[:]
        if not all(s.isb[i] for i in v): continue
        k = min(W(i, ('lowerarm',)) for i in v) + .28 * min(W(i, ('upperarm02',)) for i in v)
        if k > .2: F.append(v); A.append(q.area * k)
    A = np.array(A); P = []; ax = {S_: ((s.rig.matrix_world @ PB['wrist.' + S_].head) - (s.rig.matrix_world @ PB['lowerarm01.' + S_].head)).normalized() for S_ in 'LR'}
    for i in rg.choice(len(F), n, p=A / A.sum()):
        v = F[i]; w = rg.dirichlet([1] * len(v)); c = sum((at(j) * float(b) for j, b in zip(v, w)), Vector()); nn = (at(v[1]) - at(v[0])).cross(at(v[2]) - at(v[0])).normalized(); a = ax['L' if s.co[v[0]].x > 0 else 'R']; d = a + nn.cross(a) * .55 + Vector(rg.normal(0, .22, 3)); d = (d - nn * d.dot(nn)).normalized(); l = rg.uniform(.004, .013); P.append(np.array([tuple(c + d * l * j / 4 + nn * l * (.30 * j / 4 - .22 * (j / 4) ** 2)) for j in range(5)]))
    return curves('armhair', P, .000026, m)
def place(hdr='bellapais_abbey_cloister_4k.hdr', lon=193, view=(.30, .954), k=1.0, bg=.75, lat=0.0, key=1.0, rim=1.0, cards=.35, fill=1.0, face=1.0):
    """the picture's real place: `lon` = the part of the panorama that stands behind him. One rotation for light and background, so both agree"""
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; N, L = nt.nodes.new, nt.links.new; b = nt.nodes['Background']; e = N('ShaderNodeTexEnvironment'); e.image = bpy.data.images.load(os.path.join(RD, hdr), check_existing=True); tc = N('ShaderNodeTexCoord'); mp = N('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, 0, math.radians((.5 - lon / 360) * 360) - math.atan2(view[1], view[0])); L(tc.outputs['Generated'], mp.inputs[0]); L(mp.outputs[0], e.inputs[0]); L(e.outputs[0], b.inputs[0]); lp = N('ShaderNodeLightPath'); L(math_(N, L, 'MULTIPLY_ADD', lp.outputs['Is Camera Ray'], bg - k, k), b.inputs[1])
    light('AREA', (-1.55, -1.75, 2.45), 40 * key, .7, '#fff1e2', (0, -.05, 1.62)); back = light('AREA', (1.35, 1.25, 2.25), 48 * rim, .7, '#fff1da', (0, 0, 1.6)); light('AREA', (-1.5, 1.35, 2.2), 26 * rim, .7, '#ffe9cc', (0, 0, 1.6)); cool = light('AREA', (2.3, -1.5, 1.5), 9 * fill, 1.6, '#dbe9fb', (0, 0, 1.5))
    fl = bpy.data.collections.get('flesh') or bpy.data.collections.new('flesh'); [fl.objects.link(x) for x in bpy.data.objects if x.type in ('MESH', 'CURVES') and x.name not in fl.objects and any(z and z.name.split('.')[0] in ('realskin',) for z in x.data.materials)]
    no = bpy.data.collections.get('norim') or bpy.data.collections.new('norim'); [no.objects.link(x) for x in bpy.data.objects if x.name.split('.')[0] in ('mantle', 'h_mane', 'h_locks', 'h_wisp', 'scalp') and x.name not in no.objects]
    for x in no.collection_objects: x.light_linking.link_state = 'EXCLUDE'
    back.light_linking.receiver_collection = no; cool.light_linking.receiver_collection = no   # the strong light from behind would bleach the crimson velvet to pink and black hair to grey
    if face: o = light('AREA', (-.95, -1.9, 2.05), 6 * face, .9, '#fff0e2', (0, -.05, 1.66)); o.light_linking.receiver_collection = fl; o.visible_glossy = True   # a soft light only for skin
    mc = bpy.data.collections.get('metal') or bpy.data.collections.new('metal'); [mc.objects.link(x) for x in bpy.data.objects if x.type == 'MESH' and x.name not in mc.objects and any(z and z.name.split('.')[0] in METAL for z in x.data.materials)]
    for loc, e_, sz, c_ in (((-2.6, -2.2, 1.3), 23, 2.4, '#ffe6c4'), ((2.4, -2.4, 1.6), 20, 2.2, '#ffd9ae')): o = light('AREA', loc, e_ * cards, sz, c_, (0, 0, 1.35)); o.visible_diffuse = False; o.visible_shadow = False; o.light_linking.receiver_collection = mc
def palace(w, h, x=(420, 1010), y=1385, eye=.47, blur=.016, ev=1.0, lamp=3.4, night=False):
    """our own palace behind him (engine/art/palace_*.webp): `x` = the part that fills the width, `y` = its horizon, laid at `eye` of the frame height (the camera's own horizon); lamps burn as soft discs"""
    import cv2, json; A = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'art', 'palace_night' if night else 'palace_day'); im = cv2.imread(A + '.webp', cv2.IMREAD_UNCHANGED).astype('f') / 255; H, W = im.shape[:2]; lin = lambda c: np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
    g = np.linspace(0, 1, H)[:, None, None]; sky = lin(np.array([[[.80, .66, .52]]], 'f')) * (1 - g) * 2 + lin(np.array([[[.80, .90, 1.0]]], 'f')) * g * 2; c = lin(im[..., :3]); c = c * im[..., 3:] + sky * (1 - im[..., 3:]) if im.shape[2] == 4 else c; c = c.astype('f')
    for fx, fy, r in json.load(open(A + '.json'))['flames']: cv2.circle(c, (int(fx), int(fy)), max(2, int(r * 1.1)), (lamp * .13, lamp * .50, lamp), -1, cv2.LINE_AA)
    sc = w / (x[1] - x[0]); M = np.array([[sc, 0, -x[0] * sc], [0, sc, eye * h - y * sc]], 'f'); b = cv2.warpAffine(c, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT); r = max(1, int(h * blur)); k = np.zeros((2 * r + 1,) * 2, 'f'); cv2.circle(k, (r, r), r, 1, -1, cv2.LINE_AA); b = cv2.filter2D(np.maximum(b, 0), -1, k / k.sum()) * ev; t = np.clip((b * (2.51 * b + .03)) / (b * (2.43 * b + .59) + .14), 0, 1); return np.where(t <= .0031308, t * 12.92, 1.055 * np.power(np.maximum(t, 1e-6), 1 / 2.4) - .055)
def film(src, out, bg=None, grain=.012, glow=.10, vig=.20, warm=(1.012, 1.0, .985), contrast=.0, quality=95, wrap=.10):
    """what a lens and film add: the room's light creeping round his edges, a breath of glow round the brightest gold, a slight fall-off to the corners, fine grain"""
    import cv2; im = cv2.imread(src, cv2.IMREAD_UNCHANGED); im = im.astype('f') / (65535 if im.dtype == np.uint16 else 255); h, w = im.shape[:2]
    if im.shape[2] == 4:
        a = im[..., 3:]; im = im[..., :3]
        if bg is not None: ed = cv2.GaussianBlur(1 - a[..., 0], (0, 0), h * .012)[..., None]; wb = cv2.GaussianBlur(bg, (0, 0), h * .02); im = 1 - (1 - im) * (1 - wrap * ed * wb); im = im * a + bg * (1 - a)
    br = np.clip(im - .80, 0, 1) * 2.2; im = 1 - (1 - im) * (1 - glow * (cv2.GaussianBlur(br, (0, 0), h * .006) + cv2.GaussianBlur(br, (0, 0), h * .024))); im = im + contrast * (im - .5) * 4 * im * (1 - im); yy, xx = np.mgrid[0:h, 0:w]; r = np.hypot((xx - w / 2) / (w * .72), (yy - h * .46) / (h * .72)); im *= (1 - vig * np.clip(r - .35, 0, 1) ** 1.6)[..., None]; im *= np.array(warm[::-1], 'f'); g = np.random.default_rng(1).normal(0, 1, (h, w)).astype('f'); g = cv2.GaussianBlur(g, (0, 0), .7); g /= g.std(); L_ = im.mean(2); im += (g * grain * (.35 + 1.3 * np.sqrt(np.clip(L_ * (1 - L_), 0, 1))))[..., None]; cv2.imwrite(out, (np.clip(im, 0, 1) * 255 + .5).astype('u1'), [cv2.IMWRITE_JPEG_QUALITY, quality])
FN = ('eyeBlinkLeft', 'eyeBlinkRight', 'jawOpen', 'mouthSmileLeft', 'mouthSmileRight', 'mouthPucker', 'mouthFunnel', 'browInnerUp', 'browDownLeft', 'browDownRight', 'browOuterUpLeft', 'browOuterUpRight', 'eyeSquintLeft', 'eyeSquintRight', 'cheekSquintLeft', 'cheekSquintRight', 'mouthFrownLeft', 'mouthFrownRight')
def drop(s, *n):   # take pieces off the figure, everywhere they are remembered
    for o in list(bpy.data.objects):
        b = o.name.split('.')[0]
        if b in n or b.rstrip('LR') in n or any(o.name.startswith('h_' + k) for k in n): [q.remove(o) for q in (s.parts, s.faceobjs) if o in q]; LENS.pop(o.name, None); bpy.data.objects.remove(o)
def face3(s, **k):   # the real eyes, lashes, brows, moustache, long hair, beard and fuzz, built on the resting face; each part takes its own settings (s.facecfg = {brow, stache, beard, hair, iris})
    K = {**getattr(s, 'facecfg', {}), **k}; g = lambda n: K.get(n, {}); brow = K.get('brow')
    reset(s); expr(s, eyeBlink=0, eyeSquint=0, mouthSmile=0, cheekSquint=0); s.sub.levels = 1; s.eye3 = None; s.ap = None; fit(s); aperture(s); drop(s, 'eyeshell', 'eyeiris', 'eyecorner', 'rlashu', 'rlashd', 'caruncle', 'tear3', 'mane', 'wisp', 'locks', 'rstache', 'rtemple', 'stub', 'fuzz', *(('rbrow',) if brow is not None else ())); eyeballs(s, **g('iris')); corners(s); lids(s); FL = FN + ('lidArcLeft', 'lidArcRight')
    for o in lashes(s, **getattr(s, 'lashk', {})): ride(s, o, FL); s.faceobjs.append(o)
    for o in ([moustache3(s, **g('stache'))] if K.get('stache', 1) is not None else []) + ([brows3(s, **brow)] if brow is not None else []): follow(s, o, FN); s.faceobjs.append(o)
    if getattr(s, 'blind', 0): [setattr(o, 'hide_render', True) for o in s.faceobjs if o.name.split('.')[0] in ('rlashu', 'rlashd', 'rbrow')]   # under the cloth nothing pricks through
    s.tear.hide_render = True; bald = K.get('hair', 1) is None; None if bald else (locks(s, n=K.get('locks', 230), wave=K.get('lockwave', 1.0), long=K.get('lockslong', 0.0), sink=K.get('hair', {}).get('sink', 0)), mane(s, **g('hair'))); s.hm = hairmat(*K.get('haircol', (.97, .18, .3))); scalp(s, s.hm); rest_to_head(s, ([beard3(s, s.hm, **g('beard'))] if K.get('beard', 1) is not None else []) + [fuzz(s)])
    if getattr(s, 'parted', 0): tophair(s)   # hair parted in the middle under a veil
def pose3(s, look, yaw=8, left='belt', head=(2.5, 1.5, -16), **k):
    king(s, yaw=yaw, left=left, head=(head[0], head[1], head[2] - yaw)); expr(s, **{**dict(mouthSmile=.26, cheekSquint=0, eyeSquint=.10, browDown=.14, eyeBlink=-.18), **getattr(s, 'facecfg', {}).get('look', {}), **k}); gaze(s, look); stick(s); hairs(s, s.hm); armhair(s, s.hm); setattr(s.hair, 'hide_render', True) if getattr(s, 'hair', None) else None; fm = getattr(s, 'fm', None) or hairmat(*getattr(s, 'facecfg', {}).get('beardcol', (.88, .30, .32))); s.fm = fm; fm.name = 'facehair'; [x.data.materials.__setitem__(0, fm) for x in bpy.data.objects if x.name.split('.')[0] in ('h_rstache', 'h_rbrow', 'stub')]   # beard, moustache and brows are a touch browner than the long hair, so single hairs show
CAMS['side'] = ((-1.72, -1.10, 1.71), (0, -.05, 1.70), 105, .8)   # his face from the side, looking past us
BACK = dict(face=dict(x=(60, 520), ev=.5, blur=.018), side=dict(x=(250, 710), ev=.5, blur=.020), half=dict(x=(40, 600), ev=.55, blur=.014, eye=.24), full=dict(x=(120, 1300), ev=.6, blur=.006, eye=.20))   # which part of the palace stands behind him in each view
def run3(build):   # <who>_real.py face|side|half|full out.jpg height samples
    import time; T = time.time(); w, out, h, spl = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); clear(); s = build(); face3(s); print('cloth', cloth3(s)); print('gold', goldsmith(s)); l, a, f, r = getattr(s, 'cams', {}).get(w, CAMS[w]); pose3(s, CAMS['face'][0] if w == 'side' else l); place(**{**dict(k=.62, key=1.5, rim=.75, cards=.25), **getattr(s, 'light', {})}); print('built %.0f' % (time.time() - T), flush=True)
    cm = camera(l, a, f); cm.data.dof.use_dof = w != 'full'; cm.data.dof.focus_distance = (Vector(l) - s.rig.matrix_world @ s.rig.pose.bones['head'].tail).length - .09; cm.data.dof.aperture_fstop = 8 if w in ('face', 'side') else 11; png = out.rsplit('.', 1)[0] + '.png'; W = int(h * r); shoot(png, W, h, spl); film(png, out, palace(W, h, **BACK[w]), grain=.005); print('still', out, '%.0f s' % (time.time() - T), flush=True)
