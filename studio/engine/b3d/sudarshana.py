"""Things of M24 (Dec 26 2026): Shri Krishna's discus, a strip of a sari that winds round a finger, a ball of light. Used on the people (film module's moment()) and in the places (props_of).
Everything is built once and only moved afterwards."""
import bpy, math
import numpy as np
from mathutils import Vector, Matrix
from bow3 import _new, _rings
def chakra(gold, dark, R=.105, n=24):   # lies in the xy plane, turns about z: hub, eight spokes, two rims, curved blades
    had = set(bpy.data.objects); K = 72; a = np.arange(K) / K * math.tau
    def ring(r0, r1, h, m): pr = [(r0, -h), (r1, -h), (r1, h), (r0, h), (r0, -h)]; return _new('chakra', [(r * math.cos(t), r * math.sin(t), z) for r, z in pr for t in a], _rings(5, K), m)
    ring(R * .78, R, .0050, gold); ring(R * .84, R * .94, .0064, dark); ring(R * .12, R * .26, .0075, gold); ring(R * .50, R * .54, .0040, gold)
    for i in range(8):
        t = i / 8 * math.tau; c, s = math.cos(t), math.sin(t); P = [(R * .25, .0075), (R * .50, .0045), (R * .80, .0085)]; V = [(r * c - e * w * s, r * s + e * w * c, z) for r, w in P for e, z in ((-1, 0), (0, .0045), (1, 0), (0, -.0045))]; _new('chakra', V, _rings(3, 4), gold, False)
    for i in range(n): t = i / n * math.tau; d = math.tau / n; p = lambda r, q, z: (r * math.cos(t + q * d), r * math.sin(t + q * d), z); _new('chakra', [p(R * .985, 0, .002), p(R * .985, .92, .002), p(R * 1.22, 1.05, 0), p(R * .985, 0, -.002), p(R * .985, .92, -.002)], [[0, 1, 2], [4, 3, 2], [0, 2, 3], [1, 4, 2]], gold, False)
    return [o for o in bpy.data.objects if o not in had]
def halo(name, col, strength, inner=.10, soft=2.2, rays=0, add=False):   # add: light is added to what lies behind (a glow over a wall); without it the card covers the wall and turns milky at its edge
      # a soft round light: a card that always faces the camera, bright in the middle, clear at the edge
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new; tc = N('ShaderNodeTexCoord'); le = N('ShaderNodeVectorMath'); le.operation = 'LENGTH'; L(tc.outputs['Object'], le.inputs[0]); r = N('ShaderNodeMapRange'); r.inputs['From Min'].default_value = inner; r.inputs['From Max'].default_value = 1; r.inputs['To Min'].default_value = 1; r.inputs['To Max'].default_value = 0; 
    if not rays: L(le.outputs['Value'], r.inputs[0])
    else:   # sun rays: the distance is longer or shorter round the circle
        def ma(op, *v):
            n = N('ShaderNodeMath'); n.operation = op
            for i, x in enumerate(v): (L(x, n.inputs[i]) if hasattr(x, 'links') else setattr(n.inputs[i], 'default_value', x))
            return n.outputs[0]
        xy = N('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'], xy.inputs[0]); an = ma('ARCTAN2', xy.outputs[1], xy.outputs[0]); w = ma('ADD', ma('MULTIPLY', ma('SINE', ma('MULTIPLY', an, 14.0)), .16 * rays), ma('MULTIPLY', ma('SINE', ma('ADD', ma('MULTIPLY', an, 9.0), 1.3)), .12 * rays)); L(ma('MULTIPLY', le.outputs['Value'], ma('ADD', w, 1.0 + .28 * rays)), r.inputs[0])
    p = N('ShaderNodeMath'); p.operation = 'POWER'; p.inputs[1].default_value = soft; L(r.outputs[0], p.inputs[0]); e = N('ShaderNodeEmission'); from base import srgb; e.inputs[0].default_value = (*srgb(col)[:3], 1); e.inputs[1].default_value = strength; x = N('ShaderNodeMixShader'); L(p.outputs[0], x.inputs[0]); L(N('ShaderNodeBsdfTransparent').outputs[0], x.inputs[1]); L(e.outputs[0], x.inputs[2]); 
    if add: x = N('ShaderNodeAddShader'); q = N('ShaderNodeMath'); q.operation = 'MULTIPLY'; q.inputs[1].default_value = strength; L(p.outputs[0], q.inputs[0]); L(q.outputs[0], e.inputs[1]); L(N('ShaderNodeBsdfTransparent').outputs[0], x.inputs[0]); L(e.outputs[0], x.inputs[1])
    L(x.outputs[0], N('ShaderNodeOutputMaterial').inputs[0])
    o = _new(name, [(-1, -1, 0), (1, -1, 0), (1, 1, 0), (-1, 1, 0)], [[0, 1, 2, 3]], m, False); o.visible_shadow = False; o.visible_diffuse = False; o.visible_glossy = False; return o
