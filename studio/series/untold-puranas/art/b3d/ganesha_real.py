"""Ganesh ji, realistic 3D (P05, Jan 2 2027), after the owner's approved 2D look ganesha_a: young, vermilion, elephant head with one tusk, gold crown, yellow dhoti, red sash, white thread, full belly.
python3 ganesha_real.py face|half|full|side out.png height samples"""
import sys, os, math; ARGV = sys.argv[:]; sys.argv = sys.argv[:1]
from real import *
from look3 import *
from props3 import *
import elephant3, eye3; from elephant3 import *
M_ = dict(gender=1.0, age=.20, muscle=.30, weight=.95, proportions=.6, height=.45, cupsize=.5, firmness=.6, race=dict(asian=0.0, caucasian=.9, african=.1))
T_ = [('stomach/stomach-pregnant-incr', 1.0), ('torso/measure-waist-circ-incr', .5), ('torso/torso-scale-depth-incr', .4), ('torso/torso-vshape-decr', .25), ('stomach/stomach-tone-decr', .6), ('neck/neck-scale-vert-decr', .8), ('LR:arms/{}-upperarm-fat-incr', .35), ('torso/measure-shoulder-dist-incr', .3)]
TONE, DEEP, PINK = '#cf9a78', '#94593d', '#f0bfa8'   # a human, warm Indian skin, head and body alike (owner, Jan 2 2027; the first version was vermilion)
def mukut(s):   # a tall tiered crown, made for the two domes of his skull
    K = kit(s); C, h = s.C, s.hs; prof = [(.1300, -.006), (.1335, -.002), (.1335, .004), (.1305, .007), (.1315, .020), (.1310, .034), (.1345, .038), (.1345, .044), (.1300, .048), (.1285, .060), (.1235, .076), (.1140, .092), (.1000, .107), (.0830, .119), (.0640, .128), (.0460, .134), (.0400, .139), (.0430, .145), (.0400, .151), (.0270, .157), (.0190, .166), (.0215, .172), (.0150, .180), (.0060, .190), (.0005, .196)]   # a small round crown
    n = 128; tilt = Matrix.Rotation(math.radians(7), 3, 'X'); P0 = lambda r, a, z: C + tilt @ (Vector((math.sin(a) * r * 1.115, -.004 - math.cos(a) * r * 1.150, .112 + z)) * h); V = []; 
    for r, z in prof:
        for i in range(n): a = i / n * math.tau; fl = 1 + .018 * math.cos(a * 16) * (z > .05) * (r > .03); V.append(P0(r * fl, a, z))
    F = [[k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i] for k in range(len(prof) - 1) for i in range(n)]; s.add('crown', V, F, K['gold'], 'head', solid=.002)
    for r, z, rr, k in ((.1345, .041, .0034, 84), (.1345, .001, .0030, 92), (.1240, .0765, .0028, 72), (.0835, .1195, .0025, 60), (.0430, .1450, .0026, 34)): s.balls('crownb', [P0(r + rr * .4, i / k * math.tau, z) for i in range(k)], rr * h, K['pearl' if z == .001 else 'gold'], 'head', seg=10)
    for i in range(16):
        a = i / 16 * math.tau; s.balls('crowng', [P0(.1318, a, .0205)], .0066 * h, K['ruby' if i % 2 == 0 else 'green'], 'head', seg=14)
    def plaque(u, v): x = (u - .5) * 2; w = .040 * (1 - v ** 2.2) ** .5 * (1 + .25 * math.sin(v * math.pi)); return P0(.1395 - .020 * v ** 1.6, x * w / .125, .006 + .098 * v)
    s.grid('crownp', plaque, 40, 40, K['gold'], 'head', solid=.003, sub=0); s.sun('crowns', P0(.1400, 0, .052), P0(.2, 0, .050) - P0(.1, 0, .046), .024 * h, K['gold'], K['ruby'], 'head', rays=16); s.balls('crownt', [P0(0, 0, .203)], .0085 * h, K['ruby'], 'head', seg=16); s.balls('crownd', [P0(.1385, 0, -.004)], .0062 * h, K['ruby'], 'head', sc=(1, .8, 1.5), seg=16)
    E = [(q, P0(.1365, q * .0 + i / 24 * math.tau, -.006)) for q in (1,) for i in range(24)]; s.balls('crownh', [p + Vector((0, 0, -.006 * h)) for _, p in E], .0036 * h, K['pearl'], 'head', sc=(1, 1, 1.3), seg=10)
