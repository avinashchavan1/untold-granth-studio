"""Feelings for the realistic figures (Dec 23 2026): named moods made of single face muscles, and tears that run down the skin.
prepare(s) before speak.ready(s, who); tears(s) after it. Then: mood('cry', .8) gives the face for speak.perform3 / expr; act(s, t, cam, [(0, 'calm'), (1.2, 'laugh', .9), ...]) moves from one feeling to the next."""
from look3 import *
import look3, wear
EXTRA = tuple(n + q for n in ('eyeWide', 'noseSneer', 'mouthStretch', 'mouthPress', 'mouthUpperUp', 'mouthLowerDown', 'mouthDimple') for q in ('Left', 'Right')) + ('mouthShrugLower', 'mouthShrugUpper', 'mouthRollLower', 'mouthClose', 'cheekPuff')
def prepare(s):   # load the muscles that quiet scenes do not need
    import speak; kb = s.b.data.shape_keys.key_blocks
    for n in EXTRA:
        if n not in kb: wear.TS.load_target(s.b, os.path.join(wear.DATA, 'targets/faceunits', n + '.target'), weight=0.0, name=n)
    look3.FN = speak.FN = tuple(dict.fromkeys(look3.FN + EXTRA))
# face = muscles; head = (nod down +, tilt, turn) added to the pose; eyes = (sideways, up/down) metres added to the point he looks at; tears = how far they have run (0-1); red = reddened lids and nose
MOODS = dict(
    calm=dict(face=dict(mouthSmile=.18, browDown=.10)),
    smile=dict(face=dict(mouthSmile=.55, cheekSquint=.30, eyeSquint=.24, browOuterUp=.08)),
    laugh=dict(face=dict(mouthSmile=.92, jawOpen=.30, mouthUpperUp=.22, mouthLowerDown=.16, cheekSquint=.70, eyeSquint=.55, eyeBlink=.16, browOuterUp=.18, noseSneer=.12, mouthDimple=.2), head=(-7, 3, 0)),
    sad=dict(face=dict(mouthSmile=0, mouthFrown=.55, browInnerUp=.85, browDown=.16, eyeBlink=.18, eyeSquint=.12, mouthShrugLower=.30, mouthPress=.15), head=(7, 3, 0), eyes=(0, -.30), red=.35),
    cry=dict(face=dict(mouthSmile=0, mouthFrown=.80, mouthStretch=.38, browInnerUp=1.0, browDown=.34, eyeSquint=.52, eyeBlink=.22, cheekSquint=.40, mouthShrugLower=.48, jawOpen=.09, noseSneer=.20, mouthLowerDown=.18), head=(5, 5, 0), eyes=(0, -.15), tears=1.0, red=1.0),
    anger=dict(face=dict(mouthSmile=0, browDown=1.0, browInnerUp=0, eyeSquint=.42, eyeWide=.25, noseSneer=.55, mouthPress=.60, mouthFrown=.34, mouthShrugLower=.18), head=(6, 0, 0), red=.15),
    rage=dict(face=dict(mouthSmile=0, browDown=1.0, eyeWide=.55, eyeSquint=.20, noseSneer=.90, jawOpen=.46, mouthStretch=.42, mouthUpperUp=.50, mouthLowerDown=.62, mouthFrown=.25), head=(3, 0, 0), red=.25),
    fear=dict(face=dict(mouthSmile=0, browInnerUp=.95, browOuterUp=.40, browDown=.20, eyeWide=.90, jawOpen=.12, mouthStretch=.50, mouthLowerDown=.15), head=(-4, 0, 6)),
    surprise=dict(face=dict(mouthSmile=0, browInnerUp=.85, browOuterUp=.95, browDown=0, eyeWide=.80, jawOpen=.34, mouthFunnel=.16), head=(-4, 0, 0)),
    doubt=dict(face=dict(mouthSmile=0, browDownLeft=.70, browOuterUpRight=.85, browInnerUp=.10, eyeSquint=.30, mouthPress=.40, mouthDimpleRight=.40), head=(2, 6, 4)),
    pride=dict(face=dict(mouthSmile=.34, browOuterUp=.22, eyeBlink=.20, eyeSquint=.18, mouthPress=.22, mouthShrugLower=.10), head=(-7, 0, 0)),
    devotion=dict(face=dict(mouthSmile=.42, eyeBlink=.86, browInnerUp=.42, cheekSquint=.16), head=(9, 2, 0)))