def face_camera(o, at, size): c = bpy.context.scene.camera; o.matrix_world = Matrix.Translation(Vector(at)) @ (c.matrix_world if c.parent or c.constraints else c.matrix_basis).to_3x3().normalized().to_4x4() @ Matrix.Scale(max(size, 1e-4), 4)
class Strip:
    """a strip of sari silk. pose(base, tip, r, wound, far, t): it lies in `wound` (0-1) of its turns round the finger from base to tip (radius r); the rest runs away to `far`, or, when far is None, both ends hang and blow"""
    def __init__(S, silk, gold, turns=2.4, width=.024, n=260):
        S.n, S.w, S.turns = n, width, turns; q = 7; S.q = q; S.o = _new('strip', np.zeros((n * q, 3)), [[i * q + j, i * q + j + 1, (i + 1) * q + j + 1, (i + 1) * q + j] for i in range(n - 1) for j in range(q - 1)], silk); S.o.data.materials.append(gold)
        for k, p in enumerate(S.o.data.polygons): p.material_index = 1 if k % (q - 1) in (0, q - 2) else 0
        m = S.o.modifiers.new('thick', 'SOLIDIFY'); m.thickness = .0012; m.offset = 0
    def show(S, on): S.o.hide_render = not on
    def pose(S, base, tip, r, wound, far=None, t=0.0, off=(0, 0, 0), wind=(1, .2, -.35), tail=.20, k=1.0):
        b, e = Vector(base), Vector(tip); ax = (e - b).normalized(); x = ax.cross(Vector((0, 1, 0))).normalized(); y = ax.cross(x); mid = b.lerp(e, .5); n = S.n; C = np.zeros((n, 3)); W = np.zeros((n, 3)); T0 = S.turns * math.tau; off = Vector(off); wd = Vector(wind).normalized(); hel = lambda a: mid + (x * math.cos(a) + y * math.sin(a)) * (r + .0012 * a / math.tau) + ax * (S.w * .30 * (a / T0 - .5))
        K_ = k; A = .16; B_ = .52   # first tail, the turns, second tail
        for i in range(n):
            u = i / (n - 1)
            if u < A:
                k = (A - u) / A; p0 = hel(0); d = (wd * .55 - ax * .25 + Vector((0, 0, -.5))).normalized(); p = p0 + d * tail * .8 * k + ax.cross(d) * .018 * k * math.sin(5 * k - 5.2 * t); wdt = ax.lerp(d.cross(Vector((0, 1, 0))).normalized(), min(1, k * 1.4))
            elif u < B_ or far is not None:
                a = (u - A) / (B_ - A) * T0; am = wound * T0
                if a <= am: p = hel(a); wdt = ax
                else:   # not yet wound: straight on to where it comes from
                    p0 = hel(am); k = (u - A - (B_ - A) * wound) / (1 - A - (B_ - A) * wound); f = Vector(far); d = f - p0; p = p0 + d * k + Vector((0, 0, -.10 * d.length * 4 * k * (1 - k) * .5)) + ax * .012 * math.sin(9 * k - 6 * t) * min(1, k * 4); wdt = (ax + y * .35 * math.sin(4 * k - 3 * t) * min(1, k * 3))
            else:
                k = (u - B_) / (1 - B_); p0 = hel(T0); d = (wd + Vector((0, 0, -.35))).normalized(); p = p0 + d * tail * 1.5 * k + Vector((0, 0, -.05 * k * k)) + ax.cross(d).normalized() * .030 * k * math.sin(6.5 * k - 5.6 * t) + ax * .014 * k * math.sin(4 * k - 4.1 * t + 1); wdt = ax.lerp((ax + y * .5 * math.sin(5 * k - 4 * t)).normalized(), min(1, k * 2))
            C[i] = p + off; wdt = Vector(wdt).normalized(); g = 1.0 if A <= u < B_ else 1 + min(1.6, 2.2 * (abs(u - (A if u < A else B_)) / .16)) if far is None or u < A else 1 + 1.8 * min(1, abs(u - B_) * 3); W[i] = np.array(wdt) * S.w * .5 * (g if A <= u < B_ else 1 + (g - 1) * K_ * 1.3)
        j = np.linspace(-1, 1, S.q); X = C[:, None] + W[:, None] * j[None, :, None]; S.o.data.vertices.foreach_set('co', X.ravel()); S.o.data.update(); S.o.matrix_world = Matrix.Identity(4)