def clean_eyes():   # a child's eye: pure soft white without veins, and a second small light low in the iris
    nt = bpy.data.materials['eyeshell'].node_tree; p = [n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'][0]; i = p.inputs['Base Color']; [nt.links.remove(l) for l in list(i.links)]; i.default_value = (.70, .66, .63, 1); g = nt.nodes['glinte'].inputs[1]; l = g.links[0].from_socket; d = nt.nodes['glint']; N, L = nt.nodes.new, nt.links.new; lp = [n for n in nt.nodes if n.type == 'LIGHT_PATH'][0]
    d2 = N('ShaderNodeVectorMath'); d2.operation = 'DOT_PRODUCT'; L(d.inputs[0].links[0].from_socket, d2.inputs[0]); d2.inputs[1].default_value = Vector((.42, -.82, -.28)).normalized(); m = N('ShaderNodeMapRange'); m.inputs['From Min'].default_value = .990; m.inputs['From Max'].default_value = .994; m.inputs['To Max'].default_value = 1.6; L(d2.outputs['Value'], m.inputs[0]); c = N('ShaderNodeMath'); c.operation = 'MULTIPLY'; L(m.outputs[0], c.inputs[0]); L(lp.outputs['Is Camera Ray'], c.inputs[1]); s_ = N('ShaderNodeMath'); L(l, s_.inputs[0]); L(c.outputs[0], s_.inputs[1]); L(s_.outputs[0], g)
def studs(s):   # a gold flower on each ear and a small chain of pearls over the temple
    K = kit(s); me = s.ehead.data; n = len(me.vertices); co = np.empty(n * 3, 'f'); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); nr = np.empty(n * 3, 'f'); me.vertices.foreach_get('normal', nr); nr = nr.reshape(-1, 3); C = np.array(s.C)
    for q in (-1, 1):
        t_ = C + np.array((q * .205, 0, -.185)) * s.hs; d = np.hypot(co[:, 0] - t_[0], co[:, 2] - t_[2]) + 9 * (nr[:, 1] > -.2); i = int(d.argmin()); p = Vector(co[i]) + Vector(nr[i]) * .004; s.sun('studs', p, nr[i], .030 * s.hs, K['gold'], K['ruby'], 'head', rays=14); s.balls('studp', [p + Vector((0, -.004, -.034 - .011 * k)) for k in range(3)], .0052, K['pearl'], 'head', seg=12)
def janeu(s):   # the white thread: over his left shoulder, across the belly to the right hip
    K = kit(s); sh = s.j('l-shoulder'); z1 = s.j('pelvis').z + .06; A, B = Vector((sh.x * .55, 0, sh.z + .03)), Vector((-sh.x * .80, 0, z1)); c = (A + B) / 2; d = (A - B) / 2; tr = s.bvh(lambda i: s.isb[i] and K['arm'](i) < .25); P = []
    for i in range(160):
        t = i / 160 * math.tau; v = d * math.cos(t) + Vector((0, -1, 0)) * math.sin(t) * .25; dr = v.normalized(); o = c + dr * .8; h, n = s.cast(o, -dr, .004, tree=tr); P.append(h or c + v)
    for _ in range(3): P = [(P[i - 1] + P[i] * 2 + P[(i + 1) % len(P)]) / 4 for i in range(len(P))]
    m = mat('thread', '#efe6d2', .8)
    for k in range(3): tube(s, 'janeu', [p + Vector((0, 0, (k - 1) * .0032)) for p in P + P[:1]], lambda t: .0017, m, 'near', n=8)