REST = dict(mouthSmile=0, cheekSquint=0, eyeSquint=0, browDown=0, eyeBlink=-.10, jawOpen=0, browInnerUp=0, browOuterUp=0, mouthFrown=0, mouthPucker=0, mouthFunnel=0)
def _sides(f):   # every muscle by its full name, left and right
    o = {}
    for k, v in {**{n.replace('Left', ''): 0 for n in EXTRA if not n.endswith('Right')}, **REST}.items(): o.update({k: v} if k in ('jawOpen', 'browInnerUp', 'mouthPucker', 'mouthFunnel') or k in EXTRA else {k + 'Left': v, k + 'Right': v})
    for k, v in f.items(): o.update({k: v} if k in o else {k + 'Left': v, k + 'Right': v})
    return o
def mood(name, k=1.0):   # -> face, head, eyes, tears, red; k = how strong (0 = calm)
    a, b = (_sides(MOODS[n]['face']) for n in ('calm', name)); m = MOODS[name]; return dict(face={q: a[q] + (b[q] - a[q]) * k for q in a}, head=tuple(x * k for x in m.get('head', (0, 0, 0))), eyes=tuple(x * k for x in m.get('eyes', (0, 0))), tears=m.get('tears', 0) * k, red=m.get('red', 0) * k)
def feeling(K, t, d=.45):   # a track of feelings [(time, name[, strength]), ...]; each one takes d seconds to arrive, the eyes and brows a little before the mouth
    f = lambda q: mood(q[1], q[2] if len(q) > 2 else 1); m = f(K[0])
    for q in K[1:]:
        if t <= q[0]: break
        n = f(q); w = lambda e: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, (t - q[0] - e) / d))); a, b = w(0), w(.09); up = lambda x: x.startswith(('brow', 'eye')); m = dict(face={x: m['face'][x] + (n['face'][x] - m['face'][x]) * (a if up(x) else b) for x in n['face']}, head=tuple(x + (y - x) * b for x, y in zip(m['head'], n['head'])), eyes=tuple(x + (y - x) * a for x, y in zip(m['eyes'], n['eyes'])), red=m['red'] + (n['red'] - m['red']) * a, tears=max(m['tears'], n['tears'] * min(1, max(0, (t - q[0] - .3) / 2.2))) if n['tears'] else m['tears'])   # tears need two seconds to run down, and stay
    return m
