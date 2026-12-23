"""Costume pieces fitted to a 3D body by measuring its surface. Front = -y, up = z, metres. All pieces follow the rig (weights)."""
from base import *
import numpy as np
from mathutils.bvhtree import BVHTree
import random

class Body:
    def __init__(s, macro, targets=(), skin='young_caucasian_male2', tone='#c08a5e', keep=0.55, eyes='#4a2814', brow='eyebrow006', hair=None, haircol='#0c0809', stubble=0.0):
        s.b = b = HS.create_human(macro_detail_dict=macro)
        for f, w in targets: target(b, f, w)
        TS.bake_targets(b) if False else None
        bpy.context.view_layer.update(); s.rig = HS.add_builtin_rig(b, 'default'); b.modifiers['Hide helpers'].show_viewport = True
        s.co = s._coords(); s.gi = {g.name: g.index for g in b.vertex_groups}
        s.W = [{g.group: g.weight for g in v.groups} for v in b.data.vertices]; s.bones = {b.vertex_groups[x.name].index: x.name for x in s.rig.data.bones if x.name in s.gi}
        body = s.gi['body']; s.isb = [body in w for w in s.W]; s.tree = s.bvh(lambda i: s.isb[i]); s.bidx = [i for i in range(len(s.co)) if s.isb[i]]
        from mathutils.kdtree import KDTree
        s.kd = KDTree(len(s.bidx)); [s.kd.insert(s.co[i], i) for i in s.bidx]; s.kd.balance()
        s._skin(skin, tone, keep, stubble); s.sub = b.modifiers.new('sub', 'SUBSURF'); s.sub.levels = 1; s.sub.render_levels = 1; s.parts = []
        for k, n in (('eyes', 'high-poly'), ('eyebrows', brow), ('eyelashes', 'eyelashes01')) + ((('hair', hair),) if hair else ()):
            o = HS.add_mhclo_asset(asset(k, n), b, asset_type=k.capitalize(), subdiv_levels=0) or [x for x in bpy.data.objects if x.name.endswith(n)][-1]; setattr(s, k, o)
            if k in ('eyebrows', 'eyelashes', 'hair'): s._tint(o, haircol)
            if k == 'eyes': s._eye(o, eyes)
    def _coords(s):
        b = s.b; n = len(b.data.vertices); me = b.data; k = me.shape_keys
        if not k: return [v.co.copy() for v in me.vertices]
        base = np.zeros(n * 3, 'f'); k.key_blocks[0].data.foreach_get('co', base); out = base.copy(); a = np.zeros(n * 3, 'f')
        for q in k.key_blocks[1:]:
            if q.value: q.data.foreach_get('co', a); out += (a - base) * q.value
        return [Vector(v) for v in out.reshape(-1, 3)]
    def bvh(s, f): return BVHTree.FromPolygons(s.co, [p.vertices[:] for p in s.b.data.polygons if all(f(i) for i in p.vertices)])
    def j(s, n): i = s.gi['joint-' + n]; p = [s.co[k] for k, w in enumerate(s.W) if i in w]; return sum(p, Vector()) / len(p)
    def group(s, n): i = s.gi[n]; return [s.co[k] for k, w in enumerate(s.W) if i in w]
    def _skin(s, skin, tone, keep, stubble):   # a smooth, painted-looking skin: our tone, with the texture's lips, blush and shading kept at `keep`
        img = [f for f in glob.glob(os.path.join(DATA, 'skins', skin, '*.png')) if 'diff' in f.lower() or 'skin' in f.lower()] or glob.glob(os.path.join(DATA, 'skins', skin, '*.*g')); im = bpy.data.images.load(img[0]); im.scale(1024, 1024)
        px = np.array(im.pixels[:]).reshape(-1, 4)[:, :3]; lin = np.where(px <= 0.04045, px / 12.92, ((px + 0.055) / 1.055) ** 2.4); mean = np.median(lin[px.sum(1) > 0.6], 0)
        m = mat('skin', tone, 0.46); nt = m.node_tree; p = nt.nodes['Principled BSDF']; N = nt.nodes.new; L = nt.links.new
        t = N('ShaderNodeTexImage'); t.image = im; d = N('ShaderNodeVectorMath'); d.operation = 'DIVIDE'; d.inputs[1].default_value = mean; L(t.outputs[0], d.inputs[0])
        g = N('ShaderNodeVectorMath'); g.operation = 'POWER' if 'POWER' in [e.identifier for e in g.bl_rna.properties['operation'].enum_items] else 'MULTIPLY'; g.inputs[1].default_value = (keep,) * 3; L(d.outputs[0], g.inputs[0])
        c = N('ShaderNodeVectorMath'); c.operation = 'MULTIPLY'; c.inputs[1].default_value = srgb(tone); L(g.outputs[0], c.inputs[0]); at = N('ShaderNodeAttribute'); at.attribute_name = 'stub'; mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'; L(at.outputs['Fac'], mx.inputs[0]); L(c.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (*srgb('#2a1c18'), 1); L(mx.outputs[2], p.inputs['Base Color'])
        p.inputs['Subsurface Weight'].default_value = 0.12; p.inputs['Subsurface Radius'].default_value = (0.02, 0.008, 0.005); p.inputs['Specular IOR Level'].default_value = 0.35
        me = s.b.data; a = me.attributes.new('stub', 'FLOAT', 'POINT'); lips = s.gi['lips']; ez = s.j('l-eye').z; ch = s.j('jaw').z; lc = sum((q for q in s.group('lips')), Vector()) / len(s.group('lips'))
        for i, q in enumerate(s.co):
            v = 0
            if stubble and s.isb[i] and q.z < ez and lips not in s.W[i]:
                h = (q.z - ch) / (ez - ch); ax = abs(q.x); jaw = np.clip((0.44 + ax * 5 * (ax > 0.045) * 0.4 - h) / 0.16, 0, 1) * np.clip((q.z - ch + 0.03) / 0.025, 0, 1) * np.clip((-q.y - 0.045) / 0.02, 0, 1); lipd = np.clip(((q - lc).length - 0.02) / 0.012, 0, 1); v = stubble * jaw * max(0.25, lipd)
            a.data[i].value = float(v)
        me.materials.clear(); me.materials.append(m); s.skinmat = m
    def _tint(s, o, col):
        for m in o.data.materials:
            nt = m.node_tree; p = [n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'][0]; i = p.inputs['Base Color']; [nt.links.remove(l) for l in list(i.links)]; i.default_value = (*srgb(col), 1); p.inputs['Roughness'].default_value = 0.55; p.inputs['Specular IOR Level'].default_value = 0.22; o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons))
    def _eye(s, o, col):   # clean drawn eyes: white, coloured iris with a dark ring, pupil, by angle from the gaze axis
        me = o.data; vs = [v.co.copy() for v in me.vertices]; m = bpy.data.materials.new('eye'); m.use_nodes = True; nt = m.node_tree; p = nt.nodes['Principled BSDF']; a = me.color_attributes.new('ec', 'FLOAT_COLOR', 'CORNER')
        s.eyec = {}
        for sd in (-1, 1): q = [v for v in vs if v.x * sd > 0]; lo = Vector([min(v[i] for v in q) for i in range(3)]); hi = Vector([max(v[i] for v in q) for i in range(3)]); s.eyec[sd] = (lo + hi) / 2; s.eyer = (hi.z - lo.z) / 2
        N = nt.nodes.new; L = nt.links.new; tc = N('ShaderNodeAttribute'); tc.attribute_name = 'er'; r = N('ShaderNodeValToRGB'); e = r.color_ramp.elements; ir = srgb(col); lt = tuple(min(1, c * 2.6 + 0.02) for c in ir)
        e[0].position = 0; e[0].color = (0.002, 0.002, 0.002, 1); e[1].position = 0.6; e[1].color = (0.86, 0.80, 0.74, 1)
        for pos, c in ((0.17, (0.002, 0.002, 0.002)), (0.2, lt), (0.36, ir), (0.42, (0.01, 0.005, 0.004)), (0.46, (0.01, 0.005, 0.004)), (0.5, (0.86, 0.80, 0.74))): q = e.new(pos); q.color = (*c, 1)
        L(tc.outputs['Fac'], r.inputs[0]); L(r.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = 0.12; L(r.outputs[0], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = 0.32   # eyes always read, even in shade
        at = me.attributes.new('er', 'FLOAT', 'POINT')
        for i, v in enumerate(vs): c = s.eyec[1 if v.x > 0 else -1]; at.data[i].value = math.hypot(v.x - c.x, v.z - c.z) / s.eyer if v.y < c.y else 1
        me.color_attributes.remove(a); me.materials.clear(); me.materials.append(m)
    # ---- surface tools ----
    def cast(s, o, d, off=0.0, dist=2.0, tree=None):
        h = (tree or s.tree).ray_cast(Vector(o), Vector(d).normalized(), dist)
        return (h[0] + h[1] * off, h[1]) if h[0] is not None else (None, None)
    def add(s, name, verts, faces, m, bone=None, smooth=True, solid=0, sub=0, weights=None, cols=None):
        """bone: name = rigid; 'near' = each vertex takes the body's nearest weights; 'one' = the whole piece takes the weights at its middle"""
        me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in verts], [], faces); me.update(); o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); me.materials.append(m)
        if smooth: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
        if cols is not None: a = me.color_attributes.new('col', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', [c for q in cols for c in (*q, 1)])
        if bone in ('near', 'one'):
            mid = sum((Vector(v) for v in verts), Vector()) / len(verts); g = {}; one = s.kd.find(mid)[1]
            for i, v in enumerate(verts):
                for k, w in (s.W[one] if bone == 'one' else s.blend(v)).items():
                    if k in s.bones and w > 0.01: g.setdefault(s.bones[k], []).append((i, w))
            for n, l in g.items(): vg = o.vertex_groups.new(name=n); [vg.add([i], w, 'REPLACE') for i, w in l]
        elif bone: o.vertex_groups.new(name=bone).add(list(range(len(verts))), 1, 'REPLACE')
        return s.fin(o, solid, sub)
    def blend(s, v, n=10):   # weights of the skin round a point, mixed by distance: beads and edges bend in one smooth line instead of jumping from one skin point to the next
        q = s.kd.find_n(Vector(v), n); far = q[-1][2] + 1e-6; out = {}; t = 0
        for _, i, d in q:
            f = (1 - d / far) ** 2 + 1e-4; t += f
            for k, w in s.W[i].items(): out[k] = out.get(k, 0) + w * f
        return {k: w / t for k, w in out.items()}
    def fin(s, o, solid=0, sub=0):
        if bpy.app.version: a = o.modifiers.new('arm', 'ARMATURE'); a.object = s.rig
        if solid: q = o.modifiers.new('sol', 'SOLIDIFY'); q.thickness = solid; q.offset = 1
        if sub: q = o.modifiers.new('sub', 'SUBSURF'); q.levels = sub; q.render_levels = sub
        o.parent = s.rig; s.parts.append(o); return o
    def take(s, name, keep, m, off=0.01, solid=0.004, sub=1, shape=None, smooth=3):
        """a piece of clothing cut from the body's own surface (keep(i, co) picks vertices), pushed out by off; keeps the rig weights"""
        fs = [p.vertices[:] for p in s.b.data.polygons if all(keep(i, s.co[i]) for i in p.vertices)]; idx = sorted({i for f in fs for i in f}); mp = {i: k for k, i in enumerate(idx)}; vs = [s.co[i].copy() for i in idx]; F = [[mp[i] for i in f] for f in fs]
        me = bpy.data.meshes.new('t'); me.from_pydata(vs, [], F); me.update(); nb = [set() for _ in vs]
        for f in F:
            for a, b in zip(f, f[1:] + f[:1]): nb[a].add(b); nb[b].add(a)
        ns = [v.normal.copy() for v in me.vertices]; P = [v + n * off for v, n in zip(vs, ns)]
        ec = {}
        for f in F:
            for a, b in zip(f, f[1:] + f[:1]): ec[tuple(sorted((a, b)))] = ec.get(tuple(sorted((a, b))), 0) + 1
        bn = {}
        for (a, b), c in ec.items():
            if c == 1: bn.setdefault(a, set()).add(b); bn.setdefault(b, set()).add(a)
        for _ in range(smooth * 3): P = [p.lerp(sum((P[k] for k in bn[i]), Vector()) / len(bn[i]), 0.5) if i in bn else p for i, p in enumerate(P)]   # edges are smoothed along themselves
        for _ in range(smooth): P = [p if i in bn else p.lerp(sum((P[k] for k in nb[i]), Vector()) / len(nb[i]), 0.5) for i, p in enumerate(P)]
        s.edges = []; seen = set()   # the open edges as ordered loops (for trims)
        for st in bn:
            if st in seen: continue
            L = [st]; seen.add(st)
            while True:
                nx = [k for k in bn[L[-1]] if k not in seen]
                if not nx: break
                L.append(nx[0]); seen.add(nx[0])
            s.edges.append([P[i] for i in L])
        if shape: P = [shape(p) for p in P]
        o = s.add(name, P, F, m); [o.modifiers.remove(q) for q in list(o.modifiers)]; g = {}
        for k, i in enumerate(idx):
            for q, w in s.W[i].items():
                if q in s.bones: g.setdefault(s.bones[q], []).append((k, w))
        for n, l in g.items(): vg = o.vertex_groups.new(name=n); [vg.add([k], w, 'REPLACE') for k, w in l]
        s.parts.pop(); return s.fin(o, solid, sub)
    def ring(s, name, c, ax, w, m, off=0.004, prof=None, bone='one', n=56, up=None, tree=None, dist=0.4):
        """a band round a limb, the waist or the head: rays from the axis find the surface; prof = [(along -0.5..0.5, lift)]"""
        ax = Vector(ax).normalized(); a = ax.orthogonal().normalized(); b_ = ax.cross(a); prof = prof or [(-0.5, 0), (-0.42, 0.003), (0.42, 0.003), (0.5, 0)]; V = []; F = []; R = []
        for i in range(n):
            t = i / n * math.tau; d = a * math.cos(t) + b_ * math.sin(t); h = [(Vector(c) + ax * (w * k)) + d * dist for k in (-0.3, 0, 0.3)]; r = [((s.cast(q, -d, tree=tree)[0] or Vector(c) + d * 0.05) - (Vector(c))).dot(d) for q in h]; R.append(max(r))
        for _ in range(4): R = [(R[i - 1] + R[i] * 2 + R[(i + 1) % n]) / 4 for i in range(n)]
        for i in range(n):
            t = i / n * math.tau; d = a * math.cos(t) + b_ * math.sin(t); V += [Vector(c) + ax * (w * k) + d * (R[i] + off + l) for k, l in prof]
        q = len(prof); F = [[i * q + k, i * q + k + 1, ((i + 1) % n) * q + k + 1, ((i + 1) % n) * q + k] for i in range(n) for k in range(q - 1)]
        return s.add(name, V, F, m, bone)
    def balls(s, name, pts, r, m, bone='one', sc=(1, 1, 1), seg=10):
        V = []; F = []
        for p in pts:
            q = len(V); R = r if not isinstance(p, tuple) else p[1]; p = p if not isinstance(p, tuple) else p[0]
            for i in range(seg // 2 + 1):
                for k in range(seg): a, b = i / (seg // 2) * math.pi, k / seg * math.tau; V.append(Vector(p) + Vector((math.sin(a) * math.cos(b) * sc[0], math.sin(a) * math.sin(b) * sc[1], math.cos(a) * sc[2])) * R)
            F += [[q + i * seg + k, q + i * seg + (k + 1) % seg, q + (i + 1) * seg + (k + 1) % seg, q + (i + 1) * seg + k] for i in range(seg // 2) for k in range(seg)]
        return s.add(name, V, F, m, bone)
    def sun(s, name, p, nrm, r, m, gem, bone, rays=12, up=(0, 0, 1)):
        n = Vector(nrm).normalized(); a = Vector(up).cross(n).normalized(); b_ = n.cross(a); P = lambda x, y, z: Vector(p) + a * x + b_ * y + n * z; V = []; F = []
        prof = [(0, 0.35), (0.3, 0.33), (0.42, 0.2), (0.5, 0.26), (0.6, 0.26), (0.66, 0.1), (0.66, -0.05)]; k = 36
        for rr, z in prof:
            for i in range(k): V.append(P(math.cos(i / k * math.tau) * rr * r, math.sin(i / k * math.tau) * rr * r, z * r * 0.6))
        F = [[j * k + i, j * k + (i + 1) % k, (j + 1) * k + (i + 1) % k, (j + 1) * k + i] for j in range(len(prof) - 1) for i in range(k)]
        for i in range(rays):
            t = i / rays * math.tau; L = 1.0 if i % 2 == 0 else 0.86; q = len(V); d = 0.16; V += [P(math.cos(t - d) * 0.62 * r, math.sin(t - d) * 0.62 * r, 0), P(math.cos(t + d) * 0.62 * r, math.sin(t + d) * 0.62 * r, 0), P(math.cos(t) * L * r, math.sin(t) * L * r, 0), P(math.cos(t) * 0.66 * r, math.sin(t) * 0.66 * r, 0.12 * r)]; F += [[q, q + 2, q + 3], [q + 2, q + 1, q + 3], [q, q + 1, q + 2]]
        o = s.add(name, V, F, m, bone); s.balls(name + 'g', [P(0, 0, 0.18 * r)], r * 0.3, gem, bone, seg=18); return o
    def trim(s, name, loop, r, m, step=0.006, bone='near', closed=True, lift=0.0, seg=8):   # a bead line along an edge
        L = loop + ([loop[0]] if closed else []); out = []; d = 0
        for a, b in zip(L, L[1:]):
            n = (b - a).length
            while d < n: out.append(a.lerp(b, d / n)); d += step
            d -= n
        c = Vector((0, 0.0, 0)); return s.balls(name, [p + Vector((p.x, p.y + 0.02, 0)).normalized() * lift for p in out], r, m, bone, seg=seg)
    def grid(s, name, f, nu, nv, m, bone='near', solid=0.002, sub=1, col=None):
        V = [f(i / nu, k / nv) for k in range(nv + 1) for i in range(nu + 1)]; F = [[k * (nu + 1) + i, k * (nu + 1) + i + 1, (k + 1) * (nu + 1) + i + 1, (k + 1) * (nu + 1) + i] for k in range(nv) for i in range(nu)]
        return s.add(name, V, F, m, bone, solid=solid, sub=sub, cols=[col(i / nu, k / nv) for k in range(nv + 1) for i in range(nu + 1)] if col else None)
    def strands(s, name, paths, r, m, bone='head'):
        V = []; F = []; k = 5
        for P in paths:
            q = len(V); n = len(P)
            for i, p in enumerate(P):
                d = (P[min(n - 1, i + 1)] - P[max(0, i - 1)]).normalized(); a = d.orthogonal().normalized(); b_ = d.cross(a); w = r * (0.35 + 1.0 * math.sin(math.pi * min(1, 0.15 + i / (n - 1) * 0.85)))
                V += [p + (a * math.cos(t / k * math.tau) + b_ * math.sin(t / k * math.tau)) * w for t in range(k)]
            F += [[q + i * k + t, q + i * k + (t + 1) % k, q + (i + 1) * k + (t + 1) % k, q + (i + 1) * k + t] for i in range(n - 1) for t in range(k)]
        return s.add(name, V, F, m, bone)
    # ---- posing ----
    def aim(s, bone, d, roll=0.0):
        """turn a bone so it points along d (world), children follow"""
        pb = s.rig.pose.bones[bone]; bpy.context.view_layer.update(); M = pb.matrix.copy(); cur = (pb.tail - pb.head).normalized(); q = cur.rotation_difference(Vector(d).normalized()); R = Matrix.Rotation(roll, 4, Vector(d).normalized()) @ q.to_matrix().to_4x4(); h = pb.head.copy()
        pb.matrix = Matrix.Translation(h) @ R @ Matrix.Translation(-h) @ M; bpy.context.view_layer.update()
    def turn(s, bone, rx=0, ry=0, rz=0):   # degrees, world axes: rx nod, ry tilt, rz turn
        pb = s.rig.pose.bones[bone]; bpy.context.view_layer.update(); h = pb.head.copy(); pb.matrix = Matrix.Translation(h) @ Euler([math.radians(a) for a in (rx, ry, rz)]).to_matrix().to_4x4() @ Matrix.Translation(-h) @ pb.matrix; bpy.context.view_layer.update()

def cloth(name, rough=0.6, sheen=0.35):   # colour comes from the piece itself (vertex colours)
    m = mat(name, '#ffffff', rough); nt = m.node_tree; a = nt.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'col'; nt.links.new(a.outputs[0], nt.nodes['Principled BSDF'].inputs['Base Color']); nt.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value = sheen; return m

def follow(s, o, names, k=4):   # small face pieces (lashes, moustache, brows) move with the skin under them
    kb = s.b.data.shape_keys.key_blocks; n = len(s.b.data.vertices); base = np.zeros(n * 3, 'f'); kb[0].data.foreach_get('co', base); near = [s.kd.find_n(v.co, k) for v in o.data.vertices]; idx = np.array([[q[1] for q in r] for r in near]); w = np.array([[1 / (q[2] + 1e-4) for q in r] for r in near]); w /= w.sum(1, keepdims=True); co = np.array([v.co[:] for v in o.data.vertices])
    if not o.data.shape_keys: o.shape_key_add(name='Basis')
    for nm in names:
        a = np.zeros(n * 3, 'f'); kb[nm].data.foreach_get('co', a); d = (a - base).reshape(-1, 3); q = o.shape_key_add(name=nm); q.data.foreach_set('co', (co + (d[idx] * w[..., None]).sum(1)).astype('f').ravel()); q.value = 0
def face(s, objs, names=('eyeBlinkLeft', 'eyeBlinkRight', 'jawOpen', 'mouthSmileLeft', 'mouthSmileRight', 'mouthPucker', 'mouthFunnel', 'browInnerUp', 'browDownLeft', 'browDownRight', 'browOuterUpLeft', 'browOuterUpRight', 'eyeSquintLeft', 'eyeSquintRight', 'cheekSquintLeft', 'cheekSquintRight', 'mouthFrownLeft', 'mouthFrownRight')):
    for n in names: TS.load_target(s.b, os.path.join(DATA, 'targets/faceunits', n + '.target'), weight=0.0, name=n)
    s.b.data.shape_keys.key_blocks.update() if hasattr(s.b.data.shape_keys.key_blocks, 'update') else None; s.faceobjs = [s.b] + list(objs); [follow(s, o, names) for o in objs]
def expr(s, frame=None, **k):   # expr(s, jawOpen=.3, eyeBlink=1): names without Left/Right set both sides
    for o in s.faceobjs:
        kb = o.data.shape_keys.key_blocks
        for n, v in k.items():
            for m in ([n] if n in kb else [n + 'Left', n + 'Right']):
                if m not in kb: continue   # a piece that this movement does not touch (brows while he speaks)
                kb[m].value = v
                if frame is not None: kb[m].keyframe_insert('value', frame=frame)
        for S_ in ('Left', 'Right'):   # half-way down the lid bows out over the eyeball (sculpt3.lids)
            if 'lidArc' + S_ in kb: v = min(1, max(0, kb['eyeBlink' + S_].value)); kb['lidArc' + S_].value = 4 * v * (1 - v)
