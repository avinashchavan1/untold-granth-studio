"""Acting for 3D figures: named hand gestures, smooth keyframe tracks, and a render queue several workers share.
perform(s, t, R=[(time, gesture), ...], L=..., head=[(time, (nod, tilt, turn))], eyes=[(time, turn)], lean=[(time, deg)], face={shape: [(time, v)]}, blinks=(...))
Directions are in the body's own space (x = outward for that arm, -y = forward, z = up); the whole figure is then turned by `yaw`."""
from outfit import *
import json, time as _t
from bpy_extras.object_utils import world_to_camera_view as w2c
# upper arm, forearm, hand, where the palm faces, finger curl
G = {'give': ((.10, -.80, -.45), (-.25, -1, .30), (-.2, -1, .05), (0, .15, 1), 8), 'rest': ((.33, .05, -1), (.13, -.32, -1), (.03, -.25, -1), (-1, .1, 0), 16), 'offer': ((-.02, -.62, -.85), (-.62, -1, .06), (-.6, -1, .02), (0, .05, 1), 9), 'hold': ((.3, -.15, -1), (-.3, -1, -.12), (-.3, -1, -.05), (0, .05, 1), 12), 'open2': ((.05, -.45, -.9), (-.45, -1, .12), (-.4, -1, .0), (.1, -.1, 1), 8), 'open': ((.34, -.3, -.9), (.45, -1, .1), (.35, -1, .0), (.15, -.1, 1), 8),
     'heart': ((.42, -.42, -.9), (-.95, -.42, .42), (-1, -.05, .12), (0, 1, .1), 10), 'think': ((.12, -.62, -.8), (-.42, -.28, 1), (-.3, .12, 1), (-.4, 1, 0), 58), 'warn': ((.02, -.68, -.8), (-.55, -.9, .42), (-.12, -.25, 1), (-.45, -1, .1), 4),
     'explain': ((.05, -.45, -.9), (-.5, -1, .3), (-.5, -1, .1), (-.05, -.2, 1), 9), 'side': ((.3, -.1, -1), (-.15, -1, -.25), (-.15, -1, -.1), (.1, -.1, 1), 10), 'beg': ((.05, -.4, -.9), (-.5, -1, .0), (-.5, -1, -.02), (0, .05, 1), 14), 'low': ((.3, -.05, -1), (.05, -.6, -1), (0, -.5, -1), (-1, .1, 0), 20)}
def mix(a, b, k): return a * (1 - k) + b * k if not isinstance(a, tuple) else tuple(mix(x, y, k) for x, y in zip(a, b))
def track(K, t, f=lambda v: v):
    if t <= K[0][0]: return f(K[0][1])
    for (a, u), (b, v) in zip(K, K[1:]):
        if t < b: return mix(f(u), f(v), sm(t, a, b))
    return f(K[-1][1])
def palm_n(s, S_):   # the palm's normal at rest, in the hand bone's own space
    q = S_.lower(); g = lambda n: s.j('%s-%s' % (q, n)); n = (g('finger-3-1') - g('hand')).cross(g('finger-2-1') - g('finger-5-1')).normalized(); n = n if n.z < 0 else -n; return s.rig.data.bones['wrist.' + S_].matrix_local.to_3x3().inverted() @ n
def palm(s, S_, d):   # turn the hand about its own length until the palm faces d; the forearm takes part of the twist
    if not hasattr(s, '_pn'): s._pn = {k: palm_n(s, k) for k in 'LR'}
    for bone, part in (('lowerarm02.' + S_, 0.55), ('wrist.' + S_, 1.0)):
        w = s.rig.pose.bones['wrist.' + S_]; bpy.context.view_layer.update(); ax = (w.tail - w.head).normalized(); n = w.matrix.to_3x3() @ s._pn[S_]; a, b = [(v - ax * v.dot(ax)).normalized() for v in (n, Vector(d))]; ang = math.atan2(ax.dot(a.cross(b)), a.dot(b)) * part
        pb = s.rig.pose.bones[bone]; h = pb.head.copy(); x = (pb.tail - pb.head).normalized(); pb.matrix = Matrix.Translation(h) @ Matrix.Rotation(ang, 4, x) @ Matrix.Translation(-h) @ pb.matrix; bpy.context.view_layer.update()
EARS = ('kundala', 'kundalag', 'hook')
def light_meshes(s):   # posing only needs the skeleton: the meshes are worked out once, at render time (4 s a frame saved)
    for o in [s.b, *[x for x in bpy.data.objects if x.type == 'MESH']]:
        for m in o.modifiers: m.show_viewport = False
    for o in s.faceobjs:
        for k in o.data.shape_keys.key_blocks: k.slider_min = -1