def tears(s, wide=.0021, high=.0011):
    """tears drawn into the skin itself (they follow every movement): a wet track from each lower lid, a heavier drop at its end, reddened lids and nose. s.tearrun and s.tearred drive them"""
    import cv2; n = 1024; e = s.j('l-eye'); X0, Z0, Z1 = .075, -.125, .035; px = 2 * X0 / n; pz = (Z1 - Z0) / n; gx = np.abs((np.arange(n) + .5) * px - X0)[None, :].repeat(n, 0); sg = np.sign((np.arange(n) + .5) - n / 2)[None, :].repeat(n, 0); gz = (Z0 + (np.arange(n) + .5) * pz)[:, None].repeat(n, 1); ex = abs(e.x)
    H = np.zeros((n, n), 'f'); G = np.ones((n, n), 'f'); top, bot = -.0095, -.088
    for q, dx, k, st, L_ in ((1, -.0050, 1.0, 0, 1.0), (-1, -.0030, 1.0, .10, .92), (1, .0095, .62, .35, .55), (-1, .0085, .55, .45, .45)):   # two main tears, two thinner ones that start later
        u = np.clip((top - gz) / (top - bot), 0, 1); c = ex + dx + .0075 * np.sin(u * 2.3) + .0011 * np.sin(u * 13 + q * 2 + dx * 900) + .0006 * np.sin(u * 31 + q); r = np.abs(gx - c) / (wide * k * (.62 + .22 * np.sin(u * 19 + q * 3))); h = np.sqrt(np.clip(1 - r * r, 0, 1)) * (gz < top) * (gz > top - (top - bot) * L_) * (sg == q) * k * .72; w = st + (1 - st) * u / L_
        G = np.where(h > H, w, G); H = np.maximum(H, h)
    red = np.exp(-(((gx - ex) / .021) ** 2 + ((gz + .004) / .013) ** 2) ** 1.4) + .85 * np.exp(-((gx / .015) ** 2 + ((gz + .038) / .012) ** 2)); H = cv2.GaussianBlur(H, (0, 0), 1.2); im = np.dstack([H, G, np.clip(red, 0, 1), np.ones_like(H)]).astype('f')
    b = bpy.data.images.new('tears', n, n, float_buffer=True, is_data=True); b.pixels.foreach_set(im.ravel()); b.pack(); nt, N, L = nodes(s.skinmat); p = nt.nodes['Principled BSDF']; a = N('ShaderNodeAttribute'); a.attribute_name = 'rp'; x = N('ShaderNodeSeparateXYZ'); L(a.outputs['Vector'], x.inputs[0]); t = N('ShaderNodeTexImage'); t.image = b; t.extension = 'CLIP'; t.interpolation = 'Cubic'
    L(xyz(N, L, math_(N, L, 'MULTIPLY_ADD', x.outputs[0], 1 / (2 * X0), .5), math_(N, L, 'MULTIPLY_ADD', x.outputs[2], 1 / (Z1 - Z0), -(e.z + Z0) / (Z1 - Z0)), 0.0), t.inputs[0]); sp = N('ShaderNodeSeparateColor'); L(t.outputs[0], sp.inputs[0]); run, rd = N('ShaderNodeValue'), N('ShaderNodeValue'); front = math_(N, L, 'LESS_THAN', x.outputs[1], -.05)
    ahead = math_(N, L, 'SUBTRACT', run.outputs[0], sp.outputs[1]); on = math_(N, L, 'MULTIPLY', sm_(N, L, ahead, 0.0, .012), front); drop_ = math_(N, L, 'SUBTRACT', 1.0, sm_(N, L, ahead, .02, .10)); h = math_(N, L, 'MULTIPLY', math_(N, L, 'MULTIPLY', sp.outputs[0], on), math_(N, L, 'MULTIPLY_ADD', drop_, .75, .62)); w = sm_(N, L, h, .06, .30)
    q_ = p.inputs['Base Color']; c0 = q_.links[0].from_socket; r_ = cmix(N, L, math_(N, L, 'MULTIPLY', math_(N, L, 'MULTIPLY', sp.outputs[2], rd.outputs[0]), math_(N, L, 'MULTIPLY', front, .42)), c0, tuple(srgb('#a83426'))); L(cmix(N, L, math_(N, L, 'MULTIPLY', w, .22), r_, (.06, .025, .012)), q_)
    for nm, v in (('Roughness', .03), ('Coat Weight', 1.0), ('Coat Roughness', .02)):
        i = p.inputs[nm]; o = i.links[0].from_socket if i.links else i.default_value; L(math_(N, L, 'ADD', math_(N, L, 'MULTIPLY', math_(N, L, 'SUBTRACT', 1.0, w), o), math_(N, L, 'MULTIPLY', w, v)), i)
    for nm in ('Normal', 'Coat Normal'):
        i = p.inputs[nm]; bp = N('ShaderNodeBump'); bp.inputs['Strength'].default_value = 1; bp.inputs['Distance'].default_value = 1; L(math_(N, L, 'MULTIPLY', h, high), bp.inputs['Height']); (L(i.links[0].from_socket, bp.inputs['Normal']) if i.links else None); L(bp.outputs[0], i)
    s.tearrun, s.tearred = run.outputs[0], rd.outputs[0]; run.outputs[0].default_value = 0; rd.outputs[0].default_value = 0
def act(s, t, cam, K, life=None, lips=None, yaw=((0, 8),), head=(3, 1.5, -15), **k):   # one moment of a figure that goes through the feelings of track K
    import speak; m = feeling(K, t); P = Vector(cam) + Vector((m['eyes'][0], 0, m['eyes'][1])); speak.perform3(s, t, P, lips, life, yaw=yaw, head=((0, tuple(a + b for a, b in zip(head, m['head']))),), face={q: ((0, v),) for q, v in m['face'].items()}, **k)
    if getattr(s, 'tearrun', None): s.tearrun.default_value = m['tears'] * 1.12; s.tearred.default_value = m['red']
    return m
