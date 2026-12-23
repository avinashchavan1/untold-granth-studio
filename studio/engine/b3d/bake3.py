"""Speed for moving figures (Dec 23 2026): four fifths of every frame went into working out tiny patterns (pores, hammered gold, wear in the hollows) again and again.
`quick(s, who)` stores them once: the skin's colour, gloss, height and shadows as pictures (kept in B3D_HOME/cache), the metal's hollows on its own points. Same look, 3-4 times faster."""
from look3 import *
import hashlib, inspect, json, time as _t
CACHE = os.path.join(os.environ.get('B3D_HOME', '/tmp'), 'cache')
def _sock(nt, a): n, i = a.rsplit('|', 1); return nt.nodes[n].outputs[int(i)]
def _bake(o, m, make, px, spl=1):   # evaluate a socket over the UV map -> float picture (rows from the bottom)
    nt, N, L = nodes(m); out = [n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL' and n.is_active_output][0]; old = out.inputs['Surface'].links[0].from_socket; mk = set(n.name for n in nt.nodes); e = N('ShaderNodeEmission'); L(make(nt, N, L), e.inputs[0]); L(e.outputs[0], out.inputs['Surface'])
    im = bpy.data.images.new('bk', px, px, float_buffer=True, is_data=True, alpha=False); t = N('ShaderNodeTexImage'); t.image = im; nt.nodes.active = t; [n.select_set(False) if hasattr(n, 'select_set') else setattr(n, 'select', False) for n in nt.nodes]; t.select = True
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = spl; sc.cycles.use_denoising = False; sc.cycles.use_adaptive_sampling = False; bpy.ops.object.select_all(action='DESELECT'); hid = o.hide_render; o.hide_render = False; o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.bake(type='EMIT', margin=12, use_clear=True); A = np.empty(px * px * 4, 'f'); im.pixels.foreach_get(A); bpy.data.images.remove(im); L(old, out.inputs['Surface']); [nt.nodes.remove(n) for n in list(nt.nodes) if n.name not in mk]; o.hide_render = hid; return A.reshape(px, px, 4)[..., :3]
H0, HS_ = -.0025, .005   # the height picture runs from H0 to H0 + HS_ metres
def skinmaps(s, who, px=4096):
    m = s.skinmat; bk = dict(m['bk']); d = os.path.dirname(os.path.abspath(__file__)); key = hashlib.md5((inspect.getsource(skin) + inspect.getsource(deepen) + json.dumps(getattr(s, 'skincfg', {}), sort_keys=True) + who + str(px) + ','.join('%.5f' % c for v in s.co[::97] for c in v)).encode()).hexdigest()[:10]; os.makedirs(CACHE, exist_ok=True); F = {k: os.path.join(CACHE, '%s_%s_%s.png' % (who, key, k)) for k in ('col', 'ro', 'h')}
    if not all(os.path.exists(f) for f in F.values()):
        import cv2; reset(s); t0 = _t.time(); lv = s.sub.render_levels; s.sub.render_levels = 1
        srgb8 = lambda a: (np.clip(np.where(a <= .0031308, a * 12.92, 1.055 * np.maximum(a, 1e-9) ** (1 / 2.4) - .055), 0, 1) * 255 + .5).astype('uint8')
        A = _bake(s.b, m, lambda nt, N, L: _sock(nt, bk['col']), px); cv2.imwrite(F['col'], srgb8(A)[::-1, :, ::-1])
        def three(nt, N, L): c = N('ShaderNodeCombineColor'); [L(_sock(nt, bk[k]), c.inputs[i]) for i, k in enumerate(('ro', 'coat', 'ao'))]; return c.outputs[0]
        A = _bake(s.b, m, three, px, 6); cv2.imwrite(F['ro'], (np.clip(A, 0, 1) * 255 + .5).astype('uint8')[::-1, :, ::-1])
        A = _bake(s.b, m, lambda nt, N, L: math_(N, L, 'DIVIDE', math_(N, L, 'SUBTRACT', _sock(nt, bk['h']), H0), HS_), px); cv2.imwrite(F['h'], (np.clip(A[..., 0], 0, 1) * 65535 + .5).astype('uint16')[::-1]); s.sub.render_levels = lv; print('skin stored as pictures, %.0f s' % (_t.time() - t0))
    return F
def skin_quick(s, who, px=4096):
    F = skinmaps(s, who, px); m = s.skinmat; bk = dict(m['bk']); nt, N, L = nodes(m); T = {}
    for k in ('col', 'ro', 'h'): t = N('ShaderNodeTexImage'); t.image = img(F[k], k != 'col'); t.interpolation = 'Cubic' if k == 'h' else 'Linear'; T[k] = t
    sp = N('ShaderNodeSeparateColor'); L(T['ro'].outputs[0], sp.inputs[0]); hh = math_(N, L, 'MULTIPLY_ADD', T['h'].outputs[0], HS_, H0); new = dict(col=T['col'].outputs[0], h=hh, ro=sp.outputs[0], coat=sp.outputs[1], ao=sp.outputs[2])
    for k, v in new.items():
        for l in list(_sock(nt, bk[k]).links): L(v, l.to_socket)
def hollows(s, objs, dist=.006, rays=10, seed=4):   # how open each point of the metal is (1 = free, 0 = deep in a corner), measured once on the resting figure
    V = []; F = []; n = 0
    for o in s.parts:
        if o.type != 'MESH' or o.hide_render or o.name in LENS: continue
        v = np.empty(len(o.data.vertices) * 3, 'f'); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); V.append(v); F += [[i + n for i in p.vertices] for p in o.data.polygons]; n += len(v)
    tr = BVHTree.FromPolygons(np.concatenate(V).tolist(), F); rg = np.random.default_rng(seed); D = rg.normal(0, 1, (64, 3)); D /= np.linalg.norm(D, axis=1)[:, None]; D = [Vector(d) for d in D]
    for o in objs:
        a = o.data.attributes.get('open') or o.data.attributes.new('open', 'FLOAT', 'POINT'); out = []
        for i, v in enumerate(o.data.vertices):
            nn = v.normal; p = v.co + nn * .00025; h = 0
            for j in range(rays):
                d = nn * 1.02 + D[(i * 7 + j * 13) % 64]; h += tr.ray_cast(p, d.normalized(), dist)[0] is not None
            out.append(1 - h / rays)
        a.data.foreach_set('value', out)