def perform(s, t, R=((0, 'rest'),), L=((0, 'rest'),), head=((0, (5, 0, 0)),), eyes=((0, 0),), lean=((0, 0),), face={}, blinks=(1.2, 4.1, 7.3), yaw=0, shake=None, seed=0.0, wide=0.10):
    reset(s); s.rig.rotation_euler = (0, 0, math.radians(yaw)); br = math.sin(t * 1.9 + seed); sw = math.sin(t * 0.7 + seed * 2)
    s.turn('spine03', track(lean, t), 0.5 * sw, 0); s.turn('spine02', 0.5 * br, 0, 0.8 * sw); s.turn('spine01', 0.6 * br, 0, 0)
    for q, S_, K in ((1, 'L', L), (-1, 'R', R)):
        s.aim('upperleg01.' + S_, (-q * 0.03, -0.02, -1)); s.aim('lowerleg01.' + S_, (q * 0.02, 0.05, -1)); s.aim('foot.' + S_, (q * 0.25, -1, -0.45))
        u, l, w, p, c = track(K, t, lambda n: G[n]); f = lambda v, e=0.0: Vector((q * v[0], v[1], v[2] + e))
        s.aim('upperarm01.' + S_, f(u, 0.012 * br)); s.aim('lowerarm01.' + S_, f(l, 0.02 * br)); s.aim('wrist.' + S_, f(w, 0.02 * sw)); palm(s, S_, f(p)); curl(s, S_, c)
    a, b, c = track(head, t); c += shake(t) if shake else 0; s.turn('neck02', a * 0.35, 0, c * 0.4); s.turn('head', a * 0.65 + 0.5 * br, b + 0.7 * sw, c * 0.6)
    for e in ('eye.L', 'eye.R'): s.turn(e, 0, 0, track(eyes, t))
    F = {k: track(v, t) for k, v in face.items()}; bl = max([0] + [1 - abs(t - c) / 0.11 for c in blinks]); lid = F.pop('eyeBlink', -wide); F['eyeBlink'] = max(lid, min(1, bl * 1.25)); expr(s, **{**dict(jawOpen=0, mouthSmile=0.1, cheekSquint=0, browOuterUp=0.1, browInnerUp=0, browDown=0), **F})
def relight(kind):
    for o in [o for o in bpy.data.objects if o.type == 'LIGHT']: bpy.data.objects.remove(o)
    if kind == 'day': return lights()
    lights(k=0.42 if kind == 'night' else 0.8)
    if kind == 'night': light('AREA', (1.9, -1.7, 1.9), 70, 1.0, '#ffb860'); light('AREA', (-1.9, 0.8, 2.4), 60, 0.9, '#7fa4ff')   # asleep in the dark: the god's gold from the right, moonlight behind
    if kind == 'glow': light('AREA', (0, 1.9, 2.3), 130, 1.2, '#ffc860')   # the Sun god: lit by his own halo
class Win:   # the sprite window, metres; U = the height the engine calls 1
    def __init__(w, x0=-0.6, x1=0.6, z0=0.11, z1=2.16, U=1.9, yaw=14): w.__dict__.update(x0=x0, x1=x1, z0=z0, z1=z1, U=U, yaw=yaw)
    def box(w): return [w.x0 / w.U, -w.z1 / w.U, w.x1 / w.U, -w.z0 / w.U]
    def cam(w):
        a = math.radians(w.yaw); d = 5.4; H_ = w.z1 - w.z0; cx = (w.x0 + w.x1) / 2; zc = (w.z0 + w.z1) / 2; o = Vector((math.cos(a) * cx, -math.sin(a) * cx, zc)); c = camera(o + Vector((-math.sin(a) * d, -math.cos(a) * d, 0)), o, 50); c.data.sensor_height = 24; c.data.lens = 24 * d / H_; return c
    def at(w, s, bone, off=(0, 0, 0)):   # a joint in the engine's figure space
        p = s.rig.matrix_world @ (s.rig.pose.bones[bone].tail + Vector(off)); q = w2c(bpy.context.scene, bpy.context.scene.camera, p); return [round((w.x0 + (w.x1 - w.x0) * q.x) / w.U, 4), round(-(w.z0 + (w.z1 - w.z0) * q.y) / w.U, 4)]