def belly(s, out=.110, soft=.020):   # a round, full belly and a soft chest, pushed out on the resting body before anything is dressed
    b = s.b; zc = s.j('spine-3').z; kb = b.shape_key_add(name='belly', from_mix=False); kb.value = 1; base = b.data.shape_keys.key_blocks[0]; ch = s.j('l-shoulder').z - .10; top = s.j('pelvis').z
    for i, p in enumerate(s.co):
        if abs(p.x) > .26 or not (top - .12 < p.z < ch + .14): continue
        arm = s.armw(i)
        if arm > .05: continue
        f = max(0, min(1, (.05 - p.y) / .14)); f = f * f * (3 - 2 * f); w = math.exp(-((p.z - zc) / .105) ** 2 - (p.x / .125) ** 2); wc = math.exp(-((p.z - ch) / .05) ** 2 - ((abs(p.x) - .07) / .05) ** 2); sd = math.exp(-((p.z - zc + .01) / .10) ** 2)
        kb.data[i].co = base.data[i].co + Vector((p.x * .22 * sd, -out * w * f - soft * wc * f, -.018 * w * f))
    s.co = s._coords(); s.tree = s.bvh(lambda i: s.isb[i]); from mathutils.kdtree import KDTree; s.kd = KDTree(len(s.bidx)); [s.kd.insert(s.co[i], i) for i in s.bidx]; s.kd.balance()
def ganesha_real():
    s = Body(M_, T_, tone=TONE, keep=.3, brow='eyebrow006'); [setattr(o, 'hide_render', True) for o in (s.eyes, s.eyebrows, s.eyelashes)]; s.armw = lambda i: sum(w for k, w in s.W[i].items() if s.bones.get(k, '').startswith(('upperarm', 'lowerarm', 'wrist', 'finger', 'metac'))); belly(s)
    e = s.j('l-eye'); nz = s.j('neck').z; sz = s.j('l-shoulder').z; C = Vector((0, e.y + .088, nz + .215)); print('eye', tuple(e), 'neck z', nz, 'shoulder', tuple(s.j('l-shoulder')), 'height', max(p.z for i, p in enumerate(s.co) if s.isb[i])); kit(s, gold='#e2a83c')
    head3(s, C, 1.30, TONE, DEEP, PINK, neck=(.064, -.185, .092)); me = s.b.data; attrs(s.b, [tuple(p) for p in s.co], pink=0); me.materials.clear(); bm = gskin(TONE, DEEP, PINK, C, marks=False); me.materials.append(bm); s.skinmat = bm; s.engrave = {'crownp': (.70, .0012)}; s.sub.render_levels = 2
    g = s.b.vertex_groups.new(name='hideh'); g.add([i for i, p in enumerate(s.co) if s.isb[i] and p.z > nz + .035 and abs(p.x) < .16], 1, 'REPLACE'); md = s.b.modifiers.new('hideh', 'MASK'); md.vertex_group = 'hideh'; md.invert_vertex_group = True; s.b.modifiers.move(len(s.b.modifiers) - 1, 0)
    s.head = 1.0
    s.eye3 = {q: (Vector((EYE[0] * q, EYE[1], EYE[2])) * s.hs + C, ER * s.hs) for q in (1, -1)}; eye3.LIMB = .68; eyeballs(s, pupil=.56, rc=.84, dark=(.010, .0036, .0014), mid=(.045, .0150, .0050), warm=(.15, .052, .014)); clean_eyes(); lids3(s); mukut(s)
    rings(s); dhoti(s, '#ffb914', '#b3101c', .12); waist(s, '#b3101c', belt=True, low=.0); janeu(s); garland(s, 'pearls', .035, .0055, s.kit['pearl'], .085, gem=s.kit['ruby']); garland(s, 'chain', .085, .0058, s.kit['gold'], .078, gem=s.kit['green']); garland(s, 'collar', .008, .0075, s.kit['gold'], .07, gem=s.kit['ruby']); studs(s); return s