def quick(s, who, px=4096):
    t0 = _t.time(); skin_quick(s, who, px); t1 = _t.time(); G_ = [o for o in s.parts if o.type == 'MESH' and not o.hide_render and any(m and m.name.split('.')[0] in ('gold', 'gold2', 'gold_eng', 'gold2_eng') for m in o.data.materials)]
    [rest_attr(o) for o in G_]; hollows(s, G_); t2 = _t.time()
    for m in bpy.data.materials:
        if not m.node_tree: continue
        n0 = m.name.split('.')[0]; nt, N, L = nodes(m)
        if n0 in ('gold', 'gold2', 'gold_eng', 'gold2_eng'):
            at = N('ShaderNodeAttribute'); at.attribute_name = 'open'; rp = N('ShaderNodeAttribute'); rp.attribute_name = 'rp'
            for n in list(nt.nodes):
                if n.type == 'AMBIENT_OCCLUSION': [L(at.outputs['Fac'], l.to_socket) for l in list(n.outputs['AO'].links)]
                if n.type == 'TEX_COORD': [L(rp.outputs['Vector'], l.to_socket) for l in list(n.outputs['Object'].links)]   # the pattern stays on the metal when it moves
                if n.type == 'TEX_VORONOI': n.feature = 'F1'
                if n.type == 'TEX_NOISE': n.inputs['Detail'].default_value = min(1, n.inputs['Detail'].default_value)
        elif n0 != 'realskin':
            for n in nt.nodes:
                if n.type == 'TEX_NOISE': n.inputs['Detail'].default_value = min(2, n.inputs['Detail'].default_value)
    print('quick: skin %.0f s, metal %.0f s' % (t1 - t0, t2 - t1), flush=True)