def work(s, jobs, root, h, only=None, spl=int(os.environ.get('SPL', 5)), threads=1):
    """jobs: [dict(dir, n, fps, act(s, t), win, light, show={part: True/False})]. Frames are claimed one by one, so any number of workers (and restarts) share the list."""
    light_meshes(s); cur = None; c = bpy.context.scene.cycles; c.denoising_prefilter = 'FAST'; c.denoising_quality = 'FAST'   # half the time, same picture after our drawn finish
    step = lambda i: next(k for k, q in enumerate((16, 8, 4, 2, 1)) if i % q == 0)   # coarse to fine: every shot can be checked long before all its frames exist
    todo = [(J_, i) for J_ in jobs for i in only] if only else sorted(((J_, i) for J_ in jobs for i in range(J_['n'])), key=lambda q: step(q[1]))
    for J_, i in todo:
            d = os.path.join(root, J_['dir']); os.makedirs(d, exist_ok=True); w = J_['win']; f = os.path.join(d, '%04d' % i)
            if i >= J_['n'] or os.path.exists(f + '.png'): continue
            try: os.close(os.open(f + '.lock', os.O_CREAT | os.O_EXCL))
            except FileExistsError: continue
            if cur is not J_: relight(J_['light']); w.cam(); cur = J_
            for o in s.parts:   # once he gives them, the earrings are on his palm, not on his ears
                k = o.name.split('.')[0]; on = J_.get('gift') is not None and i / J_['fps'] >= J_['gift']
                if k in ('giftsun', 'giftsung'): o.hide_render = not on
                elif getattr(s, 'gifts', 0) and k in EARS: o.hide_render = on
            t0 = _t.time(); J_['act'](s, i / J_['fps']); bpy.context.view_layer.update(); r = f + '.tmp.png'; render(r, int(h * (w.x1 - w.x0) / (w.z1 - w.z0)), h, spl, True, threads); illustrate(r)
            json.dump(dict(hand=w.at(s, 'finger3-1.R'), head=w.at(s, 'head', (0, 0, -0.10))), open(f + '.json', 'w')); os.rename(r, f + '.png'); os.remove(f + '.lock'); print('frame %s/%d %.1f' % (J_['dir'], i, _t.time() - t0), flush=True)
def pack(root, dst, jobs, who, q=90):   # finished frames -> the reel's b3d folder (webp) + the b3d.json entries
    import cv2, glob; out = []
    for J_ in jobs:
        d = os.path.join(root, J_['dir']); o = os.path.join(dst, 'b3d', J_['dir']); os.makedirs(o, exist_ok=True); have = sorted(int(os.path.basename(f)[:4]) for f in glob.glob(d + '/[0-9][0-9][0-9][0-9].png'))
        if not have: continue
        P = [json.load(open('%s/%04d.json' % (d, min(have, key=lambda k: abs(k - i))))) for i in range(J_['n'])]
        import shutil
        for i in range(J_['n']):   # encode only what is new; a frame still missing borrows its nearest neighbour
            j_ = min(have, key=lambda k: abs(k - i)); src, own, t = '%s/%04d.png' % (d, j_), '%s/%04d.webp' % (o, j_), '%s/%04d.webp' % (o, i)
            if not os.path.exists(own) or os.path.getmtime(own) < os.path.getmtime(src): cv2.imwrite(own, cv2.imread(src, -1), [cv2.IMWRITE_WEBP_QUALITY, q]); os.utime(own)
            if i != j_: shutil.copyfile(own, t); os.utime(t, (1, 1))
        out.append(dict(shot=J_['shot'], ch=who, dir='b3d/' + J_['dir'], fps=J_['fps'], n=J_['n'], box=J_['win'].box(), hand=[p['hand'] for p in P], head=[p['head'] for p in P], **({'gift': J_['gift']} if J_.get('gift') is not None else {})))
        print(J_['dir'], '%d of %d frames' % (len(have), J_['n']))
    return out
def gift(s):   # Karna's sun earrings, lying on his open right palm
    s.gifts = 1; g = kit(s); j = lambda n: s.j('r-' + n); n = (j('finger-3-1') - j('hand')).cross(j('finger-2-1') - j('finger-5-1')).normalized(); n = n if n.z < 0 else -n; c = j('hand').lerp(j('finger-3-1'), 0.72); ax = (j('finger-2-1') - j('finger-5-1')).normalized(); fw = (j('finger-3-1') - j('hand')).normalized()
    for k in (-1, 1): p = s.cast(c + fw * 0.036 * k + n * 0.1, -n, 0)[0] or c + n * 0.016; s.sun('giftsun', p + n * 0.034, (ax + fw * 0.25 * k + n * 0.2).normalized(), 0.036, g['gold'], g['ruby'], 'wrist.R', 14)   # standing on the palm, faces to the viewer