def modak(s, big=1.0, col='#f2e2bd'):   # a steamed sweet with its folds, resting on his open right hand; made after the pose
    K = kit(s); m = mat('modakm', col, .42); p = m.node_tree.nodes['Principled BSDF']; p.inputs['Subsurface Weight'].default_value = .6; p.inputs['Subsurface Scale'].default_value = .004; bpy.context.view_layer.update(); pb = s.rig.pose.bones; a = s.rig.matrix_world @ pb['wrist.R'].head; b = s.rig.matrix_world @ pb['finger3-1.R'].head; n = Vector((0, 0, 1)); c = a.lerp(b, .78) + n * .020; prof = [(.0, 0), (.020, .0005), (.0285, .008), (.0300, .017), (.0262, .027), (.0185, .036), (.0100, .043), (.0045, .050), (.0005, .056)]; k = 96
    V = [c + big * Vector((math.sin(i / k * math.tau) * r * (1 + .06 * math.cos(i / k * math.tau * 14) * min(1, z / .01)), math.cos(i / k * math.tau) * r * (1 + .06 * math.cos(i / k * math.tau * 14) * min(1, z / .01)), z)) for r, z in prof for i in range(k)]; F = [[j * k + i, j * k + (i + 1) % k, (j + 1) * k + (i + 1) % k, (j + 1) * k + i][::-1] for j in range(len(prof) - 1) for i in range(k)]
    me = bpy.data.meshes.new('modak'); me.from_pydata([tuple(v) for v in V], [], F); me.update(); o = bpy.data.objects.new('modak', me); bpy.context.collection.objects.link(o); me.materials.append(m); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); q = o.modifiers.new('sub', 'SUBSURF'); q.render_levels = 1
def sit(s, yaw=4):   # his quiet pose: left hand at the belt, the right one holds the sweet
    from acting import palm; king(s, yaw=yaw, head=(0, 0, -yaw)); s.aim('upperarm01.R', (-.42, -.18, -1)); s.aim('lowerarm01.R', (-.10, -1, .12)); s.aim('wrist.R', (.05, -1, .02)); palm(s, 'R', (0, 0, 1)); curl(s, 'R', 16); modak(s)
VIEWS = lambda C: {'face': ((-.55, -2.5, C.z + .02), (0, -.08, C.z + .005), 84, .9), 'half': ((-.75, -3.6, C.z - .10), (0, -.02, C.z - .19), 56, .8), 'full': ((-.9, -7.2, C.z - .3), (0, 0, C.z - .62), 72, .6), 'side': ((-2.6, -.9, C.z), (0, -.06, C.z - .04), 84, .9), 'front': ((0, -2.6, C.z), (0, -.08, C.z + .005), 84, .9)}
def picture(views, out, h, spl):
    import time; T = time.time(); clear(); s = ganesha_real(); print('cloth', cloth3(s)); print('gold', goldsmith(s)); sit(s); [setattr(o.data.shape_keys.key_blocks['shut'], 'value', .10) for o in s.lid]; place(k=.62, key=1.5, rim=.75, cards=.25); print('built %.0f s' % (time.time() - T), flush=True)
    if os.environ.get('MODEL'): bpy.ops.wm.save_as_mainfile(filepath=os.environ['MODEL'], compress=True, copy=True)
    for v in views.split(','): l, a, f, r = VIEWS(s.C)[v]; gaze(s, l if v != 'side' else (-.5, -2.5, s.C.z)); cm = camera(l, a, f); cm.data.dof.use_dof = v != 'full'; cm.data.dof.focus_distance = (Vector(l) - s.C).length - .12; cm.data.dof.aperture_fstop = 9; W = int(h * r); shoot(out % v, W, h, spl); film(out % v, (out % v)[:-4] + '.jpg', palace(W, h, **BACK[v if v in BACK else 'face']), grain=.005); print(v, '%.0f s' % (time.time() - T), flush=True)
if __name__ == '__main__': picture(ARGV[1], ARGV[2], int(ARGV[3]), int(ARGV[4]))
